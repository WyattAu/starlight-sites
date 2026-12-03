---
title: "D4: Tides and the Three-Body Problem's Door"
description: "Tides are the gradient of gravity, not gravity: the difference in pull across a planet stretches it into two bulges, the same 1/r-cubed arithmetic that beats the Sun, spins down the Earth, locks the Moon's face, and tears comets at the Roche limit."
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
    {"name": "D4: Tides", "url": "https://physics.wyattau.com/course/d4-tides-and-three-bodies/"}
  ]
}
</script>

**Recall prompts.** Before reading: why are there two high tides a day?
Why does the Moon keep the same face toward Earth? What happens to a
comet that passes too close to a planet? Failure to answer is the signal
to read closely.

**The Defect.** Tides are explained as "the Moon pulls the water toward
it," which predicts one bulge and leaves the second unexplained, cannot
say why the Sun's tide is weaker than the Moon's despite a pull about
$180$ times stronger, and cannot explain why the open ocean's tide is
half a metre while the Bay of Fundy's is sixteen. The defect is using
the *total* force where the physics needs the *difference*: the Moon
pulls the near water more than Earth's centre and the far water less,
and the stretch, not the pull, is the tide. Once the gradient is the
subject, every tidal phenomenon, including the Moon's locked face and
the Earth's lengthening day, is one arithmetic.

**The One-Line Reveal.** Tides are the difference in gravitational
acceleration across a body, which falls off as $1/r^3$ and stretches the
body along the line to the perturber: two bulges, one near, one far,
both made by the same differential pull.

**History.** Newton explained the tides in the *Principia* (1687) as
differential gravity, the first correct account. Galileo had argued the
opposite two decades earlier, in his 1616 *Discourse on the Tides*: he
derived tides from Earth's combined rotation and orbital motion and
dismissed the Moon's action, treating the lunar correlation as
coincidence. It was one of his few large errors, and it shows how
seductive a mechanism can be when it explains some of the data. Laplace
put tidal theory on its modern footing with the 1776 tidal equations;
William Thomson (Lord Kelvin) built tide-predicting machines in the
1870s that summed the harmonic constituents, mechanical computers that
forecast ports for decades. The Moon's recession was measured directly
by lunar laser ranging after Apollo, $3.8\,\text{cm}$ per year, and the
day's lengthening, about $1.7\,\text{ms}$ per century, is read from
ancient eclipse records and coral growth bands: the two numbers are the
same angular momentum transaction, C5's conservation applied to the
Earth-Moon system. Édouard Roche derived his limit in 1848, and the
three-body problem's non-integrability was proved by Poincaré's 1890
prize memoir, which founded chaos theory by failing to solve it.

## 1. Differential Gravity: the $1/r^3$ Stretch

Take Earth of radius $R$ at distance $d$ from the Moon. The
acceleration at Earth's centre is $GM_m/d^2$; at the near surface it is
$GM_m/(d-R)^2$; at the far surface, $GM_m/(d+R)^2$. Expand to first
order in $R/d$:

$$
\Delta a_\text{near} \approx \frac{2GM_m R}{d^3}, \qquad
\Delta a_\text{far} \approx -\frac{2GM_m R}{d^3}
$$

The near side is pulled *more* than the centre, the far side *less*, and
in Earth's freely falling frame both differences point outward: two
bulges. The $1/r^3$ is decisive. With $d_\text{Moon} = 3.84\times10^8\,
\text{m}$ and $d_\text{Sun} = 1.50\times10^{11}\,\text{m}$, the Moon's
tidal acceleration is

$$
\Delta a_\text{Moon} \approx \frac{2(4.9\times10^{12})(6.37\times10^6)}
{(3.84\times10^8)^3} \approx 1.1\times10^{-6}\,\text{m/s}^2
$$

and the Sun's is $5.1\times10^{-7}\,\text{m/s}^2$: the Moon wins by
$2.2$, though the Sun's total pull is far larger. Spring tides at new
and full Moon add the two, neap tides at quarter subtract them, and the
ratio $2.2$ is why the spring range is about three times the neap range.

## 2. Tidal Locking and the Lengthening Day

A tide raised on a rotating body is dragged ahead of the perturber by
the body's spin, and the misalignment exerts a torque that spins the
body down. The Moon, small and close, was locked long ago: its rotation
period equals its orbital period, so one face always points at Earth.
Earth, large and far, is still slowing: the day grows by about
$1.7\,\text{ms}$ per century, and the angular momentum lost by Earth's
spin goes into the Moon's orbit, which widens by $3.8\,\text{cm}$ per
year. Eventually, in tens of billions of years, Earth's day would equal
the lunar month and the Moon would hang over one longitude, but the Sun's
evolution will intervene first. Tidal locking is also why the Pluto-
Charon system is mutually locked, and why close-in exoplanets are found
with synchronous rotation.

