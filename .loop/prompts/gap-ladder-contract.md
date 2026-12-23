# Contract: Gap-Ladder Closure

Version 2.1 (2026-12-23: the frontmatter-YAML check added to the verification
set). Version 2 (2026-12-20). Verified across the Rudin S/M clusters, the Schroeder
gaps (electrochemistry, Einstein solid, osmosis), the Griffiths QM gaps
(symmetries, Rabi, adiabatic/Berry, hyperfine, Feynman-Hellmann), the
Griffiths E&M residuals, and the Taylor/E&M small sweeps.

## Task shape

Close audited content gaps by extending EXISTING host chapters with sections
and QC ladders. Never create files unless the brief says so. Never edit
docs/comparisons/ -- the mapping rows are updated centrally by the
orchestrating session (report the rows you close; do not edit the mapping).

## The brief

The orchestrator provides: the gap list (from the book's audit), the host
chapters (read them fully first), the word budgets, and the exact ladder
counts. Your job: match the host's section patterns exactly, slot naturally
without renumbering, and produce ladders that pass the six-rule gate.

## The ladder format

The variant depends on the host file -- .md allows divs; .mdx forbids raw
divs inside asides (the details/summary sit inside the aside with content
directly after the summary). Reference the host file's existing ladders for
the exact shape, and `sites/physics/src/content/docs/1-classical-mechanics/6_central-force-problems.mdx`
§6.7/6.8 for the working .mdx form.

8 items per ladder, ONE tag each, answers ≥60 chars as **N.** markers, ≤2
recall stems per ladder, no ≥10-word phrase reuse from the body, the
block-specific trap sentence final in the Answers container. The trap
vocabulary: trap, mistake, flawed, tempting, fallacy, instead of, naive,
the error.

## The six blocking rules (gate v1.4)

Tags, hint, trap, echo (no ≥10-word body reuse), bare (≥60 chars), recall
(≤2 stems). All six are blocking -- your ladders must pass all of them.

## Verification before reporting

```
python3 .loop/audit-questions-4c.py        # exit 0; your files clean
python3 scripts/check-katex.py             # 0 hard findings
node scripts/lint-asides.js                # 0 violations
node --max-old-space-size=1024 scripts/fix-display-math.mjs --check  # 0
em-dash grep on your files                 # 0
node scripts/lint-frontmatter-yaml.js OR a YAML parse of your files' frontmatter  # 0 (v2.1: quote titles containing ": ")
```

The frontmatter check is v2.1 (2026-12-23): a recovered agent file shipped an
unquoted colon in `title:` -- invisible to every other gate until the deploy
pipeline's frontmatter gate and astro sync both failed on it (deploy run
51245120148). Frontmatter YAML is part of the ladder contract's surface
because every ladder-bearing file carries it.

Failures in OTHER agents' files are not yours; yours must be clean.

## Reporting

≤15 lines: files touched, words added, ladders added, verification for your
files, the exact audit rows your content closes (for the centralized mapping
update). No transcripts. Never commit or push.
