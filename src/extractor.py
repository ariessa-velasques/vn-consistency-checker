"""Extrai o estado narrativo implícito de cada passagem com um LLM."""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

from .alerts import CATEGORIES, Alert
from .llm import LLM, ROOT, LLMError, parse_json
from .parser import Passage, Script

PROMPTS = Path(__file__).parent / "prompts"


class Fact(BaseModel):
    line: int
    evidence: str


class Presence(Fact):
    character: str
    mode: Literal["physical", "remote", "memory"]


class Life(Fact):
    character: str
    status: Literal["dead", "alive"]
    kind: Literal["event", "reference"]


class Location(Fact):
    character: str
    to: Literal["away", "back"]
    place: str = ""


class Emotion(Fact):
    character: str
    emotion: str
    valence: Literal["negative", "positive"]
    intensity: Literal["strong", "mild"]


class Resolution(Fact):
    character: str


class Obj(Fact):
    name: str
    action: Literal["acquire", "use", "lose"]


class PassageState(BaseModel):
    characters_present: list[Presence] = Field(default_factory=list)
    life_status: list[Life] = Field(default_factory=list)
    locations: list[Location] = Field(default_factory=list)
    emotions: list[Emotion] = Field(default_factory=list)
    resolutions: list[Resolution] = Field(default_factory=list)
    objects: list[Obj] = Field(default_factory=list)


class DirectError(BaseModel):
    category: str
    node: str
    subject: str = ""
    message: str = ""
    evidence: list[str] = Field(default_factory=list)


class DirectReport(BaseModel):
    errors: list[DirectError]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.casefold())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def system_prompt(mode: str) -> str:
    base = (PROMPTS / "zero_shot.txt").read_text(encoding="utf-8")
    if mode == "few_shot":
        base += (PROMPTS / "few_shot_examples.txt").read_text(encoding="utf-8")
    return base


def render(p: Passage) -> str:
    return "\n".join(f"L{n}: {t}" for n, t in p.source)


def ask(llm: LLM, system: str, user: str, schema: type[BaseModel], stats: dict) -> BaseModel:
    """Uma chamada validada; se o JSON for inválido, uma única nova tentativa com o erro."""
    stats["requests"] = stats.get("requests", 0) + 1
    text = llm(system, user)
    try:
        return schema.model_validate(parse_json(text))
    except (ValueError, ValidationError) as exc:
        stats["invalid_json"] = stats.get("invalid_json", 0) + 1
        retry = f"{user}\n\nSua resposta anterior foi rejeitada: {str(exc)[:600]}\nResponda de novo, só com o JSON válido."
        try:
            return schema.model_validate(parse_json(llm(system, retry)))
        except (ValueError, ValidationError) as exc2:
            raise LLMError(f"JSON inválido após nova tentativa: {exc2}") from exc2


def _ground(state: PassageState, p: Passage, stats: dict) -> PassageState:
    """Descarta fatos cuja evidência não está no texto e corrige o número da linha."""
    lines = {n: norm(t) for n, t in p.source}
    for name in type(state).model_fields:
        kept = []
        for fact in getattr(state, name):
            ev = norm(fact.evidence)
            stats["facts"] = stats.get("facts", 0) + 1
            hits = [n for n, t in lines.items() if ev and ev in t]
            if not hits:
                stats["ungrounded"] = stats.get("ungrounded", 0) + 1
                continue
            if fact.line not in hits:
                fact.line = min(hits, key=lambda n: abs(n - fact.line))
            kept.append(fact)
        setattr(state, name, kept)
    return state


def extract(script: Script, llm: LLM, mode: str, stats: dict) -> dict[str, PassageState]:
    system, objects, gone, out = system_prompt(mode), [], {}, {}
    people = ", ".join(script.characters.values()) or "(nenhum definido)"
    for label, p in script.passages.items():
        user = (f"Personagens: {people}\nObjetos já nomeados: {', '.join(objects) or '(nenhum)'}\n"
                f"Partidas já registradas: {', '.join(f'{k} ({v})' for k, v in gone.items()) or '(nenhuma)'}\n"
                f'Passagem "{label}":\n{render(p)}')
        state = _ground(ask(llm, system, user, PassageState, stats), p, stats)
        for o in state.objects:
            if o.name not in objects:
                objects.append(o.name)
        gone.update({f.character: f.place or "destino não dito" for f in state.locations if f.to == "away"})
        out[label] = state
    return out


def direct(script: Script, llm: LLM, stats: dict) -> list[Alert]:
    """Segundo baseline: o LLM lê o script inteiro e aponta os erros, sem grafo."""
    guide = (ROOT / "corpus" / "DIRETRIZES.md").read_text(encoding="utf-8")
    guide = guide[guide.index("## 2. Categorias") : guide.index("## 3. Formato")]
    system = (PROMPTS / "direct.txt").read_text(encoding="utf-8").replace("{GUIDELINES}", guide)
    defs = [f"define {k} = {v}" for k, v in script.characters.items()]
    defs += [f"default {k} = {v}" for k, v in script.defaults.items()]
    body = [f"label {p.label}:\n{render(p)}" for p in script.passages.values()]
    rep = ask(llm, system, "\n\n".join(["\n".join(defs)] + body), DirectReport, stats)
    seen, out = set(), []
    for e in rep.errors:
        a = Alert(e.category, e.node, e.message, e.subject, [], e.evidence)
        if e.category in CATEGORIES and a.id not in seen:
            seen.add(a.id)
            out.append(a)
    return out
