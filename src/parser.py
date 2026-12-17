"""Parser de um subconjunto do Ren'Py: .rpy -> árvore de comandos + grafo de passagens."""
from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from pathlib import Path

from .vnproj import to_rpy

LABEL = re.compile(r"^label\s+(\w+)\s*:$")
DEFINE = re.compile(r"^define\s+(\w+)\s*=\s*Character\(\s*[\"'](.+?)[\"'].*\)$")
DEFAULT = re.compile(r"^default\s+(\w+)\s*=\s*(.+)$")
JUMP = re.compile(r"^jump\s+(\w+)$")
ASSIGN = re.compile(r"^\$\s*(\w+)\s*(\+=|-=|=)\s*(.+)$")
IF = re.compile(r"^(if|elif)\s+(.+):$")
CHOICE = re.compile(r'^"((?:[^"\\]|\\.)*)"(?:\s+if\s+(.+))?\s*:$')
SAY = re.compile(r'^(?:(\w+)\s+)?"((?:[^"\\]|\\.)*)"$')


class ParseError(ValueError):
    pass


@dataclass
class Stmt:
    kind: str  # say | set | jump | return | menu | if
    line: int
    speaker: str | None = None
    text: str = ""
    var: str = ""
    op: str = ""
    expr: str = ""
    target: str = ""
    # menu: (texto, condição, bloco, linha) | if: (None, condição, bloco, linha)
    branches: list[tuple[str | None, str | None, list["Stmt"], int]] = field(default_factory=list)


@dataclass
class Passage:
    label: str
    line: int
    body: list[Stmt]
    source: list[tuple[int, str]]


@dataclass
class Script:
    name: str
    characters: dict[str, str]
    defaults: dict[str, str]
    passages: dict[str, Passage]
    start: str = "start"

    def graph(self) -> dict:
        return build_graph(self)


def _strip_comment(raw: str) -> str:
    out, quoted, prev = [], False, ""
    for ch in raw:
        if ch == '"' and prev != "\\":
            quoted = not quoted
        if ch == "#" and not quoted:
            break
        out.append(ch)
        prev = ch
    return "".join(out).rstrip()


def names_in(expr: str) -> set[str]:
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as exc:
        raise ParseError(f"condição inválida: {expr!r}") from exc
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}


