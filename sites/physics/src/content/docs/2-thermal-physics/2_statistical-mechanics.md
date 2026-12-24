---

date: 2026-07-23T21:57:32+01:00
title: "Statistical Mechanics"
tags:
  - Physics
  - University
description: "A is a complete specification of the state of a system (positions and momenta of all particles)."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "2_statistical Mechanics", "url": "https://physics.wyattau.com/2-thermal-physics/statistical-mechanics"}]
}
</script>

**History.** Ludwig Boltzmann's 1877 identification S = k log W (the equation carved on his Vienna tombstone) built [entropy](/glossary/) from counting, against a decade of opposition from Ernst Mach's school and Ostwald's energetics. Josiah Willard Gibbs systematised the ensembles in 1902, and Albert Einstein's 1902-1903 fluctuation papers independently recovered much of the same ground, sharpening the case that atoms are real.

**Ponder (attempt the derivation).** Attempt to derive the Boltzmann distribution with Stage M2's Lagrange-multiplier technique: maximise the entropy of a system split into subsystems sharing a total energy, and identify the exponential's parameter. What does the multiplier turn out to be?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Maximise the log-counting subject to fixed total energy: the Lagrange multiplier of the energy constraint emerges as the temperature's inverse, beta = 1/(kT). The exponential form e^{-beta E} is forced: only an exponential turns additivity of energy into multiplicativity of probabilities, and the multiplier calibrates the scale. The mathematics course's constrained-optimisation machinery (Stage M's Lagrange method, Stage I's probability) is the entire toolkit.

</div>
</details>

### 2.1 Microstates and Macrostates

A **microstate** is a complete specification of the state of a system (positions and momenta of all
particles). A **macrostate** is specified by macroscopic variables (energy, volume, particle
number).

The **fundamental postulate of statistical mechanics** states that for an isolated system in
[equilibrium](/glossary/), every accessible microstate is equally probable.

**Definition.** The **multiplicity** $\Omega(E, V, N)$ is the number of microstates consistent with
the macrostate $(E, V, N)$. The **statistical entropy** is

$$
S = k_B \ln \Omega
$$

**Proposition 2.1.** This definition of entropy agrees with the thermodynamic entropy:
$\Delta S = k_B \ln(\Omega_f / \Omega_i)$.

### 2.2 The Boltzmann Distribution

**Theorem 2.1 (Canonical Ensemble).** For a system in thermal equilibrium with a [heat](/glossary/) bath at
temperature $T$ The probability of the system being in microstate $i$ with energy $E_i$ is

$$
P_i = \frac{1}{Z} e^{-E_i / (k_B T)}
$$

Where the **partition function** is

$$
Z = \sum_{i} e^{-E_i / (k_B T)}
$$

_Proof._ Consider the combined system (system + reservoir) with total energy $E_{\mathrm{tot}}$. The
probability of the system being in state $i$ is proportional to the number of reservoir microstates
compatible with it, which is $\Omega_R(E_{\mathrm{tot} - E_i)}$. Using $S_R = k_B \ln \Omega_R$:

$$
P_i \propto \Omega_R(E_{\mathrm{tot} - E_i) = \exp\left(\frac{S_R(E_{\mathrm{tot} - E_i)}{k_B}\right)}}
$$

Expanding $S_R$ around $E_{\mathrm{tot}}$:
$S_R(E_{\mathrm{tot} - E_i) \approx S_R(E_{\mathrm{tot}) - E_i \left(\frac{\partial S_R}{\partial E}\right) = S_R(E_{\mathrm{tot}) - \frac{E_i}{T}}}}$

Since $(\partial S_R / \partial E) = 1/T$. Therefore $P_i \propto e^{-E_i / (k_BT)}$ And normalising
gives the result. $\blacksquare$

### 2.3 Thermodynamic Quantities from the Partition Function

**Theorem 2.2.** The partition function determines all thermodynamic quantities:

$$
\langle E \rangle = -\frac{\partial \ln Z}{\partial \beta}, \quad F = -k_B T \ln Z, \quad S = \frac{\langle E \rangle - F}{T}
$$

Where $\beta = 1/(k_BT)$.

