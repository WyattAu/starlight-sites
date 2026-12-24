---
date: 2026-12-23T00:00:00+01:00
title: "Fractional Calculus: Derivatives and Integrals of Non-Integer Order"
tags:
  - University Maths
description: "Fractional calculus: the Riemann-Liouville fractional integral built on the Gamma function, the Riemann-Liouville versus Caputo derivative and why Caputo's initial conditions are the physical ones, the Laplace-transform route through the Mittag-Leffler function, the fractional relaxation equation worked in full, and the fractional Brownian motion connection that carries the theory into stochastic analysis."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "12 Graduate Analysis", "url": "https://mathematics.wyattau.com/12-graduate-analysis"}, {"name": "3_fractional-calculus", "url": "https://mathematics.wyattau.com/12-graduate-analysis/fractional-calculus"}]
}
</script>

[Differentiation](/glossary/) is an integer-order operation: $\mathrm{d}^n/\mathrm{d}x^n$ makes
sense for $n = 1, 2, 3, \dots$ and for nothing else, because each application is
defined by a [limit](/glossary/) of a difference quotient and there is no difference quotient
with "$n$ in it". Fractional calculus asks what it would take for the *order* to
become a continuous parameter, and answers by rebuilding the operator from
[integration](/glossary/) rather than from limits. The reward is a calculus whose solutions
remember their history, which is precisely what the applied world keeps asking
for: viscoelastic materials whose stress depends on the whole strain past,
diffusion in disordered media where particles linger and the [mean](/glossary/) square
displacement grows like a power rather than linearly, and control systems
tuned to fractional feedback.

The page builds the theory from one [integral](/glossary/). The Riemann-Liouville fractional
integral generalises repeated integration through the Gamma [function](/glossary/); two
competing fractional derivatives, Riemann-Liouville and Caputo, differ only in
the order two operations are composed, and that order decides which initial
conditions an initial value problem can carry. The Laplace transform turns the
whole subject into algebra, at the price of inverting transforms through the
Mittag-Leffler function, the fractional exponential; and a worked relaxation
equation displays the memory signature every application shares. The closing
section meets the same power kernel again in
[stochastic analysis](/14-graduate-stochastic-analysis/ito-integration-and-formula/),
as the filter that turns Brownian motion into fractional Brownian motion.

## Intuition

Integration smooths and remembers; differentiation localises and forgets.
Iterated integration compresses into one kernel: $n$ integrations over $[0,t]$
equal a single convolution with the kernel $(t-\tau)^{n-1}/(n-1)!$. That
factorial is the Gamma function in disguise, and the Gamma function is defined
for every positive real order, not just integers. Replacing $(n-1)!$ by
$\Gamma(\alpha)$ and $(n-1)$ by $\alpha-1$ produces the Riemann-Liouville
fractional integral $I^\alpha$: integration, to any real order, with the
integer case recovered exactly and the semigroup law $I^\alpha I^\beta =
I^{\alpha+\beta}$ preserved by the Beta-function identity.

The memory story is in the kernel. Ordinary dynamics are Markovian: the ODE
$u' = -\lambda u$ needs only the current state to continue, because the
[derivative](/glossary/) looks at an infinitesimal neighbourhood of the present. The
fractional equation replaces that local probe with a weighted average over the
entire past, weighted by $(t-\tau)^{\alpha-1}$: recent times count most, but
nothing is ever completely forgotten. A "fractional derivative" is then a
derivative-like operator built from this averaging kernel, and every anomaly
the applications report, power-law decay, long-range correlations, ageing, is
the kernel speaking.

## 1. The Riemann-Liouville fractional integral

**Definition.** The **Gamma function** is
$\Gamma(\alpha) = \int_0^\infty e^{-x} x^{\alpha-1}\,\mathrm{d}x$ for
$\alpha > 0$, the function satisfying $\Gamma(n) = (n-1)!$ on the integers and
$\Gamma(\alpha+1) = \alpha\,\Gamma(\alpha)$ in general. For $f$ integrable on
$[0,t]$ and $\alpha > 0$, the **Riemann-Liouville fractional integral** is

$$
I^\alpha f(t) = \frac{1}{\Gamma(\alpha)} \int_0^t (t-\tau)^{\alpha-1} f(\tau)\,\mathrm{d}\tau.
$$

