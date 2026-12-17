"""Concordância entre o gabarito e a segunda anotação, feita às cegas."""
import json

from .evaluate import load_gold, match, prf
from .llm import ROOT


def main() -> None:
    other = json.loads((ROOT / "corpus" / "validacao" / "anotacao_b.json").read_text(encoding="utf-8"))
    tp = fp = fn = 0
    for stem, items in sorted(other.items()):
        a, b, c = match([{**i, "message": i["description"]} for i in items], load_gold(stem)["errors"])
        tp, fp, fn = tp + len(a), fp + len(b), fn + len(c)
        for x in b:
            print(f"só na anotação B  {stem} {x['category']} {x['node']}: {x['description']}")
        for x in c:
            print(f"só no gabarito    {stem} {x['category']} {x['node']}: {x['description']}")
    print(f"em comum {tp}, só B {fp}, só gabarito {fn}, F1 entre anotadores {prf(tp, fp, fn)['f1']:.3f}")


if __name__ == "__main__":
    main()
