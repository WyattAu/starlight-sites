---

date: 2026-07-23T21:57:32+01:00
title: Ising Model and Mean-Field Theory
tags:
  - Physics
  - University
description: "The Ising model is the simplest model of interacting spins on a lattice."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "12_ising Model And Mean Field Theory", "url": "https://physics.wyattau.com/2-thermal-physics/ising-model-and-mean-field-theory"}]
}
</script>

**History.** Mean field theory is older than the model it describes: Pierre Weiss postulated his molecular field in 1907 to explain ferromagnetism, two decades before the Ising model existed. Ernst Ising's 1925 thesis then killed the one-dimensional case, and the two-dimensional case waited for Lars Onsager, who presented his transfer-matrix solution in 1942 and published the full derivation only in 1944. Chen-Ning Yang completed the spontaneous magnetisation, with its exact exponent $\beta = 1/8$, in 1952. No exact solution exists in three dimensions to this day.

**Ponder (attempt the method).** The one-dimensional partition function sums $2^N$ configurations. Attempt to invent a method that never performs the exponential sum: factorise each nearest-neighbour bond's Boltzmann weight into a 2 by 2 matrix, and write the total sum as a trace. What survives the thermodynamic limit?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Write $T(\sigma, \sigma') = \exp[\beta J \sigma \sigma' + \beta h (\sigma + \sigma')/2]$: the bond weight as a matrix element. The total sum factorises into $Z = \mathrm{Tr}\, \mathbf{T}^N = \lambda_+^N + \lambda_-^N$, and as $N \to \infty$ only the largest eigenvalue remains: the free energy per spin is a logarithm of one number. The exponential count became an algebra problem, and the same move, enlarged to $4 \times 4$ matrices, is Onsager's 1944 solution of the square lattice.

</div>
</details>

### 12.1 The Ising Model

The Ising model is the simplest model of interacting spins on a lattice. Each site $i$ has a spin
variable $\sigma_i \in {-1, +1}$.

$$
\mathcal{H} = -J\sum_{\langle i,j \rangle}\sigma_i\sigma_j - h\sum_i \sigma_i
$$

Where $J > 0$ is the ferromagnetic coupling, $\langle i,j \rangle$ denotes nearest-neighbor pairs,
and $h$ is the external magnetic field.

**Partition function** (in 1D with periodic boundary conditions, $N$ spins):

$$
Z = \sum_{{\sigma}} \exp\!\left(\beta J \sum_i \sigma_i \sigma_{i+1} + \beta h \sum_i \sigma_i\right)
$$

This can be evaluated using the **transfer matrix** method. Define:

$$
\mathbf{T} = \begin{pmatrix} e^{\beta J + \beta h} & e^{-\beta J} \\ e^{-\beta J} & e^{\beta J - \beta h} \end{pmatrix}
$$

Then $Z = \text{Tr}(\mathbf{T}^N) = \lambda_+^N + \lambda_-^N$ where $\lambda_\pm$ are the
eigenvalues of $\mathbf{T}$.

In the thermodynamic limit ($N \to \infty$), $Z = \lambda_+^N$ where:

$$
\lambda_+ = e^{\beta J}\cosh(\beta h) + \sqrt{e^{2\beta J}\sinh^2(\beta h) + e^{-2\beta J}}
$$

**Key result:** The 1D Ising model has **no** phase transition at $T > 0$. The magnetization
$m = \langle\sigma\rangle \to 0$ as $h \to 0$ for all finite $T$.

**Ponder (attempt the clash).** Mean field gives the magnetisation exponent $\beta = 1/2$ from the $\tanh$ expansion; Onsager's exact square lattice gives $\beta = 1/8$. Attempt to diagnose why the same expansion that works at high temperature fails precisely at the critical point, and why mean field becomes exact above $d = 4$.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The expansion assumes each spin sees the average field; near $T_c$ the fluctuations of the local field grow without bound and the assumption collapses. Fluctuations weaken as coordination grows: each spin's field is an average over $z$ neighbours with relative spread about $1/\sqrt{z}$, and $z$ grows without bound as the dimension rises. Above the upper critical dimension $d = 4$ the fluctuations are harmless and mean field is exact; below it they renormalise the exponents, which is precisely what the renormalisation group computes.

</div>
</details>

### 12.2 Mean-Field Approximation

The mean-field (Weiss) approximation replaces each neighboring spin by its thermal average:

$$
\sigma_i\sigma_j \approx \sigma_i\langle\sigma_j\rangle + \langle\sigma_i\rangle\sigma_j - \langle\sigma_i\rangle\langle\sigma_j\rangle
$$

The effective Hamiltonian becomes:

