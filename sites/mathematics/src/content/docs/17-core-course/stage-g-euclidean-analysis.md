---
date: 2026-11-11T00:00:00+00:00
title: "Stage G: Euclidean Analysis"
description: "Calculus rebuilt on the completed line: sequences by the shrinking-target game, series and the exchange of limits, the derivative as best linear approximation, the chain rule and Clairaut, the inverse function theorem, the elementary functions defined by power series, integration with the fundamental theorem, and the contraction principle delivering existence for differential equations."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Stage G: Euclidean Analysis", "url": "https://mathematics.wyattau.com/17-core-course/stage-g-euclidean-analysis"}]
}
</script>

**The Defect.** The line is complete (Stage D), algebra is classified
(Stage F), and still nothing moves. School calculus said
"[derivative](/glossary/) = slope" and "[integral](/glossary/) = area", taught as rules for
polynomials, and hid three holes the size of the subject. First:
"slope at a point" presupposes a [limit](/glossary/), and "limit" was never defined,
only gestured at with arrows. Second: the school rules silently
exchange limits with everything in sight, and some exchanges are
false. Third: the elementary functions, $\exp$, $\sin$, $\cos$, were
imported from applications as given objects with given properties,
when they should be *constructed* and their properties *proved*. The
naive conjecture: analysis is a bag of tricks. The repair: one
definition (the limit as a contract), one idea (the derivative as the
best linear approximation), one engine (the contraction principle),
and every school rule becomes a theorem with hypotheses.

**The One-Line Reveal.** <span class="wn-spoiler-inline" tabindex="0">A
limit is a contract (for every tolerance, eventually within it), a
derivative is the unique affine map that approximates a [function](/glossary/) to
first order at a point, integrals are limits of sums that completeness
guarantees exist, and the contraction principle iterates a
self-improving guess into a fixed point, which is how differential
equations are proved to have solutions at all.</span>

*The blur is deliberate: form your own reading of the page first, then
click it.*

**Scope.** Consumes Stage D (completeness: every limit theorem here is
D2 spent), Stage F (linear maps, norms, determinants for the inverse
function theorem), and Stage C (the rationals' density for
approximation arguments). Two uses are flagged forward-honestly: the
extreme and intermediate value theorems are *stated* here and *proved*
at H2 ([compactness](/glossary/)), and the [mean value theorem](/glossary/) stands on the extreme
value theorem. Formal witnesses pause for this page: the real number
system itself is past core Lean's built-ins. No new axioms; no new
debts.

## 1. Convergence of Sequences: the Contract

**Ponder 1 (invent the definition).** Before reading the definition:
"a [sequence](/glossary/) $a_1, a_2, a_3, \ldots$ converges to $L$" should [mean](/glossary/) the
terms approach $L$ and stay there. Invent this precisely. Your
definition must survive this attack: "the terms get close to $L$" is
satisfied by $0.9, 0.99, 0.999, \ldots$ relative to $1$, but also,
vacuously, by any sequence all of whose terms *happen* to equal $L$
twice. Closeness is not enough. What is?

<details class="wn-spoiler">
<summary>Compare your construction</summary>
<div class="wn-spoiler-body">

The missing ingredient is *permanence*: closeness that holds forever
after some point, not just sometimes. And closeness must be testable
at every tolerance, not one fixed accuracy. Put together: for every
tolerance $\varepsilon > 0$ there is a starting index $N$ such that
all terms from $N$ onward satisfy $|a_k - L| < \varepsilon$. This is
a contract: the challenger names any tolerance, however small, and
the definition must answer with a threshold beyond which the sequence
keeps the promise. If your definition quantified "there exists a
tolerance" instead of "for every", the attack beats it: one lucky
accuracy is not [convergence](/glossary/).

</div>
</details>

**Definition (convergence).** $a_k \to L$ when: for every
$\varepsilon > 0$ there exists $N$ such that for all $k \geq N$,
$|a_k - L| < \varepsilon$. The sequence **converges** if some $L$
works, and then $L$ is the **limit**, written $\lim a_k$. A sequence
with no limit **diverges**.

**Theorem (the limit is unique).** A sequence has at most one limit.

*Proof.* Suppose $a_k \to L$ and $a_k \to M$ with $L \neq M$; set
$\varepsilon := |L - M|/2 > 0$. The contracts give $N_1, N_2$; past
both, $|a_k - L| < \varepsilon$ and $|a_k - M| < \varepsilon$, so by
the triangle [inequality](/glossary/) $|L - M| \leq |L - a_k| + |a_k - M| <
2\varepsilon = |L - M|$: contradiction. $\blacksquare$

**Theorem (limit laws).** If $a_k \to a$ and $b_k \to b$, then $a_k + b_k \to a + b$, $a_k b_k \to ab$, and, if $b \neq 0$, $a_k / b_k
\to a/b$.

*Proof.* For the sum: $|(a_k + b_k) - (a + b)| \leq |a_k - a| +
|b_k - b|$; make each summand's tail small. For the product:
$|a_k b_k - ab| = |a_k (b_k - b) + b(a_k - a)| \leq |a_k|
\,|b_k - b| + |b|\,|a_k - a|$; convergent sequences are bounded
(take $\varepsilon = 1$ in the contract, bound the finite head by
the maximum of finitely many numbers), so $|a_k|$ is bounded and
both terms die. Quotients: subtract $a/b$ and divide, with $|b_k|$
bounded away from $0$ past some index. $\blacksquare$

**Theorem (completeness, spent).** A nondecreasing sequence bounded
above converges; more generally every [Cauchy sequence](/glossary/) (one whose
terms eventually all agree with each other: for every $\varepsilon >
0$ there is $N$ with $|a_k - a_j| < \varepsilon$ for $k, j \geq N$)
converges in $\mathbb{R}$.

