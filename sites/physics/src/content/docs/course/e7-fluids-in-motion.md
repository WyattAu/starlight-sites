---
title: "E7: Fluids in Motion: Bernoulli and Flow"
description: "Mass conservation forces the speed and energy conservation prices it: continuity, Bernoulli derived from a fluid slug, Torricelli's efflux, the Venturi, Prandtl's boundary layer, and the equal-transit-time airfoil myth finally buried."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-e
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
    {"name": "Stage E", "url": "https://physics.wyattau.com/course/"},
    {"name": "E7: Fluids in Motion", "url": "https://physics.wyattau.com/course/e7-fluids-in-motion/"}
  ]
}
</script>

**Recall prompts.** Before reading: what happens to the speed of water
in a pipe that narrows? Does fast-moving air always sit at low
pressure? What is wrong with the explanation that a wing's top curve
makes air travel farther in the same time? Failure to answer is the
signal to read closely.

**The Defect.** Bernoulli's principle is taught as a slogan, "fast
means low pressure," detached from its derivation and its domain. The
slogan is then stretched to explain everything from atomizers to
airplane wings, including the equal-transit-time myth, the claim that
air flowing over a wing's curved top must meet its underside partner
at the trailing edge, which no measurement has ever supported. The
deeper defects are two: continuity, the mass conservation that forces
the speed change in a narrowing pipe, is skipped, so "fast" has no
cause; and the principle's limits, steady, incompressible, inviscid,
along a streamline, are never stated, so students apply it across
shock waves and turbulence where it fails.

**The One-Line Reveal.** Two conservation laws in sequence: mass
conservation forces a narrowing flow to speed up, and energy
conservation forces its pressure to drop, giving $p + \tfrac{1}{2}
\rho v^2 + \rho g y = \text{const}$ along any streamline of a steady,
inviscid, incompressible flow.

**History.** Daniel Bernoulli published the principle in
*Hydrodynamica* (1738), and the publication became the most bitter
priority dispute in the family that produced eight mathematicians:
his father Johann, then nearly eighty, published his own *Hydraulica*
in 1743 backdated to 1732 to claim precedence over his son's work.
Leonhard Euler, Daniel's friend and Johann's student, put the fluid
equations into their modern form in 1755. Henri Pitot presented the
tube that measures flow speed in 1732; Giovanni Battista Venturi's
constricted-tube studies appeared in 1797. The modern correction is
Ludwig Prandtl's 1904 boundary layer: real fluids stick to surfaces,
and the thin viscous layer he identified is where drag is born and
where separation stalls wings, an addition that keeps Bernoulli
honest about what it ignores.

## 1. Continuity: Mass Conservation Forces the Speed

In a pipe of varying cross-section, fluid neither piles up nor voids.
For incompressible flow, the volume entering per second equals the
volume leaving:

$$
A_1 v_1 = A_2 v_2
$$

Halve the area and the speed doubles: the narrowing *causes* the
acceleration, which is why putting a thumb over a hose raises the
jet's speed. Compressible flow (gas dynamics) replaces the volume
equality with a mass equality, $\rho A v = \text{const}$, and the
picture changes: above the sound speed, area and speed stop being
opposed, the fact supersonic nozzles exploit.

## 2. Bernoulli, from Energy

Follow a slug of fluid along a streamline and do the work-energy
audit. Pressure behind the slug does positive work; pressure ahead
does negative work; gravity trades potential energy; the slug's
kinetic energy changes as the streamlines converge. The result:

$$
p + \tfrac{1}{2}\rho v^2 + \rho g y = \text{const}
$$

per unit volume, along a streamline, for steady inviscid incompressible
flow. Every term is an energy density: pressure energy, kinetic
energy, gravitational energy. The slogan "fast means low pressure" is
this equation with the other terms held fixed, and it is valid only
in that comparison: pressure in a fast jet can exceed the ambient if
the jet is higher, deeper, or driven by a pump.

## 3. The Working Applications

**Torricelli's efflux.** A hole at depth $h$ in a tank drains at the
speed of free fall from that height, $v = \sqrt{2gh}$, because the
surface and the jet share atmospheric pressure and the energy ledger
reduces to C2's fall.

