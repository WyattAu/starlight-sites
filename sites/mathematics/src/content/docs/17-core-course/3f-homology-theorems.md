---
date: 2026-12-17T00:00:00+00:00
title: "Level 3F: Homology Theorems – Excision, Cellular Chains, and the Euler Bridge"
description: "Relative homology and the long exact sequence of a pair, excision with its closure subtlety, Mayer-Vietoris, homotopy invariance by chain homotopy, cellular homology with the boundary formula, and the Euler characteristic bridge back to Stage 3E's degree theory."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Level 3F: Homology Theorems", "url": "https://mathematics.wyattau.com/17-core-course/3f-homology-theorems"}]
}
</script>

## 1. Relative Homology and the Long Exact Sequence

### 1.1 Chains Modulo a Subspace

Stage 3E built $H_k(X)$ from the singular chain complex of $X$ alone. Most
spaces, though, are best understood through a distinguished subspace: the disk
through its boundary circle, a cell complex through its skeleta, a manifold
through its boundary. The **relative chain group** is the quotient
$$
C_n(X, A) = C_n(X)\,/\,C_n(A),
$$
which is legal because $C_n(A)$ is a subcomplex of $C_n(X)$: the boundary of a
chain lying in $A$ still lies in $A$, so $\partial$ descends to the quotient.
Write $j: C_n(X) \to C_n(X, A)$ for the quotient projection.

A **relative $n$-cycle** is a chain $c \in C_n(X)$ with
$\partial c \in C_{n-1}(A)$. The boundary is allowed to be nonzero -- it just
has to be trapped in $A$. Relative classes are literally chains in $X$ read
modulo the subspace: two chains define the same relative class when they differ
by a chain of $A$. The asymmetry with absolute homology is the whole point: a
relative cycle need not avoid $A$ at all. It may wander through the subspace
freely, and only the part of its boundary that survives outside $A$ must
vanish. The group
$$
H_n(X, A) = \frac{\ker\big(C_n(X,A) \xrightarrow{\partial} C_{n-1}(X,A)\big)}{\operatorname{im}\big(C_{n+1}(X,A) \xrightarrow{\partial} C_n(X,A)\big)}
$$
measures features of $X$ that close up only after excusing whatever happens
inside $A$.

### 1.2 The Connecting Homomorphism

For each $n$ the quotient construction gives a short exact [sequence](/glossary/) of chain
complexes, commuting with $\partial$:
$$
0 \to C_n(A) \xrightarrow{\;i\;} C_n(X) \xrightarrow{\;j\;} C_n(X, A) \to 0.
$$

**Theorem (long exact sequence of a pair).** For every pair $(X, A)$ there is
an exact sequence, natural in the pair:
$$\cdots \to H_n(A) \xrightarrow{i_*} H_n(X) \xrightarrow{j_*} H_n(X, A)
\xrightarrow{\;\partial\;} H_{n-1}(A) \xrightarrow{i_*} H_{n-1}(X) \to \cdots
$$

*Construction of $\partial$.* Let $[c] \in H_n(X, A)$ be represented by a
relative cycle $c$. Then $\partial c$ is a cycle and $\partial c \in
C_{n-1}(A)$; define $\partial[c] = [\partial c] \in H_{n-1}(A)$. The map is
well defined: replacing $c$ by $c + a$ with $a \in C_n(A)$ changes $\partial c$
by $\partial a$, a boundary inside $A$; replacing $c$ by $c + \partial_X b$
changes nothing, since $\partial_X^2 b = 0$. Exactness at each of the six
joints is the same three-move diagram chase run six times -- Hatcher §2.1
works all of them in under a page. $\blacksquare$

The geometric reading: a class in $H_n(X, A)$ is a chain whose boundary is
trapped in $A$, and the connecting homomorphism $\partial$ *records that
trapped boundary*. The essential single example is $(D^n, S^{n-1})$: since
$H_n(D^n) = H_{n-1}(D^n) = 0$, exactness forces
$$
\partial:\; H_n(D^n, S^{n-1}) \xrightarrow{\;\cong\;} H_{n-1}(S^{n-1}),
$$
an isomorphism $\mathbb{Z} \to \mathbb{Z}$ carrying the disk's relative
fundamental class to the sphere's. Remember this computation; cellular homology
is it industrialized.

### 1.3 Reduced Homology

The **augmentation** $\varepsilon: C_0(X) \to \mathbb{Z}$ sends every
0-simplex to $1$, and satisfies $\varepsilon \circ \partial_1 = 0$. Define
$\widetilde{H}_0(X) = \ker \varepsilon / \operatorname{im} \partial_1$ and
$\widetilde{H}_n(X) = H_n(X)$ for $n > 0$. A 0-cycle is null-homologous exactly
when its coefficients sum to zero on each path component, so
$\widetilde{H}_0(X) \cong \mathbb{Z}^{c-1}$: reduced homology deletes precisely
the one copy of $\mathbb{Z}$ that counted components, and a point becomes
acyclic in every degree.

The pair $(X, x_0)$ ties relative and reduced together. In the long exact
sequence of $(X, x_0)$ the point's positive-degree groups vanish, and exactness
yields $H_n(X, x_0) \cong \widetilde{H}_n(X)$ for every $n$: reduced homology
*is* homology relative to a point.

### 1.4 Quotient Spaces and Good Pairs

