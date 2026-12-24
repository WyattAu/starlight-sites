---
date: 2026-12-17T00:00:00+00:00
title: "Level 1E: Category Theory – Limits, Adjoints, and Sheaves"
description: "Graduate category theory following Mac Lane's chapters 3–5: limits and colimits as universal cones, adjunctions and the adjoint functor theorems, and sheaves – the machinery that assembles local data into global objects and explains why the right constructions exist."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Level 1E: Category Theory", "url": "https://mathematics.wyattau.com/17-core-course/1e-category-theory"}]
}
</script>

**The Defect.** Stage 1A ([Level 1A: Categories](/17-core-course/1a-categories/))
handed you the vocabulary – objects, arrows, functors, natural transformations –
but not yet the *theorems*. With vocabulary alone you can name the product of
two groups; you cannot say what makes it "the" product, you cannot predict when
a construction like the free group exists, and you cannot explain how the local
data of a [topology](/glossary/) (a [function](/glossary/) on each patch, agreeing on overlaps) becomes a
global object. Element-wise definitions cannot cross these bridges, because
elements [mean](/glossary/) something different in each category. What is needed is a theory
of constructions judged purely by the arrows in and out of them.

**The One-Line Reveal.** Every construction in this chapter is an object that is
first or last in some competition: a [limit](/glossary/) is *last* (terminal) among cones, a
colimit is *first* (initial) among cocones, a left adjoint exists exactly when
a certain comma category has a first object, and a sheaf is a presheaf on which
every cover's matching families assemble uniquely – four competitions, one
script: guess the candidates, order them by a universal factoring property,
prove the extremal one exists.

**History.** Limits, colimits, and adjunctions were isolated together by
F. W. Kan in his 1958 paper *Adjoint Functors*, though the instances were old:
Bourbaki's 1948 note on "structures universelles" circled the pattern without
the language, and free groups went back to Walther von Dyck in 1882. Existence
theorems for adjoints are Peter Freyd's, from his 1960 Princeton thesis and the
1964 book *Abelian Categories*: the General and Special Adjoint Functor
Theorems. Stone-Čech compactification predates the language – Marshall Stone
1937, Eduard Čech 1937 – and only later was seen as an adjoint. Sheaves were
born in a prisoner-of-war camp: Jean Leray, interned at Oflag XVII-A from
1940, refused to work on applied mathematics and invented sheaf theory and
spectral sequences there instead, publishing in 1945–46; Henri Cartan's
seminar (1948–49) systematised the definition, Alexander Grothendieck's 1957
Tôhoku paper recast it in abelian categories, and Grothendieck's sites
(circa 1962–64, SGA 4) carried it to geometries with no points at all.

## 1. Limits and Colimits

Fix a small category $\mathcal{J}$ (the *shape*: its objects and arrows encode
the diagram's pattern) and a functor $F: \mathcal{J} \to \mathcal{C}$ (the
*diagram*: the actual objects and maps of $\mathcal{C}$ laid out in that
pattern).

**Definition 1.1.** A **cone** over $F$ is an object $V$ of $\mathcal{C}$ (the
*apex*) together with a morphism $\lambda_j: V \to Fj$ for every object $j$ of
$\mathcal{J}$ (the *legs*), such that for every arrow $u: i \to j$ of
$\mathcal{J}$,

$$
F u \circ \lambda_i \;=\; \lambda_j .
$$

A **morphism of cones** from $(V, \lambda)$ to $(V', \lambda')$ is a map
$h: V \to V'$ with $\lambda'_j \circ h = \lambda_j$ for all $j$. Cones and
their morphisms form a category; a **limit** of $F$ is a *terminal* object of
it. Dually, a **cocone** under $F$ has legs $Fj \to V$ and a **colimit** of
$F$ is an *initial* object of the category of cocones.

So "the limit" is not a formula: it is whichever cone every other cone factors
through, uniquely. Concretely, $V \mapsto \{\text{cones over } F \text{ with
apex } V\}$ is a functor in $V$, and the limit $L$ represents it:

$$
\operatorname{Hom}_{\mathcal{C}}(V, L) \;\cong\; \operatorname{Cone}(V, F)
\qquad \text{(naturally in } V\text{).}
$$

**Proposition 1.2.** Any two limits of one diagram are isomorphic through a
unique isomorphism compatible with the legs.

**Proof.** Terminality of each limit makes the mutual factoring maps exist.
Compose them one way: a cone endomorphism of the first limit. A terminal
object admits exactly one endomorphism, and the identity is one, so the
composite is $\mathrm{id}$. The other composite is the identity likewise.
$\blacksquare$

**Standard shapes.** The shape $\mathcal{J}$ determines the construction:

<div class="table-wrap">

| Shape $\mathcal{J}$ | Limit | Colimit |
|---|---|---|
| discrete (no arrows) | product $\prod_j Fj$ | coproduct $\coprod_j Fj$ |
| $\bullet \rightrightarrows \bullet$ | equaliser | coequaliser |
| $\bullet \to \bullet \leftarrow \bullet$ | pullback (fibre product) | pushout (amalgamated sum) |
| empty | terminal object $1$ | initial object $\emptyset$ |

</div>

**Instances.** In $\mathbf{Set}$: the equaliser of $f, g: A \to B$ is
$E = \{a \in A : f(a) = g(a)\}$; the pullback of $f: A \to C$ and $g: B \to C$
is $\{(a, b) : f(a) = g(b)\}$; the coequaliser quotients $B$ by the finest
equivalence relation with $f(a) \sim g(a)$ for all $a$. In $\mathbf{Grp}$:
products and equalisers are the set-level ones carrying group structure; the
coproduct is the *free product* $G * H$ (reduced words alternating letters
from $G$ and $H$); the coequaliser quotients by the normal closure of
$\{f(a)\, g(a)^{-1}\}$ (normality forced, since quotients must be groups);
and the trivial group is both initial and terminal – $\mathbf{Grp}$ has a
zero object. In $\mathbf{Top}$: limits carry the coarsest topology making the
legs continuous (products, subspaces); colimits carry the finest topology
(disjoint unions, quotients). In $\mathbf{Vect}_k$: finite products and
coproducts coincide as the direct sum; for infinite index sets the product is
all families of vectors and the coproduct the direct sum inside it.

**Quick check.**

:::note[Quick check]