*Proof.* For the nondecreasing bounded case: the set of values has a
supremum $L$ (Stage D's completeness), and the terms climb toward it
without passing it; formally, for every $\varepsilon$, $L -
\varepsilon$ is not an upper bound, so some $a_N > L - \varepsilon$,
and nondecreasingness keeps every later term in $(L - \varepsilon,
L]$. The Cauchy case reduces to this one: a Cauchy sequence is
bounded, and a bounded sequence has a convergent subsequence whose
limit is shown to drag the whole sequence with it (Problem 2).
$\blacksquare$

:::note[Quick check]

1. (E) State the convergence contract, with both quantifiers in order.
2. (M) Decide why "for every $\varepsilon$ there exists $N$" beats
   "the terms get arbitrarily close sometimes": exhibit a sequence
   whose terms get close sometimes without converging.
3. (M) Prove that $a_k = 1/k$ converges to $0$ by exhibiting $N$ for a
   given $\varepsilon$.
4. (M) Show $a_k = (-1)^k$ diverges using the uniqueness theorem.
5. (E) State the Cauchy contract, and how it differs from
   convergence's.
6. (M) Prove: $a_k \to a$ implies $|a_k| \to |a|$.
7. (H) Trap: a student exhibits, for every $\varepsilon$, some $k$
   with $|a_k| < \varepsilon$, and claims convergence. Diagnose the
   missing quantifier by testing $a_k = (-1)^k$ against the claim.
8. (H) Prove a convergent sequence is bounded, and decide whether the
   converse holds by testing the alternating sequence.

<details class="wn-spoiler">
<summary>Nudges (slots 7 and 8)</summary>
<div class="wn-spoiler-body">

Slot 7: the contract wants one $N$ that works for *all* later $k$;
the student's claim gives a different $k$ per $\varepsilon$.

Slot 8: bounded is an inequality; the alternating sequence bounds
every term by 1 while refusing to converge.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Past an index $N$ chosen after $\varepsilon$, every remaining term
sits within $\varepsilon$ of $L$: formally $|a_k - L| < \varepsilon$
for all $k \geq N$. The tempting shortcut is upgrading pointwise convergence to uniformity for free; the error is that the epsilon depends on the point unless a hypothesis forces it, and [continuity](/glossary/) of the limit is exactly what is at stake. **2.** The contract
demands a *uniform threshold past which closeness never fails*;
intermittent closeness satisfies no threshold. **3.** Given
$\varepsilon$, take $N > 1/\varepsilon$: then $1/k < \varepsilon$
for all $k \geq N$. **4.** If it converged to $L$, odd terms force
$|L + 1| \leq \varepsilon$ for every $\varepsilon$, so $L = -1$;
even terms force $L = 1$; uniqueness forbids both. **5.** Cauchy:
for every $\varepsilon$ there is $N$ with $|a_k - a_j| <
\varepsilon$ for all $k, j \geq N$; no candidate limit is
mentioned, which is why completeness is needed to turn it into
convergence.
**6.** The reverse triangle inequality gives $||a_k| - |a|| \leq |a_k - a|$, which dies by the contract. **7.** The limit is $0$: given $\varepsilon$, take $N > 1/\varepsilon$; every later term satisfies $|a_k| = 1/k < \varepsilon$. **8.** The contract with $\varepsilon = 1$ bounds the tail by $|a_N| + 1$; the finite head is bounded by the maximum of finitely many numbers.

The tempting error is reading Cauchy's contract as convergence itself: completeness is what closes that gap in $\mathbb{R}$, and the rationals -- where a sequence boxing in $\sqrt{2}$ is Cauchy with nowhere to land -- show the contract alone proves nothing.

</div>
</details>

:::

## 2. Series and the Exchange of Limits

**Definition ([series](/glossary/)).** The series $\sum_{k=1}^{\infty} c_k$ is the
limit, if it exists, of its partial sums $s_n := c_1 + \dots + c_n$.
The geometric series closes honestly now: $\sum x^k$ converges to
$1/(1 - x)$ for $|x| < 1$ (Stage B's finite identity plus Section 1's
limit laws, Problem 1), and diverges at $|x| \geq 1$.

**Theorem (comparison).** If $0 \leq c_k \leq d_k$ and $\sum d_k$
converges, then $\sum c_k$ converges.

*Proof.* The partial sums of $\sum c_k$ are nondecreasing and
bounded above by the limit of $\sum d_k$'s partial sums: Section 1's
completeness applies. $\blacksquare$

**Theorem (the ratio test).** If $c_k > 0$ and $c_{k+1}/c_k \leq r
< 1$ for all large $k$, then $\sum c_k$ converges.

*Proof.* Past the threshold, $c_{N + j} \leq r^j c_N$, and
$\sum r^j$ is geometric with ratio $r < 1$: comparison.
$\blacksquare$

**The monster (the exchange that fails).** Limits and infinite
processes do not commute automatically, and one example inoculates
against every future accident. Consider $f_k(x) := x^k$ on $[0, 1]$.
Each $f_k$ is continuous, and pointwise $f_k(x) \to f(x)$ where $f(x)
= 0$ for $x \in [0, 1)$ and $f(1) = 1$: the limit of continuous
functions is discontinuous. Continuity failed to survive the limit.
The diagnosis: near $x = 1$ the convergence is *slow*, and the
failure is uniformity. **Uniform convergence** demands: for every
$\varepsilon$ there is $N$ working for *all* $x$ at once. The
exchange theorems (limit of continuous functions is continuous;
integrals of limits are limits of integrals; derivatives commute with
limits) all hold under uniform convergence and can fail without it;
each is proved by one $\varepsilon/3$-style argument in Problem 3.

**Ponder (the autopsy).** In the failing example, exactly where does
the pointwise-only contract allow the damage?

<details class="wn-spoiler">
<summary>The autopsy</summary>
<div class="wn-spoiler-body">

The pointwise contract hands each $x < 1$ its own private $N(x)$, and
$N(x)$ blows up as $x \to 1$: there is no single $N$ serving all $x$
at tolerance $\varepsilon = 1/2$, because $\sup_x |x^k| = 1$ for
every $k$. Continuity of the limit fails at exactly the point where
the private thresholds diverge. This is the shape of every exchange
failure: the contract is satisfied locally but not uniformly, and the
theorem that would be exchanged needs one threshold, not a field of
them. (Forward-honesty marker: the full theory of uniformity is H4's
territory; this section supplies the definition and the vigilance.)

</div>
</details>

:::note[Quick check]

1. (E) Explain what the sum of a series means, and evaluate the geometric series
   at $x = 1/3$.
2. (M) State the comparison theorem and name the completeness fact it
   consumes.
3. (M) Show $\sum 1/k^2$ converges (which test, against what?).
4. (M) Give the pointwise limit of $f_k(x) = x^k$ on $[0, 1]$ and state
   why the limit is discontinuous.
5. (M) Formulate uniform convergence, and explain what it adds to the pointwise
   contract.
6. (M) Prove the harmonic series diverges by grouping terms in blocks
   $[2^m, 2^{m+1})$.
7. (H) Where do the limit laws enter the geometric series' evaluation?
8. (M) Why is $x^k$ on $[0, 1]$ the standard counterexample to
   exchanging limit and continuity?

<details class="wn-spoiler">
<summary>Nudges (slots 6 and 8)</summary>
<div class="wn-spoiler-body">

Slot 6: group dyadic blocks $[2^m, 2^{m+1})$ -- each block's sum is at least its shortest term times its length, so the partial sums grow like $m/2$.

Slot 8: each $f_k$ is continuous and the pointwise limit jumps at $x = 1$ -- ask what uniformity would have prevented exactly that.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Limit of partial sums; $\sum_{k \geq 0} (1/3)^k = 1/(1 -
1/3) = 3/2$. **2.** Pointwise domination by a convergent
nonnegative series forces convergence; it consumes the
nondecreasing-bounded case of completeness. **3.** Comparison
against $\sum 1/(k(k-1))$-style telescoping bounds, or $1/k^2 \leq
1/(k(k-1))$ for $k \geq 2$; alternatively $1/k^2 \leq 1/k$ is
useless (the harmonic series diverges by Problem 4). **4.** $f(x) = 0$ on $[0, 1)$, $f(1) = 1$: a jump at $1$ -- the exchange of limit and evaluation fails exactly at the jump. **5.** One threshold $N$
must serve every $x$ simultaneously at each tolerance; pointwise
allows a private threshold per point.
**6.** Each block's sum is at least its last term $2^{-(m+1)}$ times its length $2^m$, which is $1/2$: the partial sums exceed $m/2$ and are unbounded. **7.** The partial-sum identity $s_n = (1 - x^n)/(1 - x)$ needs $x^n \to 0$ (the contract) and passage to the limit in a quotient with nonvanishing denominator. **8.** Each $f_k$ is continuous, the pointwise limit exists, and the limit is discontinuous: continuity failed to survive a non-uniform limit, which is exactly the exchange the theorem forbids.

The tempting error is quoting the pointwise limit's continuity -- uniformity is precisely the hypothesis that preserves it.

</div>
</details>
:::

## 3. Continuity in Several Variables

**Definition (continuity).** A function $f: \mathbb{R}^n \to
\mathbb{R}^m$ is **continuous at** $p$ when $f(x) \to f(p)$ whenever
$x \to p$ (the limit contract with the distance $\|x - p\|$ doing
the measuring); $f$ is **continuous** when it is continuous
everywhere.

**Theorem (the sequential test).** $f$ is continuous at $p$ exactly
when, for every sequence $x_k \to p$, the images satisfy $f(x_k) \to
f(p)$.

*Proof.* The epsilon-contract for $f(x) \to f(p)$ says: every ball
around $f(p)$ contains $f$ of a whole ball around $p$. The sequence
condition fails exactly when some sequence sneaks into the
$p$-ball while its images flee the $f(p)$-ball, which is precisely
the epsilon-contract failing (Problem 5 runs both directions).
$\blacksquare$

**The monster (coordinatewise fails).** For $n = 2$, let $g(x, y) :=
\dfrac{xy}{x^2 + y^2}$ for $(x, y) \neq (0, 0)$, $g(0, 0) := 0$.
Approach the origin along the $x$-axis: $g(t, 0) = 0 \to 0$. Along
the diagonal $x = y$: $g(t, t) = 1/2 \to 1/2$. Every line through
the origin gives its own answer, and two of them already disagree,
so $\lim_{(x,y) \to 0} g$ does not exist and $g$ is discontinuous at
the origin, *even though* $g$ is continuous in each coordinate
separately: for fixed $x$, $y \mapsto g(x, y)$ is a rational function
continuous wherever defined. Coordinatewise continuity is not
continuity.

:::note[Quick check]

1. (E) Formulate continuity at a point as a limit contract, and say what each quantifier controls.
2. (M) State the sequential test.
3. (H) In the monster $g = xy/(x^2 + y^2)$ (with $g(0, 0) := 0$),
   compute the limit along $y = 2x$ and compare with the diagonal.
4. (M) Where does $g$'s coordinatewise continuity hold, and what does
   the example prove?
5. (M) Explain how the multivariable limit laws extend the single-[variable](/glossary/) ones (sums, products, compositions
   with continuous functions).
6. (M) Prove $f(x, y) = xy$ is continuous at the origin by the
   contract.
7. (M) Compute $g(t, t^2)$ for $g = xy/(x^2 + y^2)$ and compare with
   the axis and diagonal paths.
8. (M) State the composition law for continuous functions.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: fix $y = 0$ then $x = 0$ separately -- each coordinatewise slice is continuous, yet the joint limit depends on the path.

Slot 7: along $y = t^2$ the ratio tends to $1/2$, along $y = 0$ it tends to $0$ -- the paths disagree.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** For every $\varepsilon > 0$ there is $\delta > 0$ such that
$\|x - p\| < \delta$ implies $\|f(x) - f(p)\| < \varepsilon$.
**2.** Continuous at $p$ iff $x_k \to p$ implies $f(x_k) \to
f(p)$. **3.** $g(t, 2t) = 2t^2/(5t^2) = 2/5$: a third value, after
$0$ and $1/2$; the full limit cannot exist. **4.** Everywhere on
its [domain](/glossary/) except the origin (fixed $x \neq 0$ gives a continuous
rational function; the axes give $0$); it proves that separate
coordinate continuity does not give joint continuity. **5.** Sums
and products by the limit laws per coordinate; composition: if $f$
is continuous at $p$ and $g$ continuous at $f(p)$, then $g \circ f$
is continuous at $p$ (sequential test, one line).
**6.** $|xy| \leq (x^2 + y^2)/2 = \|(x, y)\|^2 / 2$; given $\varepsilon$, take $\delta := \sqrt{\varepsilon}$: then $|f| < \varepsilon/2 < \varepsilon$ inside the ball. **7.** $g(t, t^2) = t^3/(t^2 + t^4) = t/(1 + t^2) \to 0$: a third path value, after $0$ (axes) and $1/2$ (diagonal); any one disagreement already kills the limit. **8.** If $f$ is continuous at $p$ and $g$ is continuous at $f(p)$, then $g \circ f$ is continuous at $p$: one line with the sequential test.

The trap is reading continuity in each variable separately as joint continuity: the monster $xy/(x^2+y^2)$ is coordinatewise continuous at the origin yet path-dependent, so the exchange fails.

</div>
</details>

:::

## 4. The Derivative in Several Variables

**Ponder (invent the definition).** In one variable, "derivative =
slope" lives on the line: the graph near a point looks like a line
with that slope. In several variables there is no single slope to
read off. Invent the object that replaces the line: what is the best
linear-scale description of $f$ near $p$, and in what sense is it
"best"?

<details class="wn-spoiler">
<summary>Compare your construction</summary>
<div class="wn-spoiler-body">

The replacement for "the tangent line" is the **best affine map**: a
linear map $L: \mathbb{R}^n \to \mathbb{R}^m$ such that
$$f(p + h) = f(p) + L h + r(h), \qquad \frac{\|r(h)\|}{\|h\|} \to 0
\text{ as } h \to 0.
$$
the error is not merely small (adding the zero map also gives small
error); it is small *relative to the step size*: first-order
accurate. "Best" means exactly this: any other linear candidate
differs from $L$ by an error that is only first-order, so $L$ is
unique once the first-order accuracy is demanded (Problem 1). The
[matrix](/glossary/) of $L$ is the **Jacobian** of $f$ at $p$, written $Df(p)$.

</div>
</details>

**Definition (differentiable).** $f$ is **differentiable at $p$**
when such an $L$ exists; its matrix is $Df(p)$, whose $(i, j)$
entry is the [partial derivative](/glossary/) $\partial f_i / \partial x_j (p)$
when the coordinates are standard (take $h$ along the $j$-th
coordinate axis: the definition collapses to the one-variable
derivative of $f_i$ in that direction).

**The monster (partials exist, differentiability fails).** The same
$g$ from Section 3 has $\partial g / \partial x (0, 0) = 0$ and
$\partial g / \partial y (0, 0) = 0$ (each coordinate slice is
identically $0$ near the origin along the axes), so if $g$ were
differentiable its Jacobian would be the zero map, forcing $g(h) /
\|h\| \to 0$; but along the diagonal $g(t, t)/\|(t,t)\| = (1/2)/
(\sqrt{2}\,|t|)$, which diverges. Partial derivatives all exist
without differentiability: the coordinate slices sample only $n$
directions out of infinitely many.

:::note[Quick check]

1. (M) Formulate differentiability at $p$ so the error term's order is explicit. term made explicit.
2. (M) Prove uniqueness of the approximating linear map.
3. (H) Compute the Jacobian of $f(x, y) = (xy, x + y)$ at $(1, 2)$.
4. (E) Why does the existence of all partials not give
   differentiability, by the function $g = xy/(x^2 + y^2)$?
5. (M) What does differentiability at $p$ imply about continuity at $p$,
   and why?
6. (E) Compute both partial derivatives of $f(x, y) = (x^2 y, y^3)$
   at the origin.
7. (M) Why is the zero map the only candidate Jacobian for $g =
   xy/(x^2 + y^2)$ at the origin, and what refutes it?
8. (M) Separate what differentiability implies about continuity from what it does not imply.t it does not,
   about partial derivatives.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 4)</summary>
<div class="wn-spoiler-body">

Slot 2: if two linear maps both approximate $f(p+h) - f(p)$ to order $o(|h|)$, their difference is $o(|h|)$ AND linear -- only the zero map is both.

Slot 4: the monster $xy/(x^2+y^2)$ has both partials at the origin yet is discontinuous there -- partials probe axes, not paths.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** There is a linear $L$ with $f(p + h) = f(p) + Lh + r(h)$ and
$\|r(h)\| / \|h\| \to 0$ as $h \to 0$. **2.** If $L_1, L_2$ both
work, their difference $M = L_1 - L_2$ satisfies $\|Mh\| \leq
\|r_1(h)\| + \|r_2(h)\| = o(\|h\|)$; scaling $h$ down any fixed
direction forces $Mh = 0$ for every direction, so $M = 0$. **3.**
$Df = \begin{pmatrix} y & x \\ 1 & 1 \end{pmatrix}$, so at $(1,
2)$: $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. **4.** Partials
sample axis directions only; differentiability demands first-order
accuracy in *every* direction, and $g$'s diagonal behaviour refutes
it. **5.** Continuity: $f(p + h) - f(p) = Lh + r(h) \to 0$ since
$\|Lh\| \leq \|L\| \|h\|$ and $r$ is $o(\|h\|)$.
**6.** $\partial f / \partial x = (2xy, 0)$, which is $(0, 0)$ at the origin; $\partial f / \partial y = (x^2, 3y^2)$, also $(0, 0)$: the Jacobian is the zero matrix. **7.** Both coordinate slices of $g$ vanish on the axes, so both partials are $0$ and differentiability would force the zero Jacobian, demanding $g(h)/\|h\| \to 0$; the diagonal [divergence](/glossary/) refutes it. **8.** Differentiable at $p$ implies continuous at $p$ (the linear and error terms both vanish); continuity implies nothing about whether partial derivatives exist.

The trap is treating the existence of partial derivatives as differentiability: partials probe the coordinate axes only, and the monster function is the standing counterexample.

</div>
</details>

:::

## 5. The Chain Rule, Partials, and Clairaut

**Theorem ([chain rule](/glossary/)).** If $f$ is differentiable at $p$ and $g$
is differentiable at $f(p)$, then $g \circ f$ is differentiable at
$p$ with $D(g \circ f)(p) = Dg(f(p)) \circ Df(p)$: the Jacobians
compose as linear maps.

*Proof.* Write the two first-order expansions and compose them:
$(g \circ f)(p + h) = g(f(p) + Df(p) h + r(h)) = g(f(p)) + Dg(f(p))
(Df(p) h + r(h)) + s(Df(p) h + r(h))$ with $\|r(h)\|/\|h\| \to 0$
and $\|s(k)\|/\|k\| \to 0$. The total error is
$Dg(f(p)) r(h) + s(Df(p) h + r(h))$; the first term is $o(\|h\|)$
since $Dg(f(p))$ is a fixed linear map, and the second is
$o(\|Df(p) h + r(h)\|) \leq o(\|h\|)$ because $\|Df(p)h\| \leq
\|Df(p)\| \|h\|$ and $r$ is smaller still. $\blacksquare$

*In words:* first-order errors compose by linear-algebra bookkeeping,
and the remainder terms stay negligible because linear maps scale
errors by a fixed constant, never amplifying them superlinearly.

**Theorem ($C^1$ implies differentiable).** If all partial
derivatives of $f$ exist and are continuous near $p$, then $f$ is
differentiable at $p$.

*Proof sketch.* Split the path from $p$ to $p + h$ into $n$
coordinate steps, apply the one-variable mean value theorem to each
step (the MVT is stated below with its debt flagged), and add: the
result is $Df(p) h$ plus a sum of terms each carrying a factor
$\to$ the difference between a partial derivative at an
intermediate point and at $p$, which the continuity of the partials
makes small. The full write-up is Problem 4. $\blacksquare$

**Theorem (MVT and Clairaut).** The one-variable **mean value
theorem**: a function continuous on $[a, b]$ and differentiable on
$(a, b)$ has some $c$ with $f(b) - f(a) = f'(c)(b - a)$. (Statement
here; its proof via Rolle's theorem, which turns the conclusion into
the [extreme value theorem](/glossary/)'s work, is H2, where compactness is
built. Forward-honesty marker: this theorem is consumed below, not
proved here.) And **Clairaut's theorem**: if both second partials
of $f$ exist and are continuous near $p$, then
$\frac{\partial^2 f}{\partial x \partial y}(p) =
\frac{\partial^2 f}{\partial y \partial x}(p)$: the mixed partials
agree.

*Proof (Clairaut).* Apply the MVT twice to the finite difference
$\Delta := f(p + h e_1 + k e_2) - f(p + h e_1) - f(p + k e_2) +
f(p)$: once in the $e_1$-direction at two $e_2$-offsets, once in
$e_2$; comparison gives $\Delta = h k \, \partial^2 f / \partial y
\partial x (\text{some point}) = h k \, \partial^2 f / \partial x
\partial y (\text{some other point})$. Divide by $hk$, send $h, k
\to 0$, and continuity of the second partials makes both sides
converge to their respective mixed partials at $p$; the shared
middle expression forces equality. $\blacksquare$

:::note[Quick check]

1. (M) Derive the chain rule in matrix form, and say why the composition is matrix multiplication.
2. (H) Where do the two remainder terms in the chain rule proof get
   their $o(\|h\|)$ estimates?
3. (M) Formulate the $C^1$-differentiability theorem, and name the tool its proof consumes.d name the tool its
   proof borrows per coordinate step.