The normalising constant is chosen so that $I^1 f$ is the ordinary integral
(the kernel is $1$ and $\Gamma(1) = 1$), and so that the semigroup law below
holds with no correction factor.

**Proposition (monomials).** For $\beta > -1$ and $\alpha > 0$,

$$
I^\alpha\, t^\beta = \frac{\Gamma(\beta+1)}{\Gamma(\beta+\alpha+1)}\, t^{\beta+\alpha}.
$$

*Proof.* Substitute $\tau = tu$, so $\mathrm{d}\tau = t\,\mathrm{d}u$ and the
kernel scales as $(t - \tau)^{\alpha-1} = t^{\alpha-1} (1-u)^{\alpha-1}$:

$$
I^\alpha\, t^\beta = \frac{t^{\alpha+\beta}}{\Gamma(\alpha)}
\int_0^1 u^{\alpha-1} (1-u)^\beta\,\mathrm{d}u
= \frac{t^{\alpha+\beta}}{\Gamma(\alpha)}\, B(\alpha, \beta+1),
$$

where $B$ is the Beta function, and Euler's identity
$B(\alpha, \beta+1) = \Gamma(\alpha)\,\Gamma(\beta+1)/\Gamma(\alpha+\beta+1)$
cancels the prefactor and leaves the claim. $\blacksquare$

Two consequences carry the page. Setting $\alpha = n$ integer recovers the
$n$-fold [antiderivative](/glossary/) exactly, since $\Gamma(\beta+1)/\Gamma(\beta+n+1)
= \beta!/(\beta+n)!$ on integers: the definition interpolates the classical
one, it does not replace it. And applied to a constant, $I^\alpha 1 =
t^\alpha/\Gamma(\alpha+1)$: fractional integration does not preserve
constants, the first hint that constants will discriminate between the two
derivatives below.

**Proposition (semigroup).** For $\alpha, \beta > 0$,
$I^\alpha I^\beta = I^{\alpha+\beta}$; in particular $I^\alpha$ is injective
and invertible on its range.

*Proof.* By Fubini (Tonelli applies; the kernel is non-negative for
non-negative $f$, and absolute integrability suffices in general),

$$
I^\alpha I^\beta f(t)
= \frac{1}{\Gamma(\alpha)\Gamma(\beta)} \int_0^t f(\tau)
\int_\tau^t (t-s)^{\alpha-1} (s-\tau)^{\beta-1}\,\mathrm{d}s\,\mathrm{d}\tau,
$$

and the inner integral becomes
$(t-\tau)^{\alpha+\beta-1} B(\alpha,\beta)
= \Gamma(\alpha)\Gamma(\beta)\,(t-\tau)^{\alpha+\beta-1}/\Gamma(\alpha+\beta)$
by the same substitution as above. The Gammas cancel and the result is
$I^{\alpha+\beta} f(t)$. Injectivity follows because
$I^{\alpha} I^{1-\alpha} = I^1$ is the ordinary integral, which is injective
with the right initial condition. $\blacksquare$

## 2. Two derivatives: Riemann-Liouville and Caputo

There is no canonical fractional derivative. The semigroup law determines
$I^\alpha$, but "the inverse of $I^\alpha$" is not unique, since $I^\alpha$
loses one initial condition and different recoveries of it give different
operators. Two conventions dominate applied work, both for $0 < \alpha < 1$:

$$
D_{\mathrm{RL}}^\alpha f = \frac{\mathrm{d}}{\mathrm{d}t}\, I^{1-\alpha} f,
\qquad
D_{\mathrm{C}}^\alpha f = I^{1-\alpha}\, f' = \frac{1}{\Gamma(1-\alpha)}
\int_0^t (t-\tau)^{-\alpha} f'(\tau)\,\mathrm{d}\tau.
$$

Riemann-Liouville integrates first and differentiates second; Caputo
differentiates first and integrates second. The operators agree up to one
boundary term, and the boundary term is where initial conditions live.

**Proposition (constants discriminate).** $D_{\mathrm{C}}^\alpha c = 0$ for
every constant $c$, while $D_{\mathrm{RL}}^\alpha c = c\, t^{-\alpha}/\Gamma(1-\alpha) \neq 0$.

