---

date: 2026-07-23T21:57:32+01:00
title: "Quantum Statistics in Detail"
tags:
  - Physics
  - University
description: "Quantum Statistics in Detail: comprehensive educational content notes with precise definitions, worked examples, common pitfalls, and practice"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "15_quantum Statistics In Detail", "url": "https://physics.wyattau.com/2-thermal-physics/quantum-statistics-in-detail"}]
}
</script>

**History.** The two quantum distributions arrived within two years of each other. Satyendra Nath Bose sent his [photon](/glossary/)-counting derivation to Albert Einstein in 1924; Einstein translated it himself, extended it to massive particles, and predicted the condensation now bearing both names. Enrico Fermi and Paul Dirac independently wrote down the fermion distribution in 1926, after Wolfgang Pauli's 1925 exclusion principle. Arnold Sommerfeld applied the Fermi gas to metals in 1928 and resolved a puzzle the classical Drude model had carried since 1900: why conduction electrons, apparently thousands of degrees hot, contribute almost nothing to the [heat](/glossary/) capacity.

**Ponder (attempt the counting).** The classical Maxwell-Boltzmann counting assumes distinguishable particles and unrestricted state occupation. Attempt to construct the two quantum corrections from the counting alone: what changes when a state holds at most one particle, and what changes when any number is allowed but the particles are indistinguishable?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

One particle per state: the grand-canonical counting yields $\langle n \rangle = 1/(e^{\beta(\epsilon - \mu)} + 1)$, where the $+1$ is the exclusion cap in the denominator. Indistinguishable bosons: the counting yields $\langle n \rangle = 1/(e^{\beta(\epsilon - \mu)} - 1)$, where the $-1$ enhances occupation: bosons bunch. The single sign in the denominator is the whole of statistics; every macroscopic consequence (degeneracy pressure, condensation) flows from it.

</div>
</details>

### 15.1 Fermi--Dirac and Bose--Einstein Distributions

For non-interacting quantum particles:

$$
\langle n_i \rangle = \frac{1}{e^{\beta(\epsilon_i - \mu)} \pm 1}
$$

Where $+$ is for fermions (Fermi--Dirac) and $-$ for bosons (Bose--Einstein).

**Fermions** (half-integer spin): Pauli exclusion limits $\langle n_i \rangle \leq 1$.

**Bosons** (integer spin): No restriction on occupation number; $\langle n_i \rangle$ can diverge
when $\epsilon_i = \mu$.

### 15.2 The Fermi Gas

For a 3D gas of $N$ non-interacting fermions in volume $V$:

$$
N = \sum_{\mathbf{k}} \frac{1}{e^{\beta(\hbar^2 k^2/2m - \mu)} + 1} \xrightarrow{\text{continuum} \frac{V}{(2\pi)^3}\int d^3k\, f(\epsilon_k)}
$$

The **Fermi energy** at $T = 0$:

$$
\epsilon_F = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3}
$$

Where $n = N/V$ is the number density. The **Fermi temperature** is $T_F = \epsilon_F/k_B$.

At low temperature ($T \ll T_F$), the Sommerfeld expansion gives:

$$
E = \frac{3}{5}N\epsilon_F\left[1 + \frac{5\pi^2}{12}\left(\frac{T}{T_F}\right)^2 + \cdots\right]
$$

$$
C_V = Nk_B\frac{\pi^2}{2}\frac{T}{T_F} + \cdots
$$

The linear specific heat is a hallmark of degenerate Fermi systems.

**Ponder (attempt the contrast).** Both gases live at low temperature, yet the Fermi gas keeps a finite energy floor while the Bose gas collapses into its ground state. Attempt to explain both behaviours from the distributions alone: why can fermions never condense, and why must bosons?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Fermions: Pauli exclusion stacks the particles up the [momentum](/glossary/) ladder, and even at $T = 0$ the gas carries energy $\tfrac{3}{5} N \epsilon_F$. Degeneracy pressure is pure statistics, no interaction required. Bosons: no ceiling exists, and below $T_c$ the excited states can absorb only a bounded number (the thermal cloud saturates when $n \lambda^3$ reaches order one), so the surplus has nowhere to go but the ground state: a macroscopic fraction, $N_0/N = 1 - (T/T_c)^{3/2}$. Exclusion versus bunching: one cap, one attractor.

</div>
</details>

### 15.3 The Bose Gas and Bose--Einstein Condensation

For bosons, the chemical potential must satisfy $\mu \leq \epsilon_0$ (ground state energy). When
$\mu \to \epsilon_0$ A macroscopic fraction of particles condenses into the ground state.

The **critical temperature** for BEC in 3D:

$$
T_c = \frac{2\pi\hbar^2}{mk_B}\left(\frac{n}{\zeta(3/2)}\right)^{2/3}
$$

