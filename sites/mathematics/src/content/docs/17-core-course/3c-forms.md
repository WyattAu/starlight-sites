---
date: 2026-11-07T00:00:00+00:00
title: "Level 3C: Differential Forms – The Exterior Derivative"
description: "Differential forms built from the determinant formula: the basis dx^I, the wedge product with associativity definitional, the exterior derivative with d^2 = 0 proved, the graded Leibniz rule, pullback-commutation, the coordinate-independence of d on manifolds, and the winding form, Poincaré lemma, and periods as the first pay-off."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Level 3C: Differential Forms", "url": "https://mathematics.wyattau.com/17-core-course/3c-forms"}]
}
</script>

**The Defect.** In multivariable calculus, the objects that integrate are
somehow "infinitesimal products of differentials": $dx$, $dx\,dy$, and the
cross product of normals. The rules for manipulating them are memorized as
formal moves, with no account of what the symbols denote. Differential forms
give the symbols referents: a $k$-form is a machine that eats $k$ vectors and
returns a signed $k$-dimensional volume, and every formal rule becomes a
theorem. This page builds the algebra; the next integrates it and proves
Stokes.

**The One-Line Reveal.** A differential form is a [determinant](/glossary/) evaluator: $dx^I$
applied to $k$ vectors returns the determinant of their $I$-coordinates, and
everything (wedge products, the exterior [derivative](/glossary/), $d^2 = 0$, coordinate
independence) follows from properties of determinants.

**Scope.** From [Level 1B](/17-core-course/1b-linear-algebra/): determinants
as alternating forms (Section 4), exterior powers and their dimension
(Theorem 5.4), the dual [basis](/glossary/) (Section 2). From [Level
3A](/17-core-course/3a-manifolds/): smooth manifolds, charts, smooth maps,
the algebra of derivatives. From [Level
3B](/17-core-course/3b-tangent-space/): the [chain rule](/glossary/) in chart form.
One input is declared: **Clairaut's theorem** (if the second partial
derivatives of a smooth [function](/glossary/) are continuous, they are equal; proved in
the [Real Analysis track](/3-real-analysis/)). It is used in exactly two
places, both flagged. Everything else is proved.

**History.** Exterior algebra is Hermann Grassmann's 1844 *Ausdehnungslehre* again: the wedge product, the alternating rule, and the coordinate-free determinant are all there, written for an audience of zero. Elie Cartan brought the exterior derivative to analysis in 1899, making the calculus of forms the language of modern differential geometry and of physics' gauge theories.

## 1. Alternating Forms on Euclidean Space

**Definition.** An **alternating $k$-form** at a point $a \in \mathbb{R}^n$
is an alternating $k$-linear map $\omega: (\mathbb{R}^n)^k \to \mathbb{R}$
(1B, Section 4): linear in each argument, zero when two arguments coincide.
For $k = 0$ this is a scalar. A **$k$-form field** on an open set $U \subseteq
\mathbb{R}^n$ is an assignment $a \mapsto \omega(a)$ of an alternating
$k$-form at each $a$, smooth in $a$ in the sense made precise below.

**Definition (the basis forms).** For an index [sequence](/glossary/) $I = (i_1, \dots,
i_k)$ with entries in $\{1, \dots, n\}$, define the alternating $k$-form
$dx^I$ by the determinant formula (1B, Section 4):

$$
dx^I(v_1, \dots, v_k) = \det\big(x^{i_p}(v_q)\big)_{p, q = 1}^{k},
$$

the determinant of the [matrix](/glossary/) whose $(p, q)$ entry is the $i_p$-th
coordinate of $v_q$. The entries $x^i$ are the coordinate functionals, the
dual basis of the standard basis (1B, Theorem 2.1). Since matrices with two
equal rows have determinant zero and transposing rows negates the
determinant, each $dx^I$ is alternating. Write $dx^i := dx^{(i)}$, so
$dx^i(v) = v_i$.

**Lemma 1.1 (insertion rules).** For an index sequence $I$ of length $k$ and
an index $j$: if $j$ occurs in $I$, then $dx^j \wedge dx^I = 0$, where the
wedge is defined below; if $j$ does not occur in $I$, then

$$
dx^j \wedge dx^I = \operatorname{sgn}(\sigma_I^j)\; dx^{I \oplus j},
$$

where $I \oplus j$ is the increasing rearrangement of the sequence $(j,
i_1, \dots, i_k)$ and $\operatorname{sgn}(\sigma_I^j)$ is the sign of the
[permutation](/glossary/) that performs that rearrangement (Proposition 4.3 of 1B makes
the sign well defined).

**Proof.** The wedge is defined first on the basis symbols: for sequences $I$
of length $k$ and $J$ of length $l$,

$$
(dx^I \wedge dx^J)(v_1, \dots, v_{k+l}) := \det\big(x^{(I \concat
J)_p}(v_q)\big)_{p, q = 1}^{k + l},
$$

the same determinant formula applied to the concatenated index sequence $I
\concat J$. (Repeated indices make some two rows of the matrix equal, so
the determinant vanishes: the first half of Lemma 1.1 with $j \in I$ is
exactly this.) For the sign computation with $j \notin I$: both
$\operatorname{sgn}(\sigma_I^j)\, dx^{I \oplus j}$ and $dx^j \wedge dx^I$
are alternating $(k{+}1)$-forms, and Proposition 4.6 of 1B (determination
of alternating forms by their values on increasing tuples) says it suffices
to compare their values on the standard basis vectors. For an increasing
$(k{+}1)$-tuple $K$, the matrix $\big(x^{(j \concat I)_p}(e_{K_q})\big)$ is
a permutation matrix (its rows select distinct standard coordinates), and
its determinant is the sign of the row-permutation carrying $(j \concat I)$
to the increasing order, which is exactly
$\operatorname{sgn}(\sigma_I^j)$ when $K = I \oplus j$, and the matrix has a
zero row otherwise. Both sides of the claimed identity therefore agree on
every increasing tuple of standard basis vectors, and values on increasing
tuples determine an alternating form (Proposition 1.2 below), so the forms
are equal. $\blacksquare$

**Proposition 1.2 (coordinate basis).** Every alternating $k$-form $\omega$
at a point of $\mathbb{R}^n$ has a unique expression

