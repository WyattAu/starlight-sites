---
date: 2026-11-12T00:00:00+00:00
title: "Stage I: Measure"
description: "The machinery of size: sigma-algebras built from the question of which sets can be measured, the Lebesgue integral via Caratheodory's outer measure with the Dirichlet function as the killer instance, the convergence ladder, L^p spaces and their completeness, Fubini-Tonelli, Radon-Nikodym and the birth of probability, Fourier series, and the laws of large numbers with the central limit theorem declared."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Stage I: Measure", "url": "https://mathematics.wyattau.com/17-core-course/stage-i-measure"}]
}
</script>

**The Defect.** The Riemann [integral](/glossary/) (G8) integrates continuous
functions well, and that is where its empire ends. Ask it to
integrate the [function](/glossary/) that is $1$ on the rationals of $[0, 1]$ and
$0$ on the irrationals, and it refuses: every interval, however
small, contains both kinds of point, so no lower sum climbs above
zero and no upper sum drops below one. Yet this function is as
simple as functions come, and its integral *should* be the measure
of the rationals times one. The naive conjecture: make the sums
finer. The repair is deeper: change what "the size of a set" means.
Riemann chopped the *[domain](/glossary/)* into intervals; the new theory assigns
a size to sets first (a measure), then integrates by weighing the
function's level sets. The result integrates the unintegrable,
converges under far weaker hypotheses, and becomes the language of
[probability](/glossary/).

**The One-Line Reveal.** <span class="wn-spoiler-inline" tabindex="0">Measure
a set's size with a countably additive function on a sigma-algebra
(the Borel sets come free from open sets); build the integral from
simple functions as a supremum; the [convergence](/glossary/) ladder (almost
everywhere, in measure, in L^p) replaces pointwise bookkeeping,
Fubini says double integrals commute, Radon-Nikodym makes densities
and therefore probability, and Fourier plus the [limit](/glossary/) laws close the
stage.</span>

*The blur is deliberate: form your own reading of the page first, then
click it.*

**Scope.** Consumes Stage H (completeness, Baire, [compactness](/glossary/)) and
Stage G (the Riemann integral it replaces, uniform convergence). The
constructive centrepiece is Carathéodory's outer-measure argument
(Section 2), proved in full; the monotone and dominated convergence
theorems are proved via Fatou's lemma; the deep structure theorems
(Riesz-Fischer duality, Fubini's construction, Radon-Nikodym, the
central limit theorem) are stated with engines named and payees
booked at Stage M and Stage K. Formal witnesses pause: measures are
far past core Lean.

## 1. Sigma-Algebras: the Sets Worth Measuring

**Ponder 1 (invent the measurable family).** You want a function
$\mu$ assigning a "size" to subsets of $[0, 1]$: $\mu([0, 1]) = 1$,
$\mu(\emptyset) = 0$, intervals get their length. Which operations
on measurable sets must keep measurable sets measurable, if a
counting argument on disjoint pieces is to work? Attempt the list
before reading the definition.

<details class="wn-spoiler">
<summary>Compare your construction</summary>
<div class="wn-spoiler-body">

Counting arguments need: the union of *countably many* measurable
disjoint sets to be measurable (so its measure can be the sum), the
complement to be measurable (so "the rest of the space" is a set),
and therefore countable intersections too (De Morgan, Stage A's
laws). The family stable under complements and countable unions is
a **sigma-algebra**: contains $\emptyset$, closed under complements
and countable unions. Note the countable, not merely finite: the
whole point is to measure limits of constructions, and finite
stability would strand every infinite operation.

</div>
</details>

**Definition (sigma-algebra, measure).** A **sigma-algebra** on $X$
is a family $\Sigma \subseteq \mathcal{P}(X)$ containing $X$, closed
under complements and countable unions. A **measure** is $\mu:
\Sigma \to [0, \infty]$ with $\mu(\emptyset) = 0$ and countable
additivity: for pairwise disjoint $A_k$, $\mu(\bigcup_k A_k) =
\sum_k \mu(A_k)$.

**Definition (Borel sets, Lebesgue measure).** The **Borel
sigma-algebra** on $\mathbb{R}^n$ is the smallest sigma-algebra
containing the open sets. **Lebesgue measure** $\lambda$ assigns
intervals their length; its existence on all Borel sets is Section
2's theorem, the constructive centrepiece of this stage.

**The killer instance, resolved early.** The Dirichlet function
$D = \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$ is Lebesgue integrable
the moment the rationals are measurable with measure zero
(countable set, countably many singletons, each of measure zero:
the union has measure zero by countable additivity), and its
integral is $1 \cdot 0 = 0$. Riemann's refusal was a statement
about Riemann, not about the function.

:::note[Quick check]

1. (E) State the sigma-algebra axioms, and decide where countable
   additivity of a measure gets used on them.
2. (M) Prove that the power set of $X$ is a sigma-algebra, and decide
   why it is not the interesting one on $\mathbb{R}$.
3. (M) Construct the Borel sigma-algebra from its starting family,
   and decide whether every subset of $\mathbb{R}$ is Borel.
4. (H) Trap: "Lebesgue measure of $\mathbb{Q} \cap [0, 1]$ must be
   positive, because the rationals are dense." Compute both measures
   once Lebesgue measure exists, and name the property that decides
   the answer.
5. (H) Decide why the Dirichlet function integrates to zero against
   the Lebesgue integral while failing the Riemann integral, and
   identify the property of the discontinuity set each theory
   demands.
6. (M) Prove that the intersection of two sigma-algebras on $X$ is
   a sigma-algebra.
7. (E) Construct a measure on the power set of ${a, b, c}$ and
   compute its total mass.
8. (M) Prove that countable additivity implies finite additivity.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 5)</summary>
<div class="wn-spoiler-body">

Slot 4: measure the rationals by covering each rational point with an
interval of length $arepsilon/2^{k}$; add the cover's total length.

Slot 5: the Riemann theory asks about [continuity](/glossary/) points; the Lebesgue
theory asks about the measure of the discontinuity set.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Contains the whole space; closed under complements; closed
under countable unions. Countable additivity turns a union of
disjoint measurable pieces into a sum of sizes, which is how every
computation below proceeds. **2.** It satisfies the axioms by construction; on $\mathbb{R}$ it is too large: the classical
Vitali-style constructions produce nonmeasurable sets, and the
Borel sigma-algebra is the workable core. **3.** The smallest
sigma-algebra containing the opens: intersections and complements
of opens included, built as the closure under the sigma-operations.
**4.** Zero and one: countably many singletons sum to zero, and
the complement of a measure-zero set inside $[0, 1]$ carries the
full measure one. The tempting reading (density forces positive
measure) is the mistake: density is a topological fact, and measure
does not care about it. **5.** It is the indicator of a measure-zero
set; the integral weighs level sets by their measure.
**6.** $X$ is in both; a complement in the intersection lies in each, hence in the intersection; countable unions likewise: each sigma-algebra contains the union, so their intersection does. **7.** $\mu(A) := |A|$ (counting measure): each of the three atoms
carries mass $1$, and finite additivity sums them to $3$. **8.** Pad a finite disjoint family with copies of $\emptyset$ (measure zero) to make it countable; the countable sum of zeros plus the real terms equals the finite sum.

</div>
</details>

:::

## 2. Outer Measure and Carathéodory: the Constructive Core

**Ponder (attempt the construction).** Invent the size of a strange
set $A \subseteq \mathbb{R}$: you may cover it by countably many
intervals and add their lengths. One cover overestimates; what
should the set's size be, given infinitely many covers? Then attempt
the harder half: your construction assigns sizes to *all* sets, but
countable additivity fails for some. What property must a set have
for the construction to behave?

<details class="wn-spoiler">
<summary>The construction and the test</summary>
<div class="wn-spoiler-body">

The size is the infimum over all covers:
$\lambda^*(A) := \inf \{\sum_k \ell(I_k) : A \subseteq
\bigcup_k I_k\}$, the **outer measure**. It is defined everywhere
and subadditive ($\lambda^*(A \cup B) \leq \lambda^*(A) +
\lambda^*(B)$), but not additive on all sets. Carathéodory's test:
call $A$ **measurable** when for *every* test set $E$, $\lambda^*(E)
= \lambda^*(E \cap A) + \lambda^*(E \setminus A)$: cutting any set
by $A$ never creates or destroys size. The measurable sets form a
sigma-algebra, and outer measure restricted to them is a genuine
countably additive measure. The test is the definition's entire
content: measurability is not a property you see, it is the property
that makes the arithmetic work.

</div>
</details>

**Theorem (Carathéodory).** The measurable sets form a sigma-algebra
containing every open set, and $\lambda^*$ restricted to them is
countably additive: this is Lebesgue measure.

*Proof shape.* Sigma-closure is two complements-and-unions chases
from the test's definition (Problem 1 runs them). Intervals are
measurable by direct computation, so all opens (countable unions of
intervals) are measurable. Countable additivity is the deep half:
for disjoint measurable $A_k$ and any $E$, the test applied in
[sequence](/glossary/) telescopes $\lambda^*(E) \geq \sum_k \lambda^*(E \cap
A_k) + \lambda^*(E \setminus \bigcup A_k)$, and applying the
[inequality](/glossary/) with $E := \bigcup A_k$ and subadditivity the other way
closes equality. $\blacksquare$

*In words:* outer measure prices every set by the cheapest interval
cover; measurability is the audit that the price is honest under
cutting; Carathéodory says the audited sets are closed under
everything you need, and the audit-free price is a real measure.
The Borel sets pass the audit, and the intervals price honestly.

:::note[Quick check]

1. Define outer measure, and compute $\lambda^*$ of a single point
   and of $\mathbb{Q} \cap [0, 1]$.
2. State Carathéodory's measurable-set test.
3. Why do opens pass the audit?
4. Name the two inequalities whose [combination](/glossary/) gives countable
   additivity.
5. What does "the audit-free price is a real measure" say in
   symbols?
6. Compute $\lambda^*$ of $[0, 1]$ by covers, and of a two-point
   set.
7. Prove outer measure is monotone: $A \subseteq B$ implies
   $\lambda^*(A) \leq \lambda^*(B)$.
8. Verify the interval $(0, 1)$ passes Carathéodory's test for the
   test set $E := [0, 2]$.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 6)</summary>
<div class="wn-spoiler-body">

Slot 2: the Carathéodory test says a set E is measurable when splitting ANY trial set T preserves outer measure: $\lambda^*(T) = \lambda^*(T \cap E) + \lambda^*(T \cap E^c)$.

