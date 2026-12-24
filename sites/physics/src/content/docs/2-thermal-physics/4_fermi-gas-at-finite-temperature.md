---

date: 2026-07-23T21:57:32+01:00
title: Fermi Gas at Finite Temperature
tags:
  - Physics
  - University
description: "Study notes for Fermi Gas at Finite Temperature with worked examples, practice problems, and key concepts for exam preparation."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "4_fermi Gas At Finite Temperature", "url": "https://physics.wyattau.com/2-thermal-physics/fermi-gas-at-finite-temperature"}]
}
</script>

**History.** Arnold Sommerfeld's 1927 expansion applied the year-old Fermi-Dirac distribution to metals and resolved a puzzle that had defeated classical theory: the electron gas seemed to carry no [heat](/glossary/) capacity at all. Classical statistics predicted electrons should contribute a full 3R/2 per mole of metal, observed was percent-level, and Sommerfeld's expansion explained the discrepancy as the Pauli principle's freeze on all but a thin shell of electrons near the Fermi surface.

**Ponder (attempt the dissection).** Classical equipartition predicts each copper conduction electron carries (3/2) kT of [kinetic energy](/glossary/), adding roughly 3R/2 per mole of heat capacity at room temperature. Observation: the electronic contribution is about one hundredth of that. Attempt the dissection using the Fermi distribution's shape: which electrons can absorb thermal energy of order kT, and what fraction of the gas is that?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Only electrons within kT of the Fermi surface have empty states reachable by a thermal kick: the rest are locked below by filled states (the Pauli principle). That shell is a fraction of order kT/E_F of the gas, and E_F for copper is about 7 eV against kT of 0.026 eV at room temperature: the active fraction is about one part in three hundred. Multiplying the classical prediction by that fraction reproduces the observation: the Pauli principle freezes the sea and leaves the surface thermally alive.

</div>
</details>

### 4.1 Sommerfeld Expansion

At finite temperature, the Fermi-Dirac distribution "smears out" the step function at
$\varepsilon_F$. The Sommerfeld expansion provides an asymptotic series for integrals of the form

$$
I = \int_0^\infty \frac{f(\varepsilon)}{e^{\beta(\varepsilon - \mu)} + 1}\, d\varepsilon
$$

When $k_BT \ll \varepsilon_F$ (the degenerate limit).

**Theorem 4.1 (Sommerfeld Expansion).** To leading order in $T/T_F$:

$$
I = \int_0^\mu f(\varepsilon)\, d\varepsilon + \frac{\pi^2}{6}(k_BT)^2 f"(\mu) + \mathcal{O}(T^4)
$$

_Proof (sketch)._ Write $f(\varepsilon) = f(\mu) + f'(\mu)(\varepsilon - \mu) + \cdots$ and use the
exact results:

$$
\int_0^\infty \frac{d\varepsilon}{e^{\beta(\varepsilon - \mu)} + 1} = \mu + \mathcal{O}(T^4)
$$

$$
\int_0^\infty \frac{(\varepsilon - \mu)\, d\varepsilon}{e^{\beta(\varepsilon - \mu)} + 1} = \frac{\pi^2}{6}(k_BT)^2
$$

$$
\int_0^\infty \frac{(\varepsilon - \mu)^2\, d\varepsilon}{e^{\beta(\varepsilon - \mu)} + 1} = \mathcal{O}(T^4)
$$

Combining these with the Taylor expansion of $f(\varepsilon)$ gives the result. The key integral
identities follow from the substitution $x = \beta(\varepsilon - \mu)$ and the fact that the
integrand is an odd function of $x$ to leading order. $\blacksquare$

### 4.2 Chemical Potential at Finite Temperature

Applying the Sommerfeld expansion to the number equation
$N = \int_0^\infty g(\varepsilon) f_{\mathrm{FD}(\varepsilon)\, d\varepsilon}$ with
$g(\varepsilon) = C\sqrt{\varepsilon}$:

$$
N = \frac{2}{3}C\mu^{3/2} + \frac{\pi^2}{6}(k_BT)^2 \cdot \frac{C}{2\sqrt{\mu}} + \mathcal{O}(T^4)
$$