$$
\omega = \sum_{I \text{ inc.}} \omega(e_I)\, dx^I,
$$

where $e_I = (e_{i_1}, \dots, e_{i_k})$ is the tuple of standard basis
vectors indexed by the increasing sequence $I$. Consequently the increasing
$dx^I$ form a basis of the space of alternating $k$-forms, and that space has
dimension $\binom{n}{k}$, matching 1B's exterior power dimension (Theorem
5.4).

**Proof.** *Evaluation.* For increasing $I$ and $J$:
$dx^J(e_I) = \det\big(\delta_{(J)_p, (I)_q}\big)$, which is $1$ if $J = I$
(the identity matrix) and $0$ otherwise (the index sets differing, some row
is zero).

*Spanning.* Expand each argument $v_q = \sum_i v_{i,q}\, e_i$ inside
$\omega(v_1, \dots, v_k)$ by multilinearity. Terms with a repeated basis
[vector](/glossary/) vanish by alternation. Terms with distinct indices sort into
increasing order by transpositions of arguments, each transposition
negating the value: $0 = \omega(\dots, v{+}w, \dots, v{+}w, \dots)$ expands
to $\omega(v, w) + \omega(w, v)$ (the argument of 1B's Lemma 4.4), so
swapping two arguments negates. The collected sign is $(-1)^m$ for the
sorting permutation, well defined by 1B's Proposition 4.3(i). Collecting
terms gives

$$
\omega(v_1, \dots, v_k) = \sum_{I \text{ inc.}} \omega(e_I)\,
dx^I(v_1, \dots, v_k).
$$

*Independence.* If $\sum_I a_I\, dx^I = 0$, evaluate at $e_J$: $a_J = 0$.
$\blacksquare$

**Definition (wedge of fields).** For each $k$ and $l$, the collections of
alternating $k$- and $l$-forms at a point are vector spaces (pointwise
operations), and by Proposition 1.2 every alternating $k$-form at a point
has a *unique* expression $\sum_I a_I\, dx^I$ over increasing $I$. For
fields $\omega = \sum_I a_I\,dx^I$ and $\eta = \sum_J b_J\,dx^J$ (finitely
supported coefficient functions), we define

$$
\omega \wedge \eta := \sum_{I, J} a_I\, b_J\; dx^I \wedge dx^J.
$$

Uniqueness of the basis expression makes the definition legitimate (the
same field cannot be expanded two ways and receive two wedges).

**Proposition 1.3 (the wedge is associative and graded commutative).** The
wedge of fields is bilinear; $(\omega \wedge \eta) \wedge \theta = \omega
\wedge (\eta \wedge \theta)$; and $\eta \wedge \omega = (-1)^{kl}\,
\omega \wedge \eta$ for a $k$-form $\omega$ and an $l$-form $\eta$. In
particular transposing $dx^I$ past $l$ factors of $dx^J$ contributes the
sign $(-1)^{kl}$.

**Proof.** Bilinearity is bilinearity of the coefficients in the definition.
*Associativity:* at the level of basis symbols, both $(dx^I \wedge dx^J)
\wedge dx^K$ and $dx^I \wedge (dx^J \wedge dx^K)$ are, by the definition,
the determinant formula applied to the single concatenated sequence $I
\concat J \concat K$; so they are equal as alternating maps, and the general
claim follows by expanding the fields in their bases (Proposition 1.2) and
using bilinearity. *Graded commutativity:* it suffices to check basis
symbols $dx^I \wedge dx^J = (-1)^{kl} dx^J \wedge dx^I$. Both sides are
alternating $(k{+}l)$-forms that vanish unless $I \cap J = \emptyset$
(Lemma 1.1, applied repeatedly). When $I \cap J = \emptyset$, evaluation on
the increasing tuple $(e_1, \dots, e_{k+l})$ gives, on both sides, the
determinant of a permutation matrix: the left side carries the permutation
sorting $I \concat J$ into increasing order, the right side the permutation
sorting $J \concat I$. These two permutations differ by a reversal of $k$
elements past $l$ elements, and the sign of that reversal is $(-1)^{kl}$
(it is the product of $kl$ adjacent transpositions, each of sign $-1$). By
Proposition 1.2 (values on increasing tuples determine), the alternating
forms agree. $\blacksquare$

**Definition (smoothness of fields).** A $k$-form field $\omega = \sum_I
a_I\, dx^I$ on $U$ is **smooth** if the coefficient functions $a_I$ are
smooth, and this does not depend on the choice of basis expansion (the
coefficients are unique at every point, so there is nothing to check). Write
$\Omega^k(U)$ for the [vector space](/glossary/) of smooth $k$-form fields on $U$, and
$\Omega^0(U) = C^\infty(U)$.

**Quick check.**
:::note[Quick check]

1. (E) Evaluate dx^I on k vectors.
2. (E) When is dx^j wedge dx^I zero?
3. (M) What is dx^j wedge dx^I when j is not in I?
4. (M) Why do the increasing dx^I form a basis?
5. (M) Describe the wedge product of two 1-form fields.

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 4)</summary>
<div class="wn-spoiler-body">

Slot 2: a repeated index means two IDENTICAL 1-form factors -- antisymmetry swaps them, and swapping equal factors gives the negative of itself.

Slot 4: evaluate a general $k$-form on increasing tuples -- the values on those tuples determine everything, and there are exactly $\binom{n}{k}$ of them.

</div>
</details>

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 5)</summary>
<div class="wn-spoiler-body">

Slot 4: evaluate a general k-form on increasing tuples and show each
coefficient is forced; uniqueness of the extraction does the work.

Slot 5: multiply out on basis wedges and collect by the merged
increasing index; the sorting sign tracks the reordering.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The determinant of the matrix of their I-indexed coordinates. The tempting shortcut is treating d as an ordinary derivative acting component-wise; the mistake is forgetting the wedge term, so d of a product drops the sign flip and the algebra silently breaks. **2.** When $j$ already occurs in $I$ (a repeated row): antisymmetry
makes the two factors equal, and equal rows give determinant zero. **3.** The sorting sign times dx of the merged increasing sequence (Lemma 1.1). **4.** Evaluation on increasing tuples extracts unique coefficients (Proposition 1.2). **5.** Pairwise coefficient products landing on the merged index, times
the corresponding basis wedges: each output coefficient sums the
products of matching inputs.

