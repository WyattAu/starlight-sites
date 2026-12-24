---

date: 2026-07-23T21:57:32+01:00
title: "Phase Transitions"
tags:
  - Physics
  - University
description: "A is a discontinuity in a thermodynamic quantity or its derivative as a function of a state variable. Phase transitions are classified by Ehrenfest"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "10_phase Transitions", "url": "https://physics.wyattau.com/2-thermal-physics/phase-transitions"}]
}
</script>

A **phase transition** is a discontinuity in a thermodynamic quantity or its derivative as a
function of a state variable. Phase transitions are classified by Ehrenfest according to which
derivative of the Gibbs free energy is discontinuous.

**History.** The Ehrenfest classification (Paul Ehrenfest, 1933) sorted phase transitions by the lowest derivative of the free energy that is discontinuous, and the modern scheme descends from it. The van der Waals equation (Johannes Diderik van der Waals, 1873) gave the first description of critical phenomena, and van der Waals's Nobel Prize (1910) recognised the equation that first described both gas and liquid with one law.

### 10.1 Classification of Phase Transitions

<div class="table-wrap">

| Order              | Definition                                                                       | Example                        |
| ------------------ | -------------------------------------------------------------------------------- | ------------------------------ |
| First order        | $G$ continuous; $\partial G/\partial T$ or $\partial G/\partial P$ discontinuous | Boiling of water               |
| Second order       | First derivatives continuous; second derivatives discontinuous                   | Superconducting transition     |
| Lambda ($\lambda$) | Divergent second derivatives                                                     | Helium-4 superfluid transition |

</div>

For a first-order transition at temperature $T_c$ The **latent [heat](/glossary/)** is:

$$
L = T_c \Delta S = T_c \left(S_{\text{phase} 2} - S_{\text{phase} 1}\right)
$$

The **Clausius--Clapeyron equation** governs the slope of the coexistence curve:

$$
\frac{dP}{dT} = \frac{L}{T_c \Delta v}
$$

Where $\Delta v = v_2 - v_1$ is the change in specific volume.

**Ponder (attempt the critical point).** The van der Waals isotherms have an inflection point where the first and second derivatives of pressure with respect to volume both vanish. Attempt to derive the critical temperature, volume, and pressure from the equation in terms of the van der Waals constants a and b.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The critical point sits where dP/dV = 0 and d^2P/dV^2 = 0 simultaneously: for P = RT/(V-b) - a/V^2, the two conditions give V_c = 3b, T_c = 8a/(27 R b), and P_c = a/(27 b^2). The universal number from the ratio P_c V_c / (R T_c) = 3/8: the same for every gas described by van der Waals, the first hint of the law of corresponding states.

</div>
</details>

### 10.2 Van der Waals Equation and Critical Phenomena

The van der Waals equation of state modifies the [ideal gas law](/glossary/) to account for intermolecular forces:

$$
\left(P + \frac{a}{v^2}\right)(v - b) = k_B T
$$

Where $a$ accounts for attractive interactions and $b$ for the finite molecular volume. The critical
point $(T_c, P_c, v_c)$ satisfies:

$$
\frac{\partial P}{\partial v}\bigg|_{T_c} = 0, \qquad \frac{\partial^2 P}{\partial v^2}\bigg|_{T_c} = 0
$$

Solving gives:

$$
T_c = \frac{8a}{27bk_B}, \qquad P_c = \frac{a}{27b^2}, \qquad v_c = 3b
$$

Near the critical point, define the **reduced variables** $\tilde{T} = T/T_c$, $\tilde{P} = P/P_c$,
$\tilde{v} = v/v_c$ to obtain the universal form:

$$
\left(\tilde{P} + \frac{3}{\tilde{v}^2}\right)(3\tilde{v} - 1) = 8\tilde{T}
$$

The **order parameter** $\phi = (v_{\text{gas} - v_{\text{liquid})/(v_c)}}$ vanishes as:

