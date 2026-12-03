---
title: "G1: Charge: the Experimentally Invented Quantity"
description: "From Thales' amber to Franklin's one-fluid convention that guessed wrong and still works: the two kinds of charge, quantization and Millikan's oil drops, induction versus conduction, and the polarized balloon."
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
    {"name": "G1: Charge", "url": "https://physics.wyattau.com/course/g1-charge/"}
  ]
}
</script>

**Recall prompts.** Before reading: how many kinds of electric charge
exist, and what do opposite charges do? Is charge created or moved?
Why does a rubbed balloon stick to a wall it never rubbed? Failure to
answer is the signal to read closely.

**The Defect.** Charge is taught as a property with two labels, and
three physics facts go missing. Charge is *quantized*: it comes in
units of $e$, and Millikan's oil drops measured that unit directly,
one of the few constants a table can demonstrate. Charge is *never
created or destroyed in ordinary processes*: rubbing transfers
electrons, it does not make charge, so "static electricity" is a
misnomer for charge separated and held apart. And most of static
electricity's visible drama, the balloon on the wall, the charged comb
bending a water stream, happens through *polarization*: neutral
objects responding to charge by rearranging their own, with no
transfer at all.

**The One-Line Reveal.** Charge is a conserved, quantized bookkeeping
quantity with two signs; rubbing separates the signs between surfaces
without creating either, and neutral matter responds to nearby charge
by polarizing, which is why attraction needs no contact.

**History.** Thales of Miletus noted amber's attraction of chaff
around 600 BC (the Greek for amber, *elektron*, is the quantity's
name). William Gilbert's *De Magnete* (1600) distinguished the
amber effect from magnetism and coined "electric"; Charles du Fay
reported two kinds of electricity in 1733 (his "vitreous" and
"resinous" fluids, from glass and amber rubbing). Benjamin Franklin
simplified the story in the 1740s to a single fluid with an excess
being "positive" and a deficit "negative," ran his famous kite in a
thunderstorm in 1752, and fixed the sign convention that still rules
circuits. The convention guessed wrong about which charges move:
Franklin's positive fluid corresponds to the heavy, immobile atomic
nuclei, and the mobile particles are the negative electrons, so every
circuit diagram carries an arrow that points the wrong way physically
while remaining algebraically correct. Robert Millikan's oil-drop
experiment (1909) measured $e$ directly by balancing charged drops
against gravity, and the debate over whether he published every drop
is a live case study in data selection.

## 1. The Two Signs and Their Rules

Rub two surfaces and the surfaces acquire equal and opposite charge:
glass loses electrons to silk (glass goes positive), rubber gains
them from wool (rubber goes negative). Like charges repel, opposites
attract, with forces that G2 will quantify, and the rules obey
conservation: the pair's total is zero before and after. The
triad-electroscope experiment displays it: charge a rod, touch an
electroscope, charge spreads through the leaves, and they separate by
repulsion; bring a hand near (grounded, neutral) and the leaves fall
as the hand polarizes and drains them. Charge always sits on
conductors' surfaces and moves freely through them; insulators hold
it in place, which is why a rubbed plastic comb stays charged for
hours and a charged metal sphere leaks to the touching hand instantly.

## 2. Induction, Conduction, and Polarization

Charge a neutral conductor by *conduction*: touch it, and charge
spreads between them. Charge it by *induction*: bring a charged rod
near, the conductor's charges flee or gather (whatever repels them),
touch the far side to ground, remove the ground and then the rod, and
the conductor holds charge opposite to the rod's, without the two
ever touching. Polarization is induction's cousin in neutral
insulators: the charged comb bends the water stream because water is
a polar molecule that rotates to face the charge, and the balloon
sticks to the wall because its charge shifts the wall's electrons
slightly, leaving closer opposite charges and farther like charges;
the closeness wins, and the net force attracts. No charge moved
between balloon and wall. Polarization explains nearly every
"static cling" phenomenon a student meets, and it needs no fluid
model at all.

**Ponder (attempt Franklin's model).** Franklin's one-fluid model
claims bodies become charged by gaining or losing fluid. Attempt to
reconstruct the model's successes, then the finding that contradicted
it (electrons are the movers, and they are negative), and decide why
physics kept the convention instead of fixing it.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The model's successes: charge conservation (the fluid's total is
fixed), the two signs, attraction of unlike charges (one gains what the
other loses), and conduction as fluid flow. The contradiction: by
Thomson's 1897 electron and Millikan's 1909 measurement, the mobile
carrier is negative and the "excess fluid" picture points positive.
Physics kept the convention because every equation is symmetric in
the sign labels: flipping them changes no prediction, only the
story. Generations of students then learn "current flows positive to
negative" while electrons drift the other way, the permanent
monument to a convention outrunning the mechanism that named it.

</div>
</details>

**Ponder (attempt the balloon).** A balloon rubbed on hair sticks to
a wall for minutes. Attempt the full mechanism: what did the rubbing
do, what does the wall do in response, why is the force attractive
rather than zero, and what eventually lets the balloon fall?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Rubbing transferred electrons to the balloon (rubber is an insulator
and holds them). The wall's electrons are repelled slightly,
exposing positive lattice charge nearer the balloon: a polarized
layer. The attraction to the near positive layer beats the repulsion
from the far negative one because Coulomb's force dies with distance,
so the net force is attractive. The balloon falls when the held
charge leaks through the humid air or slowly redistributes along the
rubber's surface: humidity, not gravity, is the enemy, which is why
static demonstrations fail on muggy days and why textbooks' dry
winter physics is real physics.

</div>
</details>

:::note[Quick check]

1. (E) State the three properties of electric charge that this chapter
   establishes, and give the experiment behind one of them.
