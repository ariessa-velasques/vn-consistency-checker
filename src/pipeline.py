"""Executa um dos sistemas comparados sobre um script."""
from __future__ import annotations

from pathlib import Path

from . import checker_state, checker_structural
from .extractor import direct, extract
from .llm import LLM
from .parser import parse_file

MODES = {
    "structural": "Baseline estrutural",
    "direct": "LLM direto (sem grafo)",
    "zero_shot": "Grafo + LLM zero-shot",
    "few_shot": "Grafo + LLM few-shot",
}


def run(path: str | Path, mode: str, llm: LLM | None = None) -> dict:
    script = parse_file(path)
    stats: dict = {"requests": 0, "invalid_json": 0, "facts": 0, "ungrounded": 0}
    states = {}
    if mode == "structural":
        alerts = checker_structural.check(script)
    elif mode == "direct":
        alerts = direct(script, llm, stats)
    else:
        states = extract(script, llm, mode, stats)
        alerts = checker_structural.check(script) + checker_state.check(script, states)
    calls = llm.calls if llm and mode != "structural" else []
    return {
        "script": script.name,
        "mode": mode,
        "model": llm.model if calls else None,
        "effort": llm.effort if calls else None,
        "rep": llm.rep if calls else 1,
        "alerts": [a.to_dict() for a in alerts],
        "stats": stats | {
            "calls": len(calls),
            "input_tokens": sum(c["input_tokens"] for c in calls),
            "output_tokens": sum(c["output_tokens"] for c in calls),
            "cost_usd": sum(c["cost_usd"] for c in calls),
            "latency_s": sum(c["latency_s"] for c in calls),
            "models_used": sorted({m for c in calls for m in c.get("models_used", [])}),
            "dates": sorted({c["date"][:10] for c in calls}),
        },
        "graph": script.graph(),
        "states": {k: v.model_dump() for k, v in states.items()},
    }
