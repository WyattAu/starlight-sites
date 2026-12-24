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
| Hub data layer (items 1-2): the generated Track Directory | DONE, DEPLOYED GREEN | run 51475242489 all success; the rendered Track Directory verified live on programming + physics hubs; 45 hubs regenerated from the content tree, hub-data --check blocking in CI |
| Deploy verdict on 0e93abc0d | FAILED at the gate, nothing shipped | frontmatter YAML: the fractional title's unquoted colon (run 51245120148; canary/rollout/smoke all skipped). Fixed + contract bumped to v2.1 |
| Per-track index enrichment (physics x7, maths spine) | DONE committed | 2af1805d6: 10 files, 330 lines, 299 links resolve, frontmatter clean; 12-graduate-analysis skipped (no index file exists) |
| Deploy verdict on 2af1805d6 | DONE GREEN | run 51247338596: gate -> canary (2) -> rollout (44) -> smoke-urls -> mark-good, all success; smoke: 229 URLs, 0 hard fail, 0 inconclusive |
| New content URLs live-verified | DONE | econometrics x3, fractional chapter, attenuation x2 all 200 post-deploy |
| URL-shortening pilot (programming, item 17) | LANDED a763c5672, pipeline in flight | scripts/lib/routes.cjs (the one URL rule), generateId strip (131 routes, dirs stay), 1079 links rewritten in 180 files (site-aware), _redirects 262 lines + lint-redirects gate (blocking), route-rules tests 14/14; misfiled backlog 855 -> 1 |
| URL-shortening fleet wave (all 27 content sites) | DONE, DEPLOYED GREEN | run 51266499961: gate -> canary -> rollout (44) -> smoke -> mark-good all success; new URLs 200 verified across programming/physics/maths/accounting/alevel/ib/gcse/dse/tools/languages; old URLs 301 both slash forms; ~1352 routes, ~12600 links, 2536 redirect lines |
| Starlight index-id divergence | FIXED 1f863b25c | shortenSlug kept `/index` in ids; Starlight's default drops it (hardcoded sidebar slugs like `17-core-course` reference the dir form) -- maths build failed, all 26 configs corrected to match the default exactly |
| The changed-areas SIGPIPE gate bug | FIXED 4ebff6440 | `printf | head -20` under pipefail died once the diff crossed the pipe buffer (the 1600-file migration diff); awk reads the whole list |
| The empty-id content-store throw | FIXED 1c312de3e | the index fix emptied the docs-root index id (astro's default keeps `index` -- no leading slash, no strip); the helper now pops only when a parent dir exists; content-sync threw "ID must be a non-empty string" on 6 sites before the fix |
| Cross-site footer nav (item 11) | DONE, DEPLOYED GREEN | run 51481975735 all success; the footer renders fleet-wide (dse live-verified: site-footer + the catalogue link present) |
| Starlight overrides in sync-shared (item 39) | ALREADY ENFORCED | shared/components/starlight/ sits inside the recursive sync pair -- the Footer incident proved the enforcement; no work needed |
| Determinism probe (item 35) + JS budget report (item 44) | DONE, DEPLOYED GREEN, ADVISORY | the probe caught: the JSON-LD wall-clock dates (146 pages, FIXED at source), the tailwind scan race (fixed via source(none) + explicit sources), and an UPSTREAM tailwind/vite chunk-merge race (a phantom `.truncate` utility flickers; zero fleet usage, reader-invisible) -- advisory with per-run diff artifacts; the JS report counts astro-island hydration urls; promote to blocking when upstream fixes or a canonicalization lands |
| Search anchor deep links (item 6) | LANDED (agent), commit pending | search-api/sections.js (the build-side heading extraction, capped), the section-matched scoring + fragment urls in ranking.js/handlers.js, the old-index fallback; the modal rides the fragment; tests 751 -> 764 |
| Search anchors: the live-index verification | FOLLOW-UP | the worker + index deployed (run 51615483727) but `hierholzer` returns 0 results -- the index build's HTML-to-text extraction has a coverage gap (a mid-page term missing from the index); investigate build-search-index.js's extraction |
| Site-scaffolding generator (item 47) | DONE, DEPLOYED GREEN | scripts/new-site.mjs: the tools-based dep set, the canonical config (Footer registered, shortenSlug baked), title-specific skeletons, the meta + shortening registrations; verified end to end with a throwaway; the insertion guard fixed the array-hole bug the verification caught |
| Hub-coverage gate promotion | DONE 38a3249d4 | --fail-strict: the backlog sat at zero, drift is now a hard CI failure (the gate-flip doctrine) |
| lint-links shortening gap | FIXED 409336c5c | the one URL consumer the migration missed: targetExists now matches prefixed files by their published (stripped) name on shortening sites; 17 broken programming links resolved |
| The biome 2.5.0/2.5.15 gate divergence | FIXED 26a0e4c0c + 592f6a5a5 | deploy.yml's gate hardcoded @biomejs/biome@2.5.0 (predates the 2.5.15 exact pin); aligned to 2.5.15 + the routes.cjs arrow-paren format it flagged |
| Redirect-map gate (item 19) | DONE | scripts/lint-redirects.mjs, blocking in ci.yml |
| Deploy-diff URL report (item 22) | DONE | smoke-urls job posts the manifest diff (added/removed) vs last-good-deploy |
| URL-shortening migration (17) | QUEUED dedicated session | rewrites every cross-ref + redirect map; blocked until the manifest gate is proven in CI for a cycle |
| Performance-track 3 practice-deck conversions | HELD by design | waits on the Jan 1 crawl pair (crawlkit compare) |
| zh cadence / Stage A / RUM token | BLOCKED user decisions | user to decide; RUM needs CLOUDFLARE_ANALYTICS_TOKEN |

## Resume block

If resuming after compaction: check `gh run list --limit 5` for the pipeline on
72852e464 (CI, docs, Deploy All Sites incl. the first smoke-urls run). Then
collect the hub-cleanup agent's report, run the verification set on its files,
commit hub fixes + llms regen (node scripts/generate-llms-txt.js), push. The
first smoke-urls verdict is the deploy item to check (44 sites x 5 URLs).