**The Venturi.** A constriction forces speed up by continuity and
pressure down by Bernoulli: the carburettor, the flowmeter, the
nebuliser, and the laboratory's pressure-tap vacuum all read the
pressure drop across a throat.

**The Pitot tube.** A tube facing the flow measures the stagnation
pressure, where the stream decelerates to rest and converts
$\tfrac{1}{2}\rho v^2$ into pressure; subtract the static pressure
and you have the airspeed. Every aircraft carries this arithmetic on
its nose.

**Curveballs and the Magnus effect.** A spinning ball drags a boundary
layer asymmetrically, deflecting the wake, and the reaction pushes
the ball sideways: Newton's third law with a pressure asymmetry as
the middleman, roughly a metre of horizontal break on a well-spun
baseball.

**Ponder (attempt the myth).** The school explanation: air over the
curved top travels farther "in the same time," so it moves faster,
so pressure is lower, so lift. Attempt the audit: why must the two
air parcels meet at the trailing edge, do they, and what actually
produces the pressure difference?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Nothing requires the parcels to reunite: wind-tunnel smoke and
simulations show the top parcel arrives *early*, ahead of its
underneath partner, not simultaneously. The correct account: the
wing's shape and angle of attack turn the airflow downward, the air
below is compressed and the air above is stretched, and the resulting
pressure difference times the wing area is the lift, with Newton's
third law collecting the equal downward momentum flux in the wake.
Bernoulli connects the measured speeds to the measured pressures, but
it is the flow turning, not a synchronised race, that sets them. The
myth survives because it is tidy: cause, effect, and a moral about
curves, all wrong in the middle link.

</div>
</details>

**Ponder (attempt the curtain).** A hot shower pushes the curtain
inward, and "the falling water draws air with it by Bernoulli" is the
common story. Attempt the audit: which mechanisms compete, which one
moves a *cold* shower's curtain, and what experiment would decide?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Three candidates compete: Bernoulli entrainment (the falling water
drags air down and out, lowering pressure inside), the chimney effect
(warm air inside rises and spills over the top, drawing cool air in
at the bottom), and spray momentum (droplets fling air sideways into
a vortex). A cold shower still moves the curtain, and the inward flow
at ankle height persists with the top sealed, which favours the
chimney-vortex combination over pure entrainment; the deciding
experiment fills the room with smoke and watches the flow direction.
The lesson is E2's lesson again: a plausible mechanism plus a real
effect is not an established cause, and the audit is what separates
them.

</div>
</details>

:::note[Quick check]

1. (E) Water flows at $2\,\text{m/s}$ in a $5\,\text{cm}$ pipe that
   narrows to $2.5\,\text{cm}$. Compute the new speed.
2. (E) For the same constriction, compute the pressure drop across it.
3. (M) Derive Torricelli's law from Bernoulli, and compute the efflux
   speed for a hole $1\,\text{m}$ below the surface.
4. (M) State the four conditions Bernoulli's derivation assumes, and name
   one flow where each fails.
5. (M) Trap: "a jet of fast air has low pressure, so it cannot push a
   ping-pong ball into it." Decide what the trap ignores about driven
   jets.
6. (M) A Pitot tube reads stagnation-to-static difference $500\,\text{Pa}$
   in air ($\rho = 1.2\,\text{kg/m}^3$). Compute the airspeed.
7. (H) Decide why a chimney draws better when it is taller, in Bernoulli
   language, and why the answer involves the air's density
   difference rather than speed.
8. (H) Synthesise with E6 and C2: state what is conserved along a
   streamline, what continuity adds, and why the narrowing pipe's
   pressure drop is energy conservation wearing E6's statics as a
   baseline.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Area ratio $4$ (diameter halved), so $v_2 = 4 \times 2 =
