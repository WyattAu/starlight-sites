---

date: 2026-07-23T21:57:32+01:00
title: Landau Theory of Phase Transitions
tags:
  - Physics
  - University
description: "Landau theory provides a phenomenological framework for continuous (second-order) phase transitions by expanding the free energy in powers of an ."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "11_landau Theory Of Phase Transitions", "url": "https://physics.wyattau.com/2-thermal-physics/landau-theory-of-phase-transitions"}]
}
</script>

Landau theory provides a phenomenological framework for continuous (second-order) phase transitions
by expanding the free energy in powers of an **order parameter** $\phi$.

**History.** Lev Landau's 1937 theory wrote the free energy as an analytic function of an order parameter and expanded in its powers, and the framework immediately explained superfluidity's two-fluid model with Laszlo Tisza. Landau's school produced the scaling ideas that grew into the modern renormalisation group, and the theory's failures (the lambda transition's divergent specific [heat](/glossary/)) are what pointed to the deeper structure.

### 11.1 Landau Free Energy

The Landau free energy density (in the absence of external fields) is:

$$
f(\phi, T) = f_0(T) + \frac{1}{2}a(T)\phi^2 + \frac{1}{4}b\phi^4 + \frac{1}{6}c\phi^6 + \cdots
$$

**Assumptions:**

- $f$ is analytic in $\phi$ near the transition
- Symmetry $\phi \to -\phi$ (e.g., Ising systems) eliminates odd powers
- $b > 0$ for stability
- $a(T) = a_0(T - T_c)$ changes sign at $T_c$

With an external field $h$ conjugate to $\phi$ Add $-h\phi$:

$$
f(\phi, T) = f_0 + \frac{1}{2}a(T)\phi^2 + \frac{1}{4}b\phi^4 - h\phi
$$

The [equilibrium](/glossary/) order parameter minimizes $f$:

$$
\frac{\partial f}{\partial \phi} = a\phi + b\phi^3 - h = 0
$$

### 11.2 Zero-Field Solutions

For $h = 0$:

- **$T > T_c$** ($a > 0$): minimum at $\phi = 0$ (disordered phase)
- **$T < T_c$** ($a < 0$): minima at $\phi = \pm\sqrt{-a/b} = \pm\sqrt{a_0(T_c - T)/b}$

The order parameter grows as:

$$
\phi = \begin{cases} 0 & T > T_c \\ \pm\sqrt{a_0(T_c - T)/b} & T < T_c \end{cases}
$$

This yields the mean-field critical exponent $\beta = 1/2$.

**Ponder (attempt the divergence).** Landau's free energy with an external field: F = F0 + a(T - Tc) M^2 + b M^4 - H M. Attempt to compute the susceptibility chi = dM/dH above the Curie temperature, and watch how it behaves as T approaches Tc.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Minimising gives 2 a (T - Tc) M - H = 0 above Tc, so chi = dM/dH = 1 / (2 a (T - Tc)): the susceptibility diverges as T approaches Tc from above, with the mean-field critical exponent of one (gamma = 1). The divergence is why critical points scatter light so strongly (critical opalescence): the fluctuations grow without bound.

</div>
</details>

### 11.3 Susceptibility

The **susceptibility** $\chi = \partial\phi/\partial h|_{h=0}$ is obtained by expanding
$\phi(h) = \phi_0 + \chi h + \cdots$:

$$
a\phi + b\phi^3 - h = 0 \implies (a + 3b\phi_0^2)\chi = 1
$$

- **$T > T_c$**: $\phi_0 = 0$ So $\chi = 1/a = 1/[a_0(T - T_c)]$ Giving $\gamma = 1$.
- **$T < T_c$**: $\phi_0^2 = -a/b$ So $\chi = 1/(-2a) = 1/[2a_0(T_c - T)]$ Giving $\gamma" = 1$.

### 11.4 Specific Heat

The free energy at equilibrium is:

$$
f_{\text{eq} = \begin{cases} f_0 & T > T_c \\ f_0 - a^2/(4b) & T < T_c \end{cases}}
$$

The specific heat discontinuity is:

$$
C_{T_c^-} - C_{T_c^+} = -T_c \frac{\partial^2}{\partial T^2}\left(\frac{-a^2}{4b}\right)\bigg|_{T_c} = \frac{T_c a_0^2}{2b}
$$

This is a finite jump ($\alpha = 0$ in mean-field theory).

<details>
<summary>Worked Example 11.1: Landau Free Energy Minimum</summary>

Consider $f = \frac{1}{2}(T - 100)\phi^2 + \frac{1}{4}\phi^4$ (in arbitrary units where
$a_0 = b = 1$).

At $T = 50$ ($a = -50$): $f = -25\phi^2 + \frac{1}{4}\phi^4$.

$$
\frac{\partial f}{\partial \phi} = -50\phi + \phi^3 = 0 \implies \phi = 0 \text{ (max)} or  \phi = \pm\sqrt{50} = \pm 7.07 \text{ (min)}
$$

$$
f_{\text{min} = -25(50) + \frac{1}{4}(2500) = -1250 + 625 = -625}
$$

At $T = 150$ ($a = 50$): $f = 25\phi^2 + \frac{1}{4}\phi^4$.

$$
\frac{\partial f}{\partial \phi} = 50\phi + \phi^3 = 0 \implies \phi = 0 \text{ (min)}
$$

$$
f_{\text{min} = 0}
$$

The free energy drops by 625 units when going below $T_c = 100$ Driving the transition.

</details>

<details>
<summary>Worked Example 11.2: First-Order Transition in Landau Theory</summary>

When $b < 0$ (which can happen in systems with first-order transitions), we must include the
$\phi^6$ term with $c > 0$:

$$
f = \frac{1}{2}a(T)\phi^2 + \frac{1}{4}b\phi^4 + \frac{1}{6}c\phi^6
$$

The equilibrium condition $\partial f/\partial \phi = 0$ gives:

$$
\phi(a + b\phi^2 + c\phi^4) = 0
$$

The quartic factor has solutions when:

$$
\phi^2 = \frac{-b \pm \sqrt{b^2 - 4ac}}{2c}
$$

This requires $b^2 > 4ac$ Which occurs when $T$ is below some temperature $T^* > T_c$. Between $T_c$
and $T^*$ The system undergoes a **first-order** transition because the order parameter jumps
discontinuously from zero to a finite value.

</details>

### 11.5 Key Relationships

- **Critical exponents (mean-field):** $\beta = 1/2$ (order parameter), $\gamma = 1$ (susceptibility), $\alpha = 0$ (specific heat jump), $\delta = 3$ (critical isotherm: $h \propto \phi^3$ at $T = T_c$).
- **Universality:** Systems with the same symmetry and dimensionality share the same critical exponents, regardless of microscopic details. Landau theory gives mean-field exponents, which are exact only above the upper critical dimension ($d > 4$ for short-range interactions).
- **Clausius-Clapeyron analogue:** At a first-order transition (when $b < 0$), the discontinuity in the order parameter gives a latent heat $L = T_c \Delta s$ where $\Delta s = -\partial f/\partial T$ is the [entropy](/glossary/) jump.
- **Ginzburg criterion:** Mean-field theory is valid when fluctuations are small, i.e., when $|T - T_c| > T_c(a_0^2 k_B^2)/(32\pi^2 b^2 \xi_0^d)$. For $d < 4$, this fails very close to $T_c$.

### 11.6 Common Pitfalls

- **Assuming Landau theory is always valid:** It is a mean-field theory. Near $T_c$ in low dimensions, critical fluctuations dominate and renormalisation group methods are required.
- **Forgetting that $b$ can be negative:** If $b < 0$, the $\phi^6$ term must be included to ensure stability. The transition becomes first-order, and the simple $\phi = \pm\sqrt{-a/b}$ solution does not apply.
- **Neglecting the role of symmetry:** The form of the Landau expansion depends on the symmetry of the order parameter. A vector order parameter (e.g., in the XY model) requires a different expansion than a scalar.
- **Confusing the order parameter with a physical observable:** The order parameter $\phi$ is an abstract quantity. For a ferromagnet it is the magnetisation; for a superfluid it is the condensate wavefunction; for a liquid-gas transition it is the density difference.

### 11.7 Applications

- **Ferromagnetic transitions:** The Landau theory with $\phi = M$ (magnetisation) predicts the Curie temperature and the Curie-Weiss law $\chi \propto 1/(T - T_c)$ for the susceptibility above $T_c$.
- **Superfluid helium:** The order parameter is the complex condensate wavefunction $\psi$. The Landau-Ginzburg expansion includes $|\psi|^2$ terms and gradient terms, leading to the Ginzburg-Landau theory of superconductivity.
- **Binary alloys:** The order parameter describes the degree of chemical ordering (e.g., Cu-Zn ordering in brass). The Landau theory predicts the order-disorder transition temperature.
- **Liquid crystals:** Nematic-isotropic transitions can be described by a tensor order parameter $Q_{ij}$. The Landau expansion includes both scalar and tensor invariants.

### 11.8 Worked Example: Finding the Transition Temperature

A magnetic system has Landau coefficients $a(T) = 0.5(T - 400)$ K and $b = 2.0$ (arbitrary units). Find $T_c$ and the magnetisation at $T = 300$ K.

At $T_c$, the coefficient $a(T_c) = 0$, so $0.5(T_c - 400) = 0$ giving $T_c = 400$ K.

At $T = 300$ K: $a(300) = 0.5(300 - 400) = -50$. The equilibrium magnetisation is:

$$
M = \sqrt{-a/b} = \sqrt{50/2.0} = \sqrt{25} = 5.0
$$

The free energy at equilibrium: $f_{\text{eq}} = -a^2/(4b) = -2500/(8) = -312.5$.

The susceptibility above $T_c$: $\chi = 1/a = 1/[0.5(T - 400)]$. At $T = 500$ K, $\chi = 1/50 = 0.02$.

The specific heat jump at $T_c$: $\Delta C = T_c a_0^2/(2b) = 400 \times 0.25/(4) = 25$.

## Intuition

Landau theory is a mathematical framework for understanding how systems choose between ordered and disordered states. The order parameter tracks the degree of ordering, like magnetization in a magnet. Above the critical temperature, thermal fluctuations destroy order. Below it, the free energy landscape develops two minima, and the system must choose one, breaking symmetry. The theory is powerful because it makes few assumptions about microscopic details, capturing universal features of continuous phase transitions through simple polynomial expansions.

**Quick check (v1.2 ladder).**

:::note[Quick check]

1. (E) A ferromagnet's free energy per mole is $F = F_0 + 500 (T - T_c) M^2 + 10^4 M^4$ with $T_c = 1000\,\text{K}$. At $T = 990\,\text{K}$: compute the two stable magnetisations and the depth of each minimum below $F_0$.
2. (E) Derive the susceptibility above $T_c$, $\chi = 1/(2a(T - T_c))$, for the same constants, and evaluate it at $T = T_c + 20\,\text{K}$.
3. (M) Show that the singular part of the specific heat below $T_c$ is $C_\text{sing} = \frac{a^2}{2b}(T_c - T)$: a finite jump at $T_c$ with no divergence, and explain why real systems (the lambda transition) disagree.
4. (M) In a small field $H$ above $T_c$, derive $M = H/(2a(T - T_c))$ and decide which laboratory measurement reads $\chi$ directly.
5. (H) Trap: "Landau theory fails near $T_c$ because the coefficients $a$ and $b$ are temperature-dependent; refitting them with a smooth parametrisation repairs the theory." Diagnose the misdiagnosis, and name the repair that actually works.
6. (M) Show that the zero-field Landau free energy is invariant under $M \to -M$, explain what dynamically breaks the symmetry below $T_c$, and state precisely what "spontaneous" adds beyond "the Hamiltonian treats both minima alike".
7. (M) Identify the order parameter for (i) the helium-4 superfluid transition, (ii) a ferroelectric transition, (iii) the liquid-gas transition, and decide whether Landau predicts different exponents for the three.
8. (H) Compute Landau's predicted $\beta$ and $\gamma$ for nickel, and set them against the measured $\beta = 0.36$, $\gamma = 1.35$. Decide whether the discrepancy is a small correction or a qualitative failure, and name the framework that repairs it.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: the coefficients being smooth functions of temperature is not
the failure, because the failure appears *with* smooth coefficients
already fitted; ask what quantity's fluctuations grow without bound as
$T \to T_c$.

Slot 8: compare each exponent's relative error, not its absolute value;
then ask which theory resums the fluctuations mean-field drops.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Minimise: $\partial F/\partial M = 1000(T - T_c)M + 4\times10^4 M^3
= 0$, so below $T_c$ the minima sit at $M = \pm\sqrt{\frac{500 (T_c -
T)}{2\times10^4}} = \pm\sqrt{0.25} = \pm 0.5$. Depth below $F_0$:
$\Delta F = 500(-10)(0.25) + 10^4(0.0625) = -1250 + 625 =
-625\,\text{J/mol}$. Verification: $M = 0$ is a maximum below $T_c$
(second derivative $-1000$), consistent with the minima being lower.

**2.** With field: $2a(T - T_c)M = H$, so $M = H/(2a(T - T_c))$ and
$\chi = \partial M/\partial H = 1/(2a(T-T_c)) = 1/(2 \times 500 \times
20) = 5\times10^{-5}$. Verification: double the temperature above
$T_c$ and the susceptibility halves; push $T \to T_c$ and it diverges,
the mean-field exponent $\gamma = 1$.

**3.** Below $T_c$, $F_\text{sing} = -\frac{a^2 (T_c - T)^2}{2b}$, and
$C_\text{sing} = -\partial F_\text{sing}/\partial T =
\frac{a^2}{b}(T_c - T)$: at $T_c$ this reaches $0$ but its slope
differs from above, producing a finite jump of $\frac{a^2}{b}$.
Disagreement with real systems: the lambda transition's $C$ *diverges*
logarithmically (or with exponent $\alpha = -0.013$ in the modern
sense), because fluctuations, not the mean value of $M$, dominate the
energy budget near $T_c$.

**4.** Linearising: $2a(T - T_c)M = H$ gives $M = \chi H$ with $\chi =
1/(2a(T - T_c))$: the response is linear and diverges as $T \to T_c^+$.
The direct measurement is the susceptibility itself: apply a small
known $H$, measure $M$ (or the flux it induces), and the ratio is $\chi$
at that temperature; this is the standard critical-scattering and
magneto-optical protocol.

**5.** The tempting move is the smooth refit, and it is the wrong path:
$a(T) = a_0(T - T_c)$ is already such a refit, and Landau still fails, so coefficient temperature-dependence
was never the disease. The actual failure: the *variance* of the order
parameter, $\langle(\Delta M)^2\rangle$, diverges as $T \to T_c$
(through the diverging susceptibility), so the $M^4$ expansion around
a mean value loses its footing: fluctuations of the mean's own size are
present at every scale. The repair that works is resumming those
fluctuations across scales, the renormalisation group; refitting
coefficients only re-buries the same divergences.

**6.** $F(M) = F(-M)$ identically (only even powers of $M$ enter), so
the Hamiltonian treats the two minima alike. Below $T_c$ the system
must *settle into one*, and which one is decided by thermal noise or an
infinitesimal stray field: causes absent from the Hamiltonian.
"Spontaneous" names exactly that: symmetry broken in the *state* while
intact in the *laws*, which is why the two degenerate minima are a
genuine prediction, not an artefact.

**7.** (i) Superfluid: the order parameter is the macroscopic wave
amplitude $\Psi$ (a complex scalar, U(1) symmetry). (ii)
Ferroelectric: the polarisation $P$ (a vector, dipolar symmetry). (iii)
Liquid-gas: the density difference $\rho - \rho_c$ (scalar, no
symmetry breaking, the distinction is liquid-likeness). Landau predicts
the *same* mean-field exponents ($\beta = 1/2$, $\gamma = 1$) for all
three, because its structure sees only "one scalar order parameter and
an analytic expansion": the shared exponents are the universality
claim in its mean-field form, corrected by M4's statistics and the
renormalisation group.

**8.** Landau: $\beta = 1/2$ and $\gamma = 1$. Measured for nickel:
$\beta = 0.36$ and $\gamma = 1.35$. The relative errors are $28\%$ and
$35\%$: not small corrections but a qualitative failure of the
expansion, exactly in the regime ($T \to T_c$) where the theory is
supposed to [work](/glossary/) hardest. The repair is the renormalisation group,
which resums the critical fluctuations and yields the measured
exponents: the verdict is Landau's structure with renormalised
coefficients, the hybrid that Wilson's framework formalised.

</div>
</details>

:::

## Cross-References

- **[Phase Transitions](/2-thermal-physics/phase-transitions/)**: Landau theory provides the phenomenological foundation for the critical exponents and scaling relations discussed in the phase transitions chapter.
- **[The Ising Model](/2-thermal-physics/ising-model-and-mean-field-theory/)**: The Ising model's mean-field solution recovers Landau free energy predictions near the critical point.
- **[Statistical Mechanics](/2-thermal-physics/statistical-mechanics/)**: Landau theory connects the microscopic partition function to macroscopic thermodynamic behaviour through the free energy expansion.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
