---

date: 2026-07-23T21:57:32+01:00
title: Classical Limit and the Maxwell-Boltzmann Distribution
tags:
  - Physics
  - University
description: "In the classical (dilute) limit, both Fermi-Dirac and Bose-Einstein distributions reduce to the Maxwell-Boltzmann distribution. The condition for the"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "7_classical Limit And The Maxwell Boltzmann Distribution", "url": "https://physics.wyattau.com/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution"}]
}
</script>

**History.** The Gibbs paradox (Josiah Willard Gibbs, 1875) argued against counting identical particles as distinguishable from 1875: mixing two identical gases would double the [entropy](/glossary/) under that counting. The paradox waited seventy years for quantum indistinguishability to explain the fix: Gibbs's factor 1/N! is the classical shadow of quantum statistics, and the classical limit derived in this section is only honest when that factor is included.

**Ponder (attempt the criterion).** Attempt to invent the criterion separating the quantum regime from the classical one, using the thermal [de Broglie wavelength](/glossary/): when two identical particles' wave packets overlap, what happens to the distinguishable counting that the classical limit assumes?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The wave packets overlap when the interparticle spacing falls below the thermal de Broglie wavelength: the particles' quantum identities blur, and the distinguishable counting fails. The criterion: n lambda^3 much less than 1 makes wave-packet overlap rare, so the classical limit holds. At room temperature and density, ordinary gases sit far from the overlap regime; at low temperature or high density, the quantum statistics take over.

</div>
</details>

### 7.1 Derivation from Quantum Statistics

In the classical (dilute) limit, both Fermi-Dirac and Bose-Einstein distributions reduce to the
Maxwell-Boltzmann distribution. The condition for the classical limit is

$$
e^{\beta(\varepsilon - \mu)} \gg 1
$$

For all relevant energies. This is equivalent to $n\lambda_{\mathrm{th}^3 \ll 1}$ (the thermal de
Broglie wavelength is much smaller than the inter-particle spacing).

**Theorem 7.1.** In the classical limit:

$$
f_{\mathrm{FD}(\varepsilon) \approx f_{\mathrm{BE}(\varepsilon) \approx f_{\mathrm{MB}(\varepsilon) = e^{-\beta(\varepsilon - \mu)}}}}
$$

_Proof._ When $e^{\beta(\varepsilon - \mu)} \gg 1$ The $+1$ or $-1$ in the denominator is negligible:

$$
\frac{1}{e^{\beta(\varepsilon - \mu)} \pm 1} \approx \frac{1}{e^{\beta(\varepsilon - \mu)}} = e^{-\beta(\varepsilon - \mu)}
$$

$\blacksquare$

### 7.2 Maxwell-Boltzmann Speed Distribution

For a classical ideal gas, the probability distribution of molecular speeds is

$$
f(v)\,dv = 4\pi\left(\frac{m}{2\pi k_BT}\right)^{3/2} v^2 e^{-mv^2/(2k_BT)}\,dv
$$

**Characteristic speeds:**

- Most probable: $v_p = \sqrt{2k_BT/m}$
- Mean: $\langle v \rangle = \sqrt{8k_BT/(\pi m)}$
- RMS: $v_{\mathrm{rms} = \sqrt{3k_BT/m}}$

The ordering is $v_p < \langle v \rangle < v_{\mathrm{rms}}$.

### 7.3 The Classical Partition Function

For a system of $N$ indistinguishable non-interacting particles, the canonical partition function factorises:

$$
Z_N = \frac{1}{N!} Z_1^N
$$

where $Z_1$ is the single-particle partition function. For a classical ideal gas in three dimensions:

$$
Z_1 = V \left(\frac{2\pi m k_B T}{h^2}\right)^{3/2} = \frac{V}{\lambda_{\mathrm{th}}^3}
$$

with thermal de Broglie wavelength $\lambda_{\mathrm{th}} = h/\sqrt{2\pi m k_B T}$.

The Helmholtz free energy is $F = -k_B T \ln Z_N$, from which all thermodynamic quantities follow:

$$
P = -\frac{\partial F}{\partial V} = \frac{N k_B T}{V}
$$

$$
S = -\frac{\partial F}{\partial T} = Nk_B\left[\ln\!\left(\frac{V}{N\lambda_{\mathrm{th}}^3}\right) + \frac{5}{2}\right]
$$