def parse(source: str, name: str = "script") -> Script:
    if source.lstrip("\ufeff \r\n\t").startswith("{"):  # projeto da engine, em JSON
        try:
            source = to_rpy(source.lstrip("\ufeff"))
        except ValueError as exc:
            raise ParseError(f"{name}: {exc}") from exc
    lines = []
    for no, raw in enumerate(source.lstrip("﻿").splitlines(), 1):
        text = _strip_comment(raw.replace("\t", "    "))
        if text.strip():
            lines.append((no, len(text) - len(text.lstrip()), text.strip()))

    characters: dict[str, str] = {}
    defaults: dict[str, str] = {}
    passages: dict[str, Passage] = {}
    i = 0

    def fail(no: int, msg: str):
        raise ParseError(f"{name}, linha {no}: {msg}")

    def block(parent_indent: int) -> list[Stmt]:
        nonlocal i
        if i >= len(lines) or lines[i][1] <= parent_indent:
            return []
        indent, out = lines[i][1], []
        while i < len(lines) and lines[i][1] >= indent:
            no, ind, text = lines[i]
            if ind != indent:
                fail(no, "indentação inesperada")
            if m := JUMP.match(text):
                out.append(Stmt("jump", no, target=m[1]))
                i += 1
            elif text == "return":
                out.append(Stmt("return", no))
                i += 1
            elif m := ASSIGN.match(text):
                out.append(Stmt("set", no, var=m[1], op=m[2], expr=m[3]))
                i += 1
            elif text == "menu:":
                stmt = Stmt("menu", no)
                i += 1
                while i < len(lines) and lines[i][1] > indent:
                    cno, cind, ctext = lines[i]
                    if m := CHOICE.match(ctext):
                        i += 1
                        stmt.branches.append((m[1], m[2], block(cind), cno))
                    elif m := SAY.match(ctext):  # legenda do menu
                        out.append(Stmt("say", cno, speaker=m[1], text=m[2]))
                        i += 1
                    else:
                        fail(cno, f"opção de menu inválida: {ctext}")
                if not stmt.branches:
                    fail(no, "menu sem opções")
                out.append(stmt)
            elif (m := IF.match(text)) and m[1] == "if":
                stmt = Stmt("if", no)
                i += 1
                stmt.branches.append((None, m[2], block(indent), no))
                while i < len(lines) and lines[i][1] == indent:
                    eno, _, etext = lines[i]
                    em = IF.match(etext)
                    if em and em[1] == "elif":
                        i += 1
                        stmt.branches.append((None, em[2], block(indent), eno))
                    elif etext == "else:":
                        i += 1
                        stmt.branches.append((None, None, block(indent), eno))
                        break
                    else:
                        break
                out.append(stmt)
            elif m := SAY.match(text):
                out.append(Stmt("say", no, speaker=m[1], text=m[2]))
                i += 1
            else:
                fail(no, f"comando não suportado: {text}")
        return out

    while i < len(lines):
        no, ind, text = lines[i]
        if ind:
            fail(no, "comando fora de um label")
        if m := DEFINE.match(text):
            characters[m[1]] = m[2]
            i += 1
        elif m := DEFAULT.match(text):
            defaults[m[1]] = m[2]
            i += 1
        elif m := LABEL.match(text):
            if m[1] in passages:
                fail(no, f"label duplicado: {m[1]}")
            first = i
            i += 1
            body = block(ind)
            src = [(n, " " * max(0, d - 4) + t) for n, d, t in lines[first + 1 : i]]
            passages[m[1]] = Passage(m[1], no, body, src)
        else:
            fail(no, f"comando não suportado: {text}")
    if "start" not in passages:
        raise ParseError(f"{name}: falta o label 'start'")
    return Script(name, characters, defaults, passages)


def parse_file(path: str | Path) -> Script:
    path = Path(path)
    return parse(path.read_text(encoding="utf-8"), path.name)


def walk(body: list[Stmt]):
    for s in body:
        yield s
        for _, _, sub, _ in s.branches:
            yield from walk(sub)


def falls_through(body: list[Stmt]) -> bool:
    """True se algum fluxo chega ao fim do bloco sem jump/return."""
    for s in body:
        if s.kind in ("jump", "return"):
            return False
        if s.kind in ("menu", "if"):
            complete = s.kind == "menu" or s.branches[-1][1] is None
            if complete and not any(falls_through(b) for _, _, b, _ in s.branches):
                return False
    return True


def build_graph(script: Script) -> dict:
    nodes, edges = {}, []
    for label, p in script.passages.items():
        stmts = list(walk(p.body))
        checks = []
        for s in stmts:
            checks += [(c, ln) for _, c, _, ln in s.branches if c]
        nodes[label] = {
            "text": "\n".join(t for _, t in p.source),
            "speakers": sorted({script.characters.get(s.speaker, s.speaker) for s in stmts if s.kind == "say" and s.speaker}),
            "flag_sets": {s.var: s.expr for s in stmts if s.kind == "set"},
            "flag_checks": sorted({n for c, _ in checks for n in names_in(c)}),
            "is_ending": any(s.kind == "return" for s in stmts),
            "falls_through": falls_through(p.body),
            "line": p.line,
        }

        def visit(body, cond, choice):
            for s in body:
                if s.kind == "jump":
                    kind = "choice" if choice else "conditional" if cond else "jump"
                    edges.append({"from": label, "to": s.target, "type": kind, "condition": cond,
                                  "choice_text": choice, "line": s.line})
                for text, c, sub, _ in s.branches:
                    inner = c if s.kind == "menu" or c else "else"
                    joined = " and ".join(x for x in (cond, inner) if x) or None
                    visit(sub, joined, text or choice)

        visit(p.body, None, None)
    return {"nodes": nodes, "edges": edges, "start": script.start}