1. (E) State the full data of a cone over a diagram $F: \mathcal{J} \to \mathcal{C}$: its apex, its legs, and the commutativity each arrow of the shape imposes.
2. (M) Compute the pullback in $\mathbf{Set}$ of $f$ and $g$, where $f: \{p, q\} \to \{x, y\}$ sends $p \mapsto x$, $q \mapsto y$ and $g: \{r\} \to \{x, y\}$ sends $r \mapsto x$: list its elements.
3. (M) Decide where the naive shortcut fails: why is the bare product $A \times B$ never the pullback of $A \to C \leftarrow B$ once $C$ has at least two elements, and which single condition is missing?
4. (H) Prove the small step: a terminal object admits no endomorphism except the identity, and conclude from this that two limits of one diagram are canonically isomorphic by mutually factoring.
5. (H) Explain why "terminal among cones" works as a definition rather than notation: what can one verify about a candidate limit without ever touching elements?
6. (M) Compute the coequaliser in $\mathbf{Set}$ of the pair $f, g: \{1, 2, 3\} \to \{a, b, c, d\}$ given by $f(1) = f(2) = a$, $f(3) = b$, $g(1) = a$, $g(2) = c$, $g(3) = d$: name the merged pairs and the quotient's elements.
7. (H) Diagnose the flawed claim that the coproduct $C_2 * C_2$ of two copies of $C_2$ "might as well be $C_2 \times C_2$, since both receive the two injections", using the injections of the two generators as distinct transpositions of $S_3$.
8. (H) Synthesise: in $\mathbf{Vect}_k$, why do finite products and finite coproducts coincide as the direct sum, and compute what distinguishes $\prod_{n \in \mathbb{N}} k$ from $\bigoplus_{n \in \mathbb{N}} k$.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: chase the composite the two universal properties hand you around the
square; then ask what terminality permits as a self-map before counting any
elements.

Slot 8: compare which arrows the product receives from each factor against
which arrows the coproduct must send out; the size of a [vector](/glossary/)'s support is
the hinge.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** A cone is an apex object $V$ plus one leg $V \to Fj$ per object $j$ of
the shape, such that for each shape-arrow $u: i \to j$ the triangle closes:
leg $i$ followed by $Fu$ equals leg $j$. The legs are candidate coordinates,
and the closed triangles say those coordinates respect every arrow the
diagram lays down.

**2.** The fibre product keeps exactly the pairs whose images meet in the
middle object. Here $f(p) = x = g(r)$ qualifies, while $f(q) = y \neq x$
fails, so the answer is the singleton $\{(p, r)\}$ with its two projections:
four candidate pairs cut down to one by the agreement demand.

**3.** Coordinates alone know nothing of the middle object: nothing in $A
\times B$ forces $f \pi_1$ and $g \pi_2$ to land together, so both $(p, r)$
and mismatched pairs sit inside it indifferently. The absent requirement is
that equality $f a = g b$; imposing it and then checking the induced
universal factoring upgrades the product to the pullback.

**4.** If $t: L \to L$ is a morphism of the limit cone with itself, terminality
offers precisely one such morphism, and $\mathrm{id}_L$ is one, so $t =
\mathrm{id}$. Given two limits $L, L'$, their universal properties exchange
maps in both directions; each round trip is a self-morphism of a terminal
cone, hence an identity, so the exchange is an isomorphism, unique because
terminality fixes it.

**5.** Terminality is checked by pure bookkeeping of factorisations: given a
candidate, one asks only whether every other cone reaches it through exactly
one map. No elements, no underlying sets, no case analysis – which is why
the same sentence defines the limit in $\mathbf{Grp}$, $\mathbf{Top}$, or a
sheaf category, where "element" means something different or nothing.

**6.** Coequalising merges the paired images: from element $2$, $a$ ties to
$c$; from $3$, $b$ ties to $d$; element $1$ adds nothing since $a \sim a$.
So the quotient of $\{a, b, c, d\}$ has two classes, $\{a, c\}$ and $\{b,
d\}$, and the class map out of the target is the first among maps on which
$f$ and $g$ take equal values.

**7.** The universal property is the executioner. Had the coproduct been
$C_2 \times C_2$, an abelian host, then any pair of injections into any
group would force commuting images, because every such pair would factor
through the product's commuting coordinates. But the two generators inject
as the transpositions $(12)$ and $(23)$ of $S_3$, and their products in the
two orders differ, $((12)(23) = (123)$ versus $(23)(12) = (132))$: no
abelian object can carry the coproduct's role, and the reduced-word free
product does.

**8.** For a finite family, inclusion into coordinates and reading off
coordinates are both available on the direct sum: the first makes it a
coproduct, the second a product, so one object serves both roles. In infinite
families the roles split: $\prod_n k$ holds every [sequence](/glossary/), while $\bigoplus_n
k$ holds only those with finite support, and the natural comparison is
injective but misses sequences like $(1, 1, 1, \dots)$.

The trap is treating coordinates as the whole story: the tempting shortcut of
item 3 stops at the product and christens it the pullback, the naive reading
of item 7 assumes a shared universal diagram forces a shared carrier, and both
mistakes skip the same duty -- exhibiting the unique factorisation that makes
a cone last or a cocone first.

</div>
</details>

:::

## 2. Complete Categories: Assembling Every Limit

**Definition 2.1.** A category is **complete** if every small diagram in it
admits a limit, and **cocomplete** if every small diagram admits a colimit.
("Small" = the shape $\mathcal{J}$ has a set of objects and a set of arrows;
size matters, as item 7 below shows.)

Assembling arbitrary limits from scratch looks hopeless, but two shapes
suffice to build all of them.

**Theorem 2.2 (assembly).** If $\mathcal{C}$ has all small products and all
equalisers, then $\mathcal{C}$ is complete.

**Proof.** Let $F: \mathcal{J} \to \mathcal{C}$ with $\mathcal{J}$ small. Form
two products: $A = \prod_{j \in \mathrm{ob}\mathcal{J}} Fj$ and $B = \prod_{u
\in \mathrm{arr}\mathcal{J}} F(\mathrm{cod}\,u)$, both existing since
$\mathcal{J}$ has set-many objects and arrows. Define $\alpha, \beta: A \to B$
coordinatewise: the $u$-component of $\alpha$ (for $u: i \to j$) is $Fu \circ
\pi_i$, and the $u$-component of $\beta$ is $\pi_j$. Let $E \xrightarrow{e} A$
be the equaliser of $\alpha, \beta$. Declare $\lambda_j := \pi_j \circ e: E
\to Fj$. For $u: i \to j$, the $u$-component of $\alpha e$ and $\beta e$ agree,
which reads $Fu \lambda_i = \lambda_j$: a cone. Any cone $(V, \mu)$ assembles
its legs into one map $m: V \to A$; the cone identities say $\alpha m = \beta
m$, so $m$ factors uniquely through $e$, and that factorisation is exactly the
unique cone morphism $(V, \mu) \to (E, \lambda)$. Terminality follows.
$\blacksquare$

**Corollary 2.3.** Pullbacks are assembled from one product and one equaliser:
the pullback of $f: A \to C$ and $g: B \to C$ is the equaliser of $f \circ
\pi_1$ and $g \circ \pi_2$ on $A \times B$. Likewise the terminal object is
the empty product. So *finite* products plus equalisers give all finite
limits.

Dually, all small colimits follow from coproducts plus coequalisers (reverse
every arrow in the proof: the coequaliser of two maps *into*
$\coprod_{u} F(\mathrm{dom}\,u)$ initialises all cocones).

