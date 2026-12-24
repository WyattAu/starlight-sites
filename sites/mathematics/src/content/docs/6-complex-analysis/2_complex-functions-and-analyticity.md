---

date: 2026-07-23T21:57:32+01:00
title: Complex Functions and Analyticity
tags:
  - Mathematics
  - University
description: "Complex Functions and Analyticity: comprehensive educational content notes with precise definitions, worked examples, common pitfalls, and practice problems."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "6 Complex Analysis", "url": "https://mathematics.wyattau.com/6-complex-analysis"}, {"name": "2_complex Functions And Analyticity", "url": "https://mathematics.wyattau.com/6-complex-analysis/complex-functions-and-analyticity"}]
}
</script>

### 2.1 Complex Functions

A **complex [function](/glossary/)** is a function $f : D \subseteq \mathbb{C} \to \mathbb{C}$. We can write
$f(z) = u(x, y) + iv(x, y)$ where $z = x + iy$ and $u, v$ are real-valued functions.

**Example.** $f(z) = z^2 = (x + iy)^2 = (x^2 - y^2) + i(2xy)$. Here $u = x^2 - y^2$ and $v = 2xy$.

**Example.** $f(z) = \bar{z} = x - iy$. Here $u = x$ and $v = -y$.

**Example.** $f(z) = |z|^2 = x^2 + y^2$. Here $u = x^2 + y^2$ and $v = 0$.

### 2.2 Limits and Continuity

The [limit](/glossary/) $\lim_{z \to z_0} f(z) = L$ means: for every $\varepsilon \gt 0$ There exists
$\delta \gt 0$ Such that $0 \lt |z - z_0| \lt \delta$ implies $|f(z) - L| \lt \varepsilon$.

Unlike the real case, $z$ can approach $z_0$ from any direction in $\mathbb{C}$. This makes limits
more restrictive.

**Proposition 2.1.** $\lim_{z \to z_0} f(z) = L$ if and only if
$\lim_{(x,y) \to (x_0, y_0)} u(x, y) = a$ And $\lim_{(x,y) \to (x_0, y_0)} v(x, y) = b$ where
$L = a + bi$.

**Definition.** $f$ is **continuous** at $z_0$ if $\lim_{z \to z_0} f(z) = f(z_0)$.

<details>
<summary>Solution</summary>

**Problem.** Show that $\lim_{z \to 0} \frac{\bar{z}}{z}$ does not exist.

Let $z = re^{i\theta}$. Then $\frac{\bar{z}}{z} = e^{-2i\theta}$. As $z \to 0$ along different Rays
($\theta = 0, \pi/2, \pi/4$ Etc.), the ratio takes different values ($1, -1, -i$ Etc.). Since the
limit depends on the direction of approach, it does not exist.

**Problem.** Determine whether $f(z) = \frac{z^2 - 1}{z - 1}$ is continuous at $z = 1$.

For $z \neq 1$: $f(z) = z + 1$. The limit as $z \to 1$ is $2$ But $f(1)$ is undefined (division by
zero). If we define $f(1) = 2$ Then $f$ becomes continuous at $z = 1$.

</details>

### 2.3 The Derivative

**Definition.** $f$ is **differentiable** at $z_0$ if

$$
f"(z_0) = \lim_{h \to 0} \frac{f(z_0 + h) - f(z_0)}{h}
$$

Exists (and is independent of how $h \to 0$ in $\mathbb{C}$).

_Remark._ The requirement that the limit be the same for all directions of approach of $h$ is what
Makes complex differentiability far more restrictive than real differentiability.

### 2.4 Analytic Functions

**Definition.** A function $f$ is **analytic** (or **holomorphic**) on an open set
$U \subseteq \mathbb{C}$ if $f$ is differentiable at every point of $U$. A function that is analytic
on all of $\mathbb{C}$ is called **entire**.

**Examples of entire functions:** $z^n$, $e^z$, $\sin z$, $\cos z$ Polynomials.

**Example of a non-analytic function:** $f(z) = \bar{z}$ is nowhere differentiable (except at
$z = 0$ if we define it, but still not analytic there).

