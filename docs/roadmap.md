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

## Phase 3 -- Parity (maths PAUSED at a defensible state; PHYSICS FRONT OPENED)

1. Spivak 3.1-3.5: DONE -- Stage G block 13 (graph-representation of solution sets,
   3 ladders). Rudin ch 9-11 audit: DONE (docs/comparisons/rudin-ch9-11-mapping.md:
   34/81 full, 40 partial, 4 uncovered, 3 divergent). Hatcher ch 1: DONE
   (Stage 3G shipped -- corpus at 272 ladders).
2. Frontier topics where our column is partial and the books are full:
   propositional logic + quantifier discipline (Stage A depth), Russell's
   paradox / diagonal construction (Stage D).
3. Rudin gap ladders: DONE (2026-12-18) -- 3C 4 (winding/solid-angle
   forms, Poincare lemma, period criterion), Stage I 5 (primitive route,
   polar/Gaussian/beta/Gamma), Stage G 14 (pathologies + Hessian test).
   Coverage 49/81 full, 0 uncovered; remaining partials named in rows.
4. Maths parity PAUSED (2026-12-18): 49/81 Rudin-full, all uncovered rows
   closed, remaining partials named in their rows. Revisit only on
   demonstrated audience demand. Matrix header stats refreshed.
5. PHYSICS PARITY FRONT (opened 2026-12-18): Taylor Classical Mechanics
   audit DONE + gap ladders DONE same day -- 43/59 full (73%), 11 partial,
   4 uncovered (Kepler time-of-flight, double-pendulum chaos, continuum
   elasticity, +1). New chapters: 17_drag-and-air-resistance,
   18_calculus-of-variations; extensions: 6_central-force-problems 6.7
   (scattering + Rutherford), 8_rigid-body-dynamics 8.10 (Foucault).
   Queue: Griffiths Electrodynamics -> Schroeder Thermal -> Griffiths QM.
   Pattern per book: audit -> map -> gap ladders -> gate-verified.
5. Non-goal: topics marked none in every book (e.g. intuitionistic logic) unless the
   course takes a documented divergent (divergent) position.

## Phase 4 -- Interactive layer (HELD, gated on data)

3 remaining markdown practice pages -> fixture-backed. HELD until the
monthly crawl pair shows what conversion did to physics practice pages
(`crawlkit compare` across two scheduled runs).

## Phase 5 -- Fleet posture

- Tiered standard: ADOPTED as policy (2026-12-18) -- flagships (physics,
  mathematics) carry the full QC standard; all other sites keep the fleet
  gates (KaTeX, depth, landing, link-graph, boilerplate).
- astro7-reland: still parked; dedicated-session prep recorded -- (1)
  rebase onto main (the branch's doc-gate em-dash failure predates main's
  Dec 15 sweep and self-heals on rebase), (2) fix the npm EOVERRIDE
  conflict: sharp@^0.35.5 override vs direct dependency, (3) re-run.
- zh translation cadence: DECISION PENDING (translate-on-ship vs lag).
- Stage A logic depth: DECISION PENDING (deepen vs mark divergent).

## Operating doctrine

Every phase ends with a gate flip so regressions are impossible: fix ->
verify -> block. Measurement first; content second; gates lock it in.
