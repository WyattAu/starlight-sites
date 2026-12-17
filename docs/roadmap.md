# Roadmap: Flagship Courses + Fleet

Maintained in sync with `.loop/qc-rediscovery-standard.md` (execution
ledger). Statuses updated as phases land.

## Locked-in state (2026-12-17)

- Physics (78 chapters) + Mathematics core course (27 stages, 141K words):
  **265 QC ladders, 100% compliant under a blocking CI gate**; KaTeX scanner
  0 hard (blocking); docs gate green; Lighthouse pilot green with CWV
  thresholds blocking; book parity: 18 books, 2,164 pairs; Spivak 103/108
  full + 5 partial; SEO/AEO baselines for both flagships.

## Phase 1 -- Measurement closure (IN PROGRESS)

| Item | Status |
|---|---|
| RUM via Cloudflare Web Analytics | WIRED, blocked on user token (`gh secret set CLOUDFLARE_ANALYTICS_TOKEN`) |
| Lighthouse CWV thresholds blocking (LCP 2.5s / CLS 0.1 / TBT 300ms lab; JS payload warn 150KB) | DONE (perf.yml) |
| Flagship SEO/AEO baselines (physics + mathematics) | DONE (docs/seo-baseline-*.md) |
| Meta-description campaign (170 physics descriptions trimmed of 281 flagged) | DONE -- verify via monthly re-crawl |
| Monthly flagship crawl: systemd timer + scripts/crawlkit-flagship-audit.sh | DONE |
| llms.txt / citation-share measurement | Phase 1.5 (estate-seo doctrine) |

## Phase 2 -- Quality debt burn-down (COMPLETE 2026-12-17)

1. Trap authoring: DONE -- 46 blocks re-trapped (physics 16 + maths 30),
   audit-verified, block-specific sentences.
2. Nudge authoring: DONE (1d rebuilt; remaining cosmetic issues logged).
3. Echo / bare / recall residuals: DONE (all 0) -> gate flipped to v1.4:
   6 blocking rules (tags/hint/trap + echo/bare/recall).
4. Meta descriptions: DONE (170 trimmed); px residue re-checked on re-crawl.

## Phase 3 -- Parity completion (1 book per session; Spivak CLOSED at 108/108)

1. Spivak 3.1-3.5: DONE -- Stage G block 13 (graph-representation of solution sets,
   3 ladders). Rudin ch 9-11 audit: DONE (docs/comparisons/rudin-ch9-11-mapping.md:
   34/81 full, 40 partial, 4 uncovered, 3 divergent). Hatcher ch 1: DONE
   (Stage 3G shipped -- corpus at 272 ladders).
2. Frontier topics where our column is partial and the books are full:
   propositional logic + quantifier discipline (Stage A depth), Russell's
   paradox / diagonal construction (Stage D).
3. Next ladders from the Rudin audit: 3C block 4 (winding/solid-angle
   forms, Poincare lemma, period criterion -- all four uncovered), Stage I
   change-of-variables route (primitive-mapping proof + applications),
   Rudin's pathology gallery (9.14-9.16, 9.26-9.28) + Hessian test (9.31).
4. Then per-book audits off `docs/comparisons/full-parity-matrix.md`
   (Folland 5+, algebra texts) -- audit, map, targeted ladders,
   gate-verified.
5. Non-goal: topics ❌ in every book (e.g. intuitionistic logic) unless the
   course takes a documented divergent (🔄) position.

## Phase 4 -- Interactive layer (HELD, gated on data)

3 remaining markdown practice pages -> fixture-backed. HELD until the
monthly crawl pair shows what conversion did to physics practice pages
(`crawlkit compare` across two scheduled runs).

## Phase 5 -- Fleet posture (DECISIONS PENDING)

- Tiered standard (recommended): flagships get the full QC standard; other
  sites keep the fleet gates (KaTeX, depth, landing, link-graph,
  boilerplate). Zero new work -- formalizes the status quo.
- astro7-reland DRAFT PR: land in a dedicated session or close; do not let
  it drift.
- zh translation cadence for new flagship stages: translate-on-ship vs
  accepted lag.

## Operating doctrine

Every phase ends with a gate flip so regressions are impossible: fix ->
verify -> block. Measurement first; content second; gates lock it in.
