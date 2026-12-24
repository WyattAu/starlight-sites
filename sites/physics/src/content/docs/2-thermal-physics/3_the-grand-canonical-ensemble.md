---

date: 2026-07-23T21:57:32+01:00
title: "The Grand Canonical Ensemble"
tags:
  - Physics
  - University
description: "In many physical situations, a system exchanges both energy and particles with a reservoir. The describes such open systems."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "3_the Grand Canonical Ensemble", "url": "https://physics.wyattau.com/2-thermal-physics/the-grand-canonical-ensemble"}]
}
</script>

**History.** The grand canonical ensemble descends from Gibbs's *Elementary Principles of Statistical Mechanics* (1902), completed the year before his death, in which the ensembles were named and systematised. Gibbs's thermodynamic surface and phase-rule [work](/glossary/) made the chemical potential operational, and his notation survives in every derivation of this section.

**Ponder (attempt the relaxation).** The canonical ensemble fixes particle number N. Attempt to invent the grand canonical relaxation: what Lagrange multiplier relaxes the particle constraint, and what does relaxing it let you compute that the canonical ensemble could not?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The multiplier is the chemical potential mu: maximising [entropy](/glossary/) subject to fixed average rather than fixed exact N trades the delta-constraint for a mu-weighted counting. Relaxing it computes number fluctuations, the compressibility connection, and every open-system problem (adsorption, semiconductors with variable carriers): the grand ensemble is the natural language of anything that exchanges particles with a reservoir.

</div>
</details>

### 3.1 Definition and Motivation

In many physical situations, a system exchanges both energy and particles with a reservoir. The
**grand canonical ensemble** describes such open systems. The macroscopic variables are the chemical
potential $\mu$ The volume $V$ And the temperature $T$.

**Definition.** The **grand partition function** is

$$
\Xi = \sum_{N=0}^{\infty} \sum_{i} e^{-\beta(E_{i}^{(N)} - \mu N)}
$$

Where the outer sum is over all possible particle numbers $N$ and the inner sum is over all states
with $N$ particles.

The probability that the system is in state $i$ with $N$ particles is

$$
P_{i,N} = \frac{e^{-\beta(E_{i}^{(N)} - \mu N)}}{\Xi}
$$

### 3.2 Thermodynamic Relations

**Theorem 3.1.** The grand potential $\Phi_G = -k_BT \ln \Xi$ satisfies

$$
\Phi_G = F - \mu N = -PV
$$

_Proof._ For a classical ideal gas, $\Xi = \sum_{N=0}^{\infty} e^{\beta \mu N} Z_N$ where
$Z_N = z^N/N!$ is the canonical partition function. Therefore:

$$
\Xi = \sum_{N=0}^{\infty} \frac{(z e^{\beta \mu})^N}{N!} = \exp(z e^{\beta \mu})
$$

$$
\Phi_G = -k_BT \ln \Xi = -k_BT \cdot z e^{\beta \mu} = -PV
$$

The last equality follows from the [ideal gas law](/glossary/) $PV = Nk_BT$ with $N = z e^{\beta \mu}$. More
generally, $\Phi_G = -PV$ holds for all systems. $\blacksquare$

**Key relations from $\ln \Xi$:**

$$
\langle N \rangle = \frac{1}{\beta}\frac{\partial \ln \Xi}{\partial \mu}\bigg|_{T,V}, \quad \langle E \rangle = -\frac{\partial \ln \Xi}{\partial \beta}\bigg|_{\mu,V} + \frac{\mu}{\beta}\frac{\partial \ln \Xi}{\partial \mu}\bigg|_{T,V}
$$

$$
S = k_B\left(\ln \Xi + \beta \langle E \rangle - \beta \mu \langle N \rangle\right)
$$

### 3.3 Number Fluctuations

**Theorem 3.2.** The particle number fluctuations in the grand canonical ensemble satisfy

