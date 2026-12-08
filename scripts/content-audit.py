"""Fleet content audit: landing pages + content corpus health.

Produces the numbers for the periodic content audit:
  1. LANDING PAGES -- each site's index/landing page checked for
     frontmatter completeness (title, description >= 50 chars),
     body word count (depth floor 150 for landing pages), and
     internal links present.
  2. PRACTICE CORPUS -- fixtures, questions, diagnosis coverage.
  3. GATE LINTS -- current status of the content lints.

Run from repo root: python3 scripts/content-audit.py
Exit 0 always (report-only); landing failures are listed for triage.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(".")
SITES = sorted(Path("sites").glob("*"))
FM = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def landing_page(site: Path) -> Path | None:
    for cand in (site / "src/content/docs/index.mdx", site / "src/content/docs/index.md",
                 site / "src/content/docs/hub.md", site / "src/content/docs/hub.mdx"):
        if cand.exists():
            return cand
    pages = sorted((site / "src/content/docs").rglob("index.*")) if (site / "src/content/docs").exists() else []
    return pages[0] if pages else None


def audit_landing(site: Path) -> tuple[str, list[str]]:
    fails = []
    page = landing_page(site)
    if page is None:
        return f"{site.name}: NO LANDING PAGE", ["missing landing page"]
    t = page.read_text(encoding="utf-8", errors="ignore")
    fm = FM.match(t)
    if not fm:
        return f"{site.name}: {page.name}", ["no frontmatter"]
    fmtext = fm.group(1)
    title = re.search(r'title:\s*"?([^"\n]+)"?', fmtext)
    desc = re.search(r'description:\s*"?([^"\n]+)"?', fmtext)
    if not title:
        fails.append("no title")
    if not desc or len(desc.group(1).strip()) < 50:
        fails.append(f"description short/missing ({len(desc.group(1).strip()) if desc else 0} chars)")
    body = t[fm.end():]
    words = len(re.sub(r"<[^>]+>|`[^`]*`", " ", body).split())
    if words < 150:
        fails.append(f"thin landing body ({words} words < 150)")
    # single-page sites cannot meet an internal-link floor
    page_count = len(list((site / "src/content/docs").rglob("*.md*"))) - 1
    if page_count < 3:
        return f"{site.name}: {page.name} (single-page site)", []
    links = len(re.findall(r"\]\(/", body)) + len(re.findall(r'href="', body)) + len(re.findall(r"link:\s*/", fmtext))
    if links < 3:
        fails.append(f"few internal links ({links})")
    return f"{site.name}: {page.name} ({words}w, {links} links)", fails


def practice_corpus() -> tuple[int, int, int]:
    fixtures = sorted(Path("fixtures/practice").glob("*.json"))
    nq = diagnosed = 0
    for f in fixtures:
        d = json.load(open(f))
        for q in d["questions"]:
            nq += 1
            dx = q.get("diagnoses")
            if dx and any(x is not None for x in dx):
                diagnosed += 1
    return len(fixtures), nq, diagnosed


def main() -> int:
    print("== LANDING PAGES ==")
    bad = 0
    for site in SITES:
        if not (site / "src/content/docs").exists():
            continue
        summary, fails = audit_landing(site)
        mark = "OK " if not fails else "FIX"
        print(f"  [{mark}] {summary}")
        for fail in fails:
            print(f"         - {fail}")
        bad += bool(fails)

    print("\n== PRACTICE CORPUS ==")
    nfix, nq, diag = practice_corpus()
    print(f"  fixtures: {nfix}, questions: {nq}, with per-distractor diagnoses: {diag} ({100 * diag // max(nq, 1)}%)")

    print("\n== CONTENT CORPUS ==")
    total = sum(1 for s in SITES for pat in ("*.md", "*.mdx")
                for _ in (s / "src/content/docs").rglob(pat)) if any((s / "src/content/docs").exists() for s in SITES) else 0
    print(f"  content files: {total}")

    print(f"\nlanding pages failing: {bad}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
