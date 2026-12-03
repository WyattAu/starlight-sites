---
title: "C5: Angular Momentum Conservation: Gyroscopes and Stability"
description: "Why a spinning top refuses to fall and instead sweeps a slow cone, the precession rate tau over L, the three principal axes and the one that tumbles, and the honest physics of why a bicycle stays upright."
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
    {"name": "C5: Gyroscopes and Stability", "url": "https://physics.wyattau.com/course/c5-angular-momentum-conservation/"}
  ]
}
</script>

**Recall prompts.** Before reading: Why does a spinning top not fall over?
What does a torque perpendicular to angular momentum change: the
magnitude, or the direction? Which of a book's three axes is unstable
when you toss it spinning? Failure to answer is the signal to read
closely.

**The Defect.** Angular momentum conservation is delivered as one
sentence plus the skater, and then gyroscopes arrive as magic: the top
leans but does not fall, the bicycle stays up, the compass holds north,
the bullet flies straight. The defect is a missing vector fact. Torque
perpendicular to $\mathbf{L}$ cannot change $|\mathbf{L}|$; it changes
the *direction* of $\mathbf{L}$, and a direction that rotates at a fixed
angle from vertical is a cone, which is precession. Without that
picture, students invent a "gyroscopic force" that opposes gravity,
which is wrong twice: gravity's torque is fully present, and it is
spent turning the axis sideways rather than tipping it down. The second
missing fact is that spin stability depends on *which* axis is spun, and
the middle one is a trap.

**The One-Line Reveal.** A torque perpendicular to a large angular
momentum rotates it rather than removing it, so the axis sweeps a cone
at rate $\Omega = \tau/L$, and among a body's three principal axes the
largest and smallest are stable while the intermediate one tumbles.

**History.** Hipparchus discovered the precession of the equinoxes
around 127 BC by comparing star coordinates with Babylonian records,
finding that the whole celestial frame drifts by about one degree per
century; the motion is Earth's own gyroscopic precession, 26,000 years
per circuit, explained only after Newton. Léon Foucault built and named
the gyroscope in 1852, suspending a spinning rotor so that it held its
axis while Earth turned beneath it, the first laboratory demonstration
of the planet's rotation. Hermann Anschütz-Kaempfe's 1908 gyrocompass
turned the demonstration into navigation, and the ensuing patent dispute
with Elmer Sperry drew in Albert Einstein as an expert witness, a
reminder that a conserved vector is worth arguing over in court. The
intermediate-axis instability has a modern face: Vladimir Dzhanibekov
watched a wingnut flip over and over aboard Soyuz T-13 in 1985, the
effect now named for him, and the same theorem governs every tumbling
satellite.

## 1. Torque Turns the Axis

Differentiate $\mathbf{L} = I\boldsymbol{\omega}$ for a symmetric body
spinning fast about its symmetry axis. The torque is

$$
\boldsymbol{\tau} = \frac{d\mathbf{L}}{dt}
$$

and for a torque perpendicular to $\mathbf{L}$, the change $d\mathbf{L}$
is perpendicular to $\mathbf{L}$: the vector swings without growing or
shrinking. Its tip traces a circle, so the axis sweeps a cone of
half-angle $\theta$ at the precession rate

$$
\Omega = \frac{\tau}{L} = \frac{Mgr}{I\omega}
$$

for a top whose centre of mass sits a distance $r$ from the pivot. Fast
spin means large $L$, which means slow precession: a top spun hard
wobbles lazily, and a top spun slowly wobbles fast and then falls, which
is the observation that makes the formula believable. Earth precesses by
the same arithmetic, with the Moon and Sun torquing the equatorial bulge
and $L$ enormous, giving one circuit in 26,000 years.

## 2. Stability Belongs to the Axis

A rigid body has three principal axes with moments $I_1 \le I_2 \le I_3$.
Spin it about the largest or the smallest and it holds; spin it about the
intermediate one and any wobble grows, the body flipping end over end at
intervals. The reason is the same vector picture: a small perturbation
adds a component of $\mathbf{L}$ about another axis, and the torque it
generates either restores the axis (stable) or drives it further
(unstable). This is why a thrown book or phone spun about its long axis
or its thin axis flies cleanly, while the same object spun about the
middle axis tumbles, and why satellites are spin-stabilised about their
maximum-inertia axis with nutation dampers to kill the wobble.

## 3. What Spin Buys, and What It Does Not

