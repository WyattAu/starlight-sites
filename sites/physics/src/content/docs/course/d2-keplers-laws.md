---
title: "D2: Kepler's Laws from Newton's"
description: "Three empirical regularities, each a conservation statement in disguise: the ellipse as the shape of a 1/r-squared orbit, equal areas as zero torque, and T-squared over r-cubed as the measurement that weighs the Sun - plus the vis-viva speed formula and Halley's comet."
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
    {"name": "D2: Kepler's Laws", "url": "https://physics.wyattau.com/course/d2-keplers-laws/"}
  ]
}
</script>

**Recall prompts.** Before reading: state Kepler's three laws from
memory. Which one says something about speed? What does the constant in
the third law depend on? Failure to answer is the signal to read closely.

**The Defect.** Kepler's laws are taught as three empirical rules to
memorise, and Newton's derivation arrives as a separate miracle, so the
student carries two unrelated bodies of knowledge: the sky's regularities
and the ground's laws. The defect is that the laws *are* the ground's
laws, applied to a $1/r^2$ force. The ellipse is the orbit's shape under
that force; equal areas is C5's zero torque; and the third law is the
force balance rewritten, with its constant $4\pi^2/GM$ carrying the
central mass. Without that, the third law looks like numerology, the
constant looks arbitrary, and the fact that the laws are approximations,
exact only for two bodies, is never stated.

**The One-Line Reveal.** Kepler measured three consequences of one force
law, and Newton showed which conservation each one is: shape from the
inverse square, area rate from zero torque, and period from the balance
that also lets you weigh the Sun with a stopwatch and a ruler.

**History.** Tycho Brahe spent two decades measuring Mars's position to
arcminute precision from his island observatory; Kepler inherited the
data in 1601 and fought it for years. His *Astronomia Nova* (1609)
records the war: circular orbits missed Mars's observed positions by
eight arcminutes, within Tycho's error bars but outside Kepler's
patience, and that discrepancy forced the ellipse. The equal-areas law
appeared in the same book; the harmonic law, $T^2 \propto a^3$, arrived
in *Harmonices Mundi* (1619), a book that also contained Kepler's
music-of-the-spheres speculations, and the good law outlived the
mysticism. Newton's *Principia* (1687) derived the ellipse from the
inverse-square force, settling the shape question that Hooke, Wren, and
Halley had all guessed at, and the derivation's difficulty is why Newton
had to invent the calculus to write it down. The laws are not exact:
planetary perturbations, and the $43$ arcseconds per century of
Mercury's perihelion precession, are the cracks that general relativity
later filled.

## 1. The Ellipse, and Where the Sun Sits

An ellipse is the set of points whose distances to two foci sum to a
constant, $2a$. Kepler's first law puts the Sun at *one focus*, not at
the centre, which is the point most often misremembered. With
eccentricity $e$ and semi-major axis $a$, the closest and farthest
approaches are

$$
r_p = a(1 - e), \qquad r_a = a(1 + e)
$$

and the orbit's polar equation is $r = a(1 - e^2)/(1 + e\cos\theta)$.
Circular orbits are the special case $e = 0$; most planets sit near it,
Earth at $e = 0.017$, while comets run the full range.

## 2. Equal Areas Is Zero Torque

The line from the Sun to the planet sweeps area at rate $dA/dt =
\tfrac{1}{2}r^2\dot\theta = L/(2m)$, and gravity points along that line,
supplying no torque, so $L$ is fixed and the rate is constant. The
planet moves fastest at perihelion and slowest at aphelion, with
$r_p v_p = r_a v_a$ for the perpendicular components. This is C5's
Kepler derivation returning with the ellipse's numbers attached, and it
is the cleanest example in the course of a conservation law predicting a
motion pattern before any force law is solved.

## 3. The Third Law, and What Its Constant Weighs

For a circular orbit, $GMm/r^2 = mv^2/r$ with $v = 2\pi r/T$ gives

$$
T^2 = \frac{4\pi^2}{GM}\,r^3
$$

and for an ellipse the same relation holds with $r$ replaced by $a$:
$T^2 = (4\pi^2/GM)a^3$. The constant is not universal: its value is set by the
central mass, which is why the moons of Jupiter obey a different constant
from the planets of the Sun, and why measuring a moon's period and
radius weighs its planet. Kepler's original statement, that the ratio is
the same for all planets, is the statement that the Sun's mass dominates
and the planets' masses are negligible corrections.