Slot 6: $[0, 1]$ is covered by itself ($\lambda^* = 1$); a two-point set is covered by intervals of total length arbitrarily small, so its outer measure is $0$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The infimum of total interval length over countable covers;
a point is covered by intervals of arbitrary small length
($\lambda^* = 0$), and so is the rationals in $[0, 1]$ (countably
many points). **2.** For every $E$:
$\lambda^*(E) = \lambda^*(E \cap A) + \lambda^*(E \setminus A)$.
**3.** Intervals pass by direct computation, and the measurable
sets are closed under countable unions, which the audit's structure
provides. **4.** Superadditivity from the telescoped test, and
subadditivity of outer measure. **5.** $\lambda := \lambda^*|_\Sigma$
satisfies the measure axioms on the sigma-algebra of audited sets.
**6.** $[0, 1]$ is covered by itself at length $1$ and cannot be covered for less (compactness of honest covers), so $\lambda^* = 1$; a two-point set is covered by intervals of total length under any $\varepsilon$, so $\lambda^* = 0$. **7.** Every cover of $B$ is a cover of $A$, so $A$'s infimum runs over a larger family: $\lambda^*(A) \leq \lambda^*(B)$. **8.** $\lambda^*(E) = 2$; $E \cap (0, 1) = (0, 1)$ has outer measure $1$ and $E \setminus (0, 1) = {0} \cup [1, 2]$ has outer measure $1$; $1 + 1 = 2$: the test holds.

The trap is demanding additivity from outer measure on arbitrary sets: $\lambda^*$ is only subadditive until Carathéodory's test certifies the sets -- countable additivity lives on the audited sigma-algebra, and splitting an unaudited set is exactly where $\lambda^*(A \cup B) = \lambda^*(A) + \lambda^*(B)$ fails.

</div>
</details>
:::

## 3. The Integral, and the Convergence Ladder

**Definition (integral).** A **simple function** is a finite linear
combination of indicators of measurable sets. For simple $s \geq 0$,
$\int s := \sum_k a_k \mu(A_k)$. For measurable $f \geq 0$:
$\int f := \sup \{\int s : 0 \leq s \leq f, s \text{ simple}\}$,
with general $f$ split into positive and negative parts.

**Theorem (monotone convergence).** For $0 \leq f_1 \leq f_2 \leq
\cdots$ measurable: $\int \lim f_k = \lim \int f_k$ (both sides may
be infinite).

*Proof sketch.* Monotonicity gives $\lim \int f_k \leq \int \lim
f_k$; the reverse is the content: any simple $s \leq \lim f_k$
forced below level $c$ is eventually below $f_k$ on a large-measure
piece, and the tail argument closes the gap (Problem 2 finishes
it). $\blacksquare$

**The killer instance, computed.** $\int D = \sup \{\int s : s \leq
D\}$; the only simple functions below $D$ vanish off a subset of
the rationals, a measure-zero set, so every $\int s = 0$: the
supremum is $0$, as promised.

**Definition (the convergence ladder).** $f_k \to f$: **almost
everywhere** (a.e.) when off a measure-zero set; **in measure**
when $\mu(|f_k - f| > \varepsilon) \to 0$; **in $L^1$** when
$\int |f_k - f| \to 0$.

**Theorem (dominated convergence).** If $f_k \to f$ a.e. and
$|f_k| \leq g$ with $\int g < \infty$, then $\int |f_k - f| \to 0$.

*Proof shape.* Fatou's lemma ($\int \liminf \leq \liminf \int$,
proved from monotone convergence applied to tails) applied to $g -
f_k$ and $g + f_k$ squeezes both sides; the domination is what
makes the tails integrable. $\blacksquare$

**The ladder's traffic rules.** Uniform implies a.e. and in measure;
a.e. plus domination implies $L^1$ implies in measure; in measure
has a subsequence converging a.e. (the Riesz thread, Problem 3).
Counterexamples flow the other way: $t^k$ converges a.e. but not
uniformly and not in $L^1$ (each $\int |t^k - \mathbf{1}_{{1}}|$
stays $1 - 1/(k+1)$), the ladder's standing specimen.

:::note[Quick check]

1. (E) Define the integral of a simple function, and of a general
   nonnegative one.
2. (E) Formulate monotone convergence, and explain which bounded-convergence result it generalises
   Stage G.
3. (M) Compute $\int D$, where $D := \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$
   is Section 2's Dirichlet indicator, and say which property of the
   rationals' measure makes the answer what it is.
4. (M) Order the three convergence modes (almost everywhere, in
   measure, in $L^1$) by implication, and give the standing
   counterexample $f_k(t) = t^k$ on $[0, 1]$: which modes hold for
   it and which fail?
5. (M) Formulate dominated convergence, and name the Fatou lemma that proves it.
6. (M) Compute $\int \mathbf{1}_{\text{irrationals}}$ on $[0, 1]$.
7. (H) Prove the integral is monotone: $f \leq g$ implies $\int f
   \leq \int g$.
8. (H) Give a sequence converging in measure but not almost everywhere,
   the running-boxes construction.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: almost everywhere is the coarsest mode, in measure the most flexible -- a.e. convergence implies in measure on finite measure spaces, and the converse needs subsequence extraction.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\int (\sum a_k \mathbf{1}_{A_k}) = \sum a_k \mu(A_k)$;
then the supremum over simple functions below. **2.** $\int \lim
f_k = \lim \int f_k$ for increasing nonnegative sequences; it
generalises Stage G's infinite sums as suprema of partial sums.
**3.** Zero, by the supremum over simple functions below the
indicator of a measure-zero set. **4.** Uniform convergence forces
the other two; a.e. convergence under an integrable dominator
upgrades to $L^1$, and $L^1$ in turn forces convergence in measure;
every in-measure sequence carries an a.e.-convergent subsequence.
Specimen: $t^k$, a.e. yes, uniform and $L^1$ no. **5.** A.e. convergence plus an integrable
dominator gives $L^1$ convergence; Fatou's lemma proves it.
**6.** The irrationals' complement has measure zero, so the indicator equals $1$ almost everywhere and its integral is $1$ (every simple function below it can be raised on a full-measure piece). **7.** Every simple $s \leq f$ satisfies $s \leq g$, so the supremum defining $\int f$ is taken over a subfamily of the one defining $\int g$. **8.** Slide a box of width $1/n$ across $[0, 1]$ repeatedly: $\mu(\text{box at stage } k) \to 0$ gives convergence in measure, while every point is covered infinitely often, so pointwise limits fail everywhere.

Slot 8: the typewriter sequence -- indicator blocks marching across
$[0, 1]$ -- converges in measure to $0$ yet equals $1$ at infinitely
many points.

The trap is reading the Dirichlet function's integral as an improper
Riemann computation: Lebesgue's theory integrates it as zero because
the rationals are a null set -- the machinery, not a trick, produces
the value.

</div>

:::

## 4. L^p Spaces: Norms and Completeness

**Ponder 1 (attempt the [exponent](/glossary/) pairing).** The Hölder bound $\int |fg| \leq \|f\|_p \|g\|_q$ pairs the exponents $p$ and $q$. Attempt the bound on the model case $f = g = \mathbf{1}_{[0, 1/2]}$ in $L^2[0, 1]$: what relation between $p$ and $q$ makes the bound sharp, and what does the case $p = q$ remind you of?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The bound holds with equality exactly when $p = q = 2$: both sides give $1/2$. That case is Cauchy-Schwarz, and the general pairing $1/p + 1/q = 1$ is its generalisation; the proof's engine (Young's inequality $ab \leq a^p/p + b^q/q$) is the one-[variable](/glossary/) optimisation of Stage G.

</div>
</details>

**Definition.** For $1 \leq p < \infty$: $L^p := $ (measurable $f$
with $\int |f|^p < \infty$) modulo a.e.-equality, with
$\|f\|_p := (\int |f|^p)^{1/p}$; $L^\infty$ uses the essential
supremum.

**Theorem (Hölder, Minkowski).** For $1/p + 1/q = 1$: $\int |fg|
\leq \|f\|_p \|g\|_q$; and $\|f + g\|_p \leq \|f\|_p + \|g\|_p$:
$L^p$ is a normed space.