4. (M) Explain the MVT's hypotheses, and which stage owns its proof.wns its proof.
5. (M) Formulate Clairaut's theorem, and explain the role continuity of the second partials plays.e second partials
   plays.
6. (M) Compute $D(g \circ f)'$ at $t = 1$ for $g(t) = (t, t^2)$ and
   $f(x, y) = xy$.
7. (E) Check Clairaut's hypotheses precisely -- where does continuity of the second partials enter?
8. (H) Why must $Df(p)$ be a bounded (linear) map in the chain rule's
   error estimate?

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 8)</summary>
<div class="wn-spoiler-body">

Slot 2: each differentiability hypothesis gives a remainder $o(|k|)$ -- the chain rule proof needs both remainders to vanish against $|Dg||h|$.

Slot 8: the remainder estimate divides by $|h|$ -- a linear map must be bounded for that division to mean anything.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $D(g \circ f)(p) = Dg(f(p)) \, Df(p)$, matrix product in
this order. **2.** $Dg(f(p)) r(h)$: fixed linear map applied to an
$o(\|h\|)$ term; the $s$-term: its argument is $O(\|h\|)$ and $s$
is $o$ of its argument. **3.** Continuous partials near $p$ give
differentiability at $p$; each coordinate step borrows the one
variable MVT. **4.** Continuous on $[a,b]$, differentiable on
$(a,b)$; H2 owns the proof (via Rolle and the extreme value
theorem). **5.** Continuous second partials commute; continuity is
what lets the MVT's intermediate points converge to $p$ carrying
their second-partial values with them.
**6.** $Dg(1) = (1, 2)^T$ and $Df(1, 1) = (y, x) = (1, 1)$; the chain rule gives $(1, 1) \cdot (1, 2)^T = 3$. **7.** Both second partials exist and are continuous near the point; then the two mixed partials are equal at the point. **8.** The estimate $\|Df(p) h\| \leq \|Df(p)\| \, \|h\|$ needs a bounded operator; without it, the composed remainder would not stay first-order small.

The trap is applying the chain rule at a point where only one factor is differentiable: $C^1$ on a neighbourhood, not differentiability at a lone point, is what the proof consumes.

</div>
</details>

:::

**Bounded partials, and what a region's shape can spoil.** The
bounded-partials theorem (Rudin's 9.7) runs Section 5's machinery toward a
bonus conclusion: if all first partials of $f$ exist and are bounded on an
open ball, then $f$ is continuous there. The proof walks from $p$ to
$p + h$ along the coordinate directions one leg at a time; the one-variable
mean value theorem prices each leg at a partial derivative at an
intermediate point, and a bound $B$ on all partials sums the legs into
$\|f(p + h) - f(p)\| \leq nB\|h\|$-style control: continuity with a
Lipschitz flavour. Three sharpness notes live in the hypotheses. Boundedness
is a neighbourhood condition, not a pointwise one: Section 4's monster
carries both partials at the origin, each equal to $0$, yet is
discontinuous there, because its partials blow up on every neighbourhood.
Continuity in each variable separately is a weaker certificate still, and
the same monster refutes the upgrade. Existence of every directional
derivative is weaker than differentiability too: for $f(x, y) =
\frac{x^2 y}{x^4 + y^2}$ (extended by $0$), the quotient along a direction
$(a, b)$ with $b \neq 0$ tends to $\frac{a^2}{b}$, so every directional
derivative exists yet the assignment is not linear in the direction, while
the parabolic path $y = x^2$ holds the value $\frac{1}{2}$ off the origin:
two paths, disagreement, no joint limit. Last, the region's geometry: the
leg-by-leg argument needs every leg inside the region, which convexity or
the ball buys for free. On a non-convex region the continuity conclusion
survives (it is local; balls inside the region suffice), but global control
does not: the polar angle $\theta$ on the slit annulus satisfies
$\|\nabla \theta\| \leq 1$, is continuous, and still differs by nearly
$2\pi$ between the two sides of the slit, whose chord exits the region.
And the zero-gradient companion (Rudin's 9.10): all partials vanishing on
an open convex set force $f$ constant, by one segment and the chain rule.

:::note[Quick check]

1. (M) Prove: if all first partials of $f$ are bounded by $B$ on an open
   ball, then $f$ is continuous there, by walking the coordinate legs and
   pricing each with the one-variable mean value theorem.
2. (M) Identify the step of that proof where the region's shape enters,
   and explain why working inside a ball makes the shape condition free.
3. (H) Section 4's monster $g = xy/(x^2 + y^2)$ has both partials equal
   to $0$ at the origin yet is discontinuous there. Reconcile this with
   the bounded-partials theorem by examining the partials near the origin.
4. (E) The monster is continuous along each axis-parallel slice through
   the origin. Decide what such slice-wise continuity certifies about the
   two-dimensional limit.
5. (H) For $f(x, y) = \frac{x^2 y}{x^4 + y^2}$ with $f(0, 0) := 0$,
   compute the difference quotient along an arbitrary direction $(a, b)$,
   and exhibit a path to the origin on which $f$ stays away from
   $f(0, 0)$.
6. (M) Prove: if every partial derivative of $f$ vanishes on an open
   convex set, then $f$ is constant there.
7. (M) Explain why the constant-value conclusion survives on any
   connected open region, and what convexity was really buying in the
   one-segment proof.
8. (H) On the slit annulus the polar angle $\theta$ satisfies
   $\|\nabla \theta\| \leq 1$ and is continuous, yet two points across
   the slit at distance about $0.02$ carry $\theta$-values apart by
   nearly $2\pi$. Diagnose which step of the segment argument dies, and
   what this says about global estimates on non-convex regions.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 8)</summary>
<div class="wn-spoiler-body">

Slot 3: compute the partial of $g$ with respect to $x$ for $(x, y)$ off
the origin and evaluate it on the line $x = 0$; the output $1/y$ tells
you what the boundedness hypothesis forbids.

Slot 8: the chord between the two points crosses the slit, so it is not
available as a route; the mean value theorem prices legs only where the
legs live.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Walk from $p$ to $p + h$ along one coordinate direction at a time;
each leg is a one-variable function on an interval inside the ball, so
the mean value theorem converts its change into a partial at some
intermediate point, bounded by $B$; summing over the $n$ legs gives
$|f(p + h) - f(p)| \leq nB\|h\|_{\infty} \leq nB\|h\|$, which dies as
$h \to 0$: continuity, with the sharper shape of a Lipschitz estimate.
The tempting shortcut applies the mean value theorem to the whole chord
at once; only the leg-by-leg version is licensed by partial derivatives
alone.

**2.** Every leg of the walk must stay inside the region where the
partials exist and are bounded; a ball contains each coordinate segment
from $p$ to $p + h$ automatically, so inside a ball the shape condition
costs nothing.

**3.** Off the axes the partial in $x$ reads $\frac{y(y^2 - x^2)}{(x^2 +
y^2)^2}$, which on the line $x = 0$ equals $\frac{1}{y}$ and blows up as
$y \to 0$: the partials are unbounded on every neighbourhood of the
origin, so the theorem's hypothesis is never in force there. The result
shows the uniform bound was doing real work, not decoration.

**4.** Nothing about the joint limit: axis-parallel slices sample only
the coordinate directions, while the two-dimensional limit sees every
path; the monster's diagonal value disagrees with its axis value, so the
joint limit fails despite clean slices.

**5.** The quotient along $(a, b)$ is $\frac{a^2 b}{t^2 a^4 + b^2}$,
which tends to $\frac{a^2}{b}$ for $b \neq 0$ (and is identically $0$
when $b = 0$), so a directional derivative exists in every direction,
but the values are not linear in $(a, b)$. Along the parabola $y = x^2$
the function equals $\frac{1}{2}$ for all $x \neq 0$, so $f$ is
discontinuous at the origin: existence of all directional derivatives
certifies nothing about continuity, let alone differentiability.

**6.** Join $x$ to $y$ by the segment, which convexity keeps inside the
set; the restriction $g(t) = f(x + t(y - x))$ has derivative
$Df \cdot (y - x) = 0$ along it, so the one-variable result makes $g$
constant and $f(x) = f(y)$.

**7.** A connected open region admits polygonal routes between any two
of its points; the argument re-runs on each straight piece, so the
conclusion holds with finitely many segments. Convexity bought a single
segment, a bookkeeping convenience rather than a necessary hypothesis.

**8.** The straight chord is the only route the segment argument can
price, and it exits through the slit, so no global constant multiplies
distance into $\theta$-difference: bounded partials give continuity (a
local property) but never a global Lipschitz bound on a region whose
geometry forces long detours.

The trap is reading the boundedness hypothesis as pointwise: both
partials of the monster equal $0$ at the origin, yet the function is
discontinuous there, because a uniform bound must hold on a whole
neighbourhood and the monster's partials blow up on every one.

</div>
</details>

:::

## 6. The Inverse Function Theorem

**The question, made concrete.** The polar-to-cartesian map and the
map $(x, y) \mapsto (e^x \cos y, e^x \sin y)$ are locally
invertible, while $(x, y) \mapsto (x^2, y)$ is not (its first
coordinate folds the line, and no neighbourhood of a point on the
fold is injective). What data about $Df(p)$ decides whether $f$ is
invertible near $p$, with a differentiable inverse?

**Ponder 1 (attempt the one-dimensional reading).** The map $f(x) := x^2$ is locally invertible near $x = 1$ and near $x = -1$, but not near $0$. Attempt to read the decision off the derivative, and then generalise: what should the condition be for a plane map?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Near $1$: $f' = 2 \neq 0$, the map is locally one-to-one with inverse $\sqrt{y}$ (smooth off $0$). Near $0$: $f' = 0$ and the fold appears. The condition in the plane: $\det Df(p) \neq 0$: the derivative must be an invertible linear map, the exact generalisation of a nonzero slope.

</div>
</details>

**Theorem (inverse function theorem).** Let $f: \mathbb{R}^n \to
\mathbb{R}^n$ be $C^1$ near $p$. If $\det Df(p) \neq 0$, then there
are neighbourhoods $U$ of $p$ and $W$ of $f(p)$ such that $f: U \to
W$ is a bijection, its inverse is $C^1$, and
$D(f^{-1})(f(p)) = (Df(p))^{-1}$: the inverse's Jacobian is the
inverse matrix.

*Proof sketch.* The engine is the contraction mapping principle
(Section 9): rewriting $y = f(x)$ as the fixed-point problem $x =
x + A(y - f(x))$ with $A := (Df(p))^{-1}$, the update map is a
contraction on a small ball around $p$, because $Df$'s continuity
makes $I - A \, Df(x)$ uniformly small near $p$. Each $y \in W$ has
exactly one fixed point, giving the local inverse; differentiating
the identity $f^{-1}(f(x)) = x$ by the chain rule gives the inverse
Jacobian. The full write-up is staged across Problem 5 and Section
9. $\blacksquare$

*In words:* where the Jacobian is invertible, the function is locally
a small wobble away from its own linearisation, and invertible
linear maps stay invertible under small wobbles, carrying their
differentiable inverses with them.

:::note[Quick check]

1. (E) Separate the theorem's hypothesis from its conclusion, and say which hypothesis does the work.
2. (M) Compute $Df(p)^{-1}$ for $f(x, y) = (e^x \cos y, e^x \sin y)$ at
   $p = (0, 0)$.
3. (H) Why does $\det Df(p) = 0$ genuinely kill local invertibility, in
   the example $(x, y) \mapsto (x^2, y)$?
4. (H) What role does $C^1$ (not mere differentiability at one point)
   play in the proof sketch?
5. (M) Derive the inverse's Jacobian formula by applying the chain
   rule to $f^{-1} \circ f = \mathrm{id}$.
6. (M) Compute $\det Df$ for $f(x, y) = (x^2, y)$ at $(1, 0)$ and
   $(0, 0)$, and state where local invertibility holds.
7. (M) Derive the inverse Jacobian formula, and match it with the one-dimensional analogue $(f^{-1})' = 1/f'$.e-dimensional
   reading.
8. (M) Identify the two theorems the inverse function theorem's proof consumes, and where each enters.eorem's proof
   rests on.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 4)</summary>
<div class="wn-spoiler-body">

Slot 3: if $\det Df(p) = 0$, the linear map crushes a direction -- an inverse would have to blow that direction back up, contradicting boundedness.

Slot 4: $C^1$ makes $\det Df$ continuous, so nonvanishing at $p$ spreads to a neighbourhood -- that is what buys local invertibility.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\det Df(p) \neq 0$ with $f$ of class $C^1$ near $p$ gives
local bijection onto a neighbourhood of $f(p)$, with $C^1$ inverse
whose Jacobian is the inverse matrix. **2.** $Df(0, 0) =
\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$, so the inverse is
itself. **3.** $x \mapsto x^2$ has $D = 0$ at the origin, and the
folding means two inputs share one output near $0$: no local
injectivity, hence no inverse. **4.** The contraction estimate needs
$Df$ to stay close to $Df(p)$ on a whole neighbourhood, which is
continuity of the derivative, not just its existence at $p$. **5.** Composing $f^{-1} \circ f = \mathrm{id}$ and differentiating
by the chain rule: $D(f^{-1})_{f(p)} \, Df_p = I$, so
$D(f^{-1})(f(p)) = (Df(p))^{-1}$; the hypothesis needed is that
$Df_p$ is invertible.
**6.** $\det Df = 2x$: it is $2$ at $(1, 0)$, where the map is locally invertible, and $0$ at $(0, 0)$, the fold where two inputs share one output. **7.** $D(f^{-1})(q) = (Df(f^{-1}(q)))^{-1}$; in one variable, the inverse's derivative is the reciprocal of the derivative at the preimage. **8.** The contraction mapping principle (Section 9) for the local inverse's existence, and the chain rule for its Jacobian.

