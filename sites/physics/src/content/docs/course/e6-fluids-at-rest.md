---
title: "E6: Fluids at Rest: Pressure and Buoyancy"
description: "Pressure is isotropic and depth rules it: the hydrostatic law, Torricelli's 1643 barometer against the horror vacui, Pascal's Puy-de-Dome proof, Archimedes' force derived from pressure differences rather than recited, and the crown that needs no melting."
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
    {"name": "E6: Fluids at Rest", "url": "https://physics.wyattau.com/course/e6-fluids-at-rest/"}
  ]
}
</script>

**Recall prompts.** Before reading: what holds a barometer's column up?
Does the buoyant force depend on the object's weight or on something
else? Does water pressure at a given depth depend on the container's
shape? Failure to answer is the signal to read closely.

**The Defect.** Fluid statics is taught as two formulas, $p = \rho gh$
and Archimedes' $F = \rho_f g V$, recited without their derivations, so
the student cannot say why the buoyant force should equal the weight of
displaced fluid, cannot tell whether it applies to a floating hull or
only to a submerged block, and inherits the folk physics: vacuum
"sucking" water up straws, pressure depending on the container's shape,
heavy things sinking because they are heavy. The second defect is
historical: the barometer's column was explained by nature's abhorrence
of vacuum for a decade after Torricelli measured it, and the explanation
died only when Pascal's mountain experiment showed the column shrinking
where the atmosphere thins.

**The One-Line Reveal.** A static fluid pushes equally in all
directions, and pressure grows with depth at $\rho g$ per metre, so the
bottom of a submerged body feels more pressure than its top and the
difference is a force equal to the weight of displaced fluid: Archimedes'
principle is the hydrostatic law integrated.

**History.** Archimedes derived buoyancy in *On Floating Bodies* around
250 BC, and Vitruvius's later retelling supplied the bathtub story
whose details historians distrust: the crown question needed a density
comparison, which hydrostatic weighing provides, and melting the crown
to measure its volume would have been pointless since volume is what
hydrostatics measures without damage. Evangelista Torricelli inverted a
mercury-filled tube in 1643 and found the column falls to $760\,\text{mm}$,
leaving a void above it: the first sustained vacuum, the barometer, and
a direct measurement of the atmosphere's weight. Blaise Pascal's
brother-in-law Florin Périer carried a barometer up the Puy-de-Dôme in
1648 and watched the column drop as the mountain rose, which killed the
horror vacui explanation: the column's height tracks the atmosphere
above it, not nature's preferences. Pascal's barrel burst in Rouen the
same year, a barrel sealed at the top of a tall water column, and the
hydrostatic paradox entered engineering: pressure depends on depth,
not on the water's total weight.

## 1. The Hydrostatic Law

A static fluid element must have zero net force, and the only forces
are pressure on its faces and gravity. Balance gives

$$
\frac{dp}{dy} = -\rho g, \qquad p(y) = p_0 + \rho g h
$$

with $h$ the depth below the surface. Pressure grows $\rho g$ per
metre of depth, about $9.8\,\text{kPa}$ per metre in water and one
atmosphere per $10\,\text{m}$: a diver at $30\,\text{m}$ carries four
atmospheres. The law says nothing about the container's width or
shape, which is the paradox: a thin $10\,\text{m}$ tube and a lake
$10\,\text{m}$ deep have the same bottom pressure per unit area.
The atmosphere is the same law with compressible $\rho$, giving an
exponential fall with a scale height near $8.4\,\text{km}$: pressure
halves roughly every $5.5\,\text{km}$ of climb.

## 2. Buoyancy, Derived

Submerge a body and integrate the hydrostatic pressure over its
surface. Horizontal components cancel by symmetry; vertically, the
pressure on the bottom exceeds the top by $\rho_f g \Delta y$, and
the difference integrates to

$$
F_B = \rho_f\, g\, V_\text{displaced}
$$

upward: the weight of displaced fluid. The derivation says the force
depends on the displaced *volume* and the fluid's density, and on
nothing about the body, not its weight, not its material, not its
hollow spaces beyond the volume they enclose. A steel ship floats
because its hull encloses enough volume that the displaced water
weighs more than the ship; a steel bolt sinks because it displaces
little. Archimedes' principle is this chapter's law integrated, not a
separate rule.