At $T = 0$: $N = \frac{2}{3}C\varepsilon_F^{3/2}$. Expanding $\mu = \varepsilon_F + \delta\mu$ and
keeping terms to $\mathcal{O}(T^2)$:

$$
\mu(T) \approx \varepsilon_F\left[1 - \frac{\pi^2}{12}\left(\frac{k_BT}{\varepsilon_F}\right)^2\right]
$$

The chemical potential decreases slightly with temperature.

### 4.3 Heat Capacity of the Electron Gas

Applying the Sommerfeld expansion to the energy:

$$
U = \int_0^\infty \varepsilon\, g(\varepsilon)\, f_{\mathrm{FD}(\varepsilon)\, d\varepsilon = \frac{2}{5}C\mu^{5/2} + \frac{\pi^2}{6}(k_BT)^2 \cdot \frac{3}{2}C\mu^{1/2} + \cdots}
$$

Substituting $\mu \approx \varepsilon_F$:

$$
U \approx \frac{3}{5}N\varepsilon_F\left[1 + \frac{5\pi^2}{12}\left(\frac{k_BT}{\varepsilon_F}\right)^2\right]
$$

$$
C_V = \frac{\partial U}{\partial T} = Nk_B \cdot \frac{\pi^2}{2}\frac{k_BT}{\varepsilon_F} = Nk_B \cdot \frac{\pi^2}{2}\frac{T}{T_F}
$$

**Physical insight.** At room temperature ($T \approx 300$ K), $T/T_F \approx 0.006$ for copper, so
$C_V \approx 0.03 Nk_B$ Which is negligible compared to the lattice contribution $\approx 3Nk_B$.
This explains why the Dulong-Petit law works for metals despite the presence of conduction
electrons.

### 4.4 Worked Example: Electronic Heat Capacity of Copper

**Problem.** Calculate the electronic contribution to $C_V$ for copper at $T = 300$ K. Compare with
the lattice contribution. Given: $\varepsilon_F = 7.0$ eV, Debye temperature $\Theta_D = 343$ K.

<details>
<summary>Solution</summary>

Electronic contribution:

$$
C_V^{\mathrm{el} = Nk_B \cdot \frac{\pi^2}{2}\frac{T}{T_F} = Nk_B \cdot \frac{\pi^2}{2}\frac{300}{81000} \approx 0.018\, Nk_B}
$$

Lattice contribution (from the Debye model at $T \gg \Theta_D$):

$$
C_V^{\mathrm{lat} \approx 3Nk_B}
$$

The ratio is:

$$
\frac{C_V^{\mathrm{el}}{C_V^{\mathrm{lat}} \approx \frac{0.018}{3} \approx 0.006}}
$$

The electronic heat capacity is only about $0.6\%$ of the lattice contribution at room temperature.
At very low temperatures ($T \ll \Theta_D$), the lattice contribution falls as $T^3$ while the
electronic contribution falls as $T$ So the electronic term eventually dominates below a few kelvin.

$\blacksquare$

</details>

### 4.5 Key Relationships

<div class="table-wrap">

| Concept              | Relation                                                              | Physical Meaning                                          |
| -------------------- | --------------------------------------------------------------------- | --------------------------------------------------------- |
| Sommerfeld expansion | $I = \int_0^\mu f\,d\varepsilon + \frac{\pi^2}{6}(k_BT)^2 f''(\mu)$  | Low-temperature correction to $T=0$ integrals             |
| Chemical potential   | $\mu(T) \approx \varepsilon_F\left[1 - \frac{\pi^2}{12}(T/T_F)^2\right]$ | $\mu$ decreases quadratically with $T$                    |
| Electronic heat cap. | $C_V = Nk_B \cdot \frac{\pi^2}{2}(T/T_F)$                            | Linear in $T$, suppressed by $T/T_F \ll 1$               |
| Fermi temperature    | $T_F = \varepsilon_F/k_B$                                             | Temperature scale where quantum effects become important |

</div>

### 4.6 Common Pitfalls

