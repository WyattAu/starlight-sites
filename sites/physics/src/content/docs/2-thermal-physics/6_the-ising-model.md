---

date: 2026-07-23T21:57:32+01:00
title: "The Ising Model"
tags:
  - Physics
  - University
description: 'The is the simplest model of a phase transition. On a lattice of sites, each site has a spin variable . The Hamiltonian is'
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "6_the Ising Model", "url": "https://physics.wyattau.com/2-thermal-physics/6_the-ising-model"}]
}
</script>

**History.** Wilhelm Lenz proposed the model in 1920 and gave it to his doctoral student Ernst Ising, whose 1925 thesis solved the one-dimensional case and found no phase transition. The absence of a transition in 1D convinced many that the model was a dead end, until Rudolf Peierls's 1936 argument showed the 2D model must have a phase transition at low temperature, and Lars Onsager's 1948 solution of the 2D case in closed form became one of the most celebrated results in statistical mechanics.

**Ponder (attempt the counting).** Attempt to count the states of the 2D Ising model on a 10 by 10 lattice: how many configurations, and why does exact enumeration fail for even this modest system?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

2 spins per site, 100 sites: 2^100 configurations, about 10^30. Exhaustive enumeration at one configuration per nanosecond would take longer than the age of the universe. The counting failure is why approximations (mean field, Monte Carlo sampling) exist, and why the exactly solvable cases (1D, 2D zero field) are precious: Onsager's 2D solution is one of the monuments of the subject.

</div>
</details>

### 6.1 Definition

The **Ising model** is the simplest model of a phase transition. On a lattice of $N$ sites, each
site $i$ has a spin variable $s_i \in \{+1, -1\}$. The Hamiltonian is

$$
H = -J\sum_{\langle i,j\rangle} s_i s_j - h\sum_i s_i
$$

Where $J$ is the coupling constant, $\langle i,j\rangle$ denotes nearest-neighbour pairs, and $h$ is
an external magnetic field.

- $J > 0$: **ferromagnetic** (spins prefer to align).
- $J < 0$: **antiferromagnetic** (spins prefer to anti-align).

### 6.2 Exact Solution in One Dimension

**Theorem 6.1.** The 1D Ising model with $h = 0$ has no phase transition at any finite temperature.

_Proof (Transfer matrix method)._ Consider a chain of $N$ spins with periodic boundary conditions
($s_{N+1} = s_1$). The partition function is:

$$
Z = \sum_{\{s_i\}} \prod_{i=1}^{N} e^{\beta J s_i s_{i+1}}
$$

Define the **transfer matrix** $\mathbf{T}$ with elements
$T_{s_i, s_{i+1}} = e^{\beta J s_i s_{i+1}}$:

$$
\mathbf{T} = \begin{pmatrix} e^{\beta J} & e^{-\beta J} \\ e^{-\beta J} & e^{\beta J} \end{pmatrix}
$$

The partition function is $Z = \mathrm{Tr}(\mathbf{T}^N) = \lambda_+^N + \lambda_-^N$ where
$\lambda_\pm$ are the eigenvalues of $\mathbf{T}$:

$$
\lambda_\pm = e^{\beta J} \pm e^{-\beta J}
$$

In the thermodynamic limit ($N \to \infty$), $Z \approx \lambda_+^N$ and the free energy per spin
is:

$$
f = -k_BT \ln(e^{\beta J} + e^{-\beta J}) = -k_BT \ln(2\cosh\beta J)
$$

The magnetisation $m = -\partial f/\partial h|_{h=0} = 0$ for all $T > 0$ Confirming no spontaneous
magnetisation and hence no phase transition. $\blacksquare$

**Ponder (attempt the decoupling).** The Ising Hamiltonian couples neighbouring spins: H = -J sum s_i s_j. Attempt the mean-field decoupling: replace every neighbour's spin by its average m, and derive the self-consistency equation for m. What does the solution m = tanh(beta J z m) tell you at weak coupling?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The decoupling s_i s_j = m s_i + s_j m - m^2 gives each spin a mean field J z m acting on it, and self-consistency demands m = tanh(beta J z m). At weak coupling (beta J z < 1) the only solution is m = 0 (no magnetisation); above the critical coupling, nonzero solutions appear continuously: a phase transition in the simplest possible equation. The critical coupling separates the magnetised and unmagnetised phases, and the mean-field approximation is the entire theory's first rung.

