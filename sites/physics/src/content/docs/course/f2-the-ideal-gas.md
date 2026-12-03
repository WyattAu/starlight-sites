---
title: "F2: The Ideal Gas: from Experiments to a Model"
description: "Three seventeenth- and eighteenth-century regularities fused into one equation: Boyle's 1662 spring of air, the Charles-Gay-Lussac laws, Avogadro's 1811 hypothesis ignored for fifty years, and what the ideal model quietly assumes."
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
    {"name": "F2: The Ideal Gas", "url": "https://physics.wyattau.com/course/f2-the-ideal-gas/"}
  ]
}
</script>

**Recall prompts.** Before reading: what happens to a gas's pressure
when its volume halves at constant temperature? What does "one mole"
mean, and how much space does it fill? When does the ideal gas law
fail? Failure to answer is the signal to read closely.

**The Defect.** $PV = nRT$ is presented as a formula to rearrange, with
the three empirical laws it fused left as history and the model's
assumptions left unstated. The student who cannot say what the law
*assumes* (point particles, no forces between them except collisions)
cannot say when it breaks, why real gases condense, or why the same
law that describes air at room conditions says nothing at all about a
liquid. The second defect is Avogadro's, the human one: the hypothesis
that equal volumes hold equal numbers of molecules was published in
1811 and ignored for nearly fifty years, because it required the
unpalatable claim that hydrogen's molecules are pairs, not atoms.

**The One-Line Reveal.** Three separate regularities, one each in
$PV$, $VT$, and $PT$, fuse into a single equation $PV = nRT$ whose
constant is the same for every gas, and the universality of $R$ is
the first clue that gas particles are all the same species:
points, colliding elastically, carrying temperature as motion.

