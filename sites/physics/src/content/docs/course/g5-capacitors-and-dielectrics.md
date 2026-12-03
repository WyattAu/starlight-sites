---
title: "G5: Capacitors and Dielectrics"
description: "The Leyden jar's terrible experiment tamed into a component: capacitance as geometry, the energy stored in the field itself, Faraday's dielectrics raising the constant, and the camera flash, DRAM bit, and touchscreen that live on C = Q/V."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-g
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
    {"name": "Stage G", "url": "https://physics.wyattau.com/course/"},
    {"name": "G5: Capacitors", "url": "https://physics.wyattau.com/course/g5-capacitors-and-dielectrics/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does a capacitor store,
charge or energy or both? Does inserting an insulator between the
plates strengthen or weaken the field? Where does the stored energy
*live*? Failure to answer is the signal to read closely.

**The Defect.** Capacitance is taught as $C = Q/V$ with the plate
formula attached, and three ideas are skipped. The $Q/V$ ratio is a
*geometric* property: doubling the charge doubles the voltage and
leaves $C$ alone, so capacitance says nothing about how full the
component is, only how big its vessel is. The energy is stored in the
**field**, not in a pile of charge: the density $\tfrac{1}{2}
\varepsilon_0 E^2$ localises the energy in the space between plates,
the statement Maxwell's field energy density generalises to all of
electromagnetism. And dielectrics weaken the field *inside* while
raising capacitance, the two facts students most often get backward.

**The One-Line Reveal.** A capacitor is a geometry, $C = \varepsilon_0
A/d$ for parallel plates; it stores energy in the field between its
plates with density $\tfrac{1}{2}\varepsilon_0 E^2$, and an inserted
dielectric polarizes, cancels part of the field, and raises $C$ by
the factor $\kappa$: more capacity for the same voltage.

**History.** In January 1746, Pieter van Musschenbroek of Leyden
wrote Europe's most famous shock letter: holding a water-filled jar
charged by a friction machine, he took the discharge through his own
arms and reported that it "knocked the knife from my hand" and made
his whole body convulse, "a new but terrible experiment." Ewald Georg
von Kleist had found the effect a year earlier, and the Leyden jar
became electricity's first capacitor and favourite parlour
demonstration, discharging through chained officers for Louis XV's
court. Benjamin Franklin named the device's parts and improved the
plates; Michael Faraday's 1837 experiments with insulators between
plates established that different materials change the capacitance
by different factors, coined *dielectric*, and gave his name to the
constant that scales it. Maxwell's field theory later located the
stored energy in the dielectric's strained field, not in the plates'
surfaces, which is the modern answer to where the joules live.

## 1. Capacitance: Geometry, Not Amount

Any pair of conductors holds charge with a voltage, and their ratio
is the capacitance:

$$
C = \frac{Q}{V}
$$

measured in farads ($1\,\text{F} = 1\,\text{C/V}$). For parallel
plates of area $A$ separated by $d$, G3's sheet field gives $V = Ed
= \sigma d/\varepsilon_0$, so

$$
C = \frac{\varepsilon_0 A}{d}
$$

pure geometry: bigger plates, thinner gaps, more capacitance. Real
values are small (a square centimetre at a millimetre is about
$0.9\,\text{pF}$), which is why practical capacitors roll meters of
foil into tiny cans, use high-$\kappa$ dielectrics, and etch
nanometre gaps.

## 2. Energy, and Where It Lives

Charging a capacitor through a potential difference takes work,
integrated as the voltage climbs:

$$
U = \tfrac{1}{2}CV^2 = \tfrac{1}{2}QV = \tfrac{1}{2}\frac{Q^2}{C}
$$

The three forms agree, and substituting the plate geometry shows the
energy sitting in the field:

$$
U = \tfrac{1}{2}\varepsilon_0 E^2 \times (Ad)
$$

energy density $u = \tfrac{1}{2}\varepsilon_0 E^2$: the joules live
in the vacuum between the plates, not on the metal. This is the
first appearance of field energy, and Stage H's electromagnetic
waves carry exactly this density through empty space at light speed.

## 3. Dielectrics: Polarization Raises the Capacity

Insert an insulator between the plates and its molecules polarize
(G1's mechanism at scale): induced surface charge partially cancels
the field inside,

$$
E_\text{dielectric} = \frac{E_0}{\kappa}, \qquad C' = \kappa C
$$

with $\kappa$ the dielectric constant (vacuum $1$, paper about $3$,
water about $80$, ceramic titanates into the thousands). At fixed
voltage the charge stored rises by $\kappa$; at fixed charge the
voltage drops by $\kappa$. The same physics raises every real
capacitor above its vacuum value and sets the breakdown limit: too
much field and the dielectric conducts, which is why capacitor
voltage ratings are stamped on the can.

**Ponder (attempt the jar).** Musschenbroek had charged wires before,
without terror. Attempt to explain what the jar added: why does
charge spread across glass-water surfaces hold a jolt that a bare
wire leaks instantly, and what design lesson did the jar hand to
every capacitor since?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The jar was two conductors (water inside, hand outside) separated by
an insulator (the glass): charge on one conductor attracts opposite
charge on the other, and the dielectric holds them apart at
nanometre-scale effort, storing the separation. A bare wire has no
second conductor to face, no capacitance worth the name, and leaks
or sparks away. The design lesson is the geometry lesson: separate
conductors closely by an insulator and the capacity climbs as the
gap shrinks, the formula this chapter's plates obey and every
ceramic chip implements.

</div>
</details>

**Ponder (attempt the violence).** A $200\,\mu\text{F}$ flash
capacitor at $300\,\text{V}$ stores about $9\,\text{J}$, and its
discharge can weld a screwdriver tip. Attempt the comparison with a
$9\,\text{V}$ battery delivering the same energy over its shelf
life, and decide what makes the capacitor's delivery violent and
the battery's tame.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Same energy, different rate. The capacitor's discharge is limited
only by the circuit's resistance (milliohms in a short), so
$9\,\text{J}$ can leave in microseconds at megawatt peak power; the
battery's chemistry limits current, stretching the same energy over
hours. Energy density matters less than *power density*: the
capacitor is a sprinter, the battery a marathoner, and applications
(cameras, defibrillators, fusion triggers) choose by the shape of
the delivery curve, not the joule count.

</div>
</details>

:::note[Quick check]

1. (E) A parallel-plate capacitor has $A = 25\,\text{cm}^2$, $d =
   0.50\,\text{mm}$, vacuum gap. Compute $C$, and the charge at
   $100\,\text{V}$.
2. (E) Compute the stored energy for the same capacitor at $100\,\text{V}$,
   and the field energy density between the plates.
3. (M) A dielectric with $\kappa = 5$ fills the gap at fixed $100\,\text{V}$.
   Compute the new charge, field inside, and stored energy.
4. (M) Derive $C = \varepsilon_0 A/d$ from G3's sheet field, and state
   which two geometry changes raise $C$ and why engineers rarely
   use the second.
5. (M) Trap: "capacitance measures how much charge a capacitor holds."
   Decide the error and what $C$ actually measures.
6. (M) Three capacitors $C_1 = 2\,\mu\text{F}$, $C_2 = 3\,\mu\text{F}$,
   $C_3 = 6\,\mu\text{F}$: compute the equivalent capacitance in
   parallel and in series, and state the rule each obeys.
7. (H) A DRAM cell stores a bit on a $25\,\text{fF}$ capacitor charged
   to $0.4\,\text{V}$. Compute the stored charge and the electron
   count, and why the bit still needs refreshing.
8. (H) Synthesise with G1 and F3: state what a dielectric's polarization
   shares with G1's comb-and-water mechanism, and what makes the
   capacitor's stored energy a *field* quantity like F3's
   distributed molecular energy rather than a surface pile.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $C = 8.85\times10^{-12} \times 2.5\times10^{-3}/5\times
10^{-4} \approx 4.4\times10^{-11}\,\text{F} = 44\,\text{pF}$;
charge $Q = CV = 4.4\,\text{nC}$. The tempting shortcut is reading capacitance as a property of the geometry alone; the error is that inserted dielectrics change C, and whether Q or V is held fixed decides which quantity survives the insertion. **2.** $U = \tfrac{1}{2}CV^2 =
\tfrac{1}{2}(4.4\times10^{-11})(10^4) \approx 2.2\times10^{-7}\,
\text{J}$; density $u = U/(Ad) = 2.2\times10^{-7}/(1.25\times
10^{-6}) \approx 0.18\,\text{J/m}^3$, which equals
$\tfrac{1}{2}\varepsilon_0 E^2$ with $E = 2\times10^5\,\text{V/m}$.
**3.** $\kappa = 5$: charge rises to $22\,\text{nC}$, the field
inside drops to $4\times10^4\,\text{V/m}$ (polarization cancels four
fifths), and the energy rises to $1.1\,\mu\text{J}$: more stored at
the same voltage, a weaker field to hold it. **4.** $V = Ed$ with
$E = \sigma/\varepsilon_0 = Q/\varepsilon_0 A$ gives $C = Q/V =
\varepsilon_0 A/d$; wider area and thinner gap both raise $C$, but
thin gaps fail at lower voltage (breakdown field is fixed), so real
devices trade gap thickness against the rating stamp. **5.** $C$
measures capacity per volt, a geometric property; the charge held is
$Q = CV$, which depends on the voltage as well. A "bigger capacitor"
means a bigger ratio, not a fuller one. **6.** Parallel: sum,
$11\,\mu\text{F}$ (same $V$, charges add). Series: reciprocal sum,
$1/C = 1/2 + 1/3 + 1/6 = 1$, so $C = 1\,\mu\text{F}$ (same $Q$,
voltages add): the mirror image of resistor arithmetic.
**7.** $Q = CV = 25\times10^{-15} \times 0.4 = 1.0\times10^{-14}\,
\text{C}$, about $6\times10^4$ electrons; leakage through the
dielectric drains them in milliseconds, so the bit is rewritten
thousands of times a second: dynamic memory is a capacitor's
imperfection industrialised. **8.** Both mechanisms are induced
dipoles aligning against a field: G1's stream bends because water
polarizes, and the dielectric's surface charge exists for the same
reason. The energy is a field quantity because it is stored in the
space between conductors, distributed as $\tfrac{1}{2}\varepsilon_0
E^2$, exactly as F3's thermal energy is distributed over molecules
rather than pooled at a wall: energy lives in the medium, and the
medium is the field.

</div>
</details>

:::

## Worked Example: The Camera Flash

**Problem.** A camera flash charges a $200\,\mu\text{F}$ capacitor to
$300\,\text{V}$ and dumps it through a xenon tube in $1\,\text{ms}$.
Compute the stored energy, the peak power, and the peak current if
the discharge averages $25\,\text{A}$. Decide why the photographer's
battery alone could not do this.

**Solution.** Stored energy:

$$
U = \tfrac{1}{2}CV^2 = \tfrac{1}{2}(2.00\times10^{-4})(300)^2
= 9.0\,\text{J}
$$

Delivered in $1\,\text{ms}$, the average power is

$$
P = \frac{9.0}{1.0\times10^{-3}} = 9.0\,\text{kW}
$$

with peak currents of tens of amperes through the tube. The
battery's cells cannot source $9\,\text{kW}$ (their chemistry and
internal resistance cap current well below that), so the circuit
charges the capacitor slowly over seconds (a few watts from the
battery) and spends the energy violently in a millisecond: the flash
is a power amplifier built from the capacitor's sprint. Every strobe,
defibrillator, and fusion-laser bank runs the same trick, and the
voltage rating stamped on the can is the dielectric's plea not to be
the failure point. $\blacksquare$

## Common Pitfalls

- **Reading $C$ as a measure of charge held.** It is charge per
  volt, set by geometry and dielectric; the charge held also needs
  the voltage.
- **Assuming dielectrics strengthen fields.** Polarization opposes
  the applied field: $E$ drops by $\kappa$, the voltage at fixed
  charge drops, and the capacitance rises.
- **Storing the energy "on the plates."** The joules sit in the
  field between the conductors, and the density formula is what
  Stage H's waves carry through vacuum.
- **Ignoring the breakdown rating.** Dielectrics conduct above a
  threshold field; exceeding the stamp destroys the component, and
  thin gaps are the first casualties.

## Cross-References

- **[G1: Charge](/course/g1-charge/)**: the polarization that makes
  dielectrics work.
- **[G3: Gauss's Law](/course/g3-gausss-law/)**: the sheet field the
  plate formula stands on.
- **[G4: Potential](/course/g4-potential-and-energy/)**: the energy
  bookkeeping this component implements.
- **[Stage H: Magnetism and Maxwell](/hub/)**: the displacement
  current and the wave that carries this energy density away.
