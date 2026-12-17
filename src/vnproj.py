"""Lê projetos (.vnproj) da engine no-code do TCC, traduzindo o grafo de cenas para o
subconjunto do Ren'Py que o parser entende.

Cena vira label, opção vira menu + jump, nextSceneId vira jump, e cena sem continuação é
final. Opção sem destino fica em aberto e destino apagado vira salto para uma cena que não
existe: a engine trata os dois casos como fim da história, mas o verificador avisa (E2).
Imagens, expressões e quem está no palco sem falar ficam de fora.
"""
from __future__ import annotations

import json
import re
import unicodedata


def _slug(text: str) -> str:
    return re.sub(r"\W+", "_", unicodedata.normalize("NFC", text).lower()).strip("_")


def _quote(text: str) -> str:
    text = re.sub(r'"([^"]*)"', r"“\1”", " ".join(text.split())).replace('"', "”")
    return '"' + text.replace("\\", "\\\\") + '"'


def to_rpy(source: str) -> str:
    """Levanta ValueError se o texto não for um projeto da engine."""
    try:
        story = json.loads(source)["story"]
        scenes, start = story["scenes"], story["startSceneId"]
        if start not in {s["id"] for s in scenes}:
            raise ValueError("a cena inicial do projeto não existe")
        return _convert(scenes, start)
    except json.JSONDecodeError as exc:
        raise ValueError("o arquivo não é um projeto válido da engine") from exc
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError(f"o projeto não tem o formato esperado da engine ({exc})") from exc


def _convert(scenes: list[dict], start: str) -> str:
    labels: dict[str, str] = {}
    used = {"start", "cena_apagada", "escolha_sem_opcoes"}
    for s in scenes:
        base = name = _slug(s["title"]) or "cena"
        n = 2
        while name in used:
            name, n = f"{base}_{n}", n + 1
        used.add(name)
        labels[s["id"]] = name
    labels[start] = "start"

    out, speakers = [], {}
    for s in scenes:
        out += ["", f"label {labels[s['id']]}:"]
        for e in s["dialogue"]:
            if e["type"] == "choice":
                if e["text"].strip():
                    out.append(f"    {_quote(e['text'])}")
                if not e["options"]:
                    out.append("    jump escolha_sem_opcoes")
                    break
                out.append("    menu:")
                for o in e["options"]:
                    out.append(f"        {_quote(o['text'])}:")
                    if o["targetSceneId"]:
                        out.append(f"            jump {labels.get(o['targetSceneId'], 'cena_apagada')}")
                break  # na engine, a escolha encerra a cena
            if e["text"].strip():
                who = e["speakerId"]
                if who and who not in speakers:
                    speakers[who] = f"p{len(speakers) + 1}"
                out.append("    " + (f"{speakers[who]} " if who else "") + _quote(e["text"]))
        else:
            target = s.get("nextSceneId")
            out.append(f"    jump {labels.get(target, 'cena_apagada')}" if target else "    return")

    defines = []
    for who, var in speakers.items():
        name = re.sub(r"[-_\"']+", " ", who).strip()
        defines.append(f'define {var} = Character("{name[:1].upper() + name[1:]}")')
    return "\n".join(defines + out) + "\n"
