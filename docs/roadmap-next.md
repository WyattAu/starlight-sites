# Roadmap Next: the fifty (2026-12-24)

The next fifty ways, persisted from the discussion wave. Organized by
category; the holds and the decision gates are marked. Wave one is in
flight: items 6, 5+28, 23/24, and 44.

## A. The actual sites — the reading experience

1. Chapter reading-page refactor: per-page-class typography (math chapters
   wider formula column, prose narrower measure) in the MarkdownContent
   override.
2. Generated chapter header: "chapter N of M", the reading-order pointer,
   prerequisite chips, reading time -- rendered from the route manifest +
   hub data. Zero hand maintenance.
3. Progress layer v2: device sync via aperture-vault + a per-site export.
4. Generated diagnostics blocks: the diag-* pages get the marker-block
   treatment (regenerated inventories, gate-checked).
5. The glossary as data: terms become a database; a generator auto-links
   the first occurrence per chapter. WAVE ONE.
6. Search anchor deep links: results carry the section anchor; the modal
   opens at the section. WAVE ONE.
7. Practice decks from fixtures at build time; the 3 held conversions ride
   the Jan 1 crawl pair.
8. The offline reading set: sw.js caches the hub + the first chapters.
9. The zh layer operationalized: HOLD (the cadence decision).
10. Print stylesheets per page class.

## B. Landing page + subject page, round two

11. Secondary hero actions (glossary, reading order).
12. Assessment mapping on the exam-board subject pages.
13. FAQPage JSON-LD on the landing pages (AI-engine visibility).
14. Per-track llms.txt sections.
15. Generated per-chapter social cards (astro og-image at build).
16. The "start here" button on every subject page.

## C. Analysis round four

17. The demand-map feedback measurement at the Feb 1 crawl.
18. Search click-through telemetry (the result rank clicked).
19. Orphan-count trending per run.
20. Gate-duration telemetry from the workflow API.
21. The AI-visibility benchmark (crawlkit + an LLM, monthly).
22. The success-query analysis at scale (Feb 1 volume).

## D. Preemptive prevention + rigor

23. Frontmatter SCHEMA validation (required fields, formats, vocab). WAVE ONE.
24. The tag vocabulary gate with fuzzy matching.
25. Redirect expiry flags (a date comment per entry).
26. External link-rot trending (lychee output per run).
27. Per-chapter review dates (bitrot extended).
28. Glossary coverage: every term linked from >=1 chapter. WAVE ONE.
29. The parse5-style accept registry with expiry checks.
30. The link-graph orphan-exemption audit.

## E. Performance, memory, complexity

31. The JS budget measured then blocking (the island-url fix landed; the
    numbers arrive on the next content-relevant canary run).
32. The CSS budget (middleware.css is 147KB unminified).
33. The island audit (ProgressBadge + ThemeCreator + ReviewQueueHost on
    every page).
34. Search-modal client-side caching.
35. Mermaid payload scoping (page-scoped loading).
36. KaTeX loading audit (the non-math sites).
37. Font subsetting audit.
38. Build memory trending.

## F. Dependencies + modularization

39. The starlight overrides in sync-shared: ALREADY ENFORCED (the Footer
    incident proved it) -- no work needed.
40. Config-parity deepening (the components-map keys, the integrations
    list, the versions).
41. The shared frontmatter schema (docsSchema extended).
42. The advisory outdated-report trend.
43. The unified practice components (prerequisite: item 7).
44. The gate registry: a machine-readable registry (name, tier, blocking,
    command) that ci.yml and deploy.yml are validated against -- the biome
    2.5.0/2.5.15 split was this drift class. WAVE ONE.

## G. Migrations + estate usage

45. The tantivy-ext eval for the search index.
46. The analytics warehouse (metrics-kit) -- gated on RUM.
47. The crawlkit loop ownership (the crawl-compare data feeding the
    practice-deck conversions).
48. The conformance-kit pattern for the gate suites.

## H. Metaprogramming + meta-level efficiency

49. The workflow generator: the shared step sequences generated from the
    gate registry (44). The biome split, permanently dead.
50. The advisory-to-blocking auto-promotion (clean for N runs promotes).
51. The self-describing gates (--describe aggregation).
52. The gate-cost budget (CI minutes trended).
53. The roadmap-as-dispatch-spec (the ledger compiles to dispatch batches).
54. The file-ownership leases (the dispatch contracts write a lease file).
55. The lesson-mining pass (the ledger incidents mine into AGENTS.md
    review proposals).
56. The gate-consolidation runner (20+ gates, one runner, per-gate flags).

## I. Reshaping infrastructure

57. The Pages-project consolidation eval (per-site isolation has real
    value; eval-only).
58. The incremental build eval (the content-layer cache for content-only
    changes).
59. The KV search index to the Worker-native index (the static half).
60. The build-matrix self-service (a one-site PR gets a one-site preview).

## Wave one (in flight)

- 6: search anchor deep links.
- 5 + 28: the glossary as data + the coverage gate.
- 23 + 24: the frontmatter schema + the tag vocabulary gates.
- 44: the gate registry lint.