The trap is reading local invertibility off $\det Df(p) \neq 0$ alone without the continuity hypothesis: the proof needs the [determinant](/glossary/) to stay nonzero nearby, which is exactly what $C^1$ provides.

</div>
</details>

:::

## 7. The Elementary Functions via Power Series

**The construction.** On the completed line, define the exponential
function by its power series, the limit of polynomials whose
existence is Section 2's convergence theory spent:

$$
\exp(x) := \sum_{k=0}^{\infty} \frac{x^k}{k!},
$$

which converges for every real $x$ (the ratio test: the ratio of
successive terms is $x/(k+1) \to 0 < 1$). Then $\sin x := \sum
(-1)^k x^{2k+1}/(2k+1)!$ and $\cos x := \sum (-1)^k x^{2k}/(2k)!$,
convergent for every $x$ by the same test. These definitions, not
imports, are the functions; every property is now a theorem.

**Theorem (the exponential law).** $\exp(a + b) = \exp(a)
\exp(b)$ for all $a, b$.

*Proof.* Multiply the two series term by term and collect by total
degree (Cauchy's product theorem, whose uniform-convergence proof
is Problem 3): the coefficient of $x^n$ in the product is
$\sum_{j=0}^{n} \frac{a^j}{j!} \frac{b^{n-j}}{(n-j)!} =
\frac{1}{n!} \sum_j \binom{n}{j} a^j b^{n-j} = \frac{(a + b)^n}{n!}$
by Stage B's [binomial](/glossary/) law. The series thus multiply exactly as the
school rule says. $\blacksquare$

**Theorem (differential characterisation).** $\exp' = \exp$,
$\cos' = -\sin$, $\sin' = \cos$ (term-by-term [differentiation](/glossary/) of
power series, justified by uniform convergence of the derived series
on bounded intervals); $\sin^2 + \cos^2 = 1$ (differentiate the left
side: it is constant, and its value at $0$ is $1$).

**Definition ($\pi$ and periodicity).** Let $\pi := 2 \inf\{t > 0 :
\cos t = 0\}$ (the set is nonempty because $\cos 2 < 0$ by direct
series comparison, and the infimum exists by completeness). Then
$\sin(\pi/2) = 1$, and the addition laws $\sin(a + b) = \sin a \cos
b + \cos a \sin b$ (expand $\exp(i(a+b))$ and take real and
imaginary parts) yield periodicity: $\cos(x + \pi) = -\cos x$ and
$\sin(x + 2\pi) = \sin x$. The elementary functions are now
constructed objects with proved behaviour, and the school tables are
theorems.

:::note[Quick check]

1. (M) Why does $\sum x^k / k!$ converge for every $x$?
2. (M) Compute the coefficient of $x^n$ in the Cauchy product, and name the convergence fact the rearrangement consumes.product, and which
   Stage B theorem evaluates the sum.
3. (M) Derive $\exp' = \exp$ from the series.
4. (H) Prove $\sin^2 + \cos^2 = 1$ by the derivative trick, including
   the constant's value.
5. (M) Explain how $\pi$ enters through the zero of $\cos$, and which completeness fact guarantees that zero.ness fact the
   definition consumes.
6. (M) Sum the exponential series through $k = 7$ and state
   $\exp(1)$ to two decimal places.
7. (M) Derive $\cos' = -\sin$ term by term.
8. (H) Prove $\sin^2 + \cos^2 = 1$ from a vanishing derivative plus
   one value.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: differentiate $\sin^2 + \cos^2$ -- a function with vanishing derivative is constant, and the constant is read off at $x = 0$.

