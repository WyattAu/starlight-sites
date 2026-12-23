# Demand Map: What the World Is Searching For

The first readout from the fleet's search API (`search.wyattau.com/api/analytics`),
2026-12-21. Sample size caveat: the search tracking is young -- the trends are
directional, not statistical. This document is re-generated each monthly crawl.

## The headline numbers

| Metric | Value |
| --- | --- |
| Zero-result rate | **41.6%** (57 zero-result queries) |
| The template bug | `{search_term_string}` ×24 -- crawlers executing the SearchAction template variable; **fixed** (the guard in `search-api/handlers.js`) |
| The real zero-result queries | 23 across ~9 distinct topics |

## The demand-ranked content gaps

### The econometrics cluster (12+ queries) -- the strongest signal

`gauss-markov` ×7, `Eicker` ×2, `Shephard` ×2, `Hotelling` ×2, `slutsky` ×1 --
a coherent demand for **econometrics**: the Gauss-Markov theorem (the BLUE
proof), the Eicker-Huber-White robust standard errors, Shephard's lemma,
Hotelling's lemma, the Slutsky equation.

**Action**: an econometrics track or section on the finance site. The demand
precedes the content -- this is the first cluster the readout has produced.

### Attenuation (6 queries)

Physics (signal attenuation) and networking (fiber/cable attenuation) both
apply. The networking site and the physics waves track are the natural homes.

### Fractional calculus (3 queries, with typos)

`fractipn`, `fractiona`, `fractional` -- the fractional derivatives/calculus.
A niche topic; batch with the maths track's advanced content.

## The successful-query signal

The top queries by count are single-digit -- the search tracking is too young
for the successful-query analysis. Re-read at the Feb 1 crawl.

## The kit-usage heatmap (the performance track's citations)

| Kit | Citations |
| --- | --- |
| uring-kit | 7 |
| clawdius | 5 |
| fetch-kit | 3 |
| crawlkit | 2 |
| aperture-vault | 2 |
| telemetry-kit, tantivy-ext, simd-tokenizer, retry-backoff, metrics-kit | 1 each |

uring-kit dominates (the I/O chapters' case study). The under-cited kits
(simd-tokenizer, tantivy-ext, metrics-kit) are the next chapter targets.

## The actions

1. **Done**: the template-query guard in `search-api/handlers.js` (24 polluted
   hits stop landing in the analytics).
2. **Queued**: the econometrics content (the finance site) -- the demand is
   coherent and concentrated.
3. **Queued**: the attenuation content (the networking site or the physics
   waves track).
4. **Re-read**: Feb 1 crawl -- the zero-result rate after the guard + the
   regen, and the successful-query volume.