## 3. The Barometer and What Pushes

Torricelli's tube, closed at top, inverted into a mercury pool: the
column falls until the pool's atmospheric pressure balances
$\rho_\text{Hg}\,g\,h$, giving $h = p_\text{atm}/\rho_\text{Hg}g
\approx 0.76\,\text{m}$, with a near-vacuum (Torricellian vacuum)
above. Mercury is the practical fluid because water would need
$10.3\,\text{m}$ of tube: same pressure, thirteen times the column.
Pascal's mountain test inverted the causal story: at altitude the
column falls because there is less atmosphere pushing on the pool,
and the vacuum above the column never "pulled" anything.

**Ponder (attempt the straw).** Attempt to explain drinking through a
straw without saying "suction": what actually moves the liquid, what
does the mouth do, and why does the trick fail above about
$10\,\text{m}$ of straw?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The mouth expands, lowering the gas pressure at the straw's top;
atmospheric pressure on the drink's surface then pushes liquid up the
straw. "Suction" is pressure reduction, not pulling: nothing pulls.
The column's ceiling is the atmosphere's whole weight: even a perfect
vacuum at the top can support only $10.3\,\text{m}$ of water
(Torricelli's number divided by mercury's density ratio), which is
why trees cannot lift sap with suction alone above their capillary
and osmotic heights and why no straw, however long, drinks from a
deep well by mouth.

</div>
</details>

**Ponder (attempt the crown).** Attempt Archimedes' problem with
hydrostatics instead of a bathtub: given a $1\,\text{kg}$ crown
displacing $52.5\,\text{cm}^3$ of water, compute its density, compare
with gold ($19{,}300\,\text{kg/m}^3$) and silver
($10{,}490\,\text{kg/m}^3$), and decide what was swapped.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\rho = m/V = 1/52.5\times10^{-6} \approx 19{,}050\,\text{kg/m}^3$,
below gold's $19{,}300$: about $1.3\%$ light. Pure gold's volume
would be $51.8\,\text{cm}^3$, so the crown carries an excess
$0.7\,\text{cm}^3$. If mass $m$ of gold was replaced by silver of
equal mass, the volume excess is
$m(1/10{,}490 - 1/19{,}300) = m\,(4.35\times10^{-5}\,\text{m}^3/
\text{kg})$, so $m = 0.7\times10^{-6}/4.35\times10^{-5} \approx
0.016\,\text{kg}$: sixteen grams of gold swapped for silver. No
melting, no damage, one measurement: the density comparison is the
whole detective story, and it needs the buoyancy law rather than the
bathtub.

</div>
</details>

:::note[Quick check]

1. (E) Compute the gauge pressure at $10\,\text{m}$ depth in seawater
   ($\rho = 1025\,\text{kg/m}^3$), and the total pressure there.
2. (E) Derive the barometer height from $p_\text{atm} = \rho g h$ for
   mercury and for water, and state why meteorology kept mercury for
   300 years.
3. (M) A block floats with $70\%$ of its volume submerged. Compute its
   density, and state the general flotation rule.
4. (M) Decide whether the buoyant force on a submerged steel sphere
   changes if it is moved deeper, and why.
5. (M) Trap: "a vacuum cleaner works because the vacuum pulls the dust
   in." Decide the error, and restate the mechanism in pressure
   language.
6. (M) A hydraulic lift has a $2\,\text{cm}$ input piston and a
   $20\,\text{cm}$ output piston. Compute the force multiplication,
   and the distance trade-off.
7. (H) The Puy-de-Dôme experiment: the column dropped by about $8\,\text{cm}$
   of mercury over $1000\,\text{m}$ of climb. Compute the pressure
   change, and what fraction of atmospheric pressure it is.
8. (H) Synthesise with D1 and C2: the atmosphere is a fluid in gravity.
   Decide why its density falls exponentially rather than linearly,
   and what the scale height $8.4\,\text{km}$ is made of.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $p = \rho g h = 1025 \times 9.81 \times 10 \approx
