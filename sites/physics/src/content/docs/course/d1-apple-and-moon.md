---
title: "D1: The Falling Apple and the Orbiting Moon, One Law"
description: "Newton's moon test: the Moon falls 1.4 millimetres every second, the same fall as an apple scaled by the square of the distance, and the cannon thought experiment that turns falling into orbiting without changing the law."
date: 2026-11-29T00:00:00+00:00
tags:
  - physics
  - course
  - stage-d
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
    {"name": "Stage D", "url": "https://physics.wyattau.com/course/"},
    {"name": "D1: Apple and Moon", "url": "https://physics.wyattau.com/course/d1-apple-and-moon/"}
  ]
}
</script>

**Recall prompts.** Before reading: What force keeps the Moon in orbit?
Is it the same force that pulls an apple down? Why does the Moon not
fall? Failure to answer is the signal to read closely.

**The Defect.** Gravity is taught as the reason things fall *here*, and
orbits are taught as a separate subject with its own vocabulary,
centripetal force, orbital velocity, weightlessness, as though the sky
ran on different physics. The defect is the split itself. The Moon is
falling toward Earth at every instant; its sideways speed is large
enough to keep it missing. Once that sentence is believed, the inverse-square
law and Kepler's laws follow from one force law, and "zero gravity" joins
the list of phrases that describe a feeling rather than a field.

**The One-Line Reveal.** The Moon falls about $1.4\,\text{mm}$ every
second, and the apple falls $4.9\,\text{m}$ in its first second: the
ratio is the square of the distance ratio, $60^2 = 3600$, which is
Newton's moon test and the discovery that the heavens and the orchard
obey one law.

**History.** Newton dated the insight to his *annus mirabilis*,
1665-66, when Cambridge closed for the plague and he worked at
Woolsthorpe; the apple story comes from his own recollection, told to
William Stukeley and published in 1752, long after the fact. The first
moon test did not fit: the calculated fall was off by roughly fifteen
per cent, and Newton set the matter aside. Robert Hooke's 1679 letters
pressed the inverse-square idea and prompted Newton to redo the
arithmetic with better values, and Edmond Halley's 1684 visit, asking
what curve an inverse-square force produces, produced the answer
"an ellipse" and then the *Principia* (1687), financed by Halley
himself. The priority dispute with Hooke was bitter enough that Newton
struck Hooke's name from later editions; the physics survived the
quarrel, and the apple survived as the story everyone remembers.

## 1. The Moon Test

The Moon orbits at $r = 60.3$ Earth radii with period
$T = 27.32\,\text{days}$. Its centripetal acceleration, from B5:

$$
a_\text{Moon} = \frac{4\pi^2 r}{T^2} \approx
\frac{4\pi^2 (3.84 \times 10^8)}{(2.36 \times 10^6)^2} \approx
2.7 \times 10^{-3}\,\text{m/s}^2
$$

Compare with $g = 9.81\,\text{m/s}^2$ at Earth's surface: the ratio is
about $3600 = 60^2$. The Moon's acceleration is the surface value
divided by the square of the distance ratio, which is the inverse-square
law measured in one step, without knowing $G$, without knowing Earth's
mass, and without leaving the armchair. In one second the Moon falls
$\tfrac{1}{2}at^2 \approx 1.4\,\text{mm}$, while the apple falls
$4.9\,\text{m}$: the same fall, scaled.

## 2. Why the Moon Does Not Land

The Moon's sideways speed is $v = 2\pi r/T \approx 1.02\,\text{km/s}$.
In one second it moves about a kilometre sideways while falling
$1.4\,\text{mm}$; the surface of Earth curves away by the same
$1.4\,\text{mm}$ over that kilometre, so the fall and the curve cancel
and the Moon stays at the same altitude. Newton's cannon in the
*Principia* makes the logic visible: fire a projectile horizontally
faster and faster, and it lands farther and farther away, until at about
$7.9\,\text{km/s}$ the ground's curvature matches the fall and the
projectile never lands, and at $11.2\,\text{km/s}$ it does not return at
all. Orbiting is falling with a large enough horizontal component to
keep missing; escape is falling faster than the well's rim.

## 3. The Law, and What Makes It Inverse-Square

$$
F = \frac{G m_1 m_2}{r^2}, \qquad G = 6.674 \times 10^{-11}\,
\text{N}\,\text{m}^2/\text{kg}^2
$$

