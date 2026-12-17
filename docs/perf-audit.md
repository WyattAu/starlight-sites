# Performance / SEO / AEO Audit Runbook

Status: Phase 1 COMPLETE -- baselines landed, CWV thresholds blocking (perf.yml), monthly flagship crawl scheduled (crawlkit-flagship.timer).
Decisions locked: RUM via Cloudflare Web Analytics (token needed, see
below), FULL crawl baseline (3,419 pages fleet), CWV-standard blocking
thresholds once the baseline lands.

## Audit universe

46 sites x 6 page classes: landing, course chapter, reference track
page, practice page (client:only island), diagnostic, flashcards.
Every metric is measured per page class -- a landing page and a
KaTeX-heavy chapter have different profiles by construction.

## Thresholds (BLOCKING since 2026-12-17: LCP 2500ms, CLS 0.1, TBT 300ms fail; JS payload 150KB warn)

| Metric | Threshold | Scope |
| --- | --- | --- |
| LCP | < 2.5 s (p75 lab) | all page classes |
| INP | < 200 ms | all page classes |
| CLS | < 0.1 | all page classes |
| JS payload | < 150 KB per page | practice pages are the suspects |
| KaTeX hard findings | 0 | fleet (already blocking) |
| left/right + literal-brace | 0 | maths pages (189 soft now) |
| Landing-page audit | 0 failing | fleet (achieved 2026-12-08) |
| llms.txt freshness | gate green | fleet (already blocking) |
| Sitemap coverage | 100% of real pages | per site |

## Instrumentation inventory

| Piece | State |
| --- | --- |
| web-vitals.js (vendored 4.2.4, sends CWV as CF Analytics events) | WIRED on flagship heads -- but dark: no beacon |
| cloudflareAnalytics() in every astro config | Ready; active only with CLOUDFLARE_ANALYTICS_TOKEN |
| CLOUDFLARE_ANALYTICS_TOKEN CI secret | MISSING -- one dashboard action, see below |
| crawlkit (estate tool, built) | baseline crawl running |
| Lighthouse CI pilot (perf.yml, advisory) | physics x 5 page classes x 3 runs |
| build-memory.sh (peak RSS per site) | for hosting01 runs |
| CDP heap-snapshot driver | Phase 0.5, next session |

## RUM enablement (the one external action)

The beacon injects only when `CLOUDFLARE_ANALYTICS_TOKEN` is set at
build time; no CI secret carries it today. Enablement:

1. dash.cloudflare.com -> Analytics & Logs -> Web Analytics -> enable
   for physics.wyattau.com (and flagships), copy the beacon token.
2. `gh secret set CLOUDFLARE_ANALYTICS_TOKEN --repo WyattAu/starlight-sites`
3. Next push re-builds with the beacon; web-vitals.js starts sending
   LCP/CLS/INP/TTFB as Analytics events (it is already wired).

## Baseline procedure

1. Full crawl: `crawlkit crawl https://<site> --max-pages <site size>`
   per site (physics first: 450 URLs). Store crawl-out/ per site;
   `crawlkit compare` between runs gives drift.
2. Lighthouse matrix: perf.yml (page classes x 3 runs). Representative
   sites: physics (flagship), one ib-scale giant, one small site.
3. Build memory: `scripts/build-memory.sh` on hosting01, detached,
   writes build-memory.json.
4. Heap snapshots: CDP driver per page class (Phase 0.5).

## Known hypotheses (the audit exists to confirm or kill these)

1. Practice pages hydrate late -> LCP/INP outliers in the practice
   class.
2. Practice pages are client:only -- their Q&A corpus does not exist
   in served HTML. AEO coverage gap on every converted page (~285
   questions of self-contained Q&A, invisible to crawlers and AI
   engines).
3. KaTeX payload/render cost outliers on math-heavy chapters.
4. Build matrix has memory outliers (ib, alevel suspects).
5. chemistry zh/ mirror lacks correct hreflang.
6. Landing pages pass (post-worklist control group).

## Baseline results (physics pilot, full crawl 2026-12-10)

crawlkit full crawl: **307 of 450 sitemap URLs crawled**, 21,512
findings -- ALL severity=info, zero warnings/errors from the analyzer
suite (SEO, links, mobile, social, accessibility, http, security
categories all covered, 1 row per page per analyzer).

Confirmed findings (numbers, not hypotheses):

1. **Duplicate titles** (SEO defect): 18 pages titled "Problem Set |
   Physics", 9 "Fourier Optics | Physics", 6 "Classical Mechanics
   Flashcards", 6 "Common Pitfalls", 6 "Special Relativity and
   Electromagnetism" -- generic per-track titles collide across
   reference tracks. Worklist: per-track title templates.
2. **Descriptions and canonicals: 100% coverage** -- clean.
3. **Structured data: 0 entries stored** -- JSON-LD coverage is not
   being emitted or not parsed; verify manually.
4. **CrUX: 0 rows** -- site traffic is below CrUX thresholds. Field
   p99 is unavailable until RUM is enabled; the beacon + token is the
   one external action pending.
5. **HYPOTHESIS 2 CONFIRMED -- practice-page AEO gap**: the served
   HTML of /practice-mechanics/ (96,633 bytes) contains ZERO question
   text. The entire Q&A corpus of converted practice pages is
   client:only and invisible to crawlers and AI engines. The static
   course chapter control (137 KB) contains its content as expected.
   Fix direction options: SSR the question stems into static HTML
   (strongest), static Q&A summary blocks under the islands (cheap),
   or structured-data representation. Design decision pending.

Infrastructure shipped: perf.yml (Lighthouse CI pilot, physics x 5
page classes x 3 runs, advisory), scripts/build-memory.sh (hosting01
runbook), crawlkit full-crawl baseline stored under /tmp/opencode
(per-session; copy artifacts into the repo when finalising).

## Baseline results

(filled as data lands; physics crawl and Lighthouse pilot first)
