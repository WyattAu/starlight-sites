---

date: 2026-07-23T21:57:32+01:00
title: "Microcanonical Ensemble"
tags:
  - Physics
  - University
description: "The describes an isolated system with fixed total energy Particle number And vol Comprehensive educational content coverage with definitions and"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "14_microcanonical Ensemble", "url": "https://physics.wyattau.com/2-thermal-physics/microcanonical-ensemble"}]
}
</script>

The **microcanonical ensemble** describes an isolated system with fixed total energy $E$ Particle
number $N$ And volume $V$.

**History.** Ludwig Boltzmann proposed the counting [entropy](/glossary/), $S$ proportional to $\ln W$, in 1877, in a short paper that drew little notice at the time; the idea had come to him as a shift from continuous to combinatorial arguments. Max Planck gave the relation its constant $k_B$ and its modern form $S = k_B \ln W$ in 1900-1901 while introducing the quantum of energy, and it is Planck's version that is engraved on Boltzmann's Vienna gravestone. Josiah Willard Gibbs's 1902 Statistical Mechanics then placed the microcanonical ensemble at the foundation of the subject.

**Ponder (attempt the logarithm).** Boltzmann's entropy is the logarithm of the state count. Attempt to derive the logarithm rather than assume it: when two independent systems are combined, their state counts multiply, $\Omega = \Omega_1 \Omega_2$. Which property of entropy forces $S = c \ln \Omega$, and what fixes the constant $c$?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Entropy must be additive: two separated systems' entropy is the sum of their entropies. Additivity converts the multiplication of counts into an addition only under the logarithm, since $c \ln(\Omega_1 \Omega_2) = c \ln \Omega_1 + c \ln \Omega_2$. Monotonicity fixes the sign of $c$, and matching one measured scale (the ideal gas or blackbody spectrum) fixes its value: $c = k_B$, the constant Planck named for Boltzmann.

</div>
</details>

### 14.1 Density of States

The number of microstates with energy between $E$ and $E + \delta E$ is:

$$
\Omega(E, V, N) = \int_{E < \mathcal{H} < E + \delta E} \frac{d^{3N}q\, d^{3N}p}{N!h^{3N}}
$$

The **entropy** (Boltzmann entropy):

$$
S(E, V, N) = k_B \ln \Omega(E, V, N)
$$

The **temperature** is defined via:

$$
\frac{1}{T} = \frac{\partial S}{\partial E}
$$

### 14.2 The Ideal Gas in the Microcanonical Ensemble

For $N$ non-interacting particles in volume $V$ with total energy $E$:

$$
\Omega = \frac{V^N}{N!}\frac{(2\pi m E)^{3N/2}}{E\, \Gamma(3N/2)\, h^{3N}} \cdot \frac{\delta E}{E}
$$

Using Stirling's approximation and the large-argument expansion of the Gamma function:

$$
S = Nk_B\left[\ln\!\left(\frac{V}{N}\right) + \frac{3}{2}\ln\!\left(\frac{4\pi m E}{3Nh^2}\right) + \frac{5}{2}\right]
$$

This is the **Sackur--Tetrode equation**, identical to the canonical ensemble result (as expected by
ensemble equivalence).

From $1/T = \partial S/\partial E$:

$$
E = \frac{3}{2}Nk_B T
$$

Reproducing the equipartition theorem.

### 14.3 Classical Virial Theorem

For a system with Hamiltonian
$\mathcal{H} = \sum_i p_i^2/(2m_i) + U(\mathbf{r}_1, \ldots, \mathbf{r}_N)$:

$$
\left\langle \sum_i \mathbf{p}_i \cdot \frac{\partial \mathcal{H}}{\partial \mathbf{p}_i} \right\rangle = 3Nk_B T
$$

$$
\left\langle \sum_i \mathbf{r}_i \cdot \frac{\partial \mathcal{H}}{\partial \mathbf{r}_i} \right\rangle = -3Nk_B T
$$