*Proof shape.* Hölder from Young's inequality $ab \leq a^p/p +
b^q/q$ (one-variable calculus, Stage G's [derivative](/glossary/) minimisation);
Minkowski from Hölder applied to the split $(|f| + |g|)^p \leq
|f|(|f| + |g|)^{p-1} + |g|(|f| + |g|)^{p-1}$. $\blacksquare$

**Theorem (Riesz-Fischer).** $L^p$ is complete: every Cauchy
sequence in $\| \cdot \|_p$ converges in $L^p$.

*Proof shape.* From a [Cauchy sequence](/glossary/) extract a rapidly Cauchy
subsequence ($\|f_{k+1} - f_k\|_p < 2^{-k}$); the monotone
convergence theorem shows the [series](/glossary/) $\sum (f_{k+1} - f_k)$
converges absolutely a.e., its sum is the limit, and domination by
the geometric tail puts the whole sequence in $L^p$; completeness
of the real line at each point does the pointwise assembly, the
same shape as 2B's function-space completeness with integrals in
place of suprema. $\blacksquare$

**The duality statement, declared.** For $1 < p < \infty$, every
continuous linear functional on $L^p$ is [integration](/glossary/) against a
unique $L^q$ function: $(L^p)^* \cong L^q$. The proof needs the
radon-nikodym theorem of Section 5 and uniform convexity tools; the
course declares it with Stage M as payee, where it becomes the
first of the four pillars.

:::note[Quick check]

1. (E) Why identify functions equal almost everywhere?
2. (E) Formulate Hölder's inequality with the conjugate exponent, and say when equality holds.
3. (M) Derive Minkowski from Hölder in one line.
4. (M) What does rapidly Cauchy [mean](/glossary/), and why extract it?
5. (M) Formulate the duality theorem, and name which stage pays for it.
6. (M) Compute $\|\mathbf{1}_{[0, 1]}\|_p$ for every $p$.
7. (H) Prove $\|f\|_1 = 0$ implies $f = 0$ a.e.
8. (H) Interpret Hölder's endpoint case $q = \infty$, and what essential boundedness means.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 5)</summary>
<div class="wn-spoiler-body">

Slot 4: a sequence is rapidly Cauchy when the Cauchy errors decay geometrically -- extracting such a subsequence is what lets completeness close.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The integral cannot see measure-zero differences
($\int |f - g| = 0$), so without the identification $\| \cdot \|_p$
is a seminorm and Cauchy sequences converge to the wrong object.
**2.** $\int |fg| \leq \|f\|_p \|g\|_q$ when $1/p + 1/q = 1$,
with equality in the proportional case -- the conjugate-exponent
relation is precisely what lets Young's inequality close.
**3.** $\|f + g\|_p^p \leq \|f\|_p \|f+g\|_p^{p-1} +
\|g\|_p\|f+g\|_p^{p-1}$; divide by $\|f+g\|_p^{p-1}$. **4.** A
subsequence with $\sum_k \|f_{k+1} - f_k\|_p < \infty$; extracted
because Cauchy alone does not give a summable tail, and summability
is what the monotone convergence step consumes. **5.** $(L^p)^*
\cong L^q$ for $1 < p < \infty$: functionals on $L^p$ all arise by
pairing with an $L^q$ function, uniquely up to the almost-everywhere
identification -- Stage M pays the duality's bill.
**6.** $(\int \mathbf{1}_{[0,1]}^p)^{1/p} = 1^{1/p} = 1$ for every finite $p$: the indicator's norm is independent of $p$. **7.** $\int |f| = 0$ with $|f| \geq 0$ forces $|f| = 0$ off a null set: otherwise the set ${|f| > 1/n}$ would have positive measure for some $n$, contributing a positive integral. **8.** $|\int f g| \leq \|f\|_1 \|g\|_\infty$: $|g|$ is bounded by its essential supremum almost everywhere, so it factors out of the integral.

Slot 5: the dual of $L^p$ is $L^q$ -- every bounded linear
functional on $L^p$ is integration against an $L^q$ function.

The trap is reading Hölder's inequality as Cauchy-Schwarz with
different letters: the conjugate-exponent relation $1/p + 1/q = 1$
is what makes the Young inequality close -- CS is the $p = q = 2$
special case.

</div>

:::

## 5. Product Measures, Fubini-Tonelli, and Change of Variables

**Ponder 1 (attempt the reordering).** You can compute $\int_0^1 \int_0^1 xy \, dy \, dx$ in either order and get the same value. Attempt to invent a function where the two orders disagree, and then state what property of a function must be required to forbid the disagreement.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The classical instance integrates $2xy/(x^2+y^2)^2$-style kernels: each single integral is finite but the two orders give different answers, and the resolution is that $\int|f| = \infty$. Fubini's hypothesis (absolute integrability) is exactly the condition that forbids the pathology; without it, iterated integrals can lie.

</div>
</details>

**Definition (product measure).** For measures $\mu$ on $X$ and $\nu$
on $Y$, the product $\mu \otimes \nu$ is the measure on $X \times Y$
with $(\mu \otimes \nu)(A \times B) = \mu(A)\nu(B)$, extended to
the product sigma-algebra.

**Theorem (Tonelli, Fubini).** For nonnegative measurable $f$:
$\int_X \int_Y f = \int_Y \int_X f = \int_{X \times Y} f$ (Tonelli,
no hypotheses beyond measurability). For integrable $f$ (absolute
integrability), the same for signed $f$, and $f$'s slices are
integrable for almost every slice (Fubini).

*Honest scope.* The construction runs through monotone classes and
is Stage M's warm-up; the course states the theorems here, proves
the easy direction (Tonelli for indicators is one line from
product-measure's definition, then linearity), and books the full
construction as Problem 5 with the machinery named. The
**change-of-variables formula** ($\int g(\phi(x))
|\det D\phi(x)|\, dx$ under a diffeomorphism $\phi$) is stated with
Stage G's inverse function theorem as its engine; the
primitive-route proof runs below in this section, and the
manifold-level spending of the formula stays booked at Stage J,
where diffeomorphisms are native.

:::note[Quick check]

1. (E) Define the product measure on rectangles, and name the
   sigma-algebra it lives on.
2. (E) Formulate Tonelli's theorem, and explain why nonnegative measurability suffices.
3. (M) What does Fubini add over Tonelli?
4. (M) Where does absolute integrability enter Fubini's proof route?
5. (M) State the change-of-variables formula and the Stage G theorem it
   stands on.
6. (M) Verify $(\lambda \otimes \lambda)((0, 1) \times (0, 2)) = 2$
   from the rectangle definition.
7. (H) Derive Tonelli's line for indicators, and explain why one line suffices.
8. (H) Compute $\int_0^1 \int_0^1 x y \, dy \, dx$ two ways.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 3)</summary>
<div class="wn-spoiler-body">

Slot 2: Tonelli needs only NONNEGATIVE measurability -- infinite integrals are allowed, which is why no integrability hypothesis appears.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $(\mu \otimes \nu)(A \times B) = \mu(A) \nu(B)$ on the
product sigma-algebra, generated by measurable rectangles. **2.**
Nonnegative measurable $f$ may be integrated in either order with
equal results (possibly infinite); infinity is an acceptable
outcome, so no finiteness needed. **3.** The signed case: integrable
$f$ may be reordered and sliced, and slices are integrable almost
everywhere. **4.** Tonelli applied to $|f|$ certifies
$\int |f| < \infty$ first; only then may the signed splittings
commute. **5.** $\int g(\phi(x)) |\det D\phi(x)| dx = \int g(u) du$
under a diffeomorphism; Stage G's inverse function theorem.
**6.** The rectangle has product measure $\lambda((0,1)) \cdot \lambda((0,2)) = 1 \cdot 2 = 2$. **7.** $\int_X \int_Y \mathbf{1}_{A \times B} = \mu(A)\nu(B) = \int_{X \times Y} \mathbf{1}_{A \times B}$: the product-measure definition read as an integral identity, then extended by linearity and monotone convergence. **8.** Inner integral gives $x/2$, outer gives $1/4$; swapping the order gives $y/2$ then $1/4$: equal, as Fubini demands.

Slot 3: Fubini's extra hypothesis is $\int\int |f| < \infty$ --
absolute integrability is what licenses reordering the iterated
integrals.

The trap is swapping the iterated integrals without checking
$\int\int |f| < \infty$: Tonelli applies to the absolute value
first, and Fubini is the corollary -- the counterexamples live
exactly where that step is skipped.

</div>

:::

**Ponder 2 (invent the one-coordinate reduction).** Proving the
change-of-variables formula for an arbitrary diffeomorphism in one
blow is hopeless: the map bends every direction at once. Attempt the
reduction before reading on: which special maps should carry the
proof first, and why should composing them recover the general case?

<details class="wn-spoiler">
<summary>The reduction</summary>
<div class="wn-spoiler-body">

Start with maps that change a single coordinate and pin the rest:
their derivative matrices differ from the identity in one row, the
Jacobian is then one [partial derivative](/glossary/), and Stage G's
one-dimensional substitution theorem does all the real work, one
slice at a time. Add the simple linear maps: rescaling one
coordinate by a nonzero constant, swapping two coordinates. Every
invertible linear map is a product of elementary ones of these
kinds, and the inverse function theorem flattens a general
diffeomorphism, near each point, into a linear part followed by
one-coordinate shears; composition multiplies Jacobian factors, so
the special cases compose into the theorem.

</div>
</details>

**Definition (primitive mapping; Rudin's 10.2).** A $C^1$ map
$\Phi: \mathbb{R}^n \to \mathbb{R}^n$ of the form
$\Phi(x_1, \ldots, x_n) = (u(x_1, \ldots, x_n), x_2, \ldots, x_n)$
is **primitive**: one coordinate changes through $u$, the rest ride
along unchanged.

**Theorem (change of variables for primitives).** Let $K$ be a
compact box and $u \in C^1$ on a neighbourhood of $K$ with
$D_1 u \neq 0$ throughout $K$. Set $\Phi(x) = (u(x), x_2, \ldots,
x_n)$. Then $\Phi$ is one-to-one on $K$, and for every continuous
$f$ on $\Phi(K)$:
$$
\int_{\Phi(K)} f(y)\, dy = \int_K f(\Phi(x))\, |D_1 u(x)|\, dx.
$$

*Proof shape.* Injectivity: on a box $D_1 u$ keeps a constant sign
(continuous and never zero), so each slice $x_1 \mapsto u(x_1, x_2,
\ldots, x_n)$ moves strictly monotonically while the remaining
coordinates are pinned -- distinct inputs give distinct outputs. The
Jacobian collapses: rows $2$ through $n$ of $D\Phi$ are the pinned
coordinate functionals $e_2^T, \ldots, e_n^T$, so expansion along
that identity block leaves $D_1 u$ as the entire [determinant](/glossary/). The
identity is sliced: Fubini cuts both sides along the first
coordinate; on each slice Stage G's substitution theorem applies to
the strictly monotone $C^1$ function $u$; the [chain rule](/glossary/) matches the
substituted weight with $|D_1 u|$; Tonelli reassembles, needing
nothing beyond nonnegativity of the pieces. $\blacksquare$

**From primitives to the general formula.** Three reductions
compose into the full route.

*Linear maps.* The elementary matrices of Gaussian elimination come
in three kinds: swaps of two coordinates (Fubini's reordering),
rescalings of one coordinate (one-dimensional substitution with
weight $|c|$), and shears $x_1 \mapsto x_1 + c\,x_2$ -- which are
themselves primitives, with unit weight. Elementary matrices
generate every invertible linear operator, so the formula holds for
each of them with the constant factor $|\det A|$: the linear case is
exercise 10.3's content.

*Factorisation.* The inverse function theorem (Stage G) flattens a
$C^1$ map with nonvanishing Jacobian, near each point, into a linear
part followed by primitive shears that rebuild the coordinates one
at a time. Compactness of $K$ trims the resulting open cover to
finitely many patches, and a partition of unity blends them -- the
assembly exercise 10.4 walks.

*Composition.* If the formula holds for $\Psi$ and for $\Phi$, it
holds for $\Phi \circ \Psi$: the chain rule gives
$D(\Phi \circ \Psi) = (D\Phi \circ \Psi) \cdot D\Psi$, and
$\det(AB) = \det A \det B$ condenses the step weights into the
single factor $|\det D\Phi|$. That telescoping product is exactly
why one-coordinate pieces reproduce the general Jacobian.

The identity, proved for continuous functions on boxes, climbs the
monotone-class ladder from there: indicators of boxes, finite linear
combinations of them, nonnegative integrable functions by monotone
convergence, signed functions through their positive and negative
parts, measurable domains by exhaustion. This closes the flat-space
formula under Rudin's hypotheses ($C^1$, injective, nonvanishing
Jacobian); what remains booked to Stage J is the manifold-level
spending -- orientations, differential forms, curvature -- which is
where diffeomorphisms are native.

:::note[Quick check]

1. (E) Define a primitive mapping, and compute its Jacobian
   determinant.
2. (E) Why is a primitive with $D_1 u \neq 0$ one-to-one on a box?
3. (M) Reconstruct the slice-by-slice proof of the primitive
   formula, naming each licence it consumes.
4. (M) Where does $\det(AB) = \det A \det B$ earn its keep in the
   composition step, and what stalls without it?
5. (M) Explain how the elementary matrices of elimination cover the
   linear case, and what each kind contributes.
6. (M) State the monotone-class ladder that lifts the identity from
   continuous functions on boxes to all integrable functions.
7. (H) A map has $|\det D\Phi| \equiv 1$ everywhere: what does the
   formula then assert, and give a non-orthogonal map with this
   property.
8. (H) Decide why finitely many factorisation patches suffice on a
   compact set, and name the blending tool.

<details class="wn-spoiler">
<summary>Nudges (slots 5 and 8)</summary>
<div class="wn-spoiler-body">

Slot 5: elimination needs three move types -- swap two rows, rescale
one row, add a multiple of one row to another -- and every one of
them is already a proved case on this page.

Slot 8: compactness shrinks the local cover to a finite one; the
blending tool is the partition of unity, built properly in Stage J's
opening chapters.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Phi(x) = (u(x), x_2, \ldots, x_n)$ with $u$ continuously
differentiable; rows $2$ through $n$ of the derivative are the
pinned coordinate functionals, so expanding along that identity
block collapses the determinant to the single entry $D_1 u$.
**2.** The derivative's sign cannot change on a box, so every slice
$x_1 \mapsto u(x_1, \cdot)$ moves strictly monotonically while all
other coordinates stay pinned: two distinct inputs cannot land on
one output. **3.** Injectivity from the fixed sign; Fubini slicing
both sides along the first coordinate; Stage G's substitution on
each strictly monotone slice; the chain rule identifying the weight
as $|D_1 u|$; Tonelli reassembling the nonnegative pieces.
**4.** It condenses the product of step weights along the
factorisation chain into the single factor $|\det D\Phi|$; without
the determinant's product rule the chain telescopes nowhere and the
general Jacobian never appears. **5.** Swaps give Fubini's
reordering, rescalings give the one-dimensional weight $|c|$, and
shears are linear primitives with unit weight; elementary matrices
generate every invertible operator, so the identity transfers with
$|\det A|$ as the constant factor. **6.** Indicators of boxes
first, then their finite linear combinations, then the
monotone-limit step for all nonnegative integrands, then signed
functions through their positive and negative parts; domains widen
by exhaustion. **7.** Full integral invariance: the weight is one
everywhere, so volumes and integrals survive the map unchanged; the
shear $(x, y) \mapsto (x + y, y)$ has unit determinant and is far
from orthogonal, which is why unit Jacobian is weaker than rigidity.
**8.** The inverse function theorem's patches cover the compact set
openly, and compactness trims to a finite subcover; a partition of
unity blends the finitely many pieces into one global identity.

The trap is attacking the general formula with a bare chain-rule
computation on an arbitrary map: the argument only runs because each
layer of the factorisation is a primitive or an elementary linear
map -- drop the factorisation and the slice-wise substitution has
nothing to grip.

</div>
</details>

:::

**Polar coordinates, the flagship composition.** The map
$\Phi(r, \theta) = (r\cos\theta, r\sin\theta)$ is the standing
instance of the whole route. The direct determinant: $D\Phi$ has
columns $(\cos\theta, \sin\theta)$ and $(-r\sin\theta, r\cos\theta)$,
so $\det D\Phi = r\cos^2\theta + r\sin^2\theta = r$, the familiar
radius-weight of the area element $r\, dr\, d\theta$. It also
decomposes into primitives. On the strip $\cos\theta > 0$, put
$\Psi_1(r, \theta) = (r\cos\theta, \theta)$ (primitive in the first
coordinate, weight $\cos\theta$) and $\Psi_2(s, t) = (s, s\tan t)$
(primitive in the second, weight $s\sec^2 t$). The composite is
$\Psi_2 \circ \Psi_1 (r, \theta) = (r\cos\theta,
r\cos\theta\tan\theta) = (r\cos\theta, r\sin\theta)$, and the weight
factors multiply: $\cos\theta \cdot r\cos\theta \cdot \sec^2\theta
= r$. Injectivity needs care: the strip $-\pi < \theta \leq \pi$
with $r > 0$ covers the punctured plane exactly once, the origin
(where injectivity dies) is a single point of measure zero, and any
narrower strip misses directions. Polar change of variables then
reads:
$$
\iint_D f(x, y)\, dx\, dy = \int_{\Phi^{-1}(D)} f(r\cos\theta,
r\sin\theta)\, r\, dr\, d\theta.
$$

**The Gaussian integral, computed for real.** Let $G = \int_{
-\infty}^{\infty} e^{-x^2}\, dx$. The computation consumes three
licences in order. First, Tonelli: the integrand is nonnegative, so
$G^2 = \iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\, dx\, dy$, with the
improper limits handled by exhausting the plane through disks and
passing to the monotone limit. Second, polar substitution with
weight $r$: the disk of radius $R$ contributes $\int_0^{2\pi}
\int_0^R e^{-r^2} r\, dr\, d\theta = 2\pi \cdot \frac{1 - e^{-R^2}}{2}$.
Third, the limit: $G^2 = \pi$, and nonnegativity selects the root,
$G = \sqrt{\pi}$. Every licence is one of this stage's theorems --
the Gaussian is the convergence machinery plus the Jacobian, nothing
else.

**Gamma and Beta, by substitution.** Define $\Gamma(a) = \int_0
^\infty t^{a-1} e^{-t}\, dt$ for $a > 0$. Integration by parts
telescopes $\Gamma(a + 1) = a\,\Gamma(a)$, so $n! = \Gamma(n + 1)$:
the factorial becomes an integral. The substitution $t = x^2$ ties
the half-factorial to the Gaussian: $\Gamma(1/2) = \int_0^\infty
t^{-1/2} e^{-t}\, dt = 2\int_0^\infty e^{-x^2}\, dx = \sqrt{\pi}$.
The even Gaussian moments follow: $\int_0^\infty t^{2m+1} e^{-t^2}\,
dt = \frac{1}{2}\,\Gamma(m + 1) = \frac{m!}{2}$, and the same
substitution gives $\int_0^1 (-\ln t)^n\, dt = n!$. These are the
evaluations Rudin's exercises target. The **Beta function** is
$B(a, b) = \int_0^1 t^{a-1} (1 - t)^{b-1}\, dt$ for $a, b > 0$, and
the identity $B(a, b) = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a + b)}$ is
itself a change of variables: Tonelli splits the product
$\Gamma(a)\Gamma(b)$ into a double integral over the positive
quadrant, the map $(u, v) \mapsto (uv, u(1 - v))$ -- equivalently
$u = x + y$, $v = x/(x + y)$ -- reshapes it with weight $u$, and the
integral gathers as $\Gamma(a + b)\, B(a, b)$. Symmetry $B(a, b) =
B(b, a)$ is the one-dimensional substitution $t \mapsto 1 - t$: a
primitive with unit weight. The reflection identity
$\Gamma(a)\Gamma(1 - a) = \frac{\pi}{\sin(\pi a)}$ for $0 < a < 1$
descends from Beta at $b = 1 - a$, but its evaluation is
complex-analytic at heart: booked to Stage K, the same ledger as the
central limit theorem's characteristic functions.

