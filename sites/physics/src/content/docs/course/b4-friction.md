---
title: "B4: Friction and the Models of Contact"
description: "Friction's two empirical laws, their three-century paper trail from Leonardo's notebooks to Bowden and Tabor's asperities, why the coefficient belongs to the pair rather than the material, and the sliding angle that measures it."
date: 2026-11-28T00:00:00+00:00
tags:
  - physics
  - course
  - stage-b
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
    {"name": "Stage B", "url": "https://physics.wyattau.com/course/"},
    {"name": "B4: Friction", "url": "https://physics.wyattau.com/course/b4-friction/"}
  ]
}
</script>

**Recall prompts.** Before reading: Which is larger, static or kinetic
friction, and why? Does the friction force depend on the contact area?
What does friction oppose: motion, or something else? Failure to answer
is the signal to read closely.

**The Defect.** Friction is taught as a coefficient looked up in a
table: $\mu$ for rubber, $\mu$ for steel, multiply by normal force,
done. Three defects hide in that practice. The coefficient belongs to
the *pair* of surfaces and their condition, not to either material:
rubber on dry asphalt and rubber on ice are different pairs. The "laws"
are empirical models, not laws of nature: they hold approximately, over
limited speed and load ranges, for dry unbonded surfaces. And the
mechanism, why friction should be proportional to load at all, is
invisible in the table: without it, the area paradox (wider tyres do
not grip better) looks like nature being arbitrary.

**The One-Line Reveal.** Friction is the resistance of microscopic
contact junctions, and the real contact area is thousands of times
smaller than the apparent one: proportional-to-load, area-independent
friction is what junctions of that kind must produce.

**History.** Leonardo da Vinci's notebooks (around 1493) record the
first systematic friction experiments, including the area-independence
result, written two centuries before Newton. Guillaume Amontons
rediscovered the laws in 1699, at the Académie where the finding was
received with suspicion; Charles-Augustin de Coulomb's 1785 memoir
added the distinction between static and kinetic friction and the load
proportionality across materials. The mechanism arrived in the 1950s:
F. P. Bowden and David Tabor, at Cambridge, showed that real surfaces
touch only at microscopic asperities, that the *real* contact area is
proportional to load, and that junctions weld or deform there. The
table's coefficient is the visible shadow of that microscopic picture.

## 1. The Two Laws, Stated as Models

**Static friction** holds a body at rest against an attempted slide,
and it is an *inequality*:

$$
f_s \le \mu_s N
$$

It adjusts itself to whatever the situation needs, up to a ceiling:
push lightly and friction pushes back lightly; push at the ceiling and
the body breaks loose. **Kinetic friction** acts during sliding, and it
is an equality with a direction:

$$
f_k = \mu_k N \quad \text{opposing the relative sliding}
$$

Two empirical regularities carry the chapter. First,
$\mu_s > \mu_k$: once sliding starts, the resistance drops, which is
why a heavy crate jerks into motion and why anti-lock brakes hold the
wheel at the edge of slipping, on the stronger side of the boundary.
Second, friction is approximately independent of the apparent contact
area, the result Leonardo recorded and Amontons rediscovered, and the
mechanism below explains why it must be so.

## 2. The Mechanism: Asperities and Real Area

Every surface, however polished, is a mountain range under magnification.
Two surfaces touch only where their highest asperities meet: the *real*
contact area is a tiny fraction of the *apparent* one, and it grows in
proportion to the load, because more load crushes more asperities into
contact. At those junctions, atoms bond or deform, and sliding must
shear the junctions. The chain closes: real area $\propto$ load, shear
strength of junctions roughly constant, so friction $\propto$ load,
regardless of the apparent area. Area independence is not an accident
of the model; it is the model's central prediction. The picture also
explains the pair-dependence: junction chemistry differs between steel
on steel and steel on ice, so $\mu$ belongs to the couple.

**Ponder (attempt the ordering).** A crate sits on concrete. You push
below the threshold and nothing happens; you push past it and the same
crate slides with less resistance than it budged with. Attempt to explain why the
resistance *drops* on motion, from the junction picture.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

At rest, junctions have time to creep, settle, and partially weld: the
surfaces cold-weld at the asperities, and breaking those bonds takes
the larger static force. In motion, each junction is broken before it
fully re-forms and the surfaces ride on a skimming contact: the
kinetic coefficient rides below the static one. The gap between
$\mu_s$ and $\mu_k$ is bonding time made visible, and it is why sudden
brakes beat slow slides, and why earthquakes (rock faces doing the same
thing at scale) slip in jumps.

</div>
</details>

**Ponder (attempt the paradox).** Racing cars use wide tyres, yet the
model says friction is independent of contact area. Attempt to resolve
the contradiction precisely: what does the classroom model omit, and
what does the wide tyre actually buy?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The classroom model assumes dry, unbonded, non-deforming surfaces at
moderate loads: under those assumptions area genuinely does not
matter. Racing tyres violate every clause: rubber is deformable and
viscoelastic, the tread shears and recovers, heating softens it, and
the real contact area grows with width in a way that adds grip the
simple model never counted. The resolution is not that the model is
wrong but that its domain, A1's lesson again, excludes sticky
deformable pairs. The wide tyre buys real area and rubber's shear
losses, which the dry-wood-on-stone coefficient table knows nothing
about.

</div>
</details>

:::note[Quick check]

1. (E) (E) State both friction laws with their inequality/equality structure,
   and say why one is an inequality.
