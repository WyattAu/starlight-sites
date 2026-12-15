---
title: "J2: Time Dilation and Length Contraction"
description: "The muon that should have decayed 15 kilometres up and arrived anyway, Rossi and Hall's 1941 confirmation, Hafele-Keating's airliner clocks, GPS's 38 microseconds a day, the twin paradox resolved by asymmetry, and why length contraction is measured, not seen."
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
    {"name": "J2: Time Dilation", "url": "https://physics.wyattau.com/course/j2-time-dilation-and-length-contraction/"}
  ]
}
</script>

**Recall prompts.** Before reading: does a moving observer see their
own clock run slow? Do moving objects *look* contracted? Why does
GPS need relativity? Failure to answer is the signal to read closely.

**The Defect.** Time dilation is quoted as a formula with the twin
paradox attached as a joke. The physics: the formulas fall straight
out of J1's transforms, the *proper time* along a worldline is the
invariant that resolves the twin, and the muon is the experimental
proof every student can compute. The second defect is the phrase
"length contraction is an illusion": it is neither illusion nor
optical appearance. It is what different frames *measure* (and what
photographs show is subtler still: Terrell showed moving objects
appear rotated, not squashed), and the measurement is as physical as
any rulers can make it.

**The One-Line Reveal.** Moving clocks run slow by $\gamma$ and
moving lengths shrink by $\gamma$, as measured in the other frame;
each observer's *own* clocks and lengths are normal, the invariant
proper time along each traveller's path settles who really aged,
and the muon that reaches the sea has both descriptions telling one
truth.

**History.** The evidence arrived before the fame. Bruno Rossi and
David Hall's 1941 cosmic-ray measurement showed muons (rest lifetime
$2.2\,\mu\text{s}$, which should die within a kilometre even at
light speed) arriving at sea level from $10$-$15\,\text{km}$
altitudes: time dilation by factors near ten, measured in the
atmosphere. The 1971 Hafele-Keating experiment flew cesium clocks
around the world on airliners and found them offset by tens of
nanoseconds, agreeing with the combined special and general
predictions. GPS is the permanent demonstration: satellite clocks
gain about $7\,\mu\text{s/day}$ from special-relativistic dilation
and lose about $45\,\mu\text{s/day}$ to gravitational blueshift
(general relativity), for a net $38\,\mu\text{s/day}$; uncorrected,
positions would drift by ten kilometres per day. The twin paradox,
Langevin's 1911 formulation, was resolved in the literature by the
asymmetry of the travellers' worldlines: the stay-at-home's path is
straight, the traveller's bends, and proper time counts the bend.

## 1. Time Dilation

A clock moving relative to you runs slow by the factor $\gamma$:

$$
\Delta t = \gamma\,\Delta\tau, \qquad \gamma = \frac{1}{\sqrt{1 -
v^2/c^2}}
$$

