---
title: "M4: Quantum Statistics: Bosons and Fermions"
description: "Bose's 1924 counting of indistinguishable photons that Einstein extended to atoms, Fermi and Dirac's 1926 statistics, the condensate predicted in"
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-m
categories:
  - course
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"name": "Home", "url": "https://physics.wyattau.com"},
    {"name": "The Course", "url": "https://physics.wyattau.com/course"},
    {"name": "Stage M", "url": "https://physics.wyattau.com/course/"},
    {"name": "M4: Quantum Statistics", "url": "https://physics.wyattau.com/course/m4-quantum-statistics/"}
  ]
}
</script>

**Recall prompts.** Before reading: can two photons occupy the same
state? Can two electrons? What is a Bose-Einstein condensate? Failure
to answer is the signal to read closely.

**The Defect.** Quantum statistics is taught as two distribution
formulas, Bose-Einstein and Fermi-Dirac, with the counting behind
them compressed. The physics: *indistinguishability* changes the
arithmetic fundamentally. Identical bosons (integer spin) can share
states and their multiplicity counts combinations, producing
clumping and condensation; identical fermions (half-integer spin)
cannot, producing exclusion and degeneracy pressure. The second
defect is the reach: the same two distributions explain blackbody
radiation, the electron gas in metals, white dwarfs, neutron stars,
superfluid helium, and the laser, which is why M4 is the stage
where the course's quantum and thermal threads knit.

**The One-Line Reveal.** Indistinguishable particles obey two
statistical laws: bosons clump into shared states with mean
occupancy $1/(e^{\beta(E-\mu)} - 1)$ (condensing at low
temperature into one collective state), fermions fill states one
per quantum with occupancy $1/(e^{\beta(E-\mu)} + 1)$ up to the
Fermi energy, and between the two statistics the universe's matter
and light divide themselves completely.

**History.** Satyendra Nath Bose sent Einstein a 1924 paper deriving
Planck's law by counting indistinguishable photons, with no
quantization postulate; Einstein translated it, extended the
counting to atoms, and predicted in 1925 that a gas could condense
into a single quantum state. Enrico Fermi and Paul Dirac
independently produced the exclusion-based statistics in 1926, and
Pauli's 1940 spin-statistics theorem made the integer/half-integer
split a theorem rather than a rule. Subrahmanyan Chandrasekhar's
1930s work computed white dwarfs standing on fermion degeneracy
(Nobel 1983), and the Bose-Einstein condensate was finally made in
1995: rubidium at $170\,\text{nK}$ (Cornell and Wieman) and sodium
at $2\,\mu\text{K}$ (Ketterle), sharing the 2001 Nobel, seventy
years after the prediction. Bose died in 1974, unaware his
three-page letter had opened a branch of physics.

## 1. Two Countings, Two Distributions

Counting indistinguishable particles among energy levels changes
the multiplicities. **Bosons** (photons, helium-4, gluons) may pile
into one state, and the mean occupancy of a level of energy $E$ is

$$
\bar{N} = \frac{1}{e^{\beta(E - \mu)} - 1}
$$

**Fermions** (electrons, protons, neutrons) fill states once each:

$$
\bar{N} = \frac{1}{e^{\beta(E - \mu)} + 1}
$$

with $\mu$ the chemical potential, the energy that changes the
particle count. At zero temperature the fermion distribution is a
step: every state below the **Fermi energy** filled, none above,
and the filled sea's pressure (K5's confinement bill) is what
resists compression. Planck's law (K1) is the boson counting
applied to radiation: Bose's original derivation, with no
equipartition and no ad-hoc quantization, the mode occupancy
formula doing all the work.

## 2. Condensates and Degenerate Stars

Cool a boson gas and the occupancy of the ground state grows; at a
critical temperature

$$
T_c \approx \frac{3.3\,\hbar^2 n^{2/3}}{mk}
$$

a macroscopic fraction of all atoms occupies a single quantum
state: the **Bose-Einstein condensate**, millions of atoms behaving
as one wavefunction. Superfluid helium-4 is a condensate's cousin
(frictionless flow, quantized vortices); lasers are photon
condensates' practical cousins (photons in one mode). Degenerate
fermion matter holds the cosmos's corpses together: a white dwarf
is electron-degenerate matter with pressure independent of
temperature, and Chandrasekhar's limit ($1.4$ solar masses) marks
where even fermion pressure loses to gravity, collapsing the core
toward neutron degeneracy, and past that, the black hole.

