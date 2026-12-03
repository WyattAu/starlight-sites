---
title: "M3: Partition Functions: the Counting Machine"
description: "Gibbs's 1902 machine that turns one sum into all of thermodynamics: the Boltzmann factor, the canonical ensemble, the partition function as thermodynamics' generator, and the two-level system that gives back K1's spectrum in one exponent."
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
    {"name": "M3: Partition Functions", "url": "https://physics.wyattau.com/course/m3-partition-functions/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is the Boltzmann factor?
What does one function need to store to give all of thermodynamics?
Why does a state's population fall exponentially with its energy?
Failure to answer is the signal to read closely.

**The Defect.** Statistical mechanics is taught as a parade of
ensembles with separate derivations, and the unifying machine is
lost: for a system in contact with a heat bath at temperature $T$,
*every* equilibrium quantity (average energy, heat capacity,
pressure, entropy, free energy) is computed from one sum, the
**partition function** $Z = \sum_i e^{-E_i/kT}$. The second defect:
the Boltzmann factor $e^{-E/kT}$ is quoted without its derivation,
which M2's slope definition supplies in three lines: the factor is
what the reservoir's entropy bookkeeping decrees for a subsystem.

**The One-Line Reveal.** A subsystem in a bath at $T$ occupies
state $i$ with probability $P_i = e^{-E_i/kT}/Z$, the Boltzmann
factor normalized; the sum $Z$ is thermodynamics' generator, and
differentiating it once gives energy, twice gives heat capacity,
and a logarithm gives the free energy.

**History.** Josiah Willard Gibbs built the ensemble formalism in
*Elementary Principles of Statistical Mechanics* (1902), his last
book, unifying Boltzmann's gas work and Maxwell's distribution into
the canonical, microcanonical, and grand-canonical machines. Gibbs's
notation survives intact, and Einstein, who called Gibbs's book the
greatest he had read, used it as scaffolding for his own fluctuation
calculations. The Boltzmann factor's empirical life predates the
machine (K1's spectrum is it applied to radiation), and the
partition function's quantum version, summing over energy levels
instead of classical states, was Sommerfeld's and Planck-school
work in the 1910s: the machine predates quantum mechanics and
absorbed it without changing shape.

## 1. The Boltzmann Factor, Derived from the Slope

Put a small subsystem (one atom, one oscillator) in contact with a
reservoir at temperature $T$. The probability that the subsystem
holds energy $E_i$ is proportional to the reservoir's multiplicity
when it keeps $E_i$ for itself: $\Omega_\text{res}(E_\text{tot} -
E_i)$. Take the log and expand to first order in $E_i$:

$$
\ln\Omega_\text{res} = \ln\Omega_0 - \frac{E_i}{kT}
\quad\Longrightarrow\quad
P_i = \frac{e^{-E_i/kT}}{Z}
$$

using M2's slope $1/T = \partial S/\partial E$: the Boltzmann factor
is the reservoir's entropy bookkeeping seen from inside the
subsystem. High-energy states are exponentially rare, and the
rarity's rate is the temperature: cold baths punish excited states,
hot baths tolerate them. The partition function

$$
Z = \sum_i e^{-E_i/kT}
$$

normalizes the probabilities, and its derivatives generate
everything:

$$
\langle E\rangle = -\frac{\partial \ln Z}{\partial \beta}, \qquad
F = -kT\ln Z, \qquad \beta = \frac{1}{kT}
$$

energy, free energy, and by more differentiating, entropy, pressure,
heat capacity: one sum, all of equilibrium thermodynamics.

**Ponder (attempt the two-level machine).** Attempt the canonical
arithmetic for a two-level system ($0$, $\varepsilon$): compute $Z$,
the excited-state probability, the average energy at high and low
temperature, and check both limits against your physical intuition.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$Z = 1 + e^{-\beta\varepsilon}$. Excited probability $P_e =
e^{-\beta\varepsilon}/Z$. Average energy $\langle E\rangle =
\varepsilon P_e = \varepsilon/(e^{\beta\varepsilon} + 1)$. Limits:
$\beta\varepsilon \to \infty$ (cold) gives $Z \to 1$, $P_e \to 0$,
$\langle E\rangle \to 0$: everyone in the ground state, no energy
to spend. $\beta\varepsilon \to 0$ (hot) gives $Z \to 2$,
$P_e \to 1/2$, $\langle E\rangle \to \varepsilon/2$: half the
subsystems excited, the classical limit where every level is
equally affordable. The machine's arithmetic matches the physics at
both ends, and M4's Bose and Fermi versions will show what
indistinguishability does to the middle.

</div>
</details>

**Ponder (attempt the generator).** Attempt to verify that the
partition function is more than a normalizer: differentiate $\ln Z$
with respect to $\beta$ for the two-level system and recover
$\langle E\rangle$, then decide what one more differentiation
gives.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\ln Z = \ln(1 + e^{-\beta\varepsilon})$, so $-\partial \ln
Z/\partial \beta = \varepsilon e^{-\beta\varepsilon}/(1 +
e^{-\beta\varepsilon}) = \langle E\rangle$: the first derivative is
the mean energy. The second derivative gives the heat capacity:
$C = \partial\langle E\rangle/\partial T = k(\beta\varepsilon)^2
e^{\beta\varepsilon}/(1 + e^{\beta\varepsilon})^2$, which peaks
near $\beta\varepsilon \approx 2.4$ and vanishes at both extremes
(a Schottky anomaly, measured in spin systems). The generator's
claim is literal: every thermodynamic observable is a derivative
of one logarithm, which is why the partition function is the
discipline's single object of worship.

</div>
</details>

:::note[Quick check]

1. (E) Define the canonical ensemble's setting, and what distinguishes
   it from M1's isolated counting.
2. (E) Compute $Z$ for a three-level ladder ($0$, $\varepsilon$,
   $2\varepsilon$) and the ground-state probability at
   $\beta\varepsilon = 2$.
3. (M) Derive the Boltzmann factor from M2's slope, and state where the
   reservoir's entropy enters.
4. (M) Compute the average energy of the two-level system at
   $\beta\varepsilon = 1$, and the excited fraction.
5. (M) Trap: "the partition function is just the normalization, so it
   carries no physics." Decide what the derivatives actually give.
6. (M) State Einstein's and Debye's use of the partition function for
   solids, and what the Einstein model gets right and wrong.
7. (H) Decide why the equipartition theorem (F3's $\tfrac{1}{2}kT$ per
   degree) emerges from the partition function at high temperature,
   and when it fails (K1's catastrophe).
8. (H) Synthesise with K1 and F6: state which of K1's spectra is the
   radiation field's partition function, and what F6's engines
   compute with $F = -kT\ln Z$.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Fixed temperature (contact with a reservoir), fluctuating
energy; M1's microcanonical counting fixed energy instead, and the
canonical trades exact energy for a temperature: the experimental
norm. The tempting shortcut is summing energies without degeneracies; the error is that each distinct state contributes, and missing degeneracy undercounts every thermodynamic quantity downstream.
**2.** $Z = 1 + e^{-2} + e^{-4} \approx 1.1547$; ground
probability $1/Z \approx 86.6\%$: the ladder's bottom floor takes
the crowd, as Boltzmann's exponential demands.
**3.** Subsystem energy $E_i$ leaves the reservoir
$\Omega_\text{res}(E_\text{tot} - E_i)$, whose log's slope is
$-1/kT$: expanding to first order gives the factor $e^{-E_i/kT}$,
the reservoir's bookkeeping as the subsystem's fate.
**4.** $\langle E\rangle = \varepsilon/(e + 1) \approx
0.269\varepsilon$, excited fraction $e^{-1}/(1 + e^{-1}) \approx
26.9\%$: a quarter excited at one quantum of thermal energy, the
crossover M1's $hf = kT$ border described.
**5.** $Z$ is the generator: $\ln Z$ differentiates to mean energy,
free energy, entropy, pressure, and heat capacity, each derivative
one observable deeper: the normalizer view misses the entire
output side of the machine.
**6.** Einstein's 1907 solid model summed independent oscillators,
predicting heat capacity's fall at low temperature (classical
Dulong-Petit's $3R$ breaking down): right on the fall, wrong on the
shape, and Debye's 1912 phonon spectrum fixed the curve.
**7.** At $kT \gg$ level spacing, $e^{-\beta E} \approx 1 -
\beta E$, and the average energy per quadratic degree becomes
$\tfrac{1}{2}kT$: equipartition is the machine's high-temperature
expansion, failing exactly when levels stop being affordable,
K1's cutoff in another costume.
**8.** K1's Planck spectrum is the radiation field's partition
function summed over oscillator modes (the same exponential
occupancy); F6's engines compute work from free-energy differences
$F = -kT\ln Z$, so the Carnot bound and the partition function are
the same thermodynamics in two costumes.

</div>
</details>

:::

## Worked Example: The Two-Level Thermometer

**Problem.** A spin-1/2 paramagnet in a magnetic field is a two-level
system with splitting $\Delta E = g\mu_B B \approx 2\,\text{J/mol}$
at one tesla. Compute the partition function per spin at $4\,\text{K}$,
the excited fraction, the average energy, and the heat capacity's
peak position, and decide what the magnetometer measures.

**Solution.** $\beta\Delta E = \Delta E/(RT)$ per mole units:
$2/(8.314 \times 4) \approx 0.060$, so

$$
Z = 1 + e^{-0.060} \approx 1.942, \qquad
f_\text{excited} = \frac{e^{-0.060}}{1.942} \approx 48.4\%
$$

Average energy per mole: $\langle E\rangle = \Delta E
f_\text{excited} \approx 0.97\,\text{J/mol}$, nearly half the
splitting's value: at $4\,\text{K}$ the splitting is already small
against thermal energy, and the spins are almost evenly split. The
heat capacity peaks where $\beta\Delta E \approx 2.4$, that is
$T \approx 0.1\,\text{K}$: the Schottky anomaly's position is a
thermometer, and measuring its height calibrates the spin density.
Paramagnetic salt thermometers, working down to millikelvins in
dilution refrigerators, are this worked example wearing a
thermometer sticker: one exponent, one field, and the temperature
read off the anomaly's shape. $\blacksquare$

## Common Pitfalls

- **Treating $Z$ as bookkeeping.** It is the generator; every
  thermodynamic quantity is a derivative of its logarithm, and
  "just normalizing" forfeits the machine.
- **Summing classical states for quantum systems.** Indistinguishable
  particles overcount; M4's Bose and Fermi sums replace the
  classical $Z$, and the corrections are exactly the quantum
  statistics' content.
- **Forgetting the reservoir.** The canonical ensemble presumes
  contact with a bath; isolated systems live in M1's microcanonical
  counting, and mixing the two produces wrong fluctuations.
- **Applying equipartition below the crossover.** $\tfrac{1}{2}kT$
  per degree holds when $kT$ dwarfs the level spacing: frozen modes
  (K1's catastrophe, M4's statistics) drop out of $Z$ and out of
  the heat capacity.

## Cross-References

- **[M2: Boltzmann's Entropy](/course/m2-boltzmanns-entropy-and-temperature/)**:
  the slope the factor is derived from.
- **[K1: Blackbody Radiation](/course/k1-blackbody-radiation/)**: the
  radiation field's partition function.
- **[M4: Quantum Statistics](/course/m4-quantum-statistics/)**: the
  machine rebuilt for indistinguishability.
- **[F6: Heat Engines](/course/f6-heat-engines/)**: the free energy
  engines spend.