with $\Delta\tau$ the *proper time*: the time read by the clock
itself, along its own path. Symmetry holds frame by frame (each of
two passing observers sees the other's clock slow), and the
resolution of any apparent contradiction is that they are measuring
*different event pairs*; the invariant interval from J1 keeps the
ledger consistent. The numbers worth knowing: $\gamma = 1.25$ at
$0.6c$, $2$ at $0.87c$, $7.1$ at $0.99c$, $22.4$ at $0.999c$. Muons
at the top of the atmosphere carry $\gamma$ of tens, which is why
they survive the trip.

## 2. Length Contraction, and the Muon's Two Stories

Length along the direction of motion contracts:

$$
L = \frac{L_0}{\gamma}
$$

with $L_0$ the *proper length*, measured in the object's own rest
frame. Perpendicular lengths do not contract. The muon story has two
equally valid tellings: in Earth's frame, the muon's clock runs slow
($\gamma \approx 22$ stretches $2.2\,\mu\text{s}$ to $48\,\mu\text{s}$,
enough for $14\,\text{km}$ at $0.999c$); in the muon's frame, its
clock is normal but the *atmosphere is contracted* to a few hundred
metres, and the trip is short. Both frames agree the muon arrives:
the invariant is the interval, and the two stories are its shadow in
different coordinate systems. The same logic resolves the
pole-and-barn paradox: orderings of distant events are frame
facts, and the doors' closing never contradicts the pole's
intactness.

**Ponder (attempt the twin).** Two twins part at $0.8c$ and reunite
five Earth-years later. Attempt to resolve the paradox: the
traveller says the Earth twin's clock ran slow, so why is the
*traveller* younger? Identify the asymmetry, and compute the ages
for a four-light-year round trip.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The situation is not symmetric: the traveller accelerates at the
turnaround, changing inertial frames, while the Earth twin's
worldline stays straight. Proper time is the invariant along each
path, and the bent path accumulates less: to a star two light-years
away and back at $0.8c$ ($\gamma = 5/3$), the Earth twin ages
$2.5$ years per leg, $5$ total, while the traveller ages
$2.5/\gamma = 1.5$ years per leg, $3$ total. The traveller returns
two years younger, and no symmetric argument can be mounted, because
only one twin turned around. The acceleration is not what "causes"
the aging difference directly; it marks whose worldline bends, and
the straight path is the longest proper time.

</div>
</details>

**Ponder (attempt the two stories).** Attempt the muon's arrival
twice: once with the muon's clock dilated in Earth's frame, once
with the atmosphere contracted in the muon's frame, and verify both
give the same invariant statement about what happened.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Earth frame: lifetime dilated to $\gamma \times 2.2\,\mu\text{s}$,
covering $\gamma v \tau_0 \approx 14\,\text{km}$ at $0.999c$ with
$\gamma = 22$: arrival with time to spare. Muon frame: the
atmosphere's $14\,\text{km}$ contracts to $14/\gamma \approx
640\,\text{m}$, and the muon crosses it in $2.1\,\mu\text{s}$, just
within its undilated lifetime: arrival, barely. Same events, same
arrival, different coordinates; the invariant interval between
"created" and "detected" is identical in both descriptions, and
neither story is more real. This is the shape of every relativity
"paradox": two coordinate tellings of one invariant fact.

</div>
</details>

:::note[Quick check]

1. (E) (E) Compute $\gamma$ and the dilated lifetime of a muon at $0.99c$
   ($\tau_0 = 2.2\,\mu\text{s}$), and the distance covered.
2. (E) (E) A spaceship passes at $0.8c$. Compute the length of a $100\,\text{m}$
   ship as measured from Earth, and state which dimension does not
   contract.
3. (M) (M) State whose clock reads proper time, and why both passing
   observers can each see the other's clock slow without
   contradiction.
4. (M) (M) Derive the muon's survival in both frames, and state the
   invariant that makes the two descriptions agree.
5. (M) (M) Trap: "if you travel fast enough you will see the universe's
   clocks slow and come back younger than your own birthdate."
   Decide the two errors.
6. (M) (M) GPS satellites orbit at $3.9\,\text{km/s}$. Compute the
   special-relativistic rate loss per day, and state which theory
   supplies the bigger $45\,\mu\text{s/day}$ correction.
7. (H) (H) The pole-and-barn: a $20\,\text{m}$ pole, a $10\,\text{m}$ barn,
   $\gamma = 2$. State each frame's story and what protects the
   pole from contradiction.
8. (H) (H) Synthesise with J1 and C5: state what the Lorentz transformations
   and the rotation of a vector share, and why the twin's bent
   worldline echoes the skater's bent arms.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

The trap is reading time dilation as a clock malfunction: the dilation is a property of SPACETIME itself -- two observers disagree about elapsed time because they disagree about simultaneity, not because one clock runs slow.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\gamma = 1/\sqrt{1 - 0.9801} \approx 7.09$; lifetime
$\approx 15.6\,\mu\text{s}$; distance $0.99c \times 15.6\,\mu\text{s}
\approx 4.6\,\text{km}$ per lifetime, and multiple lifetimes of
survival statistically: sea-level muons are the ones that got
lucky, and there are enough of them. **2.** $L = 100/\gamma$ with
$\gamma = 5/3$: $60\,\text{m}$; perpendicular (vertical) dimension
unchanged, so the ship is squashed, not shrunk. **3.** The clock's
own frame: proper time is what the clock reads along its own
worldline. Both observers see the other slow because they compare
*different pairs of events*, and the invariant interval makes both
comparisons honest. **4.** Earth frame: dilated lifetime covers the
$14\,\text{km}$; muon frame: contracted atmosphere fits the
undilated lifetime. Invariant: the spacetime interval between
creation and detection, identical in both frames.
**5.** Error one: your own clocks always read normal proper time;
you never see yourself dilated. Error two: the universe's clocks
are in various frames; you cannot come back younger than your own
birthday (proper time is always forward and positive, $\Delta\tau >
0$). **6.** $\gamma - 1 \approx v^2/2c^2 = (3.9\times10^3)^2/(2
\times 9\times10^{16}) \approx 8.4\times10^{-11}$; per day that is
$8.6\times10^4\,\text{s} \times 8.4\times10^{-11} \approx
7.2\,\mu\text{s}$ slow. General relativity supplies the larger
gravitational blueshift: the satellites sit higher in Earth's
potential well. **7.** Barn frame: the $20\,\text{m}$ pole
contracts to $10\,\text{m}$ and fits, doors can close together.
Pole frame: the barn contracts to $5\,\text{m}$ and never contains
the pole, but the doors' closings are not simultaneous there. What
protects the pole is the relativity of simultaneity: "both doors
closed while the pole was inside" is not a frame-invariant
statement, and the invariant (the pole never intersects a closed
door) holds in both. **8.** Lorentz transformations are hyperbolic
rotations in spacetime, preserving the interval the way ordinary
rotations preserve length: time and space are coordinates of one
object. The twin's bent worldline accumulates less proper time the
way the skater's pulled-in arms raised spin: geometry's
bookkeeping, in spacetime now instead of on the stool.

The trap is applying the theorem without verifying its hypotheses: each condition is load-bearing -- dropping any one invalidates the conclusion.

</div>
</details>

:::

## Worked Example: GPS Without Relativity

**Problem.** GPS satellites broadcast timestamps accurate to
nanoseconds; receivers compute position from light-travel times at
about $30\,\text{cm}$ per nanosecond. Compute the special-
relativistic clock error per day, the resulting position drift if
uncorrected, and the total relativistic correction including
gravity.

**Solution.** Orbital speed $v = 3.87\,\text{km/s}$ gives

$$
\frac{\Delta f}{f} = \frac{v^2}{2c^2} \approx 8.3\times10^{-11}
$$

so per day the satellite clock loses
$8.3\times10^{-11} \times 86{,}400\,\text{s} \approx 7.2\,\mu\text{s}$.
The gravitational effect (general relativity, higher potential
faster clocks) gains $45.7\,\mu\text{s/day}$. Net: clocks run fast
by $38.5\,\mu\text{s/day}$. Light travels $38.5\,\mu\text{s} \times
3\times10^8\,\text{m/s} \approx 11.6\,\text{km}$ in that error:
uncorrected GPS positions would drift by kilometres *per day*, and
the receiver's firmware carries the correction as a fixed constant.
The system works because both relativistic theories were designed
in from the start, which is why J1's abstract postulates are, at
this hour, keeping your phone's blue dot honest. $\blacksquare$

## Common Pitfalls

- **Dilating your own clock.** Proper time is normal by definition:
  you never observe yourself slowed, only others.
- **Confusing measurement with appearance.** Length contraction is
  what a frame measures with synchronized clocks; what a camera
  *sees* is a rotated object (the Terrell-Penrose effect), and
  neither statement contradicts the other.
- **Treating the twin paradox as unresolved.** The asymmetry is the
  acceleration's worldline bend; proper time along each path is
  invariant, and the ages are computed, not debated.
- **Forgetting gravity in real clocks.** GPS's dominant correction
  is general-relativistic; special relativity alone gets the sign
  right and the size wrong by a factor of six.

## Cross-References

- **[J1: The Two Postulates](/course/j1-the-two-postulates/)**: the
  transforms whose consequences these are.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the muon's
  statistical survival, lifetimes as populations.
- **[J3: E = mc²](/course/j3-relativistic-energy/)**: the same
  $\gamma$ in the energy ledger.
- **[J4: Spacetime Diagrams](/course/j4-spacetime-diagrams-and-causality/)**:
  the worldlines on which proper time is drawn.