Slot 8: the vanishing-derivative argument needs ONE value to fix the constant -- evaluate at $x = 0$, where both series are known.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Ratio test: $\frac{|x|^{k+1}}{(k+1)!} \frac{k!}{|x|^k} =
\frac{|x|}{k+1} \to 0 < 1$. **2.** $\frac{1}{n!} \sum_j
\binom{n}{j} a^j b^{n-j}$; the binomial law evaluates it as
$(a+b)^n / n!$. **3.** Differentiate term by term (justified on
bounded intervals by uniform convergence of the derived series):
$\frac{d}{dx} \sum x^k/k! = \sum_{k \geq 1} x^{k-1}/(k-1)! =
\exp(x)$. **4.** The derivative of $\sin^2 + \cos^2$ is $2 \sin
\cos - 2 \cos \sin = 0$, so it is constant; at $0$ it is $0 + 1 =
1$. **5.** $\pi := 2 \inf\{t > 0 : \cos t = 0\}$; the infimum
exists by completeness (D2), with nonemptiness checked by the
series bound $\cos 2 < 0$.
**6.** $1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 + 1/720 + 1/5040 = 2.71825\ldots$: $\exp(1) \approx 2.72$. **7.** Differentiating $(-1)^k x^{2k+1}/(2k+1)!$ term by term gives $(-1)^k x^{2k}/(2k)!$: exactly the cosine series with matching signs. **8.** The derivative of $\sin^2 + \cos^2$ is $0$, so the function is constant (the mean value theorem's zero-derivative case), and at $0$ the value is $1$.

The trap is differentiating the series term by term without justification: term-by-term differentiation is licensed by uniform convergence of the differentiated series on bounded intervals.

</div>
</details>

:::

## 8. Integration and the Fundamental Theorem

**Ponder (invent the integral).** "Area under the curve" is not a
definition until area is. For a continuous $f$ on $[a, b]$: invent
the number from below and from above, and say why the two
constructions must agree. (Hint: Stage D gave you the tool for
forcing two quantities to meet.)

<details class="wn-spoiler">
<summary>Compare your construction</summary>
<div class="wn-spoiler-body">

Lower sums: chop $[a, b]$ into subintervals, take the infimum of $f$
on each, sum the rectangle areas; the supremum over all chopplings
is the **lower integral**. Upper sums: dual construction with the
supremum, giving the **upper integral**; lower $\leq$ upper always.
They agree for continuous $f$ because continuity is *uniform* on a
closed interval (the Heine-Cantor theorem, whose proof spends
compactness and is H2's: forward-honesty marker, stated here, proved
there): for every $\varepsilon$ there is a chopping fine enough that
sup and inf on each piece differ by less than
$\varepsilon/(b-a)$, squeezing the two integrals together. The
common value is $\int_a^b f$.

</div>
</details>

**Theorem (the [fundamental theorem of calculus](/glossary/)).** Let $f$ be
continuous on $[a, b]$. Define $F(x) := \int_a^x f$. Then $F$ is
differentiable with $F' = f$. Conversely, if $G$ is any
differentiable function on $[a, b]$ with $G' = f$ (continuous),
then $\int_a^b f = G(b) - G(a)$.

*Proof.* First part: the difference quotient is $\frac{1}{h}
\int_x^{x+h} f$, which the MVT-shaped estimate $\big| \frac{1}{h}
\int_x^{x+h} f - f(x) \big| \leq \sup_{t \in [x, x+h]} |f(t) -
f(x)|$ pushes to $0$ by continuity of $f$ at $x$. Second part: let
$H := G - F$; then $H' = f - f = 0$ on $[a, b]$, so $H$ is constant
by the MVT (H2's, as flagged), and $H(b) = H(a)$ rearranges to the
claim. $\blacksquare$

*In words:* area accumulation and differentiation undo each other:
the first part says the running area has instantaneous rate equal to
the height; the second says any [antiderivative](/glossary/) differs from the
running area by a constant, which is the school evaluation rule with
its licence finally printed.

:::note[Quick check]

1. (E) Define lower and upper integrals, and state which theorem makes
   them meet for continuous integrands.
2. (M) Formulate the two halves of the fundamental theorem, and say which direction each proof needs.em.
3. (H) In the first half's proof, what estimate drives the difference
   quotient to $f(x)$?
4. (H) Why does the second half need the MVT, and where is that proof
   actually located in the course?
5. (M) Compute $\int_0^1 x^2$ from the definition as the limit of
   Riemann-style lower sums (Stage B's sum identity is available).
6. (M) Why can a lower integral never exceed the upper integral?
7. (M) Derive the evaluation rule for $\int_0^1 x^2$ from the antiderivative, rather than from the limit of sums.from the
   fundamental theorem, and verify it.
8. (M) Identify the theorem that forces upper and lower sums to meet, and where its proof consumes completeness.ums meet for
   continuous integrands, and the stage that proves it.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 4)</summary>
<div class="wn-spoiler-body">

Slot 3: on each subinterval the inf and sup of $x^2$ differ by at most the mesh times the derivative bound -- sum the telescoping differences.

Slot 4: the MVT turns a difference of values into a derivative times an interval length -- that is what collapses the [Riemann sum](/glossary/).

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Supremum of lower sums and infimum of upper sums over all
chopplings; uniform continuity (Heine-Cantor, proved at H2) makes
them equal for continuous $f$. **2.** $F(x) = \int_a^x f$ satisfies
$F' = f$; and any antiderivative $G$ of continuous $f$ obeys
$\int_a^b f = G(b) - G(a)$. **3.** The height estimate: $\big|
\frac{1}{h} \int_x^{x+h} f - f(x) \big| \leq \sup_{[x, x+h]} |f -
f(x)| \to 0$ by continuity at $x$. **4.** It needs that zero
derivative forces constancy, which is the MVT's work, proved at H2
from the extreme value theorem. **5.** Equal subdivisions give
lower sum $\frac{1}{n} \sum_{j} ((j-1)/n)^2 = \frac{(n-1)n(2n-1)}{6
n^3} \to 1/3$, via Stage B's sum-of-squares identity.
**6.** For any chopping, the lower sum is at most the corresponding upper sum; the supremum over all lower chopplings therefore cannot exceed the infimum over all upper chopplings. **7.** $G(x) = x^3/3$ has $G' = x^2$, so $\int_0^1 x^2 = G(1) - G(0) = 1/3$. **8.** Heine-Cantor (uniform continuity on a closed bounded interval); proved at H2, where compactness is built.

The trap is computing $\int_0^1 x^2$ from upper sums alone: the definition needs BOTH the lower and upper integrals to meet, which is where the partition-refinement argument enters.

</div>
</details>

:::

## 9. The Contraction Principle and Existence for ODEs

**Ponder 1 (play the iteration game).** Take the map $T(x) := \cos
x$ on $[0, 1]$ and iterate from any starting guess: $x_1 = T(x_0)$,
$x_2 = T(x_1)$, and so on. Convince yourself the iterates converge
to a point the map leaves fixed, and identify the mechanism that
shrinks the gaps: what does $T$ do to distances?

<details class="wn-spoiler">
<summary>The mechanism</summary>
<div class="wn-spoiler-body">

$T$ is a **contraction**: it multiplies every distance by at most a
factor $q < 1$ (here, by the MVT, $|T(x) - T(y)| = |\cos c|
\,|x - y|$ for some $c$, and $|\cos| \leq \sin 1 < 1$ on $[0,
1]$). Each application shrinks the gap between successive iterates
geometrically, the total path length is a geometric series (Section
2), the iterates are Cauchy, completeness (Section 1) hands over the
limit $L$, and continuity of $T$ turns the recursion into $L =
T(L)$: a fixed point. If your mechanism was "the values look
stable", push on it: stability needs a reason, and the reason is the
distance contract $d(Tx, Ty) \leq q \, d(x, y)$.

</div>
</details>

**Theorem (contraction mapping principle).** Let $X$ be a nonempty
complete metric space (a set with a distance satisfying the triangle
inequality, in which Cauchy sequences converge: $\mathbb{R}^n$ and
closed subsets thereof qualify) and $T: X \to X$ a contraction with
factor $q < 1$: $d(Tx, Ty) \leq q \, d(x, y)$ for all $x, y$. Then
$T$ has exactly one fixed point $x^*$, and iteration from any start
converges to it with the error bound $d(x_k, x^*) \leq q^k d(x_0,
x^*)$.

*Proof.* Iterating the contract: $d(x_{k+1}, x_k) \leq q^k
d(x_1, x_0)$, so the tail lengths are dominated by a geometric
series and $(x_k)$ is Cauchy; completeness gives $x^* = \lim x_k$;
continuity of contractions turns $x_{k+1} = T(x_k)$ into $x^* =
T(x^*)$. Uniqueness: two fixed points $x^*, y^*$ obey $d(x^*, y^*)
= d(Tx^*, Ty^*) \leq q \, d(x^*, y^*)$, forcing $d = 0$. The error
bound is the same contract iterated from $x_k$.
$\blacksquare$

**Theorem (Picard-Lindelof, local existence and uniqueness).** Let
$f: \mathbb{R} \times \mathbb{R}^n \to \mathbb{R}^n$ be continuous
and Lipschitz in its second argument near $(t_0, y_0)$: on some box
$|t - t_0| \leq \alpha$, $\|y - y_0\| \leq \beta$, there is $K$ with
$\|f(t, y_1) - f(t, y_2)\| \leq K \|y_1 - y_2\|$. Then for some
$h > 0$ the initial value problem
$$
y' = f(t, y), \qquad y(t_0) = y_0
$$
has exactly one solution on $[t_0 - h, t_0 + h]$.

*Proof.* A solution of the initial value problem is exactly a fixed
point of the integral operator $\Phi(y)(t) := y_0 + \int_{t_0}^{t}
f(s, y(s)) \, ds$ (the fundamental theorem of calculus, Section 8,
runs backwards). On the space of continuous functions on
$[t_0 - h, t_0 + h]$ with values in the box, given the sup norm,
two iterates obey $\|\Phi(y_1) - \Phi(y_2)\| \leq h K
\|y_1 - y_2\|$ by the Lipschitz contract and the integral's
monotonicity; choosing $h < 1/K$ and small enough that $\Phi$ maps
the box into itself makes $\Phi$ a contraction. Section 9's
principle delivers one fixed point: one solution, locally, and
uniquely. $\blacksquare$

*In words:* a [differential equation](/glossary/) restated as an integral equation
is a self-improving-guess machine: each application of $\Phi$ is a
better approximation, the contraction factor guarantees the guesses
converge geometrically, and completeness of the function space
cashes the limit in. Existence theorems for differential equations
are, at bottom, this one paragraph.

:::note[Quick check]

1. (E) Formulate the contraction contract, and give the fixed-point iteration it licenses.fixed-point
   uniqueness line.
2. (M) Where do the geometric series and completeness each enter the
   proof?
3. (M) Restate the initial value problem as a fixed-point problem.
4. (M) Which two earlier theorems does the Picard argument consume?
5. (M) Compute the error bound after $10$ iterations for $q = 1/2$
   starting distance $1$ from the fixed point.
6. (M) Reconstruct the uniqueness line of the fixed-point proof in full -- where does the contraction bound enter the inequality?proof in full.
7. (H) Why is a contraction automatically continuous?
8. (H) In the Picard argument, state the two constraints on $h$ and
   why each is needed.

<details class="wn-spoiler">
<summary>Nudges (slots 7 and 8)</summary>
<div class="wn-spoiler-body">

Slot 7: a contraction IS a Lipschitz map with constant $q < 1$ -- Lipschitz implies continuity by the squeeze $\delta = \varepsilon/q$.

Slot 8: $h$ must keep the iterate inside the complete metric space AND satisfy $q < 1$, so the geometric series of errors converges.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $d(Tx, Ty) \leq q \, d(x, y)$ with $q < 1$; uniqueness: $d
= d(Tx^*, Ty^*) \leq q d$ forces $d = 0$. **2.** The geometric
series bounds the total iteration path (Cauchy-ness);
completeness supplies the limit that becomes the fixed point.
**3.** $y = \Phi(y)$ with $\Phi(y)(t) = y_0 + \int_{t_0}^{t}
f(s, y(s)) ds$: fixed points of $\Phi$ are exactly the solutions
of $y' = f(t, y)$, $y(t_0) = y_0$. **4.** The fundamental theorem
of calculus (to equate the integral equation with the differential
one) and the contraction mapping principle (to win the fixed
point). **5.** $q^{10} = 2^{-10} < 10^{-3}$: within a thousandth
after ten applications.
**6.** $d(x^*, y^*) = d(Tx^*, Ty^*) \leq q \, d(x^*, y^*)$ with $q < 1$ forces $d(x^*, y^*) = 0$: the fixed points coincide. **7.** The contract gives $\|Tx - Ty\| \leq q \, \|x - y\|$; given $\varepsilon$, $\|x - y\| < \varepsilon / q$ suffices. **8.** $h < 1/K$ makes $\Phi$ a contraction, and $h$ small enough keeps the iterates inside the box so $\Phi$ maps the space into itself; both fail the proof without the other.

The trap is quoting the fixed-point theorem without checking the self-map condition: the contraction contract requires $T$ to map the complete space into itself, which is what the constraint on $h$ enforces.

</div>
</details>

:::

## 10. Lagrange Multipliers: Constrained Extrema

To find the extrema of $f$ restricted to a constraint surface
$g(\mathbf{x}) = c$, one uses Lagrange multipliers: at a constrained
extremum, $
abla f = \lambda
abla g$ for some scalar $\lambda$ (the
multiplier). The proof uses the implicit function theorem to
parametrise the constraint surface and the chain rule to express the
restricted derivative.

The method reduces a constrained problem to an unconstrained system:
solve $
abla f = \lambda
abla g$ together with $g(\mathbf{x}) = c$.
The multiplier $\lambda$ measures the sensitivity of the optimum to
the constraint's tightness.

:::note[Quick check]

1. (E) State the Lagrange multiplier condition for optimising $f$
   subject to $g = c$.
2. (E) Find the extrema of $f(x, y) = xy$ on the circle
   $x^2 + y^2 = 1$.
3. (M) Explain why $
abla f = \lambda
abla g$ at a constrained
   extremum, using the implicit function theorem.
4. (M) Compute the maximum of $f(x, y) = x + 2y$ on the ellipse
   $x^2/4 + y^2 = 1$.
5. (M) Prove the Lagrange multiplier theorem using the implicit
   function theorem and the chain rule.
6. (M) Interpret the multiplier $\lambda$ geometrically.
7. (H) Extend Lagrange multipliers to two constraints.
8. (H) Show that the multipliers measure sensitivity: $\lambda =
   \partial f^*/\partial c$ at the optimum.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: the implicit function theorem parametrises the constraint
surface near a regular point -- the chain rule then gives the
restricted derivative, which must vanish at an extremum.

Slot 5: the proof uses the [rank](/glossary/) theorem to flatten the constraint
surface to a hyperplane, where the unconstrained optimality condition
applies -- the multiplier is the rate of change along the normal
direction.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $
abla f(\mathbf{x}) = \lambda
abla g(\mathbf{x})$ and
$g(\mathbf{x}) = c$, for some scalar $\lambda$.

**2.** The constraint gives $x^2 + y^2 = 1$; $
abla f = (y, x)$,
$
abla g = (2x, 2y)$. Setting $y = 2\lambda x$ and $x = 2\lambda y$:
either $\lambda = \pm 1/2$, giving $(\pm 1/\sqrt{2}, \pm 1/\sqrt{2})$.
The maximum is $f = 1/2$ at $(1/\sqrt{2}, 1/\sqrt{2})$; the minimum is
$f = -1/2$ at $(-1/\sqrt{2}, -1/\sqrt{2})$.

**3.** By the implicit function theorem, the constraint surface is
locally a graph $y = h(x)$. The restricted function $    ilde{f}(x) =
f(x, h(x))$ has $    ilde{f}'(x) = f_x + f_y h'(x) = 0$ at an extremum.
Since $h'(x) = -g_x/g_y$, this gives $f_x/f_y = g_x/g_y$, which is
$
abla f = \lambda
abla g$.

**4.** $
abla f = (1, 2)$, $
abla g = (x/2, y)$. Setting $
abla f =
\lambda
abla g$: $1 = \lambda x/2$ and $2 = \lambda y$, so $x =
2/\lambda$ and $y = 4/\lambda$. Substituting into $x^2/4 + y^2 = 1$:
$1/\lambda^2 + 4/\lambda^2 = 1$, so $\lambda = \pm\sqrt{5}$. The
maximum is at $(2/\sqrt{5}, 4/\sqrt{5})$ with $f = 2/\sqrt{5} + 8/\sqrt{5}
= 10/\sqrt{5} = 2\sqrt{5}$.

**5.** By the rank theorem, the constraint surface $g(\mathbf{x}) = c$
is locally a graph $x_{n} = h(x_1, \ldots, x_{n-1})$ when
$\partial g/\partial x_n
eq 0$. The restricted function
$    ilde{f} = f(x_1, \ldots, x_{n-1}, h(x_1, \ldots, x_{n-1}))$ has
$\partial    ilde{f}/\partial x_i = \partial f/\partial x_i +
(\partial f/\partial x_n)(\partial h/\partial x_i)$ for $i < n$. At an
extremum, all these vanish. Setting $\lambda = -(\partial f/\partial
x_n)/(\partial g/\partial x_n)$ gives $
abla f = \lambda
abla g$.
The implicit function theorem guarantees $h$ exists and is smooth.

**6.** $\lambda$ measures how much the optimal value changes when the
constraint level $c$ changes: $\lambda = \partial f^*/\partial c$ --
the shadow price of the constraint.

**7.** With two constraints $g_1 = c_1$ and $g_2 = c_2$, the condition
becomes $
abla f = \lambda_1
abla g_1 + \lambda_2
abla g_2$ with
two multipliers, provided $
abla g_1$ and $
abla g_2$ are linearly
independent.

**8.** Define $f^*(c)$ as the optimal value at constraint level $c$.
The envelope theorem gives $\partial f^*/\partial c = \lambda$ --
perturbing the constraint by $dc$ changes the optimum by $\lambda \,
dc$.

The trap is applying Lagrange multipliers without checking that the constraint qualification $ abla g eq 0$ holds: if $ abla g = 0$ at the extremum, the implicit function theorem fails and the multiplier may not exist.

</div>
</details>

:::

## 11. Taylor's Theorem in Several Variables

Taylor's theorem approximates a $C^{k+1}$ function near a point by a
[polynomial](/glossary/) of degree $k$, with an explicit remainder. In several
variables, the polynomial involves the Hessian matrix of second
partials and the multi-index notation for higher-order terms.

The first-order approximation is
$$f(\mathbf{a} + \mathbf{h}) \pprox f(\mathbf{a}) + Df(\mathbf{a})
\cdot \mathbf{h},
$$
and the second-order approximation adds
$$
\rac{1}{2} \mathbf{h}^T H_f(\mathbf{a}) \mathbf{h},
$$
where $H_f$ is the Hessian matrix of second partials.

:::note[Quick check]

1. (E) Write the second-order Taylor expansion of $f$ near
   $\mathbf{a}$.
2. (E) Compute the Hessian of $f(x, y) = x^2 y$.
3. (M) Approximate $f(x, y) = e^x \cos y$ near the origin to second
   order.
4. (M) Show that the Hessian is symmetric when $f \in C^2$.
5. (M) Prove Taylor's theorem in several variables using the
   one-dimensional theorem on $f(\mathbf{a} + t\mathbf{h})$.
6. (M) Use Taylor expansion to classify the [critical point](/glossary/) of
   $f(x, y) = x^2 + xy + y^2$.
7. (H) Explain why the Hessian's eigenvalues determine the critical
   point's type.
8. (H) Compute the second-order approximation of $e^{-(x^2+y^2)}$
   near the origin.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 7)</summary>
<div class="wn-spoiler-body">

Slot 5: restrict $f$ to the line $\mathbf{a} + t\mathbf{h}$ and apply
the one-dimensional Taylor theorem -- the derivatives along the line
are the directional derivatives, which the Hessian captures.

Slot 7: at a critical point, the Hessian's eigenvalues determine
whether the quadratic form is positive definite (minimum), negative
definite (maximum), or indefinite (saddle) -- Sylvester's criterion
connects the eigenvalues to the leading principal minors.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + Df(\mathbf{a})
\cdot \mathbf{h} + \rac{1}{2}\mathbf{h}^T H_f(\mathbf{a})
\mathbf{h} + R_2(\mathbf{h})$, where $\|R_2(\mathbf{h})\| =
o(\|\mathbf{h}\|^2)$.

**2.** $H_f = \begin{pmatrix} 2y & 2x \ 2x & 0 \end{pmatrix}$ --
the Hessian of $f(x, y) = x^2 y$.

**3.** $e^x \cos y \pprox 1 + x + \rac{1}{2}(x^2 - y^2)$ to second
order near $(0, 0)$: the linear terms come from $
abla f(0,0) = (1,
0)$, and the quadratic terms from the Hessian.

**4.** $\partial^2 f/\partial x_i \partial x_j = \partial^2 f/\partial
x_j \partial x_i$ by Clairaut's theorem (Stage G block 5), which
requires $f \in C^2$ -- the Hessian is symmetric.

**5.** Define $g(t) = f(\mathbf{a} + t\mathbf{h})$. By the
one-dimensional Taylor theorem, $g(1) = g(0) + g'(0) + \rac{1}{2}
g''(0) + R$. Since $g'(t) = Df(\mathbf{a} + t\mathbf{h}) \cdot
\mathbf{h}$ and $g''(t) = \mathbf{h}^T H_f(\mathbf{a} + t\mathbf{h})
\mathbf{h}$, this gives the multivariable expansion. The remainder is
$R = \rac{1}{2} \mathbf{h}^T H_f(\mathbf{a} +     heta\mathbf{h})
\mathbf{h}$ for some $    heta \in (0, 1)$.

**6.** $H_f = \begin{pmatrix} 2 & 1 \ 1 & 2 \end{pmatrix}$,
eigenvalues $3$ and $1$: both positive, so the critical point at the
origin is a strict minimum.

**7.** Sylvester's criterion: the Hessian is positive definite iff all
leading principal minors are positive. If all eigenvalues are
positive, the quadratic form is positive definite -- [local minimum](/glossary/).
If all negative -- [local maximum](/glossary/). If mixed -- saddle.

**8.** $e^{-(x^2+y^2)} \pprox 1 - (x^2 + y^2)$ to second order: the
expansion of $e^{-u}$ is $1 - u + \rac{u^2}{2} - \cdots$ with $u =
x^2 + y^2$, and $u^2$ is fourth order -- dropped.

The trap is confusing the Hessian matrix with the second differential: the Hessian is the matrix of second partials, while the second differential is the bilinear form it defines -- they are related by $d^2 f_p(\mathbf{h}, \mathbf{k}) = \mathbf{h}^T H_f(\mathbf{p}) \mathbf{k}$.

</div>
</details>

:::

## 12. The Implicit Function Theorem: Proof

The implicit function theorem's proof reduces to the inverse function
theorem. Given $F(\mathbf{x}, \mathbf{y}) = \mathbf{0}$ with
$\partial F/\partial \mathbf{y}$ invertible at $(\mathbf{a},
\mathbf{b})$, define $G(\mathbf{x}, \mathbf{y}) = (\mathbf{x},
F(\mathbf{x}, \mathbf{y}))$. The differential $DG$ is invertible, so
by the inverse function theorem $G$ is locally invertible. The
implicit function is recovered from the inverse of $G$.

:::note[Quick check]

1. (E) Prove the implicit function theorem from the inverse function
   theorem.
2. (E) Explain why $\partial F/\partial \mathbf{y}$ must be invertible.
3. (M) Compute the derivative of the implicit function.
4. (M) Show that the implicit function is as smooth as $F$.
5. (M) Apply the implicit function theorem to $x^2 + y^2 = 1$ near
   $(1, 0)$.
6. (M) Explain why the theorem is local, not global.
7. (H) What goes wrong at a point where $\partial F/\partial \mathbf{y}
   = 0$?
8. (H) Connect the implicit function theorem to the preimage theorem.

<details class="wn-spoiler">
<summary>Nudges (slots 1 and 6)</summary>
<div class="wn-spoiler-body">

Slot 1: define $G(\mathbf{x}, \mathbf{y}) = (\mathbf{x},
F(\mathbf{x}, \mathbf{y}))$ -- the inverse function theorem applied
to $G$ at $(\mathbf{a}, \mathbf{b})$ gives a local inverse
$G^{-1}$, and the implicit function is the second component of
$G^{-1}(\mathbf{x}, \mathbf{0})$.

Slot 6: the implicit function theorem is LOCAL -- it guarantees the
implicit function near $(\mathbf{a}, \mathbf{b})$ only -- extending
globally requires additional hypotheses (compactness, properness).

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Define $G(\mathbf{x}, \mathbf{y}) = (\mathbf{x},
F(\mathbf{x}, \mathbf{y}))$. Since $\partial F/\partial \mathbf{y}$ is
invertible, $DG_{(\mathbf{a},\mathbf{b})}$ is invertible. By the
inverse function theorem, $G$ has a local inverse $G^{-1}$. Write
$G^{-1}(u, v) = (\psi(u, v), \phi(u, v))$. Then $F(\psi(u,v),
\phi(u,v)) = v$, so $\phi(\mathbf{a}, \mathbf{0}) = \mathbf{b}$ and
$F(\mathbf{x}, \phi(\mathbf{x}, \mathbf{0})) = \mathbf{0}$: the
implicit function is $\mathbf{y} = \phi(\mathbf{x}, \mathbf{0})$.

**2.** The block structure of $DG$ is $\begin{pmatrix} I & 0 \
\partial F/\partial \mathbf{x} & \partial F/\partial \mathbf{y}
\end{pmatrix}$, which is invertible iff $\partial F/\partial
\mathbf{y}$ is invertible -- the lower-right block must be
invertible for the whole matrix to be.

**3.** Differentiating $F(\mathbf{x}, \phi(\mathbf{x})) = 0$ by the
chain rule: $\partial F/\partial \mathbf{x} + (\partial F/\partial
\mathbf{y})(\partial \phi/\partial \mathbf{x}) = 0$, giving $\partial
\phi/\partial \mathbf{x} = -(\partial F/\partial \mathbf{y})^{-1}
(\partial F/\partial \mathbf{x})$.

**4.** The implicit function $\phi$ is as smooth as $F$ because
$G^{-1}$ is as smooth as $G$ (by the inverse function theorem), and
$\phi$ is the second component of $G^{-1}$. If $F$ is $C^k$, then
$\phi$ is $C^k$.

**5.** Near $(1, 0)$ on the circle $x^2 + y^2 = 1$:
$\partial F/\partial y = 2y = 0$ at $(1, 0)$, so the theorem does NOT
apply with $y$ as the dependent variable. But $\partial F/\partial x =
2x = 2
eq 0$, so $x$ can be expressed as a function of $y$: $x =
\sqrt{1 - y^2}$ near $(1, 0)$.

**6.** The theorem is local because the inverse function theorem only
provides a LOCAL inverse: the implicit function exists near
$(\mathbf{a}, \mathbf{b})$ but may fail elsewhere -- the circle
$y = \sqrt{1 - x^2}$ works near $(1, 0)$ but not globally.

**7.** If $\partial F/\partial \mathbf{y} = 0$ at a point, the
implicit function theorem does not apply -- the equation may have no
solution, multiple solutions, or a solution that is not smooth: the
cusp $y^2 = x^3$ at the origin is the standard example.

**8.** The preimage theorem follows from the implicit function
theorem: if $f: M     o N$ is smooth and $y$ is a regular value, then
in coordinates $f$ becomes a projection, and the implicit function
theorem gives local charts for $f^{-1}(y)$ as a submanifold.

The trap is confusing the implicit function theorem with the inverse function theorem: the IFT gives a LOCAL inverse for $G$, while the implicit function theorem extracts the implicit relation -- the reduction from one to the other is the proof's content.

</div>
</details>

:::

## 13. The Implicit Function Theorem: Graphs of Solution Sets

An equation $f(x, y) = 0$ traces a curve without saying the
curve can be written $y = g(x)$; school algebra treats "solve
for $y$" as a mechanical right. Section 12's theorem answers, and the
answer doubles as geometry's founding theorem: near a
nondegenerate point, the solution set
is not merely solvable -- it is a smooth object calculus can
operate on.

**Theorem (graph representation).** Let $f$ be $C^1$ near $(a, b)$
with $f(a, b) = 0$ and $\frac{\partial f}{\partial y}(a, b) \neq 0$.
Then near $(a, b)$ the solutions of $f(x, y) = 0$ inside a
rectangle $U \times V$ are exactly the graph of a unique $C^1$
function $g: U \to V$, $g(a) = b$, with slope $g'(x) = -f_x/f_y$.
The point $(a, b)$ is called regular.

This is Section 12 read geometrically: the implicit function
exists, so near a regular point the solution set is a graph, and
everything known about graphs -- tangents, derivatives,
parametrisation -- transfers to it. The slogan "the solution set
locally looks like $\mathbb{R}$" is now precise: $x \mapsto (x,
g(x))$ parametrises the arc smoothly and one-to-one, and its
inverse, projection onto the first coordinate, is smooth -- the
arc carries an interval's smooth structure. The general count is
identical: for $F: \mathbb{R}^k \times \mathbb{R}^m \to
\mathbb{R}^m$ with $\partial F/\partial \mathbf{y}$ invertible at a
zero $(a, b)$, the nearby solutions of $F = 0$ form the graph of
one $C^1$ map into $\mathbb{R}^m$, an open piece of
$\mathbb{R}^k$.