Spin stabilisation is everywhere: rifling spins a bullet so that
aerodynamic torques precess instead of tumbling it; a football's spiral
does the same; reaction wheels on a spacecraft trade the wheel's angular
momentum against the body's to point a telescope without firing
thrusters; a gyrocompass finds north because Earth's rotation torques a
spinning rotor toward alignment. The bicycle is the honest case.
Gyroscopic precession contributes, but a bicycle whose wheels are
replaced by counter-rotating pairs, cancelling the gyroscopic term,
still self-stabilises: steering geometry, the fork's trail, and the
rider's balance carry most of the effect. The demonstration is a
reminder that "it stays up because of the gyroscope" is a popular
explanation that outruns the measurement, exactly the class of claim
Stage A's models chapter warned about.

**Ponder (attempt the top).** A top spins fast and leans at $20^\circ$
from vertical. Gravity pulls down on its centre of mass, so a torque
exists about the pivot. Attempt to say why the top does not fall, what
the torque actually does, and what changes when the spin slows.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Gravity's torque points horizontally, perpendicular to the spin axis,
and the angular momentum is nearly along the axis. A perpendicular
torque cannot shorten $\mathbf{L}$, so the axis rotates about the
vertical instead of tipping toward the ground: precession. Nothing
cancels gravity; the torque is fully present and is spent turning the
axis. As spin decays, $L$ falls, $\Omega = \tau/L$ rises (the top
wobbles faster), and the lean angle grows until friction and the
support can no longer keep the motion conical and the top falls. The
sequence is the formula's two predictions, in the order a real top
shows them.

</div>
</details>

**Ponder (attempt the toss).** Toss a book spinning about each of its
three axes in turn. Attempt to predict which spins are clean and which
tumble, using only the idea that a perturbation's torque either restores
or reinforces the axis, and decide which axis is the trap.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Spin about the longest axis (smallest $I$) and the shortest axis
(largest $I$) are stable: a wobble produces a torque that pulls the
axis back. Spin about the middle axis and the wobble's torque drives
the axis further, so the book flips: the intermediate-axis theorem.
The trap is that the middle axis looks like a sensible choice, being
between two stable ones, and the flip is fast enough to surprise
anyone who has not tried it. The same theorem makes a tumbling
satellite's orientation unpredictable until nutation dampers are
fitted.

</div>
</details>

:::note[Quick check]

1. (E) A top with $I = 2.0 \times 10^{-4}\,\text{kg}\,\text{m}^2$ spins at
   $150\,\text{rad/s}$, its centre of mass $0.04\,\text{m}$ from the
   pivot, mass $0.05\,\text{kg}$. Compute the precession rate in
   rad/s and in revolutions per second.
2. (E) A bicycle wheel of $I = 0.20\,\text{kg}\,\text{m}^2$ spins at
   $50\,\text{rad/s}$ and is held by one axle end, centre of mass
   $0.30\,\text{m}$ out, mass $2.0\,\text{kg}$. Compute $\Omega$, and
   the time for one revolution.
3. (M) State why a torque perpendicular to $\mathbf{L}$ cannot change
   $|\mathbf{L}|$, using the dot product $d(\mathbf{L}\cdot\mathbf{L})$.
4. (M) Earth's precession takes 26,000 years. Compute the angular rate in
   rad/s, and state which torque supplies it.
5. (M) Trap: "the gyroscope stays up because its spin cancels gravity's
   torque." Decide the error, and say what the torque actually does.
6. (M) A phone is tossed spinning about its long axis, its thin axis, and
   its middle axis. Rank the outcomes by stability, and name the
   theorem.
7. (H) A spacecraft points a telescope by spinning a reaction wheel. Decide
   which angular momentum is conserved, and why the body turns the
   other way.
