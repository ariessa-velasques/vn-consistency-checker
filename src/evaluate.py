"""Compara os cartões emitidos com o gabarito e calcula as métricas."""
from __future__ import annotations

import json
import random
from collections import Counter
from pathlib import Path

import pandas as pd

from .alerts import CATEGORIES, STATE, STRUCTURAL
from .llm import ROOT

GOLD = ROOT / "corpus" / "gold"


def load_gold(stem: str, folder: Path = GOLD) -> dict:
    return json.loads((folder / f"{stem}.json").read_text(encoding="utf-8"))


def match(alerts: list[dict], errors: list[dict]) -> tuple[list, list, list]:
    """Casamento um para um: mesma categoria e mesmo nó (ou nó alternativo anotado)."""
    left, tp, fp = list(errors), [], []
    for a in alerts:
        cand = [e for e in left if e["category"] == a["category"] and a["node"] in [e["node"], *e.get("alt_nodes", [])]]
        if cand:
            # entre erros iguais no mesmo nó, prefere o que cita o mesmo sujeito
            subj = a.get("subject", "").casefold()
            best = max(cand, key=lambda e: bool(subj) and subj in (e.get("subject", "") + e["description"]).casefold())
            left.remove(best)
            tp.append((a, best))
        else:
            fp.append(a)
    return tp, fp, left


def prf(tp: int, fp: int, fn: int) -> dict:
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p + r else 0.0}


def _bootstrap(per_script: list[tuple[int, int, int]], n: int = 2000) -> tuple[float, float]:
    """IC de 95% do F1 micro, reamostrando scripts."""
    rng = random.Random(42)
    vals = sorted(prf(*map(sum, zip(*rng.choices(per_script, k=len(per_script)))))["f1"] for _ in range(n))
    return vals[int(0.025 * n)], vals[int(0.975 * n)]


def score(results: list[dict], gold_dir: Path = GOLD) -> tuple[list[dict], dict, list[dict]]:
    """Devolve (linhas por categoria/grupo, resumo, lista de acertos e erros)."""
    counts = {c: Counter() for c in CATEGORIES}
    groups = {"Todas": list(CATEGORIES), "Estruturais (E1–E5)": STRUCTURAL, "De estado (E6–E10)": STATE}
    per = {g: [] for g in groups}
    detail, trap_hits, traps, clean_fp, clean = [], 0, 0, 0, 0
    for r in results:
        gold = load_gold(Path(r["script"]).stem, gold_dir)
        tp, fp, fn = match(r["alerts"], gold["errors"])
        local = {c: Counter() for c in CATEGORIES}
        for a, e in tp:
            local[a["category"]]["tp"] += 1
        for a in fp:
            local[a["category"]]["fp"] += 1
            detail.append({"script": r["script"], "kind": "FP", "category": a["category"], "node": a["node"], "text": a["message"]})
        for e in fn:
            local[e["category"]]["fn"] += 1
            detail.append({"script": r["script"], "kind": "FN", "category": e["category"], "node": e["node"], "text": e["description"]})
        for c in CATEGORIES:
            counts[c].update(local[c])
        for g, cats in groups.items():
            per[g].append(tuple(sum(local[c][k] for c in cats) for k in ("tp", "fp", "fn")))
        for t in gold.get("intentional_non_errors", []):
            traps += 1
            trap_hits += any(a["node"] == t["node"] and a["category"] == t.get("looks_like", a["category"]) for a in fp)
        if not gold["errors"]:
            clean += 1
            clean_fp += len(fp)
    rows = [{"group": c, "name": CATEGORIES[c], **prf(k["tp"], k["fp"], k["fn"])} for c, k in counts.items()]
    for g in groups:
        lo, hi = _bootstrap(per[g])
        rows.append({"group": g, "name": g, **prf(*map(sum, zip(*per[g]))), "f1_lo": lo, "f1_hi": hi})
    n = len(results)
    tot = Counter()
    for r in results:
        tot.update({k: v for k, v in r["stats"].items() if isinstance(v, (int, float))})
    summary = {
        "scripts": n,
        "dismissed_per_script": sum(k["fp"] for k in counts.values()) / n,
        "traps": traps, "trap_alerts": trap_hits,
        "clean_scripts": clean, "clean_fp": clean_fp,
        "cost_usd": tot["cost_usd"], "cost_per_script": tot["cost_usd"] / n,
        "latency_per_script_s": tot["latency_s"] / n,
        "input_tokens": int(tot["input_tokens"]), "output_tokens": int(tot["output_tokens"]), "calls": int(tot["calls"]),
        "invalid_json_rate": tot["invalid_json"] / tot["requests"] if tot["requests"] else 0.0,
        "ungrounded_rate": tot["ungrounded"] / tot["facts"] if tot["facts"] else 0.0,
        "dates": sorted({d for r in results for d in r["stats"]["dates"]}),
        "models_used": sorted({m for r in results for m in r["stats"]["models_used"]}),
    }
    return rows, summary, detail


def write_outputs(all_results: dict[str, list[dict]], out: Path = ROOT / "results", gold_dir: Path = GOLD) -> dict:
    metrics, summaries, details = [], {}, []
    for system, results in all_results.items():
        rows, summary, detail = score(results, gold_dir)
        first = results[0]
        meta = {"mode": first["mode"], "model": first["model"], "effort": first["effort"], "rep": first["rep"]}
        metrics += [{"system": system, **meta, **r} for r in rows]
        summaries[system] = {**meta, **summary, "overall": {r["group"]: r for r in rows if "f1_lo" in r}}
        details += [{"system": system, **d} for d in detail]
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(metrics).round(4).to_csv(out / "metrics.csv", index=False, encoding="utf-8")
    pd.DataFrame(details, columns=["system", "script", "kind", "category", "node", "text"]).to_csv(
        out / "errors.csv", index=False, encoding="utf-8")
    (out / "summary.json").write_text(json.dumps(summaries, ensure_ascii=False, indent=2), encoding="utf-8")
    return summaries