:::note[Quick check]

1. (E) Decide what the graph representation theorem concludes for
   $f(x, y) = 0$ at a point where $f$ vanishes and
   $\partial f/\partial y \neq 0$.
2. (M) Prove that $x \mapsto (x, g(x))$ parametrises the solution
   set near the regular point, and identify its inverse.
3. (M) Compute the slope of the solution curve $x^3 + y^3 = 2$ at
   $(1, 1)$.
4. (M) Explain why the conclusion is confined to a small rectangle
   $U \times V$ rather than all solutions at once.
5. (E) State the two hypotheses the theorem demands at $(a, b)$.
6. (M) Decide whether $y^2 = x$ gives $y$ as a $C^1$ function of
   $x$ near $(1, 1)$, and diagnose what fails at $(0, 0)$.
7. (H) An equation $f(x, y, z) = 0$ has a regular point where only
   $\partial f/\partial z$ survives. Decide which coordinate plane
   the solution set graphs over, and prove it is locally
   two-dimensional.
8. (H) A student claims $f(a, b) = 0$ with $\nabla f(a, b) \neq 0$
   always lets one write $y = g(x)$ nearby. Diagnose the gap and
   repair the claim.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 8)</summary>
<div class="wn-spoiler-body">

Slot 3: differentiate the identity in $x$ -- the chain rule
hands over $f_x + f_y g' = 0$; solve for $g'$ and evaluate.

Slot 8: the gradient has two components -- ask which one the
theorem names as its hypothesis, and what the conclusion becomes
when only the other one survives.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Near the point, all solutions are exactly the graph of one
$C^1$ function $y = g(x)$, $g(a) = b$: solving for $y$ is an
identity there, not an approximation.

**2.** Smoothness is immediate since $g$ is $C^1$; injectivity holds
because the first coordinate determines the point; the inverse
is the linear map $(x, y) \mapsto x$. A smooth bijection with
smooth inverse identifies arc and interval.

**3.** Differentiate the identity: $3x^2 + 3y^2 y' = 0$, so
$y' = -x^2/y^2$, which is $-1$ at $(1, 1)$; the same number comes
from $-f_x/f_y$ with $f_x = 3x^2$, $f_y = 3y^2$.

**4.** The construction is local: $g$ lives only where
$\partial f/\partial y$ stays nonzero. A curve returning to one
$x$ twice defeats single-valuedness globally while staying a
graph near each point.

**5.** Membership ($f(a, b) = 0$) and nondegeneracy
($\partial f/\partial y(a, b) \neq 0$): the point lies on the
solution set and the equation solves in the $y$-direction, which
picks $y$, not $x$, as the dependent variable.

**6.** Near $(1, 1)$: yes -- $\partial f/\partial y = 2 \neq 0$
gives the smooth branch $y = \sqrt{x}$. At $(0, 0)$ the hypothesis dies and the
branches $\pm\sqrt{x}$ meet with infinite slope in $x$, though
$x = y^2$ stays smooth, graphing over the other axis.

**7.** Only the $z$-partial alive means the theorem solves
$z = h(x, y)$: a graph over the $xy$-plane; solving for $x$ or
$y$ would demand partials that vanish. Three variables minus one
equation leaves a two-dimensional set, parametrised by the two
free coordinates.

**8.** A nonzero gradient does not say WHICH partial is awake. If
$\partial f/\partial y = 0$ while $\partial f/\partial x$
survives, the theorem solves $x$ in terms of $y$, and $y = g(x)$
fails -- a vertical tangent cannot be a function graph.
Repaired: demand $\partial f/\partial y(a, b) \neq 0$, or
conclude "a graph over some axis".

The tempting shortcut treats a nonzero gradient as licence to
solve for any variable: the hypothesis names a specific partial,
and where only the other one survives the graph flips to the
opposite axis -- the naive move assumes "solve for $y$" is
symmetric in the variables.

</div>
</details>

:::

**Level sets and regular values.** Fix $f: \mathbb{R}^n \to
\mathbb{R}$ and a value $c$; the level set $f^{-1}(c)$ collects
the points where $f$ equals $c$, A value $c$ is a regular value when
$\nabla f \neq 0$ at every point of $f^{-1}(c)$ (vacuously, if the
fibre is empty). Some partial $\partial f/\partial x_j$ is then
nonzero at each fibre point, so the graph representation runs
with $x_j$ solved: the level set is locally a graph over the
other $n - 1$ coordinates, and chaining patches makes it an
$(n - 1)$-dimensional smooth object. The gradient sits
perpendicular to the level set -- for tangent $\mathbf{v}$,
$Df \mathbf{v} = \nabla f \cdot \mathbf{v} = 0$ -- so the tangent
space at a regular point is the kernel of $Df$. A critical value,
where some fibre point has $\nabla f = 0$, carries no guarantee:
for $f(x, y) = x^2 - y^2$, the critical value $0$ has a fibre of
two crossing lines, while every other value's fibre is a
pair of hyperbola branches.

:::note[Quick check]

1. (E) Define regular value for a smooth $f: \mathbb{R}^n \to
   \mathbb{R}$.
2. (M) Prove that when $c$ is a regular value, every point of
   $f^{-1}(c)$ has a neighbourhood in which the level set is a
   graph.
3. (M) Compute the critical points and critical values of
   $f(x, y) = x^2 - y^2$, and describe the fibre over the
   critical value.
4. (M) Explain why $\nabla f$ is perpendicular to the level set
   at a regular point.
5. (E) Decide whether $c = 5$ is a regular value of
   $f(x, y) = x^2 + y^2$, naming the check that justifies it.
6. (M) Show, via $f(x, y) = x^3$, that a critical value may have
   an uneventful fibre: locate where the gradient dies and
   describe the level set there.
7. (H) Prove that at a regular point of $f^{-1}(c)$ the tangent
   space is the kernel of $Df$.
8. (H) Explain how Section 10's condition $\nabla f = \lambda
   \nabla g$ reads in the level-set picture: which geometric fact
   about tangents forces the multiplier equation?

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 6)</summary>
<div class="wn-spoiler-body">

Slot 2: regularity hands you one nonzero partial at each fibre
point -- name the solved variable accordingly and let the other
coordinates act as parameters.

Slot 6: a cubic's gradient can vanish along an entire line -- and
that line may sit calmly in the plane as a level set of its own.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $c$ is regular when $\nabla f(\mathbf{p}) \neq 0$ for every
$\mathbf{p}$ with $f(\mathbf{p}) = c$; an empty fibre counts as
regular. The property belongs to the value, checked on its
fibre alone.

**2.** Regularity supplies $j$ with
$\partial f/\partial x_j(\mathbf{p}) \neq 0$; the theorem runs
with $x_j$ solved, the other $n - 1$ coordinates as parameters,
handing a patch to each fibre point.

**3.** $\nabla f = (2x, -2y)$ vanishes only at the origin, whose
value is $0$: the unique critical value. Its fibre is
$y = \pm x$ -- four arms crossing where the gradient died, a
graph over no axis there.

**4.** A tangent [vector](/glossary/) $\mathbf{v}$ moves within the level set, so
to first order $Df \mathbf{v} = 0$, and
$Df \mathbf{v} = \nabla f \cdot \mathbf{v}$: zero dot product with
every tangent is perpendicularity -- the gradient points across
the levels.

**5.** Yes: $\nabla f = (2x, 2y)$ dies only at the origin, whose
value is $0$, not $5$; every point of the radius-$\sqrt{5}$
circle carries a live gradient, so the value is regular.

**6.** $\nabla f = (3x^2, 0)$ dies along the whole line $x = 0$: a
critical value with an entirely critical fibre, yet $f^{-1}(0)$
IS that line, perfectly smooth. Criticality suspends the
guarantee; contrast $x^2 - y^2$, whose critical fibre breaks.

