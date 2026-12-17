"""Simplifica um roteiro real do Ren'Py para o subconjunto que o parser aceita.

python -m src.importar original.rpy simples.rpy

Mantém falas, escolhas, variáveis, condições e saltos, sem mudar o texto. Descarta imagem,
som, efeitos e código Python. Como no Ren'Py, a cena que termina sem destino continua na
seguinte. Um label longo é dividido nos comandos `scene` do primeiro nível, que marcam
mudança de cenário. `while` é tratado como um `if`.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from .parser import ASSIGN, ParseError, falls_through, names_in, parse

STR = r'"(?:[^"\\]|\\.)*"'
DEFINE = re.compile(rf"^define\s+(\w+)\s*=\s*Character\s*\(\s*(?:_\()?\s*([\"'])(.*?)\2")
LABEL = re.compile(r"^label\s+(\w+)\s*(?:\(.*\))?:$")
MENU = re.compile(r"^menu(?:\s+(\w+))?\s*:$")
TWO = re.compile(rf"^({STR})\s*({STR})")
SAY = re.compile(rf"^(?:(\w+)(?:\s+\w+)*)?\s*({STR})")
OPTION = re.compile(rf"^({STR})\s*(?:if\s+(.+?))?\s*:$")
COND = re.compile(r"^(if|elif|while)\s*(.+?)\s*:$")
MEDIA = {"show", "scene", "hide", "play", "stop", "queue", "voice", "with", "image", "window", "pause", "transform", "style", "screen", "nvl"}
Node = tuple[str, list]


def _logical(source: str) -> list[tuple[int, str]]:
    """Junta falas escritas em várias linhas e tira comentários."""
    out, buf, indent, quoted = [], "", 0, False
    for raw in source.lstrip("﻿").splitlines():
        raw = raw.replace("\t", "    ")
        if not quoted:
            buf, indent = "", len(raw) - len(raw.lstrip())
        else:
            buf += " "
        prev = ""
        for ch in raw.strip():
            if ch == '"' and prev != "\\":
                quoted = not quoted
            if ch == "#" and not quoted:
                break
            buf += ch
            prev = ch
        if not quoted and buf.strip():
            out.append((indent, buf.strip()))
    return out


def _tree(lines: list[tuple[int, str]], i: int, indent: int) -> tuple[list[Node], int]:
    out: list[Node] = []
    while i < len(lines) and lines[i][0] >= indent:
        ind, text = lines[i]
        i += 1
        kids: list[Node] = []
        if i < len(lines) and lines[i][0] > ind:
            kids, i = _tree(lines, i, lines[i][0])
        out.append((text, kids))
    return out, i


def _clean(quoted: str) -> str:
    return re.sub(r"\{[^}]*\}", "", quoted)


class _Emitter:
    def __init__(self) -> None:
        self.extra: dict[str, str] = {}  # personagens citados só pelo nome

    def emit(self, nodes: list[Node], pad: str) -> list[str]:
        out: list[str] = []
        for text, kids in nodes:
            word = re.match(r"\w*", text)[0]
            if m := MENU.match(text):
                body, options = [], []
                for t, k in kids:
                    if o := OPTION.match(t):
                        cond = f" if {o[2]}" if o[2] else ""
                        options += [f"{pad}    {_clean(o[1])}{cond}:"] + self.emit(k, pad + " " * 8)
                    else:
                        body += self.emit([(t, k)], pad)
                out += body + [f"{pad}menu:"] + options
            elif m := COND.match(text):
                names_in(m[2])
                out += [f"{pad}{'if' if m[1] == 'while' else m[1]} {m[2]}:"] + self.emit(kids, pad + "    ")
            elif text == "else:":
                out += [f"{pad}else:"] + self.emit(kids, pad + "    ")
            elif text == "return" or re.match(r"^jump\s+\w+$", text):
                out.append(pad + text)
            elif text.startswith("$"):
                if m := ASSIGN.match(text):
                    out.append(f"{pad}$ {m[1]} {m[2]} {m[3]}")
            elif word in MEDIA or text == "pass":
                continue
            elif m := TWO.match(text):
                name = m[1][1:-1]
                out.append(f"{pad}{self.extra.setdefault(name, f'x{len(self.extra) + 1}')} {_clean(m[2])}")
            elif m := SAY.match(text):
                out.append(pad + (f"{m[1]} " if m[1] and m[1] != "extend" else "") + _clean(m[2]))
            else:
                raise ParseError(f"não sei ler: {text[:80]}")
        return out


def convert(source: str) -> str:
    nodes, _ = _tree(_logical(source), 0, 0)
    head, passages, em = [], [], _Emitter()
    for text, kids in nodes:
        if m := LABEL.match(text):
            base, n = m[1], 1
            passages.append((base, []))
            for t, k in kids:
                named = MENU.match(t)
                if named and named[1]:
                    passages.append((named[1], []))
                elif re.match(r"^scene\b", t) and passages[-1][1]:
                    n += 1
                    passages.append((f"{base}_{n}", []))
                elif re.match(r"^scene\b", t):
                    continue
                passages[-1][1].append((t, k))
        elif passages:
            passages[-1][1].append((text, kids))
        elif m := DEFINE.match(text):
            head.append(f'define {m[1]} = Character("{m[3]}")')
        elif text.startswith("default "):
            head.append(text)
        elif text.startswith("init"):
            head += [f"default {m[1]} = {m[2]}" for t, _ in kids if (m := re.match(r"^(\w+)\s*=\s*(.+)$", t))]
    bodies = [(name, em.emit(body, "    ")) for name, body in passages]
    head += [f'define {var} = Character("{name}")' for name, var in em.extra.items()]

    def join(bs):
        return "\n".join(head + [x for name, b in bs for x in ["", f"label {name}:", *b]]) + "\n"

    script = parse(join(bodies))
    for i, (name, body) in enumerate(bodies):
        if falls_through(script.passages[name].body):
            body.append(f"    jump {bodies[i + 1][0]}" if i + 1 < len(bodies) else "    return")
    return join(bodies)


if __name__ == "__main__":
    src, dst = map(Path, sys.argv[1:3])
    dst.write_text(convert(src.read_text(encoding="utf-8-sig")), encoding="utf-8", newline="\n")
    print(dst)