$$
\langle N^2 \rangle - \langle N \rangle^2 = k_BT \left(\frac{\partial \langle N \rangle}{\partial \mu}\right)_{T,V}
$$

_Proof._
$\langle N^2 \rangle - \langle N \rangle^2 = \frac{1}{\beta^2}\frac{\partial^2 \ln \Xi}{\partial \mu^2} = \frac{1}{\beta}\frac{\partial}{\partial \mu}\left(\frac{1}{\beta}\frac{\partial \ln \Xi}{\partial \mu}\right) = \frac{1}{\beta}\frac{\partial \langle N \rangle}{\partial \mu}$.
$\blacksquare$

For an ideal gas, $\langle N \rangle = z e^{\beta \mu}$ So
$\partial \langle N \rangle / \partial \mu = \beta \langle N \rangle$ Giving relative fluctuations:

$$
\frac{\langle N^2 \rangle - \langle N \rangle^2}{\langle N \rangle^2} = \frac{1}{\langle N \rangle}
$$

This is Poisson .../4-statistics-and-probability/2_statistics: fluctuations scale as
$1/\sqrt{N}$ Negligible for macroscopic systems.

### 3.4 Worked Example: Ideal Gas in the Grand Canonical Ensemble

**Problem.** Compute $\Xi$, $\langle N \rangle$ And $\langle E \rangle$ for a classical ideal gas in
the grand canonical ensemble.

<details>
<summary>Solution</summary>

The single-particle partition function is $z = V/\lambda_{\mathrm{th}^3}$ where
$\lambda_{\mathrm{th} = h/\sqrt{2\pi m k_BT}}$. The canonical partition function for $N$
indistinguishable particles is $Z_N = z^N/N!$. The grand partition function:

$$
\Xi = \sum_{N=0}^{\infty} \frac{z^N}{N!} e^{\beta \mu N} = \sum_{N=0}^{\infty} \frac{(ze^{\beta \mu})^N}{N!} = e^{ze^{\beta \mu}}
$$

$$
\ln \Xi = ze^{\beta \mu} = \frac{V}{\lambda_{\mathrm{th}^3} e^{\beta \mu}}
$$

Average particle number:

$$
\langle N \rangle = \frac{1}{\beta}\frac{\partial \ln \Xi}{\partial \mu} = \frac{V}{\lambda_{\mathrm{th}^3} e^{\beta \mu}}
$$

Solving for the chemical potential: $\mu = k_BT \ln(\langle N \rangle \lambda_{\mathrm{th}^3 / V)}$.

Average energy (using
$\langle E \rangle = -\partial \ln \Xi / \partial \beta + \mu \langle N \rangle / (k_BT)$):

$$
\langle E \rangle = \frac{3}{2}\langle N \rangle k_BT
$$

This recovers the equipartition result. $\blacksquare$

</details>

## Common Pitfalls

- **Confusing the grand canonical ensemble with the canonical ensemble:** In the canonical ensemble, $N$ is fixed and $T$ is specified. In the grand canonical ensemble, $\mu$ is specified and $N$ fluctuates. Using the wrong ensemble for a problem (e.g., fixing $N$ when the system exchanges particles with a reservoir) leads to incorrect results.
- **Forgetting that $\Xi$ is a sum over both $N$ and states:** The grand partition function sums over all particle numbers and all microstates for each $N$. It is not a product of single-particle partition functions unless particles are non-interacting.
- **Assuming fluctuations are always negligible:** While relative fluctuations scale as $1/\sqrt{N}$, in small systems (nanoparticles, quantum dots, biological macromolecules) $N$ can be small enough that fluctuations become significant and the canonical and grand canonical ensembles give different predictions.
- **Misapplying $\Phi_G = -PV$:** This relation holds for homogeneous systems in thermodynamic [equilibrium](/glossary/). For non-equilibrium or inhomogeneous systems (e.g., systems with interfaces or external fields), the grand potential includes additional terms.

## Worked Example: Grand Canonical Treatment of Adsorption