_Proof._
$\langle E \rangle = \sum_i E_i P_i = \frac{1}{Z}\sum_i E_i e^{-\beta E_i} = -\frac{1}{Z}\frac{\partial Z}{\partial \beta} = -\frac{\partial \ln Z}{\partial \beta}$.

$F = -k_BT \ln Z$ follows from $F = U - TS = \langle E \rangle - TS$ and the identification
$Z = e^{-\beta F}$. $\blacksquare$

### 2.4 Ideal Gas

**Theorem 2.3 (Partition Function of an Ideal Gas).** For $N$ indistinguishable particles in a 3D
box of volume $V$:

$$
Z_N = \frac{1}{N!}\left(\frac{V}{\lambda_{\mathrm{th}^3}\right)^N, \quad \lambda_{\mathrm{th} = \frac{h}{\sqrt{2\pi m k_B T}}}}
$$

Where $\lambda_{\mathrm{th}}$ is the **thermal [de Broglie wavelength](/glossary/)**.

_Proof._ The single-particle energy levels in a 3D box of side $L$ ($V = L^3$) are:

$$
\varepsilon_{n_x, n_y, n_z} = \frac{h^2}{8mL^2}(n_x^2 + n_y^2 + n_z^2)
$$

The single-particle partition function is:

$$
z = \sum_{n_x, n_y, n_z = 0}^{\infty} e^{-\beta h^2(n_x^2 + n_y^2 + n_z^2)/(8mL^2)} \approx \left(\int_0^{\infty} e^{-\beta h^2 n^2/(8mL^2)} dn\right)^3 = \left(\frac{L}{h}\sqrt{\frac{2\pi m}{\beta}}\right)^3 = \frac{V}{\lambda_{\mathrm{th}^3}}
$$

For $N$ indistinguishable particles (correct Boltzmann counting): $Z_N = z^N / N!$. $\blacksquare$

**Corollary 2.4.** From $Z_N$ We recover the [ideal gas law](/glossary/):

$$
F = -k_BT \ln Z_N = -k_BT\left[N\ln\left(\frac{V}{\lambda_{\mathrm{th}^3}\right) - \ln N!\right]}
$$

$$
P = -\left(\frac{\partial F}{\partial V}\right)_T = \frac{Nk_BT}{V}
$$

Giving $PV = Nk_BT$.

### 2.5 The Equipartition Theorem

**Theorem 2.5 (Equipartition).** For a classical system in thermal equilibrium, each quadratic
degree of freedom in the Hamiltonian contributes $\frac{1}{2}k_BT$ to the average energy.

_Proof._ Consider a single degree of freedom with Hamiltonian $H = ap^2$ (or $bq^2$). The average
energy is:

$$
\langle ap^2 \rangle = \frac{\int_{-\infty}^{\infty} ap^2 e^{-\beta ap^2}\, dp}{\int_{-\infty}^{\infty} e^{-\beta ap^2}\, dp} = -\frac{\partial}{\partial \beta}\ln\left(\int_{-\infty}^{\infty} e^{-\beta ap^2}\, dp\right) = -\frac{\partial}{\partial \beta}\ln\left(\sqrt{\frac{\pi}{a\beta}}\right) = \frac{1}{2\beta} = \frac{k_BT}{2}
$$

The same calculation for $bq^2$ gives another $k_BT/2$. $\blacksquare$

**Application.** A monatomic ideal gas has 3 translational degrees of freedom:
$U = \frac{3}{2}Nk_BT$ and $C_V = \frac{3}{2}Nk_B$. A diatomic gas also has 2 rotational degrees of
freedom: $U = \frac{5}{2}Nk_BT$ and $C_V = \frac{5}{2}Nk_B$ (at temperatures where vibration is
frozen out).

### 2.6 Quantum Statistical Distributions

**Fermi--Dirac Statistics** (for fermions, particles with half-integer spin):

$$
\langle n_i \rangle = \frac{1}{e^{(E_i - \mu)/(k_BT)} + 1}
$$

Where $\mu$ is the **chemical potential**.

**Bose--Einstein Statistics** (for bosons, particles with integer spin):

$$
\langle n_i \rangle = \frac{1}{e^{(E_i - \mu)/(k_BT)} - 1}
$$

**Maxwell--Boltzmann Statistics** (classical limit, $\mu$ very negative):

$$
\langle n_i \rangle = e^{-(E_i - \mu)/(k_BT)}
$$