**Examples.** $\mathbf{Set}$, $\mathbf{Grp}$, $\mathbf{Top}$, $\mathbf{Vect}_k$
and $\mathbf{Cat}$ are complete and cocomplete: Section 1 exhibited the
pieces, and the assembly theorem glues them. A counterexample: $\mathbf{Field}$
(fields with homomorphisms preserving $1$) is not complete, because a field
homomorphism is injective (its kernel is an ideal and $1 \neq 0$ in the
[domain](/glossary/)), so a terminal field would receive injections from $\mathbb{F}_2$ and
from $\mathbb{F}_3$, forcing its characteristic to be both $2$ and $3$.

A preview of Section 3: any functor that is a *right adjoint* automatically
preserves limits – which is why the forgetful functor $\mathbf{Grp} \to
\mathbf{Set}$ carries group-theoretic limits to set-theoretic ones, matching
the concrete instances above.

**Quick check.**

:::note[Quick check]

1. (E) State what "complete" and "cocomplete" assert about a category, and name the two limit shapes whose prior existence the assembly theorem demands.
2. (M) Compute the empty limit: decide what a map into $\prod_{j \in \varnothing} X_j$ must provide, and thereby identify the terminal objects of $\mathbf{Set}$, $\mathbf{Grp}$, and $\mathbf{Top}$.
3. (M) Construct the pair of maps of the assembly theorem for a small diagram $F$: write each coordinate of the two maps $\prod_{j} Fj \rightrightarrows \prod_{u: i \to j} F(\mathrm{cod}\,u)$, and say why the two codomains are honest objects of $\mathcal{C}$.
4. (H) Prove the assembly step: show the equaliser of item 3's pair underlies a cone over $F$, and that any cone's legs merge into a single map into the big product that equalises the pair.
5. (M) Decide by computation whether $\mathbf{Field}$ is complete: chase the candidate terminal object through injections from $\mathbb{F}_2$ and $\mathbb{F}_3$ and report the contradiction in their characteristics.
6. (M) Reduce a shape: express the pullback of $f: A \to C$ and $g: B \to C$ as an equaliser on $A \times B$, then run it on $A = \{p, q\}$, $B = \{r\}$, $C = \{x, y\}$ with $f(p) = x$, $f(q) = y$, $g(r) = x$.
7. (H) Explain where smallness enters the proof: what would break if the shape had a proper class of arrows, and why do "all small limits" and "all limits" come apart for large categories?
8. (H) Synthesise the dual: reverse every arrow of the assembly argument to obtain all colimits from coproducts and coequalisers, and conclude which of $\mathbf{Set}$, $\mathbf{Top}$, $\mathbf{Vect}_k$ are cocomplete, flagging the one whose coproduct is not a plain disjoint union.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: read the legs of an arbitrary cone as one coordinate tuple into the
big product; the cone triangles are exactly the statement that this tuple
equalises the two assembled maps.

Slot 8: in $\mathbf{Set}$ first, a disjoint union with one leg per summand is
first among objects receiving all summands; then ask which quotient
construction plays the coequaliser's part.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Complete: every diagram of small shape in the category has a limit;
cocomplete: every small-shaped diagram has a colimit. The assembly result
allows checking both claims on two generators only -- all small products
together with all equalisers already manufacture every small limit, so no
other shape needs separate verification.

**2.** A map into the empty product must supply a coordinate for each of no
indices: exactly one such map exists from every object, and that is
terminality. Hence the empty product is the terminal object: a singleton set,
the one-element group, the one-point space -- each with its unique map in.

**3.** For $u: i \to j$, one map carries the $u$-coordinate of an element of
$A = \prod_j Fj$ to its $Fu \pi_i$-component and the other to its $\pi_j$
component. The common codomain is the product indexed by the arrows of the
shape, a set-indexed family by smallness, so the product hypothesis covers
it.

**4.** A tuple in the equaliser has matching $u$-coordinates both ways:
$Fu \pi_i e = \pi_j e$ for every $u: i \to j$, which is verbatim the cone law
for the restricted projections. Given any cone, its legs merge into one map
into $A$; the cone laws make that map equalise the pair, so the equaliser's
universality yields the one and only factoring through $E$ (the assembly,
after Mac Lane, Categories for the Working Mathematician V.2).

**5.** Field maps preserve $1$, hence are injective, since a kernel would be
an ideal and the whole field is excluded ($1 \neq 0$). A terminal field $T$
then receives injections $\mathbb{F}_2 \to T$ and $\mathbb{F}_3 \to T$: the
first pins $T$'s characteristic at $2$, the second at $3$. No field carries
both, so no terminal object exists and completeness fails outright.

**6.** Equalise $f \pi_1$ against $g \pi_2$ on $A \times B$: surviving pairs
are those with $f a = g b$, the fibre product. On the given data, $(p, r)$
passes since both sides give $x$; $(q, r)$ fails since $y$ does not equal
$x$. The equaliser is a single element, so the pullback degenerates to one
point.

**7.** The proof builds $\prod_{j \in \mathrm{ob}\mathcal{J}} Fj$ and
$\prod_{u \in \mathrm{arr}\mathcal{J}} F(\mathrm{cod}\,u)$, and a product
indexed by a proper class is not licensed: the hypothesis grants only
set-indexed products. A class-sized shape therefore has no raw material, and
categories admitting class-indexed products are rare, special structures
rather than the rule.

**8.** Flip every arrow: the colimit of $F$ is the coequaliser of two maps
into $\coprod_{u} F(\mathrm{dom}\,u) \to \coprod_j Fj$, one pairing along
$Fu$, one forgetting, and its quotient object is first among all cocones.
$\mathbf{Set}$ and $\mathbf{Top}$ are cocomplete by disjoint unions and
quotients; $\mathbf{Vect}_k$ is cocomplete via the direct sum, whose algebra
identifies the summands' operations rather than merely juxtaposing their
points.

The trap is assuming completeness is an all-or-nothing privilege: the tempting
audit stops after checking products, the flawed reading of item 5 takes
terminality for granted, and the naive move in item 7 indexes products by
classes as if the licence were unlimited -- each shape owed a limit must be
assembled or exhibited, never presumed.

</div>
</details>

:::

## 3. Adjunctions

Limits answer "what is the best cone"; adjunctions answer a different
question: when do two functors, built for different worlds, translate each
other's problems perfectly?

**Definition 3.1.** Let $F: \mathcal{C} \to \mathcal{D}$ and $G: \mathcal{D}
\to \mathcal{C}$ be functors. An **adjunction** $F \dashv G$ is a bijection

$$
\varphi_{X, Y}: \operatorname{Hom}_{\mathcal{D}}(F X, Y) \;\cong\;
\operatorname{Hom}_{\mathcal{C}}(X, G Y),
$$

natural in $X$ and in $Y$. One says $F$ is **left adjoint** to $G$, and $G$
**right adjoint** to $F$.

The bijection has two distinguished elements. Transporting $\mathrm{id}_{F X}$
from left to right gives the **unit** $\eta_X: X \to G F X$; transporting
$\mathrm{id}_{G Y}$ right to left gives the **counit** $\varepsilon_Y: F G Y
\to Y$. Naturality makes $\eta$ and $\varepsilon$ natural transformations
$\mathrm{Id} \to G F$ and $F G \to \mathrm{Id}$, and the definitions force the
**triangle identities**:

$$
G \varepsilon \circ \eta G = \mathrm{id}_G,
\qquad
\varepsilon F \circ F \eta = \mathrm{id}_F .
$$

Conversely, a pair of natural transformations satisfying the triangles
reconstructs the bijection (transpose $h: F X \to Y$ to $G h \circ \eta_X$,
and $k: X \to G Y$ to $\varepsilon_Y \circ F k$), so the three packages –
bijection, unit/counit with triangles, or the unit alone being universal –
are equivalent definitions.

**Examples.**

- **Free–forgetful.** $U: \mathbf{Grp} \to \mathbf{Set}$ with the free group
  functor $F$: homomorphisms $F X \to H$ are exactly functions $X \to U H$
  (assign generators freely). The same holds for monoids, $k$-modules,
  $k$-algebras. The unit inserts generators; the counit evaluates a formal
  word of group-letters in the target group.
- **Currying.** In $\mathbf{Set}$, for fixed $A$: $- \times A \dashv (-)^A$,
  since functions $X \times A \to Y$ correspond to functions $X \to Y^A$.
  The idea predates the language – Schönfinkel (1924) did it before Curry.
- **Galois connections.** Between posets $P, Q$ (arrows = $\leq$, hom-sets
  thin), an adjunction $f \dashv g$ with $f: P \to Q$, $g: Q \to P$ reads
  $f p \leq q \iff p \leq g q$. Ore named these "Galois connexions" in 1944.
  Instance from Stage 2A: on a topological space, closure is left adjoint to
  the inclusion of closed sets ($\overline{A} \subseteq B$ iff $A \subseteq B$
  for $B$ closed), interior right adjoint to the inclusion of open sets.
- **Stone-Čech (previewed).** $\beta: \mathbf{Top} \to \mathbf{CHaus}$, left
  adjoint to the inclusion – built in Section 4.

**Proposition 3.2 (adjoints determine each other).** If $G, G'$ are both
right adjoint to $F$, then $G \cong G'$ by a canonical natural isomorphism.