For a [power](/glossary/)-law potential $U \propto r^n$ This gives:

$$
\langle K \rangle = \frac{n}{2}\langle U \rangle
$$

(For the harmonic oscillator, $n = 2$: $\langle K \rangle = \langle U \rangle$.)

**Ponder (attempt the failure).** Ensemble equivalence is a theorem of the thermodynamic limit. Attempt to find its edge cases: what happens to energy fluctuations when interactions are long-ranged, as gravity's are, or when the entropy $S(E)$ loses concavity at a first-order transition?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Equivalence needs additive energy and a concave $S(E)$. With long-ranged forces, energy no longer scales with volume per particle, $\Delta E/E$ need not vanish, and the microcanonical ensemble allows a negative specific [heat](/glossary/): a gravitating cluster that radiates energy away heats up, which the canonical ensemble's bath forbids. A non-concave $S(E)$ makes the Legendre transform $\inf_E [E - \beta^{-1} S(E)]$ non-invertible: the canonical ensemble never visits the states between the concave hull's tangency points, and the two ensembles genuinely disagree.

</div>
</details>

### 14.4 Equivalence of Ensembles in the Thermodynamic Limit

In the thermodynamic limit ($N \to \infty$, $V \to \infty$, $N/V$ fixed), the microcanonical, canonical, and grand canonical ensembles produce identical thermodynamic predictions. This is a consequence of the fact that the energy fluctuations in the canonical ensemble scale as $\Delta E / E \sim 1/\sqrt{N}$, vanishing in the limit.

**Proposition 14.1.** For a system with Hamiltonian $\mathcal{H}$, the microcanonical entropy $S(E)$ and the canonical free energy $F(\beta) = -\beta^{-1} \ln Z(\beta)$ are related by the Legendre transform:

$$
F(\beta) = \inf_E [E - \beta^{-1} S(E)]
$$

### 14.5 The Third Law of Thermodynamics from the Microcanonical Ensemble