The trap is commuting wedge factors: $dx^j \wedge dx^I$ picks up a sign under every swap, and any repeated covector kills the wedge outright -- a solver who shuffles the $dx$'s like commuting coordinates loses the antisymmetry and the vanishing that the whole calculus rests on.

</div>
</details>

:::
**Ponder (invent the derivative of forms).** On functions, the derivative $df$ is Stage J's differential. Attempt to invent $d$ on 1-forms: what should $d(f \, dx)$ be, if the rule "differentiate the coefficient, wedge with the differential" and the product rule $d(fg) = f \, dg + g \, df$ are your only guides?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Attempt: $d(f \, dx) = df \wedge dx$. Expanding $df = f_x \, dx + f_y \, dy$ and wedging (with $dx \wedge dx = 0$ and $dy \wedge dx = -dx \wedge dy$) gives $f_y \, dy \wedge dx = -f_y \, dx \wedge dy$. The sign flip is the alternating rule doing the work: the exterior derivative is forced by the product rule plus antisymmetry.

</div>
</details>

## 2. The Exterior Derivative

**Definition.** For a smooth function $a \in C^\infty(U)$, define

$$
da := \sum_{i=1}^n \frac{\partial a}{\partial x_i}\, dx^i.
$$

For $\omega = \sum_I a_I\, dx^I \in \Omega^k(U)$, define

$$
d\omega := \sum_I da_I \wedge dx^I = \sum_{I,\, j} \frac{\partial
a_I}{\partial x_j}\, dx^j \wedge dx^I,
$$

which is a $(k{+}1)$-form field by the insertion rules (Lemma 1.1). The
operator $d: \Omega^k(U) \to \Omega^{k+1}(U)$ is the **exterior
derivative**. On functions it reproduces Section 1's definition.

**Lemma 2.1 (the product rule).** For smooth $a, b$:
$d(ab) = a\, db + b\, da$.

**Proof.** $d(ab) = \sum_i \partial_i(ab)\, dx^i = \sum_i (\partial_i a)\, b + a\, (\partial_i b)\, dx^i = b\, da + a\, db$ (ordinary product rule), and
scalars pull through the wedge. $\blacksquare$

**Theorem 2.2 ($d^2 = 0$).** For every smooth $k$-form field $\omega$, we
have $d(d\omega) = 0$.

**Proof.** By linearity of $d$ in the coefficients, it suffices to check
$d(da) = 0$ for a function $a$, since

$$
d(d\omega) = d\Big(\sum_I da_I \wedge dx^I\Big) = \sum_I d(da_I) \wedge
dx^I,
$$

the exterior derivative acting only on the coefficient functions. Now $da =
\sum_i \partial_i a\, dx^i$, so

$$
d(da) = \sum_{i, j} \frac{\partial^2 a}{\partial x_j \partial x_i}\,
dx^j \wedge dx^i.
$$

The diagonal terms vanish ($dx^i \wedge dx^i = 0$, Lemma 1.1). The
off-diagonal terms pair up: for $i \neq j$,

$$
\frac{\partial^2 a}{\partial x_j \partial x_i}\, dx^j \wedge dx^i +
\frac{\partial^2 a}{\partial x_i \partial x_j}\, dx^i \wedge dx^j
= \Big( \frac{\partial^2 a}{\partial x_j \partial x_i} -
\frac{\partial^2 a}{\partial x_i \partial x_j} \Big) dx^j \wedge dx^i = 0,
$$

using $dx^i \wedge dx^j = -\, dx^j \wedge dx^i$ (Proposition 1.2 with $k = l
= 1$) and Clairaut's theorem (the declared input) to equate the mixed
partials. $\blacksquare$

**Theorem 2.3 (the graded Leibniz rule).** For a $k$-form $\omega$ and an
$l$-form $\eta$:

$$
d(\omega \wedge \eta) = d\omega \wedge \eta + (-1)^k\, \omega \wedge
d\eta.
$$

**Proof.** By bilinearity, expand in the bases: $\omega = \sum_I a_I dx^I$,
$\eta = \sum_J b_J dx^J$. Then $\omega \wedge \eta = \sum_{I,J} a_I b_J\,
dx^I \wedge dx^J$, and

$$
d(\omega \wedge \eta) = \sum_{I,J} d(a_I b_J) \wedge dx^I \wedge dx^J
= \sum_{I,J} \big( b_J\, da_I + a_I\, db_J \big) \wedge dx^I \wedge dx^J,
$$

by Lemma 2.1. The first summand reorganizes by associativity (Proposition
1.2):

$$
\sum_{I,J} b_J\, da_I \wedge dx^I \wedge dx^J = \Big(\sum_I da_I \wedge
dx^I\Big) \wedge \Big(\sum_J b_J\, dx^J\Big) = d\omega \wedge \eta.
$$

The second summand needs $db_J$ carried *past* the $k$ factors of $dx^I$.
Transposing a 1-form past a single alternating factor negates (Proposition
1.2, graded commutativity with $k = l = 1$), so transposing past $k$ of them
contributes $(-1)^k$:

$$
a_I\, db_J \wedge dx^I \wedge dx^J = (-1)^k\, a_I\, dx^I \wedge db_J \wedge
dx^J,
$$

and summing gives $(-1)^k\, \omega \wedge d\eta$. $\blacksquare$

**Quick check.**
:::note[Quick check]

1. (E) Compute d of x squared times y.
2. (E) Why is d squared zero on functions?
3. (M) Formulate the graded Leibniz rule, and say where the sign sits.
4. (E) Verify d of df vanishes for f = x squared y in coordinates.
5. (M) Compute $d$ of $a \, dx^I$ term by term.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 5)</summary>
<div class="wn-spoiler-body">

Slot 3: the degree of $dx^I$ moves the sign -- $\alpha \wedge \beta = (-1)^{pq} \beta \wedge \alpha$ for degrees $p, q$, and the Leibniz rule carries that sign.

