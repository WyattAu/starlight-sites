# Griffiths Electrodynamics: Chapter Mapping

Maps David J. Griffiths, *Introduction to Electrodynamics* (4th ed., Cambridge
University Press, 2015) to our physics corpus: the university-track E&M
ladders in `sites/physics/src/content/docs/3-electromagnetism/` plus the E&M
chapters of the course track (`course/g1-g5`, `h1-h7`) and the relativity
quadrant (`course/j1-j4`). The research-level `13_plasma-physics-brief-overview`
and `11_advanced-electrodynamics` carry a surprising share of the parity below.

Honesty note: no physical copy of the book was available to this audit. The
12-chapter table of contents follows the 4th edition's known structure, but
problem-number endpoints are NOT verified against the text -- every range
carries a `~` prefix and the mapping is topic-level by construction. Griffiths
runs 12 chapter-end problem sets totalling ~520 problems; our track has no
equivalent single end set per chapter, and the problem inventory is counted
where it exists (`8_problem-set.md`). One title caveat: the 4th edition labels
ch 8 "Conservation Laws", with Maxwell's equations themselves closing ch 7 --
the ch 8 section below covers that slot both ways.

Anchor note: unlike the QM track, the E&M track carries
`:::note[Quick check]` blocks in every content chapter (three in
`2_electrostatics` alone). Those, worked examples, and Interleaving problems
are the proof-level anchors the citations below lean on.

Coverage markers: ✓ = laddered at comparable rigor; ⚠ = partial (the missing
piece is stated precisely); ✗ = not covered; 🔄 = deliberate divergence.

## Chapter 1: Vector Analysis (~1.1-1.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~1.1-1.15 | Vector algebra, grad, div, curl, product rules | used everywhere, never built: 1_maxwell-s-equations §1.2; course/a5 (coordinate-free intuition) | ⚠ |
| ~1.16-1.28 | Line/surface/volume integrals; divergence theorem, Stokes' theorem | 1_maxwell-s-equations §1.2 (both theorems applied to derive the differential forms, stated not proved) | ⚠ |
| ~1.29-1.40 | Curvilinear coordinates, scale factors, Laplacian in spherical/cylindrical | exercised without development: 2_electrostatics §2.6, §2.11 (spherical separation); 3_magnetostatics §3.2 | ⚠ |
| ~1.41-1.50 | Dirac delta function, point-charge density representation | -- | ✗ |
| ~1.51-1.60 | Helmholtz decomposition theorem | -- | ✗ |

**Coverage: 0/5 ✓, 3/5 ⚠, 2/5 ✗** -- the thinnest chapter and the track's
quiet foundational debt. The corpus is fluent in vector calculus: it applies
the divergence theorem and Stokes' theorem (§1.2), separates the spherical
Laplacian (§2.11), and works cylindrical symmetry (§2.6), but it never teaches
the machinery itself. No gradient/curl development, no curvilinear scale
factors, no Dirac delta for point sources (the string "delta function" returns
no E&M hits), and no Helmholtz theorem -- the uniqueness result that would
justify the potential formulation of ch 10.

## Chapter 2: Electrostatics (~2.1-2.55, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~2.1-2.15 | Coulomb's law, E field, superposition | 2_electrostatics §2.1; course/g2 | ✓ |
| ~2.16-2.30 | Gauss's law, flux, canonical symmetric fields | 2_electrostatics §2.2, §2.6; course/g3 | ✓ |
| ~2.31-2.40 | Potential, gradient relation, V of continuous distributions | 2_electrostatics §2.3; course/g4 | ✓ |
| ~2.41-2.48 | Poisson and Laplace equations | 2_electrostatics §2.4, §2.11 | ✓ |
| ~2.49-2.55 | Energy of charge distributions, field energy | course/g4 §1; course/g5 §2; 2_electrostatics §2.11 (image energy with the half-factor) | ✓ |

**Coverage: 5/5 ✓** -- a clean sweep across both tracks: the ladder chapter
for formal development, the course chapters (g1-g4) for intuition and worked
examples (Millikan's balance, the hydrogen atom as a Coulomb problem, the
coaxial shield).