The inverse square is not an independent postulate: take a circular
orbit, set the gravitational force equal to the centripetal demand,
$GMm/r^2 = mv^2/r$, and Kepler's third law follows,
$T^2 \propto r^3$, which is what the observations showed. The exponent
is therefore measured through Kepler, not assumed. $G$ itself was
measured by Henry Cavendish in 1798 with a torsion balance, an
experiment often described as "weighing the Earth," and it is the
weakest-measured constant in physics because gravity is so feeble
between laboratory masses. The shell theorem, proved by Newton, keeps
the arithmetic honest: a spherically symmetric body pulls as though all
its mass sat at the centre, and a body inside a uniform shell feels no
net pull at all.

**Ponder (attempt the test).** Before reading the numbers above,
attempt Newton's calculation with the data he had: the Moon at about
$60$ Earth radii, period $27.3$ days, surface gravity $9.8\,\text{m/s}^2$.
Compute the Moon's centripetal acceleration from the period, compare
with $g/3600$, and decide how convincing the agreement is.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$r = 60 \times 6.37\times10^6 \approx 3.82\times10^8\,\text{m}$;
$T = 27.3 \times 86400 \approx 2.36\times10^6\,\text{s}$;
$a = 4\pi^2 r/T^2 \approx 2.7\times10^{-3}\,\text{m/s}^2$. And
$g/3600 = 9.8/3600 \approx 2.7\times10^{-3}$. The agreement is to the
precision of the inputs, which is why the test is convincing: two
numbers from completely different domains, an orchard and a calendar,
agree at the third digit. Newton's first attempt failed because his
Earth radius was too small, and the failure is instructive: the law
was right and the data was wrong, the reverse of the usual story.

</div>
</details>

**Ponder (attempt the cannon).** Attempt Newton's thought experiment
without the numbers: why does a faster horizontal launch produce a
longer arc, and why is there a speed at which the arc closes into a
circle? What would an observer standing on the ground see, and what
would the projectile feel?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Every launch falls at the same rate; a faster launch covers more ground
before the fall takes it down, so the landing point recedes. Earth's
surface curves downward by $d^2/(2R)$ over a horizontal distance $d$,
and the fall over the same time is $\tfrac{1}{2}g t^2 = \tfrac{1}{2}g
(d/v)^2$; setting them equal gives $v = \sqrt{gR}$, the circular-orbit
speed. Above it the projectile overshoots the curve and the orbit
becomes an ellipse; at $\sqrt{2gR}$ the ellipse opens and the
projectile escapes. The projectile feels weight the entire time, the
same pull as the apple; what it lacks is ground to stop it. An observer
riding along would feel weightless, and an observer on the ground would
see it circling overhead.

</div>
</details>

:::note[Quick check]

1. (E) Compute $g$ at the altitude of the International Space Station
   ($400\,\text{km}$), and state whether the crew is in "zero gravity."
2. (E) Use Kepler's third law to find the orbital radius of a
   geostationary satellite ($T = 24\,\text{h}$), and its speed.
3. (M) Derive $T^2 \propto r^3$ for a circular orbit from
   $GMm/r^2 = mv^2/r$.
4. (M) Compute the escape speed from Earth's surface, and the orbital
   speed at the surface, and state their ratio.
5. (M) Trap: "the Moon does not fall because it is beyond Earth's
   gravity." Decide the two errors, and give the observation that
   refutes the second.
6. (M) A body sits at the centre of a uniform spherical shell. Decide the
   net force, and why the shell theorem makes the interior of a planet
   a different problem from its surface.
7. (H) Decide why $G$ is so much harder to measure than $g$, and what
   Cavendish's torsion balance actually measured.
8. (H) Synthesise with C2: the Moon's kinetic energy is constant on a
   circular orbit. Decide what gravity's work is, and how an elliptical
   orbit changes the ledger.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $g' = 9.81(6371/6771)^2 \approx 8.7\,\text{m/s}^2$: about