**Ponder (attempt Bose's counting).** Attempt to derive Planck's law
Bose's way: count indistinguishable photons among modes, compute the
mean occupancy, and verify that no ad-hoc quantization assumption
entered.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Bose counted the ways to distribute $N$ indistinguishable photons
among modes of energy $h\nu$: the multiplicity is a combinations
count, and maximizing entropy with fixed total energy gives mean
occupancy $\bar{N} = 1/(e^{h\nu/kT} - 1)$ directly. Multiplying by
the mode density ($8\pi\nu^2/c^3$ from H5's counting) gives
Planck's law exactly, with no $E = hf$ assumption inserted: the
quantum emerges from indistinguishability plus discreteness of
modes. The economy stunned Einstein: Planck's 1900 postulate was
derivable from statistics alone, which is why Einstein translated
the paper and immediately extended it.

</div>
</details>

**Ponder (attempt the corpse).** Attempt to explain a white dwarf's
resistance to gravity without any force: a solar mass compressed to
Earth's size, electrons packed to degeneracy. Compute the Fermi
energy's order of magnitude and decide why the Pauli principle, not
pressure laws, holds the star.

<details class="wn-spoiler">
<summary>The resolution</summary>
<details class="wn-spoiler-body">

White-dwarf densities put electrons a tenth of an angstrom apart,
so the Fermi energy $\approx \hbar^2/(2m_e\Delta x^2)$ (K5's
confinement energy) reaches megaelectronvolts, corresponding to
$10^9\,\text{K}$ of classical temperature: the electrons are a
degenerate gas whose pressure is set by the Pauli-filled sea, not
by heat. No temperature law is needed: compression shrinks
$\Delta x$, raising the Fermi energy and the pressure
mechanically. The star stands on symmetry, and when gravity
exceeds the electron degeneracy ceiling (Chandrasekhar's $1.4$
solar masses), the electrons merge with protons into neutrons:
the next floor, held by the same principle with a heavier fermion.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) State the occupancy formulas for bosons and fermions, and what
   the $+1$ versus $-1$ encodes.
2. (E) Compute the Bose-Einstein condensation temperature for
   rubidium-87 ($n = 10^{14}\,\text{cm}^{-3}$, $m = 1.44\times
   10^{-25}\,\text{kg}$), and compare with the $170\,\text{nK}$
   achieved.
3. (M) Compute the Fermi energy of copper's conduction electrons
   ($n = 8.5\times10^{28}\,\text{m}^{-3}$).
4. (M) State which statistics governs photons, helium-4, and electrons,
   and what the spin-statistics theorem says about the split.
5. (M) Trap: "bosons attract each other, that's why they condense."
   Decide the actual mechanism.
6. (M) Compute a $2\,\text{eV}$ electron's probability of occupying a
   state $0.5\,\text{eV}$ above the Fermi level at room temperature,
   from Fermi-Dirac.
7. (H) Decide why the laser is "bosons at work" and the transistor is
   "fermions at work," from each device's occupancy need.
8. (H) Synthesise with L2 and K1: state what the spin-statistics theorem
   connects, and what K1's blackbody spectrum is in this chapter's
   language.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the minus sign in the boson denominator allows occupancy above one; the plus sign in the fermion denominator caps it at one. Slot 8: white dwarfs stand on symmetry, not on any force.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Bosons: $1/(e^{\beta(E-\mu)} - 1)$, the minus sign allowing
occupancy above one (clumping); fermions: $1/(e^{\beta(E-\mu)} +
1)$, the plus sign capping occupancy at one (exclusion): the sign
is the statistics. The tempting shortcut is applying Maxwell-Boltzmann counting to identical particles; the mistake is that indistinguishability removes the n factorial, and bosons and fermions diverge in opposite directions from there.
**2.** $T_c = 3.3\hbar^2 n^{2/3}/(mk) \approx 3.3(1.055\times
10^{-34})^2 (10^{20})^{2/3}/(1.44\times10^{-25} \times 1.38\times
10^{-23}) \approx 100\,\text{nK}$: the achieved $170\,\text{nK}$
with evaporative cooling matches, and the condensed fraction grew
past half.
**3.** $E_F = \hbar^2(3\pi^2n)^{2/3}/2m \approx 7.0\,\text{eV}$:
copper's electrons form a degenerate sea with Fermi velocity
$1.6\times10^6\,\text{m/s}$, and N1's conductivity reads off this
sea.
**4.** Photons and helium-4: bosons; electrons: fermions. The
spin-statistics theorem (Pauli 1940): integer spin demands Bose
statistics, half-integer demands Fermi, a consequence of
relativistic quantum field theory that no nonrelativistic
argument can derive.
**5.** Bosons do not attract: identical bosons' amplitudes
*reinforce* when sharing a state, so shared states carry more
probability than separate ones. The clumping is statistics, not
force, which is why the condensate forms at zero interaction
energy in principle.
**6.** $f = 1/(e^{(E - E_F)/kT} + 1) = 1/(e^{0.5/0.026} + 1) =
1/(e^{19.2} + 1) \approx 4.6\times10^{-9}$: a few parts per
billion above the Fermi level are occupied at room temperature,
and that thin excited tail *is* the transistor's current.
**7.** A laser needs many photons in one mode: bosons oblige, so
stimulated emission piles into the same state. A transistor needs
a controllable thin electron tail above a Fermi sea: fermions
oblige with exponentially sharp edges. One device spends boson
clumping, the other spends fermion exclusion.
**8.** The theorem ties spin's integer-ness to the statistics, the
rule L2's fermions obeyed and M4's bosons obey inversely; and K1's
blackbody spectrum is precisely Bose counting plus mode density:
Planck's law stated as a photon occupancy curve.

The trap is explaining condensation as bosons attracting each other:
the error is that ideal bosons exert no force at all, the minus sign
in the occupancy denominator merely permits shared occupation of one
state, and applying Maxwell-Boltzmann counting to identical particles
misses both that sharing and the fermion exclusion cap.

</div>
</details>

:::

## Worked Example: Planck's Law, Bose's Way

**Problem.** Derive the radiation spectrum by counting
indistinguishable photons in the electromagnetic modes: compute the
mean occupancy per mode at temperature $T$, assemble the spectral
energy density, and compare its high-frequency limit with Wien's
and its low-frequency limit with Rayleigh's.

**Solution.** Mean occupancy of a mode at energy $h\nu$:

$$
\bar{N} = \frac{1}{e^{h\nu/kT} - 1}
$$

Mode density: $8\pi\nu^2/c^3$ per volume per frequency. Spectral
energy density:

$$
u(\nu) = \frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/kT} - 1}
$$

