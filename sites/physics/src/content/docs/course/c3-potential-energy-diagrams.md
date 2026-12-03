---
title: "C3: Potential Energy Diagrams: Reading Motion from a Picture"
description: "The graph that solves problems before the algebra: force as minus the slope, turning points where the energy line meets the curve, stability read off the curvature, and the Lennard-Jones well that yields a bond length, a dissociation energy, and a vibrational frequency."
date: 2026-11-29T00:00:00+00:00
tags:
  - physics
  - course
  - stage-c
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
    {"name": "Stage C", "url": "https://physics.wyattau.com/course/"},
    {"name": "C3: Potential Energy Diagrams", "url": "https://physics.wyattau.com/course/c3-potential-energy-diagrams/"}
  ]
}
</script>

**Recall prompts.** Before reading: What does the slope of a potential
energy graph tell you? Where on the graph is a body fastest, and where
does it stop? What distinguishes a stable equilibrium from an unstable
one? Failure to answer is the signal to read closely.

**The Defect.** Potential energy is introduced as a formula to be
evaluated, $mgh$ or $\tfrac{1}{2}kx^2$, and the graph of $U(x)$ is drawn
as an illustration of the formula. It is not an illustration. The graph
*is* the problem: slope gives force, height differences give speed, and
curvature gives stability, so a single curve answers questions that
would otherwise need the equation of motion integrated. The defect is
that students can compute $U$ and cannot read it, so a question phrased
as a picture (where does this body turn around? is this position
stable?) looks like a different subject from the algebra they practised.

**The One-Line Reveal.** Force is minus the slope of the potential
energy, so $U(x)$ is a landscape and the body is a marble rolling on it:
the energy line marks the marble's altitude, the crossings are its
turning points, and the curvature of a valley floor is the spring
constant of the small oscillations inside it.

**History.** The potential function entered mechanics as Joseph-Louis
Lagrange's device in the *Mécanique analytique* (1788), where forces
deriving from a single position-dependent function made the equations
uniform; George Green gave the object its modern name in his 1828
*Essay on the Application of Mathematical Analysis to the Theories of
Electricity and Magnetism*, an essay printed privately and ignored for
two decades. The stability question was settled in the same period by
Samuel Earnshaw's 1842 theorem: no arrangement of static charges can be
a stable equilibrium, because a potential can never have a minimum in
free space, only saddle points. Earnshaw's result is the diagram's
second-derivative rule applied to three dimensions, and it is why
magnetic levitation needs diamagnets, superconductors, or active
feedback rather than a clever arrangement of permanent magnets.

## 1. Force Is Minus the Slope

Work done by a conservative force is the drop in potential energy,
$W = -\Delta U$, and work over a small displacement is $F_x\,dx$, so

$$
F_x\,dx = -dU \quad\Longrightarrow\quad F_x = -\frac{dU}{dx}
$$

The minus sign is the whole physics: the force points *downhill*. A
body at the bottom of a well feels no force at all, a body on a slope
feels a force proportional to the steepness, and a body on a flat
plateau feels nothing and stays where it is put.

## 2. Turning Points and the Allowed Region

Total energy $E = K + U$ is fixed, and $K \ge 0$, so the body can only
be where $U(x) \le E$. Draw the horizontal line at height $E$: the
body moves inside the segments below it, and the crossings $U(x) = E$
are the **turning points**, where $K = 0$ and the body reverses. Speed
is greatest where the curve is lowest, by $v = \sqrt{2(E - U)/m}$, so
the shape of the well *is* the speed profile. If $E$ rises above a rim,
the motion escapes to infinity and the body is unbound: bound orbits
below the rim, scattering above it, the same picture that will separate
planets from comets in Stage D.

## 3. Equilibrium and Stability from Curvature

Equilibrium needs $F = 0$, that is $dU/dx = 0$: a flat point. Whether
the equilibrium survives a nudge is decided by the second derivative.
At a minimum, $d^2U/dx^2 > 0$, a displacement meets a restoring force
and the body oscillates: **stable**. At a maximum, $d^2U/dx^2 < 0$,
the force pushes the displacement further: **unstable**. At an
inflection, the leading behaviour is cubic and the equilibrium is
marginal, neither restoring nor expelling to first order. Near a
stable minimum the curve is a parabola with curvature $k = d^2U/dx^2$,
so the small oscillations are simple harmonic with