For a **good pair** -- $A$ nonempty, closed, with a neighborhood in $X$
deformation retracting onto $A$ (Hatcher's hypothesis) -- the quotient map
$q: X \to X/A$ induces $H_n(X, A) \cong \widetilde{H}_n(X/A)$. The proof waits
for excision in the next section, but the slogan carries now: relative classes
convert into homology of quotients, and that conversion is exactly what
cellular homology automates, because for skeleta the quotient $X^n / X^{n-1}$
is a wedge of $n$-spheres.

*Historical anchor.* Relative cycles appear in Lefschetz's 1930 *Topologie*,
but the group-theoretic packaging -- chains as one abelian group with a
boundary operator, homology as a cokernel -- is Emmy Noether's, argued onto the
reluctant Brouwer school in Göttingen around 1926. Before Noether, "homology"
was incidence bookkeeping on a fixed triangulation; after her, everything in
this chapter is algebra that happens to be applied to spaces.

**Quick check.**
:::note[Quick check]

1. (E) For $A \subset X$, express $C_n(X, A)$ as a quotient and explain why a relative $n$-cycle may have nonzero boundary in $X$.
2. (E) In $(D^2, S^1)$, take the 2-chain summing every triangle of a fine triangulation of the disk. Verify it is a relative 2-cycle whose ordinary boundary is not zero.
3. (M) Apply the connecting homomorphism $\partial: H_2(D^2, S^1) \to H_1(S^1)$ to that chain and compute the target group.
4. (M) Prove exactness at $H_2(D^2, S^1)$: the incoming map from $H_2(D^2)$ is zero, so the connecting map is injective.
5. (H) Prove the connecting map is well defined: replacing the relative cycle $c$ by $c + a$ with $a \in C_n(A)$, or by $c + \partial_X b$, leaves $[\partial c] \in H_{n-1}(A)$ fixed.
6. (H) Exactness at $H_n(X)$ says $\ker j_* = \operatorname{im} i_*$. Derive the geometric meaning: which absolute classes die relative to $A$, and why?
7. (M) Compute both $H_0$ and $\widetilde{H}_0$ for two disjoint points, and explain in one sentence what the augmentation deletes.
8. (H) Synthesise: use the long exact sequence of $(X, x_0)$ to prove $H_n(X, x_0) \cong \widetilde{H}_n(X)$ for every $n$, separating the cases $n \geq 2$ and $n = 1$.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: apply $\partial$ to the total 2-chain; interior edges cancel in pairs
and what survives is the polygon of boundary edges -- ask which generator of
$H_1(S^1)$ that polygon represents.

Slot 7: the augmentation totals the coefficients of a 0-chain; a component's
0-cycles are killed exactly when their coefficients sum to zero -- count what
survives per component.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $C_n(X, A) = C_n(X)/C_n(A)$: summands lying entirely in the subspace are
forgotten, so only the part of $\partial c$ landing outside $A$ must vanish --
that is why the boundary may be nonzero yet the chain still counts as a cycle.

**2.** Each interior edge of the triangulation is shared by two triangles
carrying opposite induced orientations, so they cancel; the sum's boundary is
exactly the polygon of outer edges, which is the circle's 1-cycle -- a genuine
relative cycle that is not an absolute one.

**3.** The connecting map sends the class of the total chain to the class of
its surviving boundary, the circle's fundamental 1-cycle; since
$H_1(S^1) \cong \mathbb{Z}$ and the disk contributes nothing, $\partial$ is an
isomorphism onto $\mathbb{Z}$ (the computation after Hatcher §2.1).

**4.** Every 2-cycle of the disk is a boundary because $D^2$ is contractible,
so $H_2(D^2) = 0$ and the incoming arrow is the zero map; exactness then forces
$\ker \partial = \operatorname{im}(0) = 0$, i.e. injectivity.

**5.** Adding $a \in C_n(A)$ changes $\partial c$ to $\partial c + \partial a$,
and $\partial a$ is a boundary *inside* $A$, so the class in $H_{n-1}(A)$ is
unchanged; adding $\partial_X b$ changes nothing at all because
$\partial_X^2 b = 0$. Both allowed moves leave the target class fixed.

**6.** A class of $H_n(X)$ dies in $H_n(X, A)$ precisely when it is filled by
some chain permitted to use $A$ -- the filling is invisible inside the
subspace, so what survives the quotient is exactly what cannot be filled even
after that indulgence.

**7.** $H_0 \cong \mathbb{Z}^2$ but $\widetilde{H}_0 \cong \mathbb{Z}$: the
augmentation quotients by coefficient totals, deleting one copy of
$\mathbb{Z}$ overall rather than one per component -- reduced homology counts
connections, not pieces.

**8.** For $n \geq 2$ both neighbours $H_n(x_0)$ and $H_{n-1}(x_0)$ vanish, so
exactness squeezes $H_n(X) \to H_n(X, x_0)$ into an isomorphism; for $n = 1$
exactness leaves $\ker\big(H_0(X) \to H_0(x_0)\big)$, which is the
coefficient-sum-zero subgroup -- the reduced group -- by the component
argument of section 1.3.

The trap is picturing a relative cycle as a chain that avoids $A$: naive and
tempting, instead of the truth that a relative cycle may cross the subspace
freely -- the definition only requires its boundary to land in $A$, and
demanding avoidance collapses the group to something it is not.

</div>
</details>
:::

## 2. Excision, Mayer-Vietoris, and Chain Homotopy

### 2.1 The Excision Theorem

**Theorem (excision).** Let $Z \subset A \subset X$ with
$\bar{Z} \subset \operatorname{int} A$. Then the inclusion
$$
(X \setminus Z,\; A \setminus Z) \;\hookrightarrow\; (X, A)
$$
induces isomorphisms on $H_n$ for all $n$. Equivalently: homology of a pair
cannot see inside $\operatorname{int} A$, provided the deleted set stays
safely away from the fringe.

The closure hypothesis is not decorative -- it is exactly the covering
condition the proof consumes. Cover $X$ by the two open sets
$\operatorname{int} A$ and $X \setminus Z$; these cover $X$ if and only if
$\bar{Z} \subset \operatorname{int} A$, because a point of $\bar{Z}$ outside
$\operatorname{int} A$ would lie in neither. Singular simplices have compact
images, so a suitable subdivision fits each simplex into one member of the
cover, and a relative cycle can then be split so that nothing of it remains
outside $A \setminus Z$. Where the cover fails, the localization fails, and
with it the theorem.

*Counterexample.* Take $X = [0,1]$, $A = \{0, 1\}$, $Z = \{1\}$. Then
$\operatorname{int} A = \emptyset$, so $\bar{Z} \not\subset \operatorname{int}
A$, and excision would falsely promise
$H_1([0,1), \{0\}) \cong H_1([0,1], \{0,1\})$. In fact the left side is $0$
while the right side is $\mathbb{Z}$ -- the interval relative to its endpoints
carries the fundamental class of a 1-simplex, and deleting the endpoint
destroys it. The slogan "relative homology ignores anything in $A$" is true
only under the closure discipline.

### 2.2 Subdivision and Small Chains

The engine behind the proof is **barycentric subdivision** $S$, the operator
that chops each singular simplex along its faces -- the face maps
$\iota_i^k$ of Stage 3E compose to produce the subdivision's vertices.
Subdivision is a chain map, $\partial S = S \partial$, and it is chain
homotopic to the identity: there is an operator $T$ with
$$
\partial T + T \partial = S - \mathrm{id}.
$$
Passing to homology kills both composite terms, so $S$ induces the identity:
how finely a cycle is chopped cannot change its class. Iterating $S$ shrinks
the mesh geometrically (each round scales it by at most $\tfrac{2}{3}$ on the
standard simplex), so against any open cover, some iterate lands every simplex
in a single member -- the small-chain lemma. From there, the subcomplex of
cover-small chains has the homology of the full complex, and excision drops
out at the chain level.

### 2.3 The Mayer-Vietoris Sequence

Suppose $X = \operatorname{int} A \cup \operatorname{int} B$ (or $A$, $B$ are
subcomplexes covering $X$). The quotient trick of section 1.2, played on the
decomposition rather than a subspace, gives a short exact sequence
$$0 \to C_n(A \cap B) \xrightarrow{\;\Phi\;} C_n(A) \oplus C_n(B)
\xrightarrow{\;\Psi\;} C_n(X) \to 0
$$
with $\Phi(x) = (i_* x, -j_* x)$ and $\Psi(a, b) = k_*(a) + l_*(b)$; the small
chains of 2.2 identify the last term with the honest complex. The resulting
**Mayer-Vietoris sequence** reads
$$\cdots \to H_n(A \cap B) \to H_n(A) \oplus H_n(B) \to H_n(X)
\xrightarrow{\;\Delta\;} H_{n-1}(A \cap B) \to \cdots
$$
and $\Delta$ has a concrete description: cut a cycle of $X$ into pieces living
in $A$ and in $B$; the two pieces' boundaries differ by a cycle in the
overlap, and that difference is $\Delta$ of the class. Standard application:
cover $S^n$ by the two closed hemispheres; the overlap retracts to
$S^{n-1}$, and exactness alone forces $H_n(S^n) \cong \mathbb{Z}$ -- the
computation 3E reached through regular values now falls out of a diagram.

The sequence carries the names of Vietoris (1927) and Mayer (1929), who ran
covering arguments on homology classes years before chains carried a group
structure; Noether's 1926 reframing is what turned their construction into the
two-minute chase it is today.

### 2.4 Homotopy Invariance, Re-derived

Stage 3E proved that homotopic self-maps of $S^n$ have equal degree by counting
signed preimages and watching critical values. The algebraic route needs no
smoothness at all. Given $f, g: X \to Y$ and a homotopy $F$, triangulate the
prism $\Delta^n \times I$ into $n+1$ simplices -- the same face-combinatorics
as 3E's boundary formula -- and assemble the **prism operator** $P: C_n(X) \to
C_{n+1}(Y)$. Directly from the triangulation:
$$
\partial P + P \partial = g_\sharp - f_\sharp,
$$
a **chain homotopy** between the two induced chain maps. On homology both
composite terms die, so $f_\sharp$ and $g_\sharp$ agree. For a self-map of
$S^n$, the map induced on $H_n(S^n) \cong \mathbb{Z}$ is multiplication by one
integer -- and that integer is precisely 3E's degree. Homotopy invariance of
degree is now a corollary of functoriality plus chain homotopy, with no
regular value in sight. Section 4 completes the bridge.

**Quick check.**
:::note[Quick check]

1. (E) Suppose $\bar{Z} \subset \operatorname{int} A$; name the two open sets whose covering property makes the excision proof run, and why they cover $X$.
2. (M) In $X = [0,1]$, $A = \{0,1\}$, $Z = \{1\}$: locate the points lying in neither covering set, and compute $H_1$ of both pairs to confirm the isomorphism fails.
3. (M) Run Mayer-Vietoris on $S^2$ covered by the two closed hemispheres: list the terms and use exactness to force $H_2(S^2) \cong \mathbb{Z}$.
4. (M) Verify $\operatorname{im} \Phi = \ker \Psi$ for $\Phi(x) = (i_*x, -j_*x)$ and $\Psi(a,b) = k_*(a) + l_*(b)$ at the chain level.
5. (H) Prove the small-chain step: against any open cover of the simplex's image, some iterate of barycentric subdivision places every remaining simplex inside one member.
6. (H) Show that the subdivision operator induces the identity on homology by producing the chain-homotopy identity $\partial T + T \partial = S - \mathrm{id}$ and interpreting it.
7. (M) For $f \simeq g$ via $F$, derive the prism identity $\partial P + P \partial = g_\sharp - f_\sharp$ on a single singular 1-simplex, drawing the two triangles of $\Delta^1 \times I$.
8. (H) Re-derive Stage 3E's homotopy invariance of degree from chain homotopy alone, citing no regular values.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: the equatorial band deformation-retracts to the circle, so the sequence
opens $0 \to 0 \to 0 \to H_2(S^2) \to \mathbb{Z} \to 0$ -- exactness pins the
middle group.

Slot 7: the square $\Delta^1 \times I$ splits into two triangles; write the
boundary of each and watch the interior diagonal cancel -- what remains is
bottom, side walls, and top, matching the two sides of the identity.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The sets are $\operatorname{int} A$ and $X \setminus Z$; they cover
because any point outside both would belong to $\bar{Z}$ while escaping
$\operatorname{int} A$, contradicting the hypothesis -- [compactness](/glossary/) of simplex
images then localizes chains into single members.

**2.** The point $1$ sits in $\bar{Z}$ but outside $\operatorname{int} A =
\emptyset$, so it lies in neither covering set; and the excised pair
$([0,1), \{0\})$ has vanishing $H_1$ while $H_1([0,1], \{0,1\}) \cong
\mathbb{Z}$: no isomorphism, hypothesis violated, theorem saved.

**3.** With both hemispheres contractible and the overlap retracting to
$S^1$, the sequence reads $0 \to 0 \to H_2(S^2) \to \mathbb{Z} \to 0$;
exactness makes the connecting map an isomorphism, and the equator's class is
the generator -- the sphere's homology from a cover, no chains built by hand
(after Hatcher §2.2's sphere computation).

**4.** A pair $(a, b)$ lies in $\ker \Psi$ when $a$ and $b$ restrict equally to
the overlap; but "restrict equally" means $a - b$ comes from a single chain on
$A \cap B$, which is exactly the image of $\Phi$ -- termwise bookkeeping, no
geometry needed.

**5.** Each subdivision round scales the simplex mesh by a bounded factor
below $1$, so after $k$ rounds the mesh tends to $0$; the cover's Lebesgue
number (positive, by compactness) is eventually exceeded, and every simplex of
that iterate fits inside one cover member.

**6.** The standard construction gives $\partial T + T\partial = S -
\mathrm{id}$ with $T$ explicit from the subdivision combinatorics; on homology
both sides' composite terms vanish, so the maps $S_*$ and identity coincide --
chopping is invisible, which is what makes small chains legitimate.

**7.** Decompose the square into two triangles along a diagonal; the boundary
of their sum is bottom edge, two side edges, minus top edge, the diagonal
canceling itself -- reading the pieces as $f_\sharp\sigma$ (bottom),
$g_\sharp\sigma$ (top) and prism faces (sides) reproduces the identity in
degree one.

**8.** Chain-homotopic chain maps induce equal maps on homology; for
$f, g: S^n \to S^n$ homotopic, each induced map on $H_n(S^n) \cong
\mathbb{Z}$ is multiplication by a single integer, and equality of the maps is
equality of the integers -- 3E's degree invariance, now an algebraic
corollary.

The trap is quoting excision as "homology cannot see any deleted set": the
flawed shortcut drops the closure discipline, and the interval-relative-
endpoints counterexample shows the isomorphism genuinely fails once $\bar{Z}$
escapes $\operatorname{int} A$.

</div>
</details>
:::

## 3. Cellular Homology

### 3.1 CW Complexes

A **CW complex** (J.H.C. Whitehead, 1949) is built by attaching cells. Start
with a discrete set $X^0$ of 0-cells; having built the $(n-1)$-skeleton
$X^{n-1}$, attach each $n$-cell $e^n_\alpha$ by an **attaching map**
$\varphi_\alpha: S^{n-1} \to X^{n-1}$, forming
$X^n = X^{n-1} \sqcup_\alpha D^n_\alpha / \sim$, where each boundary point
$x \in S^{n-1}$ is identified with $\varphi_\alpha(x)$. The union of all
skeleta is $X$. The definition asks only that the attaching maps be continuous
-- no smoothness, no embedding -- which is why every space this course cares
about (surfaces, projective spaces, lens spaces, classifying-space skeletons)
carries a natural CW structure with one cell per combinatorial feature.

### 3.2 The Cellular Chain Complex

The cellular groups are relative groups of skeleta:
$$
C_n^{CW}(X) = H_n(X^n, X^{n-1}),
$$
with differential $d_n$ induced by the singular $\partial$.

**Proposition.** $C_n^{CW}(X) \cong \bigoplus_\alpha \mathbb{Z}$, one
generator per $n$-cell.

*Proof sketch.* Excision (section 2!) strips the interior of $X^{n-1}$,
identifying $H_n(X^n, X^{n-1})$ with $\bigoplus_\alpha H_n(D^n, S^{n-1})$,
and the connecting isomorphism of section 1.2 evaluates each summand as
$\mathbb{Z}$, generated by the disk's relative class. $\blacksquare$

This is where relative homology pays its rent: cells *count* the chain groups.
Compare the singular complex, where $C_n$ of any interesting space is free on
uncountably many maps -- for a finite CW complex the cellular groups are
finitely generated free abelian groups, and homology becomes linear algebra.
The price is that $d_n$ is less explicit, and the next theorem is the
conversion table.

### 3.3 The Cellular Boundary Formula

**Theorem (cellular boundary formula).** Under the generator-per-cell
identification,
$$
d_n(e^n_\alpha) = \sum_\beta d_{\alpha\beta}\, e^{n-1}_\beta
$$
where $d_{\alpha\beta}$ is the degree of the composite
$$S^{n-1} \xrightarrow{\;\varphi_\alpha\;} X^{n-1} \xrightarrow{\;q\;}
X^{n-1}/X^{n-2} = \bigvee_\beta S^{n-1}_\beta \xrightarrow{\;q_\beta\;}
S^{n-1},
$$
$q$ collapsing $X^{n-2}$ and $q_\beta$ collapsing all wedge summands except
the $\beta$-th.

Stage 3E's degree theory is the coefficient machine: $d_{\alpha\beta}$ counts,
signed, how often the attaching map of $e^n_\alpha$ wraps the collapsed sphere
around the $\beta$-th $(n-1)$-cell. For a 2-dimensional complex the formula
degenerates into pure bookkeeping: write each 2-cell's attaching word in the
free group on the 1-cells and abelianize -- [exponent](/glossary/) sums become
coefficients. Above dimension 2 there is no word, only the collapse-and-degree
recipe; there is no shortcut around the map $q_\beta \circ \varphi_\alpha$.

### 3.4 Computations

**Spheres.** $S^n$ has one 0-cell and one $n$-cell attached by the constant
map, with no intermediate cells; every cellular differential is zero, so
$H_k(S^n) \cong \mathbb{Z}$ for $k = 0, n$ and vanishes otherwise -- from two
cells.

**Torus.** The standard structure has one 0-cell, two 1-cells $a, b$, and one
2-cell attached along $a b a^{-1} b^{-1}$. Since $d_1 = 0$ (1-cells on a
one-point skeleton have matching endpoints), and the attaching word
abelianizes to $a + b - a - b = 0$, we get $d_2 = 0$ with no degree computed:
$H_2 \cong \mathbb{Z}$, $H_1 \cong \mathbb{Z}^2$, $H_0 \cong \mathbb{Z}$.

**Real projective spaces.** $\mathbb{RP}^n$ has one cell $e^k$ in each
dimension $0 \le k \le n$, and the attaching map of $e^k$ is the 2-fold
covering projection $S^{k-1} \to \mathbb{RP}^{k-1}$. Composing with the
collapse $q: \mathbb{RP}^{k-1} \to \mathbb{RP}^{k-1}/\mathbb{RP}^{k-2} \cong
S^{k-1}$ gives a 2-to-1 map: one sheet wraps once positively, the other once
negatively, with the relative sign set by $k$'s parity. The degree is
$1 + (-1)^k$: zero for $k$ odd, $2$ for $k$ even. Reading off the complex:

- $H_0 \cong \mathbb{Z}$, always.
- For odd $0 < k < n$: $H_k \cong \mathbb{Z}/2$ (kernel everything, image
  $2\mathbb{Z}$ one dimension up).
- For even $0 < k < n$: $H_k = 0$ (the differential $d_k$ is injective).
- Top: $H_n \cong \mathbb{Z}$ when $n$ is odd ($d_n = 0$), $H_n = 0$ when $n$
  is even ($d_n$ multiplies by 2).

So $\mathbb{RP}^2$ has $H_1 \cong \mathbb{Z}/2$, $H_2 = 0$: nonorientability
appears as vanishing top homology, and $\mathbb{RP}^3$ has $H_3 \cong
\mathbb{Z}$ -- orientable, as geometry said it must be.

**Lens spaces (sketch).** The 3-dimensional lens space $L(p, q)$ (Tietze
1908) carries a CW structure with one cell in each dimension $0, 1, 2, 3$:
the 2-cell attaches $p$ times around the single 1-cell, so $d_2$ is
multiplication by $p$, while $d_1 = d_3 = 0$. Hence $H_1 \cong
\mathbb{Z}/p$, $H_2 = 0$, $H_3 \cong \mathbb{Z}$. The sketch stays a sketch
because the parameter $q$ -- which $p$-th root of unity identifies the two
solid tori -- is invisible to homology: separating $L(p,q)$ from $L(p,q')$
needs the fundamental group or the linking form. Homology is the instant but
coarse sieve; cell counts plus a handful of degrees already extract the
torsion.

**Quick check.**
:::note[Quick check]

1. (E) Give a CW structure on $S^n$ with exactly two cells, including the attaching map, and predict the cellular differentials.
2. (M) Compute $H_k(S^2)$ from that structure: verify each cellular differential is zero and read off all three groups.
3. (M) For the torus's 2-cell attached along $a b a^{-1} b^{-1}$, explain why $d_2 = 0$ with no degree computation at all.
4. (H) Prove that the coefficient $d_{\alpha\beta}$ in the cellular boundary formula equals the Stage 3E degree of $q_\beta \circ \varphi_\alpha: S^{n-1} \to S^{n-1}$.
5. (M) Read off the cellular homology of $\mathbb{RP}^3$ in every degree from the differentials $d_1 = 0$, $d_2 = \times 2$, $d_3 = 0$.
6. (H) The attaching map of $e^k$ in $\mathbb{RP}^n$ is the 2-fold covering $S^{k-1} \to \mathbb{RP}^{k-1}$; compute the degree after collapsing $\mathbb{RP}^{k-2}$ and conclude $d_k = 1 + (-1)^k$.
7. (M) For a 3-dimensional lens space with $d_2 = \times p$ and $d_1 = d_3 = 0$, compute $H_1$, $H_2$, $H_3$, and state which construction parameter homology cannot see.
8. (H) Synthesise: why does a finite CW complex reduce homology to finitely many integer matrices, and which section 2 tool licenses the generator-per-cell identification?

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: abelianize the word: $a + b - a - b$; every generator's total exponent
sum is zero -- the dimension-2 bookkeeping makes the differential vanish
before any geometry enters.

Slot 7: the complex reads $0 \to \mathbb{Z} \xrightarrow{0} \mathbb{Z}
\xrightarrow{\times p} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \to 0$; at each
spot take kernel modulo image -- and ask what the letter $q$ was doing in the
construction.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Two cells total: a lone vertex plus a single $n$-disk whose whole
boundary crushes onto it; no $(n-1)$-cell exists anywhere in the skeleton
tower, so the only candidate differential has an empty codomain and every
$d_k$ vanishes before geometry is consulted.

**2.** The chain groups are $\mathbb{Z}, 0, \mathbb{Z}$ in degrees $0, 1, 2$;
both differentials are forced zero -- $d_1$ has zero [domain](/glossary/), $d_2$ has zero
codomain -- so $H_0 \cong \mathbb{Z}$, $H_1 = 0$, $H_2 \cong \mathbb{Z}$.

**3.** In dimension 2 the boundary formula is bookkeeping: abelianize the
attaching word, and $a + b - a - b$ has total exponent zero on every
generator; each coefficient $d_{\alpha\beta}$ is an exponent sum, so the whole
differential is zero with no degree ever computed.

**4.** Under the identification $C_n^{CW} \cong \bigoplus \mathbb{Z}$ via
excision onto the disks (section 3.2), the singular boundary of the relative
class of $e^n_\alpha$ restricts, on the $\beta$-th summand, to the image of
the fundamental class of $S^{n-1}$ under exactly the composite
$q_\beta \circ \varphi_\alpha$ -- whose degree is 3E's invariant, by
definition of the induced map on top homology.

**5.** $H_0 \cong \mathbb{Z}$; $H_1 \cong \mathbb{Z}/2$ (kernel of $d_1 = 0$
modulo image of $d_2 = \times 2$); $H_2 = 0$ ($d_2$ injective); $H_3 \cong
\mathbb{Z}$ ($d_3 = 0$, nothing above) -- $\mathbb{RP}^3$ is orientable, the
top class survives.

**6.** The collapse $q$ pinches the skeleton to the wedge of spheres and
$q_\beta \circ \varphi_\alpha$ is 2-to-1: both sheets are homeomorphisms onto
the target minus a point, one preserving and one reversing orientation once
the parity of $k$ is fixed, so the signed preimage count is $1 + (-1)^k$ --
zero when $k$ is odd, $2$ when $k$ is even (after Hatcher §2.4's leading
example).

**7.** $H_1 \cong \mathbb{Z}/p$ (image of $d_2$ is $p\mathbb{Z}$), $H_2 = 0$
($d_2$ injective), $H_3 \cong \mathbb{Z}$ ($d_3 = 0$); the invisible parameter
is $q$, the choice of identifying root of unity, which no homology group
detects -- finer invariants are needed.

**8.** Each $C_n^{CW}$ is finitely generated free with [rank](/glossary/) the $n$-cell
count, and $d_n$ is the integer [matrix](/glossary/) of degrees $d_{\alpha\beta}$; the
identification of cells with generators is licensed by excision plus the
$(D^n, S^{n-1})$ connecting isomorphism of section 1 -- homology becomes
Smith normal form on finitely many matrices.

The trap is reading the attaching word's abelianization as the cellular
boundary in every dimension: tempting, but the word recipe is a dimension-2
accident -- above it, the coefficient is the degree of a collapsed attaching
map, and skipping the collapse miscounts signs.

</div>
</details>
:::

## 4. Euler Characteristic, Surfaces, and the Bridge Back

### 4.1 Euler Characteristic as Alternating Betti Sum

Euler's polyhedron formula (presented to the Petersburg Academy, 1750-1752)
asserted $V - E + F = 2$ for convex polyhedra; a note of Descartes from around
1639, resurfacing in 1860, carries the same count unpublished. Poincaré's
*Analysis Situs* (1895) recast the alternating count homologically.

**Theorem (Euler-Poincaré).** For a finite CW complex,
$$\chi \;=\; \sum_k (-1)^k c_k \;=\; \sum_k (-1)^k b_k, \qquad b_k =
\operatorname{rank} H_k(X; \mathbb{Z}).
$$

*Proof.* Rank-nullity on $d_n: C_n \to C_{n-1}$ gives $\operatorname{rank}
C_n = \operatorname{rank} \ker d_n + \operatorname{rank} \operatorname{im}
d_n$, and $\operatorname{rank} \ker d_n = \operatorname{rank}
\operatorname{im} d_{n+1} + b_n$. Substituting and alternating over $k$, the
image terms cancel in pairs, leaving only the Betti sum. $\blacksquare$

The theorem is the reason cellular homology is *the* computational form: cell
counts are visible on the construction, and the alternating sum of ranks
needs no generator of any homology group. Torus: $\chi = 1 - 2 + 1 = 0$.
Genus-$g$ surface: $\chi = 2 - 2g$. Sphere: $\chi = 2$.

### 4.2 The Surface Classification Table

The classification theorem (Möbius 1863; modern form via connected sums):
every closed connected surface is homeomorphic to exactly one orientable
surface $\Sigma_g$ ($g \geq 0$) or one nonorientable surface $N_k$, the
connected sum of $k$ copies of $\mathbb{RP}^2$ ($k \geq 1$). Cellular
homology reads the whole table off. For $N_k$, one 0-cell, $k$ 1-cells
$a_1, \ldots, a_k$, and one 2-cell attached along $a_1^2 \cdots a_k^2$: the
differential sends the 2-cell to $2(a_1 + \cdots + a_k)$, and Smith normal
form extracts $H_1 \cong \mathbb{Z}^{k-1} \oplus \mathbb{Z}/2$.

<div class="table-wrap">

| Surface | $H_0$ | $H_1$ | $H_2$ | $\chi$ |
|---------|-------|-------|-------|--------|
| $S^2$ | $\mathbb{Z}$ | $0$ | $\mathbb{Z}$ | $2$ |
| $\Sigma_g$, $g \geq 1$ | $\mathbb{Z}$ | $\mathbb{Z}^{2g}$ | $\mathbb{Z}$ | $2 - 2g$ |
| $\mathbb{RP}^2 = N_1$ | $\mathbb{Z}$ | $\mathbb{Z}/2$ | $0$ | $1$ |
| Klein bottle $= N_2$ | $\mathbb{Z}$ | $\mathbb{Z} \oplus \mathbb{Z}/2$ | $0$ | $0$ |
| $N_k$, $k \geq 1$ | $\mathbb{Z}$ | $\mathbb{Z}^{k-1} \oplus \mathbb{Z}/2$ | $0$ | $2 - k$ |

</div>

Reading the table: $H_2 \cong \mathbb{Z}$ detects orientability; the free rank
of $H_1$ reads the genus ($2g$ orientable, $k - 1$ nonorientable); the
$\mathbb{Z}/2$ summand stamps every nonorientable surface. Homology here is
complete: the triple ($H_2$, rank and torsion of $H_1$) separates every closed
surface -- but no single column does. The torus and the Klein bottle share
$\chi = 0$; only the torsion summand tells them apart.

### 4.3 Degree as the Shadow of $H_n$

Stage 3E defined $\deg(f)$ for smooth maps $S^n \to S^n$ by counting signed
preimages of a regular value. Homology says what that count *is*: $H_n(S^n)
\cong \mathbb{Z}$ is generated by the fundamental class $[S^n]$, and any
continuous $f$ induces $f_*[S^n] = m\,[S^n]$ for an integer $m$; for smooth
$f$, $m$ equals the 3E degree -- the analytic count is the coordinate of the
homological map. Three 3E facts become one-liners:

- **Multiplicativity.** $(f \circ g)_* = f_* \circ g_*$, so
  $\deg(f \circ g) = \deg(f)\deg(g)$ is functoriality, not a Jacobian
  computation.
- **Homotopy invariance.** Chain homotopy (section 2.4) makes $f_* = g_*$ for
  $f \simeq g$; no critical values are touched.
- **Surjectivity.** A non-surjective map factors through $S^n \setminus
  \{\mathrm{pt}\} \approx \mathbb{R}^n$, contractible, hence induces zero on
  $H_n$; nonzero degree forces surjectivity.

And the topological FTA of 3E re-reads cleanly: its only input was the
vanishing of $H_2$ on the punctured plane -- one exact-sequence line in the
language this chapter standardized. Degree theory was never a separate
subject; it was $H_n$ measured one dimension down.

### 4.4 The Eilenberg-Steenrod Axioms

What *is* homology, now that we have three constructions (singular, cellular,
via covers)? Eilenberg and Steenrod (1945 announcement; *Foundations of
Algebraic [Topology](/glossary/)*, 1952) answered by axiomatizing: a (ordinary) homology
theory is a sequence of functors $h_n$ from pairs of spaces to abelian
groups, equipped with natural maps, satisfying the homotopy axiom ($f \simeq g$
induce equal maps), the exactness axiom (a long exact sequence of every pair
with connecting morphism), the excision axiom (section 2's theorem, promoted
to a requirement), and the **dimension axiom** ($h_n(\mathrm{pt}) = 0$ for $n
\neq 0$). Their uniqueness theorem: two such theories with isomorphic
$h_0(\mathrm{pt})$ agree on all pairs of finite CW complexes. The purchase is
immediate -- cellular homology satisfies the axioms with the same coefficient
group as singular homology, so every computation in section 3 is a theorem
about the singular groups 3E built; any candidate new theory is verified by
five checkable properties; and dropping the dimension axiom opens generalized
homology (K-theory, bordism, stable homotopy), the treaty that organized
algebraic topology after 1945.

**Quick check.**
:::note[Quick check]

1. (E) For a finite CW complex, define $\chi$ as the alternating cell count and compute it for the torus's standard structure.
2. (M) Prove the telescoping step of the Euler-Poincaré theorem: show the image-rank terms cancel when $\sum (-1)^n \operatorname{rank} C_n$ is expanded via rank-nullity.
3. (M) Check $\chi = 2 - 2g$ for the genus-2 surface from its cell counts $1, 4, 1$, and confirm the same number from its Betti table $b_0 = 1$, $b_1 = 4$, $b_2 = 1$.
4. (H) Decide whether $H_1 \cong \mathbb{Z}^4$ pins down a closed surface, and identify the extra computation separating the genus-2 surface from the nonorientable surface with $H_1 \cong \mathbb{Z}^4 \oplus \mathbb{Z}/2$.
5. (M) Compute the Klein bottle's cellular homology given that $d_2$ sends its 2-cell to $2a$, and its $\chi$, then contrast with the torus.
6. (H) Explain why 3E's degree is the coordinate of $f_*$ on the generator of $H_n(S^n)$, and why multiplicativity of degree becomes a one-line functoriality statement.
7. (H) Give the homology-only argument that a map $S^n \to S^n$ of nonzero degree is surjective, and note which analytic ingredient of 3E's proof becomes unnecessary.
8. (H) State the Eilenberg-Steenrod dimension axiom, and explain what the uniqueness theorem buys for the cellular-versus-singular question.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: with both differentials zero the chain ranks are already the Betti
numbers -- $1 - 4 + 1$ twice over, once on cells, once on homology.

Slot 7: a map missing a point factors through $S^n$ minus that point, which is
homeomorphic to $\mathbb{R}^n$ -- ask what any map out of a contractible space
does to a homology class.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\chi = \sum_k (-1)^k c_k$ with $c_k$ the number of $k$-cells; the
torus's structure has $1, 2, 1$ cells, so $\chi = 1 - 2 + 1 = 0$ -- the
alternating count of the construction, before any homology group is formed.

**2.** Rank-nullity splits $\operatorname{rank} C_n$ into kernel plus image of
$d_n$, and the kernel further into image of $d_{n+1}$ plus the Betti number;
in the alternating sum each image term appears once with sign $(-1)^n$ and
once with sign $(-1)^{n+1}$, so all of them cancel in adjacent pairs.

**3.** Cells $1 - 4 + 1 = -1 = 2 - 4$; since both cellular differentials
vanish for the genus-2 attaching word (abelianized to zero), the Betti numbers
are $1, 4, 1$ and the alternating sum repeats $-1$ -- the theorem's content is
that these two counts agree without computing generators.

**4.** It does not pin it down uniquely: the genus-2 orientable surface has
$H_1 \cong \mathbb{Z}^4$, but so does the free part of the nonorientable
$N_5$'s homology; the separator is torsion plus top homology -- $N_5$ carries
a $\mathbb{Z}/2$ summand and $H_2 = 0$, while $\Sigma_2$ has $H_2 \cong
\mathbb{Z}$ and no torsion.

**5.** With $d_2: \mathbb{Z} \to \mathbb{Z}^2$ hitting $2a$: $H_2 = 0$,
$H_1 \cong \mathbb{Z} \oplus \mathbb{Z}/2$, $H_0 \cong \mathbb{Z}$, and
$\chi = 1 - 2 + 1 = 0$ -- identical Euler characteristic to the torus, but the
torsion summand is the bottle's signature and the torus has none.

**6.** $H_n(S^n) \cong \mathbb{Z}$ has the generator $[S^n]$, and
$f_*[S^n]$ must be an [integral](/glossary/) multiple $m[S^n]$; that $m$ coincides with
3E's signed preimage count for smooth $f$, and $\deg(f \circ g) =
\deg(f)\deg(g)$ reads directly off $(f \circ g)_* = f_* \circ g_*$ -- no
determinants, no regular values.

**7.** If $y$ is missed, $f$ factors through $S^n \setminus \{y\} \approx
\mathbb{R}^n$, whose $H_n$ vanishes; the factored map induces zero on $H_n$,
so $m = 0$ -- and the analytic ingredient retired is the regular-value
machinery entirely (the argument appears after Eilenberg-Steenrod's 1952
treatment as the model of axiomatic payoff).

**8.** The dimension axiom demands $h_n(\mathrm{pt}) = 0$ for $n \neq 0$;
uniqueness says two axioms-satisfying theories with isomorphic
$h_0(\mathrm{pt})$ agree on finite CW pairs -- so cellular homology, verified
axiom by axiom against singular homology's coefficient group, *is* singular
homology there, and every section 3 computation transfers.

The trap is trusting the Euler characteristic to fingerprint a surface: the
torus and the Klein bottle share $\chi = 0$, and the mistake is reading one
invariant as the whole classification instead of also reading the torsion
summand of $H_1$.

</div>
</details>
:::

## Stage Gate

- $H_n(X, A)$ defined by chains modulo $A$, with the long exact sequence of a
  pair and the connecting homomorphism constructed and checked well-defined.
- Reduced homology $\widetilde{H}_0 \cong \mathbb{Z}^{c-1}$ and
  $H_n(X, x_0) \cong \widetilde{H}_n(X)$ proved from exactness.
- Excision stated with the closure hypothesis, the counterexample
  $([0,1], \{0,1\})$ computed, and Mayer-Vietoris applied to $S^n$.
- Homotopy invariance re-derived from the prism identity
  $\partial P + P \partial = g_\sharp - f_\sharp$.
- Cellular homology computed for $S^n$, $T^2$, $\mathbb{RP}^n$, and $L(p,q)$
  via the boundary formula $d_{\alpha\beta} = \deg(q_\beta \circ
  \varphi_\alpha)$.
- Euler characteristic proved equal to the alternating Betti sum; the closed
  surface table derived and read.

## Problems

The stage gate is passed when all six items are verified and the QC ladders
are completed with scores above the passing threshold. For deeper practice:
compute $H_*(\Sigma_g)$ from the single-2-cell structure, run Mayer-Vietoris
on $\mathbb{RP}^2 \# T^2$, and trace where the classification table's $\chi$
column forces nonorientability.

## Where to Go Next

Stage 3F completes the Hatcher chapter 2 toolkit: relative groups, excision,
and cellular computation now make homology a working instrument rather than a
definition. The natural continuation is cohomology (Hatcher chapter 3): the
same chain complexes read in the other direction, cup products, and Poincaré
duality -- where the surface table of section 4.2 becomes the intersection
pairing on $H_1$, and the degree of section 4.3 reappears as evaluation of a
top class on a fundamental class.
