"""Baseline sem LLM: só o grafo e as flags explícitas (E1 a E5)."""
from __future__ import annotations

import networkx as nx

from .alerts import Alert
from .parser import Script, Stmt, build_graph, names_in, walk


def to_networkx(graph: dict) -> nx.DiGraph:
    g = nx.DiGraph()
    g.add_nodes_from(graph["nodes"])
    g.add_edges_from((e["from"], e["to"]) for e in graph["edges"] if e["to"] in graph["nodes"])
    return g


def check(script: Script) -> list[Alert]:
    graph = build_graph(script)
    nodes, g, start = graph["nodes"], to_networkx(graph), graph["start"]
    reachable = nx.descendants(g, start) | {start}
    endings = [n for n, d in nodes.items() if d["is_ending"]]
    out: list[Alert] = []

    for n in endings:
        if n not in reachable:
            out.append(Alert("E1", n, f"O final '{n}' não é alcançado por nenhum caminho a partir do início.", n))

    for n, d in nodes.items():
        missing = sorted({e["to"] for e in graph["edges"] if e["from"] == n and e["to"] not in nodes})
        if missing:
            out.append(Alert("E2", n, f"'{n}' salta para '{missing[0]}', que não existe.", n, _path(g, start, n)))
        elif d["falls_through"]:
            out.append(Alert("E2", n, f"'{n}' tem um fluxo que termina sem destino e sem ser final.", n, _path(g, start, n)))

    for comp in nx.strongly_connected_components(g):
        cyclic = len(comp) > 1 or any(g.has_edge(n, n) for n in comp)
        region = set().union(*(nx.descendants(g, n) | {n} for n in comp))
        # região que só gira em si mesma; becos sem saída já são E2
        leaks = any(nodes[n]["is_ending"] or nodes[n]["falls_through"] for n in region)
        if cyclic and region == comp and not leaks and comp & reachable:
            members = sorted(comp, key=lambda n: nodes[n]["line"])
            out.append(Alert("E3", members[0], f"O ciclo {' → '.join(members)} nunca chega a um final.",
                             ",".join(members), _path(g, start, members[0])))

    checked = {v for d in nodes.values() for v in d["flag_checks"]}
    for s_label, p in script.passages.items():
        for var in nodes[s_label]["flag_sets"]:
            if var not in checked and not any(a.category == "E4" and a.subject == var for a in out):
                line = next(s.line for s in walk(p.body) if s.kind == "set" and s.var == var)
                out.append(Alert("E4", s_label, f"A flag '{var}' é definida (linha {line}) mas nunca é checada.", var))

    out += _undefined_flags(script, g, start)
    return out


def _path(g: nx.DiGraph, start: str, node: str) -> list[str]:
    try:
        return nx.shortest_path(g, start, node)
    except nx.NetworkXNoPath:
        return [node]


def _undefined_flags(script: Script, g: nx.DiGraph, start: str) -> list[Alert]:
    """E5: análise de atribuição definitiva (interseção das flags ao longo dos caminhos)."""
    entry: dict[str, frozenset] = {start: frozenset(script.defaults)}
    found: dict[tuple[str, str], Alert] = {}
    work = [start]

    def run(body: list[Stmt], label: str, have: frozenset) -> frozenset | None:
        for s in body:
            if s.kind == "set":
                have |= {s.var}
            elif s.kind == "return":
                return None
            elif s.kind == "jump":
                if s.target in script.passages:
                    old = entry.get(s.target)
                    new = have if old is None else old & have
                    if new != old:
                        entry[s.target] = new
                        work.append(s.target)
                return None
            elif s.branches:
                for _, cond, _, line in s.branches:
                    for var in sorted(names_in(cond) - have) if cond else []:
                        found.setdefault((label, var), Alert(
                            "E5", label, f"A condição da linha {line} lê '{var}', que pode não ter sido definida.",
                            var, _path(g, start, label), [cond]))
                outs = [run(b, label, have) for _, _, b, _ in s.branches]
                if s.kind == "if" and s.branches[-1][1] is not None:
                    outs.append(have)
                outs = [o for o in outs if o is not None]
                if not outs:
                    return None
                have = frozenset.intersection(*outs)
        return have

    while work:
        label = work.pop()
        run(script.passages[label].body, label, entry[label])
    return list(found.values())