$$
\phi \propto (T_c - T)^{\beta}
$$

Where $\beta = 1/2$ is the **mean-field critical exponent** (van der Waals prediction).

**Ponder (attempt the exponents).** Near the critical point, observables follow [power](/glossary/) laws: the correlation length xi ~ |T - Tc|^{-nu}, the compressibility diverges, and the critical isotherm P ~ |V - Vc|^delta. Attempt to invent why POWER LAWS appear, from the absence of any characteristic scale at the critical point.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

At the critical point there is no characteristic length or energy scale: the system is scale-free, and scale-free systems have no other choice than power laws (a rescaling by a factor b maps the system to itself, and only power laws are self-similar under rescaling). The exponents are universal because they depend only on symmetries and dimensions, not on microscopic details: that universality is the deepest lesson of critical phenomena.

</div>
</details>

### 10.3 Critical Exponents

Near a second-order phase transition, thermodynamic quantities follow power laws characterized by
**critical exponents**:

<div class="table-wrap">

| Exponent | Definition                           | Mean-field | 2D Ising | 3D Ising (numerical) |
| -------- | ------------------------------------ | ---------- | -------- | -------------------- |
| $\alpha$ | $C \propto \|t\|^{-\alpha}$          | 0 (jump)   | 0 (log)  |
| $\beta$  | $\phi \propto (-t)^\beta$            | $1/2$      | $1/8$    | $\approx 0.326$      |
| $\gamma$ | $\chi \propto \|t\|^{-\gamma}$       | $1$        | $7/4$    |
| $\delta$ | $\phi \propto h^{1/\delta}$ at $t=0$ | $3$        | $15$     | $\approx 4.789$      |

</div>

Where $t = (T - T_c)/T_c$ is the reduced temperature and $h$ is the conjugate field.

<details>
<summary>Worked Example 10.1: Clausius--Clapeyron for Water</summary>

For the water--steam transition at 1 atm, $T_c = 373.15$ K, $L = 2260$ kJ/kg,
$v_{\text{steam} = 1.673}$ m$^3$/kg, $v_{\text{water} = 1.043 \times 10^{-3}}$ m$^3$/kg.

$$
\frac{dP}{dT} = \frac{L}{T \Delta v} = \frac{2.26 \times 10^6}{373.15 \times 1.673} = \frac{2.26 \times 10^6}{624.3} \approx 3620 \text{ Pa/K} \approx 0.0357 \text{ atm/K}
$$

This means increasing the boiling temperature by 1 K requires increasing the pressure by about 0.036
atm.

</details>

<details>
<summary>Worked Example 10.2: Critical Parameters of CO$_2$</summary>

For CO$_2$, $a = 0.364$ Pa$\cdot$M$^6$/mol$^2$, $b = 4.27 \times 10^{-5}$ m$^3$/mol. Using the
critical point formulas:

$$
T_c = \frac{8a}{27Rb} = \frac{8 \times 0.364}{27 \times 8.314 \times 4.27 \times 10^{-5}} = \frac{2.912}{9.585 \times 10^{-3}} \approx 303.7 \text{ K}
$$

$$
P_c = \frac{a}{27b^2} = \frac{0.364}{27 \times (4.27 \times 10^{-5})^2} = \frac{0.364}{4.923 \times 10^{-8}} \approx 7.40 \times 10^6 \text{ Pa} = 74.0 \text{ atm}
$$

The experimental values are $T_c = 304.3$ K and $P_c = 73.8$ atm, showing good agreement.

</details>

## Common Pitfalls