**Where the formula lies: folds and collapsed ranks.** The
hypotheses are not decoration; drop either and the computation
silently overcounts. Specimen one, the fold: $\phi(x) = x^2$ on
$[-1, 1]$ is two-to-one onto $[0, 1]$, and $\phi'(x) = 2x$ dies at
the crease $x = 0$. Feeding it in blindly gives $\int_{-1}^{1}
g(x^2)\, |2x|\, dx = 2\int_0^1 g(u)\, du$ -- twice the image
integral, because the two sheets are each counted once. Injectivity
pins the sheet multiplicity at one: that is its entire role in the
theorem. Specimen two, the wrap: run the polar angle over a doubled
strip and every plane integral doubles, because each point of the
plane is now covered by two parameter values. Specimen three, the
collapsed [rank](/glossary/): where $\det D\Phi = 0$, the slices stop being
strictly monotone, Stage G's substitution loses its grip, and the
image can drop a dimension entirely. The repair that tracks
multiplicity honestly -- the area formula, counting folds with
weight -- is Stage J's payee.

:::note[Quick check]

1. (E) Compute the Jacobian determinant of the polar map directly
   from its two columns.
2. (M) Verify that $\Psi_1(r, \theta) = (r\cos\theta, \theta)$ and
   $\Psi_2(s, t) = (s, s\tan t)$ compose to the polar map on the
   right half-strip, and multiply their weight factors.
3. (M) Prove $\iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\, dx\, dy =
   \pi$, naming every licence the computation consumes.
4. (M) Deduce $\int_{-\infty}^{\infty} e^{-x^2}\, dx = \sqrt{\pi}$
   from the plane value, and say what makes the square root honest.
5. (M) Connect $\Gamma(1/2)$ to the Gaussian through the
   substitution $t = x^2$.
6. (M) Compute the Jacobian of $(u, v) \mapsto (uv, u(1 - v))$ and
   explain how the Beta-Gamma identity factors through it.
7. (H) Diagnose the overcount in $\int_{-1}^{1} g(x^2)\, |2x|\, dx$
   read as $\int_0^1 g$, and name the missing licence.
8. (H) Decide what dies where $\det D\Phi = 0$: the statement, the
   proof route, or both.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 8)</summary>
<div class="wn-spoiler-body">

Slot 3: the integrand is nonnegative, so Tonelli runs on the disk
exhaustion -- no absolute-convergence check appears anywhere.

