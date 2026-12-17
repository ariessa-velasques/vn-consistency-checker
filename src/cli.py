"""Linha de comando: `check` para um script, `evaluate` para o corpus."""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .alerts import CATEGORIES, STRUCTURAL
from .evaluate import write_outputs
from .llm import LLM, ROOT, LLMError
from .parser import ParseError
from .pipeline import MODES, run

console = Console()


def _llm(args, model: str) -> LLM:
    return LLM(model, args.effort, args.backend, args.rep, args.offline)


def _show(res: dict) -> None:
    g = res["graph"]
    console.print(f"\n[bold]{res['script']}[/]  {len(g['nodes'])} passagens, {len(g['edges'])} saltos · {MODES[res['mode']]}"
                  + (f" · {res['model']}" if res["model"] else ""))
    if not res["alerts"]:
        console.print("[green]Nenhuma inconsistência encontrada.[/]\n")
        return
    for a in res["alerts"]:
        body = a["message"]
        if a["path"]:
            body += f"\n[dim]caminho:[/] {' → '.join(a['path'])}"
        for e in a["evidence"]:
            body += f"\n[dim]trecho:[/] “{e}”"
        color = "cyan" if a["category"] in STRUCTURAL else "magenta"
        console.print(Panel(body, title=f"[bold]{a['category']}[/] {CATEGORIES[a['category']]}", title_align="left", border_style=color))
    console.print(f"{len(res['alerts'])} ponto(s) para revisar. A decisão é da autora.\n")


def cmd_check(args) -> None:
    res = run(args.script, args.mode, _llm(args, args.model))
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        _show(res)


def cmd_evaluate(args) -> None:
    folder = Path(args.corpus)
    scripts = sorted(folder.glob("*.rpy"))
    gold = ROOT / "corpus" / "gold" if folder.name == "scripts" else folder
    systems = [(m, mod) for m in args.modes for mod in (args.models if m != "structural" else [None])]
    results: dict[str, list[dict]] = {}
    with ThreadPoolExecutor(args.workers) as pool:
        for mode, model in systems:
            name = mode if model is None else f"{mode}@{model}" + (f"#r{args.rep}" if args.rep > 1 else "")
            results[name] = list(pool.map(lambda p: run(p, mode, _llm(args, model) if model else None), scripts))
            out = Path(args.out) / "runs" / name.replace("@", "__").replace("#", "_")
            out.mkdir(parents=True, exist_ok=True)
            for r in results[name]:
                (out / f"{Path(r['script']).stem}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
            console.print(f"[green]ok[/] {name}")
    summaries = write_outputs(results, Path(args.out), gold)
    t = Table(title=f"{len(scripts)} scripts")
    for c in ("Sistema", "P", "R", "F1", "F1 estado", "FP/script", "US$/script", "s/script"):
        t.add_column(c, justify="left" if c == "Sistema" else "right")
    for name, s in summaries.items():
        o, e = s["overall"]["Todas"], s["overall"]["De estado (E6–E10)"]
        t.add_row(name, f"{o['precision']:.2f}", f"{o['recall']:.2f}", f"{o['f1']:.2f}", f"{e['f1']:.2f}",
                  f"{s['dismissed_per_script']:.2f}", f"{s['cost_per_script']:.4f}", f"{s['latency_per_script_s']:.1f}")
    console.print(t)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="python -m src.cli", description=__doc__)
    sub = ap.add_subparsers(required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--effort", default="low", help="nível de esforço do modelo")
    common.add_argument("--backend", choices=["claude-cli", "api"], default="claude-cli")
    common.add_argument("--rep", type=int, default=1, help="número da repetição (muda a chave do cache)")
    common.add_argument("--offline", action="store_true", help="só usa respostas do cache")

    c = sub.add_parser("check", parents=[common], help="verifica um script")
    c.add_argument("script")
    c.add_argument("--mode", choices=MODES, default="few_shot")
    c.add_argument("--model", default="claude-opus-5-5")
    c.add_argument("--json", action="store_true")
    c.set_defaults(fn=cmd_check)

    e = sub.add_parser("evaluate", parents=[common], help="avalia o corpus inteiro")
    e.add_argument("--all", action="store_true", help="mantido por clareza; o corpus inteiro é o padrão")
    e.add_argument("--modes", nargs="+", choices=MODES, default=list(MODES))
    e.add_argument("--models", nargs="+", default=["claude-opus-5-5"])
    e.add_argument("--corpus", default=str(ROOT / "corpus" / "scripts"))
    e.add_argument("--out", default=str(ROOT / "results"))
    e.add_argument("--workers", type=int, default=6)
    e.set_defaults(fn=cmd_evaluate)

    args = ap.parse_args()
    try:
        args.fn(args)
    except (LLMError, ParseError, FileNotFoundError) as exc:
        console.print(f"[red]Erro:[/] {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
