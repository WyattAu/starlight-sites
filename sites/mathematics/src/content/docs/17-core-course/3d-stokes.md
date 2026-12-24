---
date: 2026-11-07T00:00:00+00:00
title: "Level 3D: Orientation, Integration, and Stokes"
description: "Manifolds with boundary, orientation with the outward-first boundary convention proved well defined, integration of forms via oriented charts and partitions of unity, the local Stokes theorem proved by Fubini and the fundamental theorem of calculus, and the generalised Stokes theorem with the classical Green, divergence, and Stokes theorems as corollaries."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Level 3D: Integration and Stokes", "url": "https://mathematics.wyattau.com/17-core-course/3d-stokes"}]
}
</script>

**The Defect.** The [integral](/glossary/) theorems of multivariable calculus arrive as
three or four unrelated memorised identities: the fundamental theorem of
line integrals, Green's theorem, the [divergence](/glossary/) theorem, and the classical
Stokes theorem, each with its own notation for the same boundary-versus-
interior bookkeeping. They are one theorem. The language that reveals this
is [Level 3C](/17-core-course/3c-forms/)'s exterior [derivative](/glossary/) plus the
[integration](/glossary/) theory built here, and the proof of the unification is, at
bottom, the one-[variable](/glossary/) [fundamental theorem of calculus](/glossary/) applied $n$ times.

**The One-Line Reveal.** Integrating an $n$-form over an oriented region
means integrating its coefficient [function](/glossary/) in an oriented chart; $d$ is the
unique operator for which the fundamental theorem of calculus survives the
change of viewpoint; Stokes says the two copies of that theorem, one inside
and one on the boundary, are the same statement in every coordinate system
at once.

**Scope.** From [Level 3C](/17-core-course/3c-forms/): the exterior
derivative, $d^2 = 0$, graded Leibniz, and pullback commutation (Theorem
3.1). From [Level 1B](/17-core-course/1b-linear-algebra/): determinants and
their signs. Three inputs from analysis are declared, all standard and
pointed at the [Real Analysis track](/3-real-analysis/) and any
multivariable analysis text: **Fubini's theorem** (multiple integrals
compute as iterated integrals), the **change-of-variables formula**
(replacement of variables in a multiple integral contributes the absolute
value of the Jacobian [determinant](/glossary/)), and the **existence of smooth partitions
of unity** on second-countable smooth manifolds subordinate to any open
cover (a countable family ${\rho_i}$ of smooth functions, $0 \leq \rho_i
\leq 1$, each with support inside one member of the cover, locally finitely
many nonzero, with $\sum_i \rho_i = 1$; construction via the standard
smooth bump $t \mapsto e^{-1/t}$, proved in Tu's book). The one-variable
fundamental theorem of calculus is carried from 3C. Everything else is
proved.

**History.** The generalised Stokes theorem's history runs through a letter: William Thomson (Lord Kelvin) stated the result in an 1850 letter to George Gabriel Stokes, who set it as an exam question at Cambridge in 1854 and hence carries the name. The general form over manifolds was distilled by Cartan and Poincare from that special case.

## 1. Manifolds with Boundary

**Definition.** Let $\mathbb{H}^n = \{x \in \mathbb{R}^n : x_n \geq 0\}$,
the **upper half-space**, whose **interior** is ${x_n > 0}$ and whose
**boundary** is ${x_n = 0}$. A smooth map on a subset of $\mathbb{H}^n$
means a map that extends to a smooth map on an open subset of
$\mathbb{R}^n$ containing it. A **manifold with boundary** of dimension $n$
is a second countable Hausdorff space $M$ with an atlas of homeomorphisms
$\varphi: U \to \varphi(U)$ from open sets of $M$ onto open subsets of
$\mathbb{H}^n$, with smoothly compatible transitions: each transition
$\psi \circ \varphi^{-1}$ extends to a smooth map on an open subset of
$\mathbb{R}^n$, with smoothly extendable inverse, that carries the boundary
hyperplane ${x_n = 0}$ into itself.

**Remark (why the boundary clause is in the definition).** For the
boundary of $M$ to be a well-defined subset, independent of the chart used
to look at it, transitions must respect the boundary hyperplane. For
atlases arising from level sets and most geometric constructions this is
automatic; proving it automatic for *every* extendable transition is the
classical **invariance of [domain](/glossary/)** theorem (a homeomorphism between open
subsets of $\mathbb{R}^n$ cannot send a boundary point of $\mathbb{H}^n$ to
an interior point), which belongs to algebraic [topology](/glossary/) and is outside this
course. Building the clause into the compatibility definition keeps every
statement below proved. $\blacksquare$

**Definition.** The **boundary** $\partial M$ is the set of points $p$ whose
charts map $p$ into ${x_n = 0}$; the clause above makes this independent
of the chart (if one chart sends $p$ to the boundary hyperplane, the
transition to any other chart keeps it there). $\partial M$ carries an
$(n-1)$-dimensional manifold structure (without boundary): the restrictions
of the charts to $\partial M$, landing in $\{x_n = 0\} \cong
\mathbb{R}^{n-1}$, form an atlas with the restricted transitions. The
**interior** is $M \setminus \partial M$. Smooth maps between manifolds
with boundary, their differentials, and forms are defined exactly as in
[3A](/17-core-course/3a-manifolds/), [3B](/17-core-course/3b-tangent-space/)
and [3C](/17-core-course/3c-forms/): all chart representations are now
smooth maps on subsets of half-spaces, i.e. extendable ones, and [3C
Section 3](/17-core-course/3c-forms/)'s pullback and commutation theorems
apply verbatim, since the [chain rule](/glossary/) underlies them and extends to the
boundary (both the representation and its extension restrict to the same
map on the half-space part).

## 2. Orientation

**Definition.** An **orientation** of an $n$-dimensional [vector space](/glossary/) $V$ is
a choice of one of the two connected components of its set of ordered bases,
two bases $(v_1, \dots, v_n)$ and $(w_1, \dots, w_n)$ being **equivalent**
when the change-of-[basis](/glossary/) [matrix](/glossary/) has positive determinant. By 1B
(Theorem 4.8 and Corollary 4.9), this is an equivalence relation with
exactly two classes, and a basis $(e_i)$ is declared positive once and for
all, making $\det$ the sign detector: a basis $(w_i)$ is positive iff the
matrix with columns $w_i$ (in the $(e_i)$ coordinates) has positive
determinant. An **oriented manifold** is a manifold that admits an atlas in
which every transition map has Jacobian determinant positive at every point
of its domain; the tangent spaces are then oriented by declaring, in each
chart of such an atlas, the transport of the standard basis to be positive.
This is well defined: two charts of the atlas transport $T_pM$ to bases
differing by the transition's change-of-basis matrix, whose determinant is
positive by hypothesis, so the two transports carry the same orientation
(1B). A chart of such an atlas is itself called **positively oriented**.

**Lemma 2.1 (transitions map outward vectors to outward vectors).** Let
$T$ be a transition of a manifold-with-boundary's charts, defined (with
its smooth extension, also written $T$) near $q \in {x_n = 0}$, with
smooth extension $S = T^{-1}$ near $T(q)$. If $v \in \mathbb{R}^n$ has
$v_n < 0$, then $(dT_q v)_n < 0$.

