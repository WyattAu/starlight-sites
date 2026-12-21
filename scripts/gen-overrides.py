#!/usr/bin/env python3
"""Overrides-as-data (roadmap #44): regenerates package.json's override
block from `bun audit --json`, so audit-zero is self-sustaining -- the
floors are derived from the advisories instead of hand-maintained.

  python3 scripts/gen-overrides.py --dry   # print the override block
  python3 scripts/gen-overrides.py         # apply to package.json
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    out = subprocess.run(["bun", "audit", "--json"], cwd=str(ROOT),
                         capture_output=True, text=True)
    try:
        data = json.loads(out.stdout)
    except json.JSONDecodeError:
        print("bun audit --json produced no parseable output (audit clean?)")
        return 0
    advisories = data.get("advisories", {})
    floors = {}
    skipped = []
    for name, adv_list in advisories.items():
        # find the lowest patched version across the advisories
        fixes = set()
        for adv in adv_list:
            fix = adv.get("patched_versions") or adv.get("patched")
            if fix and fix not in ("", "<0.0.0", "No patch available"):
                fixes.add(fix)
        if not fixes:
            skipped.append((name, "no patched version"))
            continue
        # prefer the highest fix range; keep the simple caret form when possible
        floors[name] = sorted(fixes)[-1]
    p = ROOT / "package.json"
    pkg = json.loads(p.read_text(encoding="utf-8"))
    current = pkg.setdefault("overrides", {})
    merged = {**current, **floors}
    if "--dry" in sys.argv or not floors:
        print(json.dumps({"floors": floors, "skipped": skipped,
                          "would_apply": merged}, indent=2))
        return 0
    pkg["overrides"] = dict(sorted(merged.items()))
    p.write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")
    print(f"overrides applied: {sorted(floors)}; unpatchable: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
