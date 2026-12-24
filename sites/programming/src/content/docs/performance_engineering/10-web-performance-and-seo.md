---
date: 2026-12-21T00:00:00+00:00
title: "Web Performance and SEO: Measuring What the Crawler Sees"
description: "Core Web Vitals, the rendering path, crawl budget, and the AEO layer -- the capstone where the course's measurement discipline is applied to a site itself, with the fleet's astro 7 upgrade, QC gates, monthly crawls, and content consolidation as the case studies."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "Programming", "url": "https://programming.wyattau.com"}, {"name": "Performance Engineering", "url": "https://programming.wyattau.com/performance_engineering/"}, {"name": "Web Performance and SEO", "url": "https://programming.wyattau.com/performance_engineering/web-performance-and-seo/"}]
}
</script>

**The Defect.** Every technique in this track so far shortened a path between
data and compute. The web inverts the geometry: the data is far, the compute is
on someone else's phone, and the "users" include programs -- search crawlers
and AI answer engines -- that judge the site by what they can fetch and parse,
not by what it looks like. A slow page is therefore three failures at once: a
human abandoned mid-load, a crawler that spent budget and gave up, and an
answer engine that could not ground an entity in the content. This chapter
closes the track by applying its own rules -- measure first, gate the result --
to a live site estate.

**The One-Line Reveal.** A web page's performance is measured twice, by a
person's patience and by a crawler's budget -- and the same discipline that
ratchets coverage upward will ratchet visibility upward, because both are just
numbers a gate refuses to see fall.

**History.** Google announced the Core Web Vitals in May 2020 and folded them
into ranking signals in 2021, converting folklore ("pages should feel fast")
into three named measurements with thresholds. First Input Delay was replaced
by Interaction to Next Paint in March 2024, because tapping a page that freezes
for two seconds should register as slow even if the tap itself was recorded.
The AEO layer is younger still: `llms.txt` emerged in 2024 as a proposal to
give inference-time readers a curated index, on the model that had already
proven itself for crawlers with `robots.txt` and for browsers with sitemaps.
The estate's own timeline is visible in its git log: a full SEO audit in
November 2026, the hub-and-spoke canonical policy adopted from its findings,
and the astro 7 relanding in December 2026.

## 1. The Core Web Vitals: what the field measures

Three numbers, each with a "good" threshold, each assessed at the **75th
percentile of real user sessions** (field data from the Chrome UX Report --
not a lab run on a developer laptop):

<div class="table-wrap">

| Vital | Measures | Good threshold |
| --- | --- | --- |
| LCP | when the largest content element paints | $\le 2.5$ s |
| INP | worst-ish interaction latency: event to next paint | $\le 200$ ms |
| CLS | layout shift impact accumulated over the session | $\le 0.1$ |

</div>

The design intent is that each vital captures a distinct failure [class](/glossary/). LCP
loads the question "is the main thing there yet" onto one element, so
optimising it means shortening the whole path to that element. INP exists
because responsiveness is not loading: a page can paint instantly and still
hang for seconds on the first tap while hydration monopolizes the main [thread](/glossary/).
CLS punishes content that arrives late and shoves settled content aside -- the
metric that made "reserve space for images and embeds" a ranking-adjacent
requirement rather than a style preference.

The percentile choice matters for how you optimise. You are not shaving the
median; you are dragging the unlucky quarter of sessions (slow phones, bad
radio, cold caches) under the threshold. That is why lab tools are useful for
diagnosis but not for verdicts: the field data is the number the gates and the
ranking signal actually read.

## 2. The rendering path and the weight of a page

The browser's contract is unforgiving: HTML is parsed, CSS is collected into
the render [tree](/glossary/), and **no pixels appear until all render-blocking CSS of the
critical path has arrived**; synchronous scripts block the parser outright. LCP
decomposes along that path:

$$
T_{\text{LCP}} = T_{\text{TTFB}} + T_{\text{render-block}} + T_{\text{resource}} + T_{\text{paint}}
$$

and the decomposition is the diagnostic: the term that dominates names the
fix. A LCP dominated by time-to-first-byte is an origin problem (server work,
cache misses, redirects); one dominated by render-blocking assets is a delivery
problem (critical CSS, defer, `font-display`); one dominated by the resource
itself is a weight problem (unoptimized hero images are the classic).