**Proof.** The compatibility clause gives: $T$ and $S$ carry the boundary
hyperplane to the boundary hyperplane; and, being homeomorphisms of their
domains, they carry interior points ($x_n > 0$) to interior points ($y_n >
0$) and exterior points ($x_n < 0$) to exterior points ($y_n < 0$): a
bijection maps the complement of a set to the complement of its image, and
the boundary hyperplane is carried onto the boundary hyperplane. Let
$c(t) = q + tv$ for small $t \geq 0$, so $c_n(t) < 0$ for $t > 0$ and
$c(t) \to q$. Then $T(c(t))$ is exterior for every small $t > 0$, so
$T_n(c(t)) < 0$, and the one-sided derivative satisfies
$(dT_q v)_n = \frac{d}{dt} T_n(c(t))\big|_{t=0} = \lim_{t \to 0^+}
T_n(c(t))/t \leq 0$.

Next, $dT_q$ carries the boundary tangent hyperplane $H_0 = {v_n = 0}$
into ${w_n = 0}$: for $\xi$ with $\xi_n = 0$, the curve $q + t\xi$ stays
in ${x_n = 0}$, so $T(q + t\xi)$ stays in ${y_n = 0}$, and
differentiating at $t = 0$ gives $(dT_q \xi)_n = 0$. The differential
$dT_q$ is invertible ($S \circ T = \operatorname{id}$, so
$dS_{T(q)} \circ dT_q = I$ by the chain rule), and an invertible linear
map carrying an $(n-1)$-dimensional subspace *into* an $(n-1)$-dimensional
subspace carries it *onto* (the image is a subspace of dimension $n-1$
inside an $(n-1)$-dimensional subspace). Hence $v \notin H_0$ maps outside
${w_n = 0}$: $(dT_q v)_n \neq 0$. Combined with the [inequality](/glossary/):
$(dT_q v)_n < 0$. $\blacksquare$

**Definition (boundary orientation).** At $p \in \partial M$, a tangent
[vector](/glossary/) $v \in T_pM$ is **outward** if in some (by Lemma 2.1, any) chart
$d\varphi_p(v)$ has negative last coordinate; **inward** if positive.
Since $d\varphi_p$ is an isomorphism and outward vectors exist (any vector
mapping to a negative multiple of $e_n$), the outward vectors form an open
half of $T_pM \setminus {0}$. A basis $(w_1, \dots, w_{n-1})$ of
$T_p\partial M$ is **positively oriented** (in the boundary orientation)
if, for any outward vector $n_p$, the basis $(n_p, w_1, \dots, w_{n-1})$ of
$T_pM$ is positively oriented in the ambient orientation of $T_pM$.

**Lemma 2.2 (the boundary orientation is well defined).** The definition
does not depend on the choice of outward vector $n_p$.

