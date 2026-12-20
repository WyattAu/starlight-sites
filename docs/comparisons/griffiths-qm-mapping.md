# Griffiths Quantum Mechanics: Chapter Mapping

Maps David J. Griffiths, *Introduction to Quantum Mechanics* (3rd ed., Cambridge
University Press, 2018) to our physics corpus: the university-track ladders in
`sites/physics/src/content/docs/5-quantum-mechanics/` plus the QM chapters of
the course track (`course/k1-k5`, `l1-l2`, `m4`, `n1-n2`). The research-level
catch-all `5-quantum-mechanics/18_quantum-mechanics-ii` carries a surprising
share of the parity below and is cited heavily.

Honesty note: no physical copy of the book was available to this audit. The
12-chapter table of contents follows the 3rd edition's known structure, but
problem-number endpoints are NOT verified against the text -- every range
carries a `~` prefix and the mapping is topic-level by construction. Griffiths
runs ~85-problem per-chapter end sets; our track has no equivalent single end
set per chapter, and the problem inventory is counted where it exists.

Anchor note: unlike the mechanics ladders, the QM track carries **no
`:::note[Quick check]` blocks at all**. Its proof-level anchors are Recall
prompts (front-of-file retrieval prompts), explicit `**Theorem**/_Proof_`
pairs, worked examples, and Interleaving problems. Citations below point at
those. A second anchor quirk: several later chapters use stale internal
section numbers (`14_wkb-approximation` is §13.x, `11_variational-methods` is
§10.x, one scattering worked example is labelled 12.2) -- cite by file and
section heading, not by internal number.

Coverage markers: ✓ = laddered at comparable rigor; ⚠ = partial (the missing
piece is stated precisely); ✗ = not covered; 🔄 = deliberate divergence.

## Chapter 1: The Wave Function (~1.1-1.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~1.1-1.3 | Wave function, Born rule, statistical interpretation | 2_postulates-of-quantum-mechanics §2.1; 3_wave-functions-and-the-schrodinger-equation §3.1; course/k3 | ✓ |
| ~1.4 | Normalisation, probability density and current | 3_wave-functions §3.4, §3.6; 9_problem-set P5, P6 | ✓ |
| ~1.5 | Momentum, expectation values | 4_operators-and-observables §4.5; 3_wave-functions §3.8 | ✓ |
| ~1.6 | Uncertainty principle (statement level) | 4_operators §4.3-4.4; course/k5 | ✓ |

**Coverage: 4/4 ✓** -- the opening chapter is fully laddered. Our corpus goes
further than Griffiths here on the probability side: the continuity equation
is derived (§3.4) and unitarity of time evolution gets its own section (§3.5).

## Chapter 2: Time-Independent Schrödinger Equation (~2.1-2.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~2.1 | Stationary states, TISE from TDSE | 3_wave-functions §3.2-3.3 | ✓ |
| ~2.2 | Infinite square well | 5_one-dimensional-problems §5.1; 3_wave-functions §3.7 | ✓ |
| ~2.3 | Harmonic oscillator: series solution AND ladder operators | 5_one-dimensional §5.2 (Hermite polynomials) + §5.2.1 (ladder operators) | ✓ |
| ~2.4 | Free particle, wave packets, parity, virial theorem | 5_one-dimensional §5.3, §5.3.1, §5.3.2 | ✓ |
| ~2.5 | Delta-function potential (well and barrier) | 5_one-dimensional §5.5 | ✓ |
| ~2.6 | Finite square well, tunnelling | 5_one-dimensional §5.4, §5.6 | ✓ |

**Coverage: 6/6 ✓** -- the strongest chapter match in the corpus. Both of
Griffiths' oscillator routes (power-series and algebraic) exist, and the
parity/virial sections are additions Griffiths leaves to problems.