8\,\text{m/s}$. The tempting shortcut is applying Bernoulli along a streamline that crosses a pump or a viscous loss; the mistake is that the equation holds only along a single lossless streamline, and mixing streams adds bookkeeping the formula cannot absorb. **2.** $\Delta p = \tfrac{1}{2}\rho(v_2^2 - v_1^2) =
500(64 - 4) = 30\,\text{kPa}$, three tenths of an atmosphere across a
centimetres-scale throat: the working pressure of atomizers and
vacuum taps. **3.** Surface and jet both at atmospheric pressure and
surface speed negligible, so $\rho g h = \tfrac{1}{2}\rho v^2$ and
$v = \sqrt{2gh} \approx 4.4\,\text{m/s}$ at $1\,\text{m}$: the free-fall
result, because gravity paid the kinetic energy. **4.** Steady (fails
in gusts and water hammer), incompressible (fails at Mach $0.3$ and
up), inviscid (fails in the boundary layer and in pipes of any real
length), along a streamline (fails across a curved or swirling
flow). **5.** A driven jet's pressure is set by its *source* relative
to ambient, not by "fast equals low": the jet's stagnation pressure
on the ball's face exceeds ambient, which is why the ball sits in the
jet and why it rides the edge, where the entrained air's lower
pressure and the jet's centerline push balance. Fast and low applies
along a streamline, not between a jet and the room. **6.** $v =
\sqrt{2\Delta p/\rho} = \sqrt{2 \times 500/1.2} \approx 29\,
\text{m/s} \approx 104\,\text{km/h}$, a light aircraft's approach
speed, which is why the arithmetic is on the instrument panel.
**7.** A taller column of warm flue gas has more buoyant pressure
difference against the cool outside air (E6's $\rho g h$ with two
densities), so the draft scales with height; the speed follows from
the pressure difference, not the other way. **8.** Energy per volume
is constant along a streamline; continuity forces where the kinetic
share must rise; and the pressure drop that pays for it is C2's
work-energy theorem with pressure work substituted for force times
distance.

</div>
</details>

:::

## Worked Example: The Venturi Tap

**Problem.** A laboratory water aspirator narrows a $12\,\text{mm}$
pipe carrying $1.5\,\text{m/s}$ to a $4\,\text{mm}$ throat. Compute the
throat speed, the throat pressure relative to the supply line's
$200\,\text{kPa}$ absolute, and decide whether the device can draw a
vacuum against a vessel at $70\,\text{kPa}$.

**Solution.** The area ratio is $(12/4)^2 = 9$, so the throat speed is
$13.5\,\text{m/s}$. Bernoulli across the constriction:

$$
p_\text{throat} = p_1 + \tfrac{1}{2}\rho(v_1^2 - v_2^2) = 200{,}000
+ 500(2.25 - 182.25) \approx 200{,}000 - 90{,}000 = 110{,}000\,\text{Pa}
$$

$110\,\text{kPa}$ at the throat is above the vessel's $70\,\text{kPa}$,
so *this* aspirator cannot draw the vessel down: flow would run
backward. The calculation is the design tool: reaching $70\,\text{kPa}$
needs a bigger supply pressure or a narrower throat, and the same
arithmetic says why water aspirators top out near the vapour pressure
of water, where the flow cavitates and the Bernoulli assumptions fail
outright. $\blacksquare$

## Common Pitfalls

- **Applying "fast means low pressure" between unrelated points.** The
  equation holds along a streamline with a constant; comparing a jet
  to the room needs care about what the constant is.
- **Teaching lift by equal transit time.** The parcels do not reunite;
  lift comes from flow turning and the resulting pressure difference,
  with Bernoulli relating speeds to pressures, not causing them.
- **Forgetting viscosity entirely.** Prandtl's boundary layer is where
  drag and separation live; Bernoulli's inviscid flow would have no
  drag at all, the paradox that motivated the boundary layer's
  discovery.
- **Using Bernoulli across shocks, pumps, or turbulence.** Each adds
  or removes mechanical energy; the constant resets, and the equation
  must be reapplied with the new source accounted.

## Cross-References

- **[E6: Fluids at Rest](/course/e6-fluids-at-rest/)**: the static
  pressure this equation reduces to when $v = 0$.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the ledger
  Bernoulli is, written per unit volume.
- **[E8: The Doppler Effect](/course/e8-the-doppler-effect/)**: what
  relative motion does to waves carried by such flows.
- **[Stage F: Heat](/hub/)**: where compressibility, entropy, and the
  gas dynamics beyond Mach $0.3$ belong.