*Proof.* The Caputo integral carries $f'$, which vanishes pointwise on
constants, so $D_{\mathrm{C}}^\alpha c = 0$ immediately. For
Riemann-Liouville, apply the monomial proposition to
$I^{1-\alpha} c = c\, t^{1-\alpha}/\Gamma(2-\alpha)$ and differentiate:
$\mathrm{d}/\mathrm{d}t\, t^{1-\alpha} = (1-\alpha) t^{-\alpha}$, and
$(1-\alpha)/\Gamma(2-\alpha) = 1/\Gamma(1-\alpha)$ by the functional
equation. $\blacksquare$

**Proposition (comparison).** For smooth $f$ and $0 < \alpha < 1$,

$$
D_{\mathrm{RL}}^\alpha f = D_{\mathrm{C}}^\alpha f + f(0)\, \frac{t^{-\alpha}}{\Gamma(1-\alpha)}.
$$

*Proof.* Split $f = (f - f(0)) + f(0)$. The first summand vanishes at the
origin, so $I^{1-\alpha}(f - f(0)) = I^{2-\alpha} f'$ by the semigroup law
applied to $I^1 f' = f - f(0)$, and differentiating the outer
$I^1$-slice gives $D_{\mathrm{RL}}^\alpha (f - f(0)) = I^{1-\alpha} f' =
D_{\mathrm{C}}^\alpha f$. The second summand contributes the constant case of
the previous proposition. $\blacksquare$

**Why Caputo carries the physical initial conditions.** Take Laplace
transforms of both, for $0 < \alpha < 1$:

$$
\mathcal{L}\{D_{\mathrm{C}}^\alpha f\} = s^\alpha F(s) - s^{\alpha-1} f(0),
\qquad
\mathcal{L}\{D_{\mathrm{RL}}^\alpha f\} = s^\alpha F(s) - \big[I^{1-\alpha} f\big](0^+).
$$

The Caputo transform needs exactly $f(0)$: the number a thermometer, a strain
gauge, or a voltmeter reports at time zero. The Riemann-Liouville transform
instead needs the fractional integral datum $\lim_{t \to 0^+} I^{1-\alpha}f$,
a weighted average of the solution over its earliest behaviour, a functional
of memory rather than a state [variable](/glossary/); no experiment isolates it directly.
Combined with the constant proposition, the physics is unambiguous: in a
Caputo model a constant state is an equilibrium, as every relaxation
experiment demands, while a Riemann-Liouville model assigns a singular
$t^{-\alpha}$ output to rest itself. Every initial value problem posed
against laboratory data is therefore written with Caputo derivatives, and
the Riemann-Liouville derivative is the analyst's object: the cleaner
algebraic inverse of $I^\alpha$, with initial data expressed in its own
fractional language.

**Quick check (v1.4 ladder).**

:::note[Quick check]

1. (E) Compute $I^{1/2}$ applied to the constant function $1$, and explain why fractional integration does not preserve constants.
2. (E) Apply the monomial proposition to $t^3$ with $\alpha = 1$, and confirm the ordinary antiderivative falls out of the Gamma ratio.
3. (M) Show $I^\alpha I^\beta = I^{\alpha+\beta}$ directly from the definitions, naming where Fubini enters and which identity evaluates the inner integral.
4. (M) Compute both $D_{\mathrm{C}}^{1/2} c$ and $D_{\mathrm{RL}}^{1/2} c$ for a constant $c$, and say what each value implies about whether rest is an equilibrium.
5. (M) Prove the comparison identity by splitting $f$ into $(f - f(0))$ plus a constant, tracking which summand each derivative sees.
6. (E) Name the initial datum each derivative's Laplace transform demands, and explain why one of them is not something an instrument can read off at $t = 0$.
7. (H) An IVP is given as $D_{\mathrm{C}}^{1/2} u = -\lambda u$ with $u(0) = 2$. Rewrite it as an equivalent Riemann-Liouville problem, and identify where the datum $2$ migrates.
8. (H) Critique the proposal: "the power rule $D^\alpha t = t^{1-\alpha}/\Gamma(2-\alpha)$ defines the fractional derivative; the rest follows by linearity."

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 7)</summary>
<div class="wn-spoiler-body">

