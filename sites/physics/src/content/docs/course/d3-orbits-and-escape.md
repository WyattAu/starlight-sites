---
title: "D3: Orbits: Circles, Ellipses, and Escape"
description: "One energy and one angular momentum sort every trajectory into four families, the two-burn transfer that moves between circular orbits for the least fuel, and the rocket equation that turns delta-v into a mass budget and forces staging."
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
    {"name": "D3: Orbits and Escape", "url": "https://physics.wyattau.com/course/d3-orbits-and-escape/"}
  ]
}
</script>

**Recall prompts.** Before reading: what two numbers fix an orbit? What
is the difference between orbital speed and escape speed? Why does a
rocket to orbit need stages? Failure to answer is the signal to read
closely.

**The Defect.** Circular orbits, elliptical orbits, and escape are
taught as three topics with three sets of formulas, so the student
carries a small library of unrelated cases. They are one topic: the
energy of the trajectory, with angular momentum fixing its shape.
Missing that, the engineering question, how much fuel does a mission
cost, never connects to the physics, and delta-v stays a number in a
table. The second defect is the rocket equation's absence: without it,
"reach orbit" sounds like a matter of enough thrust, when it is a matter
of mass ratios, which is why every orbital rocket is staged.

**The One-Line Reveal.** Total orbital energy sorts every trajectory into
four families, negative for ellipses, zero for the parabola, positive for
hyperbolas; circular is the zero-eccentricity case; and every change
between them costs a delta-v whose mass price the rocket equation sets.

**History.** Konstantin Tsiolkovsky published the rocket equation in
1903, in a Russian journal article that also proposed liquid propellants
and multi-stage rockets; the work was ignored outside Russia for
decades. Hermann Oberth's 1923 *Die Rakete zu den Planetenräumen* was
dismissed by academics as fantasy, and Robert Goddard's 1919 monograph
*A Method of Reaching Extreme Altitudes* drew mockery in the American
press for suggesting a rocket could reach the Moon. Walter Hohmann
published the two-burn transfer in 1925, in a book about reaching other
planets, and patented the idea; the maneuver that carries his name is
still the backbone of mission design. The physics had been available
since Newton; what the twentieth century added was the engineering
discipline of doing the arithmetic honestly, and the V-2, the first
object to cross the Kármán line, was the proof that the arithmetic
worked, put to a use nobody should celebrate.

## 1. Energy Sorts the Orbits

With $E = \tfrac{1}{2}mv^2 - GMm/r$ and angular momentum $L$, the
trajectory's shape follows from the sign of $E$:

| Energy | Eccentricity | Shape | Fate |
|---|---|---|---|
| $E < 0$ | $0 \le e < 1$ | ellipse | bound, returns |
| $E = 0$ | $e = 1$ | parabola | just escapes, arrives at rest at infinity |
| $E > 0$ | $e > 1$ | hyperbola | escapes with speed to spare |

For the ellipse, $E = -GMm/(2a)$, so the semi-major axis measures the
binding energy; a circular orbit at $r$ has $E = -GMm/(2r)$. Setting
$E = 0$ gives the escape speed $v_\text{esc} = \sqrt{2GM/r}$, the
speed that just reaches infinity at zero speed. Escape is not a
threshold you must *maintain*: it is an energy you must *reach*, after
which gravity decelerates you forever without ever stopping you.

## 2. The Circular Case and Its Numbers

Circular speed at radius $r$ is $v_c = \sqrt{GM/r}$. At Earth's surface
that is $7.9\,\text{km/s}$, the number Newton's cannon found; at
$400\,\text{km}$ altitude, $7.67\,\text{km/s}$ with a $92$-minute
period; at geostationary radius $42{,}164\,\text{km}$, $3.07\,\text{km/s}$
with a $24$-hour period. The pattern is the whole of mission design's
first chapter: low orbits are fast and short, high orbits are slow and
long, and the energy difference between them is what a launch vehicle
must pay.

## 3. The Hohmann Transfer

To move between circular orbits of radii $r_1 < r_2$ with the least
fuel, use an ellipse tangent to both: the transfer orbit has
$a_t = (r_1 + r_2)/2$, and the burns happen at the tangency points,
where the transfer's velocity is parallel to the circular velocity and
the delta-v is a pure speed change. At the inner point, the transfer
speed is $\sqrt{GM(2/r_1 - 1/a_t)}$, so

$$
\Delta v_1 = \sqrt{\frac{GM}{r_1}}\left(\sqrt{\frac{2r_2}{r_1 + r_2}} - 1\right)
$$

and at the outer point, arriving faster than the local circular speed,

$$
\Delta v_2 = \sqrt{\frac{GM}{r_2}}\left(1 - \sqrt{\frac{2r_1}{r_1 + r_2}}\right)
$$