2. (E) A glass rod is rubbed with silk and acquires $+2.5\,\text{nC}$.
   Compute the number of electrons transferred and their direction.
3. (M) Explain the difference between charging by conduction, charging
   by induction, and polarization, with one demonstration each.
4. (M) A charged comb attracts neutral paper bits. State the mechanism,
   and decide whether the paper could be repelled by the same comb
   at any distance.
5. (M) Trap: "static electricity means charge that does not move, so
   conductors cannot hold static charge." Decide the two errors.
6. (M) Millikan balances a drop of mass $8.0\times10^{-15}\,\text{kg}$
   against a field of $4.9\times10^4\,\text{V/m}$. Compute the
   charge, and its value in units of $e$.
7. (H) Decide why humidity ruins static demonstrations, and what it does
   to the held charge.
8. (H) Synthesise with A2 and F2: charge is quantized in units whose size
   Millikan measured; state why the quantization was invisible in
   Franklin's era, and what the gas law's mole arithmetic has to do
   with the same counting logic.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter's content for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Two signs (du Fay), conservation (every transfer leaves the
total fixed), quantization in units of $e$ (Millikan's balanced
drops). The tempting shortcut is treating charge as a continuous fluid in small systems; the error is that quantisation sets the electron as the unit, and macroscopic smoothness is a statistical statement, not a fact about individuals. **2.** $N = q/e = 2.5\times10^{-9}/1.602\times10^{-19}
\approx 1.6\times10^{10}$ electrons left the glass for the silk:
sixteen billion, a number that makes "charge" a counting quantity
like F2's moles. **3.** Conduction: touch transfers charge (rod
touches sphere, both share). Induction: near a rod, ground the far
side, disconnect, remove rod: opposite charge without contact.
Polarization: neutral water stream bends near a charged comb, no
charge transferred at all. **4.** Polarization: the paper's charges
shift, the near side faces the comb with opposite sign, and
attraction wins by proximity. Repulsion needs *like* charge on the
paper, which polarization cannot supply: a neutral bit is attracted
at any distance, weakly. **5.** Error one: "static" describes the
*separation*, not the charge's motionlessness; charge on an
insulator can creep. Error two: conductors hold static charge readily
in isolation (a charged sphere on an insulating stand keeps it
indefinitely); what conductors cannot do is hold it while touching a
path to ground, which is a different condition. **6.** $q = mg/E =
8.0\times10^{-15} \times 9.81/4.9\times10^4 = 1.60\times10^{-19}\,
\text{C} = 1.00\,e$: a single electron's charge balanced against
gravity, the experiment's entire point. **7.** Water molecules cling
to the charged surface and provide conduction paths; the held charge
leaks in seconds rather than hours. Dry air is a good insulator,
humid air a poor one, which is why demonstrations and dry climates
agree. **8.** Quantization was invisible because $e \approx
1.6\times10^{-19}\,\text{C}$ makes any laboratory-scale charge
involve $10^{10}$ units at least: the granularity is real and
unseeable, exactly the situation F2's moles solved for atoms, and
the same logic (count units, not bulk) is what A2's dimensional
discipline and Millikan's balance both applied.

</div>
</details>

:::

## Worked Example: Millikan's Balance

**Problem.** An oil drop of radius $1.25\,\mu\text{m}$ (density
$900\,\text{kg/m}^3$) hangs motionless between horizontal plates
$5.0\,\text{mm}$ apart held at $250\,\text{V}$. Compute the field, the
drop's charge, and its electron count, and state what Millikan
concluded from watching many drops.

**Solution.** The field between parallel plates is $E = V/d$:

$$
E = \frac{250}{5.0\times10^{-3}} = 5.0\times10^4\,\text{V/m}
$$

The drop's mass is $\rho\tfrac{4}{3}\pi r^3 = 900 \times 8.18\times
10^{-18} \approx 7.4\times10^{-15}\,\text{kg}$. Balance:

$$
qE = mg \;\Rightarrow\; q = \frac{7.4\times10^{-15} \times 9.81}
{5.0\times10^4} \approx 1.45\times10^{-18}\,\text{C}
$$

which is $1.45\times10^{-18}/1.602\times10^{-19} \approx 9.0$
electron charges: a nine-fold charged drop, held still by an electric
field it cannot feel as weight but obeys as force. Watching hundreds
of drops, Millikan found every $q$ an integer multiple of one small
value: charge is atomic, not continuous, and the counting unit
$e = 1.602\times10^{-19}\,\text{C}$ entered physics from a pipette
and two plates. $\blacksquare$

## Common Pitfalls

- **"Charge is created" by rubbing.** Rubbing separates; the total of
  the pair is zero before and after, and the transferred electrons
  are counted, not minted.
- **Explaining all attraction by "opposites attract."** A neutral
  object has no net charge to attract with; polarization supplies
  the attraction, and the mechanism matters for predicting what
  repels and what does not.
- **Forgetting that electrons are the movers.** Franklin's arrows in
  circuit diagrams point against the electron drift; the algebra
  survives, the story does not.
- **Trusting dry-day static in humid conditions.** Surface water is a
  conduction path; the held charge leaks, and no trick restores it
  while the air is wet.

## Cross-References

- **[G2: Coulomb's Law](/course/g2-coulombs-law/)**: the force law
  behind every attraction this chapter displayed.
- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**:
  the counting logic charge quantization shares with moles.
- **[F2: The Ideal Gas](/course/f2-the-ideal-gas/)**: the same
  granularity, hidden by the numbers, that moles made manageable.
- **[G4: Potential](/course/g4-potential-and-energy/)**: the energy
  bookkeeping for charges that this chapter's fields will carry.