Where $\zeta(3/2) \approx 2.612$.

Below $T_c$ The condensate fraction is:

$$
\frac{N_0}{N} = 1 - \left(\frac{T}{T_c}\right)^{3/2}
$$

<details>
<summary>Worked Example 15.1: Fermi Energy of Copper</summary>

Copper has one conduction electron per atom, atomic mass $63.5$ g/mol, density $8.96$ g/cm$^3$.

$$
n = \frac{8.96 \times 10^3 \text{ kg/m}^3}{63.5 \times 10^{-3} \text{ kg/mol} \times N_A = 1.41 \times 10^{29} \text{ m}^{-3} \times 6.022 \times 10^{23} = 8.49 \times 10^{28} \text{ m}^{-3}}
$$

$$
\epsilon_F = \frac{\hbar^2}{2m_e}(3\pi^2 \times 8.49 \times 10^{28})^{2/3}
$$

$$
= \frac{(1.055 \times 10^{-34})^2}{2 \times 9.109 \times 10^{-31}} \times (2.52 \times 10^{30})^{2/3}
$$

$$
= \frac{1.113 \times 10^{-68}}{1.822 \times 10^{-30}} \times 1.846 \times 10^{20}
$$

$$
= 6.11 \times 10^{-39} \times 1.846 \times 10^{20} = 1.13 \times 10^{-18} \text{ J}
$$

$$
T_F = \frac{1.13 \times 10^{-18}}{1.38 \times 10^{-23}} \approx 81\,900 \text{ K}
$$

This is enormously higher than room temperature, confirming that conduction electrons in metals form
a highly degenerate Fermi gas.

</details>

<details>
<summary>Worked Example 15.2: BEC in a Trap</summary>

For $N = 10^6$ rubidium-87 atoms in a harmonic trap with frequency $\bar{\omega}/(2\pi) = 100$ Hz:

In a harmonic trap, the density of states is
$g(\epsilon) = \epsilon^2/(2\hbar^3\bar{\omega}^3)$ Giving:

$$
T_c = \frac{\hbar\bar{\omega}}{k_B}\left(\frac{6N}{\pi^2\zeta(3)}\right)^{1/3}
$$

$$
= \frac{1.055 \times 10^{-34} \times 2\pi \times 100}{1.38 \times 10^{-23}}\left(\frac{6 \times 10^6}{\pi^2 \times 1.202}\right)^{1/3}
$$

$$
= \frac{6.63 \times 10^{-32}}{1.38 \times 10^{-23}} \times (5.07 \times 10^5)^{1/3}
$$

$$
= 4.81 \times 10^{-9} \times 79.7 \approx 383 \text{ nK}
$$

This is consistent with the 1995 Cornell--Wieman BEC experiment.

</details>

### Key Relationships

<div class="table-wrap">

| Concept | Relation | Significance |
| --------- | ---------- | -------------- |
| Distribution function | $\langle n_i \rangle = (e^{\beta(\epsilon_i-\mu)} \pm 1)^{-1}$ | Unified form for FD/BE |
| Fermi energy | $\epsilon_F = \hbar^2(3\pi^2 n)^{2/3}/(2m)$ | Sets scale for degenerate fermions |
| BEC critical temperature | $T_c = 2\pi\hbar^2 n^{2/3}/(mk_B \zeta(3/2)^{2/3})$ | Phase transition temperature |
| Sommerfeld expansion | $C_V \propto T/T_F$ | Linear specific heat at low $T$ |
| Condensate fraction | $N_0/N = 1 - (T/T_c)^{3/2}$ | Order parameter for BEC |

</div>

## Intuition

Quantum statistics is the story of two fundamentally different types of matter. Fermions, governed by the Pauli exclusion principle, refuse to share quantum states, creating a Fermi sea that fills up like a stadium seating chart. Bosons, by contrast, are social particles that pile into the same state, leading to Bose-Einstein condensation when cooled. At high temperatures both distributions merge into the classical Maxwell-Boltzmann form because quantum identity becomes irrelevant when particles are far apart. The Fermi energy sets the scale of electron behaviour in metals, while the BEC critical temperature marks the onset of macroscopic quantum coherence.

## Common Pitfalls

1. **Confusing FD and BE limits:** At high temperature ($T \gg T_F$ or $T \gg T_c$), both distributions reduce to the Maxwell--Boltzmann distribution. The quantum statistical corrections vanish when the interparticle spacing is much larger than the thermal [de Broglie wavelength](/glossary/).

2. **Chemical potential for bosons:** For bosons, $\mu$ must always be less than the ground state energy. Setting $\mu > \epsilon_0$ gives negative occupation numbers, which is unphysical. At $T_c$, $\mu \to 0$ (for a free gas with $\epsilon_0 = 0$).