</div>
</details>

### 6.3 Mean Field Theory

**Theorem 6.2 (Mean field approximation).** In mean field theory, each spin feels an effective field
due to its neighbours. Replacing $s_j$ by its average $\langle s_j \rangle = m$ in the Hamiltonian:

$$
H_{\mathrm{MF} = -Jz\, m\sum_i s_i - h\sum_i s_i}
$$

Where $z$ is the coordination number (number of nearest neighbours). Each spin behaves as if in an
effective field $h_{\mathrm{eff} = h + Jz\,m}$.

The self-consistency equation (mean field equation) is:

$$
m = \tanh\!\left(\frac{\beta(h + Jz\,m)}{k_B}\right) = \tanh\!\left(\frac{h + Jz\,m}{k_BT}\right)
$$

For $h = 0$: $m = \tanh(Jz\,m / k_BT)$.

**Critical temperature.** Expanding $\tanh x \approx x - x^3/3$ for small $x$:

$$
m = \frac{Jz\,m}{k_BT} - \frac{1}{3}\left(\frac{Jz\,m}{k_BT}\right)^3
$$

For $m \neq 0$ Dividing by $m$:

$$
1 = \frac{Jz}{k_BT_c} - \frac{1}{3}\left(\frac{Jz}{k_BT_c}\right)^3
$$

At $T = T_c$: $T_c = Jz/k_B$.

### 6.4 Critical Exponents

Near the critical point, thermodynamic quantities follow power laws:

$$
m \sim (T_c - T)^{1/\beta}, \quad \chi \sim |T - T_c|^{-\gamma}, \quad C \sim |T - T_c|^{-\alpha}
$$

Mean field theory predicts:

$$
\beta = \frac{1}{2}, \quad \gamma = 1, \quad \alpha = 0\ \text{(jump discontinuity)}
$$

These are the **classical** critical exponents. They are independent of the spatial dimension $d$
and the lattice structure --- a deficiency of mean field theory. Exact results and renormalisation
group calculations give dimension-dependent exponents that agree with experiment.

<div class="table-wrap">

| Exponent | Mean Field | 2D Ising | 3D Ising |
| -------- | ---------- | -------- | -------- |
| $\alpha$ | 0 (jump)   | 0 (log)  | 0.110    |
| $\beta$  | 1/2        | 1/8      | 0.326    |
| $\gamma$ | 1          | 7/4      | 1.237    |

</div>

### 6.5 Worked Example: Mean Field Theory for the 2D Square Lattice

**Problem.** For the 2D Ising model on a square lattice ($z = 4$), find $T_c$ in mean field theory
and compare with the exact result $k_BT_c / J = 2/\ln(1 + \sqrt{2}) \approx 2.269$.

<details>
<summary>Solution</summary>

Mean field: $T_c^{\mathrm{MF} = Jz/k_B = 4J/k_B}$ So $k_BT_c^{\mathrm{MF}/J = 4}$.

Exact (Onsager, 1944): $k_BT_c^{\mathrm{exact}/J = 2/\ln(1 + \sqrt{2}) \approx 2.269}$.

The mean field result overestimates $T_c$ by a factor of $4/2.269 \approx 1.76$. This is because
mean field theory overestimates the tendency toward ordering by neglecting thermal fluctuations. The
error is larger in lower dimensions where fluctuations are more important.

$\blacksquare$

</details>

### 6.6 Worked Example: Susceptibility above $T_c$

**Problem.** Calculate the magnetic susceptibility $\chi = \partial m/\partial h|_{h=0}$ above $T_c$
in mean field theory.

<details>
<summary>Solution</summary>

For small $h$ and $T > T_c$ Expand $m = \tanh(\beta(h + Jz\,m))$ to first order in $h$ and $m$:

$$
m \approx \beta(h + Jz\,m) = \frac{h}{k_BT} + \frac{Jz}{k_BT}m
$$

Solving for $m$:

$$
m = \frac{h/k_BT}{1 - Jz/(k_BT)} = \frac{h}{k_B(T - T_c)}
$$

$$
\chi = \frac{\partial m}{\partial h}\bigg|_{h=0} = \frac{1}{k_B(T - T_c)} \propto (T - T_c)^{-1}
$$