Slot 8: at a [critical point](/glossary/) the slices stop being strictly monotone,
and the substitution engine loses its gear -- judge the proof route,
not only the formula.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The columns are $(\cos\theta, \sin\theta)$ and $(-r\sin\theta,
r\cos\theta)$; the determinant is $r\cos^2\theta + r\sin^2\theta =
r$, the radius-weight of the area element, read off directly.
**2.** $\Psi_1$ returns $(r\cos\theta, \theta)$ and $\Psi_2$ sends
$(s, t)$ to $(s, s\tan t)$, so their composite is $(r\cos\theta,
r\sin\theta)$; the factors $\cos\theta$ and $s\sec^2 t$, evaluated
at $(s, t) = (r\cos\theta, \theta)$, multiply to $r$ -- the
determinant product rule in numbers. **3.** Tonelli on the
nonnegative integrand with the plane exhausted by disks, the polar
substitution carrying weight $r$, the inner value $\int_0^\infty r
e^{-r^2} dr = \frac{1}{2}$, and the angle contributing $2\pi$: the
product is $\pi$. **4.** Tonelli factors the plane integral into the
square of the line integral, and nonnegativity of $e^{-x^2}$ pins
the root to its positive branch: no sign ambiguity survives.
**5.** With $t = x^2$ the differential transforms as $dt = 2x\, dx$
and $t^{-1/2} = 1/x$, so $\Gamma(1/2) = 2\int_0^\infty e^{-x^2}\,
dx$: the half-factorial equals the Gaussian. **6.** The derivative
has determinant $v(-u) - u(1 - v) = -u$, absolute value $u$; after
the substitution the exponential pairs with $u^{a+b-1}$ (a Gamma)
while $v^{a-1}(1 - v)^{b-1}$ remains (a Beta), and Tonelli splits
the two apart. **7.** The square map folds the interval onto $[0,
1]$ with multiplicity two, so the computed value lands at double the
image integral; injectivity is the missing licence -- it is what
pins multiplicity at one. **8.** Both suffer, but the route dies
first: where the Jacobian vanishes the slices cease to be strictly
monotone, Stage G's substitution is unavailable, and the image can
drop a dimension -- the theorem's engine, not merely its hypothesis,
fails there.

The trap is feeding a folding map into the formula and trusting
whatever number comes out: a two-to-one wrap counts its overlapping
sheet twice, so the output is a multiple of the true integral --
injectivity and the nonvanishing Jacobian are licences, not
decoration.

</div>
</details>

:::

**The a.e. dictionary, the a.e. fundamental theorem, and the price
of Fubini.** Sections 3 through 5 used "almost everywhere" as a
working phrase; this addendum fixes the grammar, collects the
theorem the phrase buys, audits the one swap the theory forbids,
and finishes with the measurability basics underneath the exercise
cluster Rudin's chapter 11 targets: equality classes, the a.e.
fundamental theorem, the iterated-integral counterexamples, and the
sigma-algebra closure properties.

**Equality a.e. is a quotient.** Call a property true almost
everywhere when its failure set has measure zero. On measurable
functions define $f \sim g$ when $\mu(\{x : f(x) \neq g(x)\}) = 0$.
This is an equivalence relation: reflexivity and symmetry are
immediate, and transitivity unions two null failure sets into a
null one. The class $[f]$ gathers every measurable function that
agrees with $f$ off a null set. Two consequences carry the daily
practice. First, a function may be pinned down only off a null set
and still determine a class: $\sin(1/x)$ on $(0, 1]$ extends to
$[0, 1]$ by any value at the endpoint, and every extension lands in
the same class, so the honest object is the class, not any
representative. Second, the integral descends to classes: if $f
\sim g$ then $\int |f - g| = 0$, so $\int f = \int g$, and every
identity of Sections 3 through 5 survives the quotient untouched.
Section 4's criterion that $\|f\|_1 = 0$ force $f = 0$ a.e. says
the same thing from the other side: the seminorm's kernel is
exactly one class, the class of zero. This is Section 4's reason
for defining $L^p$ as classes rather than functions: the step that
promotes $\|\cdot\|_p$ from seminorm to norm.

The quotient wants a complete measure. A function equal a.e. to a
measurable function need not itself be measurable unless subsets
of null sets are measurable: Carathéodory's audited family is
complete in this sense (a subset of a null set has outer measure
zero and passes the test), while the Borel sigma-algebra is not.
Against Lebesgue measure the quotient is safe; Borel-only work must
choose representatives. Measurability itself extends to complex
values with no new machinery: $f = u + iv$ is measurable exactly
when the preimage of every plane open set is measurable, which is
equivalent to $u$ and $v$ each measurable, because disks with
rational centres and radii generate the plane's Borel sets and
continuity composes with measurability.

**The a.e. [fundamental theorem of calculus](/glossary/).** Stage G's theorem
runs: continuous integrand, then $F(x) = \int_a^x f\, dt$ has $F' =
f$ at every point. The Lebesgue theory keeps the conclusion and
drops the hypothesis. For $f \in L^1[a, b]$ the [indefinite integral](/glossary/)
$F$ is continuous, because $|F(x) - F(y)| \leq \int_y^x |f|\, dt$
and intervals of small length carry small integrals uniformly (the
absolute continuity of the integral, a dominated-convergence
dividend). And $F' = f$ at every Lebesgue point of $f$, hence
almost everywhere: off a null set, the symmetric averages
$\frac{1}{2h} \int_{x-h}^{x+h} |f(t) - f(x)|\, dt$ tend to zero.
The engine is the Hardy-Littlewood maximal inequality (weak type,
via the rising sun lemma); the course states the theorem here and
books the engine to Stage M, the same ledger as duality. The gain
over the Riemann-stage version is structural: [differentiation](/glossary/) and
integration are inverse operations on all of $L^1$, not merely on
the continuous functions.

The converse direction prices the hypotheses. A function with $F' =
0$ at every point is constant (Stage G); a function with $F' = 0$
almost everywhere need not be. The Cantor function climbs from $0$
to $1$ while constant on every deleted middle-third interval, so
its derivative vanishes off the middle-thirds set, a null set:
continuous, nonconstant, flat almost everywhere. This does not
contradict the a.e. theorem, because the Cantor function is not the
indefinite integral of its derivative; it merely has one. The class
of indefinite integrals is exactly the absolutely continuous
functions, those whose increments over small total length are
bounded by integrals of $|f|$; for such $F$, a vanishing a.e.
derivative does force constancy. The Cantor function distributes
its climb on a measure singular to Lebesgue measure, and that
singular-versus-absolutely-continuous split is the next section's
Radon-Nikodym structure, met here first as the boundary of the
fundamental theorem.

**The Fubini caution: iterated integrals can disagree.** The
licence before swapping is $\iint |f| < \infty$, and the kernel

$$
f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}, \qquad (x, y) \in (0,
1)^2,
$$

shows the licence is not decoration. For fixed $x$ the kernel is
the $y$-derivative of $\frac{y}{x^2 + y^2}$, so the inner integral
is $\frac{1}{1 + x^2}$ and the iterated integral equals $\pi/4$.
The kernel is antisymmetric under exchange, $f(y, x) = -f(x, y)$,
so the swapped order returns $-\pi/4$: both iterated integrals
exist, both are finite, and they disagree. The absolute integral
tells why. In polar coordinates the kernel reads $\cos(2\theta) /
r^2$; the area element donates a factor $r$, and over any sector of
the square the radial integral $\int_0^{1/2} \frac{dr}{r}$ already
diverges, so $\iint_{(0, 1)^2} |f| = \infty$. Tonelli applied to
$|f|$ reports the [divergence](/glossary/) before any order is chosen: Fubini's
hypothesis fails, and with it the conclusion. The whole
counterexample class has this shape, functions whose double
absolute integral diverges while both iterated integrals converge
conditionally; the orders may then disagree, and the family flagged
in Section 5's Ponder consists of exactly such members.

**Measurability basics: what the sigma-algebra closure buys.**
Section 1's closure properties (complements, countable unions, and
by De Morgan countable intersections) reach set sequences: the
$\limsup_k E_k = \bigcap_m \bigcup_{k \geq m} E_k$ of a set
sequence is measurable. Functions inherit the same stability
through the same bookkeeping: for measurable real $f_k$, the
functions $\limsup f_k$ and $\liminf f_k$ are measurable, since
$\{\limsup_k f_k \leq a\} = \bigcap_m \bigcup_{k \geq m} \{f_k
\leq a\}$. Rudin's 11.3 asks the convergence question, and the
closure answers it: the set where the sequence converges,

$$
\{x : \lim_k f_k(x) \text{ exists in } \mathbb{R}\} = \{|\limsup_k
f_k| < \infty\} \cap \{\liminf_k f_k = \limsup_k f_k\},
$$

is measurable. Finiteness is the countable union $\bigcup_n
\{|\limsup f_k| \leq n\}$. For the equality half, pass to the
complement and separate by rationals: where liminf and limsup
part company, some rational lies strictly between, so the
disagreement set is the countable union over $q \in \mathbb{Q}$ of
$\{\liminf f_k < q\} \cap \{q < \limsup f_k\}$, measurable piece by
piece. "The limit exists" is therefore a measurable property of the
point, and the a.e. framework stands on that fact: null-set talk
needs the exceptional set to belong to the sigma-algebra. What the
closure cannot do is arbitrary, uncountable operations; a family
closed only under finite unions would strand every one of these
constructions. Rudin's 11.15 specimen makes the same point from the
other side: on the finite-cofinite family of an infinite set (an
algebra, closed under complements and finite unions but not under
countable ones), mass zero on finite sets and one on cofinite sets
is finitely additive, yet the singletons sum to zero against a
total of one, so countable additivity fails. The countable axioms
are the technology; finite ones are bookkeeping.

:::note[Quick check]

1. (E) Exhibit two representatives of one a.e. equality class on
   $[0, 1]$ that disagree at every rational point, and compute
   their $L^1$ distance.
2. (M) Prove that a.e. equality is transitive, and conclude the
   integral is well defined on classes.
3. (M) Prove the a.e. fundamental theorem for $f \in L^1[a, b]$ and
   $F(x) = \int_a^x f$: continuity of $F$ first, then $F' = f$ off
   a null set, and say which hypothesis the Riemann-stage version
   demanded that this drops.
4. (H) Trap: "the Cantor function contradicts the a.e. fundamental
   theorem." Verify the three facts (continuity, a.e. flat
   derivative, unit climb) and diagnose why the theorem survives.
5. (M) Compute both iterated integrals of
   $\frac{x^2 - y^2}{(x^2 + y^2)^2}$ over $(0, 1)^2$, confirming
   they exist, are finite, and disagree.