3. **Continuum approximation validity:** The $g(\epsilon) \propto \sqrt{\epsilon}$ density of states assumes a large volume. For small systems (nanoparticles, quantum dots), the discrete level structure becomes important and the integral approximation fails.

4. **BEC requires dimensionality:** In 1D and 2D, Bose--Einstein condensation does not occur in a uniform gas (Hohenberg's theorem). Trapping potentials can, however, create quasi-condensates in lower dimensions.

### Applications

- **Metals and degenerate fermions:** The electron specific heat $C_V = \gamma T$ in metals directly reflects the Fermi degeneracy. The Sommerfeld parameter $\gamma$ measures the density of states at the Fermi level.
- **Ultracold atoms:** BEC in dilute atomic gases (Rb, Na, Li) enables studies of superfluidity, quantised vortices, and matter-wave interferometry.
- **Neutron stars:** Degenerate neutron Fermi pressure supports neutron stars against gravitational collapse, with $\epsilon_F \sim 50$ MeV.
- **White dwarfs:** Electron degeneracy pressure balances gravity, with the Chandrasekhar mass limit arising from relativistic Fermi gas physics.

### Connections to Other Topics

- **Particle physics:** Neutrinos in the early universe follow FD statistics. The neutrino background temperature ($T_\nu \approx 1.95$ K) is slightly lower than the CMB due to $e^+e^-$ annihilation heating the photon bath.
- **Condensed matter:** Heavy fermion materials have effective masses $m^* \gg m_e$, producing Fermi temperatures $T_F \sim 10$--$100$ K where quantum degeneracy meets accessible laboratory conditions.
- **Cosmology:** The Bose--Einstein condensate has been proposed as a dark matter candidate (fuzzy dark matter), with a de Broglie wavelength of kiloparsec scales smoothing small-scale structure.
- **Quantum information:** Degenerate Fermi gases in optical lattices simulate the Hubbard model, with the Pauli exclusion principle enforcing the no-double-occupancy constraint at half-filling.

### Summary Table: Comparison of Quantum and Classical Gases

<div class="table-wrap">

| Property | Maxwell--Boltzmann | Fermi--Dirac | Bose--Einstein |
| ---------- | ------------------- | ------------- | ---------------- |
| Particles | Distinguishable | Indistinguishable fermions | Indistinguishable bosons |
| Occupation | $\langle n_i \rangle = e^{-(\epsilon_i-\mu)/k_BT}$ | $\langle n_i \rangle \leq 1$ | $\langle n_i \rangle$ unrestricted |
| Low-$T$ behaviour | All in ground state | Fermi sea | BEC |
| $C_V$ at low $T$ | $\frac{3}{2}Nk_B$ | $\propto T$ | $\propto T^{3/2}$ |
| Validity condition | $n\lambda_{\text{th}}^3 \ll 1$ | $n\lambda_{\text{th}}^3 \gtrsim 1$ | $n\lambda_{\text{th}}^3 \gtrsim 2.612$ |
| Symmetry of wavefunction | No constraint | Antisymmetric | Symmetric |

</div>

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Compute the mean occupancy of a single-particle state whose energy sits $0.1\,kT$ above the chemical potential: once for fermions, once for bosons. Compare the two numbers and state what one sign change bought.
2. (E) For copper ($n = 8.5\times10^{28}\,\text{m}^{-3}$), compute the Fermi energy in electron-volts and the Fermi [velocity](/glossary/). Verify the Fermi velocity against a rough number: $E_F = \tfrac{1}{2}m_ev_F^2$.
3. (M) Show that the chemical potential must *fall* with temperature: require the Fermi-Dirac integral to keep the particle number fixed as the distribution smears, and compute the shift for copper at room temperature.
4. (M) Derive the Bose-Einstein condensation temperature $T_c = \frac{3.3\,\hbar^2 n^{2/3}}{m k_B}$ by asking when the excited states saturate, and compute $T_c$ for rubidium-87 at $n = 1\times10^{20}\,\text{m}^{-3}$.
5. (H) Trap: "Below $T_c$ the ground-state occupancy becomes infinite, so the excited states are empty." Diagnose the error, compute the excited fraction at $T = T_c/2$, and state what the ground state actually absorbs.
6. (M) Compute the zero-temperature pressure of copper's degenerate electron gas, $P = \tfrac{2}{5}n E_F$, in gigapascals, and decide why the metal does not explode.
7. (M) Verify the non-degenerate crossover: evaluate both distribution functions at $E - \mu = 5\,kT$ and state the physical regime where the coincidence is exact.
8. (H) Derive the mass-radius scaling $R \propto M^{-1/3}$ for a nonrelativistic white dwarf by balancing electron degeneracy pressure against gravity, and decide whether adding mass shrinks or swells the star. (After Chandrasekhar's argument.)

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: the occupancy formula $N_0/N = 1 - (T/T_c)^{3/2}$ speaks about
the *ground state's share*; ask what the excited states hold at
$T_c/2$, and whether that number is zero.

Slot 8: write degeneracy pressure as $P \propto n^{5/3}$ (from $E_F
\propto n^{2/3}$), gravity as $P_\text{grav} \propto M^2/R^4$, and set
$n \propto M/R^3$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Fermions: $\bar{N} = 1/(e^{0.1} + 1) \approx 0.48$; bosons:
$\bar{N} = 1/(e^{0.1} - 1) \approx 9.5$. The one sign change buys a
twentyfold occupancy gap: bosons pile into a near-threshold state,
fermions half-cap it, and the difference is the entire statistics
story of M4.

**2.** $E_F = \frac{\hbar^2}{2m_e}(3\pi^2 n)^{2/3} \approx 1.13\times
10^{-18}\,\text{J} \approx 7.0\,\text{eV}$; $v_F = \sqrt{2E_F/m_e}
\approx 1.6\times10^6\,\text{m/s}$. Verification: $v_F$ is under one
per cent of light speed, so the nonrelativistic formula is
self-consistent.

**3.** As $T$ rises, states just *below* $E_F$ deplete and states just
above fill; the integral's net would grow unless $\mu$ drops to
compensate: $\mu \approx E_F\big[1 - \frac{\pi^2}{12}(T/T_F)^2\big]$.
For copper: $\frac{\pi^2}{12}(300/81000)^2 \approx 8.5\times10^{-10}$,
so $\mu - E_F \approx -7\times10^{-9}\,\text{eV}$, a nanoelectronvolt:
the fall is real and utterly invisible.

**4.** At $\mu \to 0$ the excited capacity saturates:
$N_\text{ex} = \frac{V}{\lambda^3}\zeta(3/2)$ with the thermal
wavelength $\lambda = h/\sqrt{2\pi m k_B T}$, so $N_\text{ex} \propto
T^{3/2}$. Setting $N_\text{ex} = N$ gives
$T_c = \frac{3.3\,\hbar^2 n^{2/3}}{m k_B}$; for rubidium-87
($m = 1.44\times10^{-25}\,\text{kg}$) at $10^{20}\,\text{m}^{-3}$:
$T_c \approx 4\times10^{-7}\,\text{K}$, a few hundred nanokelvin, the
regime the 1995 experiments reached with evaporation cooling.

**5.** The error: reading the ground-state *share* as the excited
states' *emptiness*. Below $T_c$ the excited states hold their full
thermal capacity, $N_\text{ex}/N = (T/T_c)^{3/2}$ (so at $T_c/2$ they
hold $\approx 35\%$ of the atoms); the condensate absorbs only the
atoms *beyond* that ceiling. The wrong path misreads a share of one
population as the death of another.

**6.** $P = \tfrac{2}{5}nE_F = \tfrac{2}{5}(8.5\times10^{28})(1.13
\times10^{-18}) \approx 3.8\times10^{10}\,\text{Pa} = 38\,\text{GPa}$:
hundreds of thousands of atmospheres of pure Pauli pressure at zero
temperature. The metal does not explode because the Coulomb attraction
to the ion lattice balances it exactly in [equilibrium](/glossary/): the electrons'
degeneracy and their binding to the ions are two sides of one
self-consistent bookkeeping.

**7.** At $E - \mu = 5kT$: fermions give $1/(e^{5} + 1) \approx
0.0067$; bosons give $1/(e^{5} - 1) \approx 0.0068$. Indistinguishable
to three decimal places, because the exponential dwarfs the $\pm 1$.
The exact coincidence holds when the occupancy per state is much less
than one, which is why the solar core's protons and electrons (and the
atmosphere's nitrogen) all obey Maxwell-Boltzmann despite being
fermions and composites.

**8.** Degeneracy pressure: $E_F \propto n^{2/3} \propto (M/R^3)^{2/3}$,
so $P \propto nE_F \propto M^{5/3}/R^5$. Gravity:
$P_\text{grav} \sim GM^2/R^4$. Balance: $R \propto M^{-1/3}$: adding
mass *shrinks* the star, the white dwarf's inverted law, and the
reason the sequence ends: at the Chandrasekhar mass the electrons go
relativistic, $P$ grows slower than gravity demands, and collapse
continues to the neutron stage. (After Chandrasekhar's argument,
Nobel 1983.)

</div>
</details>

:::

## Cross-References

- **[Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)**: The Maxwell-Boltzmann distribution emerges as the high-temperature limit of both quantum distributions derived here.
- **[Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)**: BEC is the macroscopic occupation of the ground state predicted by Bose-Einstein statistics at low temperatures.
- **[Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)**: The Fermi-Dirac distribution is applied to electrons in metals, giving the linear specific heat and Fermi surface.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