**Ponder (attempt the failure that started a revolution).** Equipartition assigns kT/2 to every quadratic degree of freedom. Apply it to the electromagnetic field's modes in a cavity: each mode is a quadratic degree of freedom, and there are infinitely many. Attempt to compute the total energy, and name the catastrophe and the year its resolution was published.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The Rayleigh-Jeans law integrates the kT/2 per mode over infinitely many modes and diverges: the ultraviolet catastrophe. Planck's 1900 resolution introduced the quantum e = h nu per mode, cutting off the high-frequency modes, and the failure of classical equipartition was the first crack in classical physics that quantum mechanics answered. The catastrophe is the opening chapter of Stage K's quantum foundations.

</div>
</details>

### 7.4 Equipartition Theorem

**Theorem 7.2 (Equipartition).** For a classical system in thermal [equilibrium](/glossary/) at temperature $T$, each quadratic degree of freedom in the Hamiltonian contributes $\frac{1}{2}k_B T$ to the mean energy.

For a monatomic ideal gas with 3 translational degrees of freedom: $\langle E \rangle = \frac{3}{2}Nk_B T$. For a diatomic gas with additional rotational degrees of freedom (at sufficiently high $T$): $\langle E \rangle = \frac{5}{2}Nk_B T$.

The equipartition theorem fails at low temperatures when quantum effects freeze out degrees of freedom (the equipartition theorem is a classical result valid only in the high-temperature limit).

### 7.5 Derivation from Maximum Entropy

The Maxwell-Boltzmann distribution can be derived by maximising the Boltzmann entropy $S = -k_B \sum_i p_i \ln p_i$ subject to constraints $\sum_i p_i = 1$ and $\sum_i p_i \varepsilon_i = \langle E \rangle$:

$$
\delta\left[-k_B \sum_i p_i \ln p_i - \alpha\left(\sum_i p_i - 1\right) - \beta\left(\sum_i p_i \varepsilon_i - \langle E \rangle\right)\right] = 0
$$

This yields $p_i = e^{-\alpha - 1} e^{-\beta \varepsilon_i}$, and normalisation gives:

$$
p_i = \frac{e^{-\beta\varepsilon_i}}{\sum_j e^{-\beta\varepsilon_j}} = \frac{e^{-\beta\varepsilon_i}}{Z_1}
$$

With $\beta = 1/(k_B T)$, this is the Maxwell-Boltzmann distribution for discrete energy states.

### 7.6 Worked Example: Barometric Formula

**Problem.** Find the density of an ideal gas at height $z$ in a uniform gravitational field, assuming constant temperature $T$. This is the barometric formula.

<details>
<summary>Solution</summary>

The gravitational [potential energy](/glossary/) of a molecule at height $z$ is $mgz$. In equilibrium, the number density follows the Maxwell-Boltzmann distribution:

$$
n(z) = n_0 \exp\!\left(-\frac{mgz}{k_B T}\right)
$$

where $n_0$ is the density at $z = 0$. The pressure is $P(z) = n(z) k_B T = P_0 e^{-mgz/(k_B T)}$.

The scale height $H = k_B T/(mg)$ characterises the exponential decay. For Earth's atmosphere at $T = 288$ K: $H \approx 8.5$ km.

$\blacksquare$

</details>

### 7.7 Worked Example: Effusion

**Problem.** A gas of molecular mass $m$ at temperature $T$ effuses through a small hole. Find the
distribution of speeds of the effusing molecules and the mean [kinetic energy](/glossary/) per effusing molecule.

<details>
<summary>Solution</summary>

The effusion rate for molecules with speed between $v$ and $v + dv$ is proportional to
$v \cdot f(v)\,dv$ (faster molecules hit the hole more frequently). The effusion distribution is:

$$
f_{\mathrm{eff}(v)\,dv \propto v \cdot v^2 e^{-mv^2/(2k_BT)}\,dv = v^3 e^{-mv^2/(2k_BT)}\,dv}
$$

Normalising:

$$
f_{\mathrm{eff}(v) = \frac{1}{2(k_BT/m)^2}\,v^3\,e^{-mv^2/(2k_BT)}}
$$

The mean kinetic energy:

$$
\langle \varepsilon \rangle_{\mathrm{eff} = \frac{1}{2}m\langle v^2 \rangle_{\mathrm{eff} = \frac{1}{2}m \cdot \frac{\int_0^\infty v^5 e^{-mv^2/(2k_BT)}\,dv}{\int_0^\infty v^3 e^{-mv^2/(2k_BT)}\,dv}}}
$$

Using $\int_0^\infty v^n e^{-av^2}\,dv = \frac{1}{2a^{(n+1)/2}}\Gamma\!\left(\frac{n+1}{2}\right)$:

$$
\langle v^2 \rangle_{\mathrm{eff} = \frac{\Gamma(3)/(2a^3)}{\Gamma(2)/(2a^2)} = \frac{2}{a} = \frac{4k_BT}{m}}
$$

$$
\langle \varepsilon \rangle_{\mathrm{eff} = 2k_BT}
$$

This is $4/3$ times the bulk average $\frac{3}{2}k_BT$ --- effusing molecules are "hotter" because
faster molecules escape preferentially. $\blacksquare$

</details>

### 7.8 Worked Example: Mean Free Path

**Problem.** Estimate the mean free path of nitrogen molecules in air at STP ($T = 273$ K, $P = 1$ atm). The molecular diameter of N$_2$ is approximately $0.37$ nm.

<details>
<summary>Solution</summary>

The mean free path $\lambda$ is the average distance a molecule travels between collisions:

$$
\lambda = \frac{1}{\sqrt{2}\,\pi d^2 n}
$$

where $n$ is the number density and $d$ is the molecular diameter. From the [ideal gas law](/glossary/):

$$
n = \frac{P}{k_B T} = \frac{1.013 \times 10^5}{1.381 \times 10^{-23} \times 273} \approx 2.69 \times 10^{25}\ \text{m}^{-3}
$$

$$
\lambda = \frac{1}{\sqrt{2}\,\pi (3.7 \times 10^{-10})^2 \times 2.69 \times 10^{25}} \approx 6.8 \times 10^{-8}\ \text{m} \approx 68\ \text{nm}
$$

This is about 200 times the molecular diameter, confirming the diluteness of the gas and the validity of the classical limit.

$\blacksquare$

</details>

### 7.9 Limitations of the Classical Limit

The Maxwell-Boltzmann distribution fails when quantum effects become significant:

- **Degenerate Fermi gases** (high density, low temperature): Fermi-Dirac statistics must be used; the Pauli exclusion principle prevents multiple occupancy of quantum states.
- **Bose-Einstein condensation** occurs when $n\lambda_{\mathrm{th}}^3 \gtrsim 2.612$; the classical approximation breaks down as bosons accumulate in the ground state.
- **Equipartition failure** at low temperatures: rotational and vibrational degrees of freedom freeze out when $k_B T \ll \hbar\omega$, violating the classical prediction.

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "7_classical Limit And The Maxwell Boltzmann Distribution", "url": "https://physics.wyattau.com/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution"}]
}
</script>

### 7.10 Common Mistakes

**Mistake 1: Confusing temperature with average kinetic energy**
Temperature is a macroscopic thermodynamic variable defined through $1/T = \partial S/\partial E$, while average kinetic energy is $\langle \varepsilon \rangle = \frac{3}{2}k_B T$ for a monatomic ideal gas. Temperature is defined for any system in thermal equilibrium, not just ideal gases. For systems with internal degrees of freedom (rotations, vibrations), the relationship between temperature and kinetic energy is different.

**Mistake 2: Assuming the Maxwell-Boltzmann distribution applies to all gases**
The Maxwell-Boltzmann distribution is the classical limit valid only when $n\lambda_{\text{th}}^3 \ll 1$. At high densities or low temperatures, quantum statistics (Fermi-Dirac or Bose-Einstein) must be used. Electrons in metals, atoms in a Bose-Einstein condensate, and neutrons in a neutron star all require quantum statistics.

**Mistake 3: Misapplying the equipartition theorem**
The equipartition theorem assigns $\frac{1}{2}k_B T$ per quadratic degree of freedom, but it fails at low temperatures when quantum effects freeze out degrees of freedom. For example, the vibrational mode of a diatomic molecule at room temperature may not contribute $\frac{1}{2}k_B T$ if $\hbar\omega \gg k_B T$. Always check whether the classical limit applies before using equipartition.