8. (H) Synthesise with B6 and C4: the skater's spin-up, the rifle's
   bullet, and the elastic collision's angular momentum. Decide what
   all three share, and what each one adds that the others do not.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\Omega = Mgr/(I\omega) = (0.05)(9.81)(0.04)/((2.0\times10^{-4})
(150)) = 0.0196/0.030 \approx 0.65\,\text{rad/s}$, about $0.10$ rev/s:
one wobble per ten seconds, the lazy precession of a well-spun top. The tempting shortcut is conserving linear momentum through a pivot impulse; the error is that the constraint force at the pivot carries impulse, so angular momentum about the pivot is the conserved quantity.
**2.** $\Omega = (2.0)(9.81)(0.30)/((0.20)(50)) = 5.89/10 \approx
0.59\,\text{rad/s}$, one revolution in $2\pi/0.59 \approx 11\,\text{s}$:
slow enough to watch, the classic lecture demonstration.
**3.** $d(\mathbf{L}\cdot\mathbf{L})/dt = 2\mathbf{L}\cdot
d\mathbf{L}/dt = 2\mathbf{L}\cdot\boldsymbol{\tau}$, which vanishes
when the torque is perpendicular: the magnitude is fixed and only the
direction moves. **4.** $2\pi/(26{,}000 \times 3.156\times10^7)
\approx 7.7 \times 10^{-12}\,\text{rad/s}$; the torque comes from the
Sun and Moon pulling on Earth's equatorial bulge, which is why the
axis traces a cone in the sky. **5.** The torque is not cancelled: it
is present and perpendicular, so it rotates $\mathbf{L}$'s direction.
"Gyroscopic force" is a name for the resulting constraint on the
axis, not a force opposing gravity. **6.** Long and thin axes stable,
middle axis tumbles: the intermediate-axis (tennis-racket) theorem,
demonstrated by Dzhanibekov's wingnut. **7.** The spacecraft plus
wheel conserve total angular momentum; the wheel spins up one way and
the body turns the other, which is why a reaction wheel can point a
telescope with no propellant. **8.** All three use $\mathbf{L}$
conserved with zero external torque, and all three are statements
about a vector, not a number. The skater adds the $I$ change, the
bullet adds spin stabilisation against aerodynamic torque, and the
collision adds the transfer of $\mathbf{L}$ between bodies, the
angular analogue of C4's momentum exchange.

</div>
</details>

:::

## Worked Example: The Held Bicycle Wheel

**Problem.** A bicycle wheel with $I = 0.20\,\text{kg}\,\text{m}^2$ and
mass $2.0\,\text{kg}$ spins at $50\,\text{rad/s}$ about its axle, which
is held horizontally at one end. Find the precession rate and period,
and decide what happens to both if the spin doubles.

**Solution.** The centre of mass sits $0.30\,\text{m}$ from the support,
so gravity's torque is

$$
\tau = Mgr = 2.0 \times 9.81 \times 0.30 \approx 5.89\,\text{N}\,\text{m}
$$

and the angular momentum is $L = I\omega = 0.20 \times 50 = 10\,
\text{kg}\,\text{m}^2/\text{s}$. The precession rate:

$$
\Omega = \frac{\tau}{L} = \frac{5.89}{10} \approx 0.59\,\text{rad/s},
\qquad T = \frac{2\pi}{\Omega} \approx 10.7\,\text{s}
$$

Doubling the spin doubles $L$ and halves $\Omega$: the faster wheel
precesses more slowly and feels stiffer to the hand, which is the
sensation that makes the demonstration convincing. The wheel's weight is
unchanged throughout; only the rate at which its axis can be turned has
changed, and that rate is what "gyroscopic stiffness" means. $\blacksquare$

## Common Pitfalls

- **Inventing a force that opposes gravity.** Gravity's torque is
  present and unopposed; it turns the axis rather than tipping it, and
  no extra force enters the inventory.
- **Assuming any spin stabilises.** Stability depends on the axis: the
  intermediate principal axis is unstable, and a body spun about it
  flips at regular intervals.
- **Treating angular momentum as a scalar.** $L = I\omega$ is a
  magnitude relation for a fixed axis; the vector nature is the entire
  content of precession and of the tumbling theorem.
- **Over-crediting the gyroscope for the bicycle.** Gyroscopic terms
  contribute, but steering geometry and rider control dominate, and a
  counter-rotating-wheel bicycle still rides: check the mechanism
  before naming it.

## Cross-References

- **[B6: Rotational Kinematics](/course/b6-rotational-kinematics/)**:
  the $L = I\omega$ and conservation statement this chapter extends to
  vectors.
- **[B7: Rotational Dynamics](/course/b7-rotational-dynamics/)**: the
  moments of inertia that order the three axes.
- **[C1: Momentum](/course/c1-momentum/)**: the linear conservation
  law whose cross-product analogue this chapter has been using.
- **[Stage D: Gravity and Orbits](/hub/)**: the torque that precesses
  Earth, computed from the same $\tau/L$.
