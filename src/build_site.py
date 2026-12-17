"""Gera docs/index.html e docs/data.js a partir de results/ e corpus/.

Tabelas e gráficos saem dos resultados; os três números de destaque, escritos em
textos.json, são conferidos contra eles antes de gerar a página.
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

import pandas as pd

from .alerts import CATEGORIES, STATE, STRUCTURAL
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


def demo_data(runs: dict, start: str, texts: dict) -> dict:
    scripts = []
    for path in sorted((ROOT / "corpus" / "scripts").glob("*.rpy")):
        gold = load_gold(path.stem)
        names = dict(re.findall(r'define (\w+) = Character\("(.+?)"', path.read_text(encoding="utf-8")))
        # erros de enredo primeiro: são os mais fáceis de entender para quem está chegando
        rank = {c: i for i, c in enumerate(STATE + STRUCTURAL)}
        scripts.append({"names": names, "id": path.stem, "title": gold["title"], "genre": gold["genre"],
                        "graph": parse_file(path).graph(),
                        "runs": {m: {"alerts": sorted(runs[m][path.stem]["alerts"], key=lambda a: rank[a["category"]])} for m in ORDER if path.stem in runs[m]}})
    return {"modes": texts["modes"], "categories": texts["categories"], "start": start, "scripts": scripts}


def example(runs: dict, stem: str, category: str, texts: dict) -> str:
    alert = next(a for a in runs["few_shot"][stem]["alerts"] if a["category"] == category)
    script = parse_file(ROOT / "corpus" / "scripts" / f"{stem}.rpy")
    boxes, code = [], []
    for n in script.passages:
        for _, t in script.passages[n].source:
            for e in alert["evidence"]:
                if e in t and len(boxes) < 2:
                    prose = esc(t.strip().strip('"'), quote=False).replace(esc(e, quote=False), f"<mark>{esc(e, quote=False)}</mark>")
                    boxes.append(f'<div class="caixa"><div class="placa">Cena: {esc(n)}</div><p>{prose}</p></div>')
                    code.append(f"label {esc(n)}:\n" + "\n".join("    " + esc(x, quote=False) for _, x in script.passages[n].source))
    title, desc = texts["categories"][category]
    path = " → ".join(alert["path"]).replace("start", "início")
    return (f'<h3>Um exemplo, da história “{esc(load_gold(stem)["title"])}”</h3>'
            f'<div class="cenas">{boxes[0]}<div class="ar" aria-hidden="true">→</div>{boxes[1]}</div>'
            f'<div class="janela" style="color:var(--ink);max-width:720px"><header>Aviso: {title}</header><div><p><b>{esc(alert["message"])}</b></p>'
            f'<p>{desc}</p><p style="margin:0">Caminho até o problema: {esc(path)}</p></div></div>'
            f'<details><summary>Ver as duas cenas como são escritas no Ren\'Py</summary><div><pre>{(chr(10) * 2).join(code)}</pre></div></details>')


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
    return f"<table><thead><tr><th>Histórias por arquivo (F1)</th>{head}</tr></thead><tbody>{rows}</tbody></table>"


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
    cats = "".join(f"<tr><td><b>{n}</b><br><small>{c}: {CATEGORIES[c]}</small></td><td>{d}</td><td class=num>{sum(e['category'] == c for g in golds for e in g['errors'])}</td></tr>"
                   for c, (n, d) in texts["categories"].items())

    rows = []
    for system, s in summary.items():
        o, e = s["overall"]["Todas"], s["overall"]["De estado (E6–E10)"]
        label = f"{texts['modes'][s['mode']]}<br><small>{MODES[s['mode']]}" + (f", {s['model']}" if s["model"] else "") + "</small>"
        rows.append(f"<tr><td>{label}</td><td class=num>{br(o['precision'])}</td><td class=num>{br(o['recall'])}</td>"
                    f"<td class=num><b>{br(o['f1'])}</b><br><small>{br(o['f1_lo'])} a {br(o['f1_hi'])}</small></td>"
                    f"<td class=num>{br(e['f1'])}</td><td class=num>{br(s['dismissed_per_script'])}</td>"
                    f"<td class=num>{s['trap_alerts']} de {s['traps']}</td>"
                    f"<td class=num>{br(s['cost_per_script'], 3) if s['calls'] else '0'}</td>"
                    f"<td class=num>{br(s['latency_per_script_s'], 0) if s['calls'] else '<1'}</td></tr>")
    table = ("<table><thead><tr><th>Sistema</th><th class=num>Precisão</th><th class=num>Revocação</th><th class=num>F1 (IC 95%)</th>"
             "<th class=num>F1 em E6–E10</th><th class=num>Alarmes falsos por roteiro</th><th class=num>Alarmes em pegadinhas</th>"
             "<th class=num>US$ por roteiro</th><th class=num>Segundos por roteiro</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table>")

    for (shown, _), mode in zip(texts["bignums"], ["structural", "few_shot", "direct"]):
        o = summary[names[mode]]["overall"]["Todas"]
        assert shown == f"{o['tp']} de {o['tp'] + o['fn']}", f"destaque desatualizado: {shown}"

    groups = []
    for key, name in [("Estruturais (E1–E5)", "Erros de mapa (E1 a E5)")] + [(c, texts["categories"][c][0]) for c in STATE]:
        cells = [metrics[(metrics.system == names[m]) & (metrics.group == key)].iloc[0] for m in ORDER]
        groups.append({"name": name, "v": [round(float(x.f1), 4) for x in cells],
                       "t": [f"{int(x.tp)} certos, {int(x.fp)} falsos, {int(x.fn)} perdidos" for x in cells]})

    s = summary[names["few_shot"]]
    best = summary[names["direct"]]
    assert best["overall"]["Todas"]["fp"] == 0  # o texto do site afirma que não houve alarme falso
    bars = "".join(f'<div class="{"w" if i == 2 else ""}"><p>{t}</p><div class="l"><b>{n}</b><div class="t"><i style="width:{int(n.split()[0]) / int(n.split()[2]):.1%}"></i></div></div></div>'
                   for i, (n, t) in enumerate(texts["bignums"]))
    video = ('<video controls preload="metadata" poster="poster.jpg"><source src="video.mp4" type="video/mp4">'
             '<track kind="captions" src="video.vtt" srclang="pt" label="Português"></video>') if (DOCS / "video.mp4").exists() else ""
    values = {
        "repo": REPO, "video": video, "example": example(runs, texts["example"][0], texts["example"][1], texts),
        "n_scripts": str(len(golds)), "n_labels": str(labels), "n_errors": str(sum(len(g["errors"]) for g in golds)),
        "n_clean": str(sum(not g["errors"] for g in golds)),
        "n_traps": str(sum(len(g["intentional_non_errors"]) for g in golds)),
        "models": ", ".join(f"<code>{m}</code>" for m in dict.fromkeys(x["model"] for x in summary.values() if x["model"])),
        "effort": s["effort"], "cli_note": texts["cli_note"], "dates": " e ".join(d[8:10] + "/" + d[5:7] + "/" + d[:4] for d in s["dates"]),
        "categories": f"<table><thead><tr><th>Erro</th><th>O que acontece</th><th class=num>No teste</th></tr></thead><tbody>{cats}</tbody></table>",
        "c_direct": br(best["cost_per_script"], 3), "c_few": br(s["cost_per_script"], 3), "fp_few": str(s["overall"]["Todas"]["fp"]),
        "bignum_direct": texts["bignums"][2][0],
        "bignums": bars,
        "table": table, "table_note": texts["table_note"],
        "scale": scale_table(), "scale_text": texts["scale_text"],
        "why": "".join(f"<div><h3>{t}</h3><p>{p}</p></div>" for t, p in texts["why"]),
        "limits": "".join(f"<div><h3>{t}</h3><p>{p}</p></div>" for t, p in texts["limits"]),
        "review_status": texts["review_status"],
        "chart": json.dumps({"systems": [texts["modes"][m] for m in ORDER], "groups": groups}, ensure_ascii=False).replace("</", "<\\/"),
    }
    page = (ROOT / "src" / "site" / "index.html").read_text(encoding="utf-8")
    for k, v in values.items():
        page = page.replace("{{" + k + "}}", v)
    if "{{" in page:
        raise SystemExit("marcador sem valor: " + page[page.index("{{"):][:40])
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    data = json.dumps(demo_data(runs, texts["example"][0], texts), ensure_ascii=False)
    (DOCS / "data.js").write_text(f"window.DATA={data};\n", encoding="utf-8")
    (DOCS / ".nojekyll").touch()
    print("docs/index.html e docs/data.js gerados")


if __name__ == "__main__":
    main()
