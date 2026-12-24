---
date: 2026-12-18T10:24:00+00:00
title: Calculus of Variations
tags:
  - Physics
  - University
description: "The calculus of variations: the fundamental lemma, the brachistochrone, the catenary, the soap film, and the Euler-Lagrange equation behind them."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "1 Classical Mechanics", "url": "https://physics.wyattau.com/1-classical-mechanics"}, {"name": "18 Calculus Of Variations", "url": "https://physics.wyattau.com/1-classical-mechanics/calculus-of-variations"}]
}
</script>

## Recall prompts

Attempt these from memory before reading.

- What does the fundamental lemma of the calculus of variations assert, and why does its proof need a bump function?
- Which curve solves the brachistochrone problem, and which functional does it minimize?
- Why is a hanging chain a catenary but a suspension-bridge cable a parabola?
- Which surface of least area spans two coaxial rings, and what happens to it when the rings are pulled apart?
- How does Hamilton's principle turn mechanics into a variational problem?

## Motivation: problems where the unknown is a whole curve

Ordinary calculus finds the point where a function has a minimum: you vary a
number, the output is a number. The calculus of variations varies a whole
function: the unknown is a curve $y(x)$, the output is a number such as the
time of descent or the [potential energy](/glossary/) of a hanging chain, and you seek the
curve that makes that number stationary. The number is a *functional*, a map
from functions to reals written as an integral,

