# Prompt Library — Versioned Agent Contracts

The proven agent contracts from the estate's content campaigns, distilled
from actual dispatches. Each contract is versioned; changes go through a
verification run before the version bumps.

## The contracts

| File | Use | Verified |
| --- | --- | --- |
| `physics-chapter-contract.md` | Authoring a physics/mathematics chapter section + QC ladders in an existing track file | 12+ chapters (E&M, QM, thermal, mechanics) |
| `parity-audit-contract.md` | Book-parity audit: mapping a textbook against the corpus | Taylor, Griffiths E&M ×2, Griffiths QM, Schroeder, Rudin |
| `gap-ladder-contract.md` | Closing audited gaps: sections + ladders in existing host chapters | Rudin S/M clusters, Schroeder gaps, Griffiths residuals |
| `verify-only-contract.md` | Re-verifying an agent's already-landed work against the current tree | The perf-track verification rounds |

## The dispatch method

See `.loop/qc-rediscovery-standard.md` for the working method:
disjoint-file ownership contracts, 3 concurrent agents maximum,
centralized mapping/doc updates by the orchestrating session,
verification runs by each agent before reporting.