Slot 5: differentiate the coefficient, then wedge the differential -- each [partial derivative](/glossary/) brings its own $dx^j$.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** 2xy dx plus x squared dy: apply $d = \sum_j \partial_j f\; dx^j$ to $f = x^2 y$ -- the $x$-partial contributes $2xy$, the $y$-partial contributes $x^2$, and each lands on its own differential. **2.** Mixed partials agree, and the antisymmetric pairing cancels the terms (Theorem 2.2, Clairaut). **3.** d of a wedge = d of the first wedge the second, plus minus one to the degree of the first, times the first wedge d of the second (Theorem 2.3). **4.** The dy-wedge-dx term and the dx-wedge-dy term cancel by antisymmetry. **5.** Sum over j of the j-th partial times dx^j wedge dx^I.

The trap is computing $d$ without the wedge: $d(f \, dx) = df \wedge dx$ -- the wedge and the sign are what make $d^2 = 0$ true, not a convention to forget.

</div>
</details>
:::
## 3. Pullbacks and Coordinate Independence

**Definition (pullback).** For a smooth map $f: U \to V$ between open sets
of Euclidean spaces and $\omega = \sum_J b_J\, dy^J \in \Omega^k(V)$, the
**pullback** is

$$
f^*\omega := \sum_J (b_J \circ f)\; df^{j_1} \wedge \cdots \wedge df^{j_k},
$$

where $f^{j} = y^j \circ f$ are the component functions and $df^j = \sum_i
\partial_i f^j\, dx^i$; the wedge is associativity-consistent (Proposition
1.2). For functions, $f^*b = b \circ f$. Pullback is linear in $\omega$ and
contravariantly compositional: $(g \circ f)^* = f^* \circ g^*$ (both sides
substitute $g(f(x))$ for $y$; a one-line pointwise check).

**Theorem 3.1 ($d$ commutes with pullback).** For every $k$-form $\omega$
on $V$: $d(f^*\omega) = f^*(d\omega)$.

**Proof.** By linearity, expand $\omega = \sum_J b_J\, dy^{j_1} \wedge
\cdots \wedge dy^{j_k}$ over increasing $J$. First,

$$
f^*(d\omega) = \sum_J f^*\Big( \sum_l \frac{\partial b_J}{\partial y_l}\,
dy^l \wedge dy^{j_1} \wedge \cdots \wedge dy^{j_k} \Big)
= \sum_{J,\, l} \Big(\frac{\partial b_J}{\partial y_l} \circ f\Big)\,
df^l \wedge df^{j_1} \wedge \cdots \wedge df^{j_k}.
$$

Second, by the graded Leibniz rule (Theorem 2.3) applied successively to the
product $(b_J \circ f)\, df^{j_1} \wedge \cdots \wedge df^{j_k}$, whose
first factor is a function:

$$
d(f^*\omega) = \sum_J d(b_J \circ f) \wedge df^{j_1} \wedge \cdots \wedge
df^{j_k} + (b_J \circ f) \sum_{s=1}^k \pm\, df^{j_1} \wedge \cdots \wedge
d(df^{j_s}) \wedge \cdots \wedge df^{j_k}.
$$

Every term of the second sum vanishes: $d(df^{j_s}) = d\big(\sum_i
\partial_i f^{j_s}\, dx^i\big) = \sum_{i, r} \partial_r \partial_i f^{j_s}\,
dx^r \wedge dx^i = 0$ by $d^2 = 0$ on functions (Theorem 2.2, Clairaut
again). For the first sum, the chain rule gives $\partial_i (b_J \circ f) =
\sum_l (\partial_l b_J \circ f)\, \partial_i f^l$, so

$$
d(b_J \circ f) = \sum_l \Big(\frac{\partial b_J}{\partial y_l} \circ
f\Big) df^l,
$$

and substituting shows $d(f^*\omega)$ equals the display for $f^*(d\omega)$.
$\blacksquare$

**Theorem 3.2 ($d$ is coordinate independent on manifolds).** Let $M$ be a
smooth manifold. A $k$-form field on $M$ is a collection of $k$-form fields
$\omega_\varphi$ on $\varphi(U)$, one for each admissible chart $(U,
\varphi)$, such that on overlaps the expressions correspond through the
transition maps: $\omega_\psi = (\psi \circ \varphi^{-1})^*\,
\omega_\varphi$ wherever both are defined. Then the charts' exterior
derivatives assemble: there is a unique operator $d_M: \Omega^k(M) \to
\Omega^{k+1}(M)$ with $(d_M\omega)_\psi = d(\omega_\psi)$ in every chart;
and it agrees with the Euclidean $d$ on chart representations.

**Proof.** *Consistency is exactly Theorem 3.1.* Let $T = \psi \circ
\varphi^{-1}$ be a transition. The compatibility condition gives
$\omega_\psi = T^* \omega_\varphi$ on $\psi(U \cap V)$. Applying $d$:

$$
d(\omega_\psi) = d(T^* \omega_\varphi) = T^*(d\omega_\varphi),
$$

by Theorem 3.1. So the $d$ of the $\psi$-representation equals the pullback
of the $d$ of the $\varphi$-representation, which is precisely the
compatibility condition for the family ${d(\omega_\varphi)}$ to be a
$(k{+}1)$-form field on $M$. *Existence:* on a chart [domain](/glossary/), set
$(d_M\omega)_\varphi := d(\omega_\varphi)$; the computation just shown says
the pieces agree on overlaps, so they assemble into a globally defined
field. *Uniqueness:* any operator agreeing with the Euclidean $d$ on every
chart representation is pinned down on every chart domain, and chart domains
cover $M$. *Independence of the atlas:* admissible charts all belong to one
maximal atlas, and the pieces were checked across arbitrary transitions
between admissible charts. $\blacksquare$

**Remark (what $d$ is good for).** On functions, $df_p$ from [Level
3B](/17-core-course/3b-tangent-space/) evaluates on a tangent vector $X$ as
$X([f])$; the field $df$ of Theorem 3.2 is that object, varying smoothly
over $M$. On $n$-forms in $n$-dimensional space, $d$ produces exactly the
density that the next page integrates: applied to
$\omega = \sum_i (-1)^{i-1} F_i\, dx^1 \wedge \cdots \widehat{dx^i} \cdots
\wedge dx^n$, it yields $(\operatorname{div} F)\, dx^1 \wedge \cdots \wedge
dx^n$, a computation included as a self-test.

**Quick check.**
:::note[Quick check]