## Chapter 3: Formalism (~3.1-3.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~3.1-3.2 | Hilbert space, observables, Hermitian operators | 2_postulates §2.1 (five postulates); 4_operators §4.1-4.2 (spectral theorem) | ✓ |
| ~3.3-3.4 | Eigenvalue equations, generalised statistical interpretation | 4_operators §4.6; 2_postulates §2.2 (measurement problem) | ✓ |
| ~3.5 | Position/momentum as Fourier pairs, momentum-space wavefunction | mentioned (4_operators frontier problem; 5_one-dimensional cross-ref) | ⚠ |
| ~3.6 | Uncertainty principle proofs | 4_operators §4.3-4.4 (Theorems 4.3-4.5, Robertson-Schrodinger form) | ✓ |
| -- | Formalism-first ordering (Griffiths defers Dirac to ch 3; we lead with postulates) | 2_postulates before 3_wave-functions | 🔄 |

**Coverage: 2/5 ✓, 2/5 ⚠, 1/5 🔄** -- the formalism core (spectral theorem,
Robertson-Schrodinger inequality with proof, Ehrenfest's theorem, plus a
density-matrix section Griffiths does not have) is genuinely strong. Two
partials: Dirac notation is *used* everywhere but never formally introduced as
a system (no completeness/resolution-of-identity derivation), and the
momentum-space wavefunction never gets a ladder -- the Fourier link survives
only as cross-references and a frontier problem. The divergence: our track
states the postulates up front and does wave mechanics alongside, Griffiths
runs wave mechanics first and formalism after. Same destination, deliberate
ordering.

## Chapter 4: Quantum Mechanics in Three Dimensions (~4.1-4.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~4.1 | Schrödinger equation in spherical coordinates | 6_angular-momentum-and-the-hydrogen-atom §6.5 (separation) | ✓ |
| ~4.2 | Hydrogen atom: spectrum, wavefunctions, degeneracy | 6_angular-momentum §6.5-6.6; course/l1 | ✓ |
| ~4.3 | Angular momentum algebra, raising/lowering, spherical harmonics | 6_angular-momentum §6.1-6.4 | ✓ |
| ~4.4 | Spin operators, Pauli matrices, Stern-Gerlach, spin in a B field | 7_spin §7.1-7.5 (Pauli matrices derived, not just stated) | ✓ |
| ~4.4+ | Zeeman effect, addition of angular momenta | 18_quantum-mechanics-ii §1.2, §2.1-2.3 (LS and jj coupling) | ✓ |

**Coverage: 5/5 ✓** -- fully laddered, and the coupling section (Wigner-Eckart
theorem, spectroscopic notation) exceeds the chapter. `7_spin` deriving the
Pauli matrices from the algebra instead of postulating them is the kind of
rigor Griffiths asks for in problems.

## Chapter 5: Identical Particles (~5.1-5.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~5.1 | Two-particle systems, symmetrisation postulate, exchange | 10_identical-particles-and-exchange-symmetry §10.1-10.2 | ✓ |
| ~5.2 | Atoms, Pauli exclusion, periodic table | 10_identical §10.3-10.4 (helium, Slater determinants); course/l2 | ✓ |
| ~5.3 | Solids: free electron gas, band structure | course/n1-n2; course/m1 (counting states) | ✓ |
| ~5.4 | Quantum statistics: Boltzmann, BE, FD, blackbody, BEC | course/m4 (condensates, degenerate stars); course/k1 | ✓ |

**Coverage: 4/4 ✓** -- the identical-particles story is split across tracks
but every Griffiths topic has a home. `10_identical-particles` is honest about
its own edges (its frontier section flags where exchange and entanglement
intersect), and course/m4 covers the statistical-mechanics half Griffiths
spends §5.4 on.

## Chapter 6: Symmetries and Conservation Laws (~6.1-6.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| -- | Parity operator, definite-parity states | 5_one-dimensional §5.3.1 | ✓ |
| ~6.x | Translational symmetry, [x,p] from the translation operator | -- | ✗ |
| ~6.x | Conservation laws from commutators with H, generator language | 4_operators §4.3 (commutators, but no conservation chain) | ⚠ |
| ~6.x | Ladder operators as symmetry structure (HO and angular momentum) | 5_one-dimensional §5.2.1; 6_angular-momentum §6.2 | ✓ |

