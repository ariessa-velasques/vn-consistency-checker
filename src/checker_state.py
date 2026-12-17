"""Propaga o estado extraído pelos caminhos da história e aponta E6 a E10.

Em vez de enumerar todos os caminhos, a busca visita cada par (passagem, estado)
uma única vez. Condições sobre flags de valor conhecido podam ramos impossíveis.
"""
from __future__ import annotations

import ast
import operator
from collections import deque
from dataclasses import dataclass, field, replace

from .alerts import Alert
from .extractor import PassageState, norm
from .parser import Script, Stmt

MAX_STATES = 20000
STOP = {"de", "do", "da", "dos", "das", "o", "a", "os", "as", "um", "uma", "com", "para", "no", "na"}
CMP = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt, ast.LtE: operator.le,
       ast.Gt: operator.gt, ast.GtE: operator.ge}


class Unknown(Exception):
    """Também usada como valor-sentinela de flag desconhecida."""


def evaluate(expr: str, flags: dict):
    """Avalia uma condição simples; levanta Unknown quando depende de valor desconhecido."""
    def ev(n):
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.Name):
            if n.id not in flags or flags[n.id] is Unknown:
                raise Unknown
            return flags[n.id]
        if isinstance(n, ast.UnaryOp):
            v = ev(n.operand)
            return not v if isinstance(n.op, ast.Not) else -v
        if isinstance(n, ast.BoolOp):
            stop, unknown = isinstance(n.op, ast.Or), False
            for part in n.values:
                try:
                    if bool(ev(part)) is stop:
                        return stop
                except Unknown:
                    unknown = True
            if unknown:
                raise Unknown
            return not stop
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)):
            a, b = ev(n.left), ev(n.right)
            return a + b if isinstance(n.op, ast.Add) else a - b
        if isinstance(n, ast.Compare) and all(type(o) in CMP for o in n.ops):
            vals = [ev(n.left)] + [ev(c) for c in n.comparators]
            return all(CMP[type(o)](a, b) for o, a, b in zip(n.ops, vals, vals[1:]))
        raise Unknown

    try:
        return ev(ast.parse(expr, mode="eval").body)
    except (SyntaxError, TypeError):
        raise Unknown from None


@dataclass(frozen=True)
class State:
    flags: tuple = ()
    dead: tuple = ()      # (personagem, label, evidência); label "" = já sinalizado
    away: tuple = ()
    items: frozenset = frozenset()
    upset: tuple = ()     # (personagem, label, emoção, evidência)

    def get(self, name: str, who: str):
        return next((x for x in getattr(self, name) if x[0] == who), None)

    def put(self, name: str, entry: tuple) -> "State":
        rest = [x for x in getattr(self, name) if x[0] != entry[0]]
        return replace(self, **{name: tuple(sorted(rest + [entry], key=str))})

    def drop(self, name: str, who: str) -> "State":
        return replace(self, **{name: tuple(x for x in getattr(self, name) if x[0] != who)})


@dataclass
class Check:
    ok: bool = False
    hits: list = field(default_factory=list)  # (caminho, evidências, origem)


def _sorted_flags(flags: dict) -> tuple:
    return tuple(sorted(flags.items(), key=lambda x: x[0]))