$$
\mathcal{H}_{\text{MF} = -\sum_i \left(zJm + h\right)\sigma_i + \frac{1}{2}N zJ m^2}
$$

Where $z$ is the coordination number and $m = \langle\sigma\rangle$.

Each spin is independent, so:

$$
m = \tanh\!\left[\beta(zJm + h)\right]
$$

This is a **self-consistency equation** for $m$. For $h = 0$:

$$
m = \tanh(\beta zJm)
$$

Expanding for small $m$: $m \approx \beta zJ m - \frac{1}{3}(\beta zJ)^3 m^3$. Nonzero $m$ exists
when:

$$
\beta zJ > 1 \implies T_c^{\text{MF} = \frac{zJ}{k_B}}
$$

### 12.3 Exact Solution: 2D Ising Model (Onsager, 1944)

Onsager's exact solution for the square lattice gives:

$$
T_c = \frac{2J}{k_B \ln(1 + \sqrt{2})} \approx \frac{2.269J}{k_B}
$$

The spontaneous magnetization below $T_c$:

$$
m = \left[1 - \sinh^{-4}(2\beta_c J)\right]^{1/8}, \quad T < T_c
$$

The specific [heat](/glossary/) diverges logarithmically at $T_c$:

$$
C \sim -A\ln|T - T_c|
$$

<details>
<summary>Worked Example 12.1: Mean-Field $T_c$ for Different Lattices</summary>

For $J = 1$ (in units of $k_B$):

<div class="table-wrap">

| Lattice      | $z$ | $T_c^{\text{MF}}$ |
| ------------ | --- | ----------------- |
| Linear chain | 2   | 2                 |
| Square       | 4   | 4                 |
| Simple cubic | 6   | 6                 |
| BCC          | 8   | 8                 |
| FCC          | 12  | 12                |

</div>

Compare with the exact $T_c$: 1D has no transition, 2D square has
$T_c \approx 2.269$3D (numerical) $T_c \approx 4.51$. Mean-field overestimates $T_c$ in all cases,
with the error decreasing as $z$ (dimensionality) increases.

</details>

<details>
<summary>Worked Example 12.2: 1D Ising Free Energy</summary>

For the 1D Ising model with $h = 0$ The transfer matrix eigenvalues are:

$$
\lambda_\pm = e^{\beta J} \pm e^{-\beta J}
$$

The free energy per spin in the thermodynamic limit:

$$
f = -k_B T \ln\lambda_+ = -k_B T \ln\!\left(2\cosh\frac{J}{k_B T}\right)
$$

The internal energy per spin:

$$
u = -\frac{\partial \ln\lambda_+}{\partial \beta} = -J\tanh\frac{J}{k_B T}
$$

The specific heat:

$$
c = \frac{\partial u}{\partial T} = \frac{J^2}{k_B T^2}\text{sech}^2\!\left(\frac{J}{k_B T}\right)
$$

This is a smooth function with no singularity, confirming no phase transition in 1D.

</details>

### 12.4 Critical Exponents and Scaling

Near the critical temperature, physical quantities follow [power](/glossary/)-law behaviour characterised by
**critical exponents**:

$$
m \sim (T_c - T)^{\beta}, \quad T < T_c
$$
$$
\chi \sim |T - T_c|^{-\gamma}, \quad C \sim |T - T_c|^{-\alpha}
$$
$$
\xi \sim |T - T_c|^{-\nu}
$$

Where $m$ is magnetisation, $\chi$ is susceptibility, $C$ is specific heat, and $\xi$ is the
correlation length.

**Mean-field values:** $\beta = 1/2$, $\gamma = 1$, $\alpha = 0$ (jump), $\nu = 1/2$.

**2D Ising exact values:** $\beta = 1/8$, $\gamma = 7/4$, $\alpha = 0$ (log), $\nu = 1$.

Mean-field theory is exact above the upper critical dimension ($d > 4$) but gives incorrect exponents
for $d < 4$. The exponents depend only on dimensionality and symmetry, not on microscopic details
- a property called **universality**.

### 12.5 Key Relationships

<div class="table-wrap">

| Quantity | Mean-Field Theory | 2D Ising (Exact) | 3D Ising (Numerical) |
| -------- | ----------------- | ------------------ | ---------------------- |
| $T_c$ (square lattice, $J=1$) | 4 | 2.269 | ~4.51 |
| $\beta$ | 1/2 | 1/8 | ~0.326 |
| $\gamma$ | 1 | 7/4 | ~1.237 |
| $\alpha$ | 0 (jump) | 0 (log) | ~0.110 |
| $\nu$ | 1/2 | 1 | ~0.630 |

</div>

### 12.6 Applications