- **Forgetting the $T^2$ correction sign.** The chemical potential decreases with temperature, not increases. **Fix:** The Sommerfeld expansion gives $\mu < \varepsilon_F$ because thermal excitations populate states above $\varepsilon_F$ while leaving holes below, shifting the average.
- **Applying Sommerfeld expansion outside the degenerate regime.** When $T \sim T_F$, the expansion parameter $(T/T_F)^2 \sim 1$ and the series diverges. **Fix:** The expansion only converges for $k_BT \ll \varepsilon_F$; use full numerical integration otherwise.
- **Confusing $T_F$ with $T_c$ (critical temperature).** Fermi temperature is a property of the ground state, unrelated to phase transitions. **Fix:** $T_F = \varepsilon_F/k_B$ is the degeneracy temperature scale, not a transition temperature.
- **Electronic vs. lattice heat capacity crossover.** At room temperature the electronic contribution is negligible, but below $\sim 10$ K it dominates. **Fix:** Compare $C_V^{\rm el} \propto T$ with $C_V^{\rm lat} \propto T^3$ at low $T$.

### 4.7 Applications

- **Specific heat of metals:** The linear $T$ term in $C_V$ at low temperatures is a hallmark of Fermi liquid behaviour and is used to extract the density of states at $\varepsilon_F$.
- **Thermoelectric effect:** The Sommerfeld expansion explains the Mott formula for thermopower, relating $S \propto T \cdot d(\ln \sigma)/d\varepsilon$ at $\varepsilon_F$.
- **White dwarf cooling:** Degenerate electron gas thermodynamics determines the heat capacity and cooling rate of white dwarfs, with $T_F \sim 10^8$ K.
- **Heavy fermion systems:** Materials with strongly renormalised effective masses show an enhanced Sommerfeld coefficient $\gamma = C_V/T$, signalling strong correlations.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Compute the Fermi energy and Fermi temperature for copper ($n = 8.5\times10^{28}\,\text{m}^{-3}$, one conduction electron per atom), and state how far room temperature ($300\,\text{K}$) sits below $T_F$.
2. (E) Using the Sommerfeld picture, estimate the fraction of copper's conduction electrons that are thermally active at room temperature, and state what "active" means physically.
3. (M) Derive the electronic heat capacity $C_V = \frac{\pi^2}{2} N k_B \frac{T}{T_F}$ from the active-shell picture: $N \frac{kT}{E_F}$ electrons within $kT$ of the surface, each carrying thermal energy of order $kT$.
4. (M) Compute the chemical potential shift $\mu(T) - E_F \approx -\frac{\pi^2}{12}\frac{(kT)^2}{E_F}$ for copper at $300\,\text{K}$, in electron-volts, and state its sign.
5. (H) Trap: "Only electrons within $kT$ of the Fermi surface can carry current, so a metal's conductivity should fall to zero as $T \to 0$." Diagnose the two conflations, and state what actually happens to copper's conductivity at low temperature.
6. (M) Show that adding a term proportional to $(kT)^2 f''(E_F)$ is the universal structure of every Sommerfeld correction, and state why the expansion is an expansion in $T/T_F$.
7. (M) Estimate the total thermal energy stored in copper's mobile electron tail at room temperature, per mole, using $C_V^e = \gamma T$ with the measured $\gamma = 0.70\,\text{mJ/(mol K}^2)$, and compare with the lattice's $3R \approx 25\,\text{J/(mol K)}$.
8. (H) Sommerfeld's 1927 resolution of the metals heat-capacity puzzle: show the classical Drude prediction for the electronic heat capacity, compute the Pauli-corrected value for copper at room temperature, and state why the experiment vindicated the Fermi sea.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: conduction needs two things, carriers *and* places for them to
scatter into; ask what happens to the scattering rate as the thermal
vibration of the lattice freezes.