$89\%$ of surface gravity, so the station is not in zero gravity. The
crew floats because they and the station fall together, and
weightlessness is the absence of a supporting normal force. The tempting shortcut is giving orbiting bodies a different gravity law; the error is that the same inverse-square law produces both the fall and the miss, and the Moon is perpetually falling around Earth. **2.**
$r = (GMT^2/4\pi^2)^{1/3} \approx 4.22\times10^7\,\text{m}$ from
Earth's centre, about $35{,}800\,\text{km}$ altitude;
$v = 2\pi r/T \approx 3.07\,\text{km/s}$. **3.** $v^2 = GM/r$ and
$v = 2\pi r/T$ give $4\pi^2 r^2/T^2 = GM/r$, so $T^2 =
(4\pi^2/GM)r^3$: the constant is set by the central mass, which is why
Kepler's ratio differs between the Sun's planets and Jupiter's moons.
**4.** $v_\text{orb} = \sqrt{GM/R} \approx 7.9\,\text{km/s}$,
$v_\text{esc} = \sqrt{2GM/R} \approx 11.2\,\text{km/s}$, ratio
$\sqrt{2}$. **5.** Error one: the Moon is inside Earth's gravity, which
extends without limit and falls off as $1/r^2$. Error two: "no gravity"
would mean no orbit; the refutation is the Moon's measured
$2.7\times10^{-3}\,\text{m/s}^2$ acceleration, exactly the inverse-square
prediction. **6.** Zero net force: the shell's pulls from opposite
sides cancel exactly, and the same holds for any point inside a
uniform shell. Inside a planet, only the mass within the current radius
pulls, so gravity falls linearly toward the centre, and a tunnel
through Earth would be a harmonic oscillator. **7.** $g$ is measured by
dropping something, with Earth's whole mass supplying the force; $G$
requires measuring the attraction between laboratory masses, and the
force between two kilogram spheres is about $10^{-10}\,\text{N}$,
which needs a torsion balance to see. Cavendish measured the tiny
deflection and from it Earth's density, hence its mass. **8.** On a
circular orbit gravity is perpendicular to the velocity and does zero
work, so $K$ is constant. In an ellipse the velocity has a radial
component, gravity does positive work falling inward and negative work
climbing outward, and $K$ oscillates once per orbit with the total
$K + U$ fixed: C2's ledger applied to the sky.

</div>
</details>

:::

## Worked Example: The Station's Numbers

**Problem.** The International Space Station orbits at
$400\,\text{km}$ altitude. Compute the gravitational acceleration there,
the orbital speed, and the period, and decide how much of surface $g$
the crew still experiences.

**Solution.** With $r = 6.371\times10^6 + 4.0\times10^5 =
6.771\times10^6\,\text{m}$:

$$
g' = g\left(\frac{R_E}{r}\right)^2 = 9.81\left(\frac{6371}{6771}\right)^2
\approx 8.69\,\text{m/s}^2
$$

so the crew lives under $0.89g$, not zero. The orbital speed:

$$
v = \sqrt{\frac{GM}{r}} = \sqrt{\frac{3.986\times10^{14}}{6.771\times10^6}}
\approx 7.67\,\text{km/s}
$$

and the period $T = 2\pi r/v \approx 5546\,\text{s} \approx 92\,
\text{min}$, which is why the station circles Earth sixteen times a day
and the crew sees sixteen sunrises. The arithmetic that surprises is
the first line: the station is only four hundred kilometres up, a
six-percent increase in distance, and gravity has barely weakened. The
crew floats because the station and everything in it share the same
fall, not because the field has gone. $\blacksquare$

## Common Pitfalls

- **"Zero gravity" in orbit.** The field is nearly full strength; what
  vanishes is the normal force, because everything falls together.
- **Treating orbit as a balance of forces.** There is no outward force
  to balance gravity: gravity *is* the centripetal force, and C5's
  fictitious-force warning applies to every "centrifugal balance"
  explanation.
- **Assuming the inverse square.** It is measured through Kepler's
  third law; a different exponent gives a different $T^2$ versus $r^3$
  relation, and the data chose the exponent.
- **Forgetting the shell theorem.** Outside a sphere, all the mass acts
  at the centre; inside, only the enclosed mass acts, which is why
  gravity weakens linearly on the way to Earth's core rather than
  diverging.

## Cross-References

- **[B5: Circular Motion](/course/b5-circular-motion/)**: the
  centripetal demand that gravity supplies for every orbit.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the energy
  ledger that decides bound from unbound.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the $1/r$ well whose rim is the escape speed.
- **[D2: Kepler's Laws](/course/d2-keplers-laws/)**: the three
  regularities this law reproduces.