This gives the mean field critical exponent $\gamma = 1$. $\blacksquare$

</details>

### 6.7 Common Pitfalls

- Confusing the sign convention: $J > 0$ is ferromagnetic, not antiferromagnetic.
- Mean field theory overestimates $T_c$ because it ignores fluctuations. The error grows in lower
  dimensions.
- The 1D Ising model has no phase transition, but the 2D model does (Onsager, 1944). Do not
  generalise the 1D result to higher dimensions.
- Critical exponents are universal (depend only on dimension and symmetry), not on lattice details.

## Intuition

The Ising model is the simplest system showing how local interactions create global order. Each spin copies its neighbors' tendency, and below the critical temperature this copying wins, creating spontaneous magnetization. Mean-field theory averages over neighbors, ignoring fluctuations that become important near the critical point. The 1D model has no phase transition because any domain wall costs only finite energy. In 2D, Onsager's exact solution shows a phase transition exists. Critical exponents are universal because near the critical point, the correlation length diverges, making microscopic details irrelevant.

:::note[Quick check]

1. (E) Compute the partition function of a three-spin ring ($J > 0$, $h = 0$, $K = \beta J$) two ways: once by listing all $2^3 = 8$ configurations, once from $Z = \lambda_+^3 + \lambda_-^3$ with $\lambda_\pm = e^{K} \pm e^{-K}$. Show both routes give $Z = 2e^{3K} + 6e^{-K}$, and explain why the $\lambda_-$ term cannot be dropped at finite $N$.
2. (E) Using $m = \partial \ln \lambda_+ / \partial(\beta h)$ with $\lambda_+ = e^{\beta J} \cosh(\beta h) + \sqrt{e^{2\beta J} \sinh^2(\beta h) + e^{-2\beta J}}$, show that the one-dimensional chain has zero magnetisation at $h = 0$ for every finite temperature. Then find the trap: what happens if you take $\beta J \to \infty$ before $h \to 0$?
3. (M) Expand $m = \tanh(\beta z J m)$ at $h = 0$ to third order in $m$ and show that the nonzero branch obeys $m \approx \sqrt{3(T_c - T)/T_c}$ near the transition, where $T_c = zJ/k_B$. Why must the cubic term be kept when it is the smallest term in the expansion?
4. (M) Mean field assigns the one-dimensional chain ($z = 2$) a critical temperature $T_c = 2J/k_B$. Decide whether this prediction is inaccurate or qualitatively wrong, and state the lesson about which lattices mean field can be trusted on.
5. (M) A student argues: 'the mean-field overestimate on the square lattice ($4J$ against Onsager's $2.269J$) is an artefact of the crude decoupling, so a better trial ansatz should reproduce the exact exponents.' Decide whether refining the ansatz can fix the exponents, and identify the flawed step.
6. (M) Prove that $m = \tanh(\beta z J m)$ at $h = 0$ has a nonzero solution if and only if $\beta z J > 1$: use $\tanh x < x$ for $x > 0$ for one direction, and strict concavity of $g(m) = \tanh(\beta z J m) - m$ on $m > 0$ for the other.
7. (H) At $h = 0$ the eigenvalue ratio is $\lambda_-/\lambda_+ = \tanh(\beta J)$. Compute the relative error made by dropping $\lambda_-^N$ at $K = 1$, $N = 100$, and then show where in temperature the 1D transition was hiding all along.
8. (H) Linearise the self-consistency with a small field, $m = \tanh[\beta(zJm + h)]$, to derive the mean-field susceptibility above $T_c$. Then check the scaling relation $2\beta + \gamma = 2$ for both the mean-field exponents and Onsager's exact pair $\beta = 1/8$, $\gamma = 7/4$. What does the relation fix, and what does it leave open?


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** All-up and all-down each satisfy three bonds and give $e^{3K}$; the six single-flip states each break one bond and give $e^{-K}$. From the eigenvalues, $(a+b)^3 + (a-b)^3 = 2a^3 + 6ab^2 = 2e^{3K} + 6e^{-K}$. The $\lambda_-$ term is suppressed only by the ratio $(\tanh K)^N$: at finite $N$ it contributes, and dropping it is a thermodynamic-limit statement, not an identity. **2.** At $h = 0$ the $\cosh$ derivative vanishes and the $\sinh^2$ factor kills the square root's derivative, so $\partial \lambda_+/\partial(\beta h)|_0 = 0$: no spontaneous magnetisation at any finite $T$. The trap is the order of limits: $\beta J \to \infty$ first freezes the chain into magnetised ground states. The 1D transition sits exactly at $T = 0$, so the two limits do not commute. **3.** With $\tilde K = \beta z J = T_c/T$: $m \approx \tilde K m - \tilde K^3 m^3/3$, and the nontrivial branch satisfies $m^2 = 3(\tilde K - 1)/\tilde K^2 \to 3(T_c - T)/T_c$: exponent $\beta = 1/2$. The cubic term decides because at $T_c$ the linear coefficient passes through zero: the leading nonlinearity sets the solution's scale, and truncating earlier destroys the transition. **4.** Qualitatively wrong: the exact 1D answer is no transition at any positive temperature, so mean field invents an ordered phase that does not exist. The error shrinks as coordination grows, since each spin's local field is an average over $z$ neighbours with spread $1/\sqrt{z}$, and mean field's exponents become exact above four dimensions: trust it on high-connectivity lattices, not on chains. **5.** It cannot. The error is structural, not quantitative: below the upper critical dimension every single-site decoupling misses the critical fluctuations, so refining the ansatz moves amplitudes and $T_c$ while the exponents stay mean field's. The flawed step is treating the exponent mismatch as the same kind of error as the $T_c$ overestimate: exponents are universal, and mean field's are correct only for $d > 4$. **6.** If $\beta z J \le 1$: $\tanh(\beta z J m) \le \beta z J m \le m$ with equality only at $m = 0$, so no other root exists. If $\beta z J > 1$: $g(0) = 0$, $g'(0) = \beta z J - 1 > 0$, and $g''(m) = -2(\beta z J)^2 \mathrm{sech}^2(\beta z J m) \tanh(\beta z J m) < 0$ on $m > 0$, so the strictly concave $g$ rises above zero once and, since $g(1^-) = \tanh(\beta z J) - 1 < 0$, crosses back exactly once: the odd map gives the partner root $-m_*$. **7.** $(\tanh 1)^{100} \approx 1.4 \times 10^{-12}$: the correction dies exponentially in $N$ for every finite temperature. But $\tanh K \to 1$ as $K \to \infty$, so the eigenvalues become degenerate exactly at $T = 0$: the level crossing that in two dimensions happens at finite $T_c$ is pushed to the boundary $T = 0$ in one dimension. **8.** Linearising gives $m(1 - \beta z J) = \beta h$, so $\chi = \partial m/\partial h = 1/[k_B(T - T_c)]$: divergence with $\gamma = 1$. The relation holds for both pairs: $2(1/2) + 1 = 2$ and $2(1/8) + 7/4 = 2$. It constrains but does not determine: the exponents themselves are set by dimension and symmetry, which is the question the renormalisation group answers.