The classical limit applies when the thermal de Broglie wavelength is much smaller than the
inter-particle spacing: $\lambda_{\mathrm{th}^3 \ll V/N}$.

### 2.7 The Fermi Gas

**Definition.** The **Fermi energy** $\varepsilon_F$ is the chemical potential at $T = 0$:

$$
\varepsilon_F = \frac{\hbar^2}{2m}\left(3\pi^2 n\right)^{2/3}
$$

Where $n = N/V$ is the particle number density.

**Proposition 2.6.** At $T = 0$ All states with $E \leq \varepsilon_F$ are occupied and all states
with $E > \varepsilon_F$ are empty. The ground-state energy of a 3D Fermi gas is:

$$
U_0 = \frac{3}{5}N\varepsilon_F
$$

_Proof._ $U_0 = \int_0^{\varepsilon_F} E \cdot g(E)\, dE$ where
$g(E) = \frac{V}{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2}\sqrt{E}$ is the density of states.
Evaluating:
$U_0 = \frac{V}{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2} \cdot \frac{2}{5}\varepsilon_F^{5/2} = \frac{3}{5}N\varepsilon_F$.
$\blacksquare$

### 2.8 Blackbody Radiation

**Planck's Law** gives the spectral energy density of blackbody radiation:

$$
u(\nu, T) = \frac{8\pi h \nu^3}{c^3} \cdot \frac{1}{e^{h\nu/(k_BT)} - 1}
$$

**Stefan--Boltzmann Law:** The total radiated [power](/glossary/) per unit area:

$$
j = \sigma T^4, \quad \sigma = \frac{\pi^2 k_B^4}{60 \hbar^3 c^2}
$$

**Wien's [Displacement](/glossary/) Law:** The peak frequency satisfies $\nu_{\mathrm{max} / T = \mathrm{const}}$.

### 2.9 Worked Examples

**Problem.** Calculate the Fermi energy and Fermi temperature for copper. Given: electron density
$n \approx 8.5 \times 10^{28}\,\mathrm{m}^{-3}$, $m_e = 9.109 \times 10^{-31}$ kg.

<details>
<summary>Solution</summary>

$$
\varepsilon_F = \frac{\hbar^2}{2m_e}(3\pi^2 n)^{2/3}
$$

$$
= \frac{(1.055 \times 10^{-34})^2}{2 \times 9.109 \times 10^{-31}} \times (3\pi^2 \times 8.5 \times 10^{28})^{2/3}
$$

$(3\pi^2 \times 8.5 \times 10^{28})^{1/3} = (2.52 \times 10^{30})^{1/3} \approx 1.36 \times 10^{10}$

$(3\pi^2 n)^{2/3} = (1.36 \times 10^{10})^2 = 1.85 \times 10^{20}$

$\varepsilon_F = \frac{1.113 \times 10^{-68}}{1.822 \times 10^{-30}} \times 1.85 \times 10^{20} \approx 1.13 \times 10^{-18}\,\mathrm{J} \approx 7.0\,\mathrm{eV}$

$T_F = \varepsilon_F / k_B = 1.13 \times 10^{-18} / 1.381 \times 10^{-23} \approx 81800\,\mathrm{K}$

The Fermi temperature is much larger than room temperature, confirming that copper electrons are in
the degenerate regime. $\blacksquare$

</details>

<details>
<summary>Worked Example: Entropy of Mixing</summary>

_Solution._ Two ideal gases of $N$ particles each, initially separated by a partition, are allowed
to mix. Calculate the entropy change.

Before mixing: the total entropy is
$2 \times Nk_B\left[\ln\left(\frac{V}{N\lambda^3}\right) + \frac{5}{2}\right]$ (for a monatomic
gas).

After mixing: each gas occupies volume $2V$ So the total entropy is:

$$
S_f = 2 \times Nk_B\left[\ln\left(\frac{2V}{N\lambda^3}\right) + \frac{5}{2}\right]
$$

$$
\Delta S_{\mathrm{mix} = S_f - S_i = 2Nk_B\ln\left(\frac{2V}{N\lambda^3}\right) - 2Nk_B\ln\left(\frac{V}{N\lambda^3}\right) = 2Nk_B\ln 2}
$$

