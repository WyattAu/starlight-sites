"""Fix practice-fixture option-string corruption (batch: data repair).

Three artifact classes shipped in fixtures/practice/*.json and are
visible on the live practice pages (the generator embeds option
strings verbatim into <PracticeProblem> props):

1. trailing `',` on the last option of most questions (a JS->JSON
   conversion left the array-literal closer inside the string)
2. `&quot;` HTML entities inside option text (renders literally)
3. one leaked-JSX blob in the discrete-mathematics fixture, where an
   option swallowed the rest of the array plus the tag's own props;
   the intended options are recoverable from the fragments.

Run from repo root: python3 .loop/fix-practice-fixture-corruption.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path("fixtures/practice")

DISCRETE_FIX = {
    "options": [
        "Kruskal's algorithm",
        "Prim's algorithm",
        "Dijkstra's algorithm",
        "The Hungarian algorithm",
    ],
    "correctAnswer": 2,
    "explanation": (
        "Dijkstra's algorithm finds the shortest path from a source "
        "vertex to all other vertices in a weighted graph with "
        "non-negative weights. Kruskal's and Prim's algorithms are for "
        "minimum spanning trees."
    ),
}


def clean_option(o: str) -> str:
    s = o
    # 1. trailing array-literal closer left inside the string
    s = re.sub(r"'\s*,?\s*$", "", s)
    # 2. HTML entities that render literally in Solid text nodes
    s = s.replace("&quot;", '"')
    return s.strip()


def main() -> int:
    repaired_files = 0
    repaired_opts = 0
    for f in sorted(ROOT.glob("*.json")):
        raw = f.read_text(encoding="utf-8")
        d = json.loads(raw)
        changed = 0
        for q in d["questions"]:
            for j, o in enumerate(q["options"]):
                c = clean_option(o)
                if c != o:
                    q["options"][j] = c
                    changed += 1
            if f.name.endswith("practice-discrete-mathematics.json") and (
                "Dijkstra" in "".join(q["options"]) and "} " in q["options"][1]
            ):
                # the leaked-JSX question: rebuild from the fragments
                q["options"] = list(DISCRETE_FIX["options"])
                q["correctAnswer"] = DISCRETE_FIX["correctAnswer"]
                q["explanation"] = DISCRETE_FIX["explanation"]
                changed += 1
        if changed:
            f.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(f"{f.name}: {changed} options repaired")
            repaired_files += 1
            repaired_opts += changed
    print(f"files: {repaired_files}, option strings repaired: {repaired_opts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