$$
\omega = \sqrt{\frac{U''(x_0)}{m}}
$$

which is how a complicated potential becomes a spring for small
disturbances: the approximation that built the whole of molecular
spectroscopy and, later, quantum field theory.

**Ponder (attempt the landscape).** A marble sits in a valley whose rim
on the left is lower than its rim on the right. Attempt to read the
full behaviour from the graph: where is it fastest, where does it turn
if released from the left rim, what happens if released from the right
rim, and what distinguishes the two outcomes?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Fastest at the valley floor, where $U$ is least and the slope is zero.
Released from the left rim, the marble has just enough energy to reach
the floor, climb the right slope, and stop at the same height on the
right side, a turning point inside the well: it oscillates forever
between the two points at equal height, the left rim being the energy
line's height. Released from the right rim, the energy line sits above
the left rim, so the marble crosses the left crest and escapes: bound
oscillation becomes unbounded escape, and the difference is a single
comparison of heights.

</div>
</details>

**Ponder (attempt Earnshaw).** Attempt to see why a static arrangement
of electric charges cannot trap a charge in three dimensions. Start
from the shape of a single charge's potential, then attempt to build a
bowl for a test charge out of other charges, and watch what the
superposition does to the curvatures.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The potential of one point charge is $kq/r$, a function that curves
*up* away from a positive charge in every direction and *down* toward
it for a negative one: its second derivatives cannot all share the
sign a bowl needs. Summing many charges sums curvatures in each
direction independently, and the electrostatic potential in empty
space obeys Laplace's equation, $\nabla^2 U = 0$, so the three
curvatures must sum to zero. A sum of three numbers that vanishes
cannot be positive in all three: at least one direction curves down.
Every equilibrium is a saddle, stable in some directions and unstable
in at least one, which is Earnshaw's theorem. Trapping needs a
non-Laplacian field: diamagnetism, a superconductor's expulsion, or
active feedback.

</div>
</details>

:::note[Quick check]

1. (E) A potential is $U(x) = \tfrac{1}{2}kx^2$ with $k = 40\,\text{N/m}$.
   Compute the force at $x = 0.2\,\text{m}$, and state its direction.
2. (E) For $U(x) = ax^4 - bx^2$ with $a, b > 0$, find every equilibrium
   and classify each by the second derivative.
3. (M) A particle of total energy $E = 5\,\text{J}$ moves in a well whose
   minimum is $0\,\text{J}$ at $x = 0$. Compute its speed at the
   bottom for $m = 0.5\,\text{kg}$, and describe the turning points.
4. (M) State why the body cannot be found where $U(x) > E$, in classical
   mechanics, and name the theory where the statement fails.
5. (M) Trap: "at the bottom of the well the force is zero, so a body
   placed there stays at rest forever." Decide what the trap confuses,
   and what happens to a body given a small push.
6. (M) A bond potential has $U''(r_0) = 57\,\text{J/m}^2$ and the reduced
   mass is $1.6 \times 10^{-26}\,\text{kg}$. Compute the vibrational
   angular frequency and convert it to a wavenumber in $\text{cm}^{-1}$.
7. (H) Decide, from the graph alone, how the period of oscillation in a
   well changes as the energy line rises, and why the harmonic
   approximation fails first at large amplitude.
8. (H) Synthesise with C2: the loop-the-loop's minimum height came from a
   speed condition. Decide how the same problem looks on a $U(x)$
   diagram along the track, and where the turning point sits.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $F = -kx = -8\,\text{N}$, toward $x = 0$: the restoring sign the