For 1 mole of each gas: $\Delta S_{\mathrm{mix} = 2R\ln 2 \approx 11.5\,\mathrm{J}/K}$.

**Gibbs paradox.** If the two gases are identical, the entropy of mixing is zero (no physical
change). The resolution is that identical particles are indistinguishable, and the correct counting
already accounts for this via the $1/N!$ factor in the partition function. $\blacksquare$

</details>

## Intuition

Statistical mechanics bridges the microscopic world of individual atoms to the macroscopic world we touch and feel. Think of it as the universe's census: you cannot track every molecule in a gas, but you can count how many microscopic arrangements produce the same temperature and pressure. The partition function is like a grand accounting ledger that tallies every possible microstate, weighted by its probability. The Boltzmann distribution tells us that nature is lazy about energy: low-energy states are much more probable than high-energy ones, but at higher temperatures, the system can afford to explore more states. The equipartition theorem is like splitting energy equally among all available ways to store it. Entropy measures how many microscopic configurations are consistent with what you observe, and it always increases because there are overwhelmingly more ways to be disordered than ordered.

### 2.10 Common Pitfalls

- **The classical limit does not always apply.** When $\lambda_{\mathrm{th}^3 \gtrsim V/N}$ Quantum
  .../4-statistics-and-probability/2_statistics (Fermi-Dirac or Bose-Einstein) must be used. This is
  critical for electrons in metals and for helium-4 at low temperatures.
- **The Boltzmann distribution applies to systems in contact with a heat bath, not isolated
  systems.** For isolated systems, use the microcanonical ensemble (all accessible microstates
  equally probable).
- **The partition function must account for indistinguishability.** The $1/N!$ factor in $Z_N$ is
  essential for obtaining the correct entropy (otherwise the entropy is not extensive and the Gibbs
  paradox arises).

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "2_statistical Mechanics", "url": "https://physics.wyattau.com/2-thermal-physics/statistical-mechanics"}]
}
</script>

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) A subsystem with two states ($E = 0$ and $E = \varepsilon$) sits in a bath at temperature $T$ with $\beta\varepsilon = 1$. Compute the partition function, the excited-state probability, and the mean energy.
2. (E) A diatomic molecule at room temperature has three translational and two rotational quadratic degrees of freedom, with its vibrational mode spacing near $0.3\,\text{eV}$. Compute $C_V$ and explain why vibration contributes nothing.
3. (M) Derive the most probable speed $v_\text{mp}$ from the Maxwell-Boltzmann speed distribution, and compute it for nitrogen at $300\,\text{K}$; compare with the sound speed $350\,\text{m/s}$.
4. (M) From the monatomic ideal gas partition function, derive the mean energy and recover the ideal gas law, naming the derivative that produces the pressure.
5. (H) Trap: "As $T \to 0$, every factor $e^{-E/kT}$ in the Fermi-Dirac distribution diverges or vanishes, so the gas's occupation probabilities vanish and the gas disappears." Diagnose the limit that was taken wrong, and state the true $T \to 0$ distribution.
6. (M) For a boson mode at energy $E$ just above the chemical potential, compute the mean occupancy when $E - \mu = 0.01\,kT$, and state what such occupancies build toward at fixed temperature.
7. (M) Show that the Fermi-Dirac and Bose-Einstein distributions agree whenever $E - \mu \gg kT$, and state why the regime is called non-degenerate.
8. (H) A paramagnet's spins form a two-level system with splitting $\varepsilon$. Derive its heat capacity from the partition function, locate the Schottky peak, and compute the peak temperature for $\varepsilon/k_B = 10\,\text{K}$.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: a distribution must stay normalised while you take the limit;
the chemical potential is the parameter that enforces it.

Slot 8: differentiate $\ln Z$ twice with respect to $\beta$; the peak
sits where $\beta\varepsilon \approx 2.4$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $Z = 1 + e^{-1} \approx 1.368$; excited probability $e^{-1}/1.368
\approx 0.269$; mean energy $\langle E\rangle = 0.269\,\varepsilon$.
Verification: the limits are clean, $Z \to 1$ and $\langle E\rangle \to 0$
as $T \to 0$, and $Z \to 2$, $\langle E\rangle \to \varepsilon/2$ as $T \to
\infty$, the flat two-level entropy limit.