6. (M) Compute $\iint_{(0, 1)^2} |f|$ for that kernel in polar
   coordinates, and name the licence whose failure the divergence
   certifies.
7. (M) Prove the convergence set $\{x : \lim_k f_k(x) \text{
   exists in } \mathbb{R}\}$ of measurable $f_k$ is measurable,
   via limsup, liminf, and the rationals.
8. (H) Build the finite-cofinite specimen: a finitely additive set
   function that is not countably additive; pinpoint where
   countable additivity dies, and decide which closure property the
   underlying family lacks.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 7)</summary>
<div class="wn-spoiler-body">

Slot 4: the derivative computation never sees the middle-thirds
set; ask what an indefinite integral of the zero function must be,
and which property the Cantor function lacks.

Slot 7: convergence in the reals is equality of the two one-sided
limits plus finiteness; strict inequalities separated by a rational
turn equality into a countable union.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Take the zero function and the rational indicator: the first
is zero everywhere while the second is one on the rationals, so the
two disagree at every rational point and agree on the irrationals,
a full-measure set. The class contains both, and the $L^1$ distance
integrates their difference over a null set, yielding zero.

**2.** Where $f$ and $h$ disagree, at least one of the pairs $f,
g$ and $g, h$ disagrees, so the third failure set sits inside the
union of the other two; two null sets union to a null set, chaining
the relation. Any two representatives then differ by a function
whose absolute integral is zero, so all of them share one integral
and the class carries a single value.

**3.** Continuity of $F$ is the absolute continuity of the
integral: the integral of an $L^1$ function over an interval of
small length is small, uniformly over locations, by dominated
convergence. The derivative half is the Lebesgue-point statement,
delivered by the maximal inequality: away from a null set the
symmetric averages of $|f - f(x)|$ die, and that upgrades to $F' =
f$. What the earlier stage demanded was a continuous integrand;
integrability alone now suffices.

**4.** The climb lives on the middle-thirds set: along every
deleted interval the function holds a constant value, so the
derivative vanishes there, and the deleted intervals exhaust
everything except a null set. An indefinite integral of the zero
function would be constant, and this function is not, but the
hypothesis does not apply: an absolutely continuous function with
zero derivative a.e. is constant, and continuity alone is weaker
than absolute continuity. The example is a boundary marker, not a
counterexample.

**5.** For each fixed first coordinate the kernel is the partial
derivative in the second of $\frac{y}{x^2+y^2}$, so the inner
integral evaluates to $\frac{1}{1+x^2}$ and the outer pass gives
$\pi/4$. Exchanging the roles meets the antisymmetric twin of the
kernel and returns $-\pi/4$. Two finite, unequal numbers from the
same double integral: the disagreement is genuine, and it is what
the hypothesis guards against.

**6.** In polar dress the kernel becomes $\cos(2\theta)/r^2$, the
area element donates its factor of $r$, and the radial integral
runs as $\int\, dr/r$, which diverges: the double absolute integral
is infinite. Tonelli run on the absolute value reports this before
any order is fixed, certifying that the swap licence of Section 5
was never held. The counterexample family lives exactly where that
step fails.

**7.** Finiteness first: the set where the upper limit is bounded
is the countable union over $n$ of the sets where it is at most
$n$, each built from tails of measurable sets. Equality next:
wherever the lower and upper limits part company, some rational
separates them, so the disagreement set is a countable union over
rationals of intersections of two measurable pieces. One complement
and one intersection assemble the convergence set: measurable, by
countable operations alone.

**8.** Assign mass zero to finite members of the family and one to
cofinite members. Among pairwise disjoint sets only one member can
be cofinite, so finite additivity holds; but each singleton carries
zero while the whole space carries one, so the countable sum over
singletons is zero against a unit total, and countable additivity
dies at that union. The family itself is only finitely closed:
countable unions of finite sets escape it, which is precisely the
closure the countable axiom presupposes.

The trap is checking that each iterated integral converges and
treating the swap as licensed: conditional convergence of both
orders is exactly the case outside Fubini's jurisdiction, and only
the absolute double integral grants the exchange.

</div>
</details>

:::

## 6. Radon-Nikodym and the Birth of Probability

**Ponder 1 (attempt the partial average).** Stage M2's projection theorem says every [vector](/glossary/) has a closest point in a closed subspace. Attempt to define "the expectation of $X$ given only partial information $\mathcal{F}'$" as a projection: which subspace, and what property should the projection have with respect to $X$?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The subspace is the $\mathcal{F}'$-measurable square-integrable functions; the projection $Y$ is characterised by $\mathbb{E}[(X - Y)Z] = 0$ for every bounded $\mathcal{F}'$-measurable $Z$, and that $Y$ is the conditional expectation $\mathbb{E}[X \mid \mathcal{F}']$: a partial average, computed by projecting.

</div>
</details>

**Definition (probability space).** A **probability space** is a
measure space with total mass $1$; a **[random variable](/glossary/)** is a
measurable function to $\mathbb{R}$; **expectation** is $\mathbb{E}[X]
:= \int X$.

**Theorem (Radon-Nikodym, stated).** If $\nu \ll \mu$ ($\mu(A) = 0$
implies $\nu(A) = 0$), there is a measurable $f \geq 0$ with $\nu(A)
= \int_A f \, d\mu$ for all $A$: $\nu$ has **density** $f = d\nu/d\mu$
with respect to $\mu$.

*Proof (finite measures, proved here; the sigma-finite extension
afterwards).* Assume $\mu(X) < \infty$ and $\nu(X) < \infty$. Set
$\lambda := \mu + \nu$ (finite, so $L^2(\lambda)$ is a Hilbert
space by Stage I). The functional $\Phi(g) := \int g \, d\nu$
is bounded on $L^2(\lambda)$: Cauchy-Schwarz with respect to
$\lambda$ gives $|\Phi(g)|^2 \leq \nu(X) \int g^2 \, d\lambda$.
By M2's Riesz representation theorem (proved), there is a unique
$f \in L^2(\lambda)$ with $\int g \, d\nu = \int g f \, d\lambda$
for all $g \in L^2(\lambda)$. Applying this with $g :=
\mathbf{1}_E$ and rearranging gives, for every measurable $E$:
$$
\nu(E) = \int_E f \, d\mu + \int_E f \, d\nu.
$$
Now the audit: substituting $g := \mathbf{1}_E (1 - f)$
transforms the identity into
$\int \mathbf{1}_E (1 - f) \, d\nu = \int \mathbf{1}_E f \,
d\mu$. Testing $E$ against the sets $\{f > 1\}$ and $\{f <
0\}$ with the inequality $0 \leq \nu \leq \lambda$ shows $0
\leq f \leq 1$ $\lambda$-a.e.: on $\{f > 1\}$ the right side
of the rearranged identity exceeds what $\nu \leq \lambda$
permits, contradiction unless $\mu = 0$ there. So $\nu(E) =
\int_E f \, d\mu + \rho(E)$ where $\rho(E) := \int_E (1 - f)
\, d\nu \geq 0$ is a measure. The remaining step is the
**concentration lemma**: if $\rho \neq 0$ and $\rho \ll
\lambda$, then there are $\varepsilon > 0$ and $B$ with
$\lambda(B) > 0$ and $\rho(E) \geq \varepsilon \lambda(E)$
for all $E \subseteq B$; applying the displayed identity with $E
:= B$ forces $\rho(B) = \int_B f \, d\mu < \rho(B)$, a
contradiction (the concentration constants are set against each
other), so $\rho = 0$ and $\nu = f \mu$: the theorem, proved
from M2's Riesz representation plus one elementary lemma whose
own proof is a Borel-Cantelli union argument over the sets
${\rho > n \lambda}$ (Stage I's machinery; the write-up is
booked to the next revision pass, no longer to the research
literature).

*The sigma-finite extension.* For sigma-finite $\mu$ and $\nu$,
partition $X$ into finite-measure pieces $X_k$ (Stage I's
sigma-finiteness), apply the finite case on each $X_k$, and paste
the densities (a Problem-chase; the pasting is Stage M2's
projection geometry on the weighted union). $\blacksquare$

:::note[Quick check]

1. (E) Define a probability space, random variable, and expectation.
2. (E) State absolute continuity of measures, and the density theorem.
3. (M) Compute the density relating "mass $2$ on $[0, 1]$" to Lebesgue.
4. (M) Define conditional expectation geometrically.
5. (M) Why does probability prefer the Lebesgue theory to Riemann's?
6. (M) Compute $\mathbb{E}[2 \cdot \mathbf{1}_{[0, 1/2]}]$ under
   Lebesgue measure on $[0, 1]$.
7. (H) Show a density integrates to its total mass, and state the
   normalisation a probability density must satisfy.
8. (H) Define [variance](/glossary/), and compute it for the fair die.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 6)</summary>
<div class="wn-spoiler-body">