The transfer takes half the ellipse's period, $\pi\sqrt{a_t^3/GM}$. More
than two burns, or burns not at the tangent points, cost more: the
Hohmann transfer is optimal for the two-impulse, coplanar, circular-to-
circular problem, and its optimality is why every geostationary
communications satellite flies it.

## 4. The Rocket Equation and the Case for Staging

A rocket's delta-v follows from momentum conservation (C1) applied to
the exhausted mass:

$$
\Delta v = v_e \ln\frac{m_0}{m_1}
$$

with $v_e$ the exhaust speed and $m_0/m_1$ the mass ratio. The
exponential is the tyrant: reaching low orbit costs about
$9.4\,\text{km/s}$ including losses, so with $v_e = 3\,\text{km/s}$ the
ratio is $e^{3.13} \approx 23$, meaning $96\%$ of the rocket must be
propellant and structure before any payload rides. A single stage's
ceiling is $v_e\ln(1/\varepsilon)$ with $\varepsilon$ the structural
fraction, about $7.6\,\text{km/s}$ at $\varepsilon = 0.08$, below what
orbit needs: staging exists because dropping empty structure resets the
mass ratio partway up, and the arithmetic, not fashion, forces it.

**Ponder (attempt the transfer).** Attempt to see why the cheapest route
between two circular orbits is an ellipse tangent to both, and what goes
wrong if you burn once, hard, at the inner orbit and then coast.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

A single burn at the inner orbit raises the far side of the orbit but
leaves the near side where it was: the new orbit is an ellipse tangent
at the burn point, with perigee at $r_1$ and apogee wherever the burn
sent it. If the apogee exceeds $r_2$, you arrive at $r_2$ on a steep
crossing with a large radial velocity, and matching the circular orbit
there costs a big second burn at an angle, which is delta-v spent for
nothing. The Hohmann ellipse is the one whose apogee equals $r_2$
exactly, so the arrival velocity is purely tangential and the second
burn is the smallest possible. Tangency at both ends is the geometric
statement of "no wasted radial motion".

</div>
</details>

**Ponder (attempt the exponential).** Attempt to compute the payload
fraction for a single stage with $v_e = 3\,\text{km/s}$, structural
fraction $8\%$, and a mission needing $9.4\,\text{km/s}$. Then attempt
the same mission with two equal stages, and decide where the gain comes
from.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Single stage: the mass ratio needed is $e^{3.13} \approx 23$, but the
structural ceiling at $\varepsilon = 0.08$ is a ratio of $1/0.08 =
12.5$, so the stage cannot even reach the speed with zero payload: the
mission is impossible. Two stages of $4.7\,\text{km/s}$ each need a
ratio of only $e^{1.57} \approx 4.8$, comfortably under the ceiling, and
the first stage's empty tank is dropped before the second begins. The
gain comes from discarding structure, which is dead mass that the
exponential charges compound interest on; staging is compound interest
avoided.

</div>
</details>

:::note[Quick check]

1. (E) Classify by energy: a body at $r = 2R_E$ with $v = 5\,\text{km/s}$,
   with $v = 7.9\,\text{km/s}$, and with $v = 12\,\text{km/s}$.
2. (E) Compute the escape speed from Earth's surface and from
   geostationary radius, and state the ratio to the circular speeds
   there.
3. (M) Compute the delta-v for a Hohmann transfer from a $400\,\text{km}$
   orbit to geostationary, and the transfer time.
4. (M) Derive $\Delta v = v_e\ln(m_0/m_1)$ from momentum conservation for
   a rocket in free space.
5. (M) Trap: "escape velocity is the speed you must keep to leave Earth,
   so a rocket that slows down after the burn falls back." Decide the
   error.
6. (M) A rocket with $v_e = 3.5\,\text{km/s}$ needs $9.0\,\text{km/s}$.
   Compute the mass ratio, and the payload fraction if the structure
   is $6\%$ of the stage.
7. (H) Decide why a geostationary satellite must be at $35{,}800\,\text{km}$
   altitude rather than at any convenient height, and what fixes the
   number.
8. (H) Synthesise with C3 and C2: draw the effective potential for
   $L \ne 0$, mark the circular orbit's minimum, and decide what the
   energy line does for a transfer ellipse and for a hyperbolic
   flyby.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Circular speed at $2R_E$ is $\sqrt{GM/2R_E} \approx
