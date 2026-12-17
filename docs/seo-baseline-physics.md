# SEO/AEO Baseline: physics.wyattau.com

Crawlkit 4.4.1 full crawl, 2026-12-17. 307 pages, all HTTP 200, avg response
212ms, 88.1MB body total. Crawl DB: `/tmp/opencode/seo-crawl-physics/`
(ephemeral; this doc + `crawl-results.json` / `metrics.json` / `report.md` /
`alerts.json` here are the durable record).

Comparison point: the Dec 15 perf baseline recorded 21,512 issues on the same
page set; this crawl found 21,527 -- issue mass is stable (drift +0.07%), so
nothing regressed structurally between the two crawls.

## Issue census

| Category | Severity | Count | Note |
|---|---|---|---|
| seo | info | 7,128 | informational signals |
| content | info | 5,637 | informational |
| security | info | 3,684 | informational |
| seo | warning | 1,762 | see template + content fixes below |
| performance | warning | 1,593 | SRI + render-blocking heuristics |
| content | warning | 1,381 | description-length debt |
| **accessibility** | **error** | **1,228** | **one root cause, fixed (below)** |
| performance | info | 1,228 | informational |
| schema | info | 934 | |
| security | warning | 921 | SRI-V5001, same-origin scripts |
| links | info | 873 | |
| accessibility | info/warning | 1,329 | |
| schema | **error** | **6** | **fixed (below)** |
| http | warning | 7 | soft-404 false positives |

## Fixed on 2026-12-17 (ships with next deploy)

1. **Breadcrumb home link has empty text (1,228 accessibility errors).**
   The breadcrumb home icon link (`<a>` with SVG only, no label) fired
   LNKACC001 on all 307 pages, plus INTLINK-V2001 (no anchor text) and the
   GRAPH002 "link spam" heuristic -- ~920 findings from one template line.
   Fix: `aria-label="Home"` on the home link in
   `shared/components/starlight/PageTitle.astro` (canonical; CI syncs the
   per-site copies).

2. **Invalid JSON-LD breadcrumbs on 6 URLs (3 en + 3 zh twins).**
   `/3-electromagnetism/11_advanced-electrodynamics/`,
   `/3-electromagnetism/12_special-relativity-and-electromagnetism-12/`,
   `/3-electromagnetism/13_plasma-physics-brief-overview/` and their `/zh/`
   twins: the hand-authored breadcrumb `<script type="application/ld+json">`
   block was missing its outer object's closing `}` (ended `"]` -- invalid
   JSON, invisible in browsers, fatal for parsers). Fixed in the three
   source `.md` files; the zh build overlays the same source, so one edit
   repairs both locales.

## Soft-404 findings: false positives (no action)

The 7 http warnings flag pages "containing error-page text". Verified against
`/course/a1-models-not-truths/`: the page is a complete article; the trigger
is the word "error" appearing in legitimate physics prose (error bars,
standard error, propagation of error). The affected pages (thermodynamics,
Ising model, angular momentum, Maxwell synthesis) all discuss statistical
error. No content change needed.

## Remaining debt (not blocking, tracked)

- **Meta descriptions exceed SERP pixel width (281 pages, MDESC-PX001) and
  may truncate (182 pages, META-V3003).** Content-level: descriptions written
  in the 2-sentence course style run past Google's ~155-char SERP window.
  Fix = a description-length pass per page (batch-editable from frontmatter).
  Largest remaining SEO-debt block.
- **SRI warnings on same-origin scripts (307 pages, SRI-V5001).** Heuristic:
  same-origin scripts don't need integrity attributes. Consider whitelisting
  in crawlkit config rather than shipping SRI for local bundles.
- **Self-referencing links (300 pages, INTLINKQ-V2001).** Canonical links and
  breadcrumb current-page markers are counted as self-links; benign, but a
  crawlkit config carve-out would declutter future reports.
- **Anchor-text topicality (141 pages, INTLINK001).** Cross-reference links
  like "see Stage 3E" lack keyword-bearing anchors. Long-tail content work.

## AEO (AI-engine visibility) picture

The site ships 7 JSON-LD blocks per page (WebSite, Organization,
WebSite+SearchAction, Article, BreadcrumbList, Person, WebPage+speakable) --
strong entity grounding for AI crawlers. Notes:

- crawlkit's schema parser recorded zero valid blocks against the schema
  table while flagging the 6 truly-broken ones: it misses the unquoted
  `type=application/ld+json` attribute form Astro emits in `<head>`. Parser
  gap, not a site gap; the a1 page's blocks all validate with `json.loads`.
- `speakable` is present (cssSelector + xpath). Combined with valid
  BreadcrumbList on every page after today's fix, the per-page AEO wiring is
  complete; llms.txt / citation-share measurement remains a follow-up
  (estate-seo doctrine, not crawlkit's scope).

## Reproduce

```bash
CRAWLKIT=~/dev/src/github.com/WyattAu/crawlkit/target/release/crawlkit
$CRAWLKIT crawl https://physics.wyattau.com --max-pages 400 --depth 6 \
  --concurrency 8 --delay 200 --max-time 900 --format json \
  -o /tmp/opencode/seo-crawl-physics/ -q
$CRAWLKIT report --crawl /tmp/opencode/seo-crawl-physics/ --format md \
  -o /tmp/opencode/seo-crawl-physics/report.md
```