**Magnetic materials.** The Ising model captures the essential physics of ferromagnetic phase
transitions. The spontaneous magnetisation below $T_c$ corresponds to permanent magnetisation in
ferromagnets like iron and nickel.

**Binary alloys.** Replacing spin up/down with atom types A/B, the Ising model describes
order-disorder transitions in alloys (e.g., brass, CuZn). The coupling $J$ represents the energy
preference for unlike neighbours.

**Lattice gases.** Mapping $\sigma_i = \pm 1$ to occupation numbers $n_i = (1 + \sigma_i)/2$
gives a model of fluid adsorption on surfaces, where the critical point corresponds to the liquid-gas
critical point.

**Neural networks.** The Hopfield model of associative memory is formally equivalent to an Ising
model with random couplings, where stored memories correspond to ground states.

## Intuition

The Ising model is the simplest system that shows how local interactions create global order. Each spin is like a person who copies their neighbors' opinions. Below the critical temperature, the copying wins and everyone aligns. Above it, thermal noise randomizes opinions. Mean-field theory assumes each spin sees only the average behavior of its neighbors, like a voter influenced by the national mood rather than individual neighbors. This approximation ignores fluctuations but captures the essential physics: a phase transition occurs when the coupling strength overcomes thermal disorder.

## Common Mistakes

**Mistake 1: Assuming mean-field theory is exact in all dimensions**
Mean-field theory overestimates the critical temperature and gives incorrect critical exponents for dimensions below the upper critical dimension ($d < 4$). For the 2D Ising model, mean-field theory predicts $T_c = 4J/k_B$ while the exact Onsager solution gives $T_c \approx 2.269J/k_B$. The approximation improves as dimensionality increases because each spin has more neighbors, making the mean-field assumption more accurate.

**Mistake 2: Confusing the partition function of the 1D Ising model with a phase transition**
The 1D Ising model has no phase transition at any finite temperature. The transfer matrix eigenvalues $\lambda_+$ and $\lambda_-$ are always distinct for $T > 0$, so the free energy is analytic. Students sometimes mistake the mathematical structure of the transfer matrix for evidence of a phase transition, but the free energy has no singularity.

**Mistake 3: Assuming critical exponents depend on microscopic details**
Critical exponents are universal: they depend only on the dimensionality of the system and the symmetry of the order parameter, not on the coupling constant $J$ or lattice structure. This universality means that the 2D Ising model on a square lattice and on a triangular lattice have the same critical exponents despite different microscopic Hamiltonians.

**Quick check (v1.2 ladder).**

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) Write the Ising Hamiltonian and explain each symbol's role: what $J > 0$ versus $J < 0$ chooses, and what $h$ drives.
2. (M) Use the transfer matrix to evaluate the periodic 1D chain's partition function, and derive the model's verdict that no phase transition exists at any $T > 0$.
3. (M) Derive Weiss's decoupling $\sigma_i \sigma_j \to \sigma_i \langle \sigma_j \rangle + \langle \sigma_i \rangle \sigma_j - \langle \sigma_i \rangle \langle \sigma_j \rangle$ by adding and subtracting $\langle \sigma_i \rangle \langle \sigma_j \rangle$, and state the physical picture it trades exactness for.
4. (M) From the decoupled Hamiltonian, derive the self-consistency equation $m = \tanh[\beta (zJm + h)]$ at $h = 0$, and explain why $m = 0$ is always a solution.
5. (H) Trap: "Mean-field gives $T_c^{\text{MF}} = zJ/k_B$ while the exact 2D answer is $2/\ln(1+\sqrt{2})\,J/k_B$, so mean-field is a crude overestimate to be discarded." Diagnose the two things this reading gets wrong.
6. (M) Verify that the small-$m$ expansion $m \approx \beta zJm - (\beta zJ)^3 m^3/3$ locates $T_c^{\text{MF}}$: show the nonzero solution appears only when $\beta zJ > 1$.
7. (H) Compute the mean-field exponents from the expansions near $T_c^{\text{MF}}$, set them against the exact 2D Ising values, and decide which exponent's failure is the largest and why.
8. (H) State the universality claim precisely, and use it to decide what two different ferromagnets can and cannot change about each other's critical exponents.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: ask in which spatial dimensions the critical fluctuations are
weak enough for mean-field to be exact, and what happens to the
fluctuations as $d \to 4$ from below.