## Chapter 3: Potentials (~3.1-3.55, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~3.1-3.15 | Laplace's equation in 1/2/3D, maximum principle, mean value property | 2_electrostatics §2.11 (mean value and maximum principles proved, cavity corollary worked) | ✓ |
| ~3.16-3.25 | First and second uniqueness theorems (Dirichlet, Neumann + compatibility) | 2_electrostatics §2.7, §2.11 | ✓ |
| ~3.26-3.35 | Method of images: grounded plane, induced sigma, force, energy half-factor | 2_electrostatics §2.8 + §2.11 (slow-motion redo, energy bookkeeping) | ✓ |
| ~3.36-3.45 | Grounded sphere by inversion, neutral and held-at-V0 spheres | 2_electrostatics §2.11 (inversion trick, both sphere variants) | ✓ |
| ~3.46-3.55 | Separation of variables (Cartesian, spherical with Legendre), multipole expansion | 2_electrostatics §2.9 + §2.11 (Cartesian template, Legendre ladder with orthogonality, kernel expansion) | ✓ |

**Coverage: 5/5 ✓** -- the prior audit's biggest gap, CLOSED as of
2026-12-20: the boundary-value machinery now lives in `2_electrostatics
§2.11`, which assembles uniqueness, images (plane and sphere, with variants),
Cartesian and spherical separation with the Legendre recursion, and the
multipole expansion, and explicitly frames them as one story. The section's
own interleaving problems (the sphere at V0, the Legendre-kernel derivation)
reach problem-level parity with the chapter's hardest asks.

## Chapter 4: Electric Fields in Matter (~4.1-4.55, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~4.1-4.10 | Polarization, atomic picture, polarizability | intro picture only: course/g1 §2 (induction/conduction/polarization); no microscopic model | ⚠ |
| ~4.11-4.20 | Bound surface and volume charge, field of polarized objects | 2_electrostatics §2.10 (P, bound sigma, dielectric slab worked example) | ✓ |
| ~4.21-4.28 | Force and torque on electric dipoles in fields | -- | ✗ |
| ~4.29-4.38 | D field, Gauss's law for D, boundary conditions | 2_electrostatics §2.10; 1_maxwell-s-equations §1.4 | ✓ |
| ~4.39-4.47 | Linear dielectrics: susceptibility, permittivity, dielectric constant | 2_electrostatics §2.10 (chi_e, epsilon, epsilon_r); course/g5 §3 | ✓ |
| ~4.48-4.55 | Boundary-value problems with dielectrics (dielectric image, dielectric sphere) | -- | ✗ |

**Coverage: 3/6 ✓, 1/6 ⚠, 2/6 ✗** -- the material half is solid: P, bound
charge, D, chi_e, and epsilon_r are all defined and exercised, and course/g5
covers the capacitor-facing side (energy in the field, dielectrics raising
capacity). The tail is thin in three places. The atomic polarization model
(induced dipoles with polarizability alpha, the alignment model, any
Clausius-Mossotti link) never appears. Dipole force and torque
(F = grad(p·E), tau = p x E) are absent entirely. And §2.11's new
boundary-value machinery stops short of its natural second act: no dielectric
image problem, no dielectric sphere in a uniform field.

## Chapter 5: Magnetostatics (~5.1-5.55, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~5.1-5.15 | Lorentz force, cyclotron motion, helical paths | course/h1 §2 + worked example (the circular orbit); 13_plasma §13.2 | ✓ |
| ~5.16-5.30 | Biot-Savart law, fields of current elements | 3_magnetostatics §3.1 | ✓ |
| ~5.31-5.42 | div B = 0, curl B, Ampere's law and canonical applications | 3_magnetostatics §3.2, §3.4; course/h2 | ✓ |
| ~5.43-5.55 | Vector potential; dipole field; force on currents and dipoles | 3_magnetostatics §3.3, §3.6, §3.5 (field) | ⚠ |

