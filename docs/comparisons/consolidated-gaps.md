# Consolidated Content Gaps: What the Books Say We Are Missing

Aggregated from the per-book parity audits (2026-12-17 → 12-20). Each gap
links to the audit that identified it. Status: **closed** (content shipped),
**in flight** (agent dispatched), **open** (queued for a gap-ladder session).

The pattern for closing: one gap-ladder session per cluster, gate-verified,
mapping rows updated centrally. See `.loop/qc-rediscovery-standard.md` for
the working method.

## Griffiths, Electrodynamics (4th ed) : `griffiths-em-mapping.md` (42/53 = 79%)

| Gap | Status |
| --- | --- |
| Ch 2-3 boundary-value machinery: Laplace, uniqueness, images (plane + sphere), separation of variables, Legendre, multipoles | **closed** - 2_electrostatics §2.11 (2026-12-20) |
| Ch 1 vector analysis | **closed** - 0_vector-analysis (2026-12-20): the operator toolkit, the Dirac delta, Helmholtz; ch 1 at 4/5 |
| Curvilinear scale factors (ch 1 residual) | open (S) |
| Ch 4 dielectric tail: dipole force/torque + dielectric boundary-value problems | open (M) - a natural §2.11 sequel |
| Ch 10: Jefimenko's explicit E/B integrals (retarded potentials exist; the integrals don't) | open (S) |
| AC normal-incidence r/T ladder | open (S) - the 4-optics track needs it as an EM foundation |

## Griffiths, Quantum Mechanics (3rd ed) : `griffiths-qm-mapping.md` (49/52 = 94%)

| Gap | Status |
| --- | --- |
| Ch 6 symmetries: translation operator + the conservation-from-commutator chain assembled | **closed** - 6_angular-momentum §6.8 (2026-12-20) |
| Ch 10: adiabatic theorem exercised + Berry phase | **closed** - 12_time-dependent-perturbation-theory §12.5 (2026-12-20) |
| Ch 9: Rabi formula derived (the weak-drive limit of the Golden Rule) | **closed** - 12_time-dependent-perturbation-theory §12.4 (2026-12-20) |
| Hyperfine / 21-cm line | **closed** — 6_angular-momentum §6.9 (2026-12-20) |
| Feynman-Hellmann theorem | **closed** — 5_one-dimensional-problems §5.3.3 (2026-12-20) |

## Schroeder, Thermal Physics : `schroeder-thermal-mapping.md` (27/32 = 84%)

| Gap | Status |
| --- | --- |
| Electrochemistry: ΔG-as-electrical-work, Nernst, battery thermodynamics | **in flight** |
| Einstein solid: the Ω(q,n) on-ramp to temperature | **in flight** |
| Osmosis / van't Hoff: semipermeable membranes | **in flight** |
| Steam-engine narrative (engines are otherwise a strength) | open (S) |

## Taylor, Classical Mechanics : `taylor-mechanics-mapping.md` (46/58 = 79%)

Zero uncovered rows. 11 partials remain, the named ones:
- Boundary layers (referenced via e7, not laddered)
- Soap film (an interleaving problem; brachistochrone/catenary are laddered)
- The steam-engine narrative class and the remaining sharpness exercises

## Rudin, Principles ch 9-11 : `rudin-ch9-11-mapping.md` (49/81 = 60%)

The largest remaining block: 29 named partials. The audit's own priority
table, with the round's closures removed:

| Gap | Where | Effort |
| --- | --- | --- |
| 9.7, 9.10: bounded-partials continuity; convex sharpness | Stage G block 5 | S |
| 10.17-10.20: square/cube chain tilings | 3E block 1 | S |
| 11.16-11.17: orthogonality applications | Stage I block 7 | S |
| 10.29-10.32: Gram identity, Green identities, Möbius | 3D blocks 2-3, 6 | M |
| 11.3-11.15 cluster: a.e. FTC, Fubini caution, measurability | Stage I blocks 2-5 | M |

The three S-effort rows form one gap-ladder session.

## Spivak, Calculus on Manifolds : `spivak-exercise-mapping.md`

**108/108 ; complete.** No gaps.

## The next gap-ladder session

1. The three S-effort Rudin rows (one session).
2. The Griffiths QM stragglers (hyperfine, Feynman-Hellmann) if the
   demand readout shows QM formalism traffic.
3. The E&M re-derived audit's remaining gaps (when the re-derivation lands).