2. (E) (E) A crate needs $200\,\text{N}$ to start sliding and $160\,
   \text{N}$ to keep sliding, with $N = 500\,\text{N}$. Compute both
   coefficients.
3. (M) (M) Derive the sliding angle: the incline angle $\theta_s$ at which a
   block breaks loose, and show $\tan\theta_s = \mu_s$.
4. (M) (M) Decide whether friction always opposes motion, and give the two
   standard counterexamples where friction drives the motion.
5. (M) (M) Trap: "since $\mu_s > \mu_k$, an object once moving is easier to
   keep moving; therefore friction is less at higher speeds."
   Distinguish the static-kinetic boundary from speed dependence.
6. (M) (M) Why do the coefficients belong to the *pair* of surfaces? Give one
   pairing change that transforms the coefficient.
7. (H) (H) Compute the maximum speed for a car on an unbanked curve of radius
   $r = 50\,\text{m}$ with $\mu_s = 0.7$, from $\mu_s m g = m
   v^2/r$.
8. (H) (H) Synthesise with A1: state the friction "laws" as a model with a
   domain, naming two regime changes the table ignores.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

The trap is treating friction as always opposing motion: STATIC friction opposes the TENDENCY to move -- its direction is whatever prevents sliding, not necessarily opposite to the velocity.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Static: $f_s \le \mu_s N$, an inequality because the force
adjusts to the need up to the ceiling. Kinetic: $f_k = \mu_k N$, an
equality because sliding fixes the resistance. **2.**
$\mu_s = 200/500 = 0.40$ and $\mu_k = 160/500 = 0.32$: static above
kinetic, the ordering the junction picture requires. **3.** At the
break-loose point $mg\sin\theta_s = \mu_s mg\cos\theta_s$, the
mass cancels, and $\tan\theta_s = \mu_s$: pour sand on a surface
until it slides and you have measured $\mu_s$ with a protractor.
**4.** Friction opposes *relative sliding* of the surfaces. Walking:
static friction pushes you forward while your foot pushes back. Car
tyres: the driven tyre's contact patch pushes the car forward against
its backward slide-attempt. **5.** The $\mu_s$-to-$\mu_k$ drop happens
at the *breakaway boundary*, not gradually with speed; over ordinary
speed ranges $\mu_k$ is roughly constant, and the two statements live
on different sides of the junction-bonding boundary. **6.** Junction
chemistry and roughness are properties of the couple: steel on ice
($\mu \approx 0.03$) versus steel on steel (dry, $\mu \approx
0.7$, and galling to a welded seizure) is the same metal meeting a
different partner. **7.** $v = \sqrt{\mu_s g r} =
\sqrt{0.7 \times 9.81 \times 50} \approx 18.5\,\text{m/s}
\approx 67\,\text{km/h}$: static friction, at its ceiling, is the
entire cornering force. **8.** The model's domain: dry surfaces,
unbonded, moderate load and speed, no lubricant film. Regime changes
it ignores: lubrication (a fluid film replaces junction shearing,
$\mu$ drops a hundredfold) and ultrahigh vacuum clean-metal contact
(junctions weld outright, seizure instead of sliding).

The trap is applying the theorem without verifying its hypotheses: each condition is load-bearing -- dropping any one invalidates the conclusion.

</div>
</details>

:::

## Worked Example: The Unbanked Curve

**Problem.** A car of any mass takes a flat curve of radius
$r = 50\,\text{m}$ on dry asphalt ($\mu_s = 0.7$). Compute the
maximum speed without sliding, and the same on wet asphalt
($\mu_s = 0.4$).

**Solution.** The cornering force is static friction at its ceiling:
$\mu_s m g = m v^2/r$. The mass cancels:

$$
v = \sqrt{\mu_s g r} = \sqrt{0.7 \times 9.81 \times 50} \approx
18.5\,\text{m/s} \approx 67\,\text{km/h}
$$

Wet: $v = \sqrt{0.4 \times 9.81 \times 50} \approx 14\,\text{m/s}
\approx 50\,\text{km/h}$. The rain multiplies the square root of the
coefficient ratio, $\sqrt{0.4/0.7} \approx 0.76$: a $24\%$ speed
reduction for a $43\%$ grip loss, because the square root softens
everything. The mass cancellation is the model's quiet gift: loaded or
empty, the same curve has the same limit. $\blacksquare$

## Common Pitfalls

- **Opposing the wrong thing.** Friction opposes *relative sliding of
  the surfaces*, not motion of the body: the driven wheel and the
  walking foot are propelled by it.
- **Applying kinetic friction before the break-loose decision.** Ask
  first whether the body slides: if not, static friction is whatever
  the force balance demands, up to $\mu_s N$.
- **Trusting the coefficient across conditions.** Wet, icy, dusty, hot,
  or rolling contact changes the pair; the table's number is for the
  table's conditions.
- **Using the normal force carelessly.** $N$ is the surface's push,
  not always $mg$: on an incline it is $mg\cos\theta$, and in an
  accelerating lift it is neither.

## Cross-References

- **[B3: Force Inventories](/course/b3-force-inventories/)**: the
  diagram that decides where friction acts and which way it points.
- **[B2: Newton's Three Laws](/course/b2-newtons-three-laws/)**: the
  second law that turns $f = \mu N$ into motion.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the curve this
  chapter's worked example only grazes.
- **[The Course Map](/hub/)**: Stage B's place in the dependency order.
