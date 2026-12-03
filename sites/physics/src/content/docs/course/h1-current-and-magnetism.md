---
title: "H1: Current and the Magnetic Interaction"
description: "Oersted's 1820 lecture accident that joined electricity to magnetism, the compass needle that everyone had been stepping over: current as slow drift with fast signal, the perpendicular force on moving charges, and why parallel wires whisper."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-h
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
    {"name": "Stage H", "url": "https://physics.wyattau.com/course/"},
    {"name": "H1: Current and Magnetism", "url": "https://physics.wyattau.com/course/h1-current-and-magnetism/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does a current do to a
nearby compass needle? How fast do electrons actually drift in a
wire? Can the magnetic force do work on a moving charge? Failure to
answer is the signal to read closely.

**The Defect.** Current is taught as "electrons flowing," which packs
two defects into one phrase. Electrons drift at about a millimetre
per second, while lights turn on at light speed: the *signal* and the
*carriers* move at different speeds, and confusing them makes
electricity look impossible. And magnetism is introduced as a
separate subject with its own poles, when the discovery that founded
it is an *electric* fact: current makes magnetism. The compass needle
had sat next to current-carrying wires in dozens of laboratories
before anyone looked down.

**The One-Line Reveal.** A current is slow drift of charge with fast
propagation of the field; it wraps a magnetic field in circles around
itself, and that field pushes on other moving charges sideways, never
along their motion.

**History.** Hans Christian Ørsted noticed the deflection in April
1820, during a private lecture demonstration, with the compass
lying on the bench beside a current-carrying wire: the needle swung,
he investigated systematically, and published in July in a Latin
pamphlet that electrified Europe's physics community. The discovery
had waited twenty years after Volta's battery, because everyone
sought electric effects *along* the wire while the magnetic effect
circles *perpendicular* to it: the one direction nobody's compass
had pointed. André-Marie Ampère, hearing of it in September 1820,
within a week had found that parallel currents attract and
antiparallel ones repel, and produced the mathematics (1827's
*Mémoire sur la théorie mathématique des phénomènes
électrodynamiques*) that made "electrodynamics" a science. François
Arago magnetized iron nails in the same year: the electromagnet's
birth.

## 1. Current, Drift, and Signal Speed

Current is charge flow rate:

$$
I = \frac{dq}{dt} = nqA v_d
$$

with $n$ the mobile charge density, $A$ the wire's cross-section, and
$v_d$ the drift velocity. For copper ($n \approx 8.5\times10^{28}\,
\text{m}^{-3}$) carrying $10\,\text{A}$ in a $1\,\text{mm}^2$ wire:

$$
v_d = \frac{I}{nqA} \approx \frac{10}{8.5\times10^{28} \times
1.602\times10^{-19} \times 10^{-6}} \approx 0.7\,\text{mm/s}
$$

slower than a snail. The bulb still lights instantly because the
electric field propagates through the wire's metal at near light
speed, setting *every* electron in the circuit drifting at once, like
water already filling a pipe: turn the valve and pressure arrives
everywhere immediately while the water crawls. Electrons' random
thermal speeds (about $10^6\,\text{m/s}$, F3's distribution) dwarf
the drift; current is a tiny bias added to chaos.

## 2. The Magnetic Force: Sideways, Always

A charge moving with velocity $\mathbf{v}$ in a magnetic field
$\mathbf{B}$ feels

$$
\mathbf{F} = q\,\mathbf{v} \times \mathbf{B}
$$

perpendicular to both velocity and field, with magnitude $qvB\sin
\theta$. Three consequences follow. A stationary charge feels
nothing; motion along the field feels nothing; and because the force
is always perpendicular to the velocity, **magnetic forces do no
work**: they steer, they never speed up. Charged particles in
uniform fields run in circles (cyclotron motion) or helixes, the
principle of every particle accelerator's bending magnets and every
old television's beam steering. Between two parallel currents the
sideways force appears as

$$
\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d}
$$

attractive for parallel, repulsive for antiparallel, and this exact
formula defined the ampere for decades: the current that makes one
newton per metre in wires a metre apart, $2\times10^{-7}\,\text{N/m}
= \mu_0/2\pi$.

**Ponder (attempt the accident).** Attempt to explain why the
electric-magnetic connection hid for twenty years after Volta's
battery: where did every investigator's compass point, and why did
Ørsted's geometry catch what theirs missed?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Investigators placed compasses *alongside* wires expecting a
magnetic pull toward or away from the current, mimicking a bar
magnet's two-pole geometry: along that line, the circular field's
force is perpendicular to the needle's pivot or averages to
nothing. Ørsted's needle lay *under* a wire crossing it at right
angles, the one orientation where the circumferential field pushes
the needle sideways, and it visibly swung. The field's circular
symmetry, with no pole facing you, defeated every two-pole
expectation. The lesson is A1's: an experiment can sit on your bench
for twenty years and the discovery waits on the geometry of your
attention, not on the apparatus.

</div>
</details>

**Ponder (attempt the drift).** Attempt to reconcile a
millimetre-per-second drift with an instant bulb: what travels when
the switch closes, and what do the electrons do? Then attempt the
same question for AC household wiring, where the drift reverses
$50$ or $60$ times a second.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Closing the switch propagates the electric field through the
conductor at a speed set by the medium (about $0.6$ to $0.9c$ in
wire), and electrons everywhere in the loop begin drifting
simultaneously: the pipe is full, and pressure, not water, arrives
first. In AC wiring the electrons never travel anywhere: the drift
oscillates over less than a micrometre, reversing twice per cycle,
and the *energy* is carried by the electromagnetic field around the
wires, not by passengers crawling through the copper. The bulb
burns steadily because energy flows continuously even though its
carriers merely wiggle.

</div>
</details>

:::note[Quick check]

1. (E) Compute the drift velocity for $5\,\text{A}$ in a $2\,\text{mm}^2$
   copper wire, and the electron's thermal speed for comparison.
2. (E) State the three conditions that make the magnetic force zero, and
   the angle that maximises it.
3. (M) Compute the force per metre between two parallel $10\,\text{A}$
   wires $5\,\text{mm}$ apart, and state the direction rule.
4. (M) Derive why magnetic forces do no work, from $dW = \mathbf{F}\cdot
   d\mathbf{s}$ and the cross product's geometry.
5. (M) Trap: "electricity travels at light speed because electrons move
   that fast in wires." Decide the two speeds being confused.
6. (M) An electron moves perpendicular to a $0.5\,\text{T}$ field at
   $2\times10^6\,\text{m/s}$. Compute the force and the circle's
   radius.
7. (H) Decide why motors need coils with hundreds of turns rather than
   single straight wires, from the force formula's size.
8. (H) Synthesise with G2 and C5: state what the magnetic force shares
   with Coulomb's (and what it lacks), and why a charged particle's
   circular motion conserves kinetic energy the way the skater's
   spin did.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $v_d = 5/(8.5\times10^{28} \times 1.602\times10^{-19} \times
2\times10^{-6}) \approx 1.8\times10^{-4}\,\text{m/s}$, a fifth of a
millimetre per second, against thermal speeds near $10^6\,\text{m/s}$:
the drift is a rounding error on chaos. The tempting shortcut is applying the right-hand rule without fixing what the thumb represents; the error is that field, current, and force each own a finger, and swapping them flips the predicted direction. **2.** Zero when the charge
is still ($v = 0$), when it moves along the field ($\theta = 0$), or
when the field itself is zero; maximum at $\theta = 90^\circ$.
**3.** $F/L = 2\times10^{-7} \times 100/0.005 = 4\times10^{-3}\,
\text{N/m}$, attractive for parallel currents: a whisper, which is
why motors multiply with hundreds of turns and iron cores.
**4.** The force is perpendicular to $\mathbf{v}$, and $d\mathbf{s} =
\mathbf{v}\,dt$ lies along the velocity, so $\mathbf{F}\cdot
d\mathbf{s} = 0$ identically: no work, only steering, and kinetic
energy is conserved. **5.** The signal (field propagation, about
$0.6c$-$0.9c$) versus the carriers (drift, millimetres per second):
the bulb responds to the signal, and the electrons supply a slow,
already-flowing medium. **6.** $F = qvB = 1.602\times10^{-19}
\times 2\times10^6 \times 0.5 \approx 1.6\times10^{-13}\,\text{N}$;
radius $r = m_ev/(qB) = 9.11\times10^{-31} \times 2\times10^6/
(1.602\times10^{-19} \times 0.5) \approx 2.3\times10^{-5}\,\text{m}$,
a coin-sized orbit. **7.** Force per metre is $2\times10^{-7}
I^2/d$, millinewtons at best; $N$ turns multiplies the force by
$N$, and an iron core multiplies the field by thousands: engineering
ladders built on a weak law. **8.** Both are pairwise forces
obeying the third law (Ampère's wire-wire force is equal and
opposite), but the magnetic force lacks any pull along the motion:
it conserves kinetic energy, as C5's skater conserved $L$, steering
without spending.

</div>
</details>

:::

## Worked Example: The Grinding Orbit

**Problem.** An electron enters a $2.0\,\text{mT}$ field
perpendicular to its motion at $1.0\times10^7\,\text{m/s}$. Compute
the orbit's radius, the time per revolution, and decide whether the
field changes the electron's energy.

**Solution.** The perpendicular magnetic force is the centripetal
force (B5 again, now with magnetism as the supplier):

$$
r = \frac{m_ev}{qB} = \frac{9.11\times10^{-31} \times 10^7}
{1.602\times10^{-19} \times 2.0\times10^{-3}} \approx 2.8\,\text{cm}
$$

The period is circumference over speed:

$$
T = \frac{2\pi r}{v} = \frac{2\pi \times 0.028}{10^7} \approx
1.8\times10^{-8}\,\text{s}
$$

about $56$ million revolutions per second, the "cyclotron
frequency," which depends on $B$ and the charge-to-mass ratio alone
and not on speed: the property that let cyclotrons accelerate
particles with a fixed-frequency field. The electron's energy is
unchanged throughout, because the force does no work: the field is
a perfectly friction-free steering wheel, bending the path
$2.8\,\text{cm}$ at a time without spending a joule, which is why
storage rings hold particles for hours at constant energy.
$\blacksquare$

## Common Pitfalls

- **Confusing drift with signal speed.** Electrons crawl; fields
  propagate near light speed; the bulb lights on the signal, and no
  electron crosses the room in your lifetime.
- **Expecting the magnetic force to push along the motion.** It is
  always perpendicular: it steers and deflects, never drives, and
  any "magnet accelerates the particle" claim is work the magnetic
  force cannot do.
- **Drawing the field as pointing toward or away from a wire.** The
  field of a straight current is circular, with the wire at its
  centre: the geometry Ørsted's bench hid.
- **Forgetting the vector in $\mathbf{v} \times \mathbf{B}$.** Only
  the perpendicular component of velocity counts, at $\sin\theta$;
  motion along the field is free.

## Cross-References

- **[G2: Coulomb's Law](/course/g2-coulombs-law/)**: the electric
  half of the force on a moving charge.
- **[C5: Angular Momentum](/course/c5-angular-momentum-conservation/)**:
  the spin-like conservation in cyclotron orbits.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the thermal
  chaos the drift bias rides on.
- **[H2: Ampère's Law](/course/h2-amperes-law/)**: the circular field,
  counted.