class StateChecker:
    def __init__(self, script: Script, states: dict[str, PassageState]):
        self.script = script
        self.people = {norm(k): v for k, v in script.characters.items()}
        self.people |= {norm(v): v for v in script.characters.values()}
        self.objects: list[tuple[frozenset, str]] = []
        self.checks: dict[tuple[str, str, str], Check] = {}
        self.truncated = False
        self.facts = {label: self._index(st) for label, st in states.items()}
        self.obtainable = {self.what(o.name) for st in states.values() for o in st.objects if o.action == "acquire"}

    def who(self, name: str) -> str:
        return self.people.setdefault(norm(name), name)

    def what(self, name: str) -> str:
        toks = frozenset(norm(name).split()) - STOP
        for known, canon in self.objects:
            if toks == known:
                return canon
        for known, canon in self.objects:
            if toks and known and (toks <= known or known <= toks):
                return canon
        self.objects.append((toks, name))
        return name

    def _index(self, st: PassageState) -> dict[int, list]:
        """Fatos por linha, na ordem em que devem ser aplicados dentro dela."""
        by: dict[int, list] = {}
        order = [(st.resolutions, "calm", lambda f: True),
                 (st.locations, "back", lambda f: f.to == "back"),
                 (st.life_status, "alive", lambda f: f.status == "alive"),
                 (st.objects, "acquire", lambda f: f.action == "acquire"),
                 (st.life_status, "assume_dead", lambda f: f.status == "dead" and f.kind == "reference"),
                 (st.characters_present, "present", lambda f: f.mode == "physical"),
                 (st.objects, "use", lambda f: f.action == "use"),
                 (st.objects, "lose", lambda f: f.action == "lose"),
                 (st.emotions, "emotion", lambda f: True),
                 (st.locations, "away", lambda f: f.to == "away"),
                 (st.life_status, "dies", lambda f: f.status == "dead" and f.kind == "event")]
        for facts, kind, keep in order:
            for f in facts:
                if keep(f):
                    by.setdefault(f.line, []).append((kind, f))
        return by

    def _check(self, node, subject, kind) -> Check:
        return self.checks.setdefault((node, subject, kind), Check())

    def _apply(self, line: int, s: State, label: str, path: tuple) -> State:
        for kind, f in self.facts.get(label, {}).get(line, []):
            if kind in ("acquire", "use", "lose"):
                obj = self.what(f.name)
                if kind == "use":
                    c = self._check(label, obj, "item")
                    if obj in s.items:
                        c.ok = True
                    else:
                        c.hits.append((path, [f.evidence], ""))
                s = replace(s, items=s.items - {obj} if kind == "lose" else s.items | {obj})
                continue
            p = self.who(f.character)
            if kind == "calm":
                s = s.drop("upset", p)
            elif kind == "back":
                s = s.drop("away", p)
            elif kind == "alive":
                s = s.drop("dead", p)
            elif kind == "dies":
                s = s.put("dead", (p, label, f.evidence))
            elif kind == "away":
                s = s.put("away", (p, label, f.evidence))
            elif kind == "assume_dead":
                c, d = self._check(label, p, "assumed_dead"), s.get("dead", p)
                if d and d[1]:
                    c.ok = True
                elif not d:
                    c.hits.append((path, [f.evidence], ""))
            elif kind == "present":
                for attr in ("dead", "away"):
                    c, d = self._check(label, p, attr), s.get(attr, p)
                    if d is None:
                        c.ok = True
                    elif d[1] and d[1] != label:
                        c.hits.append((path, [d[2], f.evidence], d[1]))
                        s = s.put(attr, (p, "", ""))  # sinaliza uma vez por caminho
            elif kind == "emotion":
                old = s.get("upset", p)
                if f.valence == "negative":
                    if f.intensity == "strong":
                        s = s.put("upset", (p, label, f.emotion, f.evidence))
                else:
                    if old and old[1] != label:
                        self._check(label, p, "mood").hits.append((path, [old[3], f.evidence], (old[1], old[2], f.emotion)))
                    s = s.drop("upset", p)
        return s

    def _run(self, body: list[Stmt], s: State, label: str, path: tuple):
        """Executa um bloco; devolve (saltos, estados que chegam ao fim do bloco)."""
        jumps, live = [], [s]
        for st in body:
            nxt = []
            for cur in live:
                cur = self._apply(st.line, cur, label, path)
                if st.kind == "return":
                    continue
                if st.kind == "jump":
                    jumps.append((st.target, cur))
                elif st.kind == "set":
                    nxt.append(replace(cur, flags=self._assign(st, dict(cur.flags))))
                elif st.kind in ("menu", "if"):
                    open_ = st.kind == "if"
                    for _, cond, sub, line in st.branches:
                        val = True
                        if cond:
                            try:
                                val = bool(evaluate(cond, dict(cur.flags)))
                            except Unknown:
                                val = None
                        if val is False:
                            continue
                        entry = self._apply(line, cur, label, path) if st.kind == "menu" else cur
                        j, rest = self._run(sub, entry, label, path)
                        jumps += j
                        nxt += rest
                        if st.kind == "if" and val is True:
                            open_ = False
                            break
                    if open_:
                        nxt.append(cur)
                else:
                    nxt.append(cur)
            live = list(dict.fromkeys(nxt))
        return jumps, live

    @staticmethod
    def _assign(st: Stmt, flags: dict) -> tuple:
        try:
            val = evaluate(st.expr, flags)
            if st.op != "=":
                cur = flags.get(st.var, Unknown)
                val = Unknown if cur is Unknown else cur + val if st.op == "+=" else cur - val
        except (Unknown, TypeError):
            val = Unknown
        flags[st.var] = val
        return _sorted_flags(flags)

    def check(self) -> list[Alert]:
        flags: dict = {}
        for k, v in self.script.defaults.items():
            try:
                flags[k] = evaluate(v, flags)
            except Unknown:
                flags[k] = Unknown
        first = (self.script.start, State(flags=_sorted_flags(flags)))
        queue, seen = deque([(first, (self.script.start,))]), {first}
        while queue:
            (label, s), path = queue.popleft()
            jumps, _ = self._run(self.script.passages[label].body, s, label, path)
            for target, ns in jumps:
                if target not in self.script.passages:
                    continue
                # a emoção só vale para a passagem imediatamente seguinte
                ns = replace(ns, upset=tuple(u for u in ns.upset if u[1] == label))
                key = (target, ns)
                if key in seen:
                    continue
                if len(seen) >= MAX_STATES:
                    self.truncated = True
                    continue
                seen.add(key)
                queue.append((key, path + (target,)))
        return self._alerts()

    def _alerts(self) -> list[Alert]:
        uniq: dict[str, Alert] = {}
        for (node, who, kind), c in self.checks.items():
            if not c.hits:
                continue
            path, ev, origin = min(c.hits, key=lambda h: len(h[0]))
            some = " em parte dos caminhos" if c.ok else ""
            if kind == "dead":
                cat, msg = ("E9" if c.ok else "E6"), f"{who} morre em '{origin}'{some} e está presente em '{node}'."
            elif kind == "away":
                cat, msg = ("E9" if c.ok else "E7"), f"{who} parte em '{origin}'{some} e aparece em '{node}' sem ter voltado."
            elif kind == "assumed_dead":
                if not c.ok:  # morte anterior à história
                    continue
                cat, msg = "E9", f"'{node}' trata {who} como morto, mas há caminho em que continua vivo."
            elif kind == "mood":
                cat, msg = "E8", f"{who} vai de {origin[1]} em '{origin[0]}' para {origin[2]} em '{node}' sem explicação."
            else:
                # sem nenhuma obtenção na história, o mais provável é objeto do cenário ou de ofício
                if who not in self.obtainable:
                    continue
                cat, msg = "E10", f"'{who}' é usado em '{node}'" + (
                    ", mas há caminho em que não foi obtido." if c.ok else " sem ter sido obtido antes.")
            a = Alert(cat, node, msg, who, list(path), ev)
            uniq.setdefault(a.id, a)
        return list(uniq.values())


def check(script: Script, states: dict[str, PassageState]) -> list[Alert]:
    return StateChecker(script, states).check()