**Problem.** A surface has $M$ independent adsorption sites, each of which can be either empty or occupied by at most one gas molecule with energy $-\varepsilon$. Derive the average coverage $\theta = \langle N \rangle / M$ in equilibrium with a gas reservoir at chemical potential $\mu$.

**Solution.** Each site is a two-level system: empty with energy 0, occupied with energy $-\varepsilon$. The single-site grand partition function is:

$$
\xi = 1 + e^{\beta(\mu + \varepsilon)}
$$

Since sites are independent, $\Xi = \xi^M = (1 + e^{\beta(\mu + \varepsilon)})^M$.

$$
\langle N \rangle = \frac{1}{\beta}\frac{\partial \ln \Xi}{\partial \mu} = M \frac{e^{\beta(\mu + \varepsilon)}}{1 + e^{\beta(\mu + \varepsilon)}}
$$

$$
\theta = \frac{\langle N \rangle}{M} = \frac{e^{\beta(\mu + \varepsilon)}}{1 + e^{\beta(\mu + \varepsilon)}} = \frac{1}{1 + e^{-\beta(\mu + \varepsilon)}}
$$

This is the Langmuir adsorption isotherm. Since the gas reservoir is ideal, $\mu = k_BT \ln(P/P_0)$, giving $\theta = KP/(1 + KP)$ where $K = e^{\beta\varepsilon}/P_0$, recovering the standard Langmuir form.

## Worked Example: Fermi-Dirac and Bose-Einstein Statistics

For non-interacting quantum gases, the grand partition function factorises over single-particle states:

$$
\Xi = \prod_i \Xi_i, \quad \Xi_i = \begin{cases} 1 + e^{-\beta(\varepsilon_i - \mu)} & \text{(fermions)} \\ \frac{1}{1 - e^{-\beta(\varepsilon_i - \mu)}} & \text{(bosons)} \end{cases}
$$

The average occupation number follows directly:

$$
\langle n_i \rangle = -\frac{1}{\beta}\frac{\partial \ln \Xi_i}{\partial \varepsilon_i} = \frac{1}{e^{\beta(\varepsilon_i - \mu)} \pm 1}
$$

where $+$ is for fermions (Fermi-Dirac) and $-$ is for bosons (Bose-Einstein). This unified derivation from the grand canonical ensemble illustrates its [power](/glossary/): both quantum statistics emerge from the same formalism, with the only difference being whether each single-particle state can be occupied at most once (fermions) or any number of times (bosons).

## Key Relationships