<details>
<summary>Solution</summary>

**Problem.** Show that $f(z) = |z|^2$ is differentiable only at $z = 0$.

$f(z) = x^2 + y^2$ So $u = x^2 + y^2$ and $v = 0$. $u_x = 2x$, $u_y = 2y$, $v_x = 0$, $v_y = 0$. The
Cauchy-Riemann equations require $2x = 0$ and $2y = 0$ So $x = y = 0$. Thus $f$ satisfies CR only at
$z = 0$.

At $z = 0$: $f'(0) = \lim_{h \to 0} \frac{|h|^2}{h} = \lim_{h \to 0} \bar{h} = 0$ So $f$ is
Differentiable at $0$ but not analytic anywhere (no neighbourhood of $0$ is analytic).

**Problem.** Show that $f(z) = z\bar{z} + z$ is differentiable only at $z = 0$.

$f(z) = |z|^2 + z = (x^2 + y^2 + x) + iy$. $u_x = 2x + 1$, $u_y = 2y$, $v_x = 0$, $v_y = 1$. CR
equations: $2x + 1 = 1 \Rightarrow x = 0$ And $2y = 0 \Rightarrow y = 0$. At $(0, 0)$:
$f'(0) = \lim_{h \to 0} \frac{h\bar{h} + h}{h} = \lim_{h \to 0} (\bar{h} + 1) = 1$. So $f$ is
differentiable at $z = 0$ only, hence nowhere analytic.

</details>

### 2.5 Branch Cuts and Multi-Valued Functions

Many important functions in complex analysis are inherently multi-valued. To work with them as
Single-valued functions, we must restrict the [domain](/glossary/).

**Definition.** A **branch** of a multi-valued function $f$ is a single-valued analytic function $g$
Defined on a domain $D$ such that $g(z) \in f(z)$ for all $z \in D$.

**The Complex [Logarithm](/glossary/).** We define $\log z = \ln|z| + i\arg(z)$ Which is multi-valued because
$\arg(z) = \mathrm{Arg}(z) + 2\pi k$ for $k \in \mathbb{Z}$. The **principal branch** is

$$
\mathrm{Log}\, z = \ln|z| + i\,\mathrm{Arg}(z)
$$

Defined on $\mathbb{C} \setminus (-\infty, 0]$. The negative real axis is called the **branch cut**.

**Proposition 2.2.** The principal branch $\mathrm{Log}\, z$ is analytic on
$\mathbb{C} \setminus (-\infty, 0]$ and $\frac{d}{dz}\,\mathrm{Log}\, z = \frac{1}{z}$.

**Complex Powers.** For $z, \alpha \in \mathbb{C}$ with $z \neq 0$:

$$
z^\alpha = e^{\alpha \log z}
$$

This is multi-valued . When $\alpha$ is rational with reduced form $p/q$ There are exactly $q$
distinct values.

<details>
<summary>Solution</summary>

**Problem.** Find all values of $(-1)^i$.

$(-1)^i = e^{i \log(-1)} = e^{i(i\pi + 2\pi i k)} = e^{-\pi - 2\pi k}$ for $k \in \mathbb{Z}$.

These are all positive real numbers: $\ldots, e^{3\pi}, e^{\pi}, e^{-\pi}, e^{-3\pi}, \ldots$. The
principal value (using the principal branch) is $e^{-\pi}$.

**Problem.** Find all values of $i^{1/2}$.

$i^{1/2} = e^{(1/2)\log i} = e^{(1/2)(i\pi/2 + 2\pi i k)} = e^{i\pi/4 + i\pi k}$.

For $k = 0$: $e^{i\pi/4} = \frac{\sqrt{2}}{2}(1 + i)$. For $k = 1$:
$e^{i5\pi/4} = -\frac{\sqrt{2}}{2}(1 + i)$. These are the two square roots of $i$.

**Problem.** Find the domain of analyticity of $f(z) = \mathrm{Log}(z^2 + 1)$.

