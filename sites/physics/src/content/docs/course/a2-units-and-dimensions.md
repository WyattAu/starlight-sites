---
title: "A2: Units, Dimensions, and Dimensional Analysis"
description: "Units as a type system for physics: base dimensions, the homogeneity checksum, how dimensional analysis derives the form of laws before any experiment, and the Buckingham pi theorem - plus the Mars orbiter that died of a unit error."
date: 2026-11-28T00:00:00+00:00
tags:
  - physics
  - course
  - stage-a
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
    {"name": "Stage A", "url": "https://physics.wyattau.com/course/"},
    {"name": "A2: Units and Dimensions", "url": "https://physics.wyattau.com/course/a2-units-and-dimensions/"}
  ]
}
</script>

**Recall prompts.** Before reading: What does it mean for an equation to
be dimensionally homogeneous? Can dimensional analysis determine the
value $2\pi$ in $T = 2\pi\sqrt{L/g}$? What physical quantity has
dimensions $[M][L]^2[T]^{-2}$? Failure to answer is the signal to read
closely.

**The Defect.** Units are taught as decoration: convert at the start,
convert at the end, and the physics happens in between as naked numbers.
This picture cannot explain why NASA lost a $327$-million-dollar
spacecraft to a unit error, why physicists speak of equations as
"dimensionally correct" as praise, or how the form of a physical law can
be *derived without a single experiment*. Units are not decoration: they
are a type system, and dimensional analysis is its compiler. An equation
that balances dimensionally may still be wrong; an equation that does not
balance is wrong before any measurement is taken.

**The One-Line Reveal.** You can discover the *form* of a physical law
from the dimensions of its inputs alone: the pendulum's $\sqrt{L/g}$
shape, mass deleted, comes from bookkeeping before physics, with only the
dimensionless constant left for experiment.

**History.** The metric system was a project of the French Revolution:
the metre defined (1791) as one ten-millionth of the pole-to-equator
quarter-meridian through Paris, the earthen "metre of the archives"
shipped to legislators as proof. The system became international at the
1875 Metre Convention and matured into SI in 1960. Dimensional analysis
as a *method* was developed by Lord Rayleigh, whose *Theory of Sound*
(1877) works problems exactly as this chapter does, and formalised by
Edgar Buckingham in 1914: his pi theorem states precisely how many
dimensionless groups a problem contains. The method's cost of neglect is
on public record: in 1999 the Mars Climate Orbiter entered the Martian
atmosphere four kilometres too low and disintegrated, because one team's
thruster data was in pound-force-seconds and the navigation software
assumed newton-seconds.

## 1. Base Dimensions and the Homogeneity Checksum

Mechanics needs three base dimensions: mass $[M]$, length $[L]$, and time
$[T]$ (thermodynamics adds temperature $[\Theta]$, and so on). Every
derived quantity is a product of powers:

$$
\text{velocity} = [L][T]^{-1}, \qquad \text{force} = [M][L][T]^{-2}, \qquad \text{energy} = [M][L]^2[T]^{-2}
$$

The checksum rule is **homogeneity**: every term added to every other
term in a valid equation must carry the same dimensions. You cannot add
metres to seconds, and by the same rule you cannot add
$\tfrac{1}{2}mv^2$ to $mv$. This is a compiler: it runs before any
calculation, and it catches the errors that survive arithmetic.

The rule has teeth. In 1999 the Mars Climate Orbiter's navigation
software received thruster impulses in the units $\text{lbf}\cdot\text{s}$
and used them as $\text{N}\cdot\text{s}$, a factor of
$4.45$ mismatch, because pound-force and newton are both forces but not
the same force. The trajectory model integrated coherently and silently
with the wrong inputs: the equations were arithmetically sound and
dimensionally ill-typed. The fix is unglamorous and total: carry units
through every line, and let the homogeneity check run on every step.

## 2. Deriving the Form of a Law

The pendulum makes the method concrete. Suppose the period $T$ depends
only on the mass $m$, the length $L$, and gravity $g$:

$$
T = C\, m^a L^b g^c
$$

with $C$ a dimensionless constant. Balance dimensions:

$$
[T] = [M]^a [L]^{b} \left(\frac{[L]}{[T]^2}\right)^c = [M]^a [L]^{b+c} [T]^{-2c}
$$

Matching powers on both sides: $a = 0$, $b + c = 0$, $-2c = 1$. Hence
$c = -\tfrac{1}{2}$, $b = \tfrac{1}{2}$, and

$$
T = C\,\sqrt{\frac{L}{g}}
$$