**Proof.** Let $n_p, n_p'$ be two outward vectors; write $n_p' = c\, n_p +
u$ with $u$ in the boundary hyperplane $H = \{v : (d\varphi_p v)_n = 0\} =
T_p\partial M$ (possible: both have negative last coordinate under
$d\varphi_p$, so $d\varphi_p(n_p') - c\, d\varphi_p(n_p)$ has zero last
coordinate for suitable $c$; concretely $c = (n_p')_n / (n_p)_n > 0$ after
transport). The change-of-basis matrix from $(n_p, w_1, \dots, w_{n-1})$ to
$(n_p', w_1, \dots, w_{n-1})$ is triangular in the chart coordinates, with
diagonal entries $c$ (once) and $1$ ($n-1$ times): its determinant is $c >
0$. So the two ambient bases have the same orientation sign (determinants
differ by a positive factor, 1B), and the boundary basis is positively
oriented with respect to one outward vector iff with respect to the other.
$\blacksquare$

**Quick check.**
**Quick check (v1.2 ladder).**

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive shortcut is reading the boundary orientation as the interior's; the mistake is forgetting the outward-first convention's triangular independence.
:::note[Quick check]

1. (E) Define the orientation of a vector space, and decide how many orientations a 1-dimensional space has.
2. (M) Prove that an atlas with all-positive Jacobian transitions gives a consistent orientation, and decide what breaks when one transition has negative determinant.
3. (H) Trap: "the boundary's outward vector is the one pointing away from the manifold's interior, so it is canonical." Diagnose the circularity, and state the outward-first convention's actual definition.
4. (M) Verify the outward-first boundary orientation's independence from the chosen outward vector, using the triangular change-of-basis matrix.
5. (M) Compute the boundary orientation of the half-line $[0, \infty)$ at the point $0$, and decide whether the empty set's orientation is a convention.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: "away from the interior" presumes you already know which side
is the interior; ask what chart-independent fact defines it.

Slot 5: the half-line's boundary is ${0}$, a single point; the
outward direction in $\mathbb{R}$ is negative, and the convention
combines it with the boundary basis.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Orienting $V$ amounts to picking which connected component of the
ordered-basis set (modulo positive-determinant equivalence) counts
as the positive one. A $1$-dimensional space has exactly two orientations:
"positive direction" or "negative direction", no further structure. The tempting shortcut is integrating over the boundary with the interior's orientation; the error is the induced-orientation convention, and dropping it flips the sign of every integral theorem in the chapter.
**2.** Positive Jacobian determinant on every transition means the
orientation transports consistently across overlapping charts; one
negative determinant flips the orientation on one chart against the
next, making the global orientation inconsistent.
**3.** The circularity: "away from the interior" presumes you already
know which side is the interior, which is the fact being defined.
The outward-first convention's actual definition: the outward vector
followed by the boundary basis is positively oriented in the ambient
tangent space. The convention is constructive, not circular.
**4.** Any two outward vectors are triangularly related with positive
determinant (Lemma 2.2), so the boundary orientation is independent
of which outward vector was chosen. The independence is what makes
the boundary orientation a property of the boundary itself rather
than of the construction.
**5.** The half-line's boundary is ${0}$: the outward direction in
$\mathbb{R}$ is negative, and the convention combines it with the
boundary basis (one-dimensional by construction). The empty set's
orientation is a convention: no basis exists, so no orientation is
chosen, but the convention assigns one formally for functoriality.

The trap is choosing the outward vector first and reading the orientation off it: the interior side is not chart-visible, so it is the convention -- boundary basis first, outward vector last -- that makes the sign definite, and the circular reading of slot 3 never pins anything down.

</div>
</details>

:::

**Ponder (attempt the coordinate change).** Attempt to integrate the 2-form $dx \wedge dy$ over a region and then over the same region read through the map $(x, y) \mapsto (2x, 3y)$. What must happen to the form for the integral to be invariant, and what object computes the correction?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The pulled-back form must acquire the determinant: $d(2x) \wedge d(3y) = 6 \, dx \wedge dy$. The determinant of the derivative is the correction, which is why the change-of-variables formula carries the absolute Jacobian: pullback is the invariant operation, and the determinant is its local scale.

</div>
</details>

## 3. Integration of Forms

**Definition (chart integral).** Let $M$ be an oriented $n$-manifold with
boundary, and let $\omega$ be a smooth $n$-form whose support is compact
and contained in one chart domain $U$, with the chart $\varphi: U \to
\varphi(U) \subseteq \mathbb{H}^n$ positively oriented (transition
Jacobians positive, and this chart's own orientation matching the ambient:
$\varphi$ is positively oriented if its differential carries the standard
basis of $\mathbb{R}^n$ to a positively oriented basis of $T_pM$; an
atlas is oriented precisely when all its transitions are
positive-Jacobian, so one positive chart makes all charts of that atlas
positive). Writing $\omega_\varphi = a\, dx^1 \wedge \cdots \wedge dx^n$
in that chart (a top form has a single coefficient, by 3C's Proposition
1.2), define

$$
\int_M \omega := \int_{\varphi(U)} a(x)\, dx,
$$

an ordinary multiple integral of a compactly supported continuous function
(declared input). The integral over $\partial M$ of an $(n-1)$-form
supported in a boundary chart is defined likewise, using the boundary
orientation of Section 2 and the identification $\{x_n = 0\} \cong
\mathbb{R}^{n-1}$.

**Proposition 3.1 (the chart integral is well defined).** If $\omega$ is
supported in two positively oriented chart domains $U_1 \cap U_2 \supseteq
\operatorname{supp}\omega$, the two chart integrals agree.

**Proof.** The two expressions are related by the transition $T = \psi
\circ \varphi^{-1}$: the coefficient functions satisfy $b = (a \circ T^{-1})
\cdot \det(dT^{-1})$ (the top-form transformation rule, 3C Section 3:
$(\psi\circ\varphi^{-1})^*$ of $a\,dx^1 \wedge \cdots \wedge dx^n$ is
$(a \circ T^{-1}) \det(dT^{-1}) dy^1 \wedge \cdots \wedge dy^n$, the
wedge of the pulled-back differentials producing exactly the determinant
of the Jacobian, by the definition of the determinant as the alternating
top form, 1B Section 4). Since both charts are positively oriented and the
transition is orientation-compatible, $\det(dT^{-1}) > 0$ on the support's
image, and the change-of-variables formula (declared input) gives

$$
\int_{\psi(U_2)} b(y)\, dy = \int_{\varphi(U_1)} b(T(x))\, \big|\det
dT(x)\big|\, dx = \int_{\varphi(U_1)} a(x)\, dx,
$$

using $|\det dT| = \det dT > 0$ where $T$ is defined and orientation
preserving. $\blacksquare$

**Definition (global integral).** Let $\omega$ be a compactly supported
smooth $n$-form on the oriented $M$. Choose a partition of unity
${\rho_i}$ (declared input) subordinate to positively oriented chart
domains ${U_i}$, and define

$$
\int_M \omega := \sum_i \int_M \rho_i\, \omega,
$$

each term being a chart integral by the definition above (the support of
$\rho_i \omega$ is compact in $U_i$). The sum is finite over the support
of $\omega$ (local finiteness of the partition).

**Proposition 3.2 (independence of the partition).** The value does not
depend on the partition of unity chosen.

**Proof.** Let ${\rho_i}$ and ${\sigma_j}$ be two partitions. Then
$\omega = \sum_i \rho_i \omega = \sum_j \sigma_j \omega$, and each $\rho_i
\omega = \sum_j \rho_i \sigma_j \omega$ with $\rho_i \sigma_j \omega$
supported in $U_i \cap U_j$. Summing over $j$ and using Proposition 3.1 to
convert each piece to the common chart over $U_i$:

$$
\sum_i \int \rho_i \omega = \sum_{i,j} \int \rho_i \sigma_j \omega =
\sum_j \sum_i \int \rho_i \sigma_j \omega = \sum_j \int \sigma_j \omega,
$$

the rearrangement being legitimate because locally only finitely many
terms are nonzero (local finiteness), so all sums are finite over the
support of $\omega$. $\blacksquare$

**Quick check.**
:::note[Quick check]

1. (M) When is the integral of a form a chart integral?
2. (M) What makes two chart integrals agree?
3. (E) Define a partition of unity subordinate to an atlas.
4. (M) Why is the global integral partition-independent?
5. (E) Explain the three declared analysis facts the integration theory consumes.?

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: a partition of unity subordinate to the atlas -- bump functions summing to 1, each supported inside one chart.

Slot 5: compact support, Fubini on the half-space, and the fundamental theorem -- the declared analysis facts the assembly consumes.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The support is compact inside one positively oriented chart domain. **2.** The change-of-variables formula with positive Jacobian (Proposition 3.1). **3.** A locally finite smooth family between zero and one, supports in chart domains, summing to one. **4.** Refine both partitions through the pairwise products and apply Proposition 3.1 (Proposition 3.2). **5.** Fubini; the change-of-variables formula; existence of smooth partitions of unity.

Do not read the local theorem as downstream of the global one: the half-space computation IS the proof -- the global theorem merely assembles what the local argument already establishes.

The trap is integrating a form chart by chart and summing the results: without compact support inside one oriented chart the chart integrals disagree, and the partition of unity is what makes the total independent -- skip it and the "integral" depends on the atlas you happened to pick.

</div>
</details>
:::
## 4. The Local Stokes Theorem

This is the analytic heart of the whole enterprise: everything else is
assembly.

**Theorem 4.1 (Stokes on the half-space).** Let $\omega$ be a smooth
$(n-1)$-form on (an open set of) $\mathbb{H}^n$, with compact support. Then

$$
\int_{\mathbb{H}^n} d\omega = \int_{\partial \mathbb{H}^n} \omega,
$$

where the left integral is over the half-space with its standard
orientation and the right over the boundary hyperplane with the
outward-first boundary orientation.

**Proof.** Expand $\omega = \sum_{I \text{ inc., } |I| = n-1} a_I\, dx^I$.
By linearity of $d$ and of the integral, treat one summand, $a\, dx^I$.
Then $d(a\, dx^I) = da \wedge dx^I = \sum_{j} \partial_j a\, dx^j \wedge
dx^I$, and by Lemma 1.1 of 3C: if $j \in I$, the term is zero. The only
surviving terms have $j \notin I$; since $|I| = n-1$, there is exactly one
such $j$, namely $j = n$, and

$$
dx^n \wedge dx^I = \operatorname{sgn}(\sigma)\, dx^1 \wedge \cdots \wedge
dx^n
$$

where $\sigma$ is the sorting [permutation](/glossary/) of $(j_0) \concat I$ into
increasing order (Lemma 1.1 of 3C). Hence

$$
\int_{\mathbb{H}^n} d(a\, dx^I) = \operatorname{sgn}(\sigma)
\int_{\mathbb{H}^n} \frac{\partial a}{\partial x_{j_0}}\, dx.
$$

By Fubini (declared input), this multiple integral is the iterated integral
integrating over $x_{j_0}$ first, where $j_0$ is the unique index in
${1, \dots, n} \setminus I$:

$$
\operatorname{sgn}(\sigma) \int_{\mathbb{R}^{n-1}} \int_{I_{j_0}}
\frac{\partial a}{\partial x_{j_0}}\, dx_{j_0}\, \widehat{dx_{j_0}}\,,
$$

where $I_{j_0} = [0, \infty)$ if $j_0 = n$ and $(-\infty, \infty)$
otherwise, and the sign $\operatorname{sgn}(\sigma)$ is the insertion sign
of $j_0$ into $I$: moving $j_0$ from the front to its sorted slot crosses
exactly $\#{i \in I : i < j_0}$ elements, so
$\operatorname{sgn}(\sigma) = (-1)^{\#{i \in I: i < j_0}}$. If $j_0 \neq
n$, the inner integral runs over all of $\mathbb{R}$ and the fundamental
theorem of calculus evaluates it at two endpoints, both killed by the
compact support of $a$: the term contributes nothing. Only $j_0 = n$
survives, and there the insertion sign is $(-1)^{n-1}$ (no element of $I$
exceeds $n$), the interval is $[0, \infty)$, and the fundamental theorem
gives

$$
\int_0^\infty \frac{\partial a}{\partial x_n}(x', x_n)\, dx_n = \lim_{R
\to \infty} a(x', R) - a(x', 0) = -\, a(x', 0).
$$

So

$$
\int_{\mathbb{H}^n} d(a\, dx^I) = (-1)^{n-1} (-1) \int_{\mathbb{R}^{n-1}}
a(x', 0)\, dx' = (-1)^n \int_{{x_n = 0}} a(x', 0)\, dx'.
$$

Now the right side of the theorem for this summand. The boundary
restriction of $a\, dx^I$ to ${x_n = 0}$: for boundary tangent vectors
$w_1, \dots, w_{n-1}$ (last coordinate zero), $dx^I(w_1, \dots, w_{n-1}) =
\det\big(\delta\big)$ is the minor of their first $n-1$ coordinates, i.e.
the $(n-1)$-dimensional volume sign detector $dx'$. Which multiple of the
boundary's oriented volume form is it? By the outward-first convention,
$(w_1, \dots, w_{n-1})$ is positively oriented on the boundary iff
$(-e_n, w_1, \dots, w_{n-1})$ is positively oriented in $\mathbb{R}^n$,
i.e. iff $\det[-e_n \mid w] < 0$. Expanding that determinant along the
first column: $\det[-e_n \mid w] = (-1) \cdot (-1)^{n+1} dx^I(w) = (-1)^n
dx^I(w)$. So positivity on the boundary means $(-1)^n dx^I(w) > 0$: the
boundary's oriented volume form is $(-1)^n dx'$. Therefore

$$
\int_{\partial \mathbb{H}^n} a\, dx^I = (-1)^n \int_{{x_n = 0}} a(x',
0)\, dx',
$$

which equals the left side computed above. Summing over $I$ finishes the
proof. $\blacksquare$

**Sign audit (where mistakes classically hide).** Three signs entered: the
insertion sign $(-1)^{n-1}$ (3C, Lemma 1.1), the fundamental theorem's
minus sign ($\int \partial_n a = -a(\cdot, 0)$), and the boundary
orientation's $(-1)^n$. They combine to match exactly; a proof of Stokes
whose signs "come out right" without this audit is not a proof.

**Quick check.**
:::note[Quick check]

1. (E) Formulate the local Stokes theorem for a compactly supported form on the half-space.
2. (M) Which summands of the exterior derivative die on the half-space, and why?
3. (H) Name the three signs in the surviving term.
4. (M) Why does the fundamental theorem of calculus appear in the proof?
5. (E) How many terms survive for a single basis summand?

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 3)</summary>
<div class="wn-spoiler-body">

Slot 2: a summand with a missing NON-LAST index integrates to zero over the half-space -- compact support kills the boundary terms.

Slot 3: the insertion sign from the contraction, the minus from the fundamental theorem, and the boundary orientation's sign -- three signs, one product.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The integral of the derivative over the half-space equals the integral of the form over its boundary (Theorem 4.1). **2.** A missing index other than the last: the compactly supported derivative integrates to zero over the whole line. **3.** The insertion sign; the fundamental theorem's minus; the boundary orientation's sign. **4.** Fubini reduces the integral to the last-coordinate [antiderivative](/glossary/) evaluated at the boundary. **5.** Exactly one: the term whose missing index is the last coordinate.

The trap is reading the local theorem as a consequence of the global one: the local half-space computation IS the proof -- the global theorem is its assembly, not its source.

</div>
</details>
:::
## 5. The Generalised Stokes Theorem

**Theorem 5.1 (Stokes).** Let $M$ be a compact oriented $n$-manifold with
boundary, and let $\omega$ be a smooth $(n-1)$-form on $M$. Then

$$
\int_M d\omega = \int_{\partial M} \omega.
$$

**Proof.** Choose a partition of unity ${\rho_i}$ subordinate to
positively oriented charts ${(U_i, \varphi_i)}$, where the $U_i$ are
chosen as in Section 1: each $\varphi_i(U_i)$ lies in $\mathbb{H}^n$, and
for charts meeting $\partial M$ the boundary hyperplane part corresponds
to $\partial M$ (charts not meeting the boundary can use
$\mathbb{R}^n$-modelled domains, which are $\mathbb{H}^n$ with the
boundary hyperplane avoided; we take them modelled in ${x_n > 0}$'s
opens, so no boundary face survives locally). Since $\omega = \sum_i \rho_i
\omega$ and $d$ is linear,

$$
\int_M d\omega = \sum_i \int_M d(\rho_i \omega).
$$

Each $\rho_i \omega$ has compact support inside the chart domain $U_i$.
The chart representation of $\int_M d(\rho_i\omega)$ is, by the definition
of Section 3 and 3C's Theorem 3.2 ($d$ read in charts is $d$), the integral
over $\varphi_i(U_i) \subseteq \mathbb{H}^n$ of $d(\text{representation})$.
Theorem 4.1 applies (the representation of $\rho_i\omega$ is a compactly
supported $(n-1)$-form on $\mathbb{H}^n$):

$$
\int_{\varphi_i(U_i)} d\big((\rho_i\omega)_{\varphi_i}\big) =
\int_{\partial\mathbb{H}^n} (\rho_i\omega)_{\varphi_i}\big|_{{x_n = 0}}.
$$

For a chart $U_i$ not meeting $\partial M$, the support of $\rho_i \omega$
is compact *inside the interior* ${x_n > 0}$, so its trace on $\{x_n =
0\}$ is identically zero and the boundary integral vanishes. For a chart
meeting $\partial M$, the trace on ${x_n = 0}$ is exactly the chart
representation of $\rho_i \omega|_{\partial M}$, and the two orientation
conventions agree point for point: Section 2's outward-first boundary
orientation is *defined* as the transport of the half-space convention of
Theorem 4.1, so the integral of the trace with the boundary orientation is
$\int_{\partial M} \rho_i \omega$ (Proposition 3.1's mechanism, with the
boundary chart identifications). Summing over $i$:

$$
\int_M d\omega = \sum_i \int_{\partial M} \rho_i\, \omega = \int_{\partial
M} \omega,
$$

the last equality being Proposition 3.2's independence argument run on
$\partial M$ (locally finitely many nonzero terms). $\blacksquare$

**Corollary 5.2 (no boundary).** If $M$ is a compact oriented manifold
*without* boundary (in particular any compact oriented manifold in the
sense of 3A), then $\int_M d\omega = 0$ for every $(n-1)$-form $\omega$.

**Proof.** $\partial M = \emptyset$ and the boundary integral is zero by
definition. $\blacksquare$

**Quick check.**
:::note[Quick check]

1. (E) Formulate the generalised Stokes theorem for a compact oriented manifold with boundary.
2. (M) How does the partition of unity assemble its proof?
3. (M) Why do interior charts contribute zero boundary terms?
4. (M) What does Corollary 5.2 say?
5. (M) Why is the boundary orientation convention essential to the assembly?

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: interior chart supports stay away from the boundary -- the trace term vanishes on each, and only boundary charts contribute.

Slot 5: the half-space convention DEFINES the boundary orientation -- the assembly inherits its signs, so any other convention breaks the identity.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The integral of the derivative over M equals the integral of the form over the boundary (Theorem 5.1). **2.** The form is the sum of the cut-off pieces; apply the local statement to each and sum. **3.** Their supports miss the boundary hyperplane, so the trace vanishes. **4.** A compact oriented manifold without boundary has zero integral of every exact top form. **5.** The local statement uses the half-space convention; Section 2 defines the boundary orientation as its transport, so the signs agree.

The trap is assembling the global proof before checking the sign conventions locally: one flipped boundary orientation makes every interior contribution sum to the NEGATIVE -- conventions are load-bearing.

</div>
</details>
:::
## 6. The Classical Theorems as Coordinates of Stokes

**The fundamental theorem of calculus (one dimension).** For $M = [a, b]$,
oriented by increasing $t$, and a smooth function $f$: Stokes with $\omega =
f$ (a 0-form) gives $\int_{[a,b]} df = \int_{\{b\}} f - \int_{\{a\}} f$;
the right side is $f(b) - f(a)$ (the point orientation of ${b}$ is
positive: outward is $+1$; of ${a}$ negative: outward is $-1$), and $df =
f'\,dt$, so $\int_a^b f'(t)\, dt = f(b) - f(a)$. $\blacksquare$

**Green's theorem (two dimensions).** For a compact oriented planar region
$M$ with boundary, and $\omega = P\, dx + Q\, dy$: the graded Leibniz rule
(Theorem 2.3 of 3C) gives $d\omega = dP \wedge dx + dQ \wedge dy = (\partial_y
P)\, dy \wedge dx + (\partial_x Q)\, dx \wedge dy = (\partial_x Q -
\partial_y P)\, dx \wedge dy$ (using $dy \wedge dx = -\, dx \wedge dy$).
Stokes reads

$$
\int_M \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}
\Big)\, dx\, dy = \int_{\partial M} (P\, dx + Q\, dy),
$$

the circulation of $(P, Q)$ around $\partial M$ equals the integral of the
scalar curl over $M$. $\blacksquare$

**The divergence theorem (three dimensions).** For a compact oriented
region $M \subseteq \mathbb{R}^3$ and the flux form $\omega = F_1\, dy
\wedge dz - F_2\, dx \wedge dz + F_3\, dx \wedge dy$ (the signs being the
3C self-test's insertion rule at work), the exterior derivative computes
$d\omega = (\partial_x F_1 + \partial_y F_2 + \partial_z F_3)\, dx \wedge
dy \wedge dz = (\operatorname{div} F)\, dV$, and Stokes reads $\int_M
\operatorname{div} F\, dV = \int_{\partial M} \omega$: flux through the
boundary equals the integral of the divergence inside. $\blacksquare$

**The classical Stokes theorem (surfaces).** For an oriented surface $S$
with boundary in $\mathbb{R}^3$ and $\omega = P\, dx + Q\, dy + R\, dz$:
$d\omega = (\partial_y R - \partial_z Q)\, dy \wedge dz + (\partial_z P -
\partial_x R)\, dz \wedge dx + (\partial_x Q - \partial_y P)\, dx \wedge
dy$ (each term by 3C's insertion rules), whose coefficient vector is
$\operatorname{curl}(P, Q, R)$; Stokes reads $\int_S \operatorname{curl}
\cdot \nu\, dA = \int_{\partial S} P\, dx + Q\, dy + R\, dz$ with $\nu$ the
orientation normal. $\blacksquare$

One theorem, four costumes.

**Quick check.**
:::note[Quick check]

1. (E) Identify the one-dimensional theorem Stokes reduces to.
2. (E) What 2-form is the derivative of (P dx plus Q dy)?
3. (M) What 3-form is the derivative of the flux form?
4. (M) What does the classical Stokes theorem equate?
5. (M) Point to the corollary that covers the boundaryless case.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 4)</summary>
<div class="wn-spoiler-body">

Slot 3: contract the flux form's indices -- the exterior derivative's skew symmetry produces exactly the divergence times the volume form.

Slot 4: the flux of the curl through the surface equals the circulation around the boundary -- the classical Stokes theorem is the 2-form case.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The fundamental theorem of calculus: Stokes on $[a, b]$ integrates a 1-form over an interval. **2.** $(Q_x - P_y)\,dx \wedge dy$: the difference of the partials, times the area form. **3.** $(\nabla \cdot F)\,dV$: the divergence, times the volume form. **4.** The surface integral of the curl against the circulation of the boundary. **5.** Corollary 5.2.

The trap is reciting the classical theorems as separate facts: each is the generalised Stokes theorem on a specific manifold-and-form pair -- the general theorem is the content, the classics are instances.

</div>
</details>
:::

**The Gram identity, Green's identities, and the band with no
normal.** The classical theorems of this section live on regions and
surfaces; computing with them needs the surface's own bookkeeping,
and the computations feed back into the theory. Three pieces, one
per exercise cluster: the Gram determinant identity for the
parametrized normal, the two Green identities with the harmonic
uniqueness corollary, and the Möbius band, where the orientation
hypothesis of Section 2 fails and takes Stokes's hypotheses down
with it.

**Definition (first fundamental quantities).** Let $\Phi: D \to
\mathbb{R}^3$ be a $C^1$ map on a planar domain $D$, its partial
tangents $\Phi_u$ and $\Phi_v$ linearly independent at every point
(the patch is **regular**). The **normal field** of the patch is

$$
N = \Phi_u \times \Phi_v,
$$

perpendicular to both tangents and hence to every tangent vector of
the surface. The three dot products of the tangents,

$$
E = \Phi_u \cdot \Phi_u, \qquad F = \Phi_u \cdot \Phi_v, \qquad
G = \Phi_v \cdot \Phi_v,
$$

measure the patch's metric: lengths along the two tangent
directions ($E$ and $G$), the angle between them ($F$).

**Proposition 6.1 (the Gram determinant identity).** For a regular
patch, $\|N\|^2 = EG - F^2$, and $EG - F^2 > 0$ everywhere on $D$.

**Proof.** Lagrange's identity in $\mathbb{R}^3$: with cross
product components $(a_2 b_3 - a_3 b_2,\ a_3 b_1 - a_1 b_3,\ a_1
b_2 - a_2 b_1)$, direct expansion gives $\|a \times b\|^2 = \|a\|^2
\|b\|^2 - (a \cdot b)^2$. Apply it to the tangent pair: $\|N\|^2 =
EG - F^2$ on the nose. Positivity: Cauchy-Schwarz gives $F^2 \leq
EG$ always, with equality exactly when the tangents are
proportional, and regularity forbids proportionality; the
determinant is strictly positive. (Read $EG - F^2$ as the Gram
determinant of the tangent pair in the sense of 1B: the squared
area of the parallelogram the tangents span.) $\blacksquare$

The identity is the pricing formula for surface integrals. The
parallelogram spanned by $\Phi_u\,du$ and $\Phi_v\,dv$ has area
$\|N\|\,du\,dv$, so the patch carries the area element

$$
dA = \sqrt{EG - F^2}\, du\, dv = \|N\|\, du\, dv,
$$

and the flux of a vector field $F$ through the patch integrates as
$\iint_D F(\Phi(u, v)) \cdot N(u, v)\, du\, dv$: the classical
Stokes theorem's pair $\nu\, dA$, computed. The identity also shows
why one regular patch orients its image: the direction of $N$ is a
continuous choice of normal, hence of orientation, across the whole
patch at once. What no finite family of compatible patches can do
is orient the band below.

**Proposition 6.2 (Green's identities).** Let $\Omega$ be a compact
region with boundary, and let $f, g$ be $C^2$ on a neighbourhood of
$\Omega$. Then

$$
\int_\Omega \nabla f \cdot \nabla g\, dx + \int_\Omega f\,\Delta
g\, dx = \int_{\partial\Omega} f\,\frac{\partial g}{\partial n}\,
ds,
$$

Green's **first identity**, and, subtracting the exchanged version,

$$
\int_\Omega \big( f\,\Delta g - g\,\Delta f \big)\, dx =
\int_{\partial\Omega} \Big( f\,\frac{\partial g}{\partial n} -
g\,\frac{\partial f}{\partial n} \Big)\, ds,
$$

Green's **second identity**.

**Proof.** For the first, apply the divergence theorem of this
section to the vector field $f\,\nabla g$. The product rule
computes the divergence, $\operatorname{div}(f\,\nabla g) = \nabla
f \cdot \nabla g + f\,\Delta g$ with $\Delta g =
\operatorname{div}(\nabla g)$ the Laplacian, and the flux through
$\partial\Omega$ is $f\,\partial_n g$, where $\partial_n g = \nabla
g \cdot n$ is the derivative along the outward unit normal. For the
second, run the first identity again with the names exchanged and
subtract: the two gradient pairings coincide, so they cancel, and
the antisymmetric pair is all that survives. $\blacksquare$

Read the second identity as a rigidity statement: the antisymmetric
bulk [combination](/glossary/) $f\,\Delta g - g\,\Delta f$ is a pure boundary
quantity, so two functions' Laplacians cannot be told apart inside
without consulting the edge.

**Corollary 6.3 (harmonic uniqueness).** If $u$ is $C^2$ with
$\Delta u = 0$ on a compact region $\Omega$ and $u = 0$ at every
point of $\partial\Omega$, then $u = 0$ throughout $\Omega$. Hence
two harmonic functions agreeing on the boundary agree everywhere
inside: the Dirichlet problem has at most one solution.

**Proof.** Apply the first identity with $f = g = u$. The Laplacian
term dies by harmonicity and the boundary term dies by the zero
boundary values, leaving $\int_\Omega \|\nabla u\|^2\, dx = 0$. The
integrand is continuous and nonnegative, so it vanishes
identically: a positive value at any point would force a positive
integral over a small neighbourhood. Thus $\nabla u = 0$, and $u$
is constant on each connected component of the interior (the
several-variable form of the vanishing-derivative criterion); the
zero boundary values pin every component that meets $\partial
\Omega$ to the constant zero. $\blacksquare$

The quantity $\int_\Omega \|\nabla u\|^2\, dx$ is the **Dirichlet
energy**. The corollary says the energy is positive definite on
zero-boundary variations, and uniqueness of the Dirichlet problem
is exactly that definiteness.

**The Möbius band.** Sections 2 through 5 assumed an oriented
manifold. The band is the standing instance where the assumption
fails, and the failure is computable. Parametrize the strip by

$$
\Phi(u, v) = \big( (2 - v\cos\tfrac{u}{2})\cos u,\ (2 -
v\cos\tfrac{u}{2})\sin u,\ v\sin\tfrac{u}{2} \big),
$$

with $(u, v) \in [0, 2\pi] \times [-1, 1]$. At every point the two
tangents are independent, so the patch is regular and Proposition
6.1 applies: locally the band is as unobjectionable as the sphere.
The failure sits in the seam. The two vertical edges of the
parameter rectangle land on the same arc of the band with the
transverse direction reversed,

$$
\Phi(0, v) = \Phi(2\pi, -v),
$$

so a traveller along the midcircle $\gamma(u) = \Phi(u, 0)$, a
circle of radius $2$ in the $xy$-plane, returns to the starting
point with the interval direction carried to its negative: the
strip carries half a twist.

**Proposition 6.4 (no continuous normal exists).** There is no
continuous map assigning to each point of the band a unit vector
perpendicular to the band at that point. In particular the band is
not orientable: for a surface in $\mathbb{R}^3$, a continuous unit
normal field and an orientation are equivalent data, each read off
the other through the cross product of a chart's frame.

**Proof.** Suppose a continuous unit normal $n$ exists. At
$\gamma(u)$ the tangent plane is spanned by $\Phi_u(u, 0)$ and
$\Phi_v(u, 0)$, so $n(\gamma(u))$ is parallel to $N(u) = \Phi_u
\times \Phi_v$ there, and $n(\gamma(u)) = \varepsilon(u)\, N(u) /
\|N(u)\|$ with $\varepsilon(u) \in \{+1, -1\}$. [Continuity](/glossary/) makes
$\varepsilon$ locally constant, and the circle is connected, so one
sign serves the entire loop. Now compute at the seam. The two
tangents along the midcircle are $\Phi_u(u, 0) = (-2\sin u, 2\cos
u, 0)$ and $\Phi_v(u, 0) = (-\cos(u/2)\cos u, -\cos(u/2)\sin u,
\sin(u/2))$. At $u = 0$ the pair is $(0, 2, 0)$ and $(-1, 0, 0)$,
so $N(0) = (0, 0, 2)$, pointing up. At $u = 2\pi$ the pair is $(0,
2, 0)$ and $(1, 0, 0)$, so $N(2\pi) = (0, 0, -2)$, pointing down.
But $\gamma(0) = \gamma(2\pi)$ is one point of the band, and a
single-valued $n$ must take one value there; the forced relation
demands both $+e_z$ and $-e_z$. Contradiction. $\blacksquare$

The chain bookkeeping survives, and that is worth noticing. As a
2-chain, $\partial\Phi$ cancels the seam pair, the two vertical
edges being one arc run twice in opposite interval directions, and
leaves the strip's true edge: the two horizontal edges join end to
end into a single closed curve, traversed once. What fails is not
the cancellation but the interpretation. The outward-first
convention of Section 2 needs an orientation to say which side is
outward; Proposition 6.4 shows no continuous orientation exists; so
the phrase "the oriented boundary of the band" is undefined, and
Stokes has no hypothesis to stand on. The parametrization's
boundary curve exists; the theorem's orientation convention does
not apply to it.

:::note[Quick check]

1. (M) Prove Proposition 6.1 from Lagrange's identity, and explain
   why regularity makes the right side strictly positive.
2. (M) Compute $E$, $F$, $G$, and the area element for the
   spherical patch $\Phi(\theta, \phi) = (R\sin\phi\cos\theta,\
   R\sin\phi\sin\theta,\ R\cos\phi)$ on $0 < \phi < \pi$.
3. (M) Derive Green's first identity by applying the divergence
   theorem to $f\,\nabla g$, and locate exactly where the product
   rule enters.
4. (M) Deduce Green's second identity from the first by
   symmetrizing, and say what the boundary integrand records.
5. (H) Trap: "the second identity with $f = g$ proves harmonic
   uniqueness." Diagnose why it proves nothing, and repair the
   argument.
6. (M) Prove the Dirichlet uniqueness corollary on a connected
   region, and decide where connectedness enters.
7. (M) Verify the seam relation $\Phi(0, v) = \Phi(2\pi, -v)$ for
   the band's parametrization, and compute $\Phi_v$ at the two seam
   edges to exhibit the flip.
8. (H) Assemble the loop argument: continuity freezes the sign of a
   unit normal along the midcircle, and the seam computation
   contradicts single-valuedness; conclude what becomes of Stokes
   on the band.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: in the second identity the bulk combination is antisymmetric
under exchanging the two slots; with the same function in both slots
it is zero before any integration happens, and so is the boundary
side.

Slot 8: a continuous $\pm 1$-valued function on a connected set
cannot change value; then compute the parametrized normal at the two
seam values and remember they sit at one point of the band.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Lagrange's identity squares the cross product into a
difference: the product of the two squared lengths minus the squared
dot product. Substituting the two tangents of the patch turns that
into $EG - F^2$ immediately, and strict positivity comes from the
Gram determinant being the squared area of the tangent
parallelogram, which vanishes only when the tangents become
dependent.

**2.** The $\theta$-tangent has length $R\sin\phi$ and the
$\phi$-tangent has length $R$, and the pair is orthogonal at every
point, so $F$ vanishes and the weight collapses to $R^2\sin\phi$.
The shrinkage of latitude circles toward the poles is exactly that
factor, and it is why the sphere's total area comes out $4\pi
R^2$.

**3.** The product rule splits the divergence of $f\,\nabla g$ into
a gradient pairing plus $f$ times the Laplacian of $g$; integrating
that split over the region and reading the flux side through the
outward normal derivative produces the identity. The rule is the
whole proof: without it the Laplacian never appears on the interior
side.

**4.** Run the first identity twice with the arguments exchanged
and subtract; the gradient pairings are symmetric, so they
annihilate, leaving the antisymmetric Laplacian combination inside
and the mixed normal-derivative combination on the boundary. The
statement is that the antisymmetric bulk quantity is invisible to
the interior and must be read off the edge.

**5.** With the two slots filled by the same harmonic function,
both sides of the second identity vanish identically: zero is being
equated with zero, so no uniqueness falls out. The working identity
is the first: there the gradient pairing survives, becomes the
Dirichlet energy, and its nonnegativity converts a boundary
hypothesis into the vanishing of a gradient.

**6.** The difference of the two solutions is harmonic and dies on
the boundary; the first identity applied to it shows its energy
vanishes, so its gradient is identically zero and it is constant on
each component by the several-variable vanishing-derivative
criterion. Connectedness is what forces the one constant to be the
boundary's value: on a disconnected region an interior component
touching no boundary point could carry its own constant.

**7.** Substituting the reversed interval value into the
parametrization confirms the identification: the two vertical edges
of the rectangle map to the same arc of the strip. Differentiating
in the interval direction, the tangent at one seam edge is the
negative of the tangent at the other, while the circle's tangent
agrees at both; an ordered pair whose second member changes sign
across an identification changes handedness.

**8.** A unit normal at a point of the midcircle must be parallel
to the parametrization's normal there, so a hypothetical continuous
field agrees with it up to a sign; the circle is connected, so one
sign serves the whole loop. But the seam computation returns
opposite normals at the identified endpoint, so the field would
take two values at one point. No such field exists, the band is
nonorientable, and Stokes is silent: an integral of a top form
needs positively oriented charts, and the band admits none.

The trap is reading a regular parametrization as an orientation:
the patch orients only its own image, and the seam identification
reverses the transverse direction, so the handedness the patch
chooses contradicts itself once around the loop and Stokes is left
without its hypothesis.

</div>
</details>

:::

## 7. Problems

1. Prove that a transition of a manifold-with-boundary restricts to a
   transition of the boundary atlases, and conclude $\partial M$ is an
   $(n-1)$-manifold. (§1 – the boundary clause makes the restricted
   transitions land in ${x_n = 0} \cong \mathbb{R}^{n-1}$; smooth
   extendability survives restriction.)
2. Prove that the outward vectors at $p \in \partial M$ are exactly the
   vectors $v$ with $(d\varphi_p v)_n < 0$, independently of the chart,
   citing Lemma 2.1 in both directions. (§2 – the transition and its
   inverse.)
3. Prove that the boundary orientation of the boundary of the boundary is
   zero-dimensional and empty... instead: prove that $\partial(\partial M)
   = \emptyset$ in the sense that $\partial M$ is a manifold without
   boundary. (§1 – boundary charts of $\partial M$ land in $\{x_n = 0\}
   \cong \mathbb{R}^{n-1}$, whose points all have neighbourhoods in
   $\mathbb{R}^{n-1}$.)
4. Work out the sign of $dx^2 \wedge dx^1 \wedge dx^3$ as a multiple of
   $dx^1 \wedge dx^2 \wedge dx^3$, two ways: by Lemma 1.1 of 3C and by
   graded commutativity. (§2, 3C – one transposition; $(-1)^{1 \cdot 2} =
   +1$ for the two-past-one check confirms the method.)
5. Verify the divergence-form computation $d(F_1\, dy \wedge dz - F_2\, dx
   \wedge dz + F_3\, dx \wedge dy) = (\operatorname{div} F)\, dx \wedge dy
   \wedge dz$ term by term. (§6, 3C – each $dF_i$ lands in the slot the
   omitted differential leaves open, with the sign visible in the
   insertion rule.)
6. Prove that the integral over a point of a 0-form is the value of the
   form at the point if the point is positively oriented, and its negative
   otherwise. (§3, §6 – a point manifold with boundary has boundary the
   point itself, oriented outward-first.)
7. Prove that the chart integral of Section 3 extends to forms supported
   in finitely many disjoint chart domains, and prove additivity:
   $\int_M \omega + \eta = \int_M (\omega + \eta)$ for forms supported in
   disjoint chart domains. (§3 – linearity of the coefficient integrals;
   disjointness keeps the supports in separate charts so no double
   counting arises.)

**Problems.** The quick checks above tested recall. These chain several results and require
full written arguments; hints are included where the jump is large.

8. Prove that the boundary of $[0, 1]^2$ consists of its four edges, and
   write each edge's outward-first orientation explicitly. (Outward is
   $(0, -1)$ on the bottom, $(0, 1)$ on the top, $(-1, 0)$ on the left,
   $(1, 0)$ on the right; transport each through Lemma 2.1's convention.)
9. Check that for $n = 2$ the boundary orientation of $\partial \mathbb{H}^2$
   is $+dx$: take $w = e_x$ and verify $(-e_y, e_x)$ has positive
   determinant. (The determinant of the columns is $0 \cdot 0 - 1 \cdot (-1) = 1$.)
10. Compute $\int_{[0,1]^2} d(x y^2\, dy)$ directly and via Stokes, and
    confirm the two agree. (Direct: $d = y^2\, dx \wedge dy$, integral
    $1/3$. Stokes: only the right edge contributes, giving $\int_0^1 y^2 dy
    = 1/3$; the left edge carries $x = 0$.)

### The One-Line Reveal (for this page)

The entire page follows from one computation: *the fundamental theorem of
calculus applied to the coefficient of $dx^I$ in the $x_n$ direction.*
Orientation converts "signed volume" into a well-defined number, Fubini and
the change-of-variables formula make that number independent of the chart,
and the partition of unity then lets the same one-variable theorem run
simultaneously in every chart, with the boundary collecting exactly one
term per chart: that assembly is the generalised Stokes theorem, and the
classical theorems are its coordinate expansions.

### Where to go next

- [The Core Course hub](/17-core-course/) – Level 4 (measure and
  integration after Schilling, on the way to $L^p$ duality) and Level 5
  (complex analysis through forms; de Rham cohomology with Bott and Tu;
  algebra with Aluffi) complete the course. Under construction.
- [Level 3C: Differential Forms](/17-core-course/3c-forms/) – the exterior
  derivative, graded Leibniz, and pullback commutation that this page's
  proof assembles.
- Michael Spivak, *Calculus on Manifolds*, and Loring Tu, *An Introduction
  to Manifolds* ([Springer](https://link.springer.com/book/10.1007/978-1-4419-4000-6))
  – the two classical treatments; Spivak proves Stokes over chains with the
  same local-to-global architecture, Tu over manifolds with boundary.

**Next: [J6-J7: Submanifolds and Curvature](/17-core-course/j6-j7-geometry/).**
