"""Gera docs/index.html e docs/data.js a partir de results/ e corpus/.

Tabelas e gráficos saem dos resultados; os três números de destaque, escritos em
textos.json, são conferidos contra eles antes de gerar a página.
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

import pandas as pd

from .alerts import CATEGORIES, STATE
from .evaluate import load_gold
from .llm import ROOT
from .parser import parse_file
from .pipeline import MODES

REPO = "https://github.com/ariessa-velasques/vn-consistency-checker"
DOCS = ROOT / "docs"
ORDER = ["structural", "direct", "zero_shot", "few_shot"]
esc = html.escape


def br(x: float, nd: int = 2) -> str:
    return f"{x:.{nd}f}".replace(".", ",")


def load_runs(model: str) -> dict[str, dict[str, dict]]:
    out = {}
    for mode in ORDER:
        folder = ROOT / "results" / "runs" / (mode if mode == "structural" else f"{mode}__{model}")
        out[mode] = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(folder.glob("*.json"))}
    return out


def demo_data(runs: dict, start: str) -> dict:
    scripts = []
    for path in sorted((ROOT / "corpus" / "scripts").glob("*.rpy")):
        gold = load_gold(path.stem)
        scripts.append({"id": path.stem, "title": gold["title"], "genre": gold["genre"],
                        "graph": parse_file(path).graph(),
                        "runs": {m: {"alerts": runs[m][path.stem]["alerts"]} for m in ORDER if path.stem in runs[m]}})
    return {"modes": {m: MODES[m] for m in ORDER}, "categories": CATEGORIES, "start": start, "scripts": scripts}


def example(runs: dict, stem: str, category: str) -> str:
    alert = next(a for a in runs["few_shot"][stem]["alerts"] if a["category"] == category)
    script = parse_file(ROOT / "corpus" / "scripts" / f"{stem}.rpy")
    nodes = [n for n in script.passages if any(e in t for e in alert["evidence"] for _, t in script.passages[n].source)]
    code = []
    for n in nodes[:2]:
        code.append(f"label {n}:")
        for _, t in script.passages[n].source:
            line = esc(t, quote=False)
            for e in alert["evidence"]:
                line = line.replace(esc(e, quote=False), f"<b>{esc(e, quote=False)}</b>")
            code.append("    " + line)
        code.append("")
    quotes = "".join(f"<blockquote>“{esc(e)}”</blockquote>" for e in alert["evidence"])
    return (f'<div class="two" style="align-items:start"><div><h3>Entrada: trechos de “{esc(load_gold(stem)["title"])}”</h3>'
            f'<pre>{chr(10).join(code).rstrip()}</pre></div><div><h3>Saída: um cartão</h3><div class="cardx">'
            f'<h3>{CATEGORIES[category]}</h3><p>{esc(alert["message"])}</p>{quotes}'
            f'<p>Caminho: {esc(" → ".join(alert["path"]))}</p></div></div></div>')


def scale_table() -> str:
    df = pd.DataFrame(json.loads((ROOT / "results" / "scale.json").read_text(encoding="utf-8")))
    models = list(dict.fromkeys(df.model))
    head = "".join(f"<th class=num>{m}</th>" for m in models)
    rows = ""
    for (k, size), g in df.groupby(["stories", "passages"]):
        cells = ""
        for m in models:
            f = g[g.model == m].f1
            cells += f"<td class=num><b>{br(f.mean())}</b><br><small>{br(f.min())} a {br(f.max())}</small></td>"
        rows += f"<tr><td>{k} ({size:.0f} passagens)</td>{cells}</tr>"
    return f"<table><thead><tr><th>Histórias por arquivo</th>{head}</tr></thead><tbody>{rows}</tbody></table>"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-opus-5-5")
    a = ap.parse_args()
    texts = json.loads((ROOT / "src" / "site" / "textos.json").read_text(encoding="utf-8"))
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    metrics = pd.read_csv(ROOT / "results" / "metrics.csv")
    runs = load_runs(a.model)
    names = {m: m if m == "structural" else f"{m}@{a.model}" for m in ORDER}

    golds = [load_gold(p.stem) for p in sorted((ROOT / "corpus" / "scripts").glob("*.rpy"))]
    labels = sum(len(r["graph"]["nodes"]) for r in runs["structural"].values())
    cats = "".join(f"<tr><td>{c}</td><td>{n}</td><td class=num>{sum(e['category'] == c for g in golds for e in g['errors'])}</td></tr>"
                   for c, n in CATEGORIES.items())

    rows = []
    for system, s in summary.items():
        o, e = s["overall"]["Todas"], s["overall"]["De estado (E6–E10)"]
        label = MODES[s["mode"]] + (f"<br><small>{s['model']}</small>" if s["model"] else "")
        rows.append(f"<tr><td>{label}</td><td class=num>{br(o['precision'])}</td><td class=num>{br(o['recall'])}</td>"
                    f"<td class=num><b>{br(o['f1'])}</b><br><small>{br(o['f1_lo'])} a {br(o['f1_hi'])}</small></td>"
                    f"<td class=num>{br(e['f1'])}</td><td class=num>{br(s['dismissed_per_script'])}</td>"
                    f"<td class=num>{s['trap_alerts']} de {s['traps']}</td>"
                    f"<td class=num>{br(s['cost_per_script'], 3) if s['calls'] else '0'}</td>"
                    f"<td class=num>{br(s['latency_per_script_s'], 0) if s['calls'] else '<1'}</td></tr>")
    table = ("<table><thead><tr><th>Sistema</th><th class=num>Precisão</th><th class=num>Revocação</th><th class=num>F1 (IC 95%)</th>"
             "<th class=num>F1 em E6–E10</th><th class=num>Alarmes falsos por roteiro</th><th class=num>Alarmes em casos propositais</th>"
             "<th class=num>US$ por roteiro</th><th class=num>Segundos por roteiro</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>")

    for (shown, _), mode in zip(texts["bignums"], ["structural", "few_shot", "direct"]):
        o = summary[names[mode]]["overall"]["Todas"]
        assert shown == f"{o['tp']} de {o['tp'] + o['fn']}", f"destaque desatualizado: {shown}"

    groups = []
    for key, name in [("Estruturais (E1–E5)", "Estruturais (E1 a E5)")] + [(c, CATEGORIES[c]) for c in STATE]:
        cells = [metrics[(metrics.system == names[m]) & (metrics.group == key)].iloc[0] for m in ORDER]
        groups.append({"name": name, "v": [round(float(x.f1), 4) for x in cells],
                       "t": [f"{int(x.tp)} certos, {int(x.fp)} falsos, {int(x.fn)} perdidos" for x in cells]})

    s = summary[names["few_shot"]]
    video = ('<video controls preload="metadata" poster="poster.jpg"><source src="video.mp4" type="video/mp4">'
             '<track kind="captions" src="video.vtt" srclang="pt" label="Português"></video>') if (DOCS / "video.mp4").exists() else ""
    values = {
        "repo": REPO, "video": video, "example": example(runs, texts["example"][0], texts["example"][1]),
        "n_scripts": str(len(golds)), "n_labels": str(labels), "n_errors": str(sum(len(g["errors"]) for g in golds)),
        "n_clean": str(sum(not g["errors"] for g in golds)),
        "n_traps": str(sum(len(g["intentional_non_errors"]) for g in golds)),
        "models": ", ".join(f"<code>{m}</code>" for m in dict.fromkeys(x["model"] for x in summary.values() if x["model"])),
        "effort": s["effort"], "cli_note": texts["cli_note"], "dates": " e ".join(d[8:10] + "/" + d[5:7] + "/" + d[:4] for d in s["dates"]),
        "categories": f"<table><thead><tr><th>Cód.</th><th>Erro</th><th class=num>No corpus</th></tr></thead><tbody>{cats}</tbody></table>",
        "headline": texts["headline"], "headline_text": texts["headline_text"],
        "bignums": "".join(f"<div><b>{n}</b>{t}</div>" for n, t in texts["bignums"]),
        "table": table, "table_note": texts["table_note"],
        "scale": scale_table(), "scale_text": texts["scale_text"],
        "why": "".join(f"<div><h3>{t}</h3><p>{p}</p></div>" for t, p in texts["why"]),
        "limits": "".join(f"<div><h3>{t}</h3><p>{p}</p></div>" for t, p in texts["limits"]),
        "review_status": texts["review_status"],
        "chart": json.dumps({"systems": [MODES[m] for m in ORDER], "groups": groups}, ensure_ascii=False).replace("</", "<\\/"),
    }
    page = (ROOT / "src" / "site" / "index.html").read_text(encoding="utf-8")
    for k, v in values.items():
        page = page.replace("{{" + k + "}}", v)
    if "{{" in page:
        raise SystemExit("marcador sem valor: " + page[page.index("{{"):][:40])
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    data = json.dumps(demo_data(runs, texts["example"][0]), ensure_ascii=False)
    (DOCS / "data.js").write_text(f"window.DATA={data};\n", encoding="utf-8")
    (DOCS / ".nojekyll").touch()
    print("docs/index.html e docs/data.js gerados")


if __name__ == "__main__":
    main()