Slot 5: only the summand that vanishes at the origin can be pushed through
the semigroup law; the leftover constant is handled by the monomial
proposition on $I^{1-\alpha} 1$.

Slot 7: use the comparison identity to move the Caputo datum to the other
side of the equation; look at what appears on the right-hand side and what
the RL datum slot then holds.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\frac{1}{\Gamma(1/2)} \int_0^t (t-\tau)^{-1/2}\,\mathrm{d}\tau = \frac{2}{\sqrt{\pi}}\, t^{1/2}$, using the substitution $\tau = tu$ or the monomial proposition with $\beta = 0$. The output grows like $\sqrt{t}$ rather than staying put, so constants are not fixed points: fractional integration carries a kernel with dimensions of time, and its action on any input decays or grows with the observation window.

**2.** The ratio is $\Gamma(4)/\Gamma(5) = 3!/4! = 1/4$, so $I^1 t^3 = t^4/4$, which is precisely the ordinary antiderivative vanishing at the origin. The integer case landing exactly on the classical operator is the consistency test every proposed fractional order must pass, and here it does so without an approximation.

**3.** Swap the order of the two integrals over the triangle $0 \leq \tau \leq s \leq t$ (Fubini; the kernel is non-negative, so Tonelli justifies the swap even before integrability is checked). The inner $s$-integral becomes $(t-\tau)^{\alpha+\beta-1}$ times a Beta integral $B(\alpha, \beta)$, and Euler's product formula for $B$ collapses the two Gammas into the single normalising constant of order $\alpha + \beta$.

**4.** Caputo gives $0$: the integrand carries $f'$, which vanishes identically on constants. Riemann-Liouville gives $c\, t^{-1/2}/\sqrt{\pi}$: differentiating $I^{1/2} c = c\, t^{1/2}/\Gamma(3/2)$ produces a singular output. Under Caputo a constant state generates no evolution, which is what "rest is an equilibrium" means; under Riemann-Liouville the same state drives the system, so rest is not rest.

**5.** Write $f = g + f(0)$ with $g = f - f(0)$ vanishing at $0$. Then $I^{1-\alpha} g = I^{2-\alpha} f'$ by the semigroup law, and the outer derivative eats the $I^1$ slice, so the $g$-part of $D_{\mathrm{RL}}^\alpha f$ is exactly $I^{1-\alpha} f' = D_{\mathrm{C}}^\alpha f$. The constant part survives as $f(0)\,\mathrm{d}/\mathrm{d}t\,[t^{1-\alpha}/\Gamma(2-\alpha)] = f(0)\, t^{-\alpha}/\Gamma(1-\alpha)$, which is the whole discrepancy.

**6.** Caputo demands $f(0)$, the value an instrument reports at time zero. Riemann-Liouville demands $[I^{1-\alpha}f](0^+)$, a weighted integral over the solution's earliest stretch, a functional of its near-origin history. The first is a single reading; the second cannot be isolated by any instantaneous measurement, which is why laboratory-facing models are written in Caputo form.

**7.** By the comparison identity, $D_{\mathrm{RL}}^{1/2} u = D_{\mathrm{C}}^{1/2} u + 2 t^{-1/2}/\sqrt{\pi}$, so the equivalent problem is $D_{\mathrm{RL}}^{1/2} u = -\lambda u + 2 t^{-1/2}/\sqrt{\pi}$ with fractional datum $[I^{1/2}u](0^+) = 0$. The initial value does not stay in the data slot: it re-enters as a forcing term, and the fractional datum that replaces it is not $2$ but zero.

**8.** The tempting move treats a formula that happens to hold on one monomial as a definition of an operator, and that is flawed: the power rule fixes nothing about how $D^\alpha$ acts on sums, because a definition by linearity on monomials never closes on general functions without a density argument that several incompatible operators pass. The error is the assumption of uniqueness: Riemann-Liouville, Caputo, Grunwald-Letnikov and Riesz all extend the integer-order operator, and they disagree away from $\alpha \in \mathbb{N}$. Instead of choosing by the power rule, one chooses by the semigroup law, the transform behaviour, and the initial-value convention, which is exactly the material of this section.

</div>
</details>

:::

## 3. The Laplace-transform route and the Mittag-Leffler function