**Coverage: 2/4 ✓, 1/4 ⚠, 1/4 ✗** -- the weakest formal chapter for us, and
notably it is the 3rd edition's *new* chapter. The ingredients all exist in
isolation (parity, commutators, both ladder-operator constructions) but the
symmetry-to-conservation-law chain -- translation operator acting on states,
[x,p] read off it, d⟨A⟩/dt = (i/ℏ)⟨[H,A]⟩ as the master argument -- is never
assembled. Noether's theorem exists only on the classical track
(`1-classical-mechanics/5_noether-s-theorem-and-conservation-laws`), never
bridged to operators.

## Chapter 7: Time-Independent Perturbation Theory (~7.1-7.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~7.1 | Non-degenerate theory, first and second order | 8_approximation-methods §8.1 | ✓ |
| ~7.2 | Degenerate theory | 8_approximation-methods §8.2 + worked example §8.3 | ✓ |
| ~7.x | Stark effect (first and second order, polarizability) | 18_quantum-mechanics-ii §1.1 | ✓ |
| ~7.x | Fine structure, Zeeman effect | 18_quantum-mechanics-ii §1.2 + worked example 1.1; 18 §2.2 (spin-orbit); 18 §5.4 (Dirac-equation route); 6_angular-momentum note §6.7 | ✓ |
| ~7.x | Hyperfine splitting (21-cm line) | -- | ✗ |
| ~7.x | Variational principle, helium, molecular bonding | 8_approximation §8.4; 11_variational-methods (helium Z_eff, H2+ LCAO, H2 Heitler-London); 18 §1.3, §3.2-3.3 | ✓ |
| ~7.x | Feynman-Hellmann theorem | -- | ✗ |

**Coverage: 5/7 ✓, 2/7 ✗** -- the applications layer (Stark, Zeeman, fine
structure, helium at three levels of sophistication, molecular bonding) is
better covered than the book itself, much of it in `18_quantum-mechanics-ii`
§1 and §3. Two clean holes: hyperfine splitting -- the 21-cm line, the most
famous number in radio astronomy, appears nowhere in the corpus (grep
`hyperfine` returns nothing) -- and the Feynman-Hellmann theorem, which
Griffiths uses to extract ⟨1/r⟩-type expectations without integrals (our
§6.5 states ⟨1/r⟩ = 1/(n²a₀) with no theorem behind it; the virial theorem in
§5.3.2 is the natural sibling).

## Chapter 8: The WKB Approximation (~8.1-8.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~8.1-8.2 | WKB method, validity, connection formulas | 14_wkb-approximation §13.1-13.2 (Airy matching) | ✓ |
| ~8.3 | Bohr-Sommerfeld quantisation, Maslov index | 14_wkb §13.3 + pitfalls §13.5 | ✓ |
| ~8.4-8.5 | Tunnelling applications, alpha decay, field emission | 14_wkb §13.7-13.8 (Geiger-Nuttall, quartic oscillator) | ✓ |

**Coverage: 3/3 ✓** -- a complete ladder: ansatz derivation, connection
formulas, the quantisation condition with the Maslov factor explained, and two
quantitative worked examples (alpha-decay transmission ~5e-73; quartic
oscillator within 4% of exact). The summary table (§13.4) comparing WKB
against perturbation and variational methods is a bonus Griffiths does not
give.

## Chapter 9: Time-Dependent Perturbation Theory (~9.1-9.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~9.1 | Two-level problems, Rabi oscillation | named in 12_time-dependent-perturbation-theory (front matter, pitfalls); no derivation | ⚠ |
| ~9.2 | First-order TDPT, constant and harmonic perturbations, resonance | 3_wave-functions §3.9 (full derivation chain) | ✓ |
| ~9.2+ | Fermi's Golden Rule, continuum of final states | 3_wave-functions §3.9; 12_time-dependent §12.1 | ✓ |
| ~9.3 | Emission and absorption: Einstein coefficients, selection rules | 12_time-dependent §12.2-12.3 (dipole selection rules, Einstein A/B, photoionisation example) | ✓ |