## 4. The Vis-Viva Formula

The orbital energy $E = K + U = \tfrac{1}{2}mv^2 - GMm/r$ is fixed, and
for a bound orbit it equals $-GMm/(2a)$, so

$$
v^2 = GM\left(\frac{2}{r} - \frac{1}{a}\right)
$$

the **vis-viva** ("living force") equation, Newton's own name for it.
Set $r = a$ and it returns the circular speed; set $r = r_p$ and it
gives the perihelion speed; let $a \to \infty$ and it gives the escape
speed from any radius. One formula covers every conic section, and it is
the fastest route through most orbital problems.

**Ponder (attempt the speed ratio).** A comet's perihelion is one tenth
of its aphelion. Attempt to find the ratio of its speeds at the two
points, using only equal areas, and then attempt to say where the
kinetic energy came from during the fall inward.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Equal areas gives $r_p v_p = r_a v_a$, so $v_p/v_a = r_a/r_p = 10$: the
comet is ten times faster at perihelion. The kinetic energy came from
the potential well: falling from $r_a$ to $r_p$ converts
$GMm(1/r_p - 1/r_a)$ of potential energy into motion, and the climb back
out converts it again. Nothing is created; the ellipse is a machine for
trading $U$ for $K$ twice per orbit.

</div>
</details>

**Ponder (attempt the constant).** Attempt to predict how the constant
$T^2/a^3$ compares for the Moon around Earth and for Earth around the
Sun, then compute both from known data and check the prediction.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The constant is $4\pi^2/GM$ with $M$ the central mass, so the Moon's
constant is larger than Earth's by the mass ratio $M_\text{Sun}/
M_\text{Earth} \approx 3.3\times10^5$. Check: Earth's $a = 1.496\times
10^{11}\,\text{m}$, $T = 3.156\times10^7\,\text{s}$, giving
$T^2/a^3 \approx 2.97\times10^{-19}\,\text{s}^2/\text{m}^3$; the Moon's
$a = 3.84\times10^8\,\text{m}$, $T = 2.36\times10^6\,\text{s}$, giving
$9.4\times10^{-14}$, larger by $3.2\times10^5$. The agreement is why the
third law doubles as a mass scale: find a satellite, time its orbit,
and you have weighed its primary.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is that Kepler's laws are three independent rules; the mistake is forgetting that the first and second are consequences of the inverse-square law.
:::note[Quick check]

1. (E) (E) An orbit has $a = 4.0\,\text{AU}$ and $e = 0.5$. Compute the
   perihelion and aphelion distances, and the period in years.
2. (E) Compute the ratio of speeds at perihelion and aphelion for the orbit
   in item 1.
3. (M) Use vis-viva with $GM = 4\pi^2\,\text{AU}^3/\text{yr}^2$ to compute
   Earth's orbital speed at $r = 1\,\text{AU}$, in km/s.
4. (M) State which focus holds the Sun, and what the other focus means
   geometrically (nothing physical, or something?).
5. (M) Trap: "Kepler's third law is $T^2 = r^3$, so a satellite twice as
   far out has a period eight times longer, in any units." Decide the
   two errors.
6. (M) An orbit has $a = 1.0\,\text{AU}$ and $e = 0.6$. Compute the
   perihelion and aphelion speeds by vis-viva, and check their ratio
   against equal areas.
7. (H) Decide why Kepler's laws are exact for two bodies and approximate
   for the Solar System, and name the observation that first exposed
   the approximation.
8. (H) Synthesise with C3: draw the effective potential $U_\text{eff}(r) =
   -GMm/r + L^2/(2mr^2)$ and decide what the centrifugal term does to
   the shape of the well, and what it forbids.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: the ellipse is the orbit's shape; the area law is its speed; the harmonic law is its period.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $r_p = 4(0.5) = 2\,\text{AU}$, $r_a = 4(1.5) = 6\,\text{AU}$;
