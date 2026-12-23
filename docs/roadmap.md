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
5. PHYSICS PARITY FRONT (opened 2026-12-18):
   - Taylor Mechanics: DONE -- 46/58 full (79%), 11 partial, 0 uncovered,
     1 divergent. Gap chapters shipped: 17_drag-and-air-resistance,
     18_calculus-of-variations; sections: 6.7 scattering, 6.8 Kepler's
     equation, 8.10 Foucault, 11.4 double-pendulum chaos, 17.9 continuum.
   - Griffiths E&M: audited 31/52 (60%); ch 3 boundary-value ladders in
     flight (separation of variables, images, Legendre, multipoles).
   - Schroeder Thermal: audited 27/32 (84%) -- strongest book yet (ch 6-8
     at 11/11; the corpus often exceeds the book). Gaps: electrochemistry,
     Einstein solid, osmosis/van't Hoff.
   - Griffiths QM: audit in flight.
   - En route: the Jan 1 crawl + GSC readout steers the next campaigns.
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
- astro7-reland: MERGED via PR #26 (2026-12-20) -- astro 7.5.2 on main,
  bun audit ZERO (was 134), biome 2.5.15 exact, TS ~6, vitest/coverage-v8
  4.1.12. The dependency surface is now deliberate and documented (31
  overrides). Deploy/rollout on 43 sites: verdict via the pipeline.
- Audit gate (2026-12-23): domutils 4.1.2 + es-toolkit 1.53.1 overrides
  cleared the new advisory clusters; the parse5 GHSA-wp8c-jm64-5g84 HIGH is
  the documented machine-checked accept (--ignore in ci.yml + audit.yml:
  the only patched release 8.1.1 breaks the markdown pipeline, deploy
  51024205089). Remove the ignore when parse5 ships a patched release that
  renders.
- Post-deploy deep-URL smoke (2026-12-23): scripts/smoke-deep-urls.mjs
  samples root/hub/first/newest/mid per deployed site after the rollout;
  404 = hard fail; 429/5xx warn-only. mark-good no longer advances past a
  404ing deploy.
- Route manifest as data (2026-12-23): route-manifest.json (estate.data v1,
  3433 routes/48 sites) + scripts/route-manifest.mjs; removals block CI,
  additions noted. This is the safety net for the URL-shortening migration
  (strip numeric prefixes via slug overrides) -- which stays a dedicated
  session: it rewrites every internal cross-reference and needs a redirect
  map built and reviewed before any slug change lands.
- Hub coverage detector (2026-12-23): scripts/hub-coverage.mjs, advisory in
  CI. First readout: 86 uncovered tracks/48 sites (the languages hub alone
  skips 10 language tracks; programming skips 3; the maths sidebar was
  missing six graduate-track groups -- fixed same day). Cleanup then
  promote to --fail-strict.
- astro 8 prep (2026-12-23): docs/astro-8-prep.md -- watch triggers, the
  proxy-site trial plan, and the parse5 lesson applied forward.
- URL-shortening migration COMPLETE (2026-12-23): all 27 content sites
  publish unprefixed file slugs (`01_intro.md` -> `/intro/`; dir prefixes
  stay by design). ~1352 routes, ~12600 links rewritten site-aware by
  scripts/shorten-slugs.mjs; 2536 redirect lines validated by the blocking
  lint-redirects gate; one shared URL rule in scripts/lib/routes.cjs
  consumed by every URL gate + llms; deployed green (run 51266499961),
  old URLs 301 both slash forms. Five latent defects surfaced and were
  fixed at root (lint-links shortening, the biome 2.5.0/2.5.15 gate split,
  Starlight's index-id semantics, the docs-root empty id, the changed-areas
  SIGPIPE). Stripping DIR prefixes too is a separate, later decision.
- Hub/track-card component refactor: QUEUED as a fresh-session task. The
  prerequisites are in place (hub coverage at 0 uncovered, route manifest
  as data, the splash Card/CardGrid pattern in the flagship index pages).
  Design decisions to make first: the component API, the generated hub-data
  schema (estate.data envelope), and whether hubs become .mdx progressively
  (one flagship site first).
- zh translation cadence: DECISION PENDING (translate-on-ship vs lag).
- Stage A logic depth: DECISION PENDING (deepen vs mark divergent).

## Operating doctrine

Every phase ends with a gate flip so regressions are impossible: fix ->
verify -> block. Measurement first; content second; gates lock it in.