</div>
</details>

:::

## Cross-References

- **[Statistical Mechanics](/2-thermal-physics/2_statistical-mechanics/)**: The Ising model partition function is computed using the same statistical mechanics framework as the canonical ensemble.
- **[Phase Transitions](/2-thermal-physics/10_phase-transitions/)**: The Ising model exhibits a second-order phase transition with universal critical exponents described by Landau theory.
- **[The Laws of Thermodynamics](/2-thermal-physics/1_the-laws-of-thermodynamics/)**: The Ising model free energy minimisation at equilibrium follows from the second law of thermodynamics.

---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "2 Thermal Physics", "url": "https://physics.wyattau.com/2-thermal-physics"}, {"name": "6_the Ising Model", "url": "https://physics.wyattau.com/2-thermal-physics/6_the-ising-model"}]
}
</script>

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)

## Related in this track

- [Bose-Einstein Condensation](/2-thermal-physics/5_bose-einstein-condensation/)
- [Classical Limit and the Maxwell-Boltzmann Distribution](/2-thermal-physics/7_classical-limit-and-the-maxwell-boltzmann-distribution/)
- [Common Pitfalls](/2-thermal-physics/8_common-pitfalls/)
- [Fermi Gas at Finite Temperature](/2-thermal-physics/4_fermi-gas-at-finite-temperature/)