**Proposition 14.2 (Nernst's Theorem).** As $T \to 0$, the entropy of a system approaches a constant (zero for a non-degenerate ground state):

$$
\lim_{T \to 0} S(E, V, N) = k_B \ln g_0
$$

where $g_0$ is the degeneracy of the ground state.

In the microcanonical picture, at $T = 0$ the system occupies only the ground state microstate(s). If the ground state is unique, $\Omega = 1$ and $S = 0$.

### 14.6 Worked Example: Two-State Paramagnet

**Problem.** Consider $N$ non-interacting spin-1/2 particles in a magnetic field $B$. Each spin has energy $\pm \mu B$. Find the microcanonical entropy and the equation of state.

<details>
<summary>Solution</summary>

For a system with total energy $E = (N_\uparrow - N_\downarrow)\mu B = (2N_\uparrow - N)\mu B$, the number of microstates with $N_\uparrow$ up-spins is:

$$
\Omega(N_\uparrow) = \binom{N}{N_\uparrow} = \frac{N!}{N_\uparrow! (N - N_\uparrow)!}
$$

Using Stirling's approximation:

$$
S = k_B \ln \Omega = k_B[N\ln N - N_\uparrow\ln N_\uparrow - (N - N_\uparrow)\ln(N - N_\uparrow)]
$$

From $1/T = \partial S/\partial E$:

$$
\frac{1}{T} = \frac{k_B}{2\mu B} \ln\frac{N - N_\uparrow}{N_\uparrow}
$$

Solving for the magnetisation $M = (N_\uparrow - N_\downarrow)\mu B$:

$$
M = N\mu \tanh\left(\frac{\mu B}{k_B T}\right)
$$

This is the **Brillouin function** for spin-1/2, matching the canonical ensemble prediction.

</details>

<details>
<summary>Worked Example 14.2: Density of States for $N$ Harmonic Oscillators</summary>

For $N$ independent harmonic oscillators with frequency $\omega$ Total energy $E$:

$$
\Omega(E) = \frac{E^{N-1}}{(N-1)!\,(\hbar\omega)^N}
$$

Proof: The number of ways to distribute $E/(\hbar\omega)$ energy quanta among $N$ oscillators is the
stars-and-bars problem:

$$
\Omega = \binom{n + N - 1}{N - 1} = \frac{(n+N-1)!}{n!(N-1)!}
$$

Where $n = E/(\hbar\omega)$. For large $n$ using Stirling's approximation:

$$
S = k_B\left[(n+N)\ln(n+N) - n\ln n - N\ln N\right]
$$

$$
\frac{1}{T} = \frac{\partial S}{\partial E} = \frac{k_B}{\hbar\omega}\left[\ln(n+N) - \ln n\right] = \frac{k_B}{\hbar\omega}\ln\!\left(1 + \frac{N}{n}\right)
$$

At high $T$ ($n \gg N$): $E \approx Nk_B T$ (equipartition, each oscillator has energy $k_B T$).

</details>

### Additional Worked Example: The Einstein Solid

The paramagnet above counts binary choices, one spin at a time. The **Einstein solid**, Albert
Einstein's 1907 model of a crystal, counts energy quanta instead, and it is the canonical on-ramp
to temperature: two of these solids sharing energy across a wall generate the entropy definition
of $T$, the meaning of thermal [equilibrium](/glossary/), and the Boltzmann distribution, all with integer
arithmetic small enough to check by hand.

**The model.** A solid of $N$ independent harmonic oscillators, all of frequency $\omega$, holds
energy only in discrete packets. A **macrostate** is the pair $(q, N)$: $q$ quanta of energy
$\epsilon = \hbar\omega$ dealt out among the oscillators, so the total energy is $U = q\epsilon$.
A **microstate** is one distinct dealing of the quanta. The microcanonical postulate weights every
microstate equally, so the physics lives entirely in the count. (A real crystal of $N$ atoms
carries $3N$ oscillators, one per spatial direction; the counting below is unchanged by the
substitution $N \to 3N$, and texts keep the smaller $N$ only to lighten the algebra.) The contrast
with the paramagnet above is instructive. Spins count positions; the Einstein solid counts quanta,
the minimal setting in which energy arrives in indivisible lumps. That lumpiness is exactly the
structural assumption every partition function in this track makes, which is why this toy model is
the honest on-ramp rather than a quaint aside.

**Multiplicity by stars and bars.** Draw the $q$ quanta as stars and mark the $N - 1$ boundaries
between oscillators as bars. For $N = 3$, $q = 6$, the string `**|****|` reads: two quanta in
oscillator 1, four in oscillator 2, none in oscillator 3. Every microstate is exactly one
arrangement of $q$ stars and $N - 1$ bars in a row, so counting microstates means choosing which
of the $q + N - 1$ slots carry bars:

$$
\Omega(q, N) = \binom{q + N - 1}{q} = \frac{(q + N - 1)!}{q!\,(N - 1)!}
$$

For $N = 2$, $q = 2$ the formula gives $\binom{3}{2} = 3$, and all three microstates fit on one
line: `**|`, `*|*`, `|**`. The worked example above counts the same combinatorics through the
continuous density of states; keeping everything discrete is what lets the temperature slope be
taken literally at finite size.

**Entropy.** Boltzmann's entropy follows at once,

$$
S(q, N) = k_B \ln \Omega(q, N)
$$

and the third law comes free: at $q = 0$ there is exactly one microstate, every oscillator in its
ground state, so $\Omega = 1$ and $S = 0$.

**Two solids and the meaning of temperature.** Now let two Einstein solids, $N_A$ and $N_B$
oscillators, share $q_\text{tot}$ quanta through a wall that passes energy but not oscillators.
For a split $q_A$, $q_B = q_\text{tot} - q_A$, the total multiplicity is a product:

$$
\Omega_\text{tot}(q_A) = \binom{q_A + N_A - 1}{q_A}\binom{q_B + N_B - 1}{q_B}
$$

**A splittable toy.** Take $N_A = N_B = 2$ and $q_\text{tot} = 4$. A two-oscillator solid has
$\Omega(q) = q + 1$ microstates, so the splits score $\Omega_\text{tot} = 5, 8, 9, 8, 5$ for
$q_A = 0, 1, 2, 3, 4$: the peak already sits at the equal split, and the all-or-nothing edges are
visibly disfavoured with only four quanta in play. Real solids run the same curve with $10^{23}$
quanta, where the peak-to-edge ratio is beyond astronomical.

Taking logs turns the product into a sum, $S_\text{tot} = S_A + S_B$, so the equilibrium split
maximises total entropy, which happens where the two solids' entropy gains per quantum are equal.
That matching condition is exactly the thermal definition

$$
\frac{1}{T} = \frac{\partial S}{\partial U}
$$

so temperature is the entropy slope: quanta drain from the solid with the shallower slope into the
solid with the steeper one until the slopes agree. Equilibrium is not a force balance but a
counting statement, and the winning split carries overwhelmingly more microstates than any rival.
Near the peak the multiplicity is approximately Gaussian in the deviation from the maximum, with a
relative width that scales as $1/\sqrt{N}$: for $N \sim 10^{23}$ the peak is so sharp that
fluctuations are invisible macroscopically, which is why the second law has no exceptions at
kitchen scales. The toy table above is the same statement in miniature: moving one quantum off the
peak costs a factor $9/8$, and at macroscopic $N$ the equivalent cost is a factor of order
$\exp(N)$.

**The Einstein solid's temperature.** With Stirling's approximation,
$S \approx k_B[(q + N)\ln(q + N) - q \ln q - N \ln N]$; differentiating at fixed $N$,

$$
\frac{1}{T} = \frac{k_B}{\epsilon} \ln\!\left(\frac{q + N}{q}\right) = \frac{k_B}{\epsilon} \ln\!\left(1 + \frac{N}{q}\right)
$$

Both limits carry the physics. Hot, $q \gg N$: expanding the logarithm gives
$U = q\epsilon \approx Nk_B T$, so each oscillator carries $k_B T$ on average, its kinetic and
potential halves, and classical equipartition is recovered; a three-dimensional crystal has three
oscillators per atom, so the molar heat capacity tends to the Dulong-Petit value $3R$. Cold,
$q \ll N$: the logarithm is large, $T$ is exponentially small, and the heat capacity collapses
because exciting any oscillator costs a whole quantum. That freeze-out was Einstein's 1907 point:
classical equipartition cannot explain why crystalline heat capacities sink far below Dulong-Petit
at low temperature, while the quantized model can. The Debye model in this track extends the same
counting to collective lattice waves. As a spot check, $q = N$ gives
$T = \epsilon/(k_B \ln 2) \approx 1.44\,\epsilon/k_B$: a solid holding one quantum per oscillator
on average sits near $1.44$ times its quantum temperature.

**From two solids to the Boltzmann distribution.** The probability that solid $A$ holds $q_A$
quanta is proportional to $\Omega_A(q_A)\,\Omega_B(q_\text{tot} - q_A)$: every combined microstate
is equally weighted, so each split is weighted by how many combined microstates realise it. When
$B$ is much larger than $A$, $\ln \Omega_B$ is nearly linear across the narrow range of $q_A$ that
carries the weight, and its first-order expansion contributes a pure exponential:

$$
P(q_A) \propto \Omega_A(q_A)\, e^{-\beta U_A}, \qquad \beta = \frac{1}{k_B T}
$$

with $\beta$ coming from the slope of the large solid's entropy. The Boltzmann distribution is
therefore not an extra postulate: it is the shadow a big reservoir's multiplicity casts onto a
small system, and the Einstein solid is the smallest stage on which that argument is fully honest.

:::note[Quick check]

1. (E) Count the microstates of an Einstein solid with $N = 3$ oscillators and $q = 4$ quanta, and sketch two distinct star-and-bar strings that belong to the count.
2. (E) For the smallest interesting solid, $N = 2$ and $q = 2$, list every microstate and compute the entropy in units of $k_B$.
3. (M) Derive $\Omega(q, N) = \binom{q + N - 1}{q}$ from the stars-and-bars picture, and explain why the bars, not the stars, carry the choice being counted.
4. (M) Two identical Einstein solids share $q_\text{tot} = 100$ quanta. Argue from the product of multiplicities that the equal split carries the most combined microstates, and say what physical state the peak of that product is.
5. (M) Starting from the Stirling form of the entropy, show that $1/T = (k_B/\epsilon)\ln(1 + N/q)$, then compute $T$ for a solid with $q = N$ and $\epsilon/k_B = 1200\,\text{K}$.
6. (H) Take the hot limit $q \gg N$ of the temperature formula, recover the per-oscillator energy, and explain how Dulong-Petit emerges for a real three-dimensional crystal.
7. (H) Explain why the Einstein heat capacity collapses at low temperature while classical equipartition predicts no such drop, and name the historical role this played.
8. (H) Trap: "every microstate is equally probable, so every split of the energy between the two solids must be equally probable too." Dissect the reasoning, and state what actually weights the splits.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 4: the log of a product is a sum; ask where that sum is stationary for
identical solids.

Slot 8: uniform weighting applies to combined microstates; a split is not a
microstate but a bundle of them.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\binom{q+N-1}{q} = \binom{6}{4} = 15$. Two sample strings: `**|*|*` deals two quanta to
oscillator 1, while `*|**|*` gives the middle oscillator the pair; any two distinct strings
confirm the count is a real one.

**2.** Three arrangements exist: both quanta on oscillator 1, one each, both on oscillator 2. So
$\Omega = \binom{3}{2} = 3$ and $S = k_B \ln 3 \approx 1.10\,k_B$, small enough to verify without
any formula.

**3.** A microstate is fixed completely by where the $N - 1$ bars sit among the $q + N - 1$ slots;
the stars then fill the gaps mechanically. Hence the count chooses bar positions,
$\binom{q+N-1}{N-1}$, which equals $\binom{q+N-1}{q}$ by the binomial symmetry.

**4.** With identical solids the product is symmetric about $q_A = 50$, and the log of the
multiplicity is concave in $q$, so the product peaks at the equal split. The peak is the thermal
equilibrium state, and splits away from it carry exponentially fewer combined microstates.

**5.** Differentiating the Stirling entropy at fixed $N$ gives
$\partial S/\partial q = k_B \ln\!\big((q+N)/q\big)$; with $U = q\epsilon$ and $q = N$ the slope
is $k_B \ln 2/\epsilon$, so $T = \epsilon/(k_B \ln 2) \approx 1200/0.693 \approx 1730\,\text{K}$.

**6.** Expanding $\ln(1 + N/q) \approx N/q$ turns the slope into $k_B N/(q\epsilon)$, so
$U = q\epsilon \approx Nk_B T$: one $k_B T$ per oscillator, kinetic plus potential halves
summed. A 3D crystal runs three oscillators per atom, so $C = 3Nk_B$ and per mole $3R$, the
Dulong-Petit value.

**7.** As $T$ falls, $q$ drops exponentially, so nearly every oscillator sits in its ground state
and the first excitation costs a full $\epsilon$; then $U$ barely responds to $T$ and $C \to 0$.
Classical equipartition, blind to quantization, demands $3R$ at every temperature, so Einstein's
1907 curve was among the first quantitative evidence that energy in matter is quantized.

**8.** The weighting is the product $\Omega_A \Omega_B$, not microstate fairness: equal weighting
applies to combined microstates, and splits near slope equality realise vastly more of them. The
trap is stepping from per-microstate uniformity to per-macrostate uniformity; the error is
forgetting that macrostates own wildly unequal numbers of microstates.

</div>
</details>

:::

### 14.7 Worked Example: Ideal Gas in Two Dimensions

**Problem.** Find the microcanonical entropy of an ideal gas confined to a two-dimensional area $A$ with $N$ particles and total energy $E$.

<details>
<summary>Solution</summary>

The phase space volume for $N$ particles in 2D with energy less than $E$ is:

$$
\Sigma(E) = \frac{A^N}{N! h^{2N}} \cdot \frac{(2\pi m E)^N}{\Gamma(N+1)}
$$

The number of states with energy between $E$ and $E + \delta E$ is $\Omega = (\partial\Sigma/\partial E)\,\delta E$:

$$
\Omega = \frac{A^N}{N! h^{2N}} \cdot \frac{(2\pi m)^N E^{N-1}}{(N-1)!}\,\delta E
$$

Using Stirling's approximation:

$$
S = Nk_B\left[\ln\!\left(\frac{A}{N}\right) + \ln\!\left(\frac{2\pi m E}{h^2}\right) + 2\right]
$$

The equation of state is $PA = Nk_B T$ (the 2D analogue of $PV = Nk_B T$), and the internal energy is $E = Nk_B T$.

$\blacksquare$

</details>

### 14.8 Ensemble Equivalence: Fluctuations

In the canonical ensemble, the energy fluctuates around its mean value $\langle E \rangle$. The variance is related to the heat capacity:

$$
\langle (\Delta E)^2 \rangle = k_B T^2 C_V
$$

The relative fluctuation $\sqrt{\langle (\Delta E)^2 \rangle}/\langle E \rangle \sim 1/\sqrt{N}$, vanishing in the thermodynamic limit. This justifies the equivalence of microcanonical and canonical ensembles for macroscopic systems.

### 14.9 Summary of Key Formulas

<div class="table-wrap">

| Quantity | Expression |
| ---------- | ----------- |
| Microcanonical partition function | $\Omega(E, V, N) = \int_{E < \mathcal{H} < E + \delta E} d^{3N}q\,d^{3N}p / (N! h^{3N})$ |
| Boltzmann entropy | $S = k_B \ln \Omega$ |
| Temperature | $1/T = \partial S/\partial E$ |
| Pressure | $P = T\,\partial S/\partial V$ |
| Chemical potential | $\mu = -T\,\partial S/\partial N$ |
| Sackur-Tetrode (ideal gas) | $S = Nk_B[\ln(V/N) + \frac{3}{2}\ln(4\pi m E/(3Nh^2)) + \frac{5}{2}]$ |

</div>

## Intuition

The microcanonical ensemble describes an isolated system with fixed energy, volume, and particle number. The central idea is that all accessible microstates are equally probable, and the number of these microstates determines the entropy through Boltzmann's formula. Temperature emerges as the rate of change of entropy with energy: adding energy to a system with many available microstates raises the entropy slowly, giving a high temperature. The entropy is maximized at equilibrium because that is the macrostate compatible with the most microstates. For an ideal gas, the Sackur-Tetrode equation shows that entropy increases with volume and energy, capturing the logarithmic counting of phase space volumes.

### 14.10 Common Mistakes

**Mistake 1: Confusing entropy with multiplicity**
Entropy $S = k_B \ln \Omega$ is a logarithmic function of the multiplicity $\Omega$. A system with twice the multiplicity does not have twice the entropy; it has $S + k_B \ln 2$. Students often treat entropy and multiplicity as interchangeable, but they differ by a logarithm and a constant. The entropy is what appears in thermodynamic relations, not the multiplicity directly.

**Mistake 2: Assuming microcanonical and canonical ensembles always give the same results**
The ensembles are equivalent only in the thermodynamic limit ($N \to \infty$, $V \to \infty$, $N/V$ fixed). For small systems, the canonical ensemble (which allows energy exchange with a reservoir) can give different predictions than the microcanonical ensemble (fixed energy). The relative energy fluctuation in the canonical ensemble scales as $1/\sqrt{N}$, which is negligible for macroscopic systems but not for small ones.

**Mistake 3: Forgetting the $1/N!$ factor in the classical partition function**
For indistinguishable particles, the phase space volume must be divided by $N!$ to avoid overcounting microstates that differ only by particle labels. Omitting this factor leads to the Gibbs paradox: the entropy of mixing two identical gases would be nonzero, which is physically incorrect. The $1/N!$ factor ensures extensivity of the entropy.

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is that all microstates are equally important; the mistake is forgetting that only the accessible ones at fixed energy contribute.
:::note[Quick check]

1. (E) Define the microcanonical state count $\Omega(E, V, N)$ and the entropy built on it.
2. (E) How is temperature defined inside the microcanonical ensemble?
3. (M) State the ideal-gas entropy's large-$N$ form (Sackur-Tetrode) and the mean energy it implies.
4. (M) State the classical virial theorem's consequence for a power-law potential $U \propto r^n$.
5. (M) What mechanism drives ensemble equivalence in the thermodynamic limit?
6. (M) Derive the Legendre-transform relation between microcanonical entropy and canonical free energy.
7. (H) What does the microcanonical picture give for the third law?
8. (H) For the two-state paramagnet, give the multiplicity, the equation of state, and where $T \to \infty$.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: the microcanonical ensemble is the isolated system's fixed-energy counting; the Boltzmann entropy is the log of that count.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Omega(E, V, N) = \int_{E < \mathcal{H} < E + \delta E} \frac{d^{3N} q\, d^{3N} p}{N!\, h^{3N}}$, and $S = k_B \ln \Omega$. The tempting shortcut is maximising the entropy of one subsystem alone; the error is that equilibrium maximises the total entropy subject to the constraint, so the Lagrange multiplier is where temperature comes from. **2.** Through $1/T = \partial S / \partial E$: temperature is the inverse slope of the entropy versus energy. **3.** $S = N k_B [\ln(V/N) + \tfrac{3}{2} \ln(4 \pi m E / 3 N h^2) + 5/2]$; differentiating gives $E = \tfrac{3}{2} N k_B T$, equipartition recovered. **4.** $\langle K \rangle = \tfrac{n}{2} \langle U \rangle$; for the harmonic oscillator ($n = 2$) the kinetic and potential energies are equal on average. **5.** Canonical energy fluctuations scale as $\Delta E / E \sim 1/\sqrt{N}$: the energy distribution sharpens onto a delta function as $N \to \infty$, so every ensemble agrees. **6.** $F(\beta) = \inf_E [E - \beta^{-1} S(E)]$: the canonical free energy is the Legendre-Fenchel transform of the microcanonical entropy. **7.** Nernst's theorem: as $T \to 0$ the system sits in its ground state(s), so $S \to k_B \ln g_0$, zero for a non-degenerate ground state ($g_0 = 1$). **8.** $\Omega = \binom{N}{N_\uparrow}$ with $E = (2 N_\uparrow - N) \mu B$; the equation of state is $M = N \mu \tanh(\mu B / k_B T)$ (the spin-1/2 Brillouin function). $T \to \infty$ at $M = 0$, where the entropy is maximal and $1/T = 0$.

The trap is defining temperature by a thermometer's response instead
of the entropy slope: the error is that only $1/T = \partial S/\partial E$
extends to paramagnets with negative temperature and to ensembles
that disagree until the thermodynamic limit erases the difference.

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: The canonical ensemble is the fixed-temperature counterpart to the microcanonical ensemble, with equivalent predictions in the thermodynamic limit.
- **[The Laws of Thermodynamics](/2-thermal-physics/the-laws-of-thermodynamics/)**: The microcanonical entropy $S = k_B \ln \Omega$ provides the microscopic foundation for the [second law of thermodynamics](/glossary/).
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: The grand canonical ensemble further extends the framework to systems that exchange both energy and particles with a reservoir.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
