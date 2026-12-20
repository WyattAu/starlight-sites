# Schroeder Thermal Physics: Chapter Mapping

Maps Daniel V. Schroeder's *An Introduction to Thermal Physics* (Oxford
University Press) to our physics corpus: the thermal track
(`sites/physics/src/content/docs/2-thermal-physics/`, 22 files from the
laws of thermodynamics through thermodynamics of information) plus the
course track's thermal chapters (`course/f1-f6`, `course/m1-m5`) and the
solid-state track where Schroeder's Debye and semiconductor content
touches it (`6-solid-state-physics/4`, `6`, `15`, `16`). Ladder chapters
carry `:::note[Quick check]` blocks (41 across the thermal and f/m
chapters); those are the problem-level anchors the citations lean on.

Honesty note: as with the Taylor audit, no physical copy of the book was
available to this audit. The 8-chapter table of contents follows the
book's known structure (~200 end-of-chapter problems total), but
problem-number endpoints are NOT verified against the text -- every
range carries a `~` prefix and the mapping is topic-level by
construction. Topics are the reliable unit here.

Coverage markers: ✓ = covered at comparable rigor (file + section
cited); ⚠ = partial (the missing piece is stated precisely);
✗ = no coverage; 🔄 = deliberate divergence.

## Chapter 1: Energy in Thermal Physics (~1.1-1.30, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~1.1-1.8 | Temperature, thermometers, zeroth law, thermal equilibrium | course/f1; 2-thermal-physics/1 §1.1 | ✓ |
| ~1.9-1.16 | Gases: pressure, ideal gas law, Avogadro, Boltzmann constant | course/f2; 21 §9 (ideal gas) | ✓ |
| ~1.17-1.24 | Kinetic theory: equipartition, molecular speeds | course/f3; 7 (equipartition QC4, RMS/most-probable speeds) | ✓ |
| ~1.25-1.30 | Heat, work, heat flow, real-world energy bookkeeping | course/f1, f4; 19 (transport) | ⚠ |

**Coverage: 3/4 ✓, 1/4 ⚠** -- the opening chapter is well covered on both
tracks. The partial: Fourier's law of heat conduction (conductivity,
gradient-driven flow) is never laddered -- 19 treats irreversible
transport at the Onsager/entropy-production level and f1 defines heat,
but the everyday conduction law with worked examples is absent.

## Chapter 2: The Second Law (~2.1-2.30, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~2.1-2.8 | Two-state systems, multiplicity, combinatorics | course/m1 §1 (worked example: two-state solid, Ponder peak attempt) | ✓ |
| ~2.9-2.15 | Fundamental assumption, microstates vs macrostates, fluctuations | course/m1 §1-2 | ✓ |
| ~2.16-2.22 | Einstein solid: multiplicity, two solids exchanging energy, Stirling | 14 (Einstein-solid section, 2026-12-20) | ✓ |
| ~2.23-2.30 | Ideal gas multiplicity, Sackur-Tetrode, width of the peak | 21 §9 (Sackur-Tetrode); 17; 8 (pitfall) | ✓ |
| ~2.x | Entropy definition, second law, arrow of time | course/f5; 1 §1.3 | ✓ |