## 3. The Roche Limit

A small body held together by its own gravity is torn when the tidal
stretch across it exceeds its self-gravity. Setting the two equal gives
the **Roche limit**:

$$
d_\text{Roche} \approx 2.44\,R_P\left(\frac{\rho_P}{\rho_m}\right)^{1/3}
$$

inside which a fluid or loosely bound body disintegrates into a ring.
Saturn's rings sit inside it, which is why they are rings and not a
moon; comet Shoemaker-Levy 9 was pulled apart before its 1994 impact
with Jupiter; and the same criterion decides how close a moon can orbit
before it becomes debris.

## 4. The Door to Three Bodies

Two bodies have a closed solution, which is what D2's Kepler laws are.
Three do not: Poincaré showed that the general three-body problem has no
solution in closed form, because the motion is chaotic, sensitive to
initial conditions, and the series that nearly work diverge. What
survives is a catalogue of special cases: the five Lagrange points where
a small body can co-rotate with two large ones (the James Webb telescope
sits at the Sun-Earth L2), the resonances that lock Pluto to Neptune in
a 3:2 period ratio, and the Hill-stability criterion that keeps moons in
their planet's sphere of influence. The door is not closed, it is
narrow: exact solutions exist on a measure-zero set of initial
conditions, and everything else requires numerical integration.

**Ponder (attempt the far bulge).** The Moon pulls the far-side water
*toward* the Moon, which is toward Earth, so why does the far side bulge
*away*? Attempt the explanation in Earth's freely falling frame, then
attempt the same explanation in the inertial frame.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In Earth's frame, which accelerates toward the Moon at $GM_m/d^2$, every
point feels the Moon's pull minus that shared acceleration. The near
point feels more, so it is pushed away from Earth's centre; the far
point feels less, so the shared acceleration exceeds the local pull and
it is left behind, also away from the centre. Both ends stretch. In the
inertial frame there is no "left behind": the far water accelerates
less than Earth's centre, so Earth's centre catches up
toward the Moon faster than the far water does, and the gap between
them grows: the bulge. The two frames describe one geometry, and the
rotating-frame description needs no centrifugal force to be correct.

</div>
</details>

**Ponder (attempt the lock).** Attempt to say why tidal friction always
drives a body toward synchronous rotation rather than away from it, and
what would happen to the Moon if it spun twice as fast as it orbits.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The tide raised by Earth on the Moon is dragged ahead of the Earth-Moon
line by the Moon's excess spin, and Earth's pull on that leading bulge
torques the Moon's spin down. The process runs one way because the
misalignment's sign follows the sign of the spin excess: faster than
synchronous, the bulge leads and the torque brakes; slower, the bulge
lags and the torque speeds it up. Both paths end at synchronous
rotation, the stable fixed point. A Moon spinning twice as fast would
be braked within a few hundred million years, its tidal bulge flexing
and heating it in the meantime, which is why some close-in moons are
volcanically active (Io) and why the Moon's own face is frozen.

</div>
</details>

:::note[Quick check]

1. (E) Compute the Moon's tidal acceleration across Earth, and the Sun's,
   and state the ratio.
2. (E) State why the tidal force scales as $1/r^3$ while gravity scales as
   $1/r^2$, and what the extra factor of $r$ is.
3. (M) A comet of density $500\,\text{kg/m}^3$ approaches Jupiter
   ($R = 7.15\times10^7\,\text{m}$, $\rho = 1326\,\text{kg/m}^3$).
   Compute the Roche limit in Jupiter radii.
4. (M) Explain why the open ocean's tide is small while some bays amplify
   it enormously, and name the resonance involved.
5. (M) Trap: "the far-side bulge is caused by centrifugal force pushing
   the water outward." Decide what is right and what is misleading in
   that statement.
6. (M) The Moon recedes $3.8\,\text{cm/yr}$ while Earth's day lengthens.
   Decide which conservation law connects the two, and which body gains
   angular momentum.
7. (H) Decide why the James Webb telescope orbits at Sun-Earth L2 rather
   than at Earth, and what L2's stability property is.
8. (H) Synthesise with C5 and D2: state what tidal locking conserves, what
   it does not, and why the Moon's locked face is a consequence of
   angular momentum bookkeeping rather than a coincidence.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Moon $1.1\times10^{-6}\,\text{m/s}^2$, Sun