Slot 8: the claim has two coordinates, dimensionality and symmetry;
microscopic details are precisely the coordinates it does not list.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\mathcal{H} = -J \sum_{\langle i,j \rangle} \sigma_i \sigma_j - h \sum_i \sigma_i$ with $\sigma_i \in {-1, +1}$: the $J$ term rewards aligned neighbours ($J > 0$ ferromagnetic, $J < 0$ antiferromagnetic) and $h$ is the external field biasing spins one way. The tempting shortcut is replacing every spin by the mean field and calling it exact; the error is that fluctuations are the mechanism of the transition, and mean field gets the critical exponents wrong in low dimensions. **2.** $Z = \mathrm{Tr}\, \mathbf{T}^N = \lambda_+^N + \lambda_-^N$ with $\mathbf{T}$ the 2 by 2 bond matrix; in the thermodynamic limit $Z = \lambda_+^N$. The verdict: solving $m = \tanh(\beta h)$ at $h \to 0^+$ gives $m = 0$ for every finite $T$, so the 1D chain never orders: thermal fluctuations destroy long-range order in one dimension at any nonzero temperature. **3.** Add and subtract the product: $\sigma_i\sigma_j = \sigma_i\langle\sigma_j\rangle + \langle\sigma_i\rangle\sigma_j - \langle\sigma_i\rangle\langle\sigma_j\rangle + (\sigma_i - \langle\sigma_i\rangle)(\sigma_j - \langle\sigma_j\rangle)$. The decoupling drops the last (fluctuation) term: each spin now interacts with the field created by the *average*, not with individual neighbours. The trade: fluctuations vanish, correlations die, and the exponents become classical. **4.** Under the decoupling every spin feels $h_\text{eff} = h + zJm$, so $m = \tanh[\beta(zJm + h)]$; at $h = 0$, $m = 0$ solves it because $\tanh(0) = 0$: the paramagnetic solution exists at every temperature, and the question is only whether an ordered solution also exists. **5.** Wrong twice. First, mean-field is *exact* above the upper critical dimension $d_c = 4$: the discarded fluctuations are weak when each spin has many neighbours, so the "overestimate" is a theorem in high dimensions, not an approximation to apologise for. Second, the quantitative failure concentrates in the exponents ($\beta = 1/2$ against $1/8$; $\gamma = 1$ against $7/4$): what mean-field gets wrong is the *size* of fluctuations near $T_c$, and that is where the real physics of low dimensions lives. The right reading: keep mean-field as the $d > 4$ truth and the fluctuation corrections as the low-dimensional story. **6.** For $\beta zJm < 1$ the linear term dominates and only $m = 0$ solves $m = \tanh(\beta zJm)$; for $\beta zJm > 1$ the linear coefficient exceeds unity and a nonzero fixed point appears continuously, so $T_c^{\text{MF}} = zJ/k_B$ is exactly where the expansion's coefficient passes through one: the transition is the loss of stability of the paramagnetic solution. **7.** From $m \propto (T_c - T)^{1/2}$: $\beta^{\text{MF}} = 1/2$; from the susceptibility's divergence $\gamma^{\text{MF}} = 1$; from the specific heat's jump $\alpha^{\text{MF}} = 0$; from the correlation length $\nu^{\text{MF}} = 1/2$. Onsager's exact values: $\beta = 1/8$, $\gamma = 7/4$, $\nu = 1$. The largest failure is $\beta$: the order parameter's approach to zero is four times slower than mean-field claims, because critical fluctuations (droplets of flipped spins at every scale, M5's opalescence) eat most of the ordered moment. **8.** Universality: the critical exponents depend only on the dimension of space and the symmetry of the order parameter, not on lattice structure, coupling constants, or microscopic chemistry. So iron and a nearest-neighbour Ising lattice on different geometries share exponents (same symmetry class), while changing the symmetry class (Ising to XY to Heisenberg) moves them. What two ferromagnets cannot change about each other: their shared exponents; what they can: their $T_c$, their $\gamma$-amplitudes, and everything away from the critical point.

The trap is discarding mean field as a crude overestimate: the
mistake is that above the upper critical dimension it is exact, and
its real failure is quantitative, concentrated in the critical
exponents that low-dimensional fluctuations drive away from the
classical values.

</div>
</details>

:::

## Cross-References

- [Thermodynamic Response Functions](/2-thermal-physics/thermodynamic-response-functions/) -- The susceptibility and specific heat divergences near $T_c$ are examples of the response functions analysed in that chapter.
- [Irreversible Thermodynamics and Fluctuations](/2-thermal-physics/irreversible-thermodynamics-and-fluctuations/) -- The fluctuation-dissipation theorem connects the susceptibility divergence to spin fluctuations near criticality.
- [The Debye Model of Solids](/2-thermal-physics/the-debye-model-of-solids/) -- The lattice dynamics and phonon spectrum of solids provide the microscopic foundation for understanding spin-phonon coupling in magnetic materials.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/fermi-gas-at-finite-temperature/)