Slot 8: Drude predicts $\tfrac{3}{2}R$ from his sea of classical
electrons; the Pauli sea keeps only the fraction $T/T_F$ of that number
thermally awake.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $E_F = \frac{\hbar^2}{2m_e}(3\pi^2 n)^{2/3} \approx
\frac{(1.055\times10^{-34})^2}{2(9.11\times10^{-31})}(3\pi \times
8.5\times10^{28})^{2/3} \approx 7.0\,\text{eV}$, so $T_F = E_F/k_B
\approx 8.1\times10^4\,\text{K}$. Room temperature sits at $T/T_F
\approx 0.004$: copper's electron sea lives at $81{,}000\,\text{K}$ of
degeneracy temperature, and every laboratory is a deep freeze.

**2.** The thermally mobile slice is $kT/E_F = 0.026/7.0 \approx 0.4\%$:
an electron can only move if an empty state awaits it, and solely
those within $kT$ of the surface have one reachable, since everything
beneath is already occupied. "Active" here means able to absorb a
thermal quantum, the sole channel feeding heat capacity.

**3.** The shell holds $N(kT/E_F)$ electrons, each carrying thermal
energy of order $k_B T$ above the sea; differentiating against $T$
gives $C_V \sim N k_B (kT/E_F) = \frac{\pi^2}{2}N k_B \frac{T}{T_F}$
(with the $\pi^2/2$ from the Sommerfeld integral's curvature
correction). The linear law is the derivation's signature: classical
physics predicted a constant $\tfrac{3}{2}Nk_B$, which is why metals'
heat capacities hid their electrons for a century.

**4.** $\mu - E_F \approx -\frac{\pi^2}{12}\frac{(kT)^2}{E_F} =
-\frac{\pi^2}{12}\frac{(0.026)^2}{7} \approx -7.6\times10^{-5}\,
\text{eV} \approx -0.08\,\text{meV}$, negative and minuscule: the
chemical potential *falls* with temperature because the sea's states
are denser above $E_F$ than below, and the shift is a millionth of the
Fermi energy, invisible next to the band structure.

**5.** Two conflations. First, carriers are never the problem: the
density $n$ of conduction electrons is fixed by the lattice, not by
temperature; the $kT$ shell controls heat capacity, not the carrier
count. Second, conductivity needs mobility too: as $T \to 0$, lattice
vibration scattering dies faster than the shell shrinks, so copper's
resistivity falls by orders of magnitude and then floors at a residual
value set by impurities. The trap conflates thermal population (which
shrinks) with transport (which improves); what the sentence should say
is that the *electronic heat capacity* vanishes linearly, which is a
different measurement entirely.

**6.** The Sommerfeld expansion integrates any smooth $f(E)$ against
the occupancy tail: $\int f \rho\,dE = \int_0^{E_F} f\rho\,dE +
\frac{\pi^2}{6}(kT)^2(\rho f)'_{E_F} + O(T^4)$, and for the energy
density the correction is $\frac{\pi^2}{6}(kT)^2 \rho(E_F)$: the first
correction is universally quadratic in $T$ with the density of states'
slope deciding the coefficient. It is an expansion in $T/T_F$ because
$(kT)^2\rho'/\rho \sim (T/T_F)^2$: every metal sits deep in its own
small parameter.

**7.** Per mole: $C_V^e = \gamma T = 0.70\times10^{-3} \times 300
\approx 0.21\,\text{J/(mol K)}$ against the lattice's
$3R \approx 25\,\text{J/(mol K)}$: the electron tail is about one per
cent of the room-temperature budget. Integrated to $300\,\text{K}$, the
tail has stored $U^e = \gamma T^2/2 \approx 31\,\text{J/mol}$ against
the lattice's thousands. The ratio inverts below a few kelvin, where
the lattice's $T^3$ phonon law dies faster than the electron's linear
$T$: at $1\,\text{K}$ the electrons *are* the heat capacity, which is
why cryogenic calorimetry measured $\gamma$ first.

