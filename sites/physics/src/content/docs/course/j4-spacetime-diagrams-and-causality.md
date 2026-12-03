---
title: "J4: Spacetime Diagrams and Causality"
description: "Minkowski's 1908 union of space and time: worldlines and light cones, the elsewhere that no signal can reach, the velocity-addition formula that keeps 0.8c plus 0.8c below c, and the tachyon telephone that shows why faster-than-light breaks before-and-after."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-j
categories:
  - course
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"name": "Home", "url": "https://physics.wyattau.com"},
    {"name": "The Course", "url": "https://physics.wyattau.com/course"},
    {"name": "Stage J", "url": "https://physics.wyattau.com/course/"},
    {"name": "J4: Spacetime and Causality", "url": "https://physics.wyattau.com/course/j4-spacetime-diagrams-and-causality/"}
  ]
}
</script>

**Recall prompts.** Before reading: can anything outrun light? If two
ships each move at $0.8c$ toward each other, what do they measure?
What lives inside a light cone? Failure to answer is the signal to
read closely.

**The Defect.** Relativity's causality is taught as the slogan
"nothing travels faster than light," which is false as stated
(shadows, laser spots, and phase patterns can outrun light; none of
them carry information) and obscures the real structure. The
physics: spacetime splits into three causal zones relative to any
event, and the zone boundaries are light's own worldlines. The
forbidden thing is not speed but *causal influence outside the
cone*: a faster-than-light signal lets some frames see a reply
arrive before its message was sent, and physics' ability to say
"before" is what keeps the universe's history consistent.

**The One-Line Reveal.** Draw time upward and space sideways, and
each event carries a double cone of possible influence: worldlines
inside the cone are causal, worldlines outside belong to "elsewhere,"
and the velocity-addition formula is the geometry that keeps every
worldline inside its cone.

