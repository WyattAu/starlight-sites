# Taylor Classical Mechanics: Chapter Mapping

Maps John R. Taylor's *Classical Mechanics* (University Science Books,
2005) to our physics corpus: the university-track ladders in
`sites/physics/src/content/docs/1-classical-mechanics/` plus the
mechanics-adjacent chapters of the course track
(`course/a5`, `b1-b7`, `c1-c5`, `d1-d4`, `e1-e8`, `j1-j4`). Every
ladder chapter carries a `:::note[Quick check]` block; those are the
proof-level anchors the citations below lean on.

Honesty note: unlike the Rudin and Spivak audits, no physical copy of
the book was available to this audit. The 16-chapter table of contents
follows the book's known structure, but problem-number endpoints are
NOT verified against the text -- every range carries a `~` prefix and
the mapping is topic-level by construction. Rows whose range endpoints
are guesses say so; topics are the reliable unit here.

Coverage: yes = our corpus covers the topic at comparable rigor;
partial = the missing piece is stated precisely; gap = not covered;
divergent = deliberate divergence. The quantum track was checked for touchpoints
(Taylor's oscillators and chaos feed quantum both times) and contains
no classical-parity content; `5-quantum/13_scattering-theory` covers
the quantum half of ch 14 and is out of scope here.

## Chapter 1: Newton's Laws (~1.1-1.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~1.1-1.10 | Vectors, Cartesian and polar F = ma | course/a5, course/b1, course/b2; 1-classical-mechanics/1_newtonian-mechanics-review §1.1-1.2 | yes |
| ~1.11-1.25 | Friction, inclines, pulleys, constraint forces | 1_newtonian-mechanics-review §1.3; course/b4; 9_problem-set P2 | yes |
| ~1.26-1.40 | Circular motion, conical pendulum | 1_newtonian-mechanics-review §1.4; course/b5 | yes |
| ~1.41-1.50 | Momentum, energy, angular momentum conservation | 1_newtonian-mechanics-review §1.5-1.7; course/c1, c2, c5 | yes |
| ~1.51-1.60+ | Rotating-frame problems, computer problems | 1_newtonian-mechanics-review §1.2, §1.11 | partial |

**Coverage: 4/5 yes, 1/5 partial** -- the review chapter ladders Newton's
laws, polar-coordinate F = ma (including the centrifugal and Coriolis
acceleration terms) and the standard worked examples. The partial is
Taylor's rotating-frame problem gallery: we derive the inertial
acceleration terms and work one non-inertial example (§1.11), but the
full rotating-frame problem set (deflection of falling bodies,
rotating-tube problems) is not laddered.

## Chapter 2: Projectiles and Charged Particles (~2.1-2.55, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~2.1-2.15 | Vacuum projectile motion, range, trajectory | course/a5 §1; course/b1 | yes |
| ~2.16-2.35 | Linear air resistance, terminal velocity, time constant | 1-classical-mechanics/17 (2026-12-18) | yes |
| ~2.36-2.50 | Quadratic drag, exact solutions, terminal regimes | 1-classical-mechanics/17 (2026-12-18) | yes |
| ~2.51-2.55 | Charged particle in E and B fields | 9_problem-set P8; 3_lagrangian §3.11 | partial |

**Coverage: 1/4 yes, 1/4 partial, 2/4 gap** -- the weakest chapter for us.
Drag is absent from the entire corpus: no terminal-velocity
derivation, no linear-drag exact solution, no quadratic-drag numerics
(the strings "terminal velocity" and "air resistance" return no
mechanics hits). The charged-particle row is thin in the same
direction: P8 formulates the Hamiltonian in an EM field and §3.11
foreshadows the helix via action arguments, but the cyclotron
frequency, the full helical motion, and E x B drift are never worked.

## Chapter 3: Momentum and Angular Momentum (~3.1-3.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~3.1-3.15 | Momentum conservation, N-particle centre of mass | course/c1; 1_newtonian-mechanics-review §1.5, §1.12 | yes |
| ~3.16-3.30 | Angular momentum of particles and systems | course/c5; 1_newtonian-mechanics-review §1.7 | yes |
| ~3.31-3.60 | Rocket equation, variable mass, CM-frame kinematics | 1_newtonian-mechanics-review §1.8-1.9; course/c4 | yes |

**Coverage: 3/3 yes** -- momentum, angular momentum, the rocket
equation, and CM-frame reasoning are all laddered with worked
examples on both tracks.

## Chapter 4: Energy (~4.1-4.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~4.1-4.20 | Work-energy theorem, potential energy, ME conservation | course/c2; 1_newtonian-mechanics-review §1.6 | yes |
| ~4.21-4.35 | Energy diagrams, turning points, stable and unstable equilibria | course/c3 (potential-energy diagrams) | yes |
| ~4.36-4.60+ | N-particle energy, time-dependent potentials | course/c4; 9_problem-set P7 | partial |

**Coverage: 2/3 yes, 1/3 partial** -- energy diagrams get a dedicated course
chapter (c3), which is more than many treatments give them. The
partial is Taylor's tail: P7's scaling potential V = V0(|x/a|^n) is
one good problem, but the time-dependent-potential problems and the
general N-particle energy bookkeeping are not laddered.

## Chapter 5: Oscillations (~5.1-5.50, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~5.1-5.20 | SHM, energy ledger, small-angle pendulum | course/e1 | yes |
| ~5.21-5.35 | Damped oscillations: under, critical, over; Q factor | course/e2 | yes |
| ~5.36-5.50 | Driven oscillations, resonance, peak width vs height | course/e2 | yes |
| ~5.x | Large-amplitude pendulum (nonlinear period) | course/e1 §3 | partial |

**Coverage: 3/4 yes, 1/4 partial** -- e2 is honest about its own scope (it
was written against the "resonance as slogan" defect) and carries the
Q factor, the peak width/height trade, and the quarter-car example.
The partial: e1 §3 states the small-angle caveat but never derives
the nonlinear period correction (the elliptic integral).

## Chapter 6: Calculus of Variations (~6.1-6.20, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~6.1-6.5 | Functionals, the fundamental lemma, Euler-Lagrange equation | 3_lagrangian §3.2 | partial |
| ~6.x | Brachistochrone, shortest path | 1-classical-mechanics/18 (2026-12-18) | yes |
| ~6.x | Catenary, soap film | 1-classical-mechanics/18 (2026-12-18) | partial (catenary laddered; soap film is an interleaving problem) |
| ~6.x | Hamilton's principle as the variational route | 3_lagrangian §3.3; 1_newtonian-mechanics-review §1.10 | yes |

**Coverage: 1/4 yes, 1/4 partial, 2/4 gap** -- a real gap. §3.2 uses the
fundamental lemma of the calculus of variations and sets its proof as
a Ponder item, but no classical variation problems exist: the strings
brachistochrone and catenary now live in
1-classical-mechanics/18 (2026-12-18: fundamental lemma proved,
brachistochrone, catenary, Euler-Lagrange, geodesics). Hamilton's principle
itself is well laddered, which masks the hole -- the machinery is
assumed rather than built.

## Chapter 7: Two-Body Central-Force Problems (~7.1-7.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~7.1-7.10 | Reduction to 1D, effective potential | 6_central-force-problems §6.1-6.2 | yes |
| ~7.11-7.20 | Orbit equation, conic sections, eccentricity | 6_central-force-problems §6.3 | yes |
| ~7.21-7.40 | Kepler orbits, ellipse energy, Kepler's laws | 6_central-force-problems §6.4-6.5; course/d1-d3 | yes |
| ~7.x | Kepler's equation, eccentric anomaly, time-of-flight | 6_central-force-problems §6.8 (2026-12-19) | yes |
| ~7.41-7.60 | Two-body reduction, Bertrand's theorem | 9_problem-set P11, P18 | yes |
| ~7.x | Rutherford deflection geometry | 6_central-force-problems §6.6 | partial |

**Coverage: 4/6 yes, 1/6 partial, 1/6 gap** -- the central-force track is
strong: the orbital equation with eccentricity, satellite and
Rutherford worked examples, and (exceeding Taylor, who only states
it) a proof of Bertrand's theorem in P18. The gap is the
time-parametrisation of orbits: Kepler's equation and the eccentric
anomaly are absent. The partial: §6.6 computes the deflection from the
orbit but stops before the cross section (deferred to the ch 14 row).

## Chapter 8: Systems of Particles (~8.1-8.50, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~8.1-8.10 | Centre of mass of N-particle systems | 1_newtonian-mechanics-review §1.12; course/c1 | yes |
| ~8.11-8.25 | CM-frame collision kinematics | course/c4 | yes |
| ~8.26-8.40 | Rocket equation, variable-mass systems | 1_newtonian-mechanics-review §1.8-1.9 | yes |
| ~8.41-8.50 | Three-body problem, tidal forces | course/d4 | partial |

**Coverage: 3/4 yes, 1/4 partial** -- d4 is a genuinely good three-body
entry point (differential gravity, tidal locking, the Roche limit,
spring and neap tides), but the restricted three-body problem's
Lagrange points and their stability are not reached.

## Chapter 9: Rotation in Inertial and Non-Inertial Frames (~9.1-9.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~9.1-9.15 | Angular momentum of particle and system, fixed-axis rotation | course/c5, b6; 1_newtonian-mechanics-review §1.7 | yes |
| ~9.16-9.35 | Centrifugal and Coriolis forces in rotating frames | 1_newtonian-mechanics-review §1.2, §1.11; course/b5 | yes |
| ~9.x | Foucault pendulum | 1-classical-mechanics/8 §8.10 (2026-12-18) | yes |
| ~9.36-9.60 | Tides as inertial forces | course/d4 | yes |

**Coverage: 3/4 yes, 1/4 partial** -- the rotating-frame machinery exists
(polar-coordinate derivation of both inertial terms, plus a worked
non-inertial example), and tides are treated through the same
differential-gravity lens Taylor uses. The partial: Foucault's
pendulum is named in c5 but never derived from the Coriolis term.

## Chapter 10: Rotational Dynamics of Rigid Bodies (~10.1-10.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~10.1-10.20 | Inertia tensor, principal axes, rolling | 8_rigid-body-dynamics §8.1-8.4; course/b7; 9_problem-set P9 | yes |
| ~10.21-10.40 | Euler equations, torque-free stability | 8_rigid-body-dynamics §8.5-8.6; 10_rigid-body-dynamics-advanced-topics §9.1-9.2 | yes |
| ~10.41-10.60 | Symmetric top, precession, gyroscopes | 8_rigid-body-dynamics §8.7-8.8; 10_rigid-body-dynamics-advanced-topics §9.3-9.4 | yes |

**Coverage: 3/3 yes** -- the strongest chapter in the corpus: two
chapters (basic plus advanced) cover the inertia tensor with a cube
computation, Euler's equations, the tennis-racket instability, the
symmetric top, and gyroscopic precession, with course-track rolling
dynamics (b7, 18 rolling mentions) underneath.

## Chapter 11: Coupled Oscillators and Normal Modes (~11.1-11.50, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~11.1-11.20 | Two coupled oscillators, normal modes, secular equation | 7_small-oscillations-and-normal-modes §7.1-7.6 | yes |
| ~11.x | Orthogonality and normal coordinates | 7_small-oscillations-and-normal-modes §7.4 | partial |
| ~11.21-11.50 | N coupled pendulums, loaded string | 7_small-oscillations-and-normal-modes §7.5 | partial |

**Coverage: 1/3 yes, 2/3 partial** -- the matrix formulation, the secular
equation, mode orthogonality, and two worked examples (coupled
pendulums, small-oscillation double pendulum) are all present, plus
P4's coupled normal-mode problem. Missing precisely: normal
coordinates are never named as a change of variables, and the
N-chain/loaded-string spectrum that Taylor uses to bridge to waves
has no ladder. (course/e3-e5 treat waves, but not as coupled-oscillator
limits.)

## Chapter 12: Nonlinear Mechanics and Chaos (~12.1-12.60, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~12.1-12.30 | Driven damped pendulum, Poincare sections, strange attractors | 12_nonlinear-dynamics-and-chaos §11.3 | yes |
| ~12.x | Period doubling, Lyapunov exponents, universal constants | 12_nonlinear-dynamics-and-chaos §11.1-11.2 | divergent |
| ~12.31-12.60 | Double pendulum chaos, basins of attraction | 12_nonlinear-dynamics §11.4 (2026-12-19) | yes |

**Coverage: 1/3 yes, 1/3 divergent, 1/3 gap** -- better than expected: §11.3
covers the driven damped pendulum with Poincare sections, and the
route-to-chaos content includes Feigenbaum's delta and Lyapunov
exponents. The divergent: our chapter leads with the discrete logistic map
and treats the driven pendulum after; Taylor leads continuous. Same
destination, deliberate ordering. The gap: the double pendulum exists
here only in its linear regimes (3_lagrangian §3.5, 7_small §7.6) --
its chaotic regime, basins of attraction, and state-space geometry
are not laddered. KAM theory and symplectic structure
(16_symplectic-structure-and-kam-theory) go beyond Taylor's ch 12.

## Chapter 13: Hamiltonian Mechanics (~13.1-13.40, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~13.1-13.15 | Hamilton's equations, phase space, Liouville's theorem | 4_hamiltonian-mechanics §4.2-4.7 | yes |
| ~13.16-13.30 | Poisson brackets, canonical transformations | 4_hamiltonian-mechanics §4.8; 11_hamiltonian-mechanics-advanced-topics §10.1; 9_problem-set P6, P12, P17 | yes |
| ~13.31-13.40 | Hamilton-Jacobi, action-angle, adiabatic invariants | 4_hamiltonian-mechanics §4.9-4.10; 11_hamiltonian-mechanics-advanced-topics §10.2-10.4; 16_symplectic | yes |

**Coverage: 3/3 yes** -- the corpus exceeds the chapter: three Poisson
bracket problems, the Hamilton-Jacobi equation (including a
central-potential separation in P14), action-angle variables, and a
whole symplectic/KAM chapter Taylor does not attempt.

## Chapter 14: Collision Theory (~14.1-14.40, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~14.1-14.20 | Two-body collisions, elastic and inelastic, CM frame | course/c4; 1_newtonian-mechanics-review §1.10 | yes |
| ~14.21-14.40 | Differential cross section, Rutherford formula | 6_central-force-problems §6.7 (2026-12-18) | yes |
| ~14.x | General cross-section kinematics, hard spheres | 6_central-force-problems §6.7 | yes |

**Coverage: 3/3 yes** (2026-12-18: §6.7 added the impact-parameter
formalism, the differential cross section, and the Rutherford formula
with the forward-divergence discussion) -- collision kinematics in the
CM frame are well covered on the course track, and the classical
scattering formalism is now the other complete half.

## Chapter 15: Special Relativity (~15.1-15.70, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~15.1-15.30 | Postulates, time dilation, length contraction, Lorentz transformation | course/j1, j2 | yes |
| ~15.31-15.50 | Relativistic energy, momentum, invariants | course/j3 | yes |
| ~15.51-15.70 | Relativistic collisions, four-vectors, Doppler | course/j4; course/e8 | partial |

**Coverage: 2/3 yes, 1/3 partial** -- j3 derives relativistic momentum from
conservation under Lorentz transformations, which is Taylor's own
route. The partial: j4's spacetime diagrams and causality are good,
but the four-vector formalism and the relativistic collision algebra
(invariant mass in collision problems) are absent; e8's Doppler is
the classical wave treatment, not the relativistic one.

## Chapter 16: Continuum Mechanics (~16.1-16.50, topic-mapped)

| Taylor ~# | Topic | Our corpus | Coverage |
| --- | --- | --- | --- |
| ~16.1-16.15 | Hydrostatics, pressure, buoyancy | course/e6 | yes |
| ~16.16-16.30 | Continuity, Bernoulli, applications | course/e7 | yes |
| ~16.31-16.40 | Stress, strain, Young's modulus, elasticity | 17_drag-and-air-resistance §17.9 (2026-12-19) | yes |
| ~16.41-16.50 | Viscosity, Reynolds number, boundary layers | 17_drag-and-air-resistance §17.9 (2026-12-19); boundary layers referenced via e7 | partial |

**Coverage: 2/4 yes, 2/4 gap** -- ideal-fluid mechanics is laddered with
worked examples (ship buoyancy, Venturi tap). Everything involving
internal stress is not: no elasticity (stress/strain tensors, Young's
modulus) and no real viscosity -- e7's only viscosity content is a
pitfall warning against forgetting Prandtl's boundary layer.

---

## TOTAL: 46/58 row-groups fully covered (79%), 11 partial, 0 uncovered, 1 divergent

2026-12-19/20: 17_drag-and-air-resistance, 18_calculus-of-variations, §6.7
scattering, §6.8 Kepler's equation, §8.10 Foucault, §11.4 double-pendulum
chaos, and §17.9 continuum elasticity closed the big gap clusters and the
Kepler/chaos/continuum uncovered rows.

## Gaps

| Uncovered / thin range | What is missing | Where the ladder belongs | Effort |
| --- | --- | --- | --- |
| ch 2 (~2.16-2.50) | drag entirely: linear exact solution, terminal velocity, quadratic regimes | new 1-classical-mechanics chapter (projectile motion with drag) | L |
| ch 6 (~6.1-6.20) | functional E-L beyond the lemma; brachistochrone, catenary, soap film | 2_generalised-coordinates-and-constraints extension or new chapter | M |
| ch 14 (~14.21-14.40) | d(sigma)/d(omega), Rutherford formula from the §6.6 orbit | 6_central-force-problems §6.6 extension | M |
| ch 16 (~16.31-16.50) | stress/strain, Young's modulus, viscosity, Reynolds number | course/e-track extension (e6-e7 successors) | L |
| ch 12 (~12.31-12.60) | double pendulum chaotic regime, basins of attraction | 12_nonlinear-dynamics-and-chaos additions | M |
| ch 2 (~2.51-2.55) | cyclotron frequency, helix motion, E x B drift | new charged-particle block in 1-classical-mechanics | S |
| ch 7 (~7.x) | Kepler's equation, eccentric anomaly, time-of-flight | 6_central-force-problems + course/d-track | S |
| ch 9 (~9.x) | Foucault pendulum derivation from the Coriolis term | 1_newtonian-mechanics-review §1.11 addition | S |
| ch 11 (~11.x) | normal coordinates; N-chain/loaded-string spectrum | 7_small-oscillations-and-normal-modes additions | S |
| ch 5 (~5.x) | nonlinear pendulum period (elliptic integral) | course/e1 addition | S |

## Recommended next ladders (prioritised)

1. **Projectile motion with drag (ch 2).** Linear drag exactly
   (terminal velocity, time constant, relaxation solution), quadratic
   drag numerically. The largest single gap -- two fully uncovered
   row-groups -- and the natural continuation of b1/a5's vacuum
   projectiles. Also the honest answer students need after seeing
   air-resistance hand-waving.
2. **Calculus of variations block (ch 6).** The fundamental lemma's
   proof (already a Ponder item in §3.2) plus the brachistochrone,
   catenary, and soap film. Feeds directly into Hamilton's principle,
   which is already laddered -- the machinery becomes built rather
   than assumed.
3. **Rutherford cross section (ch 14).** One focused extension of
   §6.6: from the orbit we already have to d(sigma)/d(omega) and the
   Rutherford formula. Closes both the partial here and the gap, and the
   formula's cultural weight (Geiger-Marsden to the nuclear atom) is
   high.
4. **Charged-particle motion block (ch 2 tail).** Cyclotron
   frequency, the helix, E x B drift; the helix is already
   foreshadowed in §3.11 and P8 has the Hamiltonian. Small effort,
   and it bridges to 3-electromagnetism.
5. **Chaos additions (ch 12).** The double pendulum's chaotic regime
   (reusing §3.5's Lagrangian), basins of attraction, state-space
   geometry. Medium effort; the chapter's Poincare-section machinery
   is already in place to build on.
6. **Small-effort sweep.** Foucault pendulum (§1.11), Kepler's
   equation (§6.4), normal coordinates (§7.4), nonlinear pendulum
   period (e1). Each is a single-block addition closing one partial row.
