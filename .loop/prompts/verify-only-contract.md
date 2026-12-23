# Contract: Verification-Only Pass

Version 1 (2026-12-20). Verified across the performance-track verification
rounds.

## Task shape

An agent's already-landed work needs re-verification against the current
tree (later commits may have shifted it). Run the full gate suite against
YOUR files only, fix any regressions in YOUR files, and report. Touch
nothing else.

## The gate suite

```
python3 .loop/audit-questions-4c.py        # exit 0
python3 scripts/check-katex.py             # 0 hard findings
node scripts/lint-asides.js                # 0 violations
node --max-old-space-size=1024 scripts/fix-display-math.mjs --check  # 0
bunx markdownlint-cli "<your files>"       # 0
em-dash grep on your files                 # 0
```

Failures in OTHER agents' files are not yours -- the dispatch tells you which
files are yours. Never commit or push.

## Reporting

≤10 lines: verification results for your files, any fixes made. No
transcripts.
