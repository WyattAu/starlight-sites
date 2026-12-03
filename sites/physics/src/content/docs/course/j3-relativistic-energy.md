---
title: "J3: Relativistic Energy: E Equals mc Squared"
description: "Einstein's three-page 1905 sequel: the rest energy hiding in every mass, the mass defects that power stars and reactors, the Sun's four million tonnes a second, and why chemistry's energies barely dent the scale."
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
    {"name": "J3: E = mc^2", "url": "https://physics.wyattau.com/course/j3-relativistic-energy/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does the c² in E = mc² do to
the scale of things? Where does the Sun's energy come from? Why
don't chemical reactions show measurable mass loss? Failure to
answer is the signal to read closely.

**The Defect.** E = mc² is quoted as a slogan, most often about bombs,
with the derivation skipped and the sign of its importance missed.
The physics: relativistic kinetic energy and momentum force a
redefinition in which every mass carries a rest energy $mc^2$, and
every energy release is a *decrease in total mass* somewhere, from
burning wood to burning hydrogen. The scale, one kilogram to nine
times ten petajoules, is why nuclei power stars and chemistry does
not: chemical energies shift masses by parts in ten billion, nuclear
shifts by parts per thousand.

**The One-Line Reveal.** Energy has mass and mass is energy: a body's
total energy is $\gamma mc^2$, its rest energy alone is $mc^2$, and
any process that releases energy leaves its products measurably
lighter by $E/c^2$, which is why the Sun converts four million
tonnes of itself into light every second.

**History.** Einstein published the equivalence in September 1905,
three months after the relativity paper, in a three-page note asking
whether a body's inertia depends on its energy content, and
deriving the answer from the transformation of light emission: no
$E = mc^2$ sentence appears in the paper; the conclusion is stated
as "the mass of a body is a measure of its energy content." The
experimental confirmation waited for nuclei: Cockcroft and Walton's
1932 lithium reaction checked the mass-energy balance across a
nuclear transmutation, and Arthur Eddington's 1920 address had
already guessed the stellar source: "a store of energy... at the
substance's disposal." Francis Aston's precise mass measurements
(1919, mass spectrograph) supplied the mass defects, and Hans
Bethe's 1939 proton-proton chain mapped the Sun's ledger. The
cultural history, the bomb and the "Einstein made the bomb"
mythology, belongs to Stage L; the physics here is a conservation
law's extra ledger line.

## 1. Relativistic Momentum and Energy

Conservation of momentum under Lorentz transformations forces

$$
\mathbf{p} = \gamma m \mathbf{v}
$$

and integrating the force yields the total energy

$$
E = \gamma mc^2 = mc^2 + K, \qquad K = (\gamma - 1)mc^2
$$

The $\gamma mc^2$ term is the total; at rest ($\gamma = 1$) a body
still carries $mc^2$, its **rest energy**: the mass *is* an energy
account with a colossal exchange rate. Two limits check the
structure: at low speed $K \to \tfrac{1}{2}mv^2$ (Newton restored),
and as $v \to c$, $\gamma \to \infty$ and the energy diverges,
which is why no massive body reaches light speed: it is not a
speed limit so much as an energy wall, and particle accelerators
spend gigaelectronvolts climbing a $\gamma$ that grows without
bound.

## 2. Mass Defect: the Ledger of Stars and Reactors

Weigh a helium-4 nucleus: two protons and two neutrons bound
together weigh *less* than the four free particles, by $0.7\%$.
That difference is the binding energy radiated when the nucleus
formed:

$$
\Delta m \,c^2 = E_\text{bind}, \qquad E = \Delta m\,c^2
$$

Iron sits at the binding-energy summit (Stage L's subject), so
fusion up to iron and fission down to it both release energy: the
Sun converts $4.3$ million tonnes of mass to radiation every second
($0.7\%$ of each fused helium's mass), and a fission reactor turns
about one gram of uranium's mass defect into a city's electricity
per gram consumed. Chemistry runs on the same ledger with a tiny
pen: burning releases electron-volts per molecule, shifting mass by
parts in ten billion, unweighable but nonzero.

**Ponder (attempt the derivation).** Attempt Einstein's 1905
argument: a body at rest emits two light pulses in opposite
directions (total energy $E$), so it stays at rest. Viewed from a
frame moving slowly toward it, momentum conservation with
transformed light energies forces the body's kinetic energy change
to imply a mass change $\Delta m = E/c^2$. Attempt the pieces, and
identify which postulate enters where.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

In the moving frame the two pulses' energies transform unequally
(the receding one redshifts, the approaching blueshifts), so their
total momentum is $Ev/c^2$ directed opposite the emission. The body
must recoil with momentum $-Ev/c^2$, and at low speed momentum is
$mv$, so during the emission its velocity changed by $E/(mc^2)$ per
unit... read as: the body's inertial mass *decreased* by $E/c^2$
when it lost energy $E$. The second postulate (light's invariant
speed, H4's $c$) enters through the light's transformation; the
first (frame equivalence) licenses viewing the rest emission from
the moving frame. Mass and energy are the same ledger's two
columns, and the column exchange rate is $c^2$.

</div>
</details>

**Ponder (attempt the chemistry gap).** Attempt to compute the mass
defect of burning a mole of methane ($890\,\text{kJ/mol}$), compare
with a nuclear defect, and decide why chemistry's masses need a
million-fold better balance than Aston's to see.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\Delta m = E/c^2 = 8.9\times10^5/(9\times10^{16}) \approx 10^{-11}$
kg per mole: one hundredth of a microgram's billionth, against the
mole's $16$ grams, a part in $10^{13}$. Nuclear defects are parts
per thousand: a million-fold larger, and visible on Aston's 1919
balance. The c² in the denominator is why chemistry never sees
relativity: every joule you have ever burned weighed $10^{-17}$
kilograms, real and unweighable, the same ledger at a resolution
the table can't reach.

</div>
</details>

:::note[Quick check]

1. (E) Compute the rest energy of one gram of matter, and its TNT
   equivalent ($4.2\,\text{GJ/t}$).
2. (E) Compute the kinetic energy of a proton at $\gamma = 2$, and its
   speed.
3. (M) State what happens to a body's acceleration as $v \to c$ under
   constant applied force, and why $c$ is an energy wall.
4. (M) Compute the mass defect of deuterium ($2.22\,\text{MeV}$ binding
   energy) in kilograms and in atomic mass units.
5. (M) Trap: "E = mc² means mass can be converted into energy, so mass
   is not conserved." Decide the modern reading and what actually
   is conserved.
6. (M) The Sun's luminosity is $3.8\times10^{26}\,\text{W}$. Compute its
   mass-conversion rate, and how many kilograms the Sun has spent
   in five billion years.
7. (H) Decide why fission of heavy nuclei and fusion of light nuclei
   both release energy, and what sits at the summit between them.
8. (H) Synthesise with C2 and F4: state the first law's ledger with the
   rest-energy row added, and why every stage before J could ignore
   it.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $E = mc^2 = 10^{-3} \times 9\times10^{16} = 9\times10^{13}\,
\text{J} \approx 21$ kilotons of TNT: one gram, one Hiroshima, the
scale sentence every history of the formula reaches for. The tempting shortcut is applying kinetic energy as half m v squared at all speeds; the error is that the formula is the low-speed limit of the gamma expansion, and using it past a fraction of c under-predicts the energy without bound.
**2.** $K = (\gamma - 1)mc^2 = mc^2 \approx 938\,\text{MeV}$ for a
proton (rest energy $1.67\times10^{-27} \times 9\times10^{16} \approx
1.5\times10^{-10}\,\text{J}$); speed $v = c\sqrt{1 - 1/4} \approx
0.87c$. **3.** Acceleration falls toward zero: $F = \gamma^3 ma$ at
constant $F$ along the motion, so $a$ vanishes as $\gamma$ diverges;
$c$ is the wall the energy integral runs into, reachable only with
infinite energy. **4.** $2.22\,\text{MeV} = 3.55\times10^{-13}\,
\text{J}$; $\Delta m = 3.55\times10^{-13}/9\times10^{16} \approx
3.9\times10^{-30}\,\text{kg} \approx 0.0024\,\text{u}$, about $0.12\%$
of deuterium's mass: the deuteron weighs measurably less than its
parts. **5.** The modern reading: mass *is* energy content; total
energy is conserved, and "mass-energy" is the unified ledger. A
reacting system's rest mass decreases exactly as its released
energy increases elsewhere: nothing vanishes, and the exchange rate
is $c^2$. **6.** $L/c^2 = 3.8\times10^{26}/9\times10^{16} \approx
4.2\times10^9\,\text{kg/s}$, four million tonnes per second; over
$1.6\times10^{17}\,\text{s}$: about $6.8\times10^{23}\,\text{kg}$,
$0.03\%$ of the Sun's mass, radiated since its birth.
**7.** Binding energy per nucleon rises toward iron: fusing light
nuclei climbs the curve (releasing the difference), splitting heavy
ones descends it (same), and iron's nucleus is the summit no
reaction can profit from, which is why stellar cores end as iron
and supernovae must supply the heavier elements.
**8.** F4's $\Delta U = Q - W$ gains a row: $U$ now includes
$\sum mc^2$, and reactions trade rest energy for kinetic, light,
and heat on the same ledger. Every earlier stage ignored the row
because chemistry's defects are parts in $10^{13}$: the ledger was
always balanced, one column never showed at this resolution.

</div>
</details>

:::

## Worked Example: The Sun's Diet

**Problem.** The Sun radiates $3.8\times10^{26}\,\text{W}$. Compute
its mass loss per second and per year, the fraction of its mass
consumed over its $10$-billion-year main sequence, and the fraction
of each fused hydrogen's mass that becomes light.

**Solution.** Mass per second:

$$
\frac{dM}{dt} = \frac{L}{c^2} = \frac{3.8\times10^{26}}{9\times10^{16}}
\approx 4.2\times10^9\,\text{kg/s}
$$

four million tonnes of solar substance per second, converted to
photons. Per year: $1.3\times10^{17}\,\text{kg}$; over $10^{10}$
years: $1.3\times10^{27}\,\text{kg}$, about $0.07\%$ of the Sun's
$2\times10^{30}\,\text{kg}$. The fusion ledger: four protons to one
helium-4 releases $26.7\,\text{MeV}$ against $4 \times 938\,
\text{MeV}$ of rest mass, a defect of $0.7\%$, of which the Sun's
planetary diet spends barely a tenth in the helium now sitting in
its core. The star burns slowly *because* the Coulomb barrier makes
fusion a rare tunnelling event per proton, and the c² exchange rate
is why the rare event still lights the sky: one gram of solar
hydrogen outweighs a tonne of coal's chemistry, and the ledger
always closes. $\blacksquare$

## Common Pitfalls

- **Reading the formula as an industry.** "Converting mass to
  energy" describes any energy release; the conversion rate is
  fixed by $c^2$, and the engineering difficulty is concentrating
  the process, not discovering the equivalence.
- **Using "relativistic mass."** The modern currency is invariant
  rest mass; $\gamma m$ describes momentum and inertia, and mixing
  the two vocabularies produces paradoxes that vanish under
  $\gamma mc^2$.
- **Forgetting the low-speed limit.** $K = (\gamma - 1)mc^2$
  collapses to $\tfrac{1}{2}mv^2$ for $\gamma \approx 1$: Newton's
  kinetics survived inside the new formula, and C2's theorem is its
  shadow.
- **Treating the Sun's $0.7\%$ as small.** It is small per fusion
  and astronomical per second: the Sun's whole plan is scale.

## Cross-References

- **[J2: Time Dilation](/course/j2-time-dilation-and-length-contraction/)**:
  the $\gamma$ this chapter squares away.
- **[C2: Work and Energy](/course/c2-work-and-energy/)**: the ledger
  the rest-energy row joins.
- **[F4: The First Law](/course/f4-the-first-law/)**: conservation
  with the unified column.
- **[Stage L: Nuclei](/hub/)**: binding-energy curves, fission, and
  fusion as measured facts.