The Laplace transform demotes differentiation to multiplication: for the
integer order, $\mathcal{L}\{f'\} = sF(s) - f(0)$. Section 2's formulas show
the same demotion for fractional orders, with $s^\alpha$ in place of $s$. So
a linear fractional ODE becomes an algebraic equation in $s$-space, solved by
rearrangement, and the entire difficulty concentrates in one inversion
problem: what time-[domain](/glossary/) function has transform
$s^{\alpha-1}/(s^\alpha + \lambda)$? Exponentials will not do; the answer is
the subject's special function.

**Definition.** The **Mittag-Leffler function** is

$$
E_\alpha(z) = \sum_{k=0}^\infty \frac{z^k}{\Gamma(\alpha k + 1)}, \qquad \alpha > 0,
$$

an entire function of order $1/\alpha$. At $\alpha = 1$ the denominators are
$k!$ and $E_1(z) = e^z$: the Mittag-Leffler function interpolates the
exponential itself. The two-parameter family $E_{\alpha,\beta}(z) =
\sum_k z^k/\Gamma(\alpha k + \beta)$ handles the derivative cases, and the
quarter-order has a closed form, $E_{1/2}(z) = e^{z^2}\operatorname{erfc}(-z)$,
which is why the fractional half-order equations are the ones with classical
special-function solutions.

**Proposition (transform pair).** For $\lambda > 0$,

$$
\mathcal{L}\big\{E_\alpha(-\lambda t^\alpha)\big\} = \frac{s^{\alpha-1}}{s^\alpha + \lambda}.
$$

*Proof.* Transform the [series](/glossary/) term by term. Since
$\mathcal{L}\{t^{\alpha k}\} = \Gamma(\alpha k + 1)/s^{\alpha k + 1}$, every
Gamma denominator in the series cancels the Gamma delivered by the
transform:

$$
\mathcal{L}\{E_\alpha(-\lambda t^\alpha)\}
= \frac{1}{s} \sum_{k=0}^\infty \left(\frac{-\lambda}{s^\alpha}\right)^k
= \frac{1}{s} \cdot \frac{1}{1 + \lambda/s^\alpha}
= \frac{s^{\alpha-1}}{s^\alpha + \lambda},
$$

the geometric sum converging on the transform's own region. $\blacksquare$

The cancellation in that proof is the design: the $\Gamma(\alpha k + 1)$
sits in the series precisely so the transform becomes geometric. This is why
$E_\alpha$ deserves the name fractional exponential: in every linear
fractional ODE it plays the role $\exp$ plays in the integer-order theory,
appearing as the impulse response, the relaxation mode, and the fundamental
solution at once, and [the Laplace-transform
method](/5-ordinary-differential-equations/laplace-transforms/) transfers
unchanged once the pair above is on the shelf.

## 4. Worked example: the fractional relaxation equation

**Theorem.** For $0 < \alpha < 1$ and $\lambda > 0$, the initial value
problem

$$
D_{\mathrm{C}}^\alpha u(t) = -\lambda u(t), \qquad u(0) = u_0
$$

has the unique solution $u(t) = u_0\, E_\alpha(-\lambda t^\alpha)$.

*Proof.* Transform both sides with the Caputo formula from Section 2. Writing
$U(s)$ for the transform of $u$:

$$
s^\alpha U(s) - s^{\alpha-1} u_0 = -\lambda U(s),
$$

so $(s^\alpha + \lambda) U(s) = s^{\alpha-1} u_0$ and
$U(s) = u_0\, s^{\alpha-1}/(s^\alpha + \lambda)$. The transform pair of
Section 3 inverts this to $u(t) = u_0 E_\alpha(-\lambda t^\alpha)$; uniqueness
is the injectivity of the Laplace transform on functions of exponential
order. $\blacksquare$

The solution repays inspection at both ends. Near $t = 0$ the defining series
gives $E_\alpha(-\lambda t^\alpha) = 1 - \lambda t^\alpha/\Gamma(\alpha+1) +
O(t^{2\alpha})$, and since $t^\alpha \gg t$ for small $t$ when $\alpha < 1$,
the fractional solution initially drops *faster* than the exponential
$e^{-\lambda t}$. At large time the asymptotics reverse:
$E_\alpha(-x) \sim 1/(x\,\Gamma(1-\alpha))$ as $x \to \infty$, so

$$
u(t) \sim \frac{u_0}{\lambda\,\Gamma(1-\alpha)}\; t^{-\alpha},
$$

a power law with no characteristic timescale, where the exponential has long
been negligible. One curve, two regimes: fast initial relaxation inherited
from the local part of the kernel, then slow algebraic memory from its tail.
This crossover is what viscoelastic relaxation data look like, and it is why
the single parameter $\alpha$ fits spectra that a sum of exponentials can
only approximate with a distributed set of rates. At $\alpha = 1$ the whole
picture collapses to $E_1(-\lambda t) = e^{-\lambda t}$: the classical
[relaxation ODE](/5-ordinary-differential-equations/first-order-odes/) is
the endpoint of the family, Markovian because its kernel has shrunk to a
point mass.

## 5. What this theory buys

- **Anomalous diffusion.** Replacing $\partial_t$ by $D_{\mathrm{C}}^\alpha$
  in the heat equation gives subdiffusion, with mean square displacement
  growing as $t^\alpha$ instead of $t$: the transport signature of particles
  trapped in a disordered medium, and the equation solved by the same
  transform route as Section 4.
- **Viscoelasticity.** The spring-pot element, stress proportional to
  $D_{\mathrm{C}}^\alpha$ of strain, interpolates between Hooke's spring
  ($\alpha = 0$) and Newton's damper ($\alpha = 1$), and matches the power-law
  loss spectra real polymers exhibit where springs and dashpots in series do
  not.
- **Fractional powers of operators.** The [spectral
  theorem](/12-graduate-analysis/spectral-theory-of-self-adjoint-operators/)'
  functional calculus defines $A^\alpha$ for a positive self-adjoint operator
  by $A^\alpha = \int \lambda^\alpha\, \mathrm{d}P(\lambda)$: fractional
  calculus of functions lifts to fractional calculus of operators, and the
  Laplace/Poisson semigroups of PDE theory are its first consumers.
- **Control.** Fractional PID controllers gain a tuning parameter inside the
  integrator and differentiator blocks, buying phase margins near crossover
  that integer-order designs reach only with additional compensators.
- **Discretisation.** The Grunwald-Letnikov difference operator
  $\Delta^\alpha f(n) = \sum_k (-1)^k \binom{\alpha}{k} f(n-k)$, with
  generalised [binomial](/glossary/) coefficients $\binom{\alpha}{k}$ from Gamma ratios, is
  the difference face of the same theory and the [basis](/glossary/) of most numerical
  schemes for the equations above.

## 6. The stochastic connection: fractional Brownian motion

The same kernel closes the loop with [probability](/glossary/). Mandelbrot and Van Ness
(1968) define **fractional Brownian motion** with Hurst parameter $H \in
(0,1)$ as a Gamma-weighted stochastic convolution,

$$
B_H(t) = \frac{1}{\Gamma(H+1/2)} \int_{-\infty}^{t} \big[(t-s)^{H-1/2} - (-s)_+^{\,H-1/2}\big]\,\mathrm{d}B(s),
$$

the integral an [Itô integral](/14-graduate-stochastic-analysis/ito-integration-and-formula/)
against Brownian motion over the whole past. At $H = 1/2$ the kernel
collapses to the indicator of $(0,t)$ and $B_H$ is ordinary Brownian motion;
for $H \neq 1/2$ the power kernel persists, increments over disjoint
intervals acquire covariance of the sign of $H(2H-1)$ decaying like
$k^{2H-2}$, so $H > 1/2$ gives persistence and long-range dependence,
$H < 1/2$ anti-persistence, and neither case is Markovian or a semimartingale.
The construction is the Riemann-Liouville kernel acting as a filter on white
noise: fractional calculus is what the stochastic integral produces when
Brownian motion is pushed through a memory, and the deterministic power-law
tails of Section 4 and the statistical long memory of $B_H$ are one object
viewed from the two sides, a link the
[stochastic PDE page](/14-graduate-stochastic-analysis/stochastic-pdes-and-regularity-structures/)
exploits when it drives parabolic equations with rough noise.

**Quick check (v1.4 ladder).**

:::note[Quick check]

1. (E) Sum the Mittag-Leffler series at $\alpha = 1$ and identify the resulting function, then check that the transform pair degenerates to $\mathcal{L}\{e^{-\lambda t}\} = 1/(s+\lambda)$.
2. (M) Derive the transform pair for $E_\alpha(-\lambda t^\alpha)$ term by term, identifying the cancellation that makes the sum geometric.
3. (M) Assemble the solution of $D_{\mathrm{C}}^{3/4} u = -u$, $u(0) = 5$, and evaluate both its initial value and the constant in its late-time $t^{-3/4}$ tail.
4. (H) Show from the defining series that the relaxation solution starts by falling faster than $e^{-\lambda t}$, then prove its tail decays slower, and locate the crossover.
5. (M) A polymer model replaces Hooke's law with $\sigma = \mu\, D_{\mathrm{C}}^\alpha \varepsilon$. Explain why $\alpha = 0$ is a spring, $\alpha = 1$ is a damper, and what $\alpha \approx 1/2$ buys the modeller.
6. (E) For fractional Brownian motion, identify the Hurst parameter of ordinary Brownian motion and describe how increment [correlation](/glossary/) behaves when $H > 1/2$.
7. (M) Verify that at $H = 1/2$ the Mandelbrot-Van Ness kernel collapses to the indicator of $(0,t)$, and conclude that the construction returns Brownian motion itself.
8. (H) Critique the claim: "fractional Brownian motion is just Brownian motion run on a different clock, since the increments are Gaussian in both cases."

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: the series is a [polynomial](/glossary/)-like expansion at the origin; the tail is
governed by a different expansion altogether, in inverse powers. Compare the
first nontrivial term of each with the exponential's own series.

Slot 8: Gaussian margins do not determine a process. Ask which joint
distributions differ between the two processes, and which structural
properties (independent increments, Markov property) each retains.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** With $\alpha = 1$ the denominators are $\Gamma(k+1) = k!$, so the series is $\sum z^k/k! = e^z$, and the pair becomes $s^{0}/(s + \lambda) = 1/(s+\lambda)$, exactly the classical exponential's transform. The whole family therefore hangs its consistency on the one case every analyst already owns.

**2.** The Laplace transform of the $k$-th term is $(-\lambda)^k/\Gamma(\alpha k + 1)$ times $\Gamma(\alpha k + 1)/s^{\alpha k + 1}$: the Gamma in the series cancels the Gamma the transform delivers, leaving $(-\lambda/s^\alpha)^k/s$. The sum is geometric with ratio $-\lambda/s^\alpha$, and closing it gives $s^{\alpha-1}/(s^\alpha + \lambda)$ on the region of [convergence](/glossary/).

**3.** The solution is $u(t) = 5\, E_{3/4}(-t^{3/4})$; at the origin $E_{3/4}(0) = 1$ regardless of order, so $u(0) = 5$ as required. The algebraic expansion gives $E_{3/4}(-x) \sim 1/(x\,\Gamma(1/4))$, hence $u(t) \sim 5/(\Gamma(1/4)\, t^{3/4})$: the tail constant is $5/\Gamma(1/4)$, and no timescale appears in it.

**4.** The series gives $E_\alpha(-\lambda t^\alpha) = 1 - \lambda t^\alpha/\Gamma(\alpha+1) + O(t^{2\alpha})$, and since $t^\alpha \geq t$ near the origin for $\alpha \leq 1$ with strict [inequality](/glossary/) when $\alpha < 1$, the fractional curve initially sits below the exponential. At infinity the expansion in inverse powers yields $u(t) \sim u_0/(\lambda \Gamma(1-\alpha) t^\alpha)$, while $e^{-\lambda t}$ is smaller than any power: the tail crosses above it. The crossover happens where the two curves meet, at a time that depends on $\lambda$ and $\alpha$ jointly, and no single rate describes both regimes.

**5.** At $\alpha = 0$ the derivative is the identity, so $\sigma = \mu\varepsilon$: force proportional to displacement, a spring. At $\alpha = 1$ it is $\sigma = \mu\,\mathrm{d}\varepsilon/\mathrm{d}t$: force proportional to strain rate, a Newtonian damper. Intermediate $\alpha$ gives a power-law loss spectrum between the flat and the $1/\omega$ extremes, which is what broadband polymer data show and what assemblies of springs and dashpots approximate only by infinite networks.

**6.** Ordinary Brownian motion is the case $H = 1/2$, where increments over disjoint intervals are independent and everything is memoryless. For $H > 1/2$ the covariance of increments separated by $k$ steps decays like $k^{2H-2}$ with a positive sign: slow, persistent dependence whose correlation sum diverges for $H > 1/2$, the long-range-dependence regime.

**7.** At $H = 1/2$ the [exponent](/glossary/) $H - 1/2$ is zero, so $(t-s)^0$ and $(-s)_+^0$ are both $1$ and cancel identically for $s < 0$, while for $0 < s < t$ the kernel is $1$: the filter is $\int_0^t \mathrm{d}B(s) = B(t) - B(0)$, ordinary Brownian motion by definition. The construction degrades to the classical object at the one parameter value where memory vanishes.

**8.** The claim is flawed at the joint level: matching one-dimensional Gaussian margins is trivial, since both processes are Gaussian, but fractional Brownian motion's increments are correlated for $H \neq 1/2$, so its finite-dimensional distributions differ from Brownian motion's, not merely its clock. The trap is forgetting what Gaussianity does not buy: no independent increments, no Markov property, no semimartingale structure. Instead of a time change, the Mandelbrot-Van Ness construction is a fractional integral of white noise, so the fractional calculus of this page is exactly the mechanism the naive reading erases.

</div>
</details>

:::

## Common Pitfalls

- **Treating "the" fractional derivative as one object.** Riemann-Liouville,
  Caputo, Grunwald-Letnikov, Riesz and Hadamard all extend the integer-order
  operator and disagree off the integers; they differ by boundary terms,
  kernels, or two-sidedness. State the convention before computing, because
  transforms and initial conditions are convention-dependent.
- **Expecting $D_{\mathrm{RL}}^\alpha$ of a constant to vanish.** Only the
  Caputo derivative kills constants; the Riemann-Liouville derivative answers
  with a singular $t^{-\alpha}$ profile. Mixing the two conventions inside
  one calculation silently changes both the equation and its data.
- **Using the ordinary [chain rule](/glossary/) or Leibniz rule.** Neither survives: the
  product rule becomes an infinite series of fractional terms, and
  $D^\alpha f(g)$ has no closed form in general. Fractional calculus is not a
  notational reskin of ordinary calculus; its algebra is genuinely thinner.
- **Reading $E_\alpha$ as a rescaled exponential.** The Mittag-Leffler
  function decays algebraically, carries zeros in the left half-plane, and is
  completely monotone on the negative axis, so exponential asymptotics give
  the wrong tail by an unbounded margin.
- **Feared singularity in the kernel.** The factor $(t-\tau)^{\alpha-1}$
  blows up at $\tau = t$ for $\alpha < 1$, but it is integrable, and the
  $1/\Gamma(\alpha)$ normalisation is exactly what makes the operator well
  defined and the semigroup law clean.
- **Interchanging the two initial-value conventions.** A Caputo problem with
  $u(0) = u_0$ is not a Riemann-Liouville problem with the same datum: the
  fractional datum slot holds a different functional, and the equivalent
  problem carries an extra forcing term, as the quick check above computed.

## Cross-References

- **[Spectral Theory of Self-Adjoint Operators](/12-graduate-analysis/spectral-theory-of-self-adjoint-operators/)**; the functional calculus that lifts $t^\alpha$ to operator powers $A^\alpha$.
- **[Stochastic Calculus: Itô Integration and the Itô Formula](/14-graduate-stochastic-analysis/ito-integration-and-formula/)**; the integral driving the fractional Brownian motion construction in Section 6.
- **[Stochastic PDEs: Multiplicative Noise and Regularity Structures](/14-graduate-stochastic-analysis/stochastic-pdes-and-regularity-structures/)**; memory kernels and rough noise, the SPDE consumer of the same convolutions.
- **[Laplace Transforms](/5-ordinary-differential-equations/laplace-transforms/)**; the integer-order transform method this page extends, with $s^\alpha$ for $s$.
- **[Fubini and Tonelli Theorems](/10-measure-theory/fubini-and-tonelli-theorems/)**; the swap behind the semigroup proposition in Section 1.
- **[Measures](/10-measure-theory/measures/)**; the integral structure, convolution kernels and absolute [continuity](/glossary/) the construction rests on.