The mass has vanished by pure bookkeeping: heavy pendulums and light
pendulums agree, a fact dimensional analysis predicted before any string
was cut. The constant $C$, dimensionless, is invisible to the method;
experiment and analysis supply $C = 2\pi$ for small amplitudes. What
the method *cannot* do is as instructive as what it can: it cannot tell
you whether $L$ belongs in the law at all (a pendulum in a viscous
fluid brings new quantities), and it cannot produce dimensionless
numbers like $2\pi$.

Buckingham's pi theorem is the general statement: if a problem involves
$n$ quantities and $k$ independent base dimensions, the physics is
captured by $n - k$ dimensionless groups. The pendulum has $n = 3$
quantities in $k = 3$ dimensions: zero groups, so the answer is fixed up
to one constant. The spring has mass $m$ and stiffness $k$ with
$[k] = [M][T]^{-2}$: two quantities, two dimensions, again one group,
and the form $\omega = C\sqrt{k/m}$ is forced. More quantities than
dimensions leaves dimensionless groups (the Reynolds number, chapter A4's
playing field), and those groups, not the quantities, govern the
physics.

## 3. The Deep Currency: Dimensionless Numbers

A dimensionless number is a statement in nature's own units, and
universes that disagree about lengths and times must agree about them.
Some are derived ratios: the Reynolds number
$\text{Re} = \rho v L/\mu$ decides laminar versus turbulent flow.
Some are fundamental: the fine-structure constant
$\alpha = e^2/(4\pi\varepsilon_0 \hbar c) \approx 1/137$, built
from charge, quantum mechanics, and relativity, sets the entire strength
of atomic binding. Physicists regard a dimensionless constant near one
(many are) as unexplained structure: explaining $1/137$ is a Nobel-sized
problem, while a constant like $10^{-35}$ merely tells you two scales
are far apart. The last section of this course returns to that ledger.

**Ponder (attempt the fall).** An object falls from rest from height
$h$ under uniform gravity $g$. Attempt a dimensional derivation of the
fall time $t$: which quantities may enter, and what does the method
force? Then attempt the sharper question: what does the method *prove
absent* from the fall time, and what does it silently miss?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Only $h$ and $g$ can enter, so $t = C\sqrt{h/g}$ by the pendulum's
counting. The method proves the mass $m$ is absent: feathers and
cannonballs fall alike when air is absent, a law obtained for free. It
silently misses two things: the dimensionless constant $C$
($\sqrt{2}$, from kinematics), and the assumption that nothing else
belongs in the list, no air density, no initial velocity: the method
organises what it is given, and choosing the input list is physics.

</div>
</details>

**Ponder (attempt the checksum).** Three candidate kinetic energies are
proposed: $\tfrac{1}{2}mv^2$, $mv^2$, $\tfrac{1}{2}mv^3$. Attempt the
dimensional verdict on each, and then decide what dimensional analysis
can never do, even for the survivors.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

$\tfrac{1}{2}mv^3$ has dimensions $[M][L]^3[T]^{-3}$, not energy's
$[M][L]^2[T]^{-2}$: dead on arrival. $\tfrac{1}{2}mv^2$ and $mv^2$
both balance: dimensional analysis cannot choose between them, because
they differ by a dimensionless factor. Only work against a spring or a
measured braking distance selects $\tfrac{1}{2}mv^2$: dimensions check
the grammar, experiment fixes the content.

</div>
</details>

:::note[Quick check]

1. (E) Express the newton, the joule, the watt, and the pascal in base
   dimensions $[M]$, $[L]$, $[T]$.
2. (E) Check each for homogeneity and flag the failures:
   $v = at$; $s = ut + \tfrac{1}{2}at^2$; $F = 6\pi\eta r v$ for
   Stokes drag with $[\eta] = [M][L]^{-1}[T]^{-1}$.
3. (M) Derive the form of the wave speed $v$ on a string in terms of tension
   $T$ (dimensions $[M][L][T]^{-2}$) and mass per length $\mu$.
4. (M) What did the Mars Climate Orbiter's two teams disagree about, and why
   did the trajectory equations fail to complain?
5. (M) Trap: "dimensional analysis proves the pendulum formula
   $T = 2\pi\sqrt{L/g}$." Decide exactly what the method proves and
   what it cannot reach.
6. (M) Apply the pi theorem: the oscillation period $\omega$ of a mass on a
   spring involves $m$ and $k$ with $[k] = [M][T]^{-2}$. Count
   quantities, dimensions, and dimensionless groups, and state the forced
   form.
7. (H) The fine-structure constant is $1/137$. Decide why a dimensionless
   constant's *value* bothers physicists more than its size, and contrast
   a constant of $10^{-35}$.