1. (M) Define the pullback of b dy^J.
2. (M) Explain which proved rule kills the d-of-df terms in the pullback proof.
3. (M) Explain which rule rewrites d of the pulled-back coefficient.
4. (H) Formulate the coordinate-independence theorem for $d$ on manifolds.
5. (E) What is the pullback of (g times omega)?

<details class="wn-spoiler">
<summary>Nudges (slots 2 and 4)</summary>
<div class="wn-spoiler-body">

Slot 2: $d^2 = 0$ on functions kills the $d(df)$ terms -- the pullback proof's second-order terms die by that identity alone.

Slot 4: both routes to $d$ (charts versus abstract) agree on functions and respect the Leibniz rule -- they agree on everything.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The pulled-back coefficient times the wedge of the pulled-back differentials. **2.** $d^2 = 0$ on functions (Theorem 2.2) -- the identity the pullback proof leans on. **3.** The chain rule (Theorem 3.1's first sum) -- it rewrites the pulled-back partials. **4.** The chart-wise d satisfies the compatibility condition because d commutes with transitions (Theorem 3.2). **5.** (g composed with f) times the pullback of omega.

The trap is defining $d$ on manifolds chart by chart without proving coordinate-independence: the theorem says the chart computations glue -- without it, $d$ is not well-defined at all.

</div>
</details>

:::
## 4. Winding Forms, the Poincaré Lemma, and Periods

**The question.** Theorem 2.2 ($d^2 = 0$) makes every exact form closed.
The converse -- is every closed form exact? -- is the first serious
question of the theory, and the answer is no. On $\mathbb{R}^2$ minus the
origin there is a closed 1-form with no primitive, and on $\mathbb{R}^3$
minus the origin a closed 2-form with none; yet the same expressions turn
exact when a larger set is removed. The obstruction is invisible to any
local computation: it lives in the integrals of the form over closed loops
and closed surfaces, its **periods**. This section builds the two canonical
examples, proves the Poincaré lemma -- closed means exact on star-shaped
domains -- and states the period criterion that organizes the phenomenon.

**Definition (closed, exact, period).** A smooth $k$-form field $\omega$ on
$U$ is **closed** if $d\omega = 0$, and **exact** if $\omega = d\eta$ for
some $(k{-}1)$-form $\eta$ on the same domain $U$; by Theorem 2.2 every
exact form is closed. For a smooth curve $\gamma: [a, b] \to U$ and a
1-form $\omega = \sum_i a_i\, dx^i$, the **line [integral](/glossary/)** is

$$
\int_\gamma \omega \;:=\; \int_a^b \sum_i a_i(\gamma(t))\; \gamma_i'(t)\; dt,
$$

and for a loop, meaning $\gamma(a) = \gamma(b)$, the value is a **period**
of $\omega$. An orientation-preserving reparametrization leaves the value
unchanged (the chain rule converts one parametrization's integrand into the
other's).

**Lemma 4.1 (fundamental theorem for line integrals).** For smooth $f$ on
$U$ and smooth $\gamma: [a, b] \to U$:

$$
\int_\gamma df = f(\gamma(b)) - f(\gamma(a)).
$$

In particular the period of an exact 1-form over every loop is $0$.

**Proof.** The chain rule computes the $t$-derivative of the composite:
$\frac{d}{dt} f(\gamma(t)) = \sum_i \partial_i f(\gamma(t))\, \gamma_i'(t)$,
which is exactly the integrand defining $\int_\gamma df$. The single
[variable](/glossary/) fundamental theorem finishes:
$\int_a^b \frac{d}{dt} f(\gamma(t))\, dt = f(\gamma(b)) - f(\gamma(a))$.
For a loop the two endpoint values coincide. $\blacksquare$

**Theorem 4.2 (the winding form is closed but not exact).** On $U =
\mathbb{R}^2 \setminus \{0\}$ define the **winding form**

$$
\omega := \frac{-y\, dx + x\, dy}{x^2 + y^2}.
$$

Then: $\omega$ is closed; the unit circle $\gamma(t) = (\cos t, \sin t)$
has period $\int_\gamma \omega = 2\pi$, so $\omega$ is not exact; and more
generally every loop in $U$ satisfies $\int_\gamma \omega = 2\pi\,
\operatorname{ind}(\gamma)$ for a well-defined integer
$\operatorname{ind}(\gamma)$, the **index** or winding number of $\gamma$
about the origin.

**Proof.** *Closedness.* Write $P = -y/\delta$ and $Q = x/\delta$ with
$\delta = x^2 + y^2$, so $\omega = P\, dx + Q\, dy$. The insertion rules
(Lemma 1.1) kill the diagonal terms of $dP \wedge dx$ and $dQ \wedge dy$,
leaving

$$
d\omega = (Q_x - P_y)\, dx \wedge dy,
\qquad\qquad
Q_x = \frac{y^2 - x^2}{\delta^2},
\qquad
P_y = \frac{y^2 - x^2}{\delta^2},
$$

so $d\omega = 0$: the two coefficients cancel identically on $U$.

*The period over the unit circle.* Along $\gamma$ we have $\delta = 1$, and
the numerator read on the velocity is $(-\sin t)(-\sin t) + (\cos t)(\cos
t) = 1$, so

$$
\int_\gamma \omega = \int_0^{2\pi} 1\; dt = 2\pi.
$$

*Not exact.* Suppose $\omega = df$ on $U$. The circle is a loop: it starts
where it ends. Lemma 4.1 would force $2\pi = f(\gamma(2\pi)) -
f(\gamma(0)) = 0$, a contradiction; no primitive exists on $U$.

*All periods are integer multiples.* Let $\gamma$ be any loop in $U$. Along
$\gamma$ one can track a smooth polar angle: there is a smooth $\theta: [a,
b] \to \mathbb{R}$ with $\gamma(t) = r(t)(\cos\theta(t), \sin\theta(t))$,
$r(t) > 0$ (the lift's existence is the covering argument of [Level 3G,
Section 3](/17-core-course/3g-fundamental-group/)). Differentiating the
polar form and substituting into $\omega$: the terms in $r'$ cancel and
$\omega(\gamma') = \theta'(t)$, so $\int_\gamma \omega = \theta(b) -
\theta(a)$. Since the loop closes, $\gamma(b) = \gamma(a)$ forces
$\theta(b) - \theta(a) = 2\pi m$, an integer multiple: the period counts
net turns. $\blacksquare$

**Remark (an angle that does not exist globally).** In polar coordinates
$\omega$ is $d\theta$ wherever a polar angle is defined: the form measures
turning, not position. On the plane slit along a ray, $\theta$ is globally
smooth and $\omega = d\theta$ is exact there -- the origin is the only
obstruction, and every loop avoiding it can unwrap. The next theorem meets
the same phenomenon again, one dimension up.

**Theorem 4.3 (solid angle: the same phenomenon one dimension up).** On $V
= \mathbb{R}^3 \setminus \{0\}$, with $\rho = (x^2 + y^2 + z^2)^{1/2}$,
define the **solid-angle form**

$$
\eta := \frac{x\, dy \wedge dz + y\, dz \wedge dx + z\, dx \wedge
dy}{\rho^3}.
$$

Then: $\eta$ is closed but not exact, and its period over the unit sphere
is $4\pi$. On $V' = \mathbb{R}^3 \setminus L$, where $L$ is the entire
z-axis, the same form *is* exact.

**Proof.** *Closedness.* Write $\eta = A_1\, dy \wedge dz + A_2\, dz
\wedge dx + A_3\, dx \wedge dy$ with $(A_1, A_2, A_3) = (x, y, z)/\rho^3$,
the flux form of the radial field of strength $\rho^{-2}$. By the insertion
rules (Lemma 1.1), in $dA_1 \wedge dy \wedge dz$ only the $\partial_1 A_1$
term survives -- a repeated $dy$ or $dz$ kills the rest -- and similarly
for the other two slots, so

$$
d\eta = \big( \partial_1 A_1 + \partial_2 A_2 + \partial_3 A_3 \big)\,
dx \wedge dy \wedge dz,
$$

the [divergence](/glossary/) of the radial field. The quotient rule gives $\partial_1 A_1
= \rho^{-3} - 3x^2 \rho^{-5}$ and its two coordinate siblings, so the sum
is $3\rho^{-3} - 3\rho^2 \rho^{-5} = 0$ on $V$: the $1/\rho^3$ decay is
exactly what balances the spreading of the flux. (Compare Theorem 4.2:
there two coefficients cancel; here a divergence sums three to zero.)

*The period over the unit sphere.* Let $S$ be the unit sphere, outward
oriented. At $p \in S$ the radial vector is $p$ itself ($\rho = 1$), so
$\eta$ evaluated on tangent vectors $u, w$ at $p$ is $\det(p, u, w) = p
\cdot (u \times w)$: the signed area of the parallelogram the two tangents
span at $p$. Restricted to $S$, $\eta$ is the sphere's own area form. In
spherical coordinates on $\rho = 1$ ($x = \sin\varphi \cos\theta$, $y =
\sin\varphi \sin\theta$, $z = \cos\varphi$), that area form is
$\sin\varphi\, d\varphi \wedge d\theta$, so

$$
\int_S \eta = \int_0^{2\pi} \!\!\int_0^{\pi} \sin\varphi\; d\varphi\,
d\theta = 2 \cdot 2 = 4\pi.
$$

*Not exact.* Suppose $\eta = d\zeta$ on $V$. The fundamental theorem for
forms over chains -- $\int_C d\zeta = \int_{\partial C} \zeta$, the
generalised Stokes theorem proved on the next page (the one input this
section borrows forward; its $k = 1$ case is Lemma 4.1) -- applied to the
boundaryless chain $C = S$ would give $4\pi = \int_S d\zeta = \int_{\partial
S} \zeta = 0$. Contradiction.

*Exact once the axis is deleted.* On $V' = \mathbb{R}^3 \setminus L$ the
azimuthal angle $\theta$ is defined and smooth at every point (the axis is
precisely where it would be ambiguous), and $\cos\varphi = z/\rho$ is
smooth on $V'$. The spherical factorization $\eta = \sin\varphi\,
d\varphi \wedge d\theta$ holds wherever the angles are defined -- the
pullback computation is the $\rho$-scaled version of the sphere's, the
$\rho^3$ denominator cancelling the $\rho^2$ area growth. Set $\zeta :=
-\cos\varphi\, d\theta$; then, by the graded Leibniz rule (Theorem 2.3)
and $d^2 = 0$,

$$
d\zeta = -\,d(\cos\varphi) \wedge d\theta - \cos\varphi\, d(d\theta) =
\sin\varphi\, d\varphi \wedge d\theta = \eta
$$

on $V'$: the form acquires a primitive. $\blacksquare$

**Remark (exactness belongs to the domain).** The expression $\eta$ is the
same formula in both computations; what changed is the ambient set.
Deleting the point leaves an unremovable $4\pi$ obstruction; deleting the
whole axis lets the angle function exist globally and the obstruction
dissolves into $-\cos\varphi\, d\theta$. Periods see holes, and holes are
data about the domain, not the formula.

**Theorem 4.4 (Poincaré lemma).** Let $U \subseteq \mathbb{R}^n$ be open
and star-shaped with respect to $p$: for every $x \in U$ the segment
$\{p + t(x - p) : t \in [0, 1]\}$ lies in $U$. Every convex open set is
star-shaped (take any of its points), so the theorem covers balls, boxes,
and intervals. Then every closed $k$-form on $U$ with $k \geq 1$ is exact.

**Proof sketch (the homotopy operator).** Translate $p$ to the origin and
expand $\omega = \sum_I a_I\, dx^I$ over increasing $I$, $|I| = k$. Define
$H\omega$ by integrating each coefficient along the radius from the origin
to $x$, with the radial coordinates wedged into the freed slots:

$$
(H\omega)(x) = \sum_{I} \sum_{q=1}^{k} (-1)^{q-1} \Big( \int_0^1 t^{k-1}\,
a_I(tx)\; dt \Big) x_{i_q}\, dx^{i_1} \wedge \cdots \wedge
\widehat{dx^{i_q}} \wedge \cdots \wedge dx^{i_k},
$$

where the hat omits the factor and $(-1)^{q-1}$ is the insertion sign
sorting the radial coordinate into slot $q$ (Lemma 1.1). The operator
serves the identity

$$
d(H\omega) + H(d\omega) = \omega - \omega_0,
$$

where $\omega_0$ is the pullback of $\omega$ along the constant map $x
\mapsto 0$, vanishing for $k \geq 1$ because every basis factor $dx^i$
pulls back to $0$. The verification is a term-by-term chase on one monomial
$a_I\, dx^I$. Differentiating the coefficient inside $d(H\omega)$ produces
$\int_0^1 t^{k-1} \sum_j \partial_j a_I(tx)\, x_j\; dt$ -- the radial
portion of $H(d\omega)$ -- and adjoining $k t^{k-1} a_I(tx)$ makes a total
$t$-derivative by the product rule,

$$
\frac{d}{dt}\big( t^k a_I(tx) \big) = k t^{k-1} a_I(tx) + t^k \sum_j
\partial_j a_I(tx)\, x_j,
$$

whose integral over $[0, 1]$ telescopes to $a_I(x)$: that reproduces the
$\omega$ on the identity's right side. What remains of $d(H\omega)$ lands
on the wedge slots and cancels the wedge-slot terms of $H(d\omega)$ by the
insertion rules, with the mixed partials equated by Clairaut's theorem --
the same paired cancellation as in Theorem 2.2, with more indices to
carry. (The full expansion is mechanical bookkeeping and a recommended
self-test.) Now let $d\omega = 0$: the identity collapses to $\omega = d(H
\omega) + H(0) = d(H\omega)$, and the primitive is exhibited.
$\blacksquare$

**Remark (closed is locally exact).** Every point of an arbitrary open $U$
has a closed box inside it, and boxes are convex, hence star-shaped: the
Poincaré lemma applies to any closed form restricted to that box. So a
closed form is always locally exact; only the gluing of the local
primitives can fail, and Theorem 4.2 shows it failing. The periods are
exactly what the local primitives disagree about.

**Theorem 4.5 (period criterion for 1-forms).** Let $U$ be open and
connected. A closed 1-form $\omega$ on $U$ is exact if and only if
$\int_\gamma \omega = 0$ for every loop $\gamma$ in $U$.

**Proof.** *Only if:* Lemma 4.1. *If:* an open connected subset of
$\mathbb{R}^n$ is smoothly path connected (chain overlapping small balls;
round the polygonal path at the joins). Fix $p_0 \in U$ and define $f(x)$
as the integral of $\omega$ along a smooth path from $p_0$ to $x$. The
value is well defined: two paths, the second traversed in reverse,
concatenate into a loop, and the two integrals differ by that loop's
period, which is $0$ by hypothesis. For the differential, append to a fixed
path from $p_0$ to $a$ the short segment from $a$ to $a + te_i$: for small
$t$,

$$
\frac{f(a + te_i) - f(a)}{t} = \frac{1}{t} \int_0^t \omega(a + s e_i)(e_i)\;
ds \;\longrightarrow\; \omega_i(a),
$$

by the one-variable fundamental theorem and [continuity](/glossary/) of the coefficient.
All partials of $f$ exist, are continuous, and equal the coefficients:
$df = \omega$. $\blacksquare$

**Theorem 4.6 (periods classify closed forms: de Rham's theorem, named not
proved).** For $k > 1$ the same criterion holds once [integration](/glossary/) over
chains exists (next page): a closed $k$-form on an open set is exact if and
only if its integral over every closed $k$-chain vanishes. Behind the
criterion stands the classification: fixing one representative cycle per
hole, the map sending a closed form to its list of periods is surjective,
and two closed forms share all periods exactly when they differ by an
exact form. The vector space of closed-mod-exact classes is the **de Rham
cohomology**, and the statement that periods classify it is **de Rham's
theorem** (Georges de Rham, 1931); it is named here, not proved. The
winding form is the running prototype: the functional $\gamma \mapsto
\frac{1}{2\pi} \int_\gamma \omega$ is precisely the information that
survives on cohomology, one number per hole.

**Remark (three views of one integer).** For a loop $\gamma$ about the
origin, Theorem 4.2's integer $\operatorname{ind}(\gamma) = \frac{1}{2\pi}
\int_\gamma \omega$ is the same integer that [Level 3E, Section
2](/17-core-course/3e-singular-chains/) calls the **degree** of $\gamma$
viewed as a map $S^1 \to S^1$ -- computed there by counting signed
preimages of a regular value -- and the same integer whose loop class
generates $\pi_1(S^1) \cong \mathbb{Z}$ in [Level 3G, Section
3](/17-core-course/3g-fundamental-group/) -- computed there by the lifting
argument quoted in Theorem 4.2's proof. The analytic period, the oriented
preimage count, and the fundamental-group generator are three views of one
integer. Homotopy invariance, available in each of the three languages, is
what certifies that they agree on every loop; the period machinery of this
page is the version that survives into cohomology.

**Quick check.**
:::note[Quick check]

1. (E) Compute $d$ of the winding form in coordinates and name the two
   quantities that cancel.
2. (E) Evaluate the winding form on the unit circle's velocity and carry
   out the period integral.
3. (M) Why does the $2\pi$ period over the unit circle rule out a global
   primitive?
4. (M) Show the solid-angle form pulls back to the sphere's area form and
   compute its $4\pi$ period.
5. (M) Explain why deleting the z-axis makes the solid-angle form exact.
6. (H) Formulate the homotopy-operator identity and how it yields the
   Poincaré lemma.
7. (H) Construct the primitive of a closed 1-form whose loop-periods all
   vanish on a connected open set.
8. (H) Connect the normalized winding period to 3E's degree and to 3G's
   generator of $\pi_1(S^1)$.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: the radial field has strength one at $\rho = 1$, so the form reads
off a three-row determinant -- position row, then the two tangent rows --
which in spherical coordinates is the Jacobian factor of the sphere's
parametrization.

Slot 8: check agreement first on the identity loop, where every
construction visibly returns $1$; each construction is homotopy-invariant
in its own language, so agreement propagates from that one loop to all
loops.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** With $P = -y/(x^2+y^2)$ and $Q = x/(x^2+y^2)$, the exterior
derivative reduces to $(Q_x - P_y)\,dx \wedge dy$; differentiating each
coefficient by the quotient rule produces the same value $(y^2 -
x^2)/(x^2 + y^2)^2$ in both slots, so the difference vanishes identically
-- closedness rests on that exact cancellation. **2.** Along $\gamma(t) =
(\cos t, \sin t)$ the denominator is $1$ and the numerator on the velocity
reads $\sin^2 t + \cos^2 t = 1$, so the pulled-back integrand is the
constant $1$ and the integral over the full turn is $2\pi$. **3.** A
primitive would force every loop integral to vanish, because the fundamental
theorem evaluates it as a difference of endpoint values and a loop's
endpoints coincide; the measured $2\pi$ contradicts that. **4.** At $\rho =
1$ the form evaluates as the determinant with rows position, $u$, $w$,
which is the parallelogram area at the point -- the sphere's own area
element, $\sin\varphi$ per unit angle-pair -- and $\int_0^{\pi}
\sin\varphi\, d\varphi = 2$ per azimuthal turn, giving $4\pi$. **5.** Away
from the axis the azimuth $\theta$ is a globally well-defined smooth
function, so $\eta = \sin\varphi\, d\varphi \wedge d\theta$ becomes $d$ of
$-\cos\varphi\, d\theta$; near the origin no such global azimuth can exist,
which is why deleting only the point keeps the form non-exact. **6.** $H$
integrates coefficients along radii: in $d(H\omega)$ the $t$-derivative of
$t^k a_I(tx)$ telescopes to $a_I(x)$, reproducing $\omega$, while the
wedge-slot derivatives cancel the corresponding terms of $H(d\omega)$; with
$d\omega = 0$ and the constant-map pullback zero, the identity collapses to
$\omega = d(H\omega)$. **7.** Fix a basepoint and set $f(x)$ equal to the
integral of $\omega$ along any smooth path from the basepoint to $x$;
vanishing loop-periods make the path choice irrelevant, and differentiating
along appended coordinate segments recovers each component, so $df =
\omega$. **8.** On the identity loop all three return $1$: the period over
$2\pi$, the regular-value degree of 3E Section 2, and the class generating
$\pi_1(S^1) \cong \mathbb{Z}$ of 3G Section 3; homotopy invariance in each
language then forces the agreement on every loop.

The trap is concluding exactness from local evidence: closedness is a
pointwise computation and the Poincaré lemma is a statement about
star-shaped patches -- a form can be locally a differential everywhere on
$U$ and still fail to be one on $U$ if a single period refuses to vanish.

</div>
</details>

:::
## 5. Problems

1. Prove that $dx^I = 0$ as an alternating map whenever $I$ has a repeated
   index. (§1 – two rows of the determinant matrix coincide.)
2. Prove that the increasing families ${dx^I}$ are linearly independent
   as alternating maps, citing the exact theorem of Level 1B you use. (§1
   – 1B, Theorem 5.4: the exterior power has basis the increasing wedges;
   the $dx^I$ are that basis read through the duality of alternating maps
   and alternating multilinear forms.)
3. Compute $d(\omega \wedge \omega)$ for a 1-form $\omega$ two ways: by the
   graded Leibniz rule and by expanding $\omega$ in coordinates; confirm
   both give $0$. (§2 – $d\omega \wedge \omega - \omega \wedge d\omega$ and
   the fact that $\omega \wedge \omega = 0$ for odd-degree forms.)
4. Prove the claim of the Remark: for $F = (F_1, \dots, F_n)$ smooth and
   $\omega = \sum_i (-1)^{i-1} F_i\, dx^1 \wedge \cdots \widehat{dx^i}
   \cdots \wedge dx^n$, one has $d\omega = (\operatorname{div} F)\,
   dx^1 \wedge \cdots \wedge dx^n$. (§2, §1 – apply $d$ term by term; each
   $dF_i$ contributes $\partial_i F_i\, dx^i$ in the slot left open, and
   Lemma 1.1's insertion rule sorts the sign.)
5. Show that $d$ of a 0-form in one chart, read through a transition map,
   matches $d$ in the other chart, for $M = \mathbb{R}$ with charts $x$ and
   $y = x^3$. (§3 – $d_x$ of $a$ versus $d_y$ of $a \circ y^{-1}$; the
   chain rule closes the gap.)
6. Prove that if $\omega$ is closed ($d\omega = 0$) then so is every
   pullback $f^*\omega$. (§3, §2 – $d(f^*\omega) = f^*(d\omega) = f^*0 =
   0$.)

**Problems.** The quick checks above tested recall. These chain several results and require
full written arguments; hints are included where the jump is large.

7. Compute $d(x^2 y\, dx)$ and verify $d^2$ vanishes on it by hand.
   ($d(x^2y\,dx) = 2xy\, dy \wedge dx$; its $d$ pairs $2x\,dx \wedge dy \wedge
   dx = 0$ with the $dy$-term vanishing by repetition.)
8. Prove $f^*(dx^1 \wedge dx^2) = \det(dF)\, dx^1 \wedge dx^2$ for a smooth
   $F: \mathbb{R}^2 \to \mathbb{R}^2$. (Expand $df^1 \wedge df^2$ by the
   insertion rules; the cross terms die and the survivor is the
   two-by-two determinant.)
9. Prove that pullback is contravariant: $(g \circ f)^* = f^* \circ g^*$.
   (A pointwise substitution chase through the definition.)

### The One-Line Reveal (for this page)

The entire page follows from one construction: *forms are determinant
evaluators, and $d$ is the unique operator that differentiates their
coefficients antisymmetrically.* Determinants give alternation for free
(associativity of the wedge becomes definitional), Clairaut's theorem kills
$d^2$, and the chain rule converts the two into the statement that $d$ means
the same thing in every coordinate system.

### Where to go next

- [Level 3D: Integration and Stokes](/17-core-course/3d-stokes/) –
  orientation, integration of forms, and the generalised Stokes theorem,
  where the exterior derivative of this page starts paying rent.
- [Level 3B: Tangent Spaces](/17-core-course/3b-tangent-space/) – the
  differential whose field-version is the $df$ of this page.
- [An Introduction to Manifolds](https://link.springer.com/book/10.1007/978-1-4419-4000-6)
  – Loring Tu's Chapters 3 and 6, which develop the exterior derivative and
  its coordinate independence with the same determinant-first emphasis.