**Coverage: 3/4 ✓, 1/4 ⚠** -- the surprise of the audit: TDPT is laddered
TWICE. `3_wave-functions` §3.9 quietly carries the complete first-order
derivation (amplitude, sinc-squared resonance peak, Golden Rule limit,
sudden approximation) that most curricula hide in later chapters, and
`12_time-dependent-perturbation-theory` rebuilds it with selection rules and
Einstein's thermodynamic argument for spontaneous emission. The partial: the
two-level system -- Rabi's formula, the flopping frequency, the strongly
driven regime -- is only ever named ("use the Rabi formula instead",
"first-order perturbation fails for strong fields"); the derivation is
assumed, never built. Landau-Zener exists as an interleaving problem prompt.

## Chapter 10: The Adiabatic Approximation (~10.1-10.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~10.1 | Adiabatic theorem, adiabatic condition | 3_wave-functions §3.9 (theorem + condition stated, never exercised) | ⚠ |
| ~10.1+ | Sudden approximation (Griffiths treats it alongside) | 3_wave-functions §3.9 | ✓ |
| ~10.2 | Berry phase, geometric phase | -- | ✗ |

**Coverage: 1/3 ✓, 1/3 ⚠, 1/3 ✗** -- the thinnest chapter in the audit.
`3_wave-functions` §3.9 states the adiabatic theorem with the correct
dimensionless condition (matrix element over ℏω²), and §3.9 + a ch 12
interleaving prompt touch Landau-Zener, but there is no worked adiabatic
example (Griffiths' expanding box / rotating spin in a field are the standard
vehicles) and Berry phase appears nowhere in the track. The classical-track
adiabatic invariant (`11_hamiltonian-mechanics-advanced-topics` §10.4) is the
only neighbour, and it never meets the quantum version.

## Chapter 11: Scattering (~11.1-11.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~11.1-11.2 | Partial wave analysis, phase shifts, unitarity bound | 13_scattering-theory §13.1 + 20-problem set | ✓ |
| ~11.3 | Low-energy resonance, Ramsauer-Townsend | 13_scattering §13.3; 18_quantum-mechanics-ii §4.3-4.4 | ✓ |
| ~11.4 | Born approximation, condition of validity, Rutherford from Born | 13_scattering §13.2 (worked Gaussian example) | ✓ |
| -- | Formal scattering theory (Lippmann-Schwinger, T-matrix, effective range) | 18_quantum-mechanics-ii §4.1-4.4 | ✓ (exceeds) |

**Coverage: 4/4 ✓** -- the corpus exceeds the chapter: partial waves with the
unitarity bound, Born with its validity condition stated as an inequality,
Rutherford reproduced via the Born limit, and a formal layer
(Lippmann-Schwinger, T-matrix, effective-range expansion) Griffiths reserves
for graduate texts. The hard-sphere low-energy limit is discussed as a pitfall.

## Chapter 12: Afterword: Interactions and Entanglement (~12.1-12.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~12.x | EPR paradox, Bell's theorem, Bell inequality | 18_quantum-mechanics-ii §7.1-7.3; 9_problem-set P22 | ✓ |
| ~12.x | Teleportation, no-cloning territory | 18_quantum-mechanics-ii §7.4 | ✓ |
| ~12.x | Measurement problem, interpretations | 2_postulates §2.2 (measurement problem, density matrices §2.3) | ✓ |

**Coverage: 3/3 ✓** -- Griffiths' afterword topics are laddered in
`18_quantum-mechanics-ii` §7 (Bell states with the singlet correlations
worked, EPR in its original framing, Bell's inequality with the local
hidden-variable algebra, teleportation) with the measurement problem given a
full section plus density-matrix formalism on the track level. Qubits, gates,
and algorithms (§8) go past the book entirely.