$\mathrm{Log}\, w$ is analytic on $\mathbb{C} \setminus (-\infty, 0]$ So we need
$z^2 + 1 \notin (-\infty, 0]$.

$z^2 + 1 \leq 0$ when $z^2 \leq -1$ I.e., $z \in [-i, 0] \cup [0, i]$ (the imaginary axis Segment
from $-i$ to $i$). Also $z^2 + 1 = 0$ at $z = \pm i$.

Domain: $\mathbb{C} \setminus {z : z = iy,\, y \in [-1, 1]}$.

</details>

### 2.8 Common Mistakes

**Mistake 1: Assuming that differentiability in the real sense implies complex differentiability.**
A function $f(z) = u(x, y) + iv(x, y)$ being differentiable as a function of two real variables does not imply that $f$ is complex differentiable. The Cauchy-Riemann equations must also be satisfied. For example, $f(z) = \bar{z}$ is real-differentiable but not complex differentiable.

**Mistake 2: Forgetting that analyticity requires differentiability in a neighborhood, not just at a point.**
A function is analytic at a point if it is differentiable in some open neighborhood of that point. A function can be differentiable at a point but not analytic there. For example, $f(z) = |z|^2$ is differentiable only at $z = 0$, so it is not analytic anywhere.

**Mistake 3: Confusing the Cauchy-Riemann equations in Cartesian and polar form.**
In Cartesian coordinates, the Cauchy-Riemann equations are $u_x = v_y$ and $u_y = -v_x$. In polar coordinates, they are $u_r = (1/r)v_\theta$ and $v_r = -(1/r)u_\theta$. Do not mix up the two forms, as this leads to incorrect conclusions about analyticity.

**Mistake 4: Assuming that a function with continuous partial derivatives satisfying the Cauchy-Riemann equations is automatically analytic.**
The Cauchy-Riemann equations are necessary but not sufficient for analyticity. Even if $u$ and $v$ have continuous partial derivatives and satisfy the Cauchy-Riemann equations, the function may not be analytic if the partial derivatives are not continuous in a neighborhood. However, if the partial derivatives are continuous in a neighborhood, then the function is analytic.

**Mistake 5: Forgetting that analytic functions are infinitely differentiable.**
If $f$ is analytic on a domain $D$, then $f$ is infinitely differentiable on $D$. This is a powerful property that does not hold for real-differentiable functions. Do not assume that an analytic function has only finitely many derivatives.

## Intuition

A complex function maps the plane to the plane, but requiring differentiability in the complex sense imposes a severe constraint. Unlike real functions that can wiggle independently in different directions, a complex differentiable function must satisfy the Cauchy-Riemann equations, linking its real and imaginary parts. This means the function preserves angles locally, making it conformal. Analytic functions are remarkably rigid: knowing the function on any small arc determines it everywhere. Branch cuts arise because multi-valued functions like logarithms require a choice of which sheet to use, creating artificial boundaries in an otherwise smooth landscape.

## Cross-References

- **[Complex Numbers Review](/6-complex-analysis/complex-numbers-review/)**: Complex arithmetic and polar form provide the foundation for understanding complex functions.
- **[Cauchy-Riemann Equations](/6-complex-analysis/the-cauchy-riemann-equations/)**: The Cauchy-Riemann equations are necessary and sufficient conditions for analyticity.
- **[Complex Integration](/6-complex-analysis/complex-integration/)**: [Integration](/glossary/) of analytic functions leads to powerful results like Cauchy's [integral](/glossary/) theorem.

- [Classical Mechanics](https://physics.wyattau.com/1-classical-mechanics/)
- [Electromagnetism](https://physics.wyattau.com/3-electromagnetism/)

## Related in this track

- [Analytic Continuation](/6-complex-analysis/analytic-continuation/)
- [Applications of Contour Integration](/6-complex-analysis/applications-of-contour-integration/)
- [Argument Principle and Rouché's Theorem](/6-complex-analysis/argument-principle-and-rouch-s-theorem/)
- [Cauchy's Integral Formula](/6-complex-analysis/cauchy-s-integral-formula/)
