---
title: "F1: Temperature, Heat, and the Zeroth Law"
description: "Why a thermometer can be trusted: the zeroth law that had to be named two centuries late, Fahrenheit's 1724 scale and Celsius's inverted original, heat versus temperature, and the mixing arithmetic that prices every energy transfer."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-f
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
    {"name": "Stage F", "url": "https://physics.wyattau.com/course/"},
    {"name": "F1: Temperature and Heat", "url": "https://physics.wyattau.com/course/f1-temperature-and-heat/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is the difference between heat
and temperature? Why can a thermometer measure anything at all? What
does "thermal equilibrium" mean precisely? Failure to answer is the
signal to read closely.

**The Defect.** Temperature and heat are used interchangeably in daily
speech, and the confusion leaks into physics: students say a sparkler
is "hotter" than a bathtub, heat flows "because hot things contain more
heat," and a thermometer is trusted without asking what entitles it.
The deeper defect is historical: thermodynamics presupposed thermal
equilibrium for two centuries before anyone stated the rule that makes
thermometers valid, and it had to be added as the *zeroth* law in 1939,
renumbering the field because the first law was taken.

**The One-Line Reveal.** Temperature is the condition that stops
changing when bodies exchange energy; two bodies each in equilibrium
with a third are in equilibrium with each other, and that transitivity
is the whole licence for a thermometer; heat is energy in transit,
measured in joules, not a substance a body contains.

**History.** Galileo's thermoscope (around 1592) showed expansion but
had no scale; Santorio applied a scale to it for medicine. Daniel
Gabriel Fahrenheit's mercury thermometer and scale arrived in 1724,
with $0$ at an ice-salt brine and human body temperature at $96$ (a
number he later trimmed toward $98.6$ by recalibration). Anders
Celsius proposed his centigrade scale in 1742 *inverted*: $0$ at
boiling water, $100$ at freezing; the flip to the modern direction is
credited to colleagues after his death. William Thomson's absolute
scale (1848) came from Carnot's engine theory, fixing the zero where
molecular motion bottoms out, $-273.15^\circ\text{C}$. The zeroth law
was stated by Ralph Fowler and Edward Guggenheim in 1939, because
textbooks that built everything on "bodies in equilibrium have the same
temperature" suddenly noticed the statement had never been legislated:
a law born of accounting tidiness, two hundred years late.

## 1. Temperature: the Equilibrium Condition

When a hot body touches a cold one, energy flows until further
exchange changes nothing: that final state is **thermal equilibrium**,
and the observable that is equal in it is temperature. The
**zeroth law** states its transitivity: if body A is in equilibrium
with body C (a thermometer) and body B is too, then A and B are in
equilibrium with each other. That sentence is the thermometer's
entitlement: a device that reaches equilibrium quickly and reports a
number that orders bodies consistently can rank the world. Without
the zeroth law, a thermometer's reading would be a statement about
the thermometer.

## 2. Heat: Energy in Transit

Heat is not what a body contains; it is energy flowing because of a
temperature difference, measured in joules. The energy a body stores
at temperature $T$ is internal energy, and the amount needed to raise
its temperature is set by its heat capacity:

$$
Q = mc\,\Delta T
$$

with $c$ the specific heat (water's $4186\,\text{J/(kg}\,\text{K)}$ is
the largest common value, which is why coastal climates are mild and
why a kettle takes minutes while a pan of oil takes seconds). Heat
moves by conduction (contact), convection (bulk flow), and radiation
(all bodies, always, at a rate $\propto T^4$ that Stage G's light
will derive); mixing is the simplest lab, and the mixing rule is
energy bookkeeping:

$$
m_1 c_1 (T_1 - T_f) = m_2 c_2 (T_f - T_2)
$$

The sparkler paradox resolves: a spark at $1500^\circ\text{C}$ carries
almost no energy (its mass is tiny), while a bathtub at $40^\circ$
carries a swimming pool's worth, so the spark stings and the bath
scalds. Temperature measures the *intensity* of thermal energy, not
its *quantity*.

**Ponder (attempt the scale).** Attempt to reconstruct Celsius's 1742
scale with $0$ at boiling and $100$ at freezing, and decide what a
weather report would sound like in it. Then attempt to decide why the
flip happened and which convention is the arbitrary one.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In Celsius's original direction, a cold winter's day reads $-80$ and a
summer afternoon $-25$: the numbers grow as the world cools, which
readers found intolerable. The flip makes numbers grow with warmth,
matching most physical properties (expansion, reaction rates,
radiation). Neither direction is more fundamental: the choice of
which fixed point is zero is pure convention, and the *absolute*
scale is the one physics actually prefers, whose zero is the
temperature at which classical molecular motion runs out, $-273.15$
on the flipped scale. The moral: scales are conventions until an
anchor (absolute zero) fixes them physically.

</div>
</details>

**Ponder (attempt the licence).** Attempt to run a physics course
without the zeroth law: write the first law's energy balance for two
bodies, and try to justify the claim that your thermometer's reading
applies to the sample. Decide exactly what sentence you need and why
it earned its number.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The first law balances energies between two bodies; nothing in it
says the thermometer's state after touching a sample tells you
anything about the sample's future interactions with *other* bodies.
You need transitivity: thermometer-in-equilibrium-with-sample, and
thermometer-in-equilibrium-with-reference, implies
sample-in-equilibrium-with-reference. That is not the first law,
not the second, and not derivable from either, which is why Fowler
and Guggenheim legislated it as law zero: the precondition the other
laws silently used.

</div>
</details>

:::note[Quick check]

1. (E) Convert $25^\circ\text{C}$ to Fahrenheit and to kelvin.
2. (E) A $250\,\text{g}$ aluminium block ($c = 900\,\text{J/(kg}\,
   \text{K)}$) absorbs $20\,\text{kJ}$. Compute its temperature rise.
3. (M) $200\,\text{g}$ of water at $80^\circ\text{C}$ mixes with $300\,
   \text{g}$ at $20^\circ\text{C}$. Compute the final temperature.
4. (M) State why the same "hot" applies to a $1500^\circ\text{C}$ spark
   and a $40^\circ\text{C}$ bath with different consequences.
5. (M) Trap: "heat flows from hot to cold because cold bodies have a
   shortage of heat-fluid." Decide the era of that sentence, the
   theory it belonged to, and the observation that killed it.
6. (M) A copper rod ($k = 400\,\text{W/(m}\,\text{K)}$, $L = 0.5\,\text{m}$,
   $A = 1\times10^{-4}\,\text{m}^2$) spans $100^\circ\text{C}$ to
   $20^\circ\text{C}$. Compute the conducted power.
7. (H) Decide what the Puy-de-Dôme result (F1's D-stage cousin, the 1648
   barometer ascent) and Fowler's zeroth law have in common as
   scientific moves.
8. (H) Synthesise with E2 and Stage A: a thermometer is a low-Q or high-Q
   device? Decide which serves measurement, and connect to A3's
   uncertainty discipline for reading it.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $77^\circ\text{F}$ ($25 \times 9/5 + 32$) and
$298.15\,\text{K}$. The tempting shortcut is equating temperature with heat; the error is that heat is energy in transit driven by temperature difference, and an object at higher temperature need not hold more thermal energy. **2.** $\Delta T = Q/(mc) = 20000/(0.25 \times
900) \approx 89\,\text{K}$: aluminium heats fast for its price,
which is why pans use it as a core under a stainless skin.
**3.** $T_f = (200 \times 80 + 300 \times 20)/500 = 44^\circ\text{C}$,
the mass-weighted average, since both share $c$.
**4.** Temperature is energy per degree per kilogram (intensity);
the bath's total energy is mass times that intensity, and mass wins:
the spark has intensity without quantity. **5.** The caloric theory
(eighteenth century), heat as a self-repellent conserved fluid whose
flow needed no temperature difference to be explained. Count Rumford's
1798 cannon-boring observations (heat generated indefinitely by
friction) and Joule's paddle wheel killed it: heat is work's cousin,
not a substance. **6.** $P = kA\Delta T/L = 400 \times 10^{-4} \times
80/0.5 = 6.4\,\text{W}$: quiet, steady, and the reason copper
cold-fingers feel colder than wood at the same room temperature.
**7.** Both are corrections to an unexamined presupposition: Pascal's
team showed the barometer column tracks the atmosphere rather than
vacuum's appetites; Fowler and Guggenheim showed the thermometer
tracks equilibrium rather than its own whims. Science advances by
auditing the sentences nobody wrote down. **8.** A good thermometer
is low-Q in E2's sense: it damps quickly, settles fast, and reads
the bath without ringing its own history; and A3's discipline
applies because the reading has an uncertainty set by its own heat
capacity's disturbance of the sample, the reason small thermometers
are better thermometers.

</div>
</details>

:::

## Worked Example: The Calorimeter Mix

**Problem.** A $150\,\text{g}$ copper block ($c_\text{Cu} = 385\,
\text{J/(kg}\,\text{K)}$) at $200^\circ\text{C}$ is dropped into
$400\,\text{g}$ of water at $15^\circ\text{C}$ in an ideal
calorimeter. Compute the final temperature and the entropy-style
verdict on which body gained what.

**Solution.** Energy balance, copper's loss equals water's gain:

$$
m_\text{Cu}c_\text{Cu}(200 - T_f) = m_w c_w(T_f - 15)
$$

$$
0.150 \times 385(200 - T_f) = 0.400 \times 4186(T_f - 15)
$$

$$
57.75(200 - T_f) = 1674(T_f - 15) \;\Rightarrow\;
11550 - 57.75T_f = 1674T_f - 25110
$$

$$
T_f = \frac{36660}{1731.75} \approx 21.2^\circ\text{C}
$$

The copper fell $179^\circ$ and the water rose $6.2^\circ$: the
water's larger heat capacity ($400 \times 4186$ against $150 \times
385$) means it dominates the compromise, absorbing energy with only a
small temperature climb. That asymmetry, $c_w/c_\text{Cu} \approx 11$,
is why water is the working fluid of engines, reactors, and radiators,
and why a hot copper ingot quenches with barely a ripple: the ledger
is energy, but the temperature's split is set by heat capacity.
$\blacksquare$

## Common Pitfalls

- **Equating heat with temperature.** Heat is joules in transit;
  temperature is the intensity that drives the transit, and the two
  separate whenever mass or heat capacity differs.
- **Reading a thermometer without its licence.** The zeroth law is
  what makes the reading transferable; a device that disturbs the
  sample (large thermal mass) reports itself, not the sample.
- **Forgetting absolute zero's meaning.** Kelvin's zero is not cold
  weather in fancy units; it is where classical thermal motion runs
  out, and Stage M will show why quantum motion keeps a floor there
  regardless.
- **Mixing caloric-era language into modern accounts.** "Heat content,"
  "cold flows in," and "using up heat" all smuggle back the conserved
  fluid that Rumford and Joule evicted.

## Cross-References

- **[A3: Uncertainty](/course/a3-uncertainty/)**: the measurement
  discipline a thermometer's reading obeys.
- **[F2: The Ideal Gas](/course/f2-the-ideal-gas/)**: the model that
  turns temperature into molecular speed.
- **[F4: The First Law](/course/f4-the-first-law/)**: heat's role in
  the energy ledger that conservation rewrites.
- **[F6: Heat Engines](/course/f6-heat-engines/)**: the temperature
  difference as the resource engines spend.