**Coverage: 4/5 ✓, 1/5 ⚠** -- the counting route to entropy is fully
laddered (m1's fundamental postulate plus the two-state solid), and the
Sackur-Tetrode endpoint of the chapter is present where most treatments
stop early. The partial is Schroeder's signature model: the string
"Einstein solid" returns no hits anywhere in the corpus. m1 ladders the
*two-state* solid's multiplicity and m2/14 use Stirling's approximation,
but the harmonic-oscillator multiplicity Ω(q,n) = C(q+n-1, q) and the
two-Einstein-solids equilibration story (the canonical on-ramp to
temperature) are never worked.

## Chapter 3: Interactions and Implications (~3.1-3.30, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~3.1-3.8 | Temperature from the entropy slope, thermal equilibrium | course/m2 §1 (slope definition, spin-system thermometer) | ✓ |
| ~3.9-3.14 | Two-state paramagnet (microcanonical), multiplicity, equation of state | 14 (paramagnet problem: multiplicity, equation of state) | ✓ |
| ~3.15-3.20 | Negative temperature, pressure as ∂S/∂V, mechanical equilibrium | course/m2 §2 (negative T); 21 §15 (microcanonical μ) | ✓ |
| ~3.21-3.30 | Entropy and heat, T dS identities, latent heat | 1 §1.3; 10 + 11 (latent heat); 17 (heat capacities, response) | ✓ |

**Coverage: 4/4 ✓** -- the chapter's slope-of-entropy viewpoint is exactly
m2's framing, the paramagnet gets a full microcanonical problem in 14,
and m2 §2's negative temperature (hotter than infinity) goes beyond
Schroeder's treatment. The T dS identities and latent heat live in 1,
10/11, and 17.

## Chapter 4: Engines and Refrigerators (~4.1-4.20, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~4.1-4.10 | Heat engines, Carnot efficiency and the bound | course/f6 §1; 21 §4.1-4.2 | ✓ |
| ~4.11-4.15 | Refrigerators, heat pumps, COP | course/f6 §2 (reversed engine) | ✓ |
| ~4.16-4.20 | Real cycles: Otto, Diesel, steam | 21 §4.3 (Otto + Diesel, η = 1 - 1/r^(γ-1)); f6 (Otto in the power-plant ledger) | ⚠ |

**Coverage: 2/3 ✓, 1/3 ⚠** -- engines are a surprise strength: a dedicated
course chapter (f6) with an honest power-plant ledger worked example,
plus 21 §4 carrying the Otto and Diesel cycles with the compression-ratio
efficiency formula. The partial: the steam engine and external-
combustion narrative (Schroeder's historical lead-in) is absent, and the
real-cycle gallery stops at two idealised cycles.

## Chapter 5: Free Energy and Chemical Thermodynamics (~5.1-5.35, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~5.1-5.8 | Helmholtz and Gibbs free energies as work potentials | 1 §1.5; 21 §2 + §5 (F = maximum extractable work) | ✓ |
| ~5.9-5.14 | Electrochemistry: electrolysis, batteries, fuel cells | 21 §5.4 (2026-12-20) | ✓ |
| ~5.15-5.22 | Thermodynamic identities, Maxwell relations | 1 §1.6; 21 §3; 17 (response functions put them to work) | ✓ |
| ~5.23-5.28 | Phase transitions, Clausius-Clapeyron, latent heat | 10 + 11 (coexistence curve, Clausius-Clapeyron); 22 (practice) | ✓ |
| ~5.29-5.35 | Mixtures: entropy of mixing, chemical potential, osmosis | 21 §5.5 (2026-12-20); §11; 17 | ✓ |

**Coverage: 3/5 ✓, 1/5 ⚠, 1/5 ✗** -- the weakest chapter for us, and the
audit's main finding. Free energy as a work potential, the Maxwell
relations, and Clausius-Clapeyron are all solidly laddered. The ✗ is the
entire electrochemistry block: "electrolysis" and "osmosis" return zero
corpus hits, and the only fuel-cell mention is unrelated (solid-state
defects). Chemical potential exists in the corpus as the quantum-
statistical reservoir parameter (21 §11, microcanonical definition in
§15) and entropy of mixing is present (21, 2, 17), but osmosis, the
van't Hoff relation, and semipermeable membranes are not. The diamond
Gibbs-pressure example (metastability) is also absent -- our diamond
mentions are Debye θ_D and band-gap contexts.

## Chapter 6: Boltzmann Statistics (~6.1-6.25, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~6.1-6.6 | The Boltzmann distribution and its derivation | course/m2-m3; 21 §7 | ✓ |
| ~6.7-6.12 | The partition function and what it computes | course/m3 (the counting machine); 21 §8; 2 | ✓ |
| ~6.13-6.17 | Small systems: spin paramagnet, Schottky anomaly | 2 (Schottky peak problem, paramagnetic thermometer); m3 (spin-1/2 worked) | ✓ |
| ~6.18-6.25 | Ideal gas: translational Z, Maxwell speed distribution, effusion, mean free path | 7 (all of it: Gibbs paradox, barometric formula, Graham's law, mean free path) | ✓ |
| ~6.x | Ordering: classical statistics taught before quantum statistics | 7 derives Maxwell-Boltzmann as the classical limit of FD/BE | 🔄 |

**Coverage: 4/4 ✓, 1/4 divergent** -- the strongest chapter. The
partition-function machinery is a dedicated course chapter (m3), the
paramagnet appears in all three ensembles (14 microcanonical, 2
canonical with the Schottky peak, m3 partition-function worked), and
chapter 7 of our track covers Schroeder's ideal-gas material more
completely than Schroeder himself does (effusion, Graham's law, the
Gibbs paradox, and the barometric formula alongside the speed
distribution). The divergence is deliberate ordering: Schroeder teaches
Boltzmann statistics first and quantum statistics later; our track
derives the Maxwell-Boltzmann distribution as the dilute limit of the
quantum distributions and says so in 7's own framing.

## Chapter 7: Quantum Statistics (~7.1-7.30, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~7.1-7.5 | The Gibbs factor, grand canonical ensemble | 3 (dedicated chapter); 21 §11; 18 | ✓ |
| ~7.6-7.10 | Bosons and Bose-Einstein condensation | 5 (dedicated); 15; 21 §10 | ✓ |
| ~7.11-7.15 | Degenerate fermions: Fermi energy, degeneracy pressure, white dwarfs | 4 (finite-T Fermi gas); 15; 18 (white dwarfs) | ✓ |
| ~7.16-7.20 | Blackbody photon gas: Planck, Stefan-Boltzmann, Wien | 18 (photon gas, Stefan-Boltzmann, Wien in d dimensions); course/k1 | ✓ |
| ~7.21-7.25 | Debye theory of solids | 16 (dedicated); 6-solid-state-physics/4 (phonons) | ✓ |
| ~7.x | Semiconductors and the Fermi level (Schroeder's problem tail) | course/n2; 6-solid-state-physics/6, 15, 16 | ✓ |

**Coverage: 6/6 ✓** -- our corpus exceeds the chapter. Every section has a
dedicated or near-dedicated ladder: the grand canonical ensemble gets a
whole chapter (3), BEC and the finite-temperature Fermi gas likewise
(5, 4), blackbody radiation exists twice (18's modern photon gas and
k1's historical Kirchhoff-to-Planck narrative), Debye has a chapter plus
the phonon chapter in the solid-state track, and the semiconductor
content Schroeder only gestures at in problems is a full track
(solid-state 6, 15, 16).

## Chapter 8: Systems with Interactions (~8.1-8.15, topic-mapped)

| Schroeder ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~8.1-8.15 | Ising model: 1D transfer matrix, mean field, Monte Carlo | 6 (transfer matrix + Monte Carlo); 12 (mean field); 10 + 11 (Landau, universality); course/m5 | ✓ |

**Coverage: 1/1 ✓** -- Schroeder's shortest chapter is our deepest area.
Two dedicated Ising chapters (6 with exact transfer matrix and Monte
Carlo, 12 with mean-field theory), the Landau-theory chapter, the
fluctuation-dissipation chapter (13), and phase-transition practice
problems all go far beyond the book's introduction to interacting
systems.

---

## TOTAL: 30/33 row-groups fully covered (90%), 2 partial, 0 uncovered, 1 divergent

2026-12-20: the Einstein-solid on-ramp (14), electrochemistry (21 §5.4),
and osmosis/van't Hoff (21 §5.5) closed the audit's three biggest gaps.

The corpus is strong where the track's design put its weight: Boltzmann
statistics, the quantum distributions, and interacting systems (ch 6-8
are 11/11 ✓). The weakness is classical chemical thermodynamics (ch 5):
electrochemistry has nothing at all, osmosis/mixing applications are
half there, and the Einstein-solid on-ramp to the second law (ch 2) was
quietly replaced by the two-state solid.

## Gaps

| Uncovered / thin range | What is missing | Where the ladder belongs | Effort |
| --- | --- | --- | --- |
| ch 5 (~5.9-5.14) | electrochemistry: electrolysis, batteries, fuel cells -- ΔG as electrical work | 1_the-laws §1.5 extension or 21 §5 addition | M |
| ch 2 (~2.16-2.22) | Einstein solid: Ω(q,n) multiplicity, two solids equilibrating | course/m1 addition or 14 extension | S |
| ch 5 (~5.29-5.35) | osmosis, van't Hoff relation, semipermeable membranes | 10_phase-transitions extension or 21 §5 addition | S |
| ch 4 (~4.x) | steam engine / external-combustion worked cycle | course/f6 addition | S |
| ch 1 (~1.25-1.30) | Fourier heat conduction: conductivity, gradient-driven flow | course/f1/f4 addition or 19 extension | S |
| ch 5 (~5.23-5.28) | diamond metastability from the Gibbs-pressure argument | 10_phase-transitions worked example | S |

## Recommended next ladders (prioritised)

1. **Electrochemistry block (ch 5).** Gibbs free energy as electrical
   work: the reversible cell potential, ΔG = -nFε, electrolysis vs
   galvanic cells, fuel-cell efficiency vs heat-engine efficiency
   (which closes a beautiful loop with f6). The only fully uncovered
   chapter section in the book, and it connects the free-energy
   machinery we already have to the batteries students actually own.
2. **Einstein solid ladder (ch 2).** Ω(q,n) = C(q+n-1, q), the two-
   solids-exchanging-energy simulation story, and the large-N Stirling
   limit. This is Schroeder's canonical on-ramp to temperature, it
   feeds m1/m2 directly (the two-state solid is already there as the
   scaffold), and it repairs the one dishonest seam in the second-law
   ladder.
3. **Mixtures and osmosis (ch 5 tail).** Entropy of mixing is already
   in 21/2/17; add the semipermeable membrane, osmotic pressure, and
   the van't Hoff relation as the chemical potential's everyday
   payoff. Small effort, high experiential value.
4. **Small-effort sweep.** Steam-engine cycle paragraph for f6, Fourier
   conduction block for f1/f4, and the diamond Gibbs-pressure worked
   example in 10. Each closes one ⚠ row in a single sitting.
