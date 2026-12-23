# Prompt Library -- Versioned Agent Contracts

The proven agent contracts from the estate's content campaigns, distilled
from actual dispatches. Each contract is versioned; changes go through a
verification run before the version bumps.

## The versioning protocol

1. **Bump rules.** PATCH (v2.0 -> v2.1): wording, added examples, no change
   to what the agent must produce. MINOR (v2 -> v3): a new section that adds
   obligations without changing existing output shapes. MAJOR (v2 -> v3): any
   change to the ladder format, the verification command set, or the
   reporting contract -- anything downstream consumers (gates, mappings,
   orchestrators) parse.
2. **The green-verification gate.** A contract bump lands only after a
   dispatch run against the current tree whose agent report passed the
   contract's own verification commands. Record the run in the changelog
   below (date, dispatch, files, verdict) BEFORE bumping the version header.
3. **One heading per contract.** The version lives in the contract's `#`
   heading (`## Task shape` sections stay stable across versions so diff
   reviews stay small).
4. **Retirement.** A contract unused across two consecutive content campaigns
   moves to `.loop/prompts/retired/` with a one-line reason in its header;
   the README table drops it.

## The changelog

| Date | Contract | Change | Evidence |
| --- | --- | --- | --- |
| 2026-12-20 | gap-ladder-contract v2 | The six-rule gate v1.4 made blocking; .mdx aside shape pinned | Rudin S/M, Schroeder, Griffiths dispatches |
| 2026-12-23 | gap-ladder-contract v2 (new-track variant) | First verified use in NEW-FILE mode: a new site track (econometrics/finance), new site sections (attenuation), a new standalone chapter (fractional calculus). Confirms the contract's verification set covers new-file dispatches unchanged | econometrics + attenuation + fractional dispatches (2026-12-23) |
| 2026-12-23 | gap-ladder-contract v2.1 | PATCH: the frontmatter-YAML check added to the verification set after the unquoted-colon title escaped every gate and failed the deploy (run 51245120148). Same output shape, one more check | the fractional-calculus fix commit |

## The contracts

| File | Use | Verified |
| --- | --- | --- |
| `physics-chapter-contract.md` | Authoring a physics/mathematics chapter section + QC ladders in an existing track file | 12+ chapters (E&M, QM, thermal, mechanics) |
| `parity-audit-contract.md` | Book-parity audit: mapping a textbook against the corpus | Taylor, Griffiths E&M ×2, Griffiths QM, Schroeder, Rudin |
| `gap-ladder-contract.md` | Closing audited gaps: sections + ladders in existing host chapters; also new-file tracks/chapters (see changelog) | Rudin S/M clusters, Schroeder gaps, Griffiths residuals, the demand-steered trio |
| `verify-only-contract.md` | Re-verifying an agent's already-landed work against the current tree | The perf-track verification rounds |

## The dispatch method

See `.loop/qc-rediscovery-standard.md` for the working method:
disjoint-file ownership contracts, 3 concurrent agents maximum,
centralized mapping/doc updates by the orchestrating session,
verification runs by each agent before reporting.