**Coverage: 3/4 ✓, 1/4 ⚠** -- the vector potential gets two full treatments
(§3.3 and the longer §3.6 derivation, exceeding the book's terse route), and
boundary conditions at current-carrying interfaces live in 1_maxwell-s-equations
§1.4. The partial: the dipole field is laddered (§3.5) but the force side is
not -- force between parallel currents, torque on a current loop, and the
magnetic-dipole energy U = -m·B return no hits in `3_magnetostatics`.

## Chapter 6: Magnetic Fields in Matter (~6.1-6.30, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~6.1-6.10 | Magnetization, atomic dipoles, diamagnetism via Larmor precession | 3_magnetostatics §3.8 (descriptive one-liners only) | ⚠ |
| ~6.11-6.18 | Bound currents, fields of magnetized objects | 3_magnetostatics §3.7 (bound currents defined) | ✓ |
| ~6.19-6.24 | Auxiliary field H, Ampere's law for H, free vs bound | 3_magnetostatics §3.7 | ✓ |
| ~6.25-6.30 | Linear media, permeability; ferromagnetism and hysteresis | 3_magnetostatics §3.8 (remanence, coercivity, saturation, soft vs hard) | ✓ |

**Coverage: 3/4 ✓, 1/4 ⚠** -- the material classification is strong: dia /
para / ferro with susceptibility signs, the full hysteresis vocabulary
(remanence, coercivity, saturation, soft vs hard magnets). The partial is the
atomic layer Griffiths actually derives: paramagnetism from dipole alignment
and diamagnetism from Larmor precession are one-line descriptions in §3.8,
never built from the orbital picture he spends pages on.

## Chapter 7: Electromagnetic Induction (~7.1-7.50, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~7.1-7.12 | EMF, Ohm's law, motional EMF | 4_electrodynamics §4.4; course/h3 §2; course/h6 §1 (Ohm) | ✓ |
| ~7.13-7.25 | Faraday's law, Lenz's rule, the induced electric field | 4_electrodynamics §4.1, §4.6; course/h3 | ✓ |
| ~7.26-7.35 | Mutual and self-inductance, energy in magnetic fields | 4_electrodynamics §4.6 (mutual, self, inductor energy, solenoid example) | ✓ |
| ~7.36-7.42 | Displacement current, the complete Maxwell set | 4_electrodynamics §4.2, §4.5 (correction derived); course/h4 §1 | ✓ |
| -- | AC circuits, reactance, resonance (Griffiths leaves these to problems) | course/h7 | ✓ (exceeds) |

**Coverage: 5/5 ✓** (one row exceeds the book) -- induction is laddered
twice: formally in `4_electrodynamics` (with §4.5 deriving the displacement
current rather than postulating it) and physically on the course track (h3's
bicycle dynamo). The course track's h7 goes past Griffiths, which parks AC
circuits in the problem sets.

## Chapter 8: Maxwell's Equations / Conservation Laws (~8.1-8.15, topic-mapped)

The 4th edition titles this chapter "Conservation Laws"; Maxwell's equations
themselves close ch 7. Rows below cover the slot both ways.

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~8.1-8.8 | Continuity equation, Poynting's theorem, field energy | 1_maxwell-s-equations §1.3; 5_electromagnetic-waves §5.4 | ✓ |
| ~8.9-8.12 | Momentum in fields, radiation pressure, Maxwell stress tensor | 5_electromagnetic-waves §5.4 (pressure, reflecting-surface momentum); 11_advanced-electrodynamics §11.3; 12_special-relativity-and-electromagnetism-12 §12.3 | ✓ |
| ~8.13-8.15 | Field angular momentum, magnetic forces do no work | 12_special-relativity-and-electromagnetism-12 §12.3 | ✓ |
| -- | Maxwell-first ordering: we open the track with the synthesis; Griffiths accumulates toward it | 1_maxwell-s-equations §1.1-1.2 before 2_electrostatics / 3_magnetostatics | 🔄 |

**Coverage: 3/4 ✓, 1/4 🔄** -- every conservation payload is laddered:
Poynting's theorem with the energy ledger (§5.4), radiation pressure
including the doubled momentum transfer on a perfect reflector, the
stress-energy tensor (11 §11.3), and field momentum and angular momentum
(12 §12.3). The divergence is a genuine design choice: the track opens with
all four equations and their boundary conditions (1 §1.1-1.4) and unfolds
electrostatics and magnetostatics as special cases, where Griffiths builds
up to the synthesis over seven chapters.

## Chapter 9: Electromagnetic Waves (~9.1-9.40, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~9.1-9.10 | Wave equation, plane waves, transversality, E-B coupling | 5_electromagnetic-waves §5.1-5.2; course/h5 §1 | ✓ |
| ~9.11-9.18 | Waves in linear media, index of refraction, polarization states | 5_electromagnetic-waves §5.2 (linear, circular, elliptical); course/h5 | ✓ |
| ~9.19-9.26 | Normal-incidence reflection/transmission coefficients, Brewster's angle | -- | ⚠ |
| ~9.27-9.33 | Absorption, skin depth, dispersion, phase vs group velocity | 5_electromagnetic-waves §5.6 (skin depth worked), §5.7 (dispersion relation); 13_plasma §13.2 (cutoff) | ✓ |
| ~9.34-9.40 | Guided waves, rectangular waveguides, resonant cavities | 5_electromagnetic-waves §5.7; 9_waveguides-and-cavities §9.1-9.3 | ✓ |

**Coverage: 4/5 ✓, 1/5 ⚠** -- the wave chapter is strong: polarization states
beyond the book's planewave minimum, skin depth with a worked 50 Hz vs 1 GHz
comparison, the full waveguide dispersion story (v_p > c vs v_g < c with the
relativity caveat), and a dedicated waveguide-and-cavity chapter Griffiths
compresses into one section. The partial: the interface problem is never
run -- no amplitude reflection/transmission coefficients at normal incidence,
no Brewster angle (the corpus reflects a wave only qualitatively, at a plasma
cutoff). The 4-optics track is the natural sibling but the EM
boundary-condition derivation lives nowhere.

## Chapter 10: Potentials and Fields (~10.1-10.20, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~10.1-10.8 | Scalar and vector potentials, gauge freedom, Coulomb and Lorenz gauges | 6_potentials-and-gauge-transformations §6.1-6.3; 11_advanced-electrodynamics §11.2 | ✓ |
| ~10.9-10.14 | Retarded potentials; continuous distributions (Jefimenko's equations) | 6_potentials §6.4 (retarded potentials only) | ⚠ |
| ~10.15-10.20 | Lienard-Wiechert potentials, fields of moving point charges | 6_potentials §6.5; 10_radiation-from-accelerating-charges §10.3 | ✓ |

**Coverage: 2/3 ✓, 1/3 ⚠** -- gauge freedom gets a dedicated derivation
(§6.3 proves the Lorenz condition) and the LW potentials appear twice (§6.5
and the relativistic-radiation route in 10 §10.3). One correction to the
prior audit's 3/3: §6.4 delivers the retarded potentials but never writes
Jefimenko's explicit E and B integrals over the source -- grep `jefimenko`
returns nothing -- so the general field solution of §10.2 remains uncited.

## Chapter 11: Radiation (~11.1-11.25, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~11.1-11.8 | Dipole radiation, angular distribution, radiated power, radiation resistance | 5_electromagnetic-waves §5.8; 10_radiation §10.2, §10.1 (radiation resistance) | ✓ |
| ~11.9-11.15 | Larmor formula, Lienard generalization, synchrotron radiation | 10_radiation §10.1, §10.3 | ✓ |
| ~11.16-11.20 | Bremsstrahlung and application gallery beyond the book | 10_radiation §10.6-10.7 | ✓ (exceeds) |
| ~11.21-11.25 | Radiation reaction: Abraham-Lorentz force, preacceleration, runaways | named only in 10_radiation's summary paragraph | ⚠ |

**Coverage: 3/4 ✓, 1/4 ⚠** -- the radiation zoo is laddered past the book:
Larmor with the toroidal pattern, dipole radiation, radiation resistance for
antenna design, Liénard's relativistic generalization with synchrotron
beaming, and a bremsstrahlung worked example Griffiths does not include. The
partial: radiation reaction is one summary sentence -- the Abraham-Lorentz
force, the preacceleration paradox, and runaway solutions are named but never
derived.

## Chapter 12: Electrodynamics and Relativity (~12.1-12.60, topic-mapped)

| Griffiths ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~12.1-12.20 | Einstein postulates, time dilation, length contraction, Lorentz transformation, spacetime | course/j1, j2, j4 | ✓ |
| ~12.21-12.32 | Relativistic energy and momentum, massless particles | course/j3 | ✓ |
| ~12.33-12.42 | Four-vectors, proper time, invariant interval | 7_special-relativity-and-electromagnetism §7.2 | ✓ |
| ~12.43-12.52 | Field tensor, field transformations, invariants, covariant Maxwell equations | 7_special-relativity-and-electromagnetism §7.1, §7.3-7.4; 12_special-relativity-and-electromagnetism-12 §12.1-12.2 | ✓ |
| ~12.53-12.60 | Magnetism as a relativistic phenomenon (moving-charge derivation) | 12_special-relativity-and-electromagnetism-12 §12 intro, §12.2 (narrative only) | ⚠ |

**Coverage: 4/5 ✓, 1/5 ⚠** -- the relativity story is split across two ladder
chapters (7 and 12, the latter with worked examples and its own momentum/
angular-momentum section) plus the course j-track, giving near-double
coverage of the formal core. The one thin row is the derivation Griffiths
uses as his unification showcase: the corpus states that electric and
magnetic fields are "different faces of the same relativistic coin" (12 §12
intro) but never runs the moving-line-of-charge argument that conjures B from
length contraction.

---

## TOTAL: 40/55 row-groups fully covered (73%), 10 partial, 4 uncovered, 1 divergent

Slightly behind the sibling audits (QM 81%, Taylor 79%). The shape is
bimodal rather than uniform: the second half of the book (chs 7-12) is
genuinely strong -- conservation laws, induction, waveguides, radiation, and
relativity land at or above book parity, and the boundary-value machinery
that was the prior audit's largest gap is closed as of 2026-12-20 by
`2_electrostatics §2.11` (ch 3 now 5/5). The uncovered rows cluster at the
two ends of the book: ch 1's vector-analysis tools are used everywhere and
taught nowhere, and ch 4's dielectric tail (dipole forces, dielectric
boundary-value problems) stops exactly where §2.11's new machinery would
extend.

## Gaps

| Uncovered / thin range | What is missing | Where the ladder belongs | Effort |
| --- | --- | --- | --- |
| ch 1 (~1.1-1.40) | vector calculus taught, not just used: grad/div/curl development, curvilinear scale factors | vector-analysis preamble before 2_electrostatics (§2.11 leans on it) | M |
| ch 1 (~1.41-1.50) | Dirac delta function, point-charge density representation | same preamble; unblocks §2.1's point-source talk | S |
| ch 1 (~1.51-1.60) | Helmholtz decomposition theorem | 1_maxwell-s-equations §1.2 extension (justifies the potential formulation) | S |
| ch 4 (~4.48-4.55) | dielectric boundary-value problems: dielectric image, dielectric sphere | 2_electrostatics §2.11 extension (machinery already in place) | M |
| ch 4 (~4.21-4.28) | force and torque on electric dipoles (F = grad(p·E), tau = p x E) | 2_electrostatics §2.9-2.10 extension | S |
| ch 4 (~4.1-4.10) | atomic polarization model: polarizability, alignment, Clausius-Mossotti | 2_electrostatics §2.10 extension | M |
| ch 9 (~9.19-9.26) | normal-incidence r/t coefficients, Brewster's angle | 5_electromagnetic-waves §5.6 extension; feeds 4-optics | S |
| ch 10 (~10.9-10.14) | Jefimenko's equations (explicit retarded E and B integrals) | 6_potentials §6.4 extension, connecting to §6.5 | S |
| ch 11 (~11.21-11.25) | radiation reaction: Abraham-Lorentz force, preacceleration, runaways | 10_radiation §10.1 extension | S |
| ch 12 (~12.53-12.60) | magnetism from relativity: moving-line-of-charge derivation | 12_special-relativity-and-electromagnetism-12 §12.2 extension | M |
| ch 5/6 (~5.43-5.55) | force between currents, torque on loops, magnetic-dipole energy U = -m·B | 3_magnetostatics §3.5 extension | S |

## Recommended next ladders (prioritised)

1. **Vector-analysis preamble (ch 1).** The whole chapter sits at 0/5 and
   every later chapter assumes it: a short preamble teaching grad/div/curl,
   curvilinear scale factors, the Dirac delta for point sources, and the
   Helmholtz theorem pays off across all twelve chapters of Griffiths and
   unblocks §2.11's spherical separation, which currently assumes the
   spherical Laplacian. Highest leverage in the corpus.
2. **Dielectric boundary-value block (ch 4).** §2.11 just built the
   machinery; its natural second act is epsilon-boundaries -- the dielectric
   image problem, the dielectric sphere in a uniform field, boundary
   conditions on D. A direct sequel to the just-shipped section, reusing its
   uniqueness-first narrative.
3. **Dipole forces (ch 4, mirrored in ch 5/6).** F = grad(p·E), tau = p x E,
   U = -p·E and the magnetic analogues, force between parallel currents,
   torque on a loop. One small block closes partial rows in three chapters
   and supplies the atomic model §3.8's magnetization currently lacks.
4. **Normal-incidence reflection/transmission (ch 9).** The E/B
   boundary-condition ladder at a vacuum-dielectric interface, r/t amplitude
   and intensity coefficients, Brewster's angle. Small effort, and it feeds
   the 4-optics track, whose Fresnel content currently has no EM derivation
   behind it.
5. **Jefimenko's equations (ch 10).** §6.4 gives the retarded potentials;
   write the explicit E and B integrals and show they reduce to §6.5's LW
   fields for a point charge. Completes the potentials-to-fields arc and
   restores the chapter to full parity.
6. **Radiation reaction (ch 11).** Abraham-Lorentz force, preacceleration
   paradox, runaway solutions -- currently one summary sentence in
   10_radiation. A conceptually rich single block; Griffiths' own treatment
   is short, so the ladder is cheap.