- **Confusing first-order and second-order transitions:** First-order transitions have discontinuous first derivatives of $G$, meaning latent heat and volume change. Second-order transitions have continuous first derivatives but discontinuous second derivatives (diverging susceptibility).
- **Assuming mean-field exponents are exact:** The van der Waals equation predicts $\beta = 1/2$, but real fluids and the 3D Ising model give $\beta \approx 0.326$. Mean-field theory breaks down near $T_c$ due to fluctuations.
- **Forgetting that the Clausius-Clapeyron equation only applies to first-order transitions:** At a second-order transition, $\Delta S = 0$ and $\Delta v = 0$, so the equation is undefined (0/0), and the Ehrenfest equations must be used instead.
- **Misidentifying the order parameter:** The choice of order parameter depends on the system. For the liquid-gas transition, it is the density difference; for a magnet, it is the magnetisation; for a superfluid, it is the macroscopic wavefunction amplitude.

## Worked Example: Landau Theory of Phase Transitions

Near a second-order transition, the free energy can be expanded as a power series in the order parameter $\phi$:

$$
F(T, \phi) = F_0(T) + a(T)\phi^2 + b(T)\phi^4 + \cdots
$$

For $T > T_c$, $a(T) > 0$ and the minimum is at $\phi = 0$. For $T < T_c$, $a(T) < 0$ and the minima are at $\phi = \pm \sqrt{-a/(2b)}$. The simplest choice is $a(T) = a_0(T - T_c)$ with $a_0 > 0$, giving:

$$
\phi = \pm \sqrt{\frac{a_0}{2b}(T_c - T)^{1/2}} \propto (T_c - T)^\beta
$$

with $\beta = 1/2$, recovering the mean-field result. The free energy at the minimum is:

$$
F(T) = F_0(T) - \frac{a_0^2}{4b}(T_c - T)^2
$$

The heat capacity jumps at $T_c$: $\Delta C = \frac{a_0^2 T_c}{2b}$, which is the mean-field prediction $\alpha = 0$.

## Worked Example: Liquid-Gas Coexistence Curve

The Clausius-Clapeyron equation can be integrated if $L$ and $\Delta v$ are treated as approximately constant over a small temperature range:

$$
P(T) = P_0 + \frac{L}{\Delta v}\ln\left(\frac{T}{T_0}\right)
$$

For water near $100^\circ$ C, using $L = 2.26 \times 10^6$ J/kg, $\Delta v = 1.672$ m$^3$/kg, $T_0 = 373.15$ K, $P_0 = 1.013 \times 10^5$ Pa:

$$
P(T) \approx 1.013 \times 10^5 + 1.35 \times 10^6 \cdot \ln\left(\frac{T}{373.15}\right) \text{ Pa}
$$

At $T = 374.15$ K (1 K above boiling), $P \approx 1.013 \times 10^5 + 1.35 \times 10^6 \cdot \ln(1.00268) \approx 1.049 \times 10^5$ Pa, or about 1.036 atm, consistent with the linear approximation of 0.036 atm/K.

## Key Relationships

- **Clausius-Clapeyron links latent heat to the coexistence curve slope:** A larger latent heat $L$ or smaller volume change $\Delta v$ produces a steeper $dP/dT$, meaning the boiling point is more sensitive to pressure.
- **Critical exponents satisfy scaling relations:** $\alpha + 2\beta + \gamma = 2$ (Rushbrooke), $\gamma = \beta(\delta - 1)$ (Widom), and $\gamma = \nu(2 - \eta)$ (Fisher) connect the four exponents, reducing independent parameters.
- **The order parameter distinguishes phases:** Below $T_c$, $\phi \neq 0$ (ordered phase); above $T_c$, $\phi = 0$ (disordered phase). The continuity or discontinuity of $\phi$ classifies the transition order.
- **The van der Waals equation predicts mean-field exponents:** Real systems often show different exponents (e.g., 3D Ising $\beta \approx 0.326$ vs mean-field $\beta = 1/2$) due to fluctuations near $T_c$.
- **Latent heat vanishes at the critical point:** As $T \to T_c$, $\Delta S \to 0$ and the distinction between phases disappears, creating a continuous transition.