- **The grand canonical ensemble extends the canonical ensemble** by allowing particle number fluctuations, making it suitable for open systems in contact with both a [heat](/glossary/) reservoir and a particle reservoir.
- **$\Phi_G = -PV$ connects microscopic statistics to macroscopic thermodynamics:** The grand potential directly gives the equation of state, linking the partition function to pressure and volume.
- **Fluctuations scale as $1/\sqrt{N}$:** For macroscopic systems ($ N \sim 10^{23}$), relative particle number fluctuations are negligible ($\sim 10^{-12}$), justifying the use of the canonical ensemble for most practical purposes.
- **The fugacity $z = e^{\beta\mu}$ parameterises particle number:** The grand partition function is a power series in $z$, where each coefficient encodes the thermodynamics of the $N$-particle sector.
- **Ideal gas statistics emerge:** The grand canonical treatment of the ideal gas reproduces the canonical results ($\langle E \rangle = \frac{3}{2}Nk_BT$, $PV = Nk_BT$) without the need to compute $N$-particle partition functions.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Write the grand partition function for a subsystem whose only accessible states are $E = 0$ (vacant) and $E = \varepsilon$, $N = 1$ (occupied), at temperature $T$ and chemical potential $\mu$. Compute the probability the site is occupied when $\beta\mu - \beta\varepsilon = 0$.
2. (E) Derive the mean occupation number $\bar{N} = z\,\partial\Xi/\partial z$ for that same site, and confirm it reproduces the occupancy you just computed.
3. (M) Show that the relative number fluctuation obeys $\frac{\langle(\Delta N)^2\rangle}{\langle N\rangle^2} = \frac{k_B T \kappa_T}{V}$, and evaluate it for one mole of ideal gas at $1\,\text{atm}$.
4. (M) Prove the grand potential's relation $\Xi = -kT\ln\Xi = PV$ for the ideal gas by substituting $\ln\Xi = zV/\lambda^3$, and derive $P = kT z/\lambda^3$.
5. (H) Trap: "The grand ensemble lets $N$ fluctuate, so energy conservation is violated: particles enter and leave carrying their energy, and the first law cannot hold." Diagnose the error, and state which conservation law the ensemble *does* enforce and through which parameter.
6. (M) Show that the Fermi-Dirac and Bose-Einstein occupation numbers emerge as the mean occupancy of a single-particle state in the grand ensemble with the $\pm 1$ from the two statistics' multiplicity counting.
7. (M) An adsorption surface has $N_s$ sites, each binding at most one molecule with binding energy $-\varepsilon_0$. Derive the Langmuir isotherm $\theta = \frac{KP}{1 + KP}$ from the grand ensemble's site occupancy.
8. (H) A quantum gas's fugacity $z = e^{\beta\mu}$ approaches its classical limit $z \ll 1$ exactly when the gas is non-degenerate. Show that $z \ll 1$ is equivalent to $n\lambda^3 \ll 1$, and compute $n\lambda^3$ for helium gas at $300\,\text{K}$, $1\,\text{atm}$.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: track one particle entering: it carries energy in *with* it, and
the reservoir's ledger absorbs the bookkeeping. What quantity is
conserved *across* the exchange, and which Lagrange multiplier enforces
it?

Slot 8: write $n = z/\lambda^3$ from the ideal-gas grand potential, then
read the degeneracy parameter off the product.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Xi = 1 + ze^{-\beta\varepsilon}$ with the fugacity $z =
e^{\beta\mu}$. Occupied probability $P = \frac{ze^{-\beta\varepsilon}}
{1 + ze^{-\beta\varepsilon}}$; at $\beta\mu - \beta\varepsilon = 0$ the
numerator is $1$, so $P = 1/2$: a coin flip, which is the claim's whole
content (the site is half-bound when the binding energy equals the
chemical potential).

**2.** $\bar{N} = z\,\partial\Xi/\partial z = \frac{ze^{-\beta\varepsilon}}
{1 + ze^{-\beta\varepsilon}}$: the same $0.5$ at $\beta(\mu - \varepsilon)
= 0$. Verification: it is the Fermi-Dirac-like occupancy with the sign
convention of a bound state, and it saturates at $1$ as $z \to \infty$,
never exceeding one site's capacity.

**3.** From $\langle(\Delta N)^2\rangle = kT\,\partial\langle N\rangle/
\partial\mu = \langle N\rangle^2 k_B T\kappa_T/V$: for one mole at
$1\,\text{atm}$, $\kappa_T \approx 1/V_m P$ with $V_m = 24.5\,\text{L}$,
so $\frac{\langle(\Delta N)^2\rangle}{\langle N\rangle^2} = \frac{k_B
T}{P V_m} = \frac{1}{N_A} \approx 1.7\times10^{-24}$: relative
fluctuations of one part in $10^{12}$ per particle, invisible in
bulk but decisive for single-molecule experiments.

**4.** $\ln\Xi = \sum_{N=0}^\infty \frac{(zV/\lambda^3)^N}{N!} =
zV/\lambda^3$ (the ideal-gas states are independent), so $\Xi =
-kT\ln\Xi = -kT zV/\lambda^3 = -PV$, giving $P = kT z/\lambda^3$: the
grand potential is the equation of state, and the fugacity is the
pressure written in de Broglie units.