**History.** Robert Boyle, working with Robert Hooke's improved air
pump, published the pressure-volume law in 1662 (MARIotte's later
independent 1676 version is why French speakers say Mariotte's law):
doubling the pressure halves the volume, the spring of air. Jacques
Charles found the volume-temperature law around 1787 and did not
publish it; Joseph-Louis Gay-Lussac published the pressure law in 1802
and credited Charles for the earlier result, which is why the volume
law carries Charles's name by courtesy. Amedeo Avogadro's 1811
hypothesis, equal volumes of gas hold equal numbers of molecules, was
rescued from oblivion by Stanislao Cannizzaro's 1858 pamphlet and
adopted at the 1860 Karlsruhe Congress; the number itself was first
estimated decently by Josef Loschmidt in 1865. The ideal law's
successor, allowing for molecular size and attraction, is Johannes
Diderik van der Waals's 1873 doctoral thesis, which earned the Nobel
Prize and whose $a$ and $b$ are every real-gas correction since.

## 1. The Empirical Laws, Then the Fusion

Each law holds one quantity fixed:

| Fixed | Law | Statement |
|---|---|---|
| $T, n$ | Boyle (1662) | $P \propto 1/V$ |
| $P, n$ | Charles (1787) | $V \propto T$ |
| $V, n$ | Gay-Lussac (1802) | $P \propto T$ |

with $T$ in kelvin, the scale F1 built. Any two imply the third, and
the full fusion is

$$
PV = nRT, \qquad R = 8.314\,\text{J/(mol}\,\text{K)}
$$

The remarkable fact is $R$'s universality: the same constant for
hydrogen, oxygen, argon, steam. The law does not know what the gas
is made of, which is the empirical footprint of the ideal model: if
particles are points with no mutual forces, only their *count*
matters, and one mole of anything carries $N_A = 6.022\times10^{23}$
of them. At standard conditions one mole fills $22.4\,\text{L}$,
a fact worth memorising as a Fermi anchor.

## 2. What the Model Assumes, and Where It Breaks

The ideal model assumes: particles with negligible size compared with
their spacing; no forces except during elastic collisions; classical
mechanics throughout. Break each assumption and a correction appears.
Sizable molecules resist compression: van der Waals's $b$ subtracts
the molecules' own volume from $V$. Attractions pull molecules
together and soften the pressure: his $a$ adds a term. Cool far
enough and attractions win outright: the gas condenses, and the ideal
law's prediction of $V \to 0$ as $T \to 0$ is the model's most
flagrant lie, contradicted by every liquid and solid in the room.
The deviations are not failures of the exercise; they are data
about the molecules, which is exactly how F3 will read temperature
as motion.

**Ponder (attempt the fusion).** Attempt to derive $PV = nRT$ from
the three empirical laws yourself: argue that $V$ must be
proportional to some universal function of $T$, then use the two
linear laws to pin the function, and identify the step where the
kelvin scale earns its keep.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Charles's law says $V \propto f(T)$ at fixed pressure and
Gay-Lussac's says $P \propto f(T)$ at fixed volume, so the
temperature dependence must be a *common* function, and experiment
shows it is linear, $f(T) = CT$, extrapolating to zero volume at one
specific temperature. That extrapolation is where kelvin earns its
keep: on Celsius the zero of volume would sit at $-273.15$, an
arbitrary offset; on kelvin the zero is *the* point where the model's
volume vanishes. With $T$ so defined, $PV \propto T$ plus Boyle's
$PV \propto 1/V$-independence of substance gives $PV = nRT$, and the
universality of the proportionality is the empirical surprise that
F3 explains.

</div>
</details>

**Ponder (attempt the deviation).** Attempt to predict which deviates
more from the ideal law at room conditions: helium, nitrogen, or
steam, and then attempt to say what van der Waals's $a$ and $b$ would
rank, and why steam at $100^\circ\text{C}$ is the worst behaved of
the three.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Helium behaves best: tiny atoms, weak attractions, so both
corrections are near zero. Nitrogen shows small deviations near
condensation. Steam is the worst: water molecules are polar, their
attractions are strong (steam condenses to water with the release of
$2.26\,\text{MJ/kg}$, a huge latent heat), and hydrogen bonding means
$a$ is large. Rank by attractions and size, not by molecular weight:
the ideal law's universality fails in proportion to how sociable the
molecules are, which is why the same $PV = nRT$ is a laboratory
workhorse for air and a caricature for steam.

</div>
</details>

:::note[Quick check]

1. (E) A $2.0\,\text{L}$ bottle at $1.0\,\text{atm}$ and
   $20^\circ\text{C}$: compute the moles and the molecule count.
2. (E) Boyle: a gas at $100\,\text{kPa}$ and $500\,\text{cm}^3$ is
   compressed to $200\,\text{cm}^3$ isothermally. Compute the new
   pressure, and the work done if it is done reversibly.
3. (M) A car tyre reads $30\,\text{psi}$ (gauge) at $20^\circ\text{C}$.
   Compute the reading at $40^\circ\text{C}$, and state why the
   kelvin conversion is mandatory.
4. (M) Derive $R$'s universality's meaning from Avogadro's hypothesis in
   one sentence, and give the volume one mole occupies at STP.
5. (M) Trap: "at constant volume, doubling the Celsius temperature
   doubles the pressure." Decide the error and the correct statement.
6. (M) van der Waals: state what $a$ and $b$ correct, and predict which
   is dominant near the critical point where gas and liquid
   merge.
7. (H) A diver's air tank holds $200\,\text{bar}$ in $12\,\text{L}$.
   Compute the gas volume at $1\,\text{atm}$ surface pressure, and
   the dive-time logic that follows.
8. (H) Synthesise with A1 and F1: state the ideal gas law as a model with
   a domain, the observable that defines its temperature, and the
   deviation that measures molecular sociability.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $n = PV/RT = 101325 \times 0.002/(8.314 \times 293) \approx
0.083\,\text{mol}$, carrying $0.083 \times 6.022\times10^{23} \approx
5.0\times10^{22}$ molecules: a few tens of thousand trillion trillion,
the reason gas mechanics needs statistics. The tempting shortcut is applying PV = nRT at high density; the mistake is that the ideal law neglects molecular volume and attraction, and both corrections are exactly what liquefaction needs. **2.** $P_2 = 100 \times
500/200 = 250\,\text{kPa}$; reversible work $W = \int P\,dV = nRT
\ln(V_2/V_1) = 50 \times \ln(0.4) \approx -46\,\text{J}$ from the
gas's side (you do $+46\,\text{J}$ on it).
**3.** Absolute: $30 + 14.7 = 44.7\,\text{psi}$ at $293\,\text{K}$;
at $313\,\text{K}$: $44.7 \times 313/293 \approx 47.7$ absolute,
$33\,\text{psi}$ gauge. The gauge must read absolute for the ratio;
Celsius offsets would corrupt the multiplication. **4.** Equal
volumes hold equal numbers, so pressure depends only on the count,
not the species, and one constant $R$ per mole serves all: at STP,
$22.4\,\text{L}$. **5.** Doubling $20^\circ\text{C}$ gives
$40^\circ\text{C}$, a ratio of $313/293$, only $7\%$; the correct
statement is in kelvin: doubling $293\,\text{K}$ to $586\,\text{K}$
($313^\circ\text{C}$) doubles the pressure. The Celsius zero is a
weather convention, not the model's zero. **6.** $b$ corrects
molecules' own volume (short-range repulsion), $a$ their mutual
attraction; near the critical point the two are comparable and the
distinction between gas and liquid blurs, which is exactly why the
critical point is where $a$ and $b$ together make the isotherms
inflect. **7.** $V = P_1V_1/P_2 = 200 \times 12 \approx 2400\,\text{L}$
at surface pressure; the tank's supply is compressed air's bookkeeping,
and depth multiplies the consumption rate by the ambient pressure
ratio, so the dive-time logic is $PV$ budgets, not minutes.
**8.** Domain: gases far from condensation; observable: temperature
is the parameter all three laws share, defined by F1's equilibrium;
deviation: the van der Waals corrections grow with the molecules'
size and attraction, turning "ideal" into a measurable sociability
scale.

</div>
</details>

:::

## Worked Example: The Tyre's Summer

**Problem.** A tyre reads $32\,\text{psi}$ gauge on a $20^\circ\text{C}$
morning and the day peaks at $38^\circ\text{C}$. Compute the afternoon
reading, the change as a percentage, and decide whether the "check
tyre pressure cold" instruction is about physics or habit.

**Solution.** Convert to absolute: $32 + 14.7 = 46.7\,\text{psi}$ at
$293.15\,\text{K}$. Gay-Lussac's law with $n, V$ fixed:

$$
P_2 = 46.7 \times \frac{311.15}{293.15} \approx 49.6\,\text{psi}
\;\Rightarrow\; 34.9\,\text{psi gauge}
$$

a $2.9\,\text{psi}$, $6\%$ rise from an $18^\circ$ warming. The
instruction is physics: pressure readings are only comparable at
comparable temperatures, and the manufacturer's target assumes cold
tyres, since driving warms them by several tens of degrees and the
same $6\%$ error is available every morning. The kelvin conversion is
not pedantry; without it the ratio is nonsense, which is the whole
reason F1 built the absolute scale before this chapter could exist.
$\blacksquare$

## Common Pitfalls

- **Using Celsius in the gas law.** Every $T$ in $PV = nRT$ is
  absolute; the Celsius zero is a convention and the law's zero is
  $-273.15^\circ\text{C}$.
- **Confusing gauge and absolute pressure.** The law needs absolute;
  gauges report the difference from atmosphere, and the $14.7\,\text{psi}$
  offset must be added before any ratio.
- **Applying the law near condensation.** Below the boiling point, at
  high pressure, or for polar molecules, the deviations dominate and
  van der Waals or steam tables take over.
- **Reading $22.4\,\text{L}$ as universal.** It is the one-mole volume
  at STP only; at any other conditions the law computes it, and
  "molar volume" is not a constant of nature.

## Cross-References

- **[F1: Temperature and Heat](/course/f1-temperature-and-heat/)**:
  the kelvin scale this law consumes.
- **[F3: Kinetic Theory](/course/f3-kinetic-theory/)**: the model that
  derives $R$ from molecular motion instead of measuring it.
- **[A2: Units and Dimensions](/course/a2-units-and-dimensions/)**:
  why $R$ has the units it has, and the dimensional check on every
  rearrangement.
- **[F6: Heat Engines](/course/f6-heat-engines/)**: the isothermal and
  adiabatic processes this gas undergoes in cycles.