**2.** $C_V = \tfrac{5}{2}R \approx 20.8\,\text{J/(mol K)}$: three
translational plus two rotational quadratic degrees each carry
$\tfrac{1}{2}RT$ per mole. The vibrational mode is frozen because its
spacing ($0.1$-$0.5\,\text{eV}$) dwarfs $kT$ ($0.026\,\text{eV}$): the
Boltzmann factor for one quantum is $e^{-10}$ or smaller, so the mode's
partition contribution is its ground-state term only. This is K1's
cutoff in a chemistry costume.

**3.** Maximise $f(v) = v^2 e^{-mv^2/2kT}$: setting $2/v - mv/kT = 0$
gives $v_\text{mp} = \sqrt{2kT/m}$. For nitrogen ($m = 4.65\times10^{-26}
\,\text{kg}$): $v_\text{mp} = \sqrt{2 \times 1.38\times10^{-23} \times
300/4.65\times10^{-26}} \approx 422\,\text{m/s}$, outpacing sound's
$350\,\text{m/s}$ because the wave is a pattern in the swarm, and its
speed is set by stiffness over [inertia](/glossary/), not by the swarm's favourite
speed.

**4.** $Z_N = \frac{1}{N!}\left(\frac{V}{\lambda^3}\right)^N$ with the
thermal wavelength $\lambda = h/\sqrt{2\pi mkT}$: then $\ln Z = N\ln V +
\text{const}$, so $P = kT\,\partial \ln Z/\partial V = NkT/V$ (the ideal
gas law from counting), and $U = kT^2\,\partial\ln Z/\partial T =
\tfrac{3}{2}NkT$ (M3's generator recovering F3's kinetic identity).

**5.** The wrong path takes the naive limit of one exponential while
ignoring the normalisation: $\mu$ moves with $T$ precisely so that the
total occupation stays $N$. The true limit: $P(E) \to 1$ for $E < E_F$
and $P(E) \to 0$ for $E > E_F$, the step function of the filled Fermi
sea (M4's degenerate gas). Nothing vanishes; the *shape* of the
distribution changes from sigmoid to step, which is why J2's degenerate
electron gas carries heat capacity only in its surface layer.

**6.** $\bar{N} = 1/(e^{0.01} - 1) \approx 99.5$: a hundred quanta sit in
that one mode at a hundredth-kelvin separation of levels. As $E - \mu
\to 0$ the occupancy diverges, and at fixed particle number the chemical
potential pins itself to the mode's edge: macroscopic occupation of a
single state, which is Bose-Einstein condensation (the 1995 rubidium
condensate had millions of atoms in one wavefunction).

**7.** In the non-degenerate limit $e^{(E-\mu)/kT} \gg 1$, both
distributions reduce to $e^{-\beta(E-\mu)}$: the $+1$ and $-1$ are
negligible against the exponential. The regime's name tracks the
occupancy per state: when $\bar{N} \ll 1$ per state, no two particles
compete for the same state, quantum statistics' signature vanishes,
and Maxwell-Boltzmann counting is exact.

**8.** $Z = 1 + e^{-\beta\varepsilon}$ (ground state at zero, excited at
$\varepsilon$): $\langle E\rangle =
\varepsilon/(e^{\beta\varepsilon} + 1)$, and
$C = Nk_B(\beta\varepsilon)^2\frac{e^{\beta\varepsilon}}{(1 +
e^{\beta\varepsilon})^2}$. The Schottky peak sits at
$\beta\varepsilon \approx 2.4$ (E2's threshold in K3's units), so for
$\varepsilon/k_B = 10\,\text{K}$ the peak is at $T \approx 4.2\,\text{K}$
with $C_\text{max} \approx 0.44\,Nk_B$: the anomaly's position measures
the splitting, which is how paramagnetic salt thermometers read
millikelvin temperatures.

</div>
</details>

:::

## Cross-References

- **[The Laws of Thermodynamics](/2-thermal-physics/the-laws-of-thermodynamics/)**: Statistical mechanics provides the microscopic foundation for the thermodynamic laws through the partition function and entropy.
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: The grand canonical ensemble extends the canonical formalism to systems that exchange particles with a reservoir.
- **[The Ising Model](/2-thermal-physics/the-ising-model/)**: The Ising model is a foundational statistical mechanics model for studying phase transitions and magnetic ordering.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