$T = a^{3/2} = 8$ years. The tempting shortcut is assuming circular orbits to simplify; the mistake is that the second law is about equal areas in equal times, and circularising the orbit discards the speed variation the law encodes. **2.** $v_p/v_a = r_a/r_p = 3$: equal areas in equal times force the
speed to vary inversely with the radius, so perihelion motion runs
three times faster than aphelion. **3.** $v = 2\pi\,\text{AU}/\text{yr} \approx
6.28\,\text{AU/yr} \times 4.74\,\text{km/s per AU/yr} \approx
29.8\,\text{km/s}$, Earth's measured value. **4.** The Sun sits at one
focus; the other focus is empty space, a geometric partner with no
body in it, which is why "the Sun is at the centre" is wrong.
**5.** Error one: the constant is $4\pi^2/GM$, not one, so the equation
needs consistent units and the right central mass. Error two: doubling
$r$ gives $T$ larger by $2^{3/2} \approx 2.83$, not eight; eight is
the factor for $T^2$, not $T$. **6.** $r_p = 0.4\,\text{AU}$ and $r_a = 1.6\,\text{AU}$;
$v_p^2 = 39.48(5 - 1) = 157.9$, so $v_p \approx 12.6\,\text{AU/yr}
\approx 59.6\,\text{km/s}$, and $v_a^2 = 39.48(1.25 - 1) = 9.87$, so
$v_a \approx 3.14\,\text{AU/yr} \approx 14.9\,\text{km/s}$. The ratio
is $4 = r_a/r_p$, exactly what equal areas demands: two routes, one
answer.
**7.** Exact for two bodies because the two-body problem has a closed
solution; approximate with three or more because each body pulls on the
others, perturbing the ellipse. The first exposure was the Moon's
motion and the outer planets' residuals, and Mercury's perihelion
precession is the modern residue that Newtonian gravity cannot absorb.
**8.** The centrifugal term $L^2/(2mr^2)$ rises steeply at small $r$,
lifting the well's inner wall and creating a minimum at finite $r$: the
circular orbit. It forbids reaching $r = 0$ with nonzero $L$, which is
why a comet with angular momentum swings around rather than falling
into the Sun, and why the effective well's shape (not the bare $1/r$)
sets the orbit's radial motion.

</div>
</details>

The trap is assuming the naive reading suffices: The naive reading is the trap: the mistake is assuming the obvious answer survives scrutiny.
:::

## Worked Example: Halley's Comet

**Problem.** Halley's comet has $a = 17.8\,\text{AU}$ and
$e = 0.967$. Find its perihelion and aphelion distances, its period,
and its speed at perihelion, using $GM_\text{Sun} = 4\pi^2\,
\text{AU}^3/\text{yr}^2$.

**Solution.** Perihelion $a(1-e) = 17.8 \times 0.033 \approx
0.59\,\text{AU}$, aphelion $17.8 \times 1.967 \approx 35\,\text{AU}$:
the comet dives inside Venus's orbit and retreats beyond Neptune. The
period:

$$
T = a^{3/2} = 17.8^{1.5} \approx 75\,\text{years}
$$

which is why its returns are recorded across civilisations. Vis-viva at
perihelion:

$$
v^2 = 4\pi^2\left(\frac{2}{0.59} - \frac{1}{17.8}\right) \approx
39.48 \times 3.33 \approx 131
$$

so $v \approx 11.5\,\text{AU/yr} \approx 54\,\text{km/s}$, nearly twice
Earth's orbital speed. The comet spends most of its 75 years crawling
through the outer dark and a few months sprinting through the inner
system, exactly the equal-areas pattern: the same area per year, swept
by a short fast arc near the Sun and a long slow arc far away.
$\blacksquare$

## Common Pitfalls

- **Putting the Sun at the ellipse's centre.** The Sun is at a focus,
  and the offset is what makes perihelion and aphelion differ.
- **Using $T^2 = r^3$ without the constant.** The relation needs
  consistent units and the correct central mass; the constant is the
  measurement's content.
- **Assuming constant orbital speed.** Equal areas forbids it: the
  planet's speed varies by the ratio of its distances.
- **Treating Kepler's laws as exact.** They are the two-body solution;
  perturbations, and Mercury's $43''$ per century, mark where the
  Newtonian picture runs out.

## Cross-References

- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: the force law
  whose consequences these three laws are.
- **[C5: Angular Momentum](/course/c5-angular-momentum-conservation/)**:
  the zero-torque argument behind equal areas.
- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the effective well that shapes the radial motion.
- **[D3: Orbits and Escape](/course/d3-orbits-and-escape/)**: the same
  formulas used to plan transfers and escapes.