Page weight plays a second, less advertised role: **it is crawler cost**.
Search engines allocate each site a crawl budget -- requests per unit time --
and budget is consumed by every byte and every hop a crawler spends. A bloated
page spends the same budget more slowly, which stretches the time between
re-crawls and delays index freshness; a slow origin compounds it, because
crawlers throttle their rate against unresponsive servers. Weight and speed
are thus SEO concerns before they are user-experience concerns.

## 3. The SEO overlap: reachability is the real metric

Crawl budget is the mechanism, but the invariant it protects is simpler:
**content that cannot be fetched at its canonical URL does not exist for
search**. Everything else in technical SEO -- sitemaps, canonical tags,
redirect hygiene, stable slugs -- exists to keep that invariant true at scale.
The failure classes are correspondingly unglamorous: a page linked only from a
page the crawler rate-limits, a slug that changed without a redirect, two URLs
serving one document so the signal splits, a sitemap entry that 404s.

This is where the course's discipline transfers unchanged. Chapter 2's rule --
instrument before intervening -- becomes: **audit before publishing**. The
estate ran exactly that audit (November 2026) and its findings drove a written
canonical policy: one primary site per topic, hub pages as the linking spine,
and the root domain grown into a topic directory. The audit's fixes were not
one-off; they became gates so the regressions became impossible, which is the
pattern the next two sections make concrete.

## 4. The AEO layer: answering machines

AI answer engines are a third reader class with its own economics. A crawler
indexes; an answer engine **selects and cites** a handful of sources per
answer, so visibility means being selected, and selection favours content a
model can ground: stable headings, self-contained sections, unambiguous entity
names, and machine-readable statements of what a page *is*.

Three levers dominate:

- **Structured data as entity grounding.** JSON-LD asserts facts in a grammar
  the reader cannot misparse: this page is a course chapter in this track, by
  this author, in this position (the breadcrumb markup at the top of every
  chapter in this track is exactly that [assertion](/glossary/)). Structured data turns
  "probably a tutorial" into a typed, citable entity.
- **`llms.txt` as a curated index.** The file gives inference-time readers the
  site map a model should prefer, in markdown, with the canonical links --
  the estate serves one per site and one for the whole network.
- **Citability of the prose itself.** Short self-contained sections with
  descriptive headings get quoted; a 900-word wall of text with a clever title
  does not. AEO rewards the same writing discipline the depth linters in this
  repo already enforce.

The trap to avoid is treating AEO as tags alone. Grounding fails if the entity
the markup names cannot be reached, read, and verified at a stable URL -- which
is why this section sits after section 3, not before it.

## 5. The estate case study: the dependency posture