minus in $-dU/dx$ supplies. **2.** $U' = 4ax^3 - 2bx = 0$ gives
$x = 0$ and $x = \pm\sqrt{b/(2a)}$; at $x = 0$, $U'' = -2b < 0$,
unstable (a hilltop between two wells); at the two outer points,
$U'' = 12ax^2 - 2b = 4b > 0$, stable: a double well, the shape behind
spontaneous symmetry breaking. **3.** $v = \sqrt{2E/m} =
\sqrt{20} \approx 4.5\,\text{m/s}$; turning points where $U = 5$,
symmetric about the bottom, and the body oscillates between them.
**4.** $K = E - U$ would be negative, and kinetic energy cannot be
negative. Quantum mechanics breaks the statement: a particle leaks into
the classically forbidden region with exponentially small amplitude,
the tunnel effect. **5.** The trap confuses equilibrium (zero force)
with stability (restoring force after a displacement). A small push at
the bottom meets a restoring force and the body oscillates about the
bottom; a push at a hilltop meets an expelling force and the body
leaves. **6.** $\omega = \sqrt{57/1.6\times10^{-26}} \approx
6.0 \times 10^{13}\,\text{rad/s}$; the wavenumber is
$\omega/(2\pi c) \approx 6.0\times10^{13}/(1.88\times10^{11})
\approx 317\,\text{cm}^{-1}$. **7.** The period grows with energy in
every well that flattens near its rim, because the body spends longer
in the shallow outer regions; the harmonic approximation assumes
constant curvature, and rising energy samples the curvature's
variation, so the period becomes energy-dependent, the anharmonicity
that molecular spectra measure as overtone shifts. **8.** Plot
$U(y) = mgy$ along the track with the loop's top at height $2R$; the
energy line must clear the top *and* leave enough kinetic energy there
for the centripetal demand, so the turning point of the motion is the
release height and the constraint enters as a minimum speed at the
loop's apex rather than as a wall: the graph carries the energy
bookkeeping, B5's force condition carries the contact.

</div>
</details>

:::

## Worked Example: The Argon Dimer

**Problem.** Two argon atoms interact through the Lennard-Jones
potential

$$
U(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} -
\left(\frac{\sigma}{r}\right)^{6}\right]
$$

with $\varepsilon = 1.66 \times 10^{-21}\,\text{J}$ and
$\sigma = 3.40 \times 10^{-10}\,\text{m}$. Find the equilibrium
separation, the well depth, and the small-oscillation frequency for
two argon atoms (each $40\,\text{u}$).

**Solution.** Equilibrium sets $dU/dr = 0$:

$$
\frac{dU}{dr} = \frac{4\varepsilon}{\sigma}\left(-12x^{-13} +
6x^{-7}\right) = 0 \quad\Rightarrow\quad x^6 = 2,
\qquad r_0 = 2^{1/6}\sigma \approx 3.82 \times 10^{-10}\,\text{m}
$$

The depth at $r_0$ is $U(r_0) = 4\varepsilon(1/4 - 1/2) = -\varepsilon$:
$1.66 \times 10^{-21}\,\text{J}$, about $120\,\text{K}$ in temperature
units, which is why argon liquefies only when cooled below roughly
$150\,\text{K}$. The curvature at the bottom:

$$
U''(r_0) = \frac{4\varepsilon}{\sigma^2}\left(156x^{-14} -
42x^{-8}\right) \approx \frac{57\,\varepsilon}{\sigma^2} \approx
0.82\,\text{N/m}
$$

and with the reduced mass $\mu = 20\,\text{u} = 3.3 \times
10^{-26}\,\text{kg}$,

$$
\omega = \sqrt{\frac{U''}{\mu}} \approx 5.0 \times
10^{12}\,\text{rad/s}, \qquad \tilde\nu = \frac{\omega}{2\pi c}
\approx 27\,\text{cm}^{-1}
$$

in the range the argon dimer's vibrational spectrum shows. One curve
gave a bond length, a binding energy, and a vibration frequency; the
experiment that measures the third confirms the curvature of the first
two. $\blacksquare$

## Common Pitfalls

- **Dropping the minus sign in $F = -dU/dx$.** The force points
  downhill, and the sign is the difference between a restoring spring
  and a runaway.
- **Calling a zero-force point stable.** $U' = 0$ is equilibrium; the
  second derivative decides whether the equilibrium survives a nudge.
- **Reading turning points as stopping places.** The body reverses
  there; it does not rest, and the speed is zero for an instant only.
- **Treating $U$ as an absolute quantity.** Only differences and slopes
  enter, so the zero of the graph is a choice, and the same physics
  comes from any vertical shift.

## Cross-References

- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the
  work-energy theorem whose endpoint-independence defines $U$.
- **[B5: Circular Motion](/course/b5-circular-motion/)**: the
  centripetal condition that the loop-the-loop graph must carry.
- **[C4: Collisions](/course/c4-collisions/)**: the same energy line,
  now read for two bodies at once.
- **[Stage D: Gravity and Orbits](/hub/)**: the $1/r$ well whose bound
  and unbound branches separate planets from comets.
