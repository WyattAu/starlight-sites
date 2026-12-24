---
date: 2026-12-17T00:00:00+00:00
title: "Level 3G: The Fundamental Group – Loops, Winding Numbers, and Covering Spaces"
description: "Paths and path homotopy, loop classes as a group, homotopy invariance, the circle's winding number as 3E's degree, van Kampen, and covering spaces."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "mathematics", "url": "https://mathematics.wyattau.com"}, {"name": "17 Core Course", "url": "https://mathematics.wyattau.com/17-core-course"}, {"name": "Level 3G: The Fundamental Group", "url": "https://mathematics.wyattau.com/17-core-course/3g-fundamental-group"}]
}
</script>

## 1. Paths, Homotopy, and the Group Structure

### 1.1 Paths and Path Homotopy

Stage 2A's invariants -- [continuity](/glossary/), connectedness, [compactness](/glossary/) -- cannot hear
the difference between a circle and an interval: both are connected and
compact, and neither comparison quotes a metric. Stage N §1 previewed the
repair: record how the space treats closed walks. This stage builds that
machinery at Hatcher chapter 1 depth, and the first move is the equivalence
relation.

A **path** in $X$ is a continuous map $\alpha: [0,1] \to X$; its endpoints are
the images $\alpha(0)$ and $\alpha(1)$. A **loop at $x_0$** is a path with
both endpoints equal to $x_0$. Two paths $\alpha$, $\beta$ with common
endpoints are **path-homotopic rel endpoints**, written $\alpha \simeq \beta$,
when a continuous map
$$F: [0,1] \times [0,1] \to X \quad \text{with} \quad F(s, 0) = \alpha(s),
\quad F(s, 1) = \beta(s)
$$
also satisfies $F(0, t) = \alpha(0) = \beta(0)$ and $F(1, t) = \alpha(1) =
\beta(1)$ for every $t$: the left and right edges of the homotopy square are
frozen for the entire deformation. Write $[\alpha]$ for the resulting class.
The pinning is load bearing -- a free homotopy could slide the start of the
path across the space, and then two classes would not share a point where
concatenation could even be attempted.

### 1.2 Concatenation and the Group Axioms

Paths compose when the head of one meets the tail of the other. Given $f, g$
with $f(1) = g(0)$, the **concatenation** $f \cdot g$ runs $f$ at double speed
on $[0, \tfrac{1}{2}]$ and then $g$ at double speed on $[\tfrac{1}{2}, 1]$.
If $f \simeq f'$ and $g \simeq g'$ rel endpoints, gluing the two homotopy
squares along their time edges gives $f \cdot g \simeq f' \cdot g'$: the
operation descends to classes, and $[f]\,[g] := [f \cdot g]$ is well defined
on $\pi_1(X, x_0)$, the set of loop classes at the basepoint.

**Theorem (Poincaré, 1895).** $\pi_1(X, x_0)$, equipped with concatenation,
the constant loop $e(s) = x_0$, and the reversal $\bar{f}(s) = f(1-s)$, is a
group.

The axioms hold only up to homotopy, and each proof is a reparametrisation
game played on the unit interval:

- **Associativity.** $(f \cdot g) \cdot h$ and $f \cdot (g \cdot h)$ are
  different maps -- the middle path runs over $[\tfrac{1}{4}, \tfrac{1}{2}]$
  in the first product and over $[\tfrac{1}{2}, \tfrac{3}{4}]$ in the second.
  Sliding the split points linearly across the homotopy square keeps every
  intermediate map traversing $f$, then $g$, then $h$ in order, so the two
  products agree in $\pi_1$.
- **Identity.** $f \cdot e \simeq f$ and $e \cdot f \simeq f$: during the
  deformation the constant tail, which at time zero fills half the parameter
  interval, compresses toward the pinned endpoint and disappears.
- **Inverses.** $f \cdot \bar{f} \simeq e$: walk out only as far as the clock
  allows, pause at the turnaround, and walk back -- the turnaround slides home
  to $x_0$ as the clock runs out.

*Historical anchor.* Poincaré's *Analysis Situs* (1895) and its compléments
introduced the group of closed-path classes for surfaces, the first algebraic
object [topology](/glossary/) ever produced. The general-group formulation and the lifting
technology of section 3 are twentieth-century polish on that 1895 idea.

**Quick check.**
:::note[Quick check]

1. (E) Explain what the pinned edges of a path homotopy fix, and why deforming with the endpoints released would make concatenation of classes impossible to define even before any group axiom is checked.
2. (M) Concatenate the once-counterclockwise loop $f(s) = e^{2\pi i s}$ with itself and write the piecewise parametrisation; then decide whether $(f \cdot f) \cdot f$ and $f \cdot (f \cdot f)$ agree as functions on $[0,1]$, locating the exact parameter where they part company.
3. (H) The two iterated concatenations of item 2 differ as maps. Identify the single defect and build the linear homotopy of reparametrisations that proves associativity on classes in general.
4. (M) Show $f \cdot e \simeq f$ for the constant loop $e$: describe how the second half of the parameter interval compresses during the deformation and where its midpoint travels.
5. (H) For a path $h$ from $x_0$ to $x_1$, prove that $\beta_h([f]) = [\bar{h} \cdot f \cdot h]$ is an isomorphism $\pi_1(X, x_0) \to \pi_1(X, x_1)$, constructing the inverse map and checking both composites.
6. (M) Compute $\pi_1$ of the open interval $(0,1)$ at the midpoint $\tfrac{1}{2}$ by exhibiting the explicit contracting homotopy, and name the geometric property of $(0,1)$ the argument consumes.
7. (M) The isomorphism $\beta_h$ of item 5 depends on the path chosen: show that appending a loop $\gamma$ at the far end conjugates every $\beta_h$ value by $[\gamma]$, and interpret the conjugated class geometrically as a lasso walk.
8. (H) Synthesise: path-connectedness makes all the groups $\pi_1(X, x_0)$ abstractly isomorphic while abelian-ness would make the identification canonical; explain what the wedge of two circles (section 4) contributes to seeing the difference.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: the only thing that moves is the schedule -- when the middle lap runs.
Write the split points as a parameter $\theta \in [0,1]$ and interpolate them
linearly; at every $\theta$ the map still traverses the three laps in order.

