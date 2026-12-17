"""Gera docs/slides.html, docs/slides.pdf e docs/demo.png (usa o Chrome instalado)."""
import json
import re

from playwright.sync_api import sync_playwright

from .build_site import DOCS, br
from .llm import ROOT

BASE = "https://ariessa-velasques.github.io/vn-consistency-checker/"


def main() -> None:
    s = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    sc = json.loads((ROOT / "results" / "scale.json").read_text(encoding="utf-8"))
    top = [r["f1"] for r in sc if r["stories"] == 18 and r["model"] == "claude-opus-5-5"]
    runs = [s["structural"], s["few_shot@claude-opus-5-5"], s["direct@claude-opus-5-5"]]
    tp = [r["overall"]["Todas"]["tp"] for r in runs]
    page = (ROOT / "src" / "site" / "slides.html").read_text(encoding="utf-8")
    scene = re.search(r'<svg class="scene".*?</svg>', (ROOT / "src" / "site" / "index.html").read_text(encoding="utf-8"), re.S)[0]
    vals = {"scene": scene, "scale": br(sum(top) / len(top)), "demo_url": BASE + "demo.html", "site_url": BASE,
            **{f"v{i}": str(t) for i, t in enumerate(tp)}, **{f"w{i}": str(t * 17) for i, t in enumerate(tp)},
            **{f"c{i}": br(r["cost_per_script"], 3) for i, r in enumerate(runs)}}
    for k, v in vals.items():
        page = page.replace("{{" + k + "}}", v)
    assert "{{" not in page
    (DOCS / "slides.html").write_text(page, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        g = b.new_page(viewport={"width": 1280, "height": 760}, device_scale_factor=1.5)
        g.goto((DOCS / "demo.html").as_uri())
        g.wait_for_timeout(800)
        g.screenshot(path=DOCS / "demo.png")
        g.goto((DOCS / "slides.html").as_uri())
        g.wait_for_timeout(800)
        over = g.evaluate("[...document.querySelectorAll('section')].map((s,i)=>s.scrollHeight>721||s.scrollWidth>1281?i+1:0).filter(Boolean)")
        g.pdf(path=DOCS / "slides.pdf", prefer_css_page_size=True, print_background=True)
        b.close()
    print("slides prontos; com estouro:", over)


if __name__ == "__main__":
    main()