$5.1\times10^{-7}\,\text{m/s}^2$, ratio $2.2$: the Moon's tide is
stronger by the cube of the distance advantage, despite the Sun's much
larger total pull. **2.** The tide is the *difference* of the $1/r^2$
field across a distance $R$, and a difference is a derivative: $d/dr$
of $1/r^2$ brings down a factor $1/r$, giving $1/r^3$. The extra factor
is the body's own size compared with the distance, the small parameter
of the expansion. **3.** $d = 2.44(7.15\times10^7)(1326/500)^{1/3}
\approx 2.4\times10^8\,\text{m}$, about $3.4$ Jupiter radii: Shoemaker-
Levy 9's disruption was this criterion at work. **4.** The open ocean's
tide is a few decimetres because the water is free to flow and the
equilibrium tide is small; a bay with a length near the tidal wave's
quarter-wavelength resonates, and the Bay of Fundy's geometry amplifies
the range to sixteen metres. The tide is a forced oscillation, and
resonance does the rest. **5.** Right: in the rotating frame the outward
pseudo-force exists and its gradient does stretch the water. Misleading:
it is a bookkeeping force with no partner, the inertial explanation is
differential gravity, and the phrase invites the error that tides are
about the frame rather than the field's gradient. **6.** Angular
momentum, conserved for the Earth-Moon system with the Sun's torque
negligible on these timescales; Earth loses spin angular momentum and
the Moon's orbit gains it, so the Moon recedes and the day lengthens.
**7.** L2 keeps the telescope in the same direction as the Sun, so its
sunshield blocks both, and it is far enough from Earth's thermal and
radio noise; L2 is a saddle of the effective potential, unstable, so
station-keeping burns are needed periodically. **8.** Locking conserves
the system's total angular momentum and dissipates spin energy as heat;
it does not conserve the spin, which is transferred to the orbit. The
locked face is the fixed point of that transfer, so it is forced by
bookkeeping, not chosen.

</div>
</details>

:::

## Worked Example: Spring and Neap

**Problem.** Compute the tidal acceleration at Earth's surface due to
the Moon and the Sun, and predict the ratio of spring to neap tidal
range if the ocean responded linearly.

**Solution.** The differential accelerations are

$$
\Delta a_\text{Moon} = \frac{2GM_m R_E}{d_m^3} \approx
\frac{2(4.9\times10^{12})(6.37\times10^6)}{(3.84\times10^8)^3}
\approx 1.1\times10^{-6}\,\text{m/s}^2
$$

$$
\Delta a_\text{Sun} = \frac{2GM_s R_E}{d_s^3} \approx
\frac{2(1.33\times10^{20})(6.37\times10^6)}{(1.50\times10^{11})^3}
\approx 5.1\times10^{-7}\,\text{m/s}^2
$$

At new and full Moon the bulges align and add:
$1.6\times10^{-6}\,\text{m/s}^2$. At quarter Moon they are
perpendicular, and the tidal *range* is the difference of the two
components, roughly $0.6\times10^{-6}\,\text{m/s}^2$. The ratio is
about $2.7$, so spring tides run roughly three times neap tides, which
is what tide tables show. The Sun's contribution is not negligible, at
$46\%$ of the Moon's, and the phrase "the Moon causes the tides" is the
same kind of half-truth as "gravity makes things fall": true, and
incomplete in a way that hides the arithmetic. $\blacksquare$

## Common Pitfalls

- **Explaining one bulge.** The far-side bulge is the far water falling
  behind, not being pushed away by a force; without it, half the
  world's tides are unexplained.
- **Ranking tides by total pull.** The Sun pulls $180$ times harder and
  raises a smaller tide; the gradient's $1/r^3$ decides.
- **Treating the equilibrium tide as the actual tide.** Ocean basins
  resonate and rotate (amphidromic systems), so real tides are a
  forced-oscillation problem with geography as a parameter.
- **Expecting the three-body problem to be solved.** Poincaré's result
  is that the general case is chaotic; mission design uses numerical
  integration and special-case orbits (Lagrange points, resonances),
  not closed formulas.

## Cross-References

- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: the field whose
  gradient is the tide.
- **[D2: Kepler's Laws](/course/d2-keplers-laws/)**: the two-body
  solution that the third body breaks.
- **[C5: Angular Momentum](/course/c5-angular-momentum-conservation/)**:
  the conservation behind tidal locking and the lengthening day.
- **[E1: Oscillators](/course/e1-oscillators/)**: the resonance that
  turns a decimetre tide into a sixteen-metre bore.