Slot 7: a loop at the far basepoint can be walked before and after the
transported loop; the inserted out-and-back cancels up to homotopy and what
surrounds $[f]$ is $[\gamma]^{-1}$ on one side and $[\gamma]$ on the other.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The deformation must keep the start and finish motionless for its full
duration -- both vertical edges of the homotopy square are frozen. Release
them and a representative could wander to another basepoint entirely, so two
classes might fail to share any point at which concatenation could be
attempted.

**2.** As maps they disagree. The left iterate spreads its three laps over
$[0, \tfrac{1}{2}]$, $[\tfrac{1}{2}, \tfrac{3}{4}]$, $[\tfrac{3}{4}, 1]$,
while the right one splits at $\tfrac{1}{2}$ -- the second lap begins at a
different parameter value, though all three laps are made in both.

**3.** The defect is purely one of timing: which parameter window each lap
occupies. Interpolate the split points linearly from the quarter-half
partition to the half-three-quarter one; at every stage the composed map
still makes the same three laps in [sequence](/glossary/), the endpoints stay pinned, and
at the ends of the interpolation the two products sit -- associativity on
classes.

**4.** Let the intermediate maps run $f$ at speed $\tfrac{2}{1+t}$ over the
first part of the [domain](/glossary/) and sit still at $x_0$ afterward: the constant tail
fills $[\tfrac{1}{2}, 1]$ at $t = 0$ and shrinks toward $s = 1$ as $t$
grows. Every vertical edge stays at $x_0$ throughout, and at $t = 1$ the map
is $f$ itself at unit speed.

**5.** The inverse candidate is $\beta_{\bar{h}}$, sending $[g]$ to $[h
\cdot g \cdot \bar{h}]$. Composing the two transports gives $[\,h \cdot
\bar{h} \cdot f \cdot h \cdot \bar{h}\,]$, and each out-and-back pair
cancels up to homotopy by section 1.2's reversal argument: both composites
collapse to the identity map on classes, so $\beta_h$ is bijective -- and it
multiplies classes because insertion into a product respects concatenation.

**6.** The straight-line homotopy $F(s, t) = (1-t) f(s) + \tfrac{t}{2}$
drags every loop toward the midpoint, and each intermediate value remains in
$(0,1)$ because the interval is convex -- segments joining two of its points
never exit it. The class group is trivial, so every loop deforms to the
constant one.

**7.** Transport along $h$ followed by $\gamma$ gives $[\bar{\gamma} \cdot
\bar{h} \cdot f \cdot h \cdot \gamma]$: the value of $\beta_h$ on $[f]$,
flanked by $[\gamma]^{-1}$ and $[\gamma]$. Geometrically a lasso is walked at
$x_1$ before and after the imported loop -- an inner automorphism of the
target group, and nothing more.

**8.** Any two basepoints are joined by some path, so $\beta_h$ always
exists and the groups are abstractly identical. But no path is preferred, and
item 7 shows that changing it conjugates the identification -- only the
conjugacy class of isomorphisms is intrinsic. When the group is abelian,
conjugation is trivial and the identification becomes canonical; the wedge's
group (section 4) is severely non-abelian, making the ambiguity real rather
than notational.

The trap is reading the associativity and identity laws as equalities of
parametrised maps: naive and false -- the iterated products differ in timing,
instead of in class, and the group structure exists only after quotienting by
rel-endpoints homotopy.

</div>
</details>
:::

## 2. Homotopy Invariance and Induced Maps

### 2.1 Induced Homomorphisms

A continuous map $f: X \to Y$ carrying $x_0$ to $y_0$ sends loops to loops:
define
$$
f_*: \pi_1(X, x_0) \to \pi_1(Y, y_0), \qquad f_*[\alpha] = [f \circ \alpha].
$$
the definition is legitimate because composing a rel-endpoints homotopy with
$f$ stays rel-endpoints. The map is a homomorphism for a literal reason: $f$
rides along both factors, so $f \circ (\alpha \cdot \beta)$ *is* $f \circ
\alpha \cdot f \circ \beta$ with the same double-speed schedule -- no homotopy
is needed to compare the two sides.

**Proposition (functoriality).** $(g \circ f)_* = g_* \circ f_*$ whenever the
basepoints chain, and $(\mathrm{id}_X)_* = \mathrm{id}$. Hence $\pi_1$ is a
functor from pointed topological spaces to groups -- Stage 1A's morphism
bookkeeping, realised spatially.

### 2.2 The Homotopy Invariance Theorem

**Theorem.** Let $F: X \times [0,1] \to Y$ deform $f$ to $g$ (neither map
assumed basepoint-preserving), and let $h(t) = F(x_0, t)$ be the track of the
basepoint. Then
$$
g_* = \beta_h \circ f_*
$$
as maps $\pi_1(X, x_0) \to \pi_1(Y, g(x_0))$, with $\beta_h$ section 1.2's
basepoint-change isomorphism.