---

## TOTAL: 42/52 row-groups fully covered (81%), 5 partial, 4 uncovered, 1 divergent

The quantum track is the strongest book-parity result so far (Taylor was 72%).
Structural cause: `18_quantum-mechanics-ii` is a de facto second book --
Stark/Zeeman/fine structure, angular-momentum coupling, Hartree-Fock, formal
scattering, Dirac equation, and Bell/EPR all land there -- while the main
sequence covers Griffiths ch 1-5 nearly line for line. The uncovered rows
cluster in the 3rd edition's newer material: symmetry arguments (ch 6),
hyperfine and Feynman-Hellmann (ch 7), and the adiabatic/Berry chapter (ch
10), the latter being the only chapter where the book outruns us outright.

## Gaps

| Uncovered / thin range | What is missing | Where the ladder belongs | Effort |
| --- | --- | --- | --- |
| ch 6 (~6.x) | translation operator, [x,p] from translations, conservation-from-commutator chain | new block in 4_operators-and-observables or a dedicated symmetry chapter bridging 1-classical/5_noether | M |
| ch 10 (~10.2) | Berry phase, geometric phase | 12_time-dependent-perturbation-theory extension | M |
| ch 10 (~10.1) | adiabatic theorem worked example (expanding well, rotating spin) | 3_wave-functions §3.9 extension or 12_time-dependent block | S |
| ch 7 (~7.x) | hyperfine splitting, 21-cm line | 18_quantum-mechanics-ii §1 extension (next to Zeeman) or 6_angular-momentum §6.7 | S |
| ch 7 (~7.x) | Feynman-Hellmann theorem | 5_one-dimensional §5.3.2 neighbour (virial) or 6_angular-momentum §6.5 | S |
| ch 9 (~9.1) | two-level Rabi formula derivation, flopping frequency, strong-drive regime | 12_time-dependent-perturbation-theory §12.1 extension | S |
| ch 3 (~3.5) | momentum-space wavefunction, Fourier pairs as ladders | 4_operators §4.1 extension | S |
| ch 3 (~3.3) | Dirac notation formalised: completeness, resolution of identity | 2_postulates §2.1 or 4_operators §4.2 addition | S |

## Recommended next ladders (prioritised)

1. **Symmetry block (ch 6).** The 3rd edition's headline addition and our
   largest hole: translation operator, [x,p] from it, and the master
   d⟨A⟩/dt = (i/ℏ)⟨[H,A]⟩ argument unifying parity, momentum, and angular
   momentum conservation. All the pieces exist in isolation across
   4_operators, 5_one-dimensional, and 6_angular-momentum; one block
   assembling them pays back across the whole track and finally bridges the
   classical Noether ladder to operators.
2. **Adiabatic chapter (ch 10).** Berry phase plus one worked adiabatic
   example (the rotating spin in a magnetic field is the cheapest: it reuses
   7_spin §7.4's precession). The only chapter where Griffiths genuinely
   outruns the corpus.
3. **Two-level/Rabi block (ch 9).** Derive Rabi's formula from the
   two-state equations, connect to the Golden Rule limit already in §12.1,
   close with Landau-Zener (the interleaving prompt in ch 12 already asks
   for it). Everything downstream -- NMR, qubit gates in 18 §8 -- leans on
   it.
4. **Hyperfine splitting (ch 7).** One section: contact interaction, 21-cm
   line, why radio astronomy sees it. Small effort, outsized cultural
   weight, and it completes the fine-structure story in 18 §1.
5. **Feynman-Hellmann theorem (ch 7).** Short theorem-plus-proof next to the
   virial theorem (§5.3.2) and ⟨1/r⟩ in §6.5, which currently states its
   key result with no machinery behind it.
6. **Formalism polish (ch 3).** Resolution-of-identity derivation for Dirac
   notation and a momentum-space wavefunction ladder (Fourier pair,
   momentum-basis Schrödinger equation). Both are small additions to
   existing sections and they close the last two partials in the
   foundational chapter.