High frequency: the $-1$ in the denominator drops out, giving
Wien's exponential falloff. Low frequency: expand the exponential,
$e^{x} - 1 \approx x$, giving the Rayleigh-Jeans form with the
quantum's $h$ cancelling and the classical counting surviving: both
historical limits fall out of one occupancy formula. K1's
catastrophe is here visible as the low-frequency expansion's
failure at high frequency, cured by the $-1$ that Bose's
indistinguishability counting supplies. The whole spectrum, the
whole controversy, and the whole quantum, in one occupancy curve.
$\blacksquare$

## Common Pitfalls

- **Reading statistics as attraction.** Bosons' clumping is
  amplitude reinforcement, not force; fermions' exclusion is
  symmetry, not repulsion. Neither needs an interaction term.
- **Forgetting indistinguishability changes the count.** Classical
  statistics double-counts identical particles; the Bose and Fermi
  multiplicities differ from Maxwell-Boltzmann's by exactly the
  occupancy signs, and the differences are measurable.
- **Assuming degeneracy pressure needs cold.** Degenerate matter is
  temperature-independent: the pressure comes from filling, not
  from heat, which is why white dwarfs cool without shrinking.
- **Confusing condensation with liquefaction.** A BEC is millions of
  atoms in *one quantum state* at nanokelvin temperatures; it is
  not a droplet, and its coherence (one wavefunction for the cloud)
  is the property that matters.

## Cross-References

- **[M1: Counting States](/course/m1-counting-states/)**: the
  distinguishable counting this chapter replaces.
- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the spin side of the statistics theorem.
- **[K1: Blackbody Radiation](/course/k1-blackbody-radiation/)**: the
  spectrum re-derived without postulate.
- **[N4: Superconductivity](/course/n4-superconductivity/)**: fermions
  pairing into bosons, and condensing.