8. (H) Synthesise with A1: units are a type system. Decide what the Orbiter's
   failure was in type language, and what Chapter A3 will add to every
   number a type system can carry.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\text{N} = [M][L][T]^{-2}$; $\text{J} = [M][L]^2[T]^{-2}$;
$\text{W} = [M][L]^2[T]^{-3}$; $\text{Pa} = [M][L]^{-1}[T]^{-2}$. The tempting shortcut is checking units only at the end; the error is that a dimensionally inconsistent intermediate step invalidates everything downstream, which is why the check runs first.
**2.** $v = at$ balances ($[L][T]^{-1} = [L][T]^{-2}[T]$);
$s = ut + \tfrac{1}{2}at^2$ balances (both terms $[L]$);
$F = 6\pi\eta rv$ balances ($[M][L]^{-1}[T]^{-1} \cdot [L] \cdot [L][T]^{-1} = [M][L][T]^{-2}$):
all three pass, the checksum approves the grammar. **3.**
$v = C\sqrt{T/\mu}$: $[T/\mu] = [L]^2[T]^{-2}$, so the square root
carries $[L][T]^{-1}$; experiment and analysis fix $C = 1$ for an ideal
string. **4.** Pound-force-seconds versus newton-seconds: the numbers
were exchanged between teams that each used a consistent system
internally, so every equation integrated cleanly with mislabelled input.
The failure was at the interface, which is why carrying units on every
number, not just in the final answer, is the discipline. **5.** The
method proves the form $T = C\sqrt{L/g}$ and the absence of mass; it
cannot reach the constant $C = 2\pi$, cannot tell you that amplitude
dependence exists (the small-angle domain of A1), and cannot guarantee
the input list $\{m, L, g\}$ was complete. **6.** Two quantities
$(m, k)$, two dimensions $(M, T)$: one group, zero in fact, so the form
is forced up to a constant: $\omega = C\sqrt{k/m}$, and $C = 2\pi/T$
by experiment. **7.** A dimensionless number is written in nature's own
units, so its value is not an artefact of our conventions: $1/137$ is a
raw fact about the universe that no change of units can touch, and
physicists find a bare unexplained number near one structurally
suspicious. A constant like $10^{-35}$ states only that two natural
scales are separated, which merely asks for an explanation of the
separation. **8.** The Orbiter committed a type error: pound-force-
seconds passed as newton-seconds, the same dimension with different
scale, and the type system that should have rejected it was switched
off by convention. Chapter A3 adds the next layer: every physical number
is a range with stated uncertainty, not a point.

</div>
</details>

:::

## Worked Example: Deriving the Free-Wave Speed on Deep Water

**Problem.** Deep-water waves have speed $v$ depending on wavelength
$\lambda$ and gravitational acceleration $g$ only (surface tension and
depth neglected). Find the form of $v$, and compute it for
$\lambda = 100\,\text{m}$.

**Solution.** Inputs: $\lambda$ ($[L]$) and $g$ ($[L][T]^{-2}$). Form:
$v = C\,\lambda^a g^b$ gives $[L][T]^{-1} = [L]^{a+b}[T]^{-2b}$, so
$b = \tfrac{1}{2}$ and $a + b = 1$, hence $a = \tfrac{1}{2}$:

$$
v = C\sqrt{\lambda g}
$$

Experiment and analysis fix $C = 1/\sqrt{2\pi} \approx 0.40$, so for
$\lambda = 100\,\text{m}$: $v \approx 0.40\sqrt{9.81 \times 100}
\approx 12.5\,\text{m/s}$. The derivation found the square-root
shape and the mass-independence without a boat; the constant was the
only sailor needed. $\blacksquare$

## Common Pitfalls

- **Treating units as decoration.** Units carried on every number are a
  live checksum; units converted once at the end are an autopsy.
- **Adding unlike quantities.** $3\,\text{m} + 2\,\text{s}$ is a
  type error, not a sum. The calculator will print an answer; the
  physics will not.
- **Trusting dimensional analysis for dimensionless constants.** The
  method stops where $2\pi$ and $1/137$ begin: those are physics, not
  bookkeeping.
- **Assuming the input list is complete.** The method organises what it
  is given; forgetting viscosity, surface tension, or amplitude changes
  the answer's validity domain, not its arithmetic.

## Cross-References

- **[A1: What Physics Asks](/course/a1-models-not-truths/)**: the
  modelling loop this checksum guards.
- **[A3: Uncertainty](/course/a3-uncertainty/)**: every number here
  becomes a range.
- **[A4: The Fermi Method](/course/a4-fermi-estimation/)**: dimensional
  bookkeeping at full speed, no calculator.
- **[The Course Map](/hub/)**: Stage A's place in the dependency order.
