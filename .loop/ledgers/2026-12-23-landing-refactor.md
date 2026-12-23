# Ledger: the landing-page + site-link refactor day (2026-12-23)

Append-only. Status table first; evidence pointers below; resume block at the end.

## Status

| Task | Status | Evidence |
| --- | --- | --- |
| CI verdict: the audit-gate fix | DONE green | run 99c9dd26 CI success (overrides: domutils 4.1.2, es-toolkit 1.53.1; parse5 GHSA-wp8c-jm64-5g84 documented accept in ci.yml + audit.yml) |
| Em-dash debt in repo docs | DONE | docs/comparisons/consolidated-gaps.md, docs/demand-map.md, .loop/prompts/*.md (5 files) |
| npm EOVERRIDE in the shared docs gate | DONE | vitest + @vitest/coverage-v8 devDeps aligned to the 4.1.12 pins |
| Attenuation content (6 queries) | DONE committed | 2fd2aa23d: physics 1_the-wave-equation 1.8 + networking wireless attenuation, 2 ladders |
| Econometrics track (14 queries) | DONE committed | a2e53f45d: finance 4-econometrics (3 files, 4 ladders), sidebar wired, 5 cspell words |
| Fractional calculus chapter (3 queries) | DONE committed | b8d56b4fc: maths 12-graduate-analysis/3_fractional-calculus (486 lines, 2 ladders) |
| Maths sidebar drift (6 missing graduate tracks) | DONE | b8d56b4fc: 12-graduate-analysis, 13, 14, 15, 16, 17-core-course groups added |
| Flagship landing pages (physics + maths) | DONE committed | f1594ec15: outcomes, reading orders, start-here ladders |
| Post-deploy deep-URL smoke | DONE, first live run in flight | d2c47619c: scripts/smoke-deep-urls.mjs + smoke-urls job; mark-good gated on it |
| Hub coverage detector | DONE advisory | d2c47619c: scripts/hub-coverage.mjs; readout 86 uncovered/48 sites |
| Hub backlog cleanup (86 tracks) | DONE committed | 0e93abc0d: 23 hub.md files, coverage 0/48, llms refreshed; consolidation candidates noted (languages-site duplicates, ib zh-only, licensing overlap) |
| Route manifest as data | DONE committed | 4eadc1bdc: route-manifest.json (estate.data v1, 3433 routes) + removals-block gate |
| Route manifest root-sentinel bug | DONE committed | the per-site 12-dot junk route (path.relative(docs, '/') mapped the '/' sentinel; depth-dependent across runners) -- fixed, manifest re-emitted, gate green |
| Prompt-library versioning protocol | DONE | d2c47619c: .loop/prompts/README.md (bump rules, green-verification gate, changelog) |
| astro 8 prep | DONE committed | 72852e464: docs/astro-8-prep.md + roadmap day-entry |
| Track landing pages + hub data layer deep refactor (components, reading-path data) | QUEUED | next session; the route manifest + hub coverage are its safety rails |
| Deploy verdict on 0e93abc0d | FAILED at the gate, nothing shipped | frontmatter YAML: the fractional title's unquoted colon (run 51245120148; canary/rollout/smoke all skipped). Fixed + contract bumped to v2.1 |
| Per-track index enrichment (physics x7, maths spine) | DONE committed | 2af1805d6: 10 files, 330 lines, 299 links resolve, frontmatter clean; 12-graduate-analysis skipped (no index file exists) |
| Deploy verdict on 2af1805d6 | DONE GREEN | run 51247338596: gate -> canary (2) -> rollout (44) -> smoke-urls -> mark-good, all success; smoke: 229 URLs, 0 hard fail, 0 inconclusive |
| New content URLs live-verified | DONE | econometrics x3, fractional chapter, attenuation x2 all 200 post-deploy |
| URL-shortening migration (17) | QUEUED dedicated session | rewrites every cross-ref + redirect map; blocked until the manifest gate is proven in CI for a cycle |
| Performance-track 3 practice-deck conversions | HELD by design | waits on the Jan 1 crawl pair (crawlkit compare) |
| zh cadence / Stage A / RUM token | BLOCKED user decisions | user to decide; RUM needs CLOUDFLARE_ANALYTICS_TOKEN |

## Resume block

If resuming after compaction: check `gh run list --limit 5` for the pipeline on
72852e464 (CI, docs, Deploy All Sites incl. the first smoke-urls run). Then
collect the hub-cleanup agent's report, run the verification set on its files,
commit hub fixes + llms regen (node scripts/generate-llms-txt.js), push. The
first smoke-urls verdict is the deploy item to check (44 sites x 5 URLs).