**7.** In graph coordinates the fibre is $\{(u, h(u))\}$; the
tangent vectors $(\mathbf{v}, Dh\,\mathbf{v})$ satisfy
$Df(\mathbf{v}, Dh\,\mathbf{v}) = 0$ because the curve never
leaves the fibre. Tangent space and kernel share dimension
$n - 1$: the inclusion is equality.

**8.** Restricted extrema occur where the two level sets share a
tangent; parallel tangents have parallel normals, and $\nabla f$,
$\nabla g$ are both normal to it, so one is a scalar multiple of
the other. At $\nabla g = 0$ the normal is undefined: Section
10's constraint qualification.

The tempting conflation tests regularity anywhere in the ambient
space instead of on the fibre: the definition demands a live
gradient at the points of $f^{-1}(c)$ -- a critical point off the
level set is irrelevant, and clean behaviour elsewhere proves
nothing about the value in question.

</div>
</details>

:::

**The circle, worked.** Take $f(x, y) = x^2 + y^2 - 1$, gradient
$(2x, 2y)$, nonzero at every circle point: $1$ is a regular
value. Which variable can be solved depends on location. At
$(0, 1)$, $\partial f/\partial y = 2 \neq 0$: the arc is
$y = \sqrt{1 - x^2}$, a graph over the $x$-axis, tangent
horizontal. At $(1, 0)$, $\partial f/\partial y = 0$ but
$\partial f/\partial x = 2 \neq 0$: the roles swap,
$x = \sqrt{1 - y^2}$ represents the arc, and the tangent is
vertical. No single-valued $y = g(x)$ can represent the arc near
$(1, 0)$ -- the curve crosses each nearby vertical line twice --
yet the circle is perfectly smooth there: the failure belongs to
the axis, not the curve. Neither axis works alone globally, but
the two branches $x = \pm\sqrt{1 - y^2}$ cover the whole circle
between them. Locally a graph everywhere, glued from patches:
exactly what it means to be a one-dimensional manifold.

**The generalisation, named.** For $F: \mathbb{R}^n \to
\mathbb{R}^m$, a value $\mathbf{c}$ is regular when $DF$ has rank
$m$ at every point of $F^{-1}(\mathbf{c})$; the implicit function
theorem represents that fibre near each point as a graph over
$n - m$ coordinates, the dimension falling out of the rank.
Sard's theorem -- named here, not proved here -- says the
critical values form a measure-zero set: almost every value is
regular, so almost every fibre is a manifold.
*The geometric reading:* one equation plus one
nonvanishing-derivative hypothesis carves a smooth figure out of
Euclidean space, and calculus -- tangents, gradients, constrained
extrema (Section 10) -- lives on the figure. The implicit
function theorem is the theorem that equations define manifolds.

:::note[Quick check]

1. (E) Compute $\nabla f$ for $f(x, y) = x^2 + y^2 - 1$ at
   $(1, 0)$ and decide which partial derivative can serve the
   theorem there.
2. (M) Prove that $x = \sqrt{1 - y^2}$ represents the circle near
   $(1, 0)$, and compute the tangent direction at that point.
3. (M) Explain why no single-valued $y = g(x)$ represents the arc
   near $(1, 0)$, even though the circle is perfectly smooth
   there.
4. (M) Decide, for each of $(\pm 1, 0)$ and $(0, \pm 1)$, which
   axis the local graph runs over.
5. (E) Explain why the circle cannot be one graph over either
   axis, yet still qualifies as a manifold.
6. (M) Show that the two graphs $x = \pm\sqrt{1 - y^2}$ cover the
   entire circle, and name the patches the manifold structure
   adds at $(0, \pm 1)$.
7. (H) Prove the dimension count: if $F: \mathbb{R}^n \to
   \mathbb{R}^m$ has rank $m$ at every point of
   $F^{-1}(\mathbf{c})$, then the fibre is locally a graph over
   $n - m$ coordinates.
8. (H) Explain what Sard's theorem contributes to the manifold
   programme: why measure-zero critical values make regular
   values the rule rather than the exception.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: differentiate implicitly and read the tangent's
direction: a vertical tangent means the $y$-axis parametrises, a
horizontal one means the $x$-axis does.

Slot 8: measure zero means "land there and you would never
notice" -- a random target almost never sits in the bad set, so
almost every fibre inherits the good structure.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\nabla f(1, 0) = (2, 0)$: the $y$-partial is $0$, the
$x$-partial is $2$. Only $\partial f/\partial x$ can serve, so
the theorem solves $x$ in terms of $y$ -- the local graph runs
over the $y$-axis.

**2.** Substitution gives $(\sqrt{1 - y^2})^2 + y^2 = 1$
identically, the positive branch matching $x = 1$ at $y = 0$;
implicit differentiation gives $2x x' + 2y = 0$, so $x' = 0$
there -- the tangent is the vertical line $x = 1$.

**3.** A function of $x$ crosses each vertical line once, but near
$x = 1$ the circle crosses such lines twice: no single-valued
$g$ exists. The vertical tangent is the obstacle -- $y$
parametrises the arc perfectly.

**4.** At $(1, 0)$ and $(-1, 0)$ the tangent is vertical, so
graphs run over the $y$-axis ($x = \pm\sqrt{1 - y^2}$); at
$(0, 1)$ and $(0, -1)$ it is horizontal, over the $x$-axis
($y = \pm\sqrt{1 - x^2}$). Everywhere else both options work.

**5.** One graph over the $x$-axis would make $y$ single-valued,
but the circle takes two values at most $x$; symmetrically for
the $y$-axis. Manifold status is local -- a graph patch at every
point, which the circle has. Global solvability was never the
standard.

**6.** The positive branch carries the right half, including
$(0, \pm 1)$, the negative the left: together they cover
everything. As charts one adds the horizontal branches near
$(0, \pm 1)$, where the vertical branches' slope blows up; on
shared arcs all formulas describe the same points.

**7.** Rank $m$ means some $m \times m$ Jacobian minor is
invertible; relabel so it involves the last $m$ inputs and the
theorem solves $\mathbf{y} = g(\mathbf{x})$. The remaining
$n - m$ coordinates parametrise the fibre: dimension equals
rank deficit.

**8.** Sard: the bad values form a measure-zero set. A random value
has an entirely regular fibre, and the dimension count makes
that fibre a manifold -- failures shrink to a measure-zero
spine, making "level sets are manifolds" usable rather than
sometimes true.

The tempting conclusion is that the circle "fails" at $(1, 0)$ --
the flaw is blaming the curve for the axis's misfortune: a
vertical tangent defeats $y = g(x)$ but yields to trading axes,
and demanding one global graph instead of local patches is the
naive picture the manifold definition exists to replace.

</div>
</details>

:::

## 14. Where the Theorems Bite: Rudin's Pathologies and the Hessian Test

Every theorem in this stage carries a hypothesis that was purchased with a
counterexample. This section exhibits the classic ones from Rudin's
Chapter 9 exercise machinery at full strength: mixed second partials that
exist yet disagree (Exercises 9.14--9.16), functions that match every
Taylor polynomial at a point while carrying no information
(Exercises 9.26--9.28), and critical points where the second-derivative
test falls silent (Exercise 9.31). The aim is calibration, not novelty:
afterwards each hypothesis of Sections 5, 10, and 11 reads as a price tag,
and the pathologies are what the money buys.

**Clairaut, stripped of continuity.** Define

$$
f(x, y) = \begin{cases} \frac{xy(x^2 - y^2)}{x^2 + y^2} & (x, y) \neq (0, 0) \\ 0 & (x, y) = (0, 0) \end{cases}
$$

Both first partials of $f$ exist everywhere and are continuous everywhere
-- the bounds $|f_x| \leq 2|y|$ and $|f_y| \leq 2|x|$ near the origin
finish that check -- so Section 5's theorem makes $f$ differentiable, in
particular at the origin. The pathology lives one floor up. Away from the
origin $f$ is a rational function with nonvanishing denominator, so all
second partials exist there too, and at the origin they exist as well --
but two of them disagree. Fix the reading convention
$f_{xy} := \partial_y(\partial_x f)$: differentiate in $x$ first, then in
$y$. For $y \neq 0$, the $x$-direction difference quotient at $(0, y)$ is

$$\frac{f(h, y) - f(0, y)}{h} = \frac{y(h^2 - y^2)}{h^2 + y^2}
\;\longrightarrow\; -y \quad (h \to 0),
$$

so $f_x(0, y) = -y$, while $f_x(0, 0) = 0$. One more quotient gives
$f_{xy}(0, 0) = \lim_{k \to 0} \frac{-k}{k} = -1$. The mirror computation
gives $f_y(x, 0) = x$ for $x \neq 0$, hence
$f_{yx}(0, 0) = \lim_{h \to 0} \frac{h}{h} = 1$: both iterated limits
exist and land at different numbers. Section 5's own proof shows where
agreement was supposed to come from -- the double difference $\Delta$
equals $hk$ times a mixed second partial at an intermediate point, a
different point on each route, and continuity is what collapses those
points onto the origin carrying their values with them. Here the two
routes converge to $-1$ and $1$ instead. Which continuity fails? Not the
first partials': differentiate $f_x$ along the $x$-axis and the same
quotient machinery gives $f_{xy}(x, 0) = 1$ for every $x \neq 0$, against
$f_{xy}(0, 0) = -1$, so $f_{xy}$ is discontinuous at the origin -- and by
symmetry so is $f_{yx}$. The cost accounting is the point: $f$ itself
stays differentiable, since $|f(x, y)| \leq \frac{1}{2}(x^2 + y^2)$
forces $f(p)/\|p\| \to 0$ there, so the counterexample costs exactly the
equality of two second derivatives and nothing below. Bonus observation:
the matrix of second partials at the origin is
$\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, not symmetric -- Clairaut
is also the theorem behind Hessian symmetry, which Section 11's
definiteness vocabulary leans on.

:::note[Quick check]

1. (M) Compute $f_x(0, y)$ for the section's counterexample and deduce
   the value of $f_{xy}(0, 0)$ under the convention
   $f_{xy} = \partial_y \partial_x f$.
2. (M) Compute $f_y(x, 0)$ and hence $f_{yx}(0, 0)$, and name the two
   numbers the iterated derivatives land on.
3. (E) Locate the exact continuity failure in the counterexample: which
   second partial, sampled along which axis, betrays it?
4. (M) Prove that $f$ itself is differentiable at the origin, and state
   what the counterexample costs below the second floor.
5. (E) Write the degree-$k$ Taylor polynomial of $g(t) = t^{k+1}$ at
   $0$, together with its error term.
6. (M) Explain how $e^{-1/t^2}$, extended by $0$ at the origin, defeats
   every finite Taylor polynomial while staying $C^\infty$.
7. (H) Diagnose where the Lagrange form's uniform control fails for the
   flat function, and why that failure voids the estimate.
8. (H) A student argues that matching a function to order $k$ at a point
   pins the function down near that point. Diagnose the gap and repair
   the claim.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 7)</summary>
<div class="wn-spoiler-body">

Slot 4: bound $|f|$ by half the squared distance at the origin, then
divide by the distance itself; differentiability asks the remainder to
die faster than first order.

Slot 7: write the Lagrange remainder out and ask what bound on the
$(k+1)$-st derivative over the interval would make it small; then ask
whether the flat function's derivatives admit any such bound.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The $x$-quotient at $(0, y)$ simplifies to
$\frac{y(h^2 - y^2)}{h^2 + y^2}$, tending to $-y$; so $f_x(0, y) = -y$
off the axis and $f_x(0, 0) = 0$. The outer quotient is then
$\frac{-k}{k} = -1$: the mixed derivative $f_{xy}(0, 0)$ equals $-1$.

**2.** Mirror the computation: $f_y(x, 0) = x$ away from the axis and
$f_y(0, 0) = 0$, so the outer quotient is $\frac{h}{h} = 1$. The two
iterated derivatives exist and land on $-1$ and $1$: agreement fails at
the origin.

**3.** $f_{xy}$ takes the value $1$ at every nearby point of the
$x$-axis but $-1$ at the origin itself, so the limit there does not
exist: continuity of $f_{xy}$ -- and by symmetry of $f_{yx}$ -- fails
exactly at $(0, 0)$. The first partials remain continuous; only the
second floor breaks.

**4.** $|f(x, y)| \leq \frac{1}{2}(x^2 + y^2)$, and dividing by the
distance to the origin gives a quantity tending to $0$:
differentiability holds with zero gradient. The loss stops at the
equality of two second derivatives; first-order calculus is untouched.

**5.** Every derivative of order at most $k$ vanishes at $0$, so the
polynomial is $0$ and the error is $t^{k+1}$ itself -- of exact order
$k + 1$, which shows the approximation order is tight rather than slack.

**6.** All derivatives of the flat function vanish at the origin, so
every Taylor polynomial is zero -- total agreement with the zero
function -- while the function stays positive off the axis:
infinite-order contact, zero information, and the series converges to
the wrong function.

**7.** The Lagrange form wants $\sup |g^{(k+1)}|$ over the interval; for
the flat function those suprema outrun any fixed power of the interval's
length as it shrinks toward the origin, so the formula holds pointwise
yet controls nothing.

**8.** Contact at one point binds the function only through a remainder
that dies as you approach that point. Repaired: add a uniform bound on
the next derivative -- then degree-$k$ contact becomes genuine
approximation on a whole neighbourhood. The tempting shortcut reads
order-$k$ contact as local identity: the flat function shares every
coefficient with the zero function yet departs from it immediately --
contact at a point is not control on a neighbourhood.

</div>
</details>

:::