$$
S[y] = \int_{x_1}^{x_2} F(y, y', x)\, dx,
$$

and a curve $y(x)$ is stationary when the change $\delta S$ vanishes to first
order for every allowed wiggle $\eta(x)$ that keeps the endpoints fixed. This
chapter builds that statement from the ground up. The fundamental lemma is the
engine (proved in full here, retiring the Ponder item on it in §3.2 of the
Lagrangian Mechanics chapter), the brachistochrone, the catenary, and the
soap film are the three classic problems that show the engine working, and
the Euler-Lagrange equation
is the machine itself. Chapter 6 of Taylor's *Classical Mechanics* covers the
same ground; this page carries the derivation history and the traps the
textbook exercises assume you already know.

### 18.1 The Fundamental Lemma, proved

**Lemma (fundamental lemma of the calculus of variations).** Let $h(x)$ be
continuous on $[x_1, x_2]$. If

$$
\int_{x_1}^{x_2} h(x)\, \eta(x)\, dx = 0
$$

for *every* smooth function $\eta(x)$ with $\eta(x_1) = \eta(x_2) = 0$, then
$h(x)$ is identically zero on the interval.

_Proof._ Suppose the conclusion fails: since $h$ is continuous, some interior
point $x_0$ has $h(x_0) \neq 0$; take the case $h(x_0) > 0$. Continuity gives
a neighbourhood $(x_0 - \epsilon, x_0 + \epsilon)$, kept strictly inside
$(x_1, x_2)$, on which $h(x) > h(x_0)/2 > 0$. Now choose $\eta$ to be a *bump
function*: smooth, non-negative, equal to $1$ at $x_0$, and supported entirely
inside that neighbourhood, so it vanishes at both endpoints as required. Then

$$
\int_{x_1}^{x_2} h\, \eta\, dx
= \int_{x_0 - \epsilon}^{x_0 + \epsilon} h\, \eta\, dx
\geq \frac{h(x_0)}{2} \int_{x_0 - \epsilon}^{x_0 + \epsilon} \eta\, dx > 0,
$$

contradicting the hypothesis that the integral vanishes for every such
$\eta$. The case $h(x_0) < 0$ is identical with the signs flipped. Hence
$h \equiv 0$. $\blacksquare$

The bump is the whole trick: the lemma holds for *all* admissible $\eta$, so
you are free to choose one that isolates any suspected nonzero spot of $h$ and
forces the integral to notice it. No smoothness of $h$ beyond continuity is
needed, and the proof shows why the hypothesis must quantify over every
$\eta$: a single unlucky test function would miss a nonzero $h$ that is
orthogonal to it. This is the step that upgrades "first-order variation
vanishes" into an equation the curve must satisfy pointwise, and it is what
retires the chapter-3 Ponder: the proof lives here, complete.

### 18.2 The brachistochrone: the fastest slide

**Problem.** A bead starts at rest at $A$ and slides without [friction](/glossary/) along a
wire to a lower point $B$. Which wire shape gives the shortest travel time?
Time is the functional: with $y$ measured *downward* from $A$, energy
conservation gives $v = \sqrt{2gy}$ and $ds = \sqrt{1 + y'^2}\, dx$, so

$$
T[y] = \int_A^B \frac{ds}{v} = \int_{x_A}^{x_B} \sqrt{\frac{1 + y'^2}{2gy}}\; dx.
$$

Galileo argued in his 1638 *Dialogo* that the arc of a circle is the fastest
connector between two points at different heights. The instinct is natural --
a circle is the roundest curve on offer -- but it is wrong: an appropriately
placed arc of a *cycloid* beats every circle, and beats the straight line too.
The straight chord is the shortest path in length, yet a bead on a cycloid,
which drops steeply at first to buy speed early, arrives sooner.

The problem became a public challenge in 1696 when Johann Bernoulli posted it
in the *Acta Eruditorum*, addressed to "the sharpest mathematicians of all the
world." Leibniz, l'Hopital, and both Bernoullis solved it within months.
Isaac Newton, provoked by a copy forwarded from Brussels, solved it the same
night after a day at the Royal Mint and had the answer published anonymously
in the *Philosophical Transactions*; Bernoulli recognized the author
instantly, writing that he knew the lion by its claw (*tanquam ex ungue
leonem*). The episode is the founding spectacle of the calculus of variations:
one problem, one new subject.

**The solution.** Applying the machinery of §18.5 to the integrand
$F = \sqrt{(1 + y'^2)/y}$ (the constant $2g$ is immaterial) yields the first
integral $y(1 + y'^2) = 2a$ for some constant $a$. This is solved
parametrically by the cycloid generated by a circle of radius $a$ rolling
under the starting point:

$$
x = a(\theta - \sin\theta), \qquad y = a(1 - \cos\theta),
$$

since then $y' = \cot(\theta/2)$ and $y(1+y'^2) = 2a$ identically. Descending
along the arc takes $t = \theta \sqrt{a/g}$, so a bead released from *any*
point on an inverted cycloid reaches the bottom in the same time
$\pi\sqrt{a/g}$ -- Huygens had found this tautochrone in 1659, two decades
before Bernoulli's challenge, and used it to design a pendulum that keeps
isochronous swings.

### 18.3 The catenary: the hanging chain

**Problem.** A chain of fixed length $L$ hangs from two pegs. The chain
settles into the shape that minimizes gravitational potential energy, which
puts the chain's mass elements as low as possible:

$$
V[y] = w \int y \, ds = w \int_{x_1}^{x_2} y \sqrt{1 + y'^2}\, dx,
\qquad
\int_{x_1}^{x_2} \sqrt{1 + y'^2}\, dx = L.
$$

The fixed-length condition is a *constraint*, handled by a Lagrange
multiplier $\lambda$: minimize $\int (wy + \lambda)\sqrt{1 + y'^2}\, dx$.
There is no explicit $x$ in the integrand, so the Beltrami first integral of
§18.5 applies and gives $(wy + \lambda)/\sqrt{1 + y'^2} = C$. Solving this
first-order equation by separating variables produces

$$
y = a \cosh\frac{x - x_0}{a} + y_0,
$$

the **catenary**, where $a = C/w$ sets the width-to-droop ratio. It is not a
parabola. The parabola appears when the load is uniform *per horizontal
metre*, as for a suspension-bridge cable carrying a heavy deck; the free
chain's load is uniform per *arc length*, and that difference reshapes cosh
out of a quadratic. Near the lowest point a catenary and its parabola
approximation nearly coincide, which is why the naked eye cannot separate
them -- a [power](/glossary/) line sagging between pylons is a catenary, a bridge cable is
a parabola, and the distinction is a standard exam trap.

Flip the catenary upside down and it becomes the strongest arch: an inverted
catenary transfers load purely as compression along the arch, with no bending
stress. Robert Hooke stated the correspondence in 1675 as a Latin anagram,
unveiled after his death: *as hangs the flexible line, so but inverted will
stand the rigid arch*. Antoni Gaudi drew the inverted catenary ropes for the
Colonia Guell chapel before building in stone, and Eero Saarinen's Gateway
Arch in St. Louis is a flattened inverted catenary in stainless steel.

### 18.4 The soap film: minimal surfaces and the catenoid

**Problem.** A soap film spans a wire frame. Surface tension stores energy
$\gamma$ per unit area, so an open film, which feels equal pressure on both
faces, settles into the shape of least area. The quantity nature minimises is
a functional of a whole surface, the two-dimensional descendant of the length
and energy functionals above. For the classic wire-frame experiment, two
coaxial rings of radius $R$ separated by a distance $h$, symmetry reduces the
surface to a profile curve $y(x)$ revolved about the axis, and the area
functional is

$$
A[y] = 2\pi \int_{-h/2}^{h/2} y \sqrt{1 + y'^2}\, dx,
\qquad y(\pm h/2) = R.
$$

**The catenoid.** The integrand has no explicit $x$, so the Beltrami identity
of §18.5 applies and hands down $y/\sqrt{1 + y'^2} = a$ for some constant $a$.
Separating variables and integrating, with the origin centred on the waist,
gives

$$
y = a \cosh\frac{x}{a},
$$

the catenary of §18.3 revolved about its axis. The film between two rings is a
**catenoid**, and the third variational classic turns out to be the second one
in rotation. The boundary condition $y(\pm h/2) = R$ reads $R = a \cosh(h/2a)$,
and it pins $a$ only while the rings are close enough: writing $u = h/2a$, the
existence condition is $\cosh u / u = 2R/h$, and since $\cosh u/u$ has a
minimum near $1.51$, no catenoid exists once $h$ exceeds about $1.33\,R$.

**Stationary is not stable.** For rings closer than the critical separation
the equation $R = a \cosh(h/2a)$ has *two* solutions: a narrow-waisted
catenoid and a fat-waisted one. The Euler-Lagrange equation certifies both as
stationary, but only the narrow one is a local minimum; the fat one is a
saddle, and no film ever settles on it. Pull the rings past the critical
separation and the catenoid disappears as a stationary point altogether: the
film snaps into two flat disks, one across each ring, even though that shape
was a competitor all along. This is the deepest lesson the physical problem
teaches: $\delta A = 0$ selects *candidates*, and nature then performs the
extra test of least area among them. The calculus finds stationary points;
physics chooses minimisers.

**Sphere versus catenoid: the pressure term.** An open film has zero pressure
difference and therefore zero *mean curvature*: that is what the
minimal-surface condition says. A soap bubble is a different variational
problem. It encloses gas at pressure $\Delta p$ above the ambient air, and the
stationary condition balances surface energy against pressure [work](/glossary/),
$\gamma\, dA = \Delta p\, dV$. For a sphere this reads

$$
\gamma\,(8\pi R\, dR) = \Delta p\,(4\pi R^2\, dR)
\quad\Longrightarrow\quad
\Delta p = \frac{2\gamma}{R},
$$

the **Young-Laplace relation**: the bubble's mean curvature is fixed and
nonzero, not zero. A real bubble has two surfaces, inner and outer, which
doubles the area gained per $dR$ and gives $\Delta p = 4\gamma/R$. So the
sphere film and the catenoid are both Euler-Lagrange outputs, but of two
different functionals: pure area produces minimal surfaces with zero mean
curvature, area biased by a pressure term produces surfaces of constant mean
curvature. A film stretched across a single hoop lies flat; blown outward it
swells into a spherical cap precisely because enclosed gas has switched on the
pressure term.

**The wire-frame experiment.** Dip any bent wire into soap solution and the
film snaps to its shape at once. Plateau's classic demonstrations (1873) showed
films on polygonal frames settling into ruled minimal surfaces in real time: a
physical computer solving a variational problem by relaxation. The set-up also
inherits the sliding-boundary subtlety of Mistake 3 below. Where the film is
free to slide along its support, the boundary term survives integration by
parts and contributes a natural boundary condition, the film meeting the wire
at a right angle; fixed rings kill the boundary term, free wires revive it.

### 18.5 The Euler-Lagrange equation: the machine

Both solved problems were produced by one derivation. Consider the functional
$S[y] = \int F(y, y', x)\, dx$ with endpoints fixed, and wiggle the curve to
first order: $y \to y + \epsilon\, \eta$, where $\eta$ is smooth and vanishes
at both ends. Expanding to first order in $\epsilon$,

$$
\delta S = \epsilon \int_{x_1}^{x_2}
\left( \frac{\partial F}{\partial y}\, \eta
+ \frac{\partial F}{\partial y'}\, \eta' \right) dx.
$$

Integrate the $\eta'$ term by parts:

$$
\int \frac{\partial F}{\partial y'}\, \eta'\, dx
= \left[ \frac{\partial F}{\partial y'} \eta \right]_{x_1}^{x_2}
- \int \frac{d}{dx}\left( \frac{\partial F}{\partial y'} \right) \eta\, dx,
$$

and the boundary bracket dies because $\eta$ vanishes at both endpoints.
What survives is $\int \big( \partial F/\partial y -
\frac{d}{dx}(\partial F/\partial y') \big) \eta\, dx$. Stationarity means
this vanishes for *every* admissible $\eta$, and the fundamental lemma of
§18.1 converts that into the pointwise statement

$$
\boxed{\;\frac{\partial F}{\partial y}
- \frac{d}{dx}\left( \frac{\partial F}{\partial y'} \right) = 0,\;}
$$

the **Euler-Lagrange equation**. It is a second-order ordinary differential
equation for the optimal curve, and the two examples above are exactly its
outputs: the brachistochrone integrand yields $y(1+y'^2) = 2a$ and the
cycloid; the catenary integrand yields cosh. When $F$ has no explicit $x$,
multiplying the Euler-Lagrange equation by $y'$ and rearranging gives the
**Beltrami identity**,

$$
F - y' \frac{\partial F}{\partial y'} = \text{const},
$$

which is the first integral both solutions above used to descend to a
first-order equation.

The same derivation with $x \to t$ and $F \to L(q, \dot q, t)$ is the
derivation of Lagrangian mechanics: Hamilton's principle $\delta \int L\, dt
= 0$ states that the physical path makes the action stationary, and the lemma
turns that into the Euler-Lagrange equations of motion used throughout
chapter 3. The two halves of the track are therefore one subject viewed from
two sides. The action principle is the *variational statement*: nature
chooses the stationary curve. Noether's theorem (chapter 5) is the *symmetry
consequence*: each continuous symmetry of the action integrand yields a
conserved quantity. The Beltrami identity is even the pattern in miniature --
no explicit $x$ in $F$ is a symmetry under shifts of the independent
variable, and the constant it pays out is the analogue of energy
conservation, exactly as time-translation symmetry pays out the Hamiltonian
in §5.5.

### 18.6 Geodesics on a sphere: shortest paths that curve

**Problem.** Find the shortest paths on a sphere of radius $R$. Arc length is
the functional; with spherical angles and a general parameter $\lambda$,

$$
S[\theta, \phi] = R \int \sqrt{\dot\theta^2 + \sin^2\theta\, \dot\phi^2}\; d\lambda,
$$

where dots now mean $d/d\lambda$. The coordinate $\phi$ is absent from the
integrand, so $\partial S/\partial \dot\phi =
R \sin^2\theta\, \dot\phi / \sqrt{\dot\theta^2 + \sin^2\theta \dot\phi^2}$ is
conserved along the path -- Clairaut's relation in embryonic form, and the
same cyclic-coordinate mechanism that gave [momentum](/glossary/) conservation in chapter
3. Its consequences: the extremal paths are arcs of **great circles**,
circles whose centre is the sphere's centre. Meridians of longitude are great
circle arcs, as is the equator.

The **latitude trap** is the instructive failure. A parallel of latitude
$\theta = \theta_0$ looks straight on a Mercator chart and runs at constant
height, but it is a geodesic only at the equator. Test it: on the parallel
$\dot\theta = 0$, the $\theta$ Euler-Lagrange equation demands
$\sin\theta \cos\theta\, \dot\phi^2 = 0$, which fails for any
$0 < \theta_0 < \pi/2$. A flight from Madrid to New York does not follow the
constant-latitude line the flat map suggests; it arcs toward the pole,
because that great circle is shorter. The flat map is a projection, not the
geometry, and reading geodesics off a chart repeats Galileo's circle error in
a new costume: trusting the wrong representation of the space. The rhumb
line of constant compass bearing, the sailor's classic, is likewise not the
shortest sea route.

## Intuition

Variational problems feel strange because you are never told what to
differentiate: the unknown is a curve and every point of it is a decision.
The resolution is the same three-step loop every time. Write the quantity as
an integral. Wiggle the unknown curve slightly and compute the first-order
change. Observe that the change factors into $\eta$ times some expression,
and let the fundamental lemma set that expression to zero pointwise. The
lemma is the transfer of power from "vanishes for all wiggles" to "vanishes
at every point," and everything else -- brachistochrone, catenary,
geodesics, and all of Lagrangian mechanics -- is that one transfer applied to
a new integrand.

## Common Mistakes

**Mistake 1: Minimizing the wrong functional.** The brachistochrone minimizes
*time*, not distance; the shortest chord loses to the cycloid. Before
computing, ask what physical quantity the integral represents. Writing
$\int ds$ where the problem says $\int ds/v$ produces a plausible-looking,
completely different extremal -- usually the straight line, which is exactly
the answer intuition already suggested and exactly the wrong one.

**Mistake 2: Catenary versus parabola.** A free-hanging chain carries load
uniformly along its own arc length and hangs in a cosh curve; a
suspension-bridge cable carries the deck's weight uniformly per horizontal
metre and hangs in a parabola. Both curves sag, both pass through the same
endpoints, and they differ by a few percent near the bottom -- enough to pass
a visual inspection, not enough to pass a derivation.

**Mistake 3: Treating the endpoints as optional.** The derivation integrates
the $\eta'$ term by parts and discards the boundary bracket *because* $\eta$
vanishes at both endpoints. If an endpoint is free to slide -- along a curve,
say, as in soap-film problems -- the boundary term survives and contributes a
separate *natural boundary condition*. Forcing fixed endpoints on a problem
with sliding endpoints silently drops half the equations of motion.

## Interleaving problems

Mix these with material from Lagrangian mechanics, Noether's theorem and the
Hamiltonian chapters.

1. (Lagrangian.) Derive the equations of motion for a pendulum from Hamilton's
   principle, and identify which step is the fundamental lemma.
2. (Noether.) For the spherical geodesic functional, exhibit the cyclic
   coordinate, name the symmetry responsible, and match it to a row of the
   chapter-5 correspondence table.
3. (Hamiltonian.) Show that the Beltrami identity is the $x$-analogue of the
   energy first integral $h = \dot q\, \partial L/\partial \dot q - L$.
4. (Catenary.) Set up the soap film between two coaxial rings as a variational
   problem with area as the functional, and show the extremal is a catenoid,
   the surface of revolution of the catenary. §18.4 works the derivation in
   full, including the stability twist.
5. (Geodesics.) Show that on a flat plane the geodesic functional reproduces
   the straight line, and explain why every straight line on the plane is a
   great circle in the limiting sense.

:::note[Quick check]

1. (E) State the conclusion of the fundamental lemma in one sentence.
2. (E) In the lemma's proof, what role does the bump function play?
3. (M) Write the time functional for the frictionless brachistochrone, with $y$ measured downward from the start.
4. (M) Why did Galileo's circular-arc instinct fail for the fastest-descent problem?
5. (M) Reduce the brachistochrone Euler-Lagrange equation to its first integral using the absence of explicit $x$.
6. (H) Why is a free hanging chain a cosh curve while a suspension-bridge cable hangs as a parabola?
7. (H) How does the Lagrange multiplier enter the catenary problem, and what does the constraint enforce?
8. (H) Attempt the tautochrone claim: compute the descent time along the cycloid parametrization and confirm it is release-point independent.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slots 4 and 8: for slot 4, compare how much speed each curve buys in the first stretch of the drop, before comparing total lengths. For slot 8, substitute $\theta$ as the parameter, use $v = \sqrt{2gy}$, and watch $\sqrt{a/g}$ come out front.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** A continuous function whose integral against every smooth endpoint-vanishing test function is zero must vanish identically on the interval. **2.** It isolates any suspected nonzero spot of the integrand: smooth, compactly supported inside the neighbourhood where the function keeps its sign, it turns the integral strictly positive or negative there, contradicting the hypothesis. **3.** $T = \int ds/v$ with $ds = \sqrt{1+y'^2}\,dx$ and $v = \sqrt{2gy}$, so the integrand is $\sqrt{(1+y'^2)/(2gy)}$; the functional rewards early speed, not short length. **4.** The circle buys speed too slowly near the top; dropping steeply at the start converts height into [velocity](/glossary/) sooner, and the extra path length is repaid with interest, so the cycloid beats every circular arc. **5.** No explicit $x$ means the Beltrami combination $F - y' \partial F/\partial y'$ is constant; for $\sqrt{(1+y'^2)/y}$ it evaluates to $1/\sqrt{y(1+y'^2)} = \text{const}$, i.e. $y(1+y'^2) = 2a$. **6.** Load placement differs: chain weight is uniform per arc length, deck weight per horizontal metre; the first variation then produces cosh in one case and a quadratic in the other. **7.** The multiplier $\lambda$ adjoins the fixed-arc-length constraint to the energy functional, making the augmented integrand $(wy + \lambda)\sqrt{1+y'^2}$; the constraint enforces inextensibility of the chain. **8.** With $y = a(1-\cos\theta)$ the speed is $\sqrt{2ga(1-\cos\theta)}$ and $ds = 2a\sin(\theta/2)\,d\theta$, so $dt = \sqrt{a/g}\, d\theta$ and the total is $\pi\sqrt{a/g}$, no matter the release point -- adapted from Taylor's ch. 6 treatment.

The trap on this block is optimizing the wrong currency: the brachistochrone minimizes time and the catenary minimizes energy, and each curve is the fingerprint of its own integrand -- swap them and every derivation quietly dies.

</div>
</details>

:::

:::note[Quick check]

1. (E) Write the Euler-Lagrange equation for a functional $S[y] = \int F(y, y', x)\, dx$.
2. (E) Derive the Beltrami identity's conservation claim from the absence of explicit $x$.
3. (M) Show how integration by parts plus the fundamental lemma turns stationarity into a pointwise equation.
4. (M) Match each of the three variational problems to its conserved quantity: geodesic on a sphere, brachistochrone, catenary.
5. (M) Explain how Hamilton's principle makes Lagrangian mechanics a variational theory.
6. (H) Why are parallels of latitude not geodesics on a sphere, and why is the equator the exception?
7. (H) How do the action principle and Noether's theorem divide the labour between them?
8. (H) Attempt the great-circle claim for Madrid-New York: explain why the flight path arcs poleward rather than following constant latitude, after Mercator's chart is ruled out as a guide.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slots 3 and 6: for slot 3, track where the boundary terms die and what survives to meet the test functions. For slot 6, evaluate the $\theta$ equation on a curve of constant $\theta_0$ and see which factor refuses to vanish.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\partial F/\partial y - \frac{d}{dx}(\partial F/\partial y') = 0$: a second-order equation for the stationary curve, holding at every point between the fixed ends. **2.** If $x$ is absent, multiply the Euler-Lagrange equation by $y'$ and recognize a total derivative: $\frac{d}{dx}(F - y' \partial F/\partial y') = 0$, so that combination is conserved along the optimal curve. **3.** The first-order change is $\int (\partial F/\partial y)\,\eta + (\partial F/\partial y')\,\eta'\, dx$; parts moves the derivative onto the $y'$-term, the boundary bracket dies because $\eta$ vanishes at the ends, and the lemma reads off the integrand as zero pointwise. **4.** Sphere: the Clairaut-type combination $\sin^2\theta\,\dot\phi/\sqrt{\dot\theta^2+\sin^2\theta\,\dot\phi^2}$ from the cyclic longitude. Brachistochrone: $y(1+y'^2)$, from the Beltrami identity. Catenary: $(wy+\lambda)/\sqrt{1+y'^2}$, likewise from Beltrami. **5.** Hamilton asserts the physical trajectory makes $\int L\,dt$ stationary among curves with fixed endpoints; the variational machine of this chapter then emits exactly the Euler-Lagrange equations of chapter 3. **6.** On $\theta = \theta_0$ the $\theta$ equation reduces to $\sin\theta_0\cos\theta_0\,\dot\phi^2 = 0$, which fails for any interior latitude; only $\theta_0 = \pi/2$ (or a pole) kills the factor, so the equator alone qualifies -- the governing relation, named after Clairaut, blocks every interior latitude. **7.** The action principle selects the motion: among all admissible paths, the stationary one is physical. Noether handles its symmetries: each continuous invariance of the action converts into a conserved quantity, per chapter 5. **8.** The chart's straight lines are rhumb lines of constant bearing, an artifact of Mercator's conformal projection; the metric's true minimizers are great circles, which on that route bend toward the pole to cut the chord through higher latitudes -- the naive error is trusting the map over the manifold.

The trap here is the model mistaking the representation for the space: a flat chart, a local sketch, or a power-line sag all look straight, but each variational problem answers only to its own metric and integrand -- Mercator flattery is not geometry.

</div>
</details>

:::

:::note[Quick check]

1. (E) Set up the area functional for a surface of revolution $y(x)$ revolved about the $x$-axis, and attach the two ring boundary conditions.
2. (M) Apply the Beltrami identity to that functional and derive the catenoid profile $y = a \cosh(x/a)$.
3. (M) Show that a catenoid through two rings of radius $R$ exists only while the separation $h$ stays below about $1.33\,R$, using $R = a \cosh(h/2a)$.
4. (M) Derive the Young-Laplace relation $\Delta p = 2\gamma/R$ for a single spherical film from the balance of surface energy against pressure work.
5. (M) A real soap bubble carries $\Delta p = 4\gamma/R$ rather than $2\gamma/R$. Account for the factor of two.
6. (H) Attempt the stability classification: for rings closer than the critical separation the equation $R = a \cosh(h/2a)$ has two solutions. Which one does the film choose, and what is the other one?
7. (H) Trap: "the Euler-Lagrange equation hands you the shape the film actually takes." Dissect the claim, using the double-disk competitor.
8. (H) Explain how a single stretched hoop can support both a flat disk and a spherical cap, and which term of the functional separates the two cases.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 6: decide which of the two branches has the smaller area, and recall what
a saddle point means for a system seeking a minimum.

Slot 8: ask what physically differs between an open film and one that
encloses gas, then find where that difference enters the mathematics.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $A[y] = 2\pi \int y \sqrt{1+y'^2}\, dx$ with $y$ held at the ring radius at both ends: the area of the surface swept when the profile curve spins about the axis, with the film's endpoints pinned to the rings. **2.** An integrand with no explicit $x$ makes $F - y' \partial F/\partial y'$ constant, which here evaluates to $y/\sqrt{1+y'^2} = a$; integrating $y' = \sqrt{(y/a)^2 - 1}$ by separating variables delivers the cosh. **3.** With $u = h/2a$ the boundary condition becomes $\cosh u / u = 2R/h$; that left side has a minimum near $1.51$, so once $2R/h$ drops below it, no waist size $a$ meets the rings and the extremal ceases to exist. **4.** Blowing the radius out by $dR$ buys area $8\pi R\, dR$ at the price of pressure work $\Delta p\, 4\pi R^2\, dR$; stationarity equates the two and hands over $\Delta p = 2\gamma/R$. **5.** A bubble has two surfaces, one at each interface, so the area gained per $dR$ doubles, and the pressure required to balance the doubled cost doubles with it. **6.** The narrow-waisted branch is the local minimum and the film takes it; the fat-waisted branch is a saddle, stationary but unstable, and no film ever settles there. **7.** The equation certifies stationarity only. The film compares all candidates and keeps the least area, and past the critical separation the two-disk competitor beats every catenoid, which is why the film snaps; the calculus finds extrema, nature finds minima. **8.** Across an open hoop both faces feel the same pressure, the pressure-work term is absent, and least area demands zero mean curvature, hence flat. Enclose gas and stationarity acquires the pressure term, whose surfaces of constant mean curvature are spheres; the enclosed gas is the entire difference.

The trap on this block is reading stationarity as selection: the Euler-Lagrange equation nominates candidates, and the snap to the double disk shows that nature holds the final vote on which candidate becomes the film.

</div>
</details>

:::

## Cross-References

- **[Lagrangian Mechanics](/1-classical-mechanics/lagrangian-mechanics/)**: Hamilton's principle is this chapter's machine applied to $L = T - V$; §3.2's Ponder on the lemma is retired here.
- **[Noether's Theorem and Conservation Laws](/1-classical-mechanics/noether-s-theorem-and-conservation-laws/)**: Every continuous symmetry of the action integrand is a conserved quantity.
- **[Generalised Coordinates and Constraints](/1-classical-mechanics/generalised-coordinates-and-constraints/)**: Lagrange multipliers for the catenary's fixed-length constraint.

## Related in this track

- [Hamiltonian Mechanics](/1-classical-mechanics/hamiltonian-mechanics/)
- [Small Oscillations and Normal Modes](/1-classical-mechanics/small-oscillations-and-normal-modes/)
- [Classical Field Theory](/1-classical-mechanics/classical-field-theory/)