The fleet's web-performance platform is this [repository](/glossary/): forty-plus Starlight
sites built on one shared component library, validated by one pipeline. Its
most instructive performance decision is not a caching layer -- it is the
**astro 7 upgrade** (PR #26, landed December 2026), and its motivation was the
dependency posture, not a feature.

Before the reland, the dependency tree carried 134 known vulnerabilities by
`bun audit`. The upgrade moved the framework floor to astro 7.5.2 and rebuilt
the surface deliberately: **32 documented overrides** in the root
`package.json` now pin transitive dependencies -- katex, mermaid, dompurify,
sharp, zod, and two dozen more -- each a chosen floor rather than an
accidental resolution. The result is `bun audit` **zero**: a dependency
surface where every known vulnerability is closed and every deviation from
upstream resolution is a written decision.

Why is this a performance chapter? Because the dependency posture is the
*precondition* for every measured improvement this chapter describes. A tree
with 134 open alerts cannot be upgraded, reprovisioned, or re-baselined
without triage friction, so measurement cadence dies and the site freezes. The
zero-alert floor is what makes the monthly regression layer of section 7
cheap to run and cheap to trust. Speed of iteration is a performance feature
of the engineering [process](/glossary/), and the audit gate is its enabler.

## 6. Enforced measurement: the ratchet and the six-rule gate

The repo's central dogma appears verbatim in its roadmap: "measurement first;
content second; gates [lock](/glossary/) it in." Two mechanisms give the dogma teeth, and
both are chapter 2's ratchet applied to themselves.

The **coverage ratchet** lives in the CI workflow: component tests run under
`vitest --coverage`, and the thresholds in `vitest.config.ts` were set just
below the values measured in August 2026, with the standing rule that they
"may only be raised" -- shared utilities held at 90% lines, 90% branches,
95% functions; i18n higher still; components re-baselined once, in December
2026, from measurements rather than aspiration. A breach fails the build. The
ratchet's genius is that it converts "we should test more" from a plea into a
number that cannot silently regress.

The **six-rule QC gate** applies the same idea to the site's actual product,
the question ladders at the bottom of every chapter. The auditor script
(`.loop/audit-questions-4c.py`) mechanically checks every ladder in every
site: eight items, at most two opened by pure recall stems, zero answers that
echo a ten-word phrase from the page body, zero answers under 60 characters,
a trap sentence naming the wrong path, a nudge layer on the hard slots, and
one difficulty tag per item. Since version 1.4 the gate is blocking: a ladder
that cannot demonstrate its own quality does not ship. Measurement is not a
reviewer's opinion; it is a diff the CI refuses.

## 7. The regression layer and the findability lesson

Measurement without cadence decays, so the estate runs its visibility checks
on a timer. The flagship audit (`scripts/crawlkit-flagship-audit.sh`) crawls
the two flagship sites monthly -- 400 pages each, depth 6, four concurrent
workers, a 200 ms politeness delay, a 900-second cap -- writing crawl JSON
*and* a markdown report, keeping the last twelve runs, and scheduling the
whole chain as a systemd user timer. The stored JSON makes cross-run
comparison a diff: analyzers over SEO (meta, schema, link health), AEO
(agent discovery and readiness), accessibility, and security headers, so a
regression in any layer surfaces as a named delta between last month and this
one. This is a regression suite for visibility -- the crawl is the test run,
the compare is the assertion.

The findability lesson came from the audit's findings. Ten study guides on
the exam-prep sites each served two canonical roles at one URL: the course
index a visitor lands on and the deep guide the search engine should rank.
Both roles diluted each other, and the guides were "shadowed" -- present at a
URL, but not reachable *as* what they were. The fix (commit `bb736aa2c`)
split each into a hub `index.md` plus a `study-guide.md` subpage across ten
sites: chemistry's organic-chemistry guide, AP biology and citizenship,
the US driving theory test, five GCSE subjects, and SAT mathematics. The
general rule it encodes: **a page whose canonical role is ambiguous is
unreachable by intent, and that is a performance bug** -- it fails the
same invariant as a slow origin, just on the crawler's side of the wire.

## 8. In this estate

- **The dependency posture**: the root `package.json` `overrides` block
  (32 pinned floors: astro `^7.2.10`, katex `^0.18.2`, dompurify, sharp, zod,
  and more) plus `docs/roadmap.md`'s astro7-reland entry -- PR #26, astro
  7.5.2 on main, `bun audit` zero where the tree previously carried 134 known
  vulnerabilities. Section 5's case study, citable to the file.
- **The enforced-measurement layer**: `.loop/audit-questions-4c.py` (the
  six-rule ladder auditor, blocking since v1.4) and the coverage ratchet in
  `.github/workflows/ci.yml` with thresholds in `vitest.config.ts` "set just
  below the measured values and may only be raised" -- plus
  `tests/components/jsonld-seo.test.ts`, which regression-tests the structured
  data section 4 argues for.
- **The measurement layer**: `scripts/crawlkit-flagship-audit.sh` -- the
  monthly 400-page crawls of the flagship sites with kept JSON for cross-run
  compare, the systemd user timer, and the twelve-run retention of section 7.
- **The findability case**: commit `bb736aa2c`, "hub+subpage split for 10
  shadowed study guides" -- ten files split into `index.md` hubs plus
  `study-guide.md` subpages, the concrete application of the hub-and-spoke
  canonical policy that the November 2026 SEO audit (`docs/SEO-AUDIT-2026-11-01.md`)
  put in writing.

**Quick check.**
:::note[Quick check]

1. (E) Name the three Core Web Vitals, what each measures, and the common statistical treatment they share.
2. (E) What does a page's LCP decomposition into TTFB, render-blocking, resource, and paint terms buy you as an optimiser?
3. (M) A documentation page loads its title and body only after client-side hydration finishes. Explain the consequences for each reader class -- human, crawler, and answer engine -- and give one fix per class.
4. (M) Explain the causal chain from page weight to index freshness, naming the mechanism that connects them.
5. (M) Write the experiment that would show whether a site's INP regression came from a new script: what you compare, on what data, at which percentile.
6. (H) A dependency tree accumulates 134 known vulnerabilities. Explain why an audit-zero floor plus pinned overrides is a precondition for a monthly measurement cadence rather than a separate hygiene project.
7. (H) Derive the canonical-role rule from the shadowed-guides case: why does one URL serving two roles fail both, and what properties must the split pages have for the crawl data to confirm the fix?
8. (H) Design the visibility regression suite for a forty-site documentation estate: what to crawl, what to keep between runs, which delta pages a human, and how each choice maps onto the testing concepts from chapter 2.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: the three readers fail in different phases -- one stares at a blank main thread, one sees an empty document, one has nothing to ground -- match each failure to its phase, then to a fix that moves content earlier.

Slot 7: a canonical URL answers one question per address -- ask which question each role asks, then what signal would tell a crawler the answer moved instead of vanished.

</div>
<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** LCP times the paint of the largest content element (good at or under 2.5 seconds), INP times interaction to next paint (200 ms), CLS accumulates layout-shift impact (0.1). All three are judged at the 75th percentile of real field sessions, so the unlucky quarter of traffic defines the score.
**2.** The decomposition turns one bad number into four candidate causes: whichever term dominates names the layer to fix -- origin work for TTFB, critical CSS and deferral for blocking, image compression for the resource, and layout stability for paint. It converts a verdict into a diagnosis.
**3.** The human sees a shell then a late flash of content, with INP suffering while hydration holds the main thread; the crawler indexes an empty or thin document and ranks a ghost; the answer engine has no text to ground, so the page is never selected. Fixes: prerender or SSG the content for the fetchers, split or defer the hydration bundle for the person, and emit the structured data statically for the machine.
**4.** Weight raises fetch cost per page; crawlers meter each origin by budget and throttle against slow responses, so heavy pages consume budget faster and stretch the interval before the next visit. Index freshness falls because updates wait longer in the [queue](/glossary/) that the budget order determines.
**5.** Same build, same device class, same field percentile: compare INP distributions at the 75th percentile for sessions that touch the new script against those that never do, across a version boundary. A gap localised to exposed sessions indicts the script; a uniform gap indicts the platform.
**6.** The cadence depends on cheap, trustworthy redeploys: a tree with open alerts turns every base image bump and framework floor move into a triage project, so the monthly compare stops being run and the ratchet rots. Audit zero plus written overrides keeps iteration cost near zero, which is what keeps the measurement layer alive.
**7.** One address should answer one question: the index asks "what is this course", the guide asks "teach me the topic", so links and rankings split between them and neither accumulates full signal. The split pages need distinct intents, cross-links in both directions, and updated canonicals; the crawl then confirms it by showing each URL ranking and indexed for its own intent instead of competing for one.
**8.** Crawl on a schedule with fixed politeness (the monthly flagship pattern), store full JSON so any analyzer can be re-run retroactively, compare across runs and page on new failures in link health, schema validity, or agent discovery, and treat stable deltas as new ratchet floors. It is the microbenchmark-to-production ladder inverted: the crawl is the field measurement, the compare is the benchmark diff, and the gate is the ratchet.

The trap is optimising the metric instead of the reader: a team can chase a
lab Lighthouse score with tricks that field data never rewards, while the
canonical invariant -- content fetchable at one address, readable by all three
reader classes -- quietly stays broken.

</div>
</details>
:::

## Cross-References

- [Measuring Before Tuning](/performance_engineering/measuring-before-tuning/) -- the measurement
  pyramid this chapter applies to a site instead of a [function](/glossary/).
- [The Memory Hierarchy](/performance_engineering/the-memory-hierarchy/) -- where the track began:
  the same costing discipline, at the hardware floor rather than the wire.
- [Batching](/performance_engineering/batching/) -- crawl budget and the monthly audit are the
  amortisation principle applied to visibility.