5.6\,\text{km/s}$ and escape is $7.9\,\text{km/s}$: so $5\,\text{km/s}$
is a bound ellipse with perigee below and apogee above (it is moving
slower than circular there, so it is near apogee); $7.9\,\text{km/s}$ is
exactly escape, the parabola; $12\,\text{km/s}$ is a hyperbola.
**2.** Surface: $11.2\,\text{km/s}$ against $7.9$, ratio $\sqrt{2}$;
geostationary: $4.34\,\text{km/s}$ against $3.07$, the same $\sqrt{2}$,
which is the general result $v_\text{esc} = \sqrt{2}v_c$.
**3.** $\Delta v_1 \approx 2.40\,\text{km/s}$, $\Delta v_2 \approx
1.46\,\text{km/s}$, total $3.86\,\text{km/s}$; transfer time
$\pi\sqrt{a_t^3/GM} \approx 5.3\,\text{hours}$.
**4.** In the rocket frame, expelling mass $dm$ at speed $v_e$ gives
$m\,dv = -v_e\,dm$, so $dv = -v_e\,dm/m$ and integrating gives
$\Delta v = v_e\ln(m_0/m_1)$.
**5.** Escape is an energy condition, not a speed to maintain: once
above escape energy, gravity decelerates the rocket forever but never
to rest, so the speed falls toward a positive limit, the hyperbolic
excess speed. The trap mistakes the speed at one moment for a
requirement at all moments.
**6.** $m_0/m_1 = e^{9/3.5} \approx 13.1$; with structure at $6\%$ of
the stage, the ceiling ratio is $1/0.06 \approx 16.7$, so the mission
is feasible but the payload is a small fraction of the final mass,
and the arithmetic is why real vehicles use three stages for that
budget.
**7.** Geostationary requires a $24$-hour period and zero inclination,
and Kepler's third law then fixes the radius: $r = (GMT^2/4\pi^2)^{1/3}
\approx 42{,}164\,\text{km}$ from the centre, $35{,}786\,\text{km}$
altitude. Any other height has a different period, so it would drift
relative to the ground.
**8.** $U_\text{eff}$ has a minimum at the circular radius; the
transfer ellipse's energy line sits above the minimum and crosses the
curve at $r_1$ and $r_2$, the two burns; a hyperbolic flyby's energy
line sits above the well's rim on both sides, crossing only once, the
periapsis, with the body arriving and leaving along the asymptotes.

</div>
</details>

:::

## Worked Example: LEO to Geostationary

**Problem.** A communications satellite sits in a $400\,\text{km}$
circular parking orbit. Compute the two Hohmann burns to reach
geostationary orbit ($r_2 = 42{,}164\,\text{km}$), the total delta-v,
and the coast time.

**Solution.** With $r_1 = 6771\,\text{km}$ and
$a_t = (r_1 + r_2)/2 = 24{,}468\,\text{km}$, the transfer's speed at
perigee is $\sqrt{GM(2/r_1 - 1/a_t)} \approx 10.07\,\text{km/s}$
against the circular $7.67\,\text{km/s}$:

$$
\Delta v_1 \approx 7.67\left(\sqrt{\frac{2 \times 42164}{6771 + 42164}} - 1\right)
\approx 7.67(1.315 - 1) \approx 2.40\,\text{km/s}
$$

At apogee the transfer arrives at $1.61\,\text{km/s}$ against the
circular $3.07\,\text{km/s}$, so the second burn *adds* speed:

$$
\Delta v_2 \approx 3.07\left(1 - \sqrt{\frac{2 \times 6771}{6771 + 42164}}\right)
\approx 3.07(1 - 0.527) \approx 1.46\,\text{km/s}
$$

Total $3.86\,\text{km/s}$, and the coast is half the transfer period,
$\pi\sqrt{a_t^3/GM} \approx 5.3$ hours. The asymmetry is worth noticing:
the first burn raises the orbit's energy, and the second burn is needed
because the apogee's circular speed is *higher* than the transfer's
arrival speed, not lower. At apogee the satellite is moving too slowly
for a circular orbit there, so it must be sped up to stay. $\blacksquare$

## Common Pitfalls

- **Thinking escape speed must be maintained.** It is an energy
  threshold; after it, the speed falls monotonically toward the
  hyperbolic excess.
- **Burning at the wrong point of the orbit.** Delta-v is cheapest at
  perigee for raising apogee and at apogee for raising perigee; a burn
  elsewhere spends velocity on radial motion that the target orbit does
  not want.
- **Ignoring the rocket equation's exponential.** Doubling delta-v
  squares the mass ratio; this is why mission design treats a hundred
  metres per second as expensive.
- **Confusing geostationary with geosynchronous.** Geostationary needs
  zero inclination and a circular orbit; a geosynchronous orbit with
  inclination traces a figure eight in the sky.

## Cross-References

- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: the force law
  and the cannon that set these thresholds.
- **[D2: Kepler's Laws](/course/d2-keplers-laws/)**: the ellipse and
  vis-viva this chapter steers.
- **[C1: Momentum](/course/c1-momentum/)**: the conservation behind
  the rocket equation.
- **[D4: Tides and Three Bodies](/course/d4-tides-and-three-bodies/)**:
  where the two-body picture starts to fail.
