"""Teste exploratório de escala: os mesmos roteiros reunidos em arquivos maiores.

Cada arquivo tem um menu inicial que leva a k histórias independentes, com rótulos,
flags e personagens renomeados. Os erros e o gabarito são os mesmos; só muda quanto
texto o modelo precisa acompanhar de uma vez.
"""
from __future__ import annotations

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .evaluate import load_gold, score
from .llm import LLM, ROOT
from .parser import parse_file, walk
from .pipeline import run

OUT = ROOT / "corpus" / "escala"
SIZES = [1, 3, 9, 18]


def merge(paths: list[Path], folder: Path, name: str) -> None:
    heads, bodies, choices = [], [], []
    gold = {"script": f"{name}.rpy", "title": name, "genre": "", "errors": [], "intentional_non_errors": []}
    for i, p in enumerate(paths, 1):
        pre, script = f"c{i:02d}_", parse_file(p)
        names = set(script.passages) | set(script.characters) | set(script.defaults)
        for ps in script.passages.values():
            for s in walk(ps.body):
                names |= {s.var, s.target} - {""}
        for e in parse_file(p).graph()["nodes"].values():
            names |= set(e["flag_checks"])
        rx = re.compile(r'"(?:[^"\\]|\\.)*"|\b(?:' + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")\b")
        text = rx.sub(lambda m: m[0] if m[0][0] == '"' else pre + m[0], p.read_text(encoding="utf-8"))
        for line in text.splitlines():
            (heads if re.match(r"(define|default)\b", line) else bodies).append(line)
        choices.append(f'        "Capítulo {i}":\n            jump {pre}start')
        g = load_gold(p.stem)
        for key in ("errors", "intentional_non_errors"):
            gold[key] += [{**e, "node": pre + e["node"], "alt_nodes": [pre + n for n in e.get("alt_nodes", [])]} for e in g[key]]
    folder.mkdir(parents=True, exist_ok=True)
    start = "label start:\n    menu:\n" + "\n".join(choices)
    (folder / f"{name}.rpy").write_text("\n".join(heads) + "\n\n" + start + "\n\n" + "\n".join(bodies) + "\n", encoding="utf-8")
    (folder / f"{name}.json").write_text(json.dumps(gold, ensure_ascii=False, indent=1), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["claude-opus-5-5", "claude-haiku-5-5"])
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    paths = sorted((ROOT / "corpus" / "scripts").glob("*.rpy"))
    for k in SIZES[1:]:
        for j in range(0, len(paths), k):
            merge(paths[j : j + k], OUT / f"k{k:02d}", f"k{k:02d}_{j // k + 1}")
    rows = []
    with ThreadPoolExecutor(8) as pool:
        for k in SIZES:
            folder = OUT / f"k{k:02d}" if k > 1 else ROOT / "corpus" / "scripts"
            gold = folder if k > 1 else ROOT / "corpus" / "gold"
            files = sorted(folder.glob("*.rpy"))
            size = sum(len(parse_file(f).passages) for f in files) / len(files)
            base = [run(f, "structural") for f in files]
            m, _, _ = score(base, gold)
            assert next(r for r in m if r["group"] == "Estruturais (E1–E5)")["f1"] == 1.0, "junção alterou a estrutura"
            for model in a.models:
                for rep in range(1, a.reps + 1):
                    res = list(pool.map(lambda f: run(f, "direct", LLM(model, rep=rep, offline=a.offline)), files))
                    m, s, _ = score(res, gold)
                    m = {r["group"]: r for r in m}
                    rows.append({"stories": k, "passages": round(size, 1), "model": model, "rep": rep,
                                 **{x: m["Todas"][x] for x in ("tp", "fp", "fn", "precision", "recall", "f1")},
                                 "f1_state": m["De estado (E6–E10)"]["f1"], "cost_usd": s["cost_usd"]})
                    r = rows[-1]
                    print(f"k={k:2} {model} r{rep} P={r['precision']:.2f} R={r['recall']:.2f} F1={r['f1']:.3f} US${r['cost_usd']:.3f}", flush=True)
    (ROOT / "results" / "scale.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