**Proof.** Each adjunction identifies $\operatorname{Hom}_{\mathcal{C}}(X, G Y)
\cong \operatorname{Hom}_{\mathcal{D}}(F X, Y) \cong
\operatorname{Hom}_{\mathcal{C}}(X, G' Y)$, naturally in both variables. Two
naturally isomorphic representables sit over a unique natural isomorphism of
the representing objects (Yoneda), so $G Y \cong G' Y$ canonically. The
triangle identities certify the round trips. $\blacksquare$

**Theorem 3.3 (right adjoints preserve limits).** If $G \dashv F$ and $(L,
\lambda)$ is a limit of $D: \mathcal{J} \to \mathcal{D}$, then $(G L, G
\lambda)$ is a limit of $G D$. Dually, left adjoints preserve colimits.

**Proof.** For any $V$, the adjunction and representability of limits give
$\operatorname{Hom}(V, G L) \cong \operatorname{Hom}(F V, L) \cong
\operatorname{Cone}(F V, D) \cong \operatorname{Cone}(V, G D)$, naturally:
maps into $G L$ are exactly cone maps, which is terminality of $(G L, G
\lambda)$. $\blacksquare$

This explains, without computation, why underlying sets of group-theoretic
products, equalisers, and pullbacks are the set-level ones – and it pays
colimit dividends: since $F \dashv U$, the free group on a disjoint union
computes as $F(A \sqcup B) \cong F A * F B$, coproduct on the left meeting
coproduct on the right.

**Quick check.**

:::note[Quick check]

1. (E) Unpack the adjunction data for $F \dashv G$: spell out the bijection between the two hom-sets and the two variables its naturality ranges over.
2. (M) Compute the free-group instance: determine how many homomorphisms run from the free group on $\{a, b\}$ to $\mathbb{Z}/2$, and match each to a function $\{a, b\} \to \{0, 1\}$ through the adjunction.
3. (M) Recover the unit: starting only from the hom-set bijection of the free-group adjunction, derive $\eta_X: X \to U F X$ by transporting identity morphisms, and identify it on a two-letter alphabet.
4. (H) Prove the small step: transport $\mathrm{id}_{G F X}$ right-to-left to get $\varepsilon_{F X}$, then use compatibility of transposition with composition to verify $\varepsilon_{F X} \circ F \eta_X = \mathrm{id}_{F X}$.
5. (M) Count the currying bijection: with $|X| = 2$, $|A| = 3$, $|Y| = 2$, compute both sides of $\mathbf{Set}(X \times A, Y) \cong \mathbf{Set}(X, Y^A)$ numerically, and say what transposing does to the table of $(x, a) \mapsto y$.
6. (H) Diagnose the flawed objection that a Galois connection between posets is vacuous because thin hom-sets have at most one element: recover the two [inequality](/glossary/) laws it encodes and derive monotonicity of both maps from them.
7. (M) Show why a right adjoint preserves limits: transport an arbitrary cone over $G D$ across the bijection, and conclude the factorisation on the $G$-side from the one on the other side.
8. (H) Synthesise uniqueness: given $G$ and $G'$ both right adjoint to the same $F$, build canonical comparisons in both directions from the two bijections and certify the round trips are identities.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: transposing respects precomposition on the $F$-side, so transpose the
composite first and compare its result with the transpose of the identity
itself.

Slot 8: each adjunction identifies two representables; Yoneda converts a
natural isomorphism of those into one map between the representing objects,
and the triangles play referee on the round trips.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The data is a bijection carrying arrows out of $F X$ to arrows into
$G Y$, required natural in $X$: precomposition by $f: X' \to X$ on the left
side must correspond to precomposition by $f$ on the right; and natural in
$Y$: postcomposition by $h: Y \to Y'$ corresponds to postcomposition by
$G h$. Those two families of squares turn a coincidence of counts into one
theorem.

**2.** A homomorphism out of a free group is assigned freely on generators,
so each of $a, b$ may go to $0$ or to $1$ independently: $2 \times 2 = 4$
homomorphisms. The adjunction matches them with the $4$ functions from
$\{a, b\}$ to $\{0, 1\}$; the two readings – extend an assignment, or restrict
a homomorphism to generators – carry identical data.

**3.** The unit is what the bijection does to $\mathrm{id}_{F X}$: it
transposes to a map $X \to U F X$. On the alphabet $\{a, b\}$ this sends
each letter to its own formal copy inside the free group ($a$ to the
generator $a$, $b$ to $b$), the insertion of generators; the bijection
itself is the statement that inserting then mapping out is no loss.

**4.** Transport $\mathrm{id}_{G F X}$ across the bijection: that arrow is
$\varepsilon_{F X}$ by definition, so its transpose recovers the identity on
$G F X$. Transposition agrees with precomposition on the $F$-side, hence the
transpose of $\varepsilon_{F X} \circ F \eta_X$ equals the transpose of
$\varepsilon_{F X}$ after $\eta_X$, namely $\mathrm{id}_{G F X} \eta_X =
\eta_X$. But $\eta_X$ is also the transpose of $\mathrm{id}_{F X}$; a
bijection cannot carry two arrows of $\operatorname{Hom}(F X, F X)$ to one
arrow, so the composite is the identity. The twin law is the dual argument.

**5.** Left side: six inputs ($2$ choices of $x$, $3$ of $a$) each mapped to
one of two outputs, so $2^6 = 64$ functions. Right side: $2^3 = 8$ functions
$A \to Y$, selected independently at each of the two $x$'s, again $8^2 =
64$. Transposition repackages one two-[variable](/glossary/) table as a family of
one-variable tables, one per $x$: same information, new shape.

**6.** Thinness collapses the bijection into an equivalence of propositions:
$f p \leq q$ holds exactly when $p \leq g q$ does. Instantiating $q$ at $f p$
yields $p \leq g f p$; instantiating $p$ at $g q$ yields $f g q \leq q$ --
the two laws. Monotonicity then falls out by reapplying the equivalence
twice, once per side: nothing vacuous, since the content now lives in the
inequalities rather than in elements.

**7.** Take a cone $(V, \mu)$ over $G D$; transpose every leg to an arrow $F
V \to D_j$, and naturality in $V$ welds these into a cone over $D$. The
limiting cone admits it through one map $F V \to L$; transpose back, and the
composite legs satisfy the cone laws against $G \lambda$: $(G L, G \lambda)$
is terminal. Dually, left adjoints take colimits to colimits -- no
element-chasing anywhere.

**8.** The two adjunctions give natural isomorphisms of representables,
$\operatorname{Hom}(X, G Y) \cong \operatorname{Hom}(F X, Y) \cong
\operatorname{Hom}(X, G' Y)$; Yoneda hands over a unique natural map $G Y \to
G' Y$, and its inverse from the reversed pair of bijections. Round trips:
transposing a transposed identity returns the identity, and the triangle
identities certify precisely that, so the comparisons invert each other.
The whole apparatus moves as one object, and only this canonical
identification survives.

The trap is dropping naturality: the tempting shortcut reads the bijection
as a per-pair accident of cardinalities, the classic fallacy concludes left
adjoints preserve limits instead of colimits, and the flawed reading of item
8 makes the comparison look arbitrary -- every one of these is the same
error, ignoring the naturality squares that bind the bijection in both
slots.

</div>
</details>

:::

## 4. The Adjoint Functor Theorems

Adjoints are everywhere, but *existence* is a theorem. Fix $G: \mathcal{C}
\to \mathcal{X}$ and ask: does a left adjoint exist?

**Definition 4.1 (comma category).** For $X \in \mathcal{X}$, the comma
category $(X \downarrow G)$ has objects $(C, h)$ with $C \in \mathcal{C}$ and
$h: X \to G C$; a morphism $(C, h) \to (D, k)$ is a map $v: C \to D$ with
$G v \circ h = k$.

**Lemma 4.2.** $G$ has a left adjoint if and only if $(X \downarrow G)$ has an
initial object for every $X$; the initial object's underlying object is
$F X$, and its arrow $X \to G F X$ is the unit.

*Proof sketch.* A left adjoint gives $F X$ with the universal transpose
property, which is initiality read aloud; initiality hands back the bijection.
$\blacksquare$

So the question becomes: when does a comma category have a first object?
Completeness alone cannot answer – an initial object is a *colimit* of the
empty diagram, and limits do not manufacture it. What is needed is one
smallness condition.

**Definition 4.3 (solution set condition).** For each $X$, there is a set
$\{(C_i, s_i)\}_{i \in I}$ of objects of $(X \downarrow G)$ such that every
object $(D, t)$ admits a morphism $(C_i, s_i) \to (D, t)$ from some member.

**Theorem 4.4 (Freyd's General Adjoint Functor Theorem, 1964).** Let
$\mathcal{C}$ be locally small and complete, and let $G: \mathcal{C} \to
\mathcal{X}$ preserve all small limits. Then $G$ has a left adjoint if and
only if the solution set condition holds for every $X$.

**Proof.** Only sufficiency needs work. Fix $X$ and a solution set; the
$(C_i, s_i)$, with all comma-category arrows between them, form a small
diagram $D$ in $\mathcal{C}$. Let $(L, \lambda)$ be its limit – it exists by
completeness. The arrows $s_i: X \to G C_i$ commute with every arrow of the
diagram (that is what comma arrows say), so they form a cone from $X$ over
$G D$. Since $G$ preserves limits, $G L$ with the cone $G \lambda$ is a limit
of $G D$, so the cone from $X$ assembles into a unique $s: X \to G L$ with
$G \lambda_i \circ s = s_i$. Each $\lambda_i$ is then a comma arrow $(L, s)
\to (C_i, s_i)$, and every $(D, t)$ in the comma category receives a morphism
from $(L, s)$: factor $t$ through some $s_i$ and compose with $\lambda_i$.
$(L, s)$ is *weakly* initial. One further application of completeness – take
the limit over the small category of all comma arrows out of $(L, s)$, which
is locally small – collapses the competing factorisations to a single one,
yielding an initial object. (The short bookkeeping is Mac Lane V.6.)
$\blacksquare$

Every hypothesis has a job: completeness builds $L$; limit-preservation
converts the cone from $X$ into a point of $G L$; the solution set is the
smallness that makes the diagram small and the refinement finite in nature.

**Worked application: the free group via GAFT.** Let $U: \mathbf{Grp} \to
\mathbf{Set}$. $\mathbf{Grp}$ is complete (Section 2), and $U$ preserves
limits: the underlying set of a product of groups is the product of the
underlying sets, and equalisers agree similarly. Solution set for a set $X$
of cardinal $\kappa$: every function $t: X \to U D$ factors through the
subgroup generated by its image, whose cardinal is at most $\max(\kappa,
\aleph_0)$ (words of finite length over a $\kappa$-letter alphabet); choose
one representative group of each isomorphism class at or under that cardinal
– a set. GAFT fires, and the free group exists, with uniqueness from Lemma
4.2.

**Theorem 4.5 (Freyd's Special Adjoint Functor Theorem).** Let $\mathcal{C}$
be locally small, complete, **well-powered** (each object has only a set of
subobjects), and equipped with a small **cogenerator** (a set of objects
jointly separating maps). Then *every* limit-preserving $G: \mathcal{C} \to
\mathcal{X}$ has a left adjoint.

The mechanism: well-poweredness bounds factorisations by a set of subobjects,
and the cogenerator detects when two subobjects differ, so among all
candidates a set survives – the solution set condition, manufactured instead
of assumed. The dual theorem (for right adjoints) requires a generator and
co-well-poweredness (quotients form a set). Modern packaging: in locally
presentable categories (Adámek–Rosický), every limit-preserving functor to a
locally presentable target has a left adjoint outright.

**Stone-Čech compactification.** Let $\mathbf{CHaus} \hookrightarrow
\mathbf{Top}$ be the inclusion. GAFT gives its left adjoint $\beta$:
$\mathbf{CHaus}$ is complete and the inclusion preserves limits (products of
compact Hausdorff spaces are compact by Tychonoff and Hausdorff with the
product topology; equalisers are closed subspaces). Solution set for $X$:
any $f: X \to K$ factors through the closure $L$ of its image; continuous
real functions on $L$ pull back injectively (they are determined on the dense
image) to functions $X \to [0,1]$, of which there are at most $2^{\max(|X|,
\aleph_0)}$; so $L$ embeds in a cube $[0,1]^S$ with $|S|$ that small, giving
$|L| \leq 2^{\,2^{\max(|X|, \aleph_0)}}$ – a set-many bound on the
candidates. The universal property: every map from $X$ to a compact Hausdorff
space extends uniquely along $\eta: X \to \beta X$; for $X$ discrete, $\beta
X$ is the ultrafilter space Stone (1937) built, and Čech (1937) constructed
it generally.

**What fails without the solution set.** Take the ordinals $(\mathrm{Ord},
\geq)$, ordered so that $A \to B$ means $A \geq B$. Every set-indexed family
of ordinals has a supremum, and suprema in the usual order are meets in the
$\geq$-order: the category is complete. The constant functor to the
one-object category preserves all limits, trivially. A left adjoint would be
an initial object: an ordinal dominating every ordinal. There is none – and
the solution set condition fails for exactly the matching reason: a *set* of
ordinals $\{A_i\}$ dominating every ordinal would be bounded above by
$\sup_i A_i$, an ordinal it fails to dominate. Completeness plus
limit-preservation, without smallness, produces nothing: GAFT is an engine
that converts set-many candidates into extremal objects, not a formality.

**Quick check.**

:::note[Quick check]

1. (E) Locate the real question: rephrase "does $G: \mathcal{C} \to \mathcal{X}$ have a left adjoint at $X$?" as a statement about the comma category $(X \downarrow G)$, its objects, and its morphisms.
2. (M) Compute the instance: describe the objects of $(\{1, 2\} \downarrow U)$ for the forgetful $U: \mathbf{Grp} \to \mathbf{Set}$, exhibit the initial one, and hand-check the factoring for the competitor $(\mathbb{Z}, 1 \mapsto 1, 2 \mapsto 1)$.
3. (M) Show why the solution set is a smallness demand: explain what "every arrow from $X$ factors through one of the $s_i$" asserts, and why set-many candidates may dominate a proper class of arrows.
4. (H) Prove the assembly: with $\mathcal{C}$ complete and $G$ limit-preserving, take the limit $L$ of the solution-set diagram and prove the arrow $s: X \to G L$ exists, identifying exactly where preservation is spent.
5. (H) Prove weak initiality: for an arbitrary $(D, t)$ in the comma category, build a morphism $(L, s) \to (D, t)$ from the solution-set factoring and the limit cone, and say why uniqueness needs one further limit.
6. (M) Apply GAFT to $U: \mathbf{Grp} \to \mathbf{Set}$: verify completeness of $\mathbf{Grp}$, spot-check preservation on one limit shape, and manufacture the solution set for a set $X$ from generated subgroups with a cardinal ceiling.
7. (M) Identify the Stone-Čech inputs: which functor must be the left adjoint to $\mathbf{CHaus} \hookrightarrow \mathbf{Top}$, why the inclusion preserves limits (one sentence per shape), and what cardinal bounds the closure-of-image candidates.
8. (H) Exhibit the failure: in $(\mathrm{Ord}, \geq)$, prove all small limits exist, prove the constant functor to the one-object category preserves them, prove no initial object exists, and compute what set the solution set condition would have demanded.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: the solution placements $s_i$ already commute with the diagram's
arrows – that is the comma-category definition – so ask what structure the
limit of the $G$-images offers to a cone living on $X$.

Slot 8: translate "limits exist" into "set-indexed suprema exist" in the
usual order, and translate the solution set into a set of ordinals no ordinal
escapes; compare that set with its own supremum.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Objects are pairs $(C, h)$ with $h: X \to G C$; morphisms are
$\mathcal{C}$-maps $v: C \to D$ carrying $h$ to $k$, i.e. $G v h = k$. The
question becomes: does this category have a first object? Its underlying
object would serve as $F X$ and its structure arrow as the unit, since
initiality says every $h$ factors through it uniquely.

**2.** Objects: groups equipped with a two-point placement of letters into
their underlying sets; morphisms: homomorphisms respecting placements. The
first entry is the free group on two letters with its generator insertion.
For the competitor $(\mathbb{Z}, 1 \mapsto 1, 2 \mapsto 1)$, the required
factoring $F(2) \to \mathbb{Z}$ sends both generators to $1$, and it is the
unique homomorphism doing so -- the free property, executed once by hand.

**3.** It asserts: for every $(D, t)$ there is an index $i$ and a comma arrow
$(C_i, s_i) \to (D, t)$, i.e. a $\mathcal{C}$-map $w$ with $G w\, s_i = t$.
The family need not be exhaustive -- it must only be co-dense, touching
every object through some map. Set-many candidates can therefore dominate a
proper class of arrows, since domination is a coverage demand, not an
enumeration.

**4.** The solution entries and their comma arrows form a small diagram $D$
in $\mathcal{C}$; completeness yields its limit $(L, \lambda)$. The $s_i$
are a cone from $X$ over $G D$, because comma arrows assert exactly their
compatibility. Since $G$ carries limits to limits, $(G L, G \lambda)$ limits
$G D$, so the cone from $X$ corresponds to a unique $s: X \to G L$ with
$G \lambda_i s = s_i$. Preservation is spent precisely there: turning a cone
over the $G$-images into an arrow landing in $G$ of the limit.

**5.** Any $(D, t)$ factors through the solution set: $t = G w\, s_i$ for
some $w: C_i \to D$. Compose $w$ with the leg $\lambda_i: L \to C_i$: then
$G(w \lambda_i) s = G w\, G \lambda_i s = G w\, s_i = t$, so $w \lambda_i$ is
a comma morphism $(L, s) \to (D, t)$ -- existence done. Uniqueness is not
free: two such morphisms agree only after applying $G$ at one point, and the
theorem spends a second limit, over the arrows out of $(L, s)$, to merge
them; the refinement is short but real (Mac Lane V.6, after Freyd).

**6.** Completeness: products and equalisers of groups exist (Section 2 ran
the assembly on them). Preservation spot-check: the underlying set of a
direct product of groups is the cartesian product of the underlying sets,
and the projection maps agree, so $U$ carries that limit correctly. Solution
set: every $t: X \to U D$ corestricts to the subgroup generated by its
image, of cardinal at most $\max(|X|, \aleph_0)$ (finite words over $|X|$
letters); one representative per isomorphism class up to that bound is a
set. GAFT then emits the free group functor.

**7.** $\beta$ (the compactification) must be the left adjoint, with the
inclusion as the residual functor. Products: Tychonoff keeps products of
compact Hausdorff spaces compact, Hausdorffness is stable under products,
and the topology is the product one. Equalisers: the locus where two maps of
compact Hausdorff spaces agree is closed, hence compact Hausdorff with the
subspace topology. Candidates: the closure $L$ of any image embeds in $[0,
1]^S$ with $|S| \leq 2^{\max(|X|, \aleph_0)}$ (functions on $L$ are
determined by their pullbacks to the dense image), so $|L| \leq 2^{\,2^{\max(|X|,
\aleph_0)}}$ -- set-many up to homeomorphism.

**8.** Limits: a set of ordinals has a supremum in the usual order, and
suprema are meets in the $\geq$-order, so meets of small diagrams exist.
Preservation: any functor landing in a category with one object and one
morphism trivially commutes with cones. Initiality: an initial object would
be an ordinal $A$ with $A \geq B$ for all ordinals $B$ -- a greatest
ordinal -- and $A < A + 1$ refutes it. The demanded solution set would be a
set $\{A_i\}$ with every ordinal $B$ bounded by some $A_i$; but $\sup_i A_i + 1$ exceeds every $A_i$, so no set works: the failure is exactly the
absence of set-many candidates.

The trap is hoping smallness comes free: the tempting slogan is "complete
plus limit-preserving gives the adjoint", the flawed reading of item 8
blames orderings rather than the missing dominating set, and the naive
version of item 3 lets the candidates be a proper class -- GAFT's entire
content is that one set of entries must already reach everything.

</div>
</details>

:::

## 5. Sheaves: Local Data That Glues

Let $X$ be a topological space and $\operatorname{Open}(X)$ its lattice of
open sets, ordered by inclusion – a category whose morphisms are the
restriction inclusions.

**Definition 5.1.** A **presheaf** on $X$ is a functor $F:
\operatorname{Open}(X)^{\mathrm{op}} \to \mathbf{Set}$: to each open $U$ a
set $F(U)$ of "sections over $U$", and to each inclusion $V \subseteq U$ a
restriction $F(U) \to F(V)$, written $s \mapsto s|_V$, functorial in the
obvious way. A morphism of presheaves is a natural transformation.

**Examples.** $C(-, \mathbb{R})$: continuous real functions, restricted as
functions. For a bundle $\pi: E \to X$, the sections of $\pi$: a section over
$U$ restricts to one over $V$. The constant presheaf $\Delta S$: $F(U) = S$
for every nonempty $U$, restrictions identities.

**The sheaf condition.** Sections should be determined locally and
assemblable from local data. For an open cover $\{U_i\}$ of $U$, write
$U_{ij} = U_i \cap U_j$; the restrictions induce two maps

$$
F(U) \longrightarrow \prod_i F(U_i)
\;\rightrightarrows\;
\prod_{i,j} F(U_{ij}),
$$

the first pair of maps restricting the $i$-slot via $U_i \hookleftarrow
U_{ij}$ and the $j$-slot respectively. $F$ is a **sheaf** when, for every
open $U$ and every cover of it, this diagram is an equaliser (Section 2's
detection instrument, now demanded of every cover): sections on $U$ inject
into compatible families (separatedness), and every compatible family --
one whose restrictions agree on all overlaps -- arises from a section of
$U$ (gluing).

**A failure worth memorising.** The presheaf of *bounded* continuous
functions on $\mathbb{R}$ is separated but not a sheaf: take $f(x) = x$ with
the cover $U_n = (n, n+2)$; each restriction is bounded and all restrictions
agree on overlaps (they come from one function), yet the assembled section
$f$ is unbounded, so no element of $F(\mathbb{R})$ glues the family.
Agreement on overlaps is necessary; the assembled object must also *belong
to the prescribed sections*.

**Constant versus locally constant.** The constant presheaf $\Delta S$ fails
gluing on disconnected opens: on the two-point discrete space, the family
"$a$ on $\{1\}$, $b$ on $\{2\}$" is compatible (the overlap is empty) but no
single element of $\Delta S(\{1, 2\}) = S$ restricts both ways. Its
sheafification is the **constant sheaf** $\underline{S}$: sections over $U$
are locally constant functions $U \to S$ ($S$ discrete). A sheaf locally
isomorphic to $\underline{S}$ but not globally constant carries monodromy:
the sheaf of sections of the double cover $z \mapsto z^2$ of $S^1$ is
locally constant of [rank](/glossary/) two, yet has no global section (a continuous square
root of the identity would give a map $S^1 \to S^1$ whose square has degree
$1$, impossible since degrees double under composition). Locally constant
sheaves = local systems; the orientation sheaf of Stage 2A's manifolds is
the flagship example.

**Sheafification and the étale space.** Define the **stalk** at $x$ by the
colimit $F_x = \operatorname{colim}_{x \in U} F(U)$ over neighbourhoods;
elements are **germs**. Let $F^+(U)$ be the set of compatible families of
germs over $U$. A first pass makes $F^+$ separated; a second makes $F^{++}$
a sheaf, and $F \to F^{+}$ is universal: for every sheaf $G$,

$$
\operatorname{Hom}_{\mathbf{Sh}(X)}(F^{+}, G) \;\cong\;
\operatorname{Hom}_{\mathbf{PSh}(X)}(F, G),
$$

so sheafification is left adjoint to the inclusion $\mathbf{Sh}(X)
\hookrightarrow \mathbf{PSh}(X)$ – the free sheaf on a presheaf. Dually to
the whole construction, the **étale space** $\operatorname{Ét}(F) =
\coprod_{x} F_x \to X$ carries the topology whose basic opens are the sets
of germs of one section over one open; $\pi$ is then a local homeomorphism,
and the sheaf of continuous sections of $\pi$ is exactly the sheafification.
This is an equivalence: sheaves on $X$ = local homeomorphisms over $X$, the
dictionary between sheaf theory and bundle theory. History: Leray's camp
notes (1945) were sections-with-gluing from the start; Cartan's seminar
fixed the modern definition (1948–49); Grothendieck's Tôhoku paper (1957)
made $F$ an object of an abelian category and defined cohomology from it.

**Grothendieck topologies: the paragraph that points forward.** Nothing in
the sheaf condition used points or open sets – only *covers*, with their
behaviour under restriction and composition. A **Grothendieck topology** $J$
on a category $\mathcal{C}$ axiomatises covering families: isomorphism
closure, stability under pullback along any morphism of $\mathcal{C}$, the
maximal family covering the identity, and local transitivity (if $\{U_i\}$
covers $U$ and each $\{V_{ij}\}$ covers $U_i$, the combined family covers
$U$). A pair $(\mathcal{C}, J)$ is a **site**, and $\mathbf{Sh}(\mathcal{C},
J)$ is the category of presheaves turning every cover into an equaliser.
When Stage 2A's schemes arrive, the Zariski site keeps the opens but the
étale site – built from finite étale maps, where no underlying space's opens
exist – is what makes cohomology see the arithmetic; that leap is entirely
contained in this paragraph's abstraction.

**Quick check.**

:::note[Quick check]

1. (E) Restate the sheaf condition as an equaliser statement: for a cover $\{U_i\}$ of $U$, write the two restriction maps out of $\prod_i F(U_i)$ coordinatewise, and say what equalising and being the equaliser ask of families of sections.
2. (M) Compute the failure instance: with the presheaf of bounded continuous functions on $\mathbb{R}$, the cover $U_n = (n, n+2)$, and the candidate $f(x) = x$, verify compatibility on overlaps and decide which clause of the sheaf condition dies.
3. (M) Prove the rescue clause: show this presheaf is separated -- two sections agreeing on every member of a cover are equal -- and explain why separation alone does not make a sheaf.
4. (H) Prove the small step of sheafification: show $F^+$, the compatible families of germs, is separated regardless of $F$, and explain why a second application of the construction completes it to a sheaf.
5. (M) Compute constant versus locally constant: determine all global sections over $S^1$ of the sheaf of sections of $z \mapsto z^2$, decide why the answer is empty, and contrast with the constant sheaf $\underline{\mathbb{Z}/2}$.
6. (M) Compute on the two-point discrete space: evaluate the constant presheaf $P$ with fibre $\{a, b\}$ and its sheafification on $\{1\}$, $\{2\}$, and $\{1, 2\}$, and pinpoint the family whose gluing $P$ refuses.
7. (H) Explain the packaging: why is "presheaves that turn covers into equalisers" the right categorical formulation, and what does it buy on a Grothendieck site where no underlying space or points exist?
8. (H) Synthesise the adjunction: prove $\operatorname{Hom}_{\mathbf{Sh}}(F^{+}, G) \cong \operatorname{Hom}_{\mathbf{PSh}}(F, G)$ for sheaves $G$, using precomposition with $F \to F^{+}$ one way and the target's sheaf property the other way.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: equality of germ families is decided stalkwise; run the cover over
every point of $U$ and compare what the first pass settled against what
gluing still owes.

Slot 8: precomposing with $F \to F^{+}$ is one direction for free; the
reverse must rebuild a map of sheaves, and sheaves glue -- reconstruct it on
each open from the presheaf map's values on a cover.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The two maps take a family $(s_i)$ and report, at slot $(i, j)$,
either $s_i|_{U_{ij}}$ or $s_j|_{U_{ij}}$. Equalising means those two
coincide for every pair: compatibility on overlaps. Being the equaliser --
not merely a subset of the product -- adds that each compatible family comes
from exactly one $s \in F(U)$ restricting to it: uniqueness and existence of
the assembly.

**2.** Over $U_n$ the candidate is bounded (its absolute value stays under
$\max(|n|, |n+2|)$), and on any overlap $U_m \cap U_n$ both restricted
sections are the honest restriction of the same function, so compatibility
holds across the board. The family's assembly is $f$ itself, unbounded, hence
absent from $F(\mathbb{R})$: the existence clause fails, uniqueness being
never in doubt.

**3.** Let $s, s' \in F(U)$ restrict equally on each $U_i$. As functions,
they agree on every $U_i$, so on the union $U$; but $F(U)$ consists of
genuine bounded functions, where function-equality is element-equality: $s =
s'$. Separation is uniqueness of gluing only; the bounded example dies on
existence, which separation does not address.

**4.** Two elements of $F^+(U)$ are families of germs, and germ families
coincide exactly when they do at every stalk; a point of $U$ sits in some
$U_i$, so equality after restriction to every cover member already forces
stalkwise equality: $F^+$ is separated whatever $F$ was. Gluing may still
fail -- compatible families of $F^+$-sections need not merge into one germ
family -- and the second pass bakes those assemblies in as points, finishing
the sheaf.

**5.** A global section is a continuous $s: S^1 \to S^1$ with $s(z)^2 = z$,
i.e. a continuous square root of the identity. Composition with itself
gives the identity, so $2\deg(s) = 1$ in the integers: impossible, so there
are no sections. The constant sheaf $\underline{\mathbb{Z}/2}$ does have
global sections (two of them); monodromy -- the sheet swap around the
circle -- is precisely what the locally constant, non-constant sheaf
carries and the constant one lacks.

**6.** $P(\{1\}) = P(\{2\}) = P(\{1, 2\}) = \{a, b\}$ with identity
restrictions; after sheafification, $P^{+}(\{1\}) = \{a, b\}$, $P^{+}(\{2\})
= \{a, b\}$, but $P^{+}(\{1, 2\}) = \{a, b\} \times \{a, b\}$, four
elements. The refused family: $a$ over $\{1\}$ together with $b$ over
$\{2\}$ -- vacuously compatible, since the overlap is empty -- yet $P$'s
sections over the union are the two constants only.

**7.** Opens and points were scaffolding; the load-bearing structure is the
cover, with its pullback stability and local composition. A Grothendieck
topology axiomatises exactly that, so the equaliser condition transfers
verbatim to a site: sheaves there are presheaves assembling along every
covering family. This buys the whole theory for settings with no space at
all -- Stage 2A's étale site of a scheme, where the "opens" are finite étale
maps and cohomology reads arithmetic through them.

**8.** One direction is precomposition with the unit $\theta: F \to
i(F^{+})$. Conversely, given $\alpha: F \to i(G)$, define $\bar\alpha: F^{+}
\to G$ on a compatible germ family over $U$ by picking a cover
$\{U_j\}$ with representatives $s_j \in F(U_j)$ for the germs, transporting
to $\alpha(s_j) \in G(U_j)$, and gluing: the $\alpha(s_j)$ agree on overlaps
(naturality of $\alpha$, then restriction in the sheaf $G$), so $G$'s sheaf
property produces a unique assembly, independent of choices. The two
constructions invert each other on morphisms, which is the bijection.

The trap is trusting overlaps too much: the tempting inference of items 2
and 6 is that compatibility on every overlap already guarantees a glue
inside the presheaf, the naive expectation on item 5 is that locally
constant means constant, and the flawed shortcut in item 7 tries to define
sheaves through "sections on open sets" -- all three mistake the pointwise
picture for the categorical one, which sees only covers and equalisers.

</div>
</details>

:::

### The One-Line Reveal (for this page)

Four competitions, one script. A limit is the cone every other cone reaches
last; an adjunction is a pair of functors whose problems translate perfectly,
unit and counit the round-trip receipts; an adjoint exists when a comma
category's candidates are set-many and complete enough to be merged into one;
a sheaf is a presheaf whose every cover's matching families assemble. In each
case the proof is the same move: form the candidates, impose the universal
factoring, and spend completeness to build the extremal object.

### Where to go next

- [Level 1A: Categories](/17-core-course/1a-categories/) – the vocabulary
  this chapter assumes: categories, functors, natural transformations, and
  the first universal properties.
- [Level 2A: Topology](/17-core-course/2a-topology/) – the spaces behind
  this chapter's examples; Stone-Čech compactification and sheaves of
  sections live there concretely.
- [Level H5: Quotient Topology](/17-core-course/h5-quotient-topology/) –
  coequalisers in $\mathbf{Top}$, which is what quotient constructions are.
- Mac Lane, *Categories for the Working Mathematician*, chapters III–V –
  the canonical source for limits (III), adjoints (IV), and their existence
  (V), which this chapter follows.