## Intuition

The Maxwell-Boltzmann distribution is what quantum statistics looks like when particles are far apart and quantum effects are negligible. At high temperatures or low densities, the thermal de Broglie wavelength shrinks below the inter-particle spacing, and the distinction between bosons and fermions vanishes. The speed distribution reflects a tug-of-war between energy and entropy: the Boltzmann factor suppresses high energies, while the density of states favours them. The most probable speed is lower than the mean, which is lower than the RMS, because the distribution is asymmetric with a tail toward higher speeds.

:::note[Quick check]

1. (M) Decide when the Fermi-Dirac and Bose-Einstein distributions reduce to Maxwell-Boltzmann, and state the criterion in terms of the degeneracy parameter.
2. (E) Sketch the Maxwell-Boltzmann speed distribution's shape and compute its most probable speed for nitrogen at $300\,\text{K}$.
3. (M) Write the classical $N$-particle partition function and explain what goes wrong without the factor $1/N!$ (the Gibbs paradox).
4. (E) Compute the mean energy of a 3D point particle from equipartition's per-quadratic-degree assignment.
5. (H) Show that the Maxwell-Boltzmann distribution maximises the Shannon entropy subject to fixed mean energy and particle number.
6. (M) Derive the barometric formula's shape from hydrostatic balance.
7. (M) Compute the effusion flux through a small hole and its scaling with pressure and temperature.
8. (M) Derive the mean free path from a collision cylinder, and explain the origin of its $\sqrt{2}$ factor.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: maximise with two Lagrange multipliers, one per constraint
(mean energy and particle number); the exponential family is the
unique solution.

Slot 8: the colliding particle sweeps a cylinder whose radius is
twice the molecular radius, because both discs move; the $\sqrt{2}$
is relative motion.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** When the thermal occupation is small, equivalently the degeneracy parameter $n \lambda^3 \ll 1$ with $\lambda$ the thermal de Broglie wavelength: wave-packet overlap is rare, the $\pm 1$ in the quantum denominators is negligible, and both distributions collapse to the Maxwell-Boltzmann form. **2.** $f(v) \propto v^2 \exp(-m v^2 / 2 k_B T)$: the Gaussian in [momentum](/glossary/) times the $v^2$ volume-of-shell factor; the most probable speed is $v_p = \sqrt{2 k_B T / m}$. **3.** $Z_N = z^N / N!$ with $z$ the one-particle partition function. The $1/N!$ counts identical particles as indistinguishable, which makes $Z_N$ and the entropy extensive; without it, mixing two identical gases would double the entropy (the Gibbs paradox). **4.** Each quadratic degree of freedom carries $k_B T / 2$ of mean energy; a free 3D particle has three translational degrees, so $\langle E \rangle = 3 k_B T / 2$. **5.** Maximising the Shannon entropy subject to fixed mean energy yields the exponential Boltzmann weight $\exp(-\beta E)$: the least-biased distribution consistent with a temperature constraint. **6.** Hydrostatic balance $dP/dz = -m g n$ with $P = n k_B T$ gives $n(z) = n_0 \exp(-m g z / k_B T)$: exponential decay with the scale height $k_B T / m g$. **7.** The flux through a hole small compared with the mean free path is $n \langle v \rangle / 4$ with $\langle v \rangle = \sqrt{8 k_B T / \pi m}$, so the rate scales as $P / \sqrt{m T}$: lighter particles escape faster at fixed temperature (Graham's law). **8.** $\lambda = 1 / (\sqrt{2}\, n \sigma)$ with $\sigma$ the collision cross-section; the $\sqrt{2}$ comes from the relative speed of two moving molecules, which exceeds a molecule's own speed by that factor on average.

</div>
</details>

:::

## Cross-References

- **[Quantum Statistics in Detail](/2-thermal-physics/quantum-statistics-in-detail/)**: The Maxwell-Boltzmann distribution is the high-temperature limit of the Fermi-Dirac and Bose-Einstein distributions derived in this chapter.
- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: The partition function approach to statistical mechanics reduces to the classical result when the thermal wavelength is small.
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: The classical limit simplifies the grand partition function to recover the Maxwell-Boltzmann ideal gas.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
- [Fluctuation-Dissipation Theorem](/2-thermal-physics/fluctuation-dissipation-theorem/)