## Applications

- **Weather and climate:** Phase transitions of water (evaporation, condensation, freezing) drive weather patterns and are central to climate models.
- **Materials science:** Understanding solid-liquid phase transitions controls casting, welding, and crystal growth processes.
- **Superconductivity:** The superconducting transition is a second-order phase transition characterised by the vanishing of electrical resistance and expulsion of magnetic fields.
- **Cryogenics:** The lambda transition in helium-4 determines the properties of superfluid helium used in low-temperature experiments.
- **Food industry:** Controlling phase transitions (freezing, melting, crystallisation) determines texture and shelf life of food products.

## Intuition

Phase transitions are sudden rearrangements of matter's structure. First-order transitions like boiling involve latent heat because energy goes into breaking bonds rather than raising temperature. The Clausius-Clapeyron equation links the boiling point's pressure sensitivity to the volume change during vaporization. At the critical point, the distinction between liquid and gas vanishes because thermal fluctuations overcome both attractions and repulsions. Critical exponents describe how physical quantities diverge near this point, and their universality reflects that wildly different systems share the same mathematical structure near criticality.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) Water boils at $100^\circ\text{C}$ with latent heat $L = 2256\,\text{kJ/kg}$ and steam specific volume $1.673\,\text{m}^3/\text{kg}$. Compute the slope $dP/dT$ of the coexistence curve there from the Clausius-Clapeyron relation.
2. (E) Compute the [entropy](/glossary/) jump of vaporising $1\,\text{kg}$ of water at $100^\circ\text{C}$, and state why it must be positive.
3. (M) Derive the van der Waals critical constants $v_c = 3b$, $T_c = 8a/(27Rb)$, $P_c = a/(27b^2)$ from the simultaneous conditions $\partial P/\partial v = \partial^2 P/\partial v^2 = 0$ on the critical isotherm, and verify the universal ratio $P_c v_c/(R T_c) = 3/8$.
4. (M) Classify a transition whose first derivatives of $G$ are continuous but whose $\partial^2 G/\partial T^2$ diverges, name the observed example, and decide whether a latent heat exists there.
5. (H) Trap: "Since $Z_c = P_c v_c/(R T_c) = 3/8$ for every van der Waals gas, all fluids have the same critical pressure and temperature." Dissect the error, and state what the universal number actually asserts.
6. (M) Landau theory writes the free energy as $F = F_0 + \alpha (T - T_c)\eta^2 + B\eta^4$ with $B > 0$. Show the [equilibrium](/glossary/) order parameter is $\eta = \sqrt{\alpha(T_c - T)/B}$ below $T_c$, and state the exponent $\beta$ it predicts.
7. (M) Explain critical opalescence through the divergence of the compressibility $\kappa_T \propto (T_c - T)^{-\gamma}$ and the correlation length, and decide why the effect is visible in light scattering.
8. (H) Apply the Clausius-Clapeyron relation to water's melting curve ($L = 334\,\text{kJ/kg}$, $\Delta v = v_\text{water} - v_\text{ice} = -9.05\times10^{-5}\,\text{m}^3/\text{kg}$ at $0^\circ\text{C}$): compute $dT/dP$, and use it to audit the claim that pressure melting explains ice skating.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: a universal *ratio* constrains proportions, not values; ask what
sets $P_c$ and $T_c$ individually in the van der Waals constants.

Slot 8: solve the Clausius-Clapeyron relation for $dT/dP$, watch the sign
of $\Delta v$, and then push the number through an adult's skate-blade
contact area against the skater's weight.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $dP/dT = L/(T\Delta v) = 2256{,}000/(373.15 \times (1.673 -
0.001)) \approx 3620\,\text{Pa/K} \approx 3.6\,\text{kPa/K}$. Verification:
the measured slope near $100^\circ\text{C}$ is $3.6\,\text{kPa/K}$, and
the number explains why pressure cookers gain about
$10^\circ\text{C}$ per atmosphere of overpressure.