**5.** The mistake is treating exchange as a violation: particle
exchange *is* energy-conserving. Each
particle entering carries its energy $E$ plus its $\mu N$ bookkeeping,
and the reservoir absorbs the difference; the ensemble's constrained
maximum fixes $\langle E \rangle - \mu\langle N\rangle$, which is the
first law's ledger with $-\mu N$ as the chemical work term. The law
actually enforced is energy conservation with the chemical potential as
the exchange price (L4's $\mu$ from the same ledger); what fluctuates
is the population, not the accounts.

**6.** One single-particle state $E$ in the grand ensemble has
$\Xi_\text{state} = 1 \pm ze^{-\beta E}$ (the sign depending on whether
the statistics allow at most one occupant, for fermions, or any number,
for bosons). Mean occupancy: $\bar{N} = \frac{1}{e^{\beta(E-\mu)}
\mp 1}$: minus for fermions (exclusion), plus for bosons (clumping).
The whole quantum statistics of M4 drops out of the ensemble's
multiplicity signs.

**7.** A site is vacant ($E = 0$, $N = 0$) or bound ($E = -\varepsilon_0$,
$N = 1$), and the gas reservoir fixes $\mu$; the bound fraction $\theta
= \frac{ze^{\beta\varepsilon_0}}{1 + ze^{\beta\varepsilon_0}}$. With the
gas's fugacity $z = P/P_0(T)$ absorbed into one constant: $\theta =
\frac{KP}{1 + KP}$, the Langmuir isotherm, where $K$ carries the
binding energy. Its limits are the physics: $\theta \to 1$ as $P \to
\infty$ (sites saturate) and $\theta \to 0$ as $P \to 0$ (sites empty),
with no intermediate plateau unless there are two site species.

**8.** From $P = kTz/\lambda^3$ and $P = nkT$: $z = n\lambda^3$, so the
fugacity *is* the degeneracy parameter $n\lambda^3$. For helium at
$300\,\text{K}$, $1\,\text{atm}$: $\lambda = h/\sqrt{2\pi mkT} \approx
7.3\times10^{-11}\,\text{m}$, so $n\lambda^3 = 2.5\times10^{25} \times
(7.3\times10^{-11})^3 \approx 9.7\times10^{-6} \ll 1$: helium at room
conditions is deeply non-degenerate, classical counting is exact, and
quantum degeneracy waits for either cold (higher $\lambda$) or dense
(larger $n$).

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: The canonical ensemble fixes particle number and derives thermodynamics from the partition function $Z$.
- **[Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)**: The Sommerfeld expansion describes how Fermi-Dirac statistics modify the ideal gas at low temperatures.
- **[Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)**: Bose-Einstein condensation arises from Bose statistics in the grand canonical ensemble when $\mu$ approaches the ground state energy.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Applications

- **Adsorption and surface science:** The grand canonical ensemble describes gas molecules adsorbing on a surface, where the number of adsorbed particles fluctuates as the system exchanges molecules with the gas phase.
- **Semiconductor physics:** Carrier concentrations in semiconductors are calculated using grand canonical methods, where electrons and holes are exchanged with reservoirs at fixed chemical potential.
- **Nuclear physics:** The statistical model of nuclear reactions uses the grand canonical ensemble to describe particle production in high-energy collisions, where the number of produced pions, kaons, etc. fluctuates.
- **Chemical equilibrium:** Reactions in solution are described in the grand canonical ensemble, where the chemical potentials of reactants and products are fixed by the reservoir.
- **Monte Carlo simulations:** Grand canonical Monte Carlo (GCMC) simulations insert and delete particles to sample the grand canonical distribution, used extensively in studies of porous materials and fluid adsorption.

## Intuition

The grand canonical ensemble is the most flexible statistical framework because it allows both energy and particle number to fluctuate. The chemical potential acts like a price for adding particles: if it is low, particles flow in; if high, they flow out. The fugacity is the exponential of this price, weighting different particle numbers. For quantum gases, the grand partition function logically produces Fermi-Dirac and Bose-Einstein statistics from the same formalism, with the only difference being whether states can be occupied once or many times.

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