**History.** Hermann Minkowski delivered "Raum und Zeit" to the
1908 Congress of German Scientists, opening with the sentence that
made the four-dimensional union permanent ("henceforth space by
itself and time by itself are doomed to fade away into mere
shadows") and recasting Einstein's algebra as geometry: worldlines,
light cones, and the interval. Einstein initially dismissed the
formalism as superfluous bookkeeping, then built general relativity
(1915) inside it, and spacetime diagrams became physics' native
language. The velocity-addition formula's experimental verification
arrives hourly: every accelerator adding beam velocities, every
GPS calculation, every pion experiment adding pion speed to light
speed and getting less than $c$. The tachyon telephone is Richard
Tolman's 1917 illustration of why the causal structure is not
negotiable.

## 1. Worldlines, Light Cones, and Elsewhere

In a spacetime diagram (one space dimension against time, scaled so
light's worldlines sit at $45^\circ$), every object traces a
**worldline**, and the speed's slope can never exceed $45^\circ$.
Each event carries a **light cone**: its future cone collects every
point it can influence, its past cone every point that could have
influenced it. Everything outside both cones is **elsewhere**:
events that can neither touch nor have touched the given event,
because reaching them would require speed beyond $c$. The interval
sign sorts the zones: timelike separations (inside the cone) admit
causal order with a frame-independent before-and-after; spacelike
separations (elsewhere) have *no* invariant order, which is why
relativity of simultaneity cannot cause contradictions: nothing
causal lives there.

## 2. Velocity Addition, and the Causal Wall

Compose velocities relativistically:

$$
u = \frac{v + u'}{1 + vu'/c^2}
$$

Two ships closing at $0.8c$ each measure the other at $0.976c$, not
$1.6c$: the denominator grows exactly as fast as the numerator, and
no sum of sub-light speeds escapes. The cleaner addition law is
*rapidity* ($\varphi = \operatorname{artanh}(v/c)$), which adds
linearly: the ships' rapidities sum to $2.20$, and $\tanh(2.20) =
0.976$. Rapidity is why accelerators speak of it, and the formula's
message is geometric: Lorentz transformations are hyperbolic
rotations, and hyperbolic angles add; the light cone is the fixed
diagonal no rotation crosses. Tolman's tachyon telephone shows the
wall's purpose: a signal instant in one frame arrives *before it
was sent* in another (J1's simultaneity mixing applied to spacelike
signals), enabling a reply to precede the original, and with it
logical catastrophe. The ban on superluminal *signals* is
causality's insurance policy.

**Ponder (attempt the telephone).** Attempt Tolman's loop: Alice
sends an instantaneous FTL signal to Bob moving away at $v$; Bob
replies instantaneously in *his* frame. Attempt to show that
Alice receives the reply before she sent the original, and identify
which J1 fact the loop exploits.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

"Instantaneous" means lying along a constant-time line in the
sender's frame; but Bob's constant-time lines are tilted (J1's
simultaneity mixing), so Alice's outgoing signal, instantaneous in
her frame, lands in Bob's *past* by his accounting, and his
instantaneous reply lands in Alice's past too: the reply arrives
before the question. The loop exploits exactly the relativity of
simultaneity: for spacelike separations (and instantaneous
transfer is maximally spacelike), before-and-after is not
invariant, so an FTL signal can be "before its own cause." The
cone's rule is not a speed police; it is the only wall that keeps
"reply precedes question" impossible, and every speculative FTL
scheme (wormholes with time machines, tachyons) runs into the same
bookkeeping.

</div>
</details>

**Ponder (attempt the addition).** Attempt to derive the velocity-
addition formula from the Lorentz transformations: compose two
transformations ($u'$ in a frame moving at $v$), and verify that
$0.8c + 0.8c$ becomes $0.976c$, and that any $u' = c$ stays $c$.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Apply both transformations: $x'' = \gamma_v(x' + vt')$ with
$x' = \gamma_u(x_\text{rest} + u't')$; solving for the composed
speed gives $u = (v + u')/(1 + vu'/c^2)$, the denominator arising
from the $t'$-mixing term (J1's cost, again). Check: $0.8 + 0.8$
over $1 + 0.64$ gives $1.6/1.64 = 0.976c$; and with $u' = c$,
$u = (v + c)/(1 + v/c) = c$ exactly, the formula's built-in
promise that light leads every race in every frame: the second
postulate is the velocity law's fixed point.

</div>
</details>

:::note[Quick check]

1. (E) Sketch the three causal zones of an event, and state what can
   cross into each.
2. (E) Compute the composed speed of $0.6c$ and $0.6c$, and the same via
   rapidities.
3. (M) State why spacelike-separated events have no invariant order,
   and why that cannot cause causal contradictions.
4. (M) A muon lives $2.2\,\mu\text{s}$ proper. Compute its rapidity if
   $\gamma = 10$, and its speed.
5. (M) Trap: "relativity forbids anything from moving faster than
   light." Decide what is forbidden, and give two things that do
   move faster without carrying information.
6. (M) Two events are simultaneous in one frame and separated by
   $3\times10^8\,\text{m}$. Compute their interval's sign, and
   state which zone they occupy.
7. (H) Decide why the light cone's $45^\circ$ boundary is the same line
   in every frame, and what that means for the cone's universality.
8. (H) Synthesise with J1 and D1: state which postulate sets the cone's
   opening, and what the cone does to J1's "elsewhere" versus D1's
   gravity reach (which extends without limit).


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Future cone (influenceable), past cone (could have
influenced), elsewhere (neither); only worldlines *inside* the
cones connect causally, and crossing into elsewhere requires speed
beyond $c$. The tempting shortcut is reading diagram axes as sharing one simultaneity; the mistake is that tilted axes carry their own time slices, and events ordered in one frame can be unordered in another only outside the light cone. **2.** $(0.6 + 0.6)/(1 + 0.36) = 1.2/1.36 \approx
0.882c$; rapidities: $2\times\operatorname{artanh}(0.6) =
2\times0.693 = 1.386$, $\tanh(1.386) = 0.882$: same answer, the
linear way. **3.** No invariant order: some frames rank A before B,
others reverse them, and none is wrong, because no signal links
them. Causal contradictions need causal links, and spacelike pairs
have none. **4.** $\gamma = \cosh\varphi = 10$ gives $\varphi =
\operatorname{arcosh}10 \approx 2.99$; $v/c = \tanh(2.99) \approx
0.995$: the muon's rapidity is the additive thing its engineers
track. **5.** Forbidden: *signals*, anything carrying cause to
effect. Shadows sweeping a wall, a laser spot across the Moon's
face, and phase velocities all exceed $c$ while carrying no
information: the ban is on causality's messengers, not on geometry.
**6.** $\Delta t = 0$ gives interval $=-\Delta x^2 < 0$
(spacelike): the pair lies in each other's elsewhere, orderable
either way, causal to neither. **7.** Light's worldlines are the
fixed diagonals because $c$ is invariant under every Lorentz
transformation: the cone is not a frame's property but spacetime's,
identical for all observers through every event. **8.** The second
postulate sets the cone's opening angle ($c$ is the slope); J1's
"elsewhere" is the cone's outside, where simultaneity is
negotiable because causality is absent, while D1's gravity reaches
without limit (general relativity's field extends everywhere at
the speed $c$ in changes, and static fields fill spacetime): the
cone governs news, not the field's quiet presence.

</div>
</details>

:::

## Worked Example: The Two Ships

**Problem.** Two ships approach a station from opposite sides, each
moving at $0.8c$ relative to the station. Compute each ship's speed
relative to the other, the closing rate in the station's frame, and
decide what relativity changed about the "obvious" answer.

**Solution.** Relative speed via the addition formula with $v = u' =
0.8c$:

$$
u = \frac{0.8c + 0.8c}{1 + 0.64} = \frac{1.6}{1.64}\,c \approx
0.976c
$$

The station, of course, sees the gap closing at $1.6c$: *closing
rates are not velocities*, and nothing in relativity forbids a
distance between two objects from shrinking faster than light,
because a shrinking distance is not a thing moving and carries no
information. What relativity changed is the ships' mutual
measurement: each sees the other at $0.976c$, gamma $4.6$, and each
ship's own light cone remains uncrossed. The separation rate's
$1.6c$ and the velocity's $0.976c$ are different quantities wearing
similar clothes, and the confusion between them is half of all
"relativity allows superluminal" claims on the internet. $\blacksquare$

## Common Pitfalls

- **Confusing closing rates with velocities.** Distances between
  two moving objects can shrink at any rate; velocities are
  worldline slopes, and only they are capped.
- **Forgetting which frames the formulas connect.** The addition
  formula composes two inertial frames; accelerating ships need
  rapidity bookkeeping piecewise, which is how real trajectory
  software works.
- **Imagining the light cone as a light beam.** It is the causal
  boundary, the set of all possible $c$-speed worldlines through an
  event; light merely travels at the boundary because photons are
  massless.
- **Reading the block universe as a physics claim about fatalism.**
  The four-dimensional union says all events sit in one geometry;
  what "now" means across the cosmos is outside physics' ledger,
  and the theory is silent where measurement is absent.

## Cross-References

- **[J1: The Two Postulates](/course/j1-the-two-postulates/)**: the
  postulates whose transformations this geometry is.
- **[J2: Time Dilation](/course/j2-time-dilation-and-length-contraction/)**:
  the proper times along these worldlines.
- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: gravity's
  reach versus the cone's limit.
- **[Stage K: Quantum Foundations](/hub/)**: entanglement's
  correlations, which ride no worldline and carry no signal.