*Proof idea.* For a loop $\alpha$ at $x_0$ the family $s \mapsto F(\alpha(s),
t)$ deforms $f \circ \alpha$ to $g \circ \alpha$, but its endpoints ride the
track $h$ -- the deformation is free, not pinned. Inserting $\bar{h}$ on one
end and $h$ on the other pins the corners and converts it into a
rel-endpoints homotopy (Hatcher §1.1's homotopy lemma). $\blacksquare$

**Corollary.** A homotopy equivalence induces an isomorphism on $\pi_1$;
contractible spaces have trivial $\pi_1$; homotopy-equivalent spaces have
isomorphic fundamental groups.

*Proof.* Let $g$ be a homotopy inverse of $f$. The theorem applied to the two
composites $g f \simeq \mathrm{id}_X$ and $f g \simeq \mathrm{id}_Y$ says
$g_* f_*$ and $f_* g_*$ are basepoint-change isomorphisms composed with
identity maps -- both bijective. Bijectivity of $g_* f_*$ forces $f_*$
injective and $g_*$ surjective; the twin statement forces the reverse; $f_*$
is an isomorphism. Contractibility: the identity of $X$ is homotopic to a
constant map, so $\pi_1(X)$ receives a surjection from a one-point group.
$\blacksquare$

The word **homotopy** was fixed in Dehn and Heegaard's 1907 encyclopedia
article *Analysis situs*; Brouwer's papers of 1910-1912 promoted deformation
from a convenience to the primary invariant, preparing the fixed point
theorem of section 3.

### 2.3 Simply Connected Spaces

A space is **simply connected** when it is path-connected and every loop at
one (hence every, by section 1.2) basepoint is null-homotopic: $\pi_1(X, x_0)
= 0$.

**Proposition.** $\mathbb{R}^n$ is simply connected; more generally, every
star-shaped domain of $\mathbb{R}^n$ is.

*Proof.* A set $S$ is star-shaped when some point $x_* \in S$ sees all
others: the segment $[x_*, x]$ lies in $S$ for every $x \in S$. For a loop
$\gamma$ in $S$ the straight-line homotopy $F(s, t) = (1-t)\gamma(s) + t
x_*$ stays inside $S$ by the defining property, its vertical edges never
leave $x_*$, and at $t = 1$ the loop is constant. Convex sets are
star-shaped, so open balls, half-spaces, and $\mathbb{R}^n$ itself carry
trivial $\pi_1$. $\blacksquare$

The circle refuses this treatment -- the straight segment to any centre
leaves $S^1$ -- and section 3 quantifies exactly what survives the refusal.

**Quick check.**
:::note[Quick check]

1. (E) Define the induced map $f_*$ on loop classes for a basepoint-preserving continuous $f$, and verify that it preserves the product before any invariance theorem is quoted.
2. (M) Compute $i_*: \pi_1(S^1, 1) \to \pi_1(D^2, 1)$ for the boundary inclusion $i$, citing which section 1 computation certifies the target group, and describe what the once-around loop becomes under $i_*$.
3. (H) Predict the failure: homotopic maps $f, g: X \to Y$ need not send $x_0$ to the same point -- explain why the equation $f_* = g_*$ is then not even a statement between two maps sharing a codomain group, and name the object that repairs it.
4. (M) Prove the functorial identities $(g \circ f)_* = g_* \circ f_*$ and $(\mathrm{id})_* = \mathrm{id}$ directly on representatives, and name the Stage 1A structure $\pi_1$ thereby becomes.
5. (H) Connect to the hard concept: prove that a homotopy equivalence induces an isomorphism on $\pi_1$, tracking the two basepoint trails through the defining homotopies, and explain why contractible spaces land in the trivial group.
6. (M) Star-shaped case: prove every star-shaped domain of $\mathbb{R}^n$ is simply connected by contracting along the pencil of segments to the star point, and note precisely where star-shapedness is weaker than convexity.
7. (M) Variation: the annulus $S^1 \times [0,1]$ deformation-retracts onto its inner circle. Compute its $\pi_1$ and explain why the answer already anticipates section 3's circle computation.
8. (H) Drop the hypothesis: simply connected does not imply contractible -- exhibit $S^2$, cite which 3F computation proves it is not contractible, and conclude what data homology carries here that $\pi_1$ alone does not.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: look at where each induced map lands -- the two target groups differ
the moment the basepoint moves -- and recall which isomorphism of section 1.2
connects groups at different basepoints.

Slot 7: the radial contraction is a homotopy inverse to the inclusion of the
inner circle; section 2.2's corollary transfers the group computation across
it.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The map sends the class of $\alpha$ to the class of $f \circ \alpha$,
which is again a loop since $f$ carries $x_0$ to $y_0$. The product survives
verbatim: $f$ rides along both factors, so the composite loop equals the
concatenation of the composites with the same double-speed schedule -- no
homotopy anywhere in the verification.

**2.** The target group is trivial -- the disk is convex, so its loops all
contract by the straight-line argument. The once-around generator dies:
$i_*$ is the zero map from $\mathbb{Z}$, and that vanishing is precisely the
fact that powers section 3's no-retraction contradiction.

**3.** With the basepoint unpinned, $f_*$ lands in the group at $f(x_0)$ and
$g_*$ in the group at $g(x_0)$ -- different groups whenever the track is
nonconstant, so equality cannot even be typed. The repair is the homotopy's
basepoint trail $h$: the correct statement is $g_* = \beta_h \circ f_*$,
equality only after transporting across the trail.

**4.** On representatives, $g \circ (f \circ \alpha) = (g \circ f) \circ
\alpha$ is associativity of composition, so the induced classes satisfy
$g_*(f_*[\alpha]) = (g \circ f)_*[\alpha]$; the identity map fixes every
representative, hence every class. $\pi_1$ is a functor from pointed spaces
to groups -- Stage 1A's objects-and-arrows bookkeeping made spatial.

**5.** Let $g$ be a homotopy inverse. Applied to $g f \simeq \mathrm{id}_X$,
the trail makes $g_* f_*$ a basepoint-change isomorphism composed with the
identity -- bijective; symmetrically $f_* g_*$ is bijective on the other
side. Injectivity of $f_*$ and surjectivity of $g_*$ follow from the first,
the reverse pair from the second: $f_*$ is an isomorphism. For a
contractible $X$ the identity deforms to a constant map, whose group is the
one-element group -- so $\pi_1$ vanishes.

**6.** Fix the star point $x_*$. The homotopy $F(s, t) = (1-t)\gamma(s) + t
x_*$ moves each loop point along its own segment toward $x_*$, and every
such segment lies in the domain -- that is the whole hypothesis, so the
contraction never exits. Convexity demands all segments; the star demands
only those through $x_*$, a strictly weaker condition -- a four-pointed star
polygon is star-shaped without being convex.

**7.** The radial contraction is a deformation retraction: the annulus and
its inner circle are homotopy equivalent, so section 2.2's corollary imports
the group -- $\pi_1 \cong \mathbb{Z}$ generated by the core loop. The hole
is invisible to curvature and metric yet visible to loops, which is the
circle computation of section 3 worn in a thicker jacket.

**8.** $S^2$ is simply connected -- section 4 computes it by van Kampen --
yet 3F showed $H_2(S^2) \cong \mathbb{Z}$, and a contractible space has
vanishing homology above degree zero. So $\pi_1$ misses the two-dimensional
hole that homology records: the two invariants are complementary, not
nested.

The trap is asserting that homotopic maps induce equal homomorphisms without
asking where the basepoint went: the flawed shortcut conflates the pinned and
free categories -- instead of equality one gets equality only after
transporting along the trail, and ignoring it misstates every consequence
that follows.

</div>
</details>
:::

## 3. The Circle: The Winding Number Bridge

### 3.1 The Isomorphism

The model covering is $p: \mathbb{R} \to S^1$, $p(t) = e^{2\pi i t}$. Two
lifting facts, proved from the even covering of short arcs plus compactness
of $[0,1]$:

- **Path lifting.** A path $\alpha$ in $S^1$ with $\alpha(0) = p(t_0)$ has a
  unique lift $\tilde{\alpha}: [0,1] \to \mathbb{R}$ with
  $\tilde{\alpha}(0) = t_0$ and $p \circ \tilde{\alpha} = \alpha$.
- **Homotopy lifting.** The same holds for homotopies of paths, given a lift
  of the initial path.

**Theorem (the winding number).** The map
$$
w: \pi_1(S^1, 1) \to \mathbb{Z}, \qquad w([\gamma]) = \tilde{\gamma}(1),
$$
where $\tilde{\gamma}$ is the lift of $\gamma$ starting at $0$, is a group
isomorphism.

*Proof.* Well defined: a rel-endpoints homotopy of loops lifts to a homotopy
of lifted paths with both endpoints fixed, so the lifted endpoint cannot
move. Homomorphism: the lift of a concatenation is the concatenation of the
lifts, and endpoints add. Surjective: $s \mapsto p(ns)$ lifts to $t \mapsto
nt$, of winding $n$, and every integer occurs. Injective: winding zero means
the lift is a loop in $\mathbb{R}$; straight-line contraction there projects
to a contraction in $S^1$. $\blacksquare$

The integer $w([\gamma])$ is the **winding number**, the net signed count of
turns. Here is the bridge this stage exists to build. Stage 3E §2.3 defined
the degree of a smooth map $S^1 \to S^1$ by counting signed preimages of a
regular value, and proved the topological FTA on $S^2$ with that degree. For
smooth $\gamma$ the two integers agree: one invariant, two constructions.
What 3E needed regular values and transversality even to define, the lifted
endpoint hands over for every continuous loop -- the winding number **is**
the isomorphism $\pi_1(S^1) \cong \mathbb{Z}$. Not a slogan: an
identification of invariants, verified on the generators both sides call
one.

### 3.2 No Retraction, Then Brouwer

**Theorem (no retraction).** No continuous map $r: D^2 \to S^1$ satisfies
$r \circ i = \mathrm{id}_{S^1}$, where $i$ is the boundary inclusion.

*Proof.* Suppose it did. Functoriality (section 2.1) forces
$\mathrm{id}_{\mathbb{Z}} = (r \circ i)_* = r_* \circ i_*$. But $i_*:
\mathbb{Z} \to \pi_1(D^2)$ is the zero map -- the disk is convex, so section
2.3 empties its group -- and no composite through zero can be the identity of
$\mathbb{Z}$. $\blacksquare$

**Theorem (Brouwer fixed point, dimension 2).** Every continuous
$f: D^2 \to D^2$ has a fixed point.

*Proof.* If $f(x) \neq x$ always, run the ray from $f(x)$ through $x$ out to
the boundary: $r(x) = x + \lambda\,(x - f(x))$ with $\lambda > 0$ the root of
the quadratic $|x + \lambda(x - f(x))|^2 = 1$. That root depends continuously
on the coefficients, hence on $x$; on the boundary $|x| = 1$ the root is
$\lambda = 0$, so $r$ restricts to the identity on $S^1$. Then $r$ is a
retraction -- which the previous theorem forbids. $\blacksquare$

Brouwer's memoir of 1912 established the fixed point property for the ball in
every dimension; the two-dimensional case above is the one $\pi_1$ reaches
directly, the higher-dimensional proofs passing through homology (3F) or
degree (3E) instead.

### 3.3 The Fundamental Theorem of Algebra, from Loops

Stage 3E §2.3 proved the FTA with the degree of an extension $S^2 \to S^2$
and the vanishing of $H_2$ on the punctured plane -- the exact-sequence line
3F standardized. The loop proof never leaves the circle:

**Theorem.** Every [polynomial](/glossary/) $p(z) = z^n + a_{n-1}z^{n-1} + \cdots + a_0$
with $n \geq 1$ has a complex zero.

*Proof.* Suppose $p(z) \neq 0$ everywhere. On the circle $|z| = R$ with $R >
1 + \max_k |a_k|$, the leading term dominates every member of the family
$$f_t(z) = \frac{p_t(z)}{|p_t(z)|}, \qquad p_t(z) = z^n + t\,(a_{n-1}z^{n-1} + \cdots + a_0),
$$
so no $p_t$ vanishes on that circle and the $f_t$ form a homotopy of maps
$S^1 \to S^1$. The end map $f_1$ is $z \mapsto z^n/|z|^n$, of winding $n$.
Because $p$ has no zero *anywhere*, sweeping the radius from $R$ down to $0$
deforms $f_1$ through the annuli to the constant loop at the direction of
$p(0)$, of winding zero. Homotopy invariance of the winding number (section
2.2 applied through the isomorphism of 3.1) forces $n = 0$ -- contradicting
$n \geq 1$. $\blacksquare$

*Historical anchor.* Gauss's 1799 dissertation already tried to trace the
zero-locus of a polynomial across the plane -- a topological argument with a
topological gap -- and the winding proof is its rigorized descendant: the
nonvanishing that 3E extracted from degree-on-$S^2$ reappears here as a
nonzero winding with nowhere to go.

**Quick check.**
:::note[Quick check]

1. (E) Define the lift of a loop $\gamma: [0,1] \to S^1$ along $p(t) = e^{2\pi i t}$ starting at $0 \in \mathbb{R}$, and explain which property of $p$, proved from its even arcs, hands over both existence and uniqueness.
2. (M) Compute the winding numbers of the loop $e^{6\pi i s}$ and of the concatenation of $e^{2\pi i s}$ with $e^{-2\pi i s}$, then state the arithmetic rule concatenation induces on windings.
3. (H) Predict the failure: the straight-line contraction of the once-around loop works in the plane. Locate why no replacement homotopy can live inside the circle itself, and say how the lifted picture records the obstruction in one integer.
4. (M) Prove the no-retraction theorem: given $r: D^2 \to S^1$ with $r \circ i = \mathrm{id}$, apply the functor twice and write the three homomorphisms explicitly, locating the contradiction.
5. (H) Connect to the hard concept: derive Brouwer's fixed point theorem in dimension 2 from no-retraction by constructing the retraction that a fixed-point-free continuous $f$ would yield, identifying the exact place continuity of $f$ enters.
6. (M) Revisit 3E's §2.3: name the invariant its $S^2$-based proof consumed, and explain what the loop-based proof uses instead -- why does no regular value appear anywhere in the winding argument?
7. (M) For $p(z) = z^3 + iz + 5$, decide the winding of $z \mapsto p(z)/|p(z)|$ on the circle $|z| = 10$, and list the two homotopies that would crush it to a constant loop if $p$ had no zero.
8. (H) Synthesise: assemble the complete loop-proof skeleton of the fundamental theorem of algebra from items 6 and 7, and test the boundary case $n = 0$ -- where exactly does the contradiction fail to materialise?

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: any candidate contraction would lift to a homotopy of paths in
$\mathbb{R}$ with frozen endpoints -- compare the lifted endpoints of the
once-around loop with those of the constant loop and watch them disagree.

Slot 7: on a circle whose radius exceeds the coefficient sum, the degree-3
term rules the values; the remaining homotopies are the downward interpolation
of the coefficients and the inward sweep of the radius.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The lift $\tilde{\gamma}$ satisfies $p \circ \tilde{\gamma} = \gamma$
with $\tilde{\gamma}(0) = 0$. Short arcs of the circle are evenly covered, so
subdividing the domain finely enough that each segment's image fits in one
arc lets the lift continue uniquely, segment by segment -- compactness of
$[0,1]$ bounds the subdivision.

**2.** The first lifts to the path $t \mapsto 3t$: winding $+3$. The second
lifts to an out-and-back trip from $0$ to $1$ and home: winding $0$.
Concatenation adds windings, because the lift of a product is the two lifts
run consecutively and their endpoints add -- a homomorphism before any
isomorphism is proved.

**3.** The planar contraction cuts through the disk's interior, a region the
circle does not contain; and no alternative contraction stays on $S^1$, since
one would lift to a homotopy of paths in $\mathbb{R}$ with frozen endpoints
from $0$ to $1$ at every time -- yet a null-homotopic loop's lift must end
where the constant loop's does, at $0$. The integer $1$ is the obstruction,
recorded by a lifted endpoint that cannot come home.

**4.** The three maps: $i_*: \mathbb{Z} \to \pi_1(D^2)$ is zero -- convexity
empties the disk's group; $r_*: \pi_1(D^2) \to \mathbb{Z}$ is then zero too;
and functoriality demands $(r \circ i)_* = r_* i_*$. Since $r \circ i$ is the
identity of $S^1$, the left side is $\mathrm{id}_{\mathbb{Z}}$ while the
right side is the zero composite -- the identity of $\mathbb{Z}$ cannot be
zero, so $r$ cannot exist.

**5.** Assume $f(x) \neq x$ always and send $x$ to the boundary point where
the ray from $f(x)$ through $x$ exits the disk: $r(x) = x + \lambda(x -
f(x))$, $\lambda$ the positive root of $|x + \lambda(x - f(x))|^2 = 1$. That
root varies continuously with the coefficients -- this is exactly where
continuity of $f$ enters -- and on the boundary the root is $\lambda = 0$, so
$r$ fixes $S^1$ pointwise: a retraction, forbidden by item 4.

**6.** The $S^2$ proof consumed the degree of the extension -- a signed
preimage count requiring smoothness and a regular value -- together with the
vanishing of $H_2$ on the punctured plane. The loop proof's invariant is
defined on every continuous loop by lifting, so the argument reads as pure
topology: the same integer 3E measured with Jacobians, obtained without a
single [derivative](/glossary/).

**7.** On $|z| = 10$: $|z^3| = 1000$ dominates $|iz| + 5 \leq 15$, so the
cubic rules and the map is homotopic -- interpolating the lower coefficients
down to zero -- to $z \mapsto z^3/|z^3|$, of winding $+3$. Had $p$ no zero, a
second homotopy sweeping the radius inward through the zero-free region
would end at the constant loop pointing in the direction of $p(0)$, winding
$0$ against $3$.

**8.** Skeleton: assume $p$ never vanishes; on a large circle the leading
term dominates, giving winding $n \geq 1$ (item 7's first homotopy); sweep
the radius down to zero through the zero-free zone, ending at the constant
loop (item 7's second homotopy); invariance under homotopy forces $n = 0$ --
contradiction. For $n = 0$ the first homotopy is vacuous: the winding is
already $0$, no contradiction can form, and zero-free constants like
$p \equiv 1$ exist, exactly as the argument predicts.

The trap is reading the winding as an unsigned turn count: the mistake
scores the clockwise loop as $+1$ instead of $-1$ -- it is a signed net
quantity, and the flawed unsigned reading destroys additivity, which is the
entire engine of the isomorphism and of both applications.

</div>
</details>
:::

## 4. Van Kampen and Covering Spaces

### 4.1 The Theorem

Mayer-Vietoris (3F §2.3) computed homology of unions by splitting chains;
van Kampen is its fundamental-group sibling, and the splitting is
group-theoretic rather than additive.

**Theorem (Seifert-van Kampen).** Let $X = U \cup V$ with $U, V$ open and
all three of $U$, $V$, $U \cap V$ path-connected, and let $x_0 \in U \cap
V$. Then $\pi_1(X, x_0)$ is the pushout (Stage 1A) of the diagram
$$\pi_1(U, x_0) \;\longleftarrow\; \pi_1(U \cap V, x_0) \;\longrightarrow\;
\pi_1(V, x_0):
$$
the quotient of the free product $\pi_1(U, x_0) * \pi_1(V, x_0)$ -- Stage L's
amalgamated construction -- by the normal closure of the words
$i_*(\gamma)\, j_*(\gamma)^{-1}$ as $\gamma$ runs over the overlap's group.

Two corollaries carry every computation below:

1. If $U \cap V$ is simply connected, then $\pi_1(X) = \pi_1(U) *
   \pi_1(V)$.
2. If $V$ is simply connected, then $\pi_1(X)$ is $\pi_1(U)$ modulo the
   normal closure of the overlap's image.

*Free groups and presentations in one paragraph.* The wedge $\bigvee_n S^1$,
covered by two thickened halves with contractible overlap, has $\pi_1 = F_n$,
the free group on $n$ letters; attaching a 2-cell along a word $w$ adds the
relation $w = e$, because the punctured cell's loop reads $w$ along the
retraction. Van Kampen thereby converts gluing data into group presentations
$\langle S \mid R \rangle$, and every finitely presented group is the
fundamental group of some finite 2-complex: groups enter topology as
computable output rather than bookkeeping.

*Historical anchor.* Egbert van Kampen published the theorem in 1933, and
Herbert Seifert arrived at it independently in 1934 -- the modern attribution
carries both names, and the gluing-of-spaces-to-groups viewpoint is Seifert's
3-manifold inheritance.

### 4.2 The Torus

The flagship computation. Build $T^2$ as the square with side
identifications $a\, b\, a^{-1} b^{-1}$ (Stage H5's quotient construction).
Let $U$ be the torus minus one point -- it deformation-retracts onto the
figure-eight $a \vee b$ along the square's diagonal tracks -- and $V$ a small
open disk around the missing point. All three of $U$, $V$, $U \cap V$ are
path-connected, the overlap being the punctured disk, an annulus; and $V$ is
contractible, so corollary 2 applies with $\pi_1(U) = F(a, b)$, the
figure-eight being a wedge of two circles. The annulus's core loop, read
inside $U$ along the retraction, spells the rim: once around the puncture is
once around the square's boundary. Hence
$$\pi_1(T^2) = \langle a, b \mid a b a^{-1} b^{-1} = e \rangle \;\cong\;
\mathbb{Z} \times \mathbb{Z},
$$
the lone relator asserting exactly that the two generators commute.

The bridge to 3F: $H_1(T^2) \cong \mathbb{Z}^2$ there, and the answers
coincide because this $\pi_1$ is already abelian -- in general $H_1(X)$ is
the abelianisation of $\pi_1(X)$, so every loop-class computation lands one
level down in 3F's language. The Klein bottle separates the two invariants:
its presentation $\langle a, b \mid a b a^{-1} = b^{-1} \rangle$ is
non-abelian, while its abelianisation $\mathbb{Z} \oplus \mathbb{Z}/2$ is
exactly 3F's $H_1(K)$. Running the same two-disk cover on the sphere yields
$\pi_1(S^2) = 0$, confirming simply connectedness there as section 2.3
proved it for $\mathbb{R}^n$.

### 4.3 Covering Spaces and Classification

A **covering** is a map $p: \tilde{X} \to X$ such that every $x \in X$ has an
open neighborhood $N$ that is **evenly covered**: $p^{-1}(N)$ is a disjoint
union of open sets, each mapped homeomorphically onto $N$ by $p$. The model
is $p: \mathbb{R} \to S^1$, the universal cover -- arcs shorter than a
half-turn lift to countably many open intervals, and the fibre over any point
is a copy of $\mathbb{Z}$. Riemann's 1851 dissertation worked with such
covers of surfaces; Weyl's 1913 monograph gave the definition its modern
form.

Three structural facts govern the theory:

- $p_*: \pi_1(\tilde{X}, \tilde{x}_0) \to \pi_1(X, x_0)$ is injective -- a
  null-homotopic loop lifts to a null-homotopic loop, so no class dies.
- For $\tilde{X}$ connected the sheet count is constant, and it equals the
  index $[\pi_1(X) : p_*(\pi_1(\tilde{X}, \tilde{x}_0))]$: sheets are cosets
  of the image subgroup.
- **Lifting criterion.** For $Y$ path-connected and locally path-connected, a
  map $f: (Y, y_0) \to (X, x_0)$ lifts to $\tilde{f}: (Y, y_0) \to
  (\tilde{X}, \tilde{x}_0)$ if and only if
  $$
  f_*(\pi_1(Y, y_0)) \subseteq p_*(\pi_1(\tilde{X}, \tilde{x}_0)).
  $$
  Instance: the identity map of $S^1$ does not lift through the 2-fold cover
  $z \mapsto z^2$ -- the criterion would demand $\mathbb{Z} \subseteq
  2\mathbb{Z}$, false.

A cover is **universal** when its total space is simply connected; for the
circle that is $\mathbb{R} \to S^1$. Why universal covers classify: the deck
transformations of $\tilde{X} \to X$ act freely with orbit space $X$, and for
the universal cover the deck group is $\pi_1(X)$ acting on the fibre. Given
any subgroup $H \subseteq \pi_1(X)$, the orbit space $\tilde{X}/H$ is a
connected cover with $p_*(\pi_1) = H$; conversely every connected cover
embeds in $\tilde{X}$ this way, its image subgroup recovered as $p_*(\pi_1)$.
So connected covers of $X$, up to isomorphism, correspond to subgroups of
$\pi_1(X)$ -- conjugacy classes once basepoints are forgotten. The universal
cover answers to the trivial subgroup, and $\tilde{X}/\pi_1(X) = X$: the
fundamental group is literally the symmetry group of the universal cover,
and intermediate covers are its quotients. For the circle, $\mathbb{R} \to
S^1$ corresponds to $\{0\}$ and the 2-fold cover $z \mapsto z^2$ to the
index-two subgroup $2\mathbb{Z}$.

**Quick check.**
:::note[Quick check]

1. (E) Explain the van Kampen hypothesis list -- two open sets, each path-connected, the overlap path-connected, basepoint in the overlap -- and identify which categorical operation the conclusion computes, in Stage 1A and Stage L vocabulary.
2. (M) Compute the wedge of two circles with the theorem: choose $U$ and $V$, verify the three path-connectedness conditions and the contractibility of the overlap, then name the output group and its two generators.
3. (H) Predict the failure: cover $S^1$ by two overlapping arcs whose intersection has two components. What does the theorem refuse to compute here, and which wrong answer does an incautious application announce?
4. (M) Set up the torus computation: from the square with side identifications $a\, b\, a^{-1} b^{-1}$, identify the thickened figure-eight $U$, the open 2-cell $V$, and their overlap, then describe the word the overlap's generator reads around the punctured square.
5. (H) Connect to the hard concept: from the presentation with relator $a b a^{-1} b^{-1}$, deduce $\pi_1(T^2) \cong \mathbb{Z} \times \mathbb{Z}$, and explain why 3F's $H_1(T^2)$ coincides with it here while the Klein bottle's $\pi_1$ and $H_1$ part ways -- which passage connects the two in general?
6. (M) Verify that $p(t) = e^{2\pi i t}$ is a covering map: exhibit one evenly covered arc, describe the sheets lying above it and the fibre above $1$, and sketch the lift of the once-around loop starting at $0$.
7. (M) Apply the lifting criterion to the identity map of $S^1$ and the 2-fold cover $z \mapsto z^2$: compute the two subgroups involved and decide whether the lift exists, with the reason.
8. (H) Synthesise: explain why the universal cover classifies connected covering spaces -- from $\pi_1(\tilde{X}) = 0$ deduce the correspondence with subgroups of $\pi_1(X)$, name the subgroup that $\mathbb{R} \to S^1$ answers to, and say which subgroup yields the 2-fold cover of item 7.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>
<div class="wn-spoiler-body">

Slot 3: each arc is contractible, so ask what the free-product corollary
would output -- then compare against the true group of the circle computed in
section 3, and locate which overlap property failed to enforce the missing
relation.

Slot 7: compute the image of the identity's group into $\mathbb{Z}$, compute
the image of the cover's group, and test containment -- a generator of odd
winding decides it.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** The hypotheses guarantee that the overlap's loops impose coherent
relations: each relation is read once in each piece, and connectedness of the
overlap is what transports readings between any two of its points. The
output is the pushout of the diagram $\pi_1(U) \leftarrow \pi_1(U \cap V)
\to \pi_1(V)$ -- Stage 1A's universal arrow among groups, realised by Stage
L's amalgamated free product.

**2.** Let $U$ thicken the $a$-circle with two crossing arms and $V$ the
$b$-circle likewise: both open and path-connected, and $U \cap V$ a
four-armed cross, contractible. Corollary 1 applies: the group is $\pi_1(U) *
\pi_1(V)$ with each factor $\mathbb{Z}$ -- the free group $F(a, b)$, the
first non-abelian group this course has extracted from pure gluing data.

**3.** Each arc is contractible, so an incautious application of corollary 1
would announce the trivial group -- $0 * 0$. The truth is $\mathbb{Z}$:
with the overlap in two pieces, the two halves cannot coordinate their
contractions, and the missing relation is precisely the generator.
Connectedness of $U \cap V$ is what guarantees the imposed relations are
complete, and without it the theorem simply declines to speak.

**4.** $U$ is the torus minus a point, which retracts along the square's
diagonals onto $a \vee b$; $V$ is a small open disk swallowing the puncture;
the overlap is that disk minus its centre -- an annulus. The annulus's core,
read in $U$ along the retraction, spells the rim word $a\, b\, a^{-1}
b^{-1}$: one trip around the puncture equals one trip around the boundary.

**5.** The relator equates $a b$ with $b a$, so the generators commute and
the quotient of $F(a, b)$ by it is the free abelian group of [rank](/glossary/) two. 3F's
$H_1(T^2) = \mathbb{Z}^2$ matches because abelianisation changes nothing
here -- the group is already abelian. The Klein bottle's relator $a b
a^{-1} = b^{-1}$ fails to commute its generators, so its group is
non-abelian while its abelianisation $\mathbb{Z} \oplus \mathbb{Z}/2$ is
3F's $H_1$ -- the general passage connecting the two invariants is
abelianisation.

**6.** An arc of angle under $\pi$, say the right half-circle, has preimage
the disjoint union of open intervals $(k - \tfrac{1}{4}, k + \tfrac{1}{4})$
over $k \in \mathbb{Z}$, each mapped homeomorphically onto the arc:
countably many sheets. The fibre above $1$ is $\{0, \pm 1, \pm 2, \ldots\}$,
a copy of $\mathbb{Z}$, and the once-around loop lifts to the path $t
\mapsto t$, running from sheet $0$ to sheet $1$.

**7.** A lift of the identity would need $\mathrm{id}_*(\mathbb{Z}) =
\mathbb{Z}$ to sit inside the image group of the 2-fold cover, which is
$2\mathbb{Z}$ -- a loop of winding $m$ lifts to winding $m/2$, [integral](/glossary/) only
when $m$ is even. $\mathbb{Z} \not\subseteq 2\mathbb{Z}$: no lift exists.
The criterion's containment is a real restriction, not a formality.

**8.** The universal cover's group is trivial, so its image subgroup is
$\{e\}$; its deck group is $\pi_1(X)$ acting freely, and quotienting by any
subgroup $H$ produces a cover whose image is exactly $H$. Conversely, every
connected cover's own universal map embeds it into $\tilde{X}$ with $H$
recovered as its image -- covers up to isomorphism correspond to subgroups,
up to conjugacy once basepoints are forgotten. For the circle, $\mathbb{R}
\to S^1$ answers to the trivial subgroup, and $z \mapsto z^2$ to
$2\mathbb{Z}$, of index two.

The trap is treating corollary 1 as needing only a union of path-connected
pieces: the fallacy forgets that the overlap itself must be
path-connected -- on the two-arc cover of the circle it computes the trivial
group instead of $\mathbb{Z}$ -- and the error is fatal rather than
repairable, since instead of a small correction the theorem's conclusion is
simply false without it.

</div>
</details>
:::

## Stage Gate

- Paths and rel-endpoints homotopy defined; concatenation made $\pi_1(X,
  x_0)$ a group, with the three reparametrisation homotopies (associativity,
  identity, reversal) constructed and checked.
- Basepoint change via $\beta_h$ proved an isomorphism, well defined only up
  to inner automorphism; canonical precisely when the group is abelian.
- Induced maps $f_*$ shown to form a functor on pointed spaces; homotopy
  invariance proved with the basepoint track; homotopy equivalences induce
  isomorphisms; $\mathbb{R}^n$ and star-shaped domains simply connected.
- $\pi_1(S^1) \cong \mathbb{Z}$ via the lifted endpoint; no-retraction and
  Brouwer's fixed point in dimension 2 derived; the FTA re-proven on the
  circle alone, with 3E §2.3's degree identified as the same integer.
- Van Kampen stated and applied: the wedge computed as $F_2$, the torus as
  $\langle a, b \mid a b a^{-1} b^{-1} \rangle \cong \mathbb{Z} \times
  \mathbb{Z}$ from the square gluing; presentations read off attaching words.
- Coverings defined with the three lifting and index facts; the lifting
  criterion stated and applied against $z \mapsto z^2$; universal covers
  shown to classify connected covers by subgroups of $\pi_1$.

## Problems

The stage gate is passed when all six items are verified and the QC ladders
are completed above the passing threshold. For deeper practice: compute
$\pi_1$ of the Klein bottle directly from its square gluing and reconcile the
answer with 3F's $H_1$, run van Kampen on the genus-2 surface's octagon to
obtain the presentation with ten relators collapsed to one, and trace how the
lifting criterion rules which maps $\mathbb{R} \to S^1$ admit
reparametrisations through $z \mapsto z^k$.

## Where to Go Next

Stage 3G closes Hatcher chapter 1: the circle computed, unions glued, covers
classified. Two continuations open. The first runs through the abelianisation
bridge of section 4.2: $H_1(X) \cong \pi_1(X)^{ab}$ turns every loop-class
computation into a 3F homology computation one level down, and the torus and
Klein bottle are the first witnesses. The second widens the lens: covering
spaces are the prototype of fibre bundles and connections (Stage N §5), van
Kampen's pushout is the template for every gluing theorem in higher homotopy
theory, and Stage N §1 -- which surveyed this material in one section --
now has its full-length companion.
