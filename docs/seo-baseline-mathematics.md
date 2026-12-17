# SEO/AEO Baseline: mathematics.wyattau.com

Crawlkit 4.4.1, 2026-12-17. 307 pages, all HTTP 200. Companion to
`docs/seo-baseline-physics.md` (same day, same tooling) -- together they are
the flagship pair the scheduled monthly crawl tracks.

## Snapshot

| Signal | Physics | Mathematics |
|---|---|---|
| Pages | 307 | 307 |
| Total issues | 21,527 | ~21,000 (same class structure) |
| accessibility errors | 1,228 (home-link) | 1,228 (same root cause) |
| schema errors | 6 (fixed) | 2 (false positive, see below) |
| soft-404s | 7 (false positives) | 16 (same class) |
| Meta description flags | 281 pages | not in top warnings |

The identical a11y error count is the same template bug: the breadcrumb
home-link lacked an aria-label. The fix is merged
(`shared/components/starlight/PageTitle.astro`); this crawl ran against the
live site before the next deploy, so both baselines over-report it. Same for
the physics meta-description campaign: 170 descriptions were trimmed after
this crawl; the monthly re-crawl is the verification point.

## Mathematics-specific notes

- **SCHEMA-PARSE-ERROR on `/17-core-course/` (and zh twin): false positive.**
  All 7 live JSON-LD blocks parse clean (checked with strict parsing, no
  duplicate keys); the flagged page ships WebSite, Organization,
  SearchAction, breadcrumb, Article, Person and speakable blocks. Crawlkit's
  schema parser is the suspect (same parser misses the unquoted
  `type=application/ld+json` attribute form; see physics baseline). Monitor
  on the next scheduled crawl -- if it persists on a page we know is valid,
  it is a parser bug to file upstream.
- **TTFB002 on `/1-abstract-algebra/16_classification-of-groups-of-small-order/`**
  -- one slow-response page; single occurrence, watch on re-crawl before
  acting.
- **Soft-404s (16)**: same heuristic class as physics -- mathematics prose
  discusses "error" (error bars, standard error). Spot-verified class;
  re-verify one URL on the next crawl if counts jump.
- No meta-description warnings in the top set -- maths descriptions were
  written shorter than physics's.

## Reproduce

```bash
CRAWLKIT=~/dev/src/github.com/WyattAu/crawlkit/target/release/crawlkit
$CRAWLKIT crawl https://mathematics.wyattau.com --max-pages 400 --depth 6 \
  --concurrency 8 --delay 200 --max-time 900 --format json \
  -o /tmp/opencode/seo-crawl-maths/ -q
$CRAWLKIT report --crawl /tmp/opencode/seo-crawl-maths/ --format md \
  -o /tmp/opencode/seo-crawl-maths/report.md
```