101\,\text{kPa}$ gauge, almost exactly one atmosphere, so total is
about $2\,\text{atm}$. The tempting shortcut is applying p = rho g h across connected containers of different shapes; the error is that pressure depends on depth alone, and shape-based reasoning produces the very hydrostatic paradox it cannot resolve. **2.** $h = p/\rho g$: mercury $101325/
(13534 \times 9.81) \approx 0.76\,\text{m}$; water $101325/(998
\times 9.81) \approx 10.3\,\text{m}$. Mercury's $76\,\text{cm}$ tube
is portable; a water barometer needs a two-storey instrument.
**3.** Flotation: displaced weight equals total weight, so
$\rho_\text{body} = 0.70\,\rho_\text{water} = 700\,\text{kg/m}^3$;
the general rule is $f_\text{sub} = \rho_\text{body}/\rho_\text{fluid}$.
**4.** Unchanged: buoyancy depends on $\rho_f g V$ at any depth, and
the pressure increases on top and bottom equally; only compressibility
of the body (changing $V$) would alter it. **5.** The vacuum does
nothing; the fan lowers pressure on the clean side, and atmospheric
pressure pushes air (and dust) toward the lower pressure. Every
"suction" device is a pressure-gradient device. **6.** Force ratio =
area ratio $= (20/2)^2 = 100$: $100\,\text{N}$ in, $10\,\text{kN}$
out; the input piston travels $100\,\text{cm}$ for every $1\,\text{cm}$
of lift, since the displaced volumes match. **7.** $\Delta p =
\rho_\text{Hg} g \Delta h = 13534 \times 9.81 \times 0.08 \approx
10.6\,\text{kPa}$, about $10\%$ of one atmosphere, the atmosphere's
thinning made visible at human scale. **8.** A fluid parcel in
equilibrium has $dp/dy = -\rho g$ *and* the gas law $\rho = pM/RT$,
so $dp/p = -M g\,dy/RT$: an exponential with scale height $RT/Mg
\approx 8.4\,\text{km}$. The linear fall is what an *incompressible*
ocean does; air's compressibility bends the profile into $p \propto
e^{-y/H}$.

</div>
</details>

:::

## Worked Example: The Ship That Should Sink

**Problem.** A steel ship's hull displaces $80{,}000\,\text{m}^3$ of
seawater ($\rho = 1025\,\text{kg/m}^3$) and carries $60{,}000\,\text{t}$
of cargo. Compute the maximum cargo before the hull sits at its
designed displacement, and decide what the hull's steel weighs if the
displacement is fully used.

**Solution.** Displaced water's mass:

$$
m_\text{displaced} = \rho V = 1025 \times 80{,}000 = 8.2\times10^7\,
\text{kg} = 82{,}000\,\text{t}
$$

Flotation balances the displaced weight against everything aboard, so
the hull, fuel, and structure together may weigh up to
$82{,}000 - 60{,}000 = 22{,}000\,\text{t}$. The steel that "should
sink" floats because it is shaped into a shell enclosing mostly air:
the *average* density of ship plus enclosed volume is what the water
compares, not the density of steel. Load beyond the balance and the
waterline rises, the displaced volume can grow no more (it is already
at the deck), and the ship settles: the difference between floating
and sinking is a bookkeeping line, displacement tonnage, that the
whole shipping industry quotes. $\blacksquare$

## Common Pitfalls

- **"Vacuum sucks."** Nothing pulls: every suction device, straw,
  vacuum cleaner, or syringe is a pressure difference with the
  atmosphere as the muscle.
- **Making buoyancy depend on the body's weight.** The force is
  $\rho_f g V$, set by displaced fluid alone; the body's weight only
  decides *whether* it floats, via the comparison.
- **Expecting shape to matter for hydrostatic pressure.** Depth is the
  only variable in $p = \rho g h$, the paradox that burst Pascal's
  barrel.
- **Ignoring the atmosphere's compressibility.** The ocean's pressure
  grows linearly; the air's falls exponentially, and treating the sky
  like a liquid gives wrong altitude pressures.

## Cross-References

- **[E7: Fluids in Motion](/course/e7-fluids-in-motion/)**: what
  Bernoulli adds when the fluid moves.
- **[D1: Apple and Moon](/course/d1-apple-and-moon/)**: the gravity
  that makes pressure grow with depth.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the energy
  accounting behind hydraulic force multiplication.
- **[Stage F: Heat](/hub/)**: where the gas law behind the atmosphere's
  exponential profile is derived.