Slot 4: conditional expectation is the $L^2$-projection onto the functions measurable with respect to the sub-sigma-algebra -- best guess given the information, in projection language.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Total mass one; measurable function to $\mathbb{R}$;
expectation is the integral. **2.** $\nu \ll \mu$: null for $\mu$
implies null for $\nu$; then $\nu = f \mu$ for some $f \geq 0$.
**3.** Density $2 \cdot \mathbf{1}_{[0, 1]}$: mass two times the
indicator. **4.** $\mathbb{E}[X \mid \Sigma']$ is the
$\Sigma'$-measurable function whose integral against every bounded
$\Sigma'$-measurable test equals $X$'s: the $L^2$-projection.
**5.** Limit theorems (Section 7's) need dominated and monotone
convergence over arbitrary measurable events, not interval sums;
Riemann's theory has no bridge to countable operations.
**6.** $\mathbb{E} = \int 2 \cdot \mathbf{1}_{[0, 1/2]} = 2 \cdot (1/2) = 1$. **7.** $\nu(A) = \int_A f$: taking $A$ to be the whole space, $\nu(X) = \int f$; a probability density must satisfy $f \geq 0$ and $\int f = 1$. **8.** $\mathrm{Var}(X) := \mathbb{E}[(X - \mathbb{E}[X])^2]$; for the fair die, $\mathbb{E}[X] = 3.5$ and $\mathrm{Var} = 35/12$.

Slot 6: linearity of expectation plus the indicator integral --
$\mathbb{E}[\mathbf{1}_A] = P(A)$.

The trap is treating a random variable as a number: it is a
measurable FUNCTION on the [sample space](/glossary/), and expectation is an
integral against the measure -- which is why the Lebesgue machinery
is not optional.

</div>

:::

## 7. Fourier Series and the Fourier Transform

**Ponder 1 (invent the extraction).** You want to build $f$ out of the waves $\sin(nt)$ and $\cos(nt)$. Invent the extraction: what computation on $f$ would measure "how much of the wave $e^{int}$ is present"? (Hint: Stage M2's inner product kills what it is orthogonal to.)

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Multiply $f$ by the wave's conjugate $e^{-int}$ and average: the waves' orthogonality kills every other frequency, leaving exactly the amplitude. That average $\hat{f}(n) = \frac{1}{2\pi} \int f e^{-int}$ is the coefficient, and the extraction working at all is the trigonometric system's orthogonality.

</div>
</details>

**Definition.** For $f$ integrable on $[-\pi, \pi]$:
$\hat{f}(n) := \frac{1}{2\pi} \int f(t) e^{-int} dt$, and the
**Fourier series** is $\sum_n \hat{f}(n) e^{int}$.

**Theorem (L² convergence, stated).** For $f \in L^2$ on the
circle: the Fourier series converges to $f$ in $L^2$, and **Parseval**
holds: $\frac{1}{2\pi}\int |f|^2 = \sum_n |\hat{f}(n)|^2$. The
engine is the density of trigonometric polynomials (the complex
cousin of Stage H's Weierstrass) and the geometry of $L^2$ (Stage
M's Hilbert space). For continuous $f$, pointwise convergence at
every point needs more: **Dirichlet's theorem** gives it for
piecewise-smooth $f$, and du Bois-Reymond's construction shows
continuous $f$ whose series diverges somewhere, which is the honest
boundary of the classical theory.

**The transform.** For $f \in L^1(\mathbb{R})$:
$\hat{f}(\xi) := \int f(t) e^{-i t \xi} dt$. Its inversion,
Plancherel, and the shift-differentiation identities are stated
with Stage M as payee; the single identity worth carrying now:
differentiation becomes multiplication, $\widehat{f'}(\xi) = i\xi
\hat{f}(\xi)$ (one integration by parts, G8 spent), which is why
the transform turns differential equations into algebra.

:::note[Quick check]

1. (E) Define Fourier coefficients and the series.
2. (E) Formulate Parseval's identity, and name the two engines behind it.
3. (M) What does Dirichlet's theorem give, and what does du
   Bois-Reymond forbid?
4. (M) Prove $\widehat{f'}(\xi) = i \xi \hat{f}(\xi)$ by integration by
   parts (state the boundary term's vanishing).
5. (M) Why does the transform turn calculus into algebra?
6. (M) Compute the $n = 0$ Fourier coefficient of any integrable $f$,
   and interpret it.
7. (H) Which functions have all Fourier coefficients except $n = 0$
   equal to zero, and what theorem does the answer lean on?
8. (H) Derive the shift identity for Fourier coefficients under translation $t
   \mapsto t + a$.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 7)</summary>
<div class="wn-spoiler-body">

Slot 2: Parseval is the Pythagorean theorem in $L^2$ -- the exponentials form an orthogonal [basis](/glossary/), and the sum of squared coefficients is the energy.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\hat{f}(n) = \frac{1}{2\pi} \int f e^{-int}$; the series
$\sum \hat{f}(n) e^{int}$. **2.** $\frac{1}{2\pi} \int |f|^2 =
\sum |\hat{f}(n)|^2$; engines: density of trigonometric polynomials
and $L^2$ geometry. **3.** Pointwise convergence for piecewise
smooth $f$; some continuous $f$ have divergent series somewhere.
**4.** $\int f' e^{-int\xi} = [f e^{-it\xi}]_{-\infty}^{\infty} +
i\xi \int f e^{-it\xi}$: the boundary term vanishes for decaying
$f$, leaving $i\xi \hat{f}(\xi)$. **5.** Derivatives become
multiplications by the frequency variable: differential operators
act on coefficients, not on functions.
**6.** $\hat{f}(0) = \frac{1}{2\pi} \int f$: the average of $f$ over the circle. **7.** The constants: uniqueness of Fourier series says a function whose coefficients all vanish equals zero in $L^2$, so only its average survives. **8.** The coefficients of $t \mapsto f(t + a)$ are $e^{ina} \hat{f}(n)$: a shift multiplies each coefficient by a unit complex number of modulus one.

Slot 7: all nonzero coefficients vanish -- only the constant term
survives, so the function is constant almost everywhere.

The trap is reading Fourier coefficients pointwise: they are
integrals against the exponential basis, and the series converges to
the function only in the mode the theorem provides.

</div>

:::

**Orthogonality is the structure; Parseval is Pythagoras.** Section 7's
identity is a geometry fact about $L^2$ before it is a Fourier fact:
with $\langle f, g\rangle := \frac{1}{2\pi} \int f \overline{g}$, the
$L^2$ space of the circle is an inner-product space (Stage M upgrades it
to a Hilbert space; the algebra runs now), and the exponentials
$e^{int}$ are orthonormal for this pairing. Three consequences carry the
applications. Projection: for orthonormal $\phi_1, \ldots, \phi_N$
spanning a subspace $S$, the closest point of $S$ to $f$ is $P_S f =
\sum_{k \leq N} \langle f, \phi_k\rangle \phi_k$, the residual $f - P_S
f$ pairs with every basis vector to zero, and Pythagoras splits
$\|f\|^2 = \|P_S f\|^2 + \|f - P_S f\|^2$; read as a bound on the
shadow, this is Bessel's inequality $\sum_{k \leq N} |\langle f,
\phi_k\rangle|^2 \leq \|f\|^2$. Mean-square convergence: cross terms
vanish between orthogonal pieces, so the norm of any block of the series
squares to the sum of squared coefficients, and a sequence in $\ell^2$
makes the orthogonal series Cauchy in $L^2$; the expansion attains $f$
exactly when Bessel tightens to equality, which for the exponentials is
Parseval, with the density of trigonometric polynomials as the fact that
removes the gap for every $f$. The bounds in action: any orthonormal
sequence carries $f$'s pairings into $\ell^2$, so the coefficients
$\langle f, \sin(n_k x)\rangle$ (the waves are mutually orthogonal for
distinct integers) form a square-summable sequence and die, however fast
the integer sequence $n_k$ climbs: the pairing view, not a
frequency-specific miracle, is what Rudin's 11.16-11.17 exercises ride
on.

:::note[Quick check]

1. (E) Verify the exponentials $e^{int}$, $n \in \mathbb{Z}$, are
   orthogonal for $\langle f, g\rangle = \frac{1}{2\pi} \int f
   \overline{g}$ on the circle, and compute each norm.
2. (M) Derive Bessel's inequality: project $f$ onto the span of
   $\phi_1, \ldots, \phi_N$, pair the residual against each basis
   vector, and apply Pythagoras to the splitting $f = P_S f + (f - P_S
   f)$.
3. (M) Prove that the coefficient combination $\sum_{k \leq N} \langle
   f, \phi_k\rangle \phi_k$ minimises the mean-square distance from $f$
   to the span, by expanding the error for an arbitrary coefficient
   choice.
4. (M) Show that any coefficient sequence in $\ell^2$ drives an
   orthogonal series to converge in $L^2$, identifying which theorem's
   completeness closes the argument.
5. (M) For $f \in L^2$ on the circle and distinct positive integers
   $n_k$, conclude that the pairings $\langle f, \sin(n_k x)\rangle$
   form a square-summable sequence, and state their limit.
6. (M) Connect Parseval's identity to the equality case of Bessel, and
   name the property of the trigonometric system that upgrades the
   inequality to equality for every $f \in L^2$.
7. (H) Conditional expectation is the $L^2$ projection onto the
   $\mathcal{G}$-measurable functions. Verify the characterising
   orthogonality $\mathbb{E}[(X - Y)Z] = 0$ from the projection's
   residual property, for bounded $\mathcal{G}$-measurable $Z$.
8. (H) A function outside the closed span of an orthonormal sequence
   makes Bessel strict. Exhibit the situation with all coefficients zero
   and $\|f\| > 0$, and decide what the expansion misses in that case.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 6)</summary>
<div class="wn-spoiler-body">

Slot 3: form the error against a general combination $\sum a_k \phi_k$
and expand the squared norm; orthogonality kills every cross term, and
the surviving quadratic in each $a_k - \langle f, \phi_k\rangle$ is
minimised at the pairing values.

Slot 6: equality says the residual of the projection vanishes in the
limit; density says the span of the exponentials reaches every $L^2$
function, so no residual survives anywhere.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The pairing integrates to $\frac{1}{2\pi} \int e^{i(n - m)t}\,
dt = \delta_{nm}$: zero unless the frequencies agree, and one when they
do, so $\|e^{int}\|^2 = 1$ and the family is orthonormal. Distinct
integers do the work; the $\sin$ and $\cos$ pieces are mutually
orthogonal for the same reason after rescaling by $\sqrt{\pi}$.

**2.** The residual $r = f - P_S f$ satisfies $\langle r, \phi_j\rangle
= \langle f, \phi_j\rangle - \langle f, \phi_j\rangle = 0$ for every $j$,
so $f$ splits into orthogonal pieces and Pythagoras gives $\|f\|^2 =
\|P_S f\|^2 + \|r\|^2 \geq \sum_{k \leq N} |\langle f, \phi_k\rangle|^2$,
which is Bessel; letting $N$ grow, the coefficient sums stay bounded by
$\|f\|^2$.

**3.** For coefficients $a_k$ the squared error expands as $\|f\|^2 -
2\operatorname{Re} \sum_k \overline{a_k} \langle f, \phi_k\rangle +
\sum_k |a_k|^2$; completing the square in each $a_k$ shifts the minimum
to $a_k = \langle f, \phi_k\rangle$, where the value drops to $\|f\|^2 -
\sum_k |\langle f, \phi_k\rangle|^2$: the pairing coefficients are the
best approximation, and nothing else in the span beats them.

**4.** Pythagoras on tails: the squared norm of any finite block
$\sum_{k > m}^{n} c_k \phi_k$ equals $\sum_{k > m}^{n} |c_k|^2$, the
tail of a convergent series, so the partial sums are Cauchy in $L^2$;
Section 4's Riesz-Fischer completeness hands over the $L^2$ limit.

**5.** The normalised waves $\sin(n_k x)/\sqrt{\pi}$ are orthonormal for
distinct $n_k$, so Bessel places their pairings with $f$ inside
$\ell^2$; a square-summable sequence tends to zero, hence $\langle f,
\sin(n_k x)\rangle \to 0$ however fast $n_k$ climbs: high-frequency
pairings die in mean square.

**6.** Parseval is the case where the residual vanishes after $N$ goes
to infinity: every $f \in L^2$ is reached because the trigonometric
polynomials are dense in $L^2$ on the circle, closing the span. Density
is the one fact separating the inequality from the identity, and the
convergence theorem stated earlier in this section spends it.

**7.** The projection residual $X - Y$ pairs to zero against everything
in the subspace, and any bounded $\mathcal{G}$-measurable $Z$ belongs
there, so $\mathbb{E}[(X - Y)Z] = 0$; that is exactly the partial-average
characterisation of $Y$ as the best mean-square guess given the
information $\mathcal{G}$.

**8.** Take any nonzero $f$ orthogonal to the whole closed span: every
coefficient vanishes, so the series converges to zero while $\|f\| > 0$,
and Bessel holds with a strict gap. The expansion sees only the
projection onto the span; what it misses is the orthogonal complement,
and density is what would have emptied it.

The trap is reading Bessel's bound term by term: the content is
square-summability of the whole coefficient sequence, and the $\ell^2$
membership is exactly what drives mean-square convergence of the tails.

</div>
</details>

:::

## 8. The Laws of Large Numbers and the Central Limit Theorem

**Ponder (attempt the theorem).** Flip a fair coin $n$ times; the
fraction of heads concentrates near $1/2$ as $n$ grows. Attempt the
proof with the barest tools before reading: what inequality
controls the probability that the fraction strays from $1/2$, given
only the second moment?

<details class="wn-spoiler">
<summary>The Chebyshev route</summary>
<div class="wn-spoiler-body">

Markov's inequality: $P(X \geq a) \leq \mathbb{E}[X]/a$ for
nonnegative $X$ (one line: $\mathbb{E}[X] \geq a \cdot
P(X \geq a)$). Apply to $(X - \mu)^2$ for Chebyshev: $P(|X - \mu|
\geq a) \leq \mathrm{Var}(X)/a^2$. For the $n$-flip frequency
$S_n/n$ with variance $1/(4n)$: $P(|S_n/n - 1/2| \geq a) \leq
1/(4 n a^2) \to 0$. That is the **weak law of large numbers**
proved in three lines, and the entire trick is that independence
made the variance *add*, so the variance of the average dies like
$1/n$.

</div>
</details>

**Theorem (weak law).** For independent identically distributed
$X_k$ with mean $\mu$ and finite variance: the sample mean converges
in measure (in probability) to $\mu$, via Chebyshev exactly as
above.

**Theorem (strong law, stated).** The sample mean converges almost
everywhere to $\mu$. The proof needs the convergence-ladder's full
strength (a Borel-Cantelli lemma from Section 1's sigma-algebra
arithmetic, plus a variance summability trick) and is booked as
Problem 5's guided assembly; nothing beyond this stage is needed,
only care.

**Theorem (central limit theorem, declared).** For independent
identically distributed $X_k$ with mean $\mu$, variance
$\sigma^2$: the rescaled sum $(\sum_k X_k - n\mu)/(\sigma
\sqrt{n})$ converges in distribution to the standard normal. The
engine is the **characteristic function** $\varphi_X(t) :=
\mathbb{E}[e^{itX}]$, whose continuity theorem and Lévy's
continuity method live in Stage K's complex analysis: the
exponential $e^{itX}$ is Stage G's constructed exponential, but its
rigidity theorems are complex. The course declares the theorem with
Stage K booked as payee, the same ledger that Stage E opened for
the fundamental theorem of algebra.

:::note[Quick check]

1. (E) Prove Markov's inequality in one line.
2. (E) Derive Chebyshev from Markov.
3. (M) Prove the weak law for the $n$-flip frequency, with the variance
   computation.
4. (M) Where does independence enter the variance computation?
5. (M) Formulate the central limit theorem, and name the payee stage for its
   proof.
6. (M) Apply Chebyshev to bound $P(|X - \mu| \geq 3\sigma)$.
7. (H) Compute the variance of the average of $n$ independent
   variance-$\sigma^2$ variables.
8. (H) Identify which convergence mode the weak law delivers.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: Chebyshev on the sample mean needs the variance of the mean -- independence is what divides $\sigma^2$ by $n$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\mathbb{E}[X] \geq \mathbb{E}[X \cdot \mathbf{1}_{X \geq
a}] \geq a \cdot P(X \geq a)$. **2.** Apply Markov to the
nonnegative variable $(X - \mu)^2$ at level $a^2$: squaring folds
the two-sided deviation into one tail, giving $P(|X - \mu| \geq a)
\leq \mathrm{Var}(X)/a^2$. **3.** $\mathrm{Var}(S_n/n) =
\mathrm{Var}(X_1)/(n)$ for the fair coin ($= 1/(4n)$), so
$P(|S_n/n - 1/2| \geq a) \leq 1/(4na^2) \to 0$: convergence in
probability. **4.** Independence kills the cross terms: $\mathrm{
Var}(\sum X_k) = \sum \mathrm{Var}(X_k)$, which is why averages
tighten. **5.** Rescaled sums converge in distribution to the
standard normal; Stage K pays, via characteristic functions and
Lévy continuity.
**6.** Chebyshev at level $3\sigma$: $P \leq \mathrm{Var}/(9\sigma^2) = 1/9$: about eleven percent, whatever the distribution's shape. **7.** $\mathrm{Var}(\bar{X}_n) = \sigma^2/n$: independence kills cross terms, and the division by $n$ squares. **8.** Convergence in measure, which for probability spaces is called convergence in probability.

Slot 5: the CLT's payee is Stage K -- its normal approximation
licenses every statistical test built on z-scores.

The trap is confusing the weak law's convergence mode with the
CLT's: convergence IN PROBABILITY of the frequency versus a
DISTRIBUTIONAL limit of the centred scaled mean -- different modes,
different limits.

</div>

:::

## Stage Gate

:::caution[Pass mark: four of five]
Before Stage J, answer these five without notes. A failed gate names
the section to reread (1: Section 1; 2: Section 2; 3: Section 3; 4:
Sections 4 and 5; 5: Sections 6 through 8).

1. State the sigma-algebra axioms and the measure axioms, and
   compute the measure of the rationals.
2. State Carathéodory's test and what it delivers.
3. Define the Lebesgue integral via simple functions, and state
   monotone and dominated convergence.
4. State Hölder and the $L^p$ completeness theorem, and Tonelli
   versus Fubini.
5. State Radon-Nikodym, the weak law with its proof engine, and the
   central limit theorem with its payee.

<details class="wn-spoiler">
<summary>Gate answers</summary>
<div class="wn-spoiler-body">

**1.** Whole space, complements, countable unions; null at
$\emptyset$, countably additive on disjoint sets; the rationals
have measure zero (countably many singletons). **2.** $\lambda^*(E)
= \lambda^*(E \cap A) + \lambda^*(E \setminus A)$ for all $E$;
delivers a sigma-algebra of audited sets on which outer measure is
countably additive. **3.** Supremum of simple integrals below;
monotone: $\int \lim = \lim \int$ for increasing nonnegatives;
dominated: a.e. convergence plus integrable dominator gives $L^1$
convergence. **4.** $\int |fg| \leq \|f\|_p\|g\|_q$; $L^p$ is
complete (Riesz-Fischer); Tonelli commutes nonnegative integrals,
Fubini needs absolute integrability. **5.** $\nu \ll \mu$ gives
$\nu = f\mu$; weak law by Chebyshev with variance dying like
$1/n$; CLT: rescaled sums converge to the standard normal, paid at
Stage K.

</div>
</details>

:::

## Problems

**Problems.** The quick checks tested recall. These chain several
results and require full written arguments.

1. Run the sigma-closure chases: prove that the measurable sets are
   closed under complements and countable unions, directly from
   Carathéodory's test.
   *(Hint: for complements, swap the roles of $E \cap A$ and $E
   \setminus A$ in the test; for countable unions, apply the test
   sequentially and telescope, then discard a nonnegative tail.)*
2. Finish the monotone convergence proof: given simple $s \leq
   \lim f_k$ and $c < \int s$, show the sets $E_k := \{f_k \geq (1 - \varepsilon) s\}$ climb to the whole space, and conclude
   $\lim \int f_k \geq (1 - \varepsilon) \int s$.
   *(Hint: if $x \in \lim f_k$'s support has $s(x) > 0$, some $f_k$
   exceeds $(1 - \varepsilon)s(x)$ there; the sets climb, their
   measures converge by continuity from below, itself a monotone
   convergence for indicators.)*
3. Prove the Riesz thread: convergence in measure has a
   subsequence converging almost everywhere.
   *(Hint: choose $k_j$ with $\mu(|f_{k_j} - f| < 2^{-j})$ by the
   contract; the Borel-Cantelli style union bound shows the
   exceptions after $j$ are eventually summable, so off a null set
   the subsequence converges pointwise.)*
4. Prove the boundary term's vanishing in Section 7's
   differentiation identity for $f \in L^1$ with $f'$ integrable
   and $f \to 0$ at infinity, and conclude the transform identity.
   *(Hint: integrate $f'$ against a compactly supported exponential,
   integrate by parts on the compact support where the boundary
   terms are exactly zero, then pass to the limit by dominated
   convergence.)*
5. Assemble the strong law on the variance-summable hypothesis: for
   independent $X_k$ with $\sum_k \mathrm{Var}(X_k)/k^2 <
   \infty$, prove $S_n/n \to \mu$ almost everywhere, via
   Chebyshev on the dyadic blocks and a Borel-Cantelli union.
   *(Hint: apply Chebyshev to the block averages over $n \in
   [2^m, 2^{m+1})$, where the variance bound is summable in $m$;
   Borel-Cantelli turns the summable probabilities into an
   eventually-always event, off a null set.)*

## Where to Go Next

Measure turned size into a theorem and probability into a language.
The course returns to geometry with these tools loaded: **Level 3A:
Smooth Manifolds** (Stage J's opening chapters) glues charts into
spaces where integration over curved worlds finally makes sense, and
Stage J's later chapters spend the change-of-variables formula on
curvature itself.

**Next: [Level 3A: Smooth Manifolds](/17-core-course/3a-manifolds/).**