**8.** Drude 1900: $N$ classical electrons per mole each contribute
$\tfrac{3}{2}k_B$, predicting $C_V^e = \tfrac{3}{2}R \approx
12.5\,\text{J/(mol K)}$ on top of the lattice's $3R$: metals should
carry a fifty per cent heat-capacity premium, and they do not. Sommerfeld
1927: the Pauli sea leaves only $\frac{T}{T_F}$ of the sea awake, so
$C_V^e = \frac{\pi^2}{2}R\frac{T}{T_F}$, which for copper's $T_F
\approx 8.1\times10^4\,\text{K}$ at $300\,\text{K}$ is $\frac{\pi^2}{2}
\times \frac{300}{81000} R \approx 0.018R \approx 0.23\,\text{J/(mol
K)}$: the prediction dropped by a factor of fifty and landed on the
measurement ($\gamma T \approx 0.2\,\text{J/(mol K)}$). The vindication
of the Fermi sea is a ratio: $T/T_F$, and the experiment that measured
it quietly certified that metals are quantum objects.
(Provenance: Sommerfeld's 1927 paper; Drude's 1900 model; the measured
copper $\gamma$.)

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: The Fermi gas is built on the Fermi-Dirac distribution derived from quantum statistical mechanics.
- **[The Grand Canonical Ensemble](/2-thermal-physics/the-grand-canonical-ensemble/)**: Fermi-Dirac statistics emerge logically from the grand canonical ensemble for non-interacting fermions.
- **[Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)**: Bose-Einstein condensation contrasts with Fermi gas behaviour, showing how quantum statistics determine low-temperature properties.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

### 4.8 Worked Example: Sommerfeld Correction to the Electron Density

**Problem.** For a 3D free electron gas at $T = 100$ K with $\varepsilon_F = 5$ eV, compute the fractional change in the chemical potential $\mu(T)$ relative to $\varepsilon_F$.

**Solution.** Using $\mu(T) \approx \varepsilon_F[1 - (\pi^2/12)(T/T_F)^2]$:

$$
T_F = \varepsilon_F/k_B = 5\;\mathrm{eV} / (8.617 \times 10^{-5}\;\mathrm{eV/K}) \approx 5.8 \times 10^4\;\mathrm{K}
$$

$$
\frac{T}{T_F} = \frac{100}{5.8 \times 10^4} \approx 1.72 \times 10^{-3}
$$

$$
\frac{\mu - \varepsilon_F}{\varepsilon_F} \approx -\frac{\pi^2}{12}(1.72 \times 10^{-3})^2 \approx -2.4 \times 10^{-6}
$$

The chemical potential decreases by only about $2.4 \times 10^{-4}\%$, confirming that $\mu \approx \varepsilon_F$ is an excellent approximation at ordinary temperatures.

$\blacksquare$

## Intuition

A Fermi gas at finite temperature is like a theatre filling up with picky patrons. At [absolute zero](/glossary/), every seat up to the Fermi energy is occupied, and the Fermi sea is perfectly flat. As temperature rises, only those electrons near the Fermi surface can be thermally excited, because the Pauli exclusion principle blocks transitions to already-occupied states. This is why the electronic specific heat is linear in temperature rather than following the classical equipartition theorem. The Sommerfeld expansion captures this by showing that thermal effects are confined to a narrow window of width kT around the Fermi energy. At ordinary temperatures in metals, only about one in a thousand conduction electrons participates in thermal physics.

### 4.9 Summary Table

<div class="table-wrap">

| Quantity              | $T = 0$                  | $T \ll T_F$ (Sommerfeld)                      |
| --------------------- | ------------------------ | --------------------------------------------- |
| Chemical potential    | $\mu = \varepsilon_F$    | $\mu \approx \varepsilon_F[1 - \frac{\pi^2}{12}(T/T_F)^2]$ |
| Energy density        | $U_0 = \frac{3}{5}N\varepsilon_F$ | $U \approx U_0[1 + \frac{5\pi^2}{12}(T/T_F)^2]$ |
| Heat capacity         | 0                        | $C_V = Nk_B \cdot \frac{\pi^2}{2}(T/T_F)$     |

</div>

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "4_fermi Gas At Finite Temperature", "url": "https://physics.wyattau.com/2-thermal-physics/fermi-gas-at-finite-temperature"}]
}
</script>

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fluctuation-Dissipation Theorem](/2-thermal-physics/fluctuation-dissipation-theorem/)