**2.** $\Delta S = L/T = 2256{,}000/373.15 \approx 6.0\,\text{kJ/(kg K)}$,
positive because steam's multiplicity (the positions and states of a
disordered gas) vastly exceeds liquid water's: latent heat is the
multiplicity jump priced in joules.

**3.** On $P = RT/(v - b) - a/v^2$: $\partial P/\partial v = -RT/(v-b)^2 +
2a/v^3 = 0$ and $\partial^2 P/\partial v^2 = 2RT/(v-b)^3 - 6a/v^4 = 0$
together give (dividing the equations) $v = 2(v - b)$, so $v_c = 3b$; back-
substitution yields $T_c = 8a/(27Rb)$ and $P_c = a/(27b^2)$. The
compressibility factor $Z_c = P_c v_c/(RT_c) = (a/27b^2)(3b)/(R \cdot
8a/27Rb) = 3/8$, identical for every fluid the equation describes: the
corresponding-states seed.

**4.** Continuous first derivatives with divergent second derivatives is
the Ehrenfest second-order class in its lambda extreme: the helium-4
superfluid transition, whose heat capacity diverges in the shape of the
letter. No latent heat exists, because $\Delta S = 0$ when the first
derivatives of $G$ are continuous.

**5.** The trap conflates a universal *ratio* with universal *values*:
$Z_c = 3/8$ says the three critical constants stand in the same
proportion for every van der Waals fluid, while $P_c = a/(27b^2)$ and
$T_c = 8a/27Rb$ are set by the fluid's own $a$ and $b$. Water's $T_c$ is
$647\,\text{K}$, helium's $5.2\,\text{K}$: different by two orders of
magnitude, same ratio. The universal number asserts a scaling law, not a
shared thermometer reading.

**6.** Minimise $F$: $\partial F/\partial \eta = 2\alpha(T - T_c)\eta +
4B\eta^3 = 0$, so $\eta = 0$ above $T_c$ and $\eta^2 = \alpha(T_c -
T)/B$ below (the quadratic solution being unstable there). Therefore
$\eta \propto (T_c - T)^{1/2}$: mean-field predicts $\beta = 1/2$,
while the measured Ising-class value is $\beta \approx 0.325$. The gap
is the fluctuation correction mean-field cannot see, and its repair
(Wilson's renormalisation group) earned the 1982 Nobel.

**7.** As $T \to T_c$ the correlation length diverges and the
compressibility $\kappa_T$ rises as a power law, so density fluctuations
grow to optical wavelengths and every wavelength scatters: the fluid
clouds white, from the blue-scattering limit through the long waves.
The visibility is the divergence made photographic; away from $T_c$ the
fluctuations shrink below the wavelength and the fluid clears.

**8.** Solved for temperature: $dT/dP = T\Delta v/L = 273 \times
(-9.05\times10^{-5})/334{,}000 \approx -7.4\times10^{-8}\,\text{K/Pa}
\approx -0.0075\,\text{K/atm}$. One atmosphere lowers the melting point
by less than a hundredth of a kelvin: a skater's weight on a blade
cannot melt the ice it crosses, and the pressure-melting folklore fails
quantitatively (frictional heating and the quasi-liquid surface layer do
the real [work](/glossary/)). The sign is the physics worth keeping: water's melting
curve leans backwards because ice contracts on melting, which is also
why ice floats. (After the standard Clapeyron analysis of the skating
folklore.)

</div>
</details>

:::

## Cross-References

- **[The Ising Model](/2-thermal-physics/the-ising-model/)**: The Ising model is the simplest model exhibiting a second-order phase transition with well-characterised critical exponents.
- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: Phase transitions are understood through the partition function and free energy minima in statistical mechanics.
- **[Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)**: Bose-Einstein condensation is a quantum phase transition driven purely by Bose statistics.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