**Taylor without the remainder.** Section 11's theorem has two halves: a
polynomial and a remainder estimate. Delete the second half and the first
becomes decoration. First, the order bookkeeping is tight: $g(t) =
t^{k+1}$ at the origin has degree-$k$ Taylor polynomial $0$, matching $g$
to order $k$ with error $t^{k+1}$, and no polynomial of degree $k$ gets
below order $k + 1$ -- the [exponent](/glossary/) is not slack. Second, and sharper:
the flat function $g(t) = e^{-1/t^2}$ for $t \neq 0$, extended by
$g(0) = 0$, is $C^\infty$ with every derivative at the origin equal to
$0$, so its Taylor polynomial of every degree is identically zero -- it
matches the zero function to every order -- yet $g$ is strictly positive
for every $t \neq 0$. Contact of infinite order carries no information
away from the contact point: the series converges everywhere, to the
wrong function. Where does the estimate break? The Lagrange form needs a
uniform bound on $g^{(k+1)}$ across the interval between the two points,
and the flat function's derivatives grow too fast near the origin for
any power of the interval length to control them -- the theorem still
holds pointwise, but the bound that makes it useful is gone. That is the
direction of Rudin's Exercises 9.26--9.28: the polynomial side is
bookkeeping, and the remainder estimate is the content; a Taylor
polynomial without a controlled remainder approximates nothing.

**The second-derivative test.** Let $f$ be $C^2$ near $p$ -- Section 5's
Clairaut then makes the Hessian $H = H_f(p)$ symmetric -- and let
$\nabla f(p) = 0$. Section 11's expansion to second order reads

$$
f(p + h) = f(p) + \tfrac{1}{2}\, h^T H h + r(h), \qquad r(h) = o(\|h\|^2),
$$

and the linear term is gone precisely because the gradient vanishes:
that is what criticality buys. The quadratic form $h \mapsto h^T H h$
now decides, and the remainder is exactly small enough not to overturn
it as $\|h\| \to 0$. Symmetry makes $H$'s eigenvalues real. Negative
definite -- all eigenvalues negative -- gives $h^T H h \leq -c\|h\|^2$
for some $c > 0$, so for small $\|h\|$ the quadratic term dominates the
remainder and $f(p + h) < f(p)$: a strict local maximum. Positive
definite: the same argument upside down, a strict local minimum.
Indefinite: eigenvectors $v_+$ and $v_-$ with
$v_+^T H v_+ > 0 > v_-^T H v_-$, and along the two lines through $p$ in
those directions the difference $f(p + h) - f(p)$ takes both signs
arbitrarily close in -- a saddle, not an extremum at all. Degenerate
-- $H$ singular or semidefinite -- and the test returns no verdict. In
two variables the bookkeeping compresses to one number,
$D = \det H = f_{xx} f_{yy} - f_{xy}^2$, read with the trace
$f_{xx} + f_{yy}$: the eigenvalues share a sign exactly when $D > 0$,
with $f_{xx}$ reporting that sign; they oppose exactly when $D < 0$; and
$D = 0$ means a zero [eigenvalue](/glossary/), the silent case. So $D > 0$ with
$f_{xx} < 0$ is a maximum, $D > 0$ with $f_{xx} > 0$ a minimum,
$D < 0$ a saddle, $D = 0$ nothing. The degenerate case is not a
formality: $x^2 + y^4$, $x^2 - y^4$, and $x^2 + y^3$ all carry Hessian
$\mathrm{diag}(2, 0)$ at the origin -- identical second-order data --
yet the three critical points are a strict minimum and two non-extrema.
The decision retreats to higher order, and no finite order settles it:
the family $x^{2n}$ pushes the first informative term past any fixed
battery of derivatives (Rudin 9.31). Section 10's machinery supplies the
candidates for constrained problems: at an extremum of $f$ on $g = c$
with multiplier $\lambda$, the test transfers to the Hessian of the
Lagrangian $L := f - \lambda g$, evaluated on tangent directions of the
constraint -- vectors $v$ with $\nabla g \cdot v = 0$ -- because
directions off the constraint surface are invisible to the restricted
problem. The free test above is the case where the tangent space is all
of $\mathbb{R}^n$.

**What the hypotheses buy.** The pathologies above are the boundaries of
their theorems, drawn from the inside. Continuity of second partials is
what forces the mixed ones to commute -- without it even Hessian symmetry
dies, and with it the real-eigenvalue language the second-derivative
test runs on. The remainder estimate is what turns order-$k$ contact
into approximation; the flat function shows contact alone is empty.
Strict definiteness is what lets a quadratic form outvote a remainder;
degeneracy hands the decision to terms of unbounded order. The same
ladder runs through the whole stage: partials existing is not
differentiability (Section 4's $xy/(x^2 + y^2)$), differentiability is
not $C^1$, $C^1$ is not commutation, contact is not control, criticality
is not extremality. The pathologies are not exotic: each is the cheapest
function its theorem's hypothesis excludes, and Rudin's exercise list is
the price list.

:::note[Quick check]

1. (E) State the second-order expansion of a $C^2$ function at a
   critical point, and identify what $\nabla f(p) = 0$ removes from it.
2. (M) Prove that a negative definite Hessian at a critical point forces
   a strict local maximum.
3. (M) Show that an indefinite Hessian at a critical point produces
   values of $f(p + h) - f(p)$ of both signs in every neighbourhood.
4. (M) Classify the origin for $f(x, y) = x^2 - y^2 + xy$ via the
   [discriminant](/glossary/) $D$.
5. (E) Read off the verdict when $D > 0$ and $f_{xx} < 0$, and say what
   $D = 0$ licenses.
6. (M) Exhibit three functions sharing the Hessian
   $\mathrm{diag}(2, 0)$ at the origin whose critical points behave
   differently, and identify what decides each fate.
7. (H) Explain why no test using finitely many derivatives settles every
   degenerate critical point.
8. (H) Transfer the test to Section 10's setting: what plays the
   Hessian's role at a constrained extremum, and on which directions is
   it evaluated?

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 7)</summary>
<div class="wn-spoiler-body">

Slot 2: symmetry makes the eigenvalues real; the most negative one
bounds the quadratic term below by a constant times $\|h\|^2$, and the
remainder is $o(\|h\|^2)$ -- let $\|h\|$ shrink until the ordering is
forced.

Slot 7: a leading term can be pushed to arbitrarily high order -- the
$x^{2n}$ families -- so any fixed battery of derivative tests leaves
functions it cannot classify.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $f(p + h) = f(p) + \frac{1}{2} h^T H h + r(h)$ with
$r(h) = o(\|h\|^2)$: the vanishing gradient removes the linear term,
leaving the quadratic form and a remainder too small to overturn it.

**2.** Symmetry gives real eigenvalues, all negative, so
$h^T H h \leq -c\|h\|^2$ for some $c > 0$; then
$f(p + h) - f(p) \leq -\frac{c}{2}\|h\|^2 + |r(h)|$, and the remainder
is below $\frac{c}{4}\|h\|^2$ once $\|h\|$ is small enough: the
difference is strictly negative, hence a strict maximum.

**3.** Indefiniteness supplies eigenvectors $v_+$ and $v_-$ with
$v^T H v$ of opposite signs; along the lines $p + t v_\pm$ the quadratic
term signs the difference while $|r| = o(t^2)$ dies, so values above and
below $f(p)$ occur arbitrarily close in: neither maximum nor minimum.

**4.** $H = \begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix}$, so
$D = -4 - 1 = -5 < 0$: opposite eigenvalue signs, a saddle at the origin
-- which qualifies for the test, since $\nabla f(0, 0) = (0, 0)$.

**5.** $D > 0$ forces equal eigenvalue signs, and $f_{xx}$ reports them:
a maximum here. $D = 0$ licenses no conclusion -- a zero eigenvalue
hands the decision to higher-order terms the test never sees.

**6.** $x^2 + y^4$, $x^2 - y^4$, and $x^2 + y^3$ share Hessian
$\mathrm{diag}(2, 0)$ at the origin yet give a strict minimum and two
non-extrema: higher-order terms decide, so no second-order table covers
the degenerate case.

**7.** The family $x^{2n}$ has all derivatives below order $2n$ vanishing
at the origin, so any fixed finite battery of derivative tests meets a
function whose first informative term lies beyond its reach:
classification needs nondegeneracy, or every order at once.

**8.** The Lagrangian $L = f - \lambda g$: its Hessian, tested on
tangent directions of the constraint ($\nabla g \cdot v = 0$),
classifies the constrained candidate, because directions off the surface
never move the restricted problem. The free test is the case where every
direction is tangent. The tempting move runs the free test on $f$'s raw
Hessian instead: the constraint removes directions, and that naive
transfer ignores them -- misclassifying constrained extrema.

</div>
</details>

:::

## Stage Gate

:::caution[Pass mark: four of five]
Before Level 2 ([Topology](/glossary/)), answer these five without notes. A failed
gate names the section to reread (1: Section 1; 2: Sections 2 and 7;
3: Sections 3 and 4; 4: Sections 5 and 6; 5: Sections 8 and 9).
1. State the convergence contract with both quantifiers, and prove
   uniqueness of the limit.
2. Define uniform convergence, and give the standard example where
   its absence breaks continuity of the limit.
3. Define differentiability in several variables, and give the
   example with all partials existing yet no differentiability.
4. State the chain rule and the inverse function theorem's
   hypothesis.
5. State the fundamental theorem of calculus, and name the engine
   behind existence for differential equations.

<details class="wn-spoiler">
<summary>Gate answers</summary>
<div class="wn-spoiler-body">

**1.** For every $\varepsilon > 0$ there is $N$ such that $k \geq
N$ gives $|a_k - L| < \varepsilon$; two limits $L \neq M$ are split
by the tolerance $|L - M|/2$ into a contradiction via the triangle
inequality. **2.** One threshold $N$ serving all points at once at
each tolerance; $x^k$ on $[0, 1]$ converges pointwise to a
discontinuous limit. **3.** $f(p + h) = f(p) + Lh + r(h)$ with
$\|r(h)\|/\|h\| \to 0$; $xy/(x^2 + y^2)$ has both partials at the
origin yet diverges along the diagonal. **4.** $D(g \circ f)(p) =
Dg(f(p)) Df(p)$; the inverse function theorem demands $C^1$ near
$p$ and $\det Df(p) \neq 0$. **5.** $F(x) := \int_a^x f$ has $F' =
f$, and $\int_a^b f = G(b) - G(a)$ for antiderivatives $G$; the
engine is the contraction mapping principle applied to the integral
operator.

</div>
</details>

:::

## Problems

**Problems.** The quick checks tested recall. These chain several
results and require full written arguments.

1. Prove the geometric series identity $\sum_{k=0}^{n-1} x^k =
   (1 - x^n)/(1 - x)$ for $x \neq 1$ from Stage B's finite
   identity, then take the $n \to \infty$ limit with Section 1's
   laws to evaluate $\sum x^k$ for $|x| < 1$.
   *(Hint: the finite identity was Stage B's geometric sum; the
   limit argument needs $x^n \to 0$ for $|x| < 1$, which is the
   squeeze against $|x|^n \leq |x|^N |x|^{n - N}$-style splitting or
   directly the contract with $N > \log \varepsilon / \log |x|$.)*
2. Prove: every Cauchy sequence in $\mathbb{R}$ converges, by
   extracting a convergent subsequence (boundedness plus a
   monotone subsequence via the peak-point argument) and showing the
   full sequence follows it.
   *(Hint: Cauchy gives boundedness; the peak argument gives a
   nondecreasing or strictly decreasing subsequence; Section 1's
   completeness converges it; the Cauchy contract with the
   subsequence's index pushes every late term within
   $\varepsilon/2$ of a subsequence term within $\varepsilon/2$ of
   the limit.)*
3. Prove: if $f_k \to f$ uniformly on $[a, b]$ and each $f_k$ is
   continuous, then $f$ is continuous, by the $\varepsilon/3$
   argument.
   *(Hint: $\|f(x) - f(y)\| \leq \|f(x) - f_k(x)\| + \|f_k(x) -
   f_k(y)\| + \|f_k(y) - f(y)\|$; choose $k$ by uniformity to kill
   the outer terms uniformly in $x, y$, then continuity of $f_k$
   for the middle.)*
4. Write out the $C^1$-implies-differentiable proof in full for $n
   = 2$: split the step $h = (h_1, h_2)$ into two coordinate moves,
   apply the MVT to each, and assemble the first-order expansion
   with the remainder bounded via continuity of the partials.
   *(Hint: $f(p + h) - f(p) = [f(p + (h_1, h_2)) - f(p + (0,
   h_2))] + [f(p + (0, h_2)) - f(p)]$; the MVT converts each
   bracket into a partial derivative at an intermediate point times
   the corresponding component; add and subtract the values at $p$
   to expose the error.)*
5. Carry out the inverse function theorem's fixed-point reduction
   for $f(x, y) = (e^x \cos y, e^x \sin y)$ near $(0, 0)$: write
   the update map $x \mapsto x + A(y - f(x))$, verify the
   contraction estimate on a small enough ball, and identify $h$ in
   terms of the Lipschitz constants involved.
   *(Hint: $A = I$ here; the estimate needs $\|Df(z) - Df(p)\|$
   uniformly small for $z$ near $p$, which continuity of the
   entries of $Df$ supplies; the contraction factor is essentially
   that supremum.)*

## Where to Go Next

The calculus of several variables now stands on proved ground: limits
as contracts, derivatives as best linear approximations, integrals as
limits of sums, the elementary functions as constructed series, and
differential equations proved solvable. The course next widens the
canvas itself: **Level 2: Topology**, where distance steps aside and
continuity, compactness, and connectedness are studied on any space
that supports them, paying the debts this stage flagged to H2.

**Next: [Level 2: Topology](/17-core-course/2a-topology/).**
