---
title: "G4: Potential and Energy in the Field"
description: "The scalar that made field bookkeeping possible: potential energy of charge pairs, the volt as work per charge, equipotentials crossing field lines, the electron-volt, and the energy ledger of assembling charges."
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
    {"name": "G4: Potential", "url": "https://physics.wyattau.com/course/g4-potential-and-energy/"}
  ]
}
</script>

**Recall prompts.** Before reading: what is voltage, physically? Does
it cost work to move a charge along an equipotential? How much energy
does one electron gain crossing a $500\,\text{V}$ gap? Failure to
answer is the signal to read closely.

**The Defect.** Voltage arrives in daily life ("a nine-volt battery")
without a definition, and students read it as a substance or a
pressure. The physics: potential is **energy per unit charge**, a
scalar field from which the vector field is recovered by a gradient,
exactly C3's potential-energy-to-force relationship wearing electric
clothes. Skipping the derivation hides three payoffs: the energy of
assembling charges (which G5's capacitors will store and discharge),
the electron-volt as the working currency of the quantum stages, and
the rule that equipotentials cross field lines everywhere.

**The One-Line Reveal.** A charge's potential energy in a field is
$U = qV$ with $V = kQ/r$ for a point source: the field
$\mathbf{E}$ points down the potential's slope, $E = -dV/dx$, so the
whole vector field is the gradient of one scalar, and moving along
an equipotential costs nothing.

**History.** The concept descends from C3's potential function:
Lagrange's gravitational device (1788) and George Green's 1828 essay,
which named the potential function and derived much of its theory
for electricity before anyone read it. The unit honours Alessandro
Volta, whose 1800 pile, a stack of zinc and copper discs separated
by brine-soaked card, delivered the first steady current and settled
the Galvani controversy: "animal electricity" was metal electricity,
and the battery was born as a side effect. Potential difference
("voltage") entered engineering vocabulary through the nineteenth
century's telegraph and lighting wars, and the electron-volt became
particle physics' native currency once Millikan's charge made it a
fixed quantity of energy.

## 1. Potential Energy and Potential

For two point charges, the work needed to bring $q_2$ from infinity
to radius $r$ of $q_1$ is

$$
U = k\frac{q_1 q_2}{r}
$$

zero at infinity, positive for like charges (they had to be pushed
together), negative for unlike (they did work on the assembler). The
**potential** at a point is this energy per unit test charge:

$$
V = \frac{U}{q_\text{test}} = k\frac{Q}{r}
$$

a scalar, in volts, with one volt meaning one joule per coulomb.
Because it is energy-per-charge, $V$ is a **state function**: the
work moving a charge between two points is $q\,\Delta V$,
path-independent, however twisted the route. Superposition is scalar
addition, no components, which makes potential arithmetic lighter
than field arithmetic, and G3's flux versus G4's gradient gives the
two roads between charge and field.

## 2. Equipotentials and the Gradient Rule

Surfaces of equal $V$ are **equipotentials**: a sphere around a point
charge, parallel planes between plates. Moving a charge along one
costs no work ($\Delta V = 0$, so $W = 0$), which forces the field
to be perpendicular to them at every point: any parallel component
would do work along the surface. The local rule connecting the two
fields:

$$
E_x = -\frac{dV}{dx}
$$

the field points down the potential's steepest slope, C3's
$F = -dU/dx$ divided by charge. Field lines cross equipotentials at
right angles, and a voltage map *is* the field: potential differences
can be measured with a voltmeter (which draws no current), while
fields must be inferred, so the scalar bookkeeping is also the
practical one.

**Ponder (attempt the assembly).** Attempt to compute the energy
needed to assemble three charges: $+q$ at $(0,0)$, $-q$ at
$(d,0)$, $+q$ at $(0,d)$. Sum the three pairs, sign each term, and
decide where the energy went or came from.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Pairs: $(1,2)$ opposite, $U_{12} = -kq^2/d$; $(1,3)$ like at
$\sqrt{2}\,d$, $U_{13} = +kq^2/\sqrt{2}d$; $(2,3)$ opposite at
$\sqrt{2}\,d$, $U_{23} = -kq^2/\sqrt{2}d$. The last two cancel and
the total is $-kq^2/d$: negative, so the assembly *released* energy.
The bookkeeping rule: sum every pair once, sign by the product, and
the total is the configuration's stored energy, energy the charges
would spend flying apart if released. G5's capacitor and every
battery's chemistry are bookkeeping of this kind, made macroscopic.

</div>
</details>

**Ponder (attempt the voltmeter).** Attempt to explain why a
voltmeter can map a field without disturbing it, while any attempt to
measure the field directly requires inserting a charge that changes
the configuration, and decide what this buys experimental physics.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

An ideal voltmeter draws no current: it reads potential difference
between two points, a scalar that exists whether or not anything
samples it, and high-impedance meters disturb the circuit
negligibly. Measuring $\mathbf{E}$ directly needs a test charge,
which brings its own field, moves the sources it is probing, and
falsifies the reading. The scalars' advantage is practical: map $V$
over a surface, differentiate, and the full vector field follows,
measured without perturbation. Every oscilloscope and potentiometric
sensor inherits this argument, and it is why G2's "small enough test
charge" caveat vanishes in the potential language.

</div>
</details>

:::note[Quick check]

1. (E) Compute the potential $1.0\,\text{cm}$ from a $+5\,\text{nC}$
   point charge, and the potential energy of an electron there.
2. (E) Two charges $+3\,\mu\text{C}$ and $-1\,\mu\text{C}$ sit $4\,\text{cm}$
   apart. Compute the pair's potential energy, and state who did the
   work as they were brought together.
3. (M) Derive $E_x = -dV/dx$ from the work-energy relation for a test
   charge moved through $dx$.
4. (M) A battery moves $200\,\text{C}$ of charge through $12\,\text{V}$.
   Compute the energy delivered, and the power if it takes $10\,\text{s}$.
5. (M) Trap: "a high-voltage line is more dangerous than a car battery
   because $500{,}000\,\text{V}$ beats $12\,\text{V}$." Decide what
   the comparison ignores.
6. (M) Compute the electron-volt in joules, and the energy an electron
   gains crossing a TV's $25\,\text{kV}$ tube potential.
7. (H) State why equipotentials and field lines cross at right angles,
   and what a violation would permit.
8. (H) Synthesise with C2 and C3: state the electric potential's
   relation to C3's potential energy diagrams, and what the
   $E = -dV/dx$ rule shares with the force-slope rule.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $V = 8.99\times10^9 \times 5\times10^{-9}/0.01 = 4.5\times
10^3\,\text{V}$; the electron's potential energy is $qV = -1.602
\times10^{-19} \times 4500 \approx -7.2\times10^{-16}\,\text{J}$,
negative because it is bound: it would *gain* kinetic energy falling
inward. The tempting shortcut is adding potentials as vectors; the mistake is that potential is a scalar, and the vector operation belongs to fields, so mixing the two double-counts signs. **2.** $U = -8.99\times10^9 (3\times10^{-6})(10^{-6})/0.04
\approx -0.67\,\text{J}$; the charges attracted each other, so the
field did the work and the pair released $0.67\,\text{J}$ (as
kinetic energy, then heat) as they came together.
**3.** $W = q\,\Delta V$ for motion along $x$, and $W = F_x\,dx$:
$F_x\,dx = -q\,dV$, so $E_x = F_x/q = -dV/dx$: the force is the
charge-weighted downhill slope. **4.** $E = qV = 200 \times 12 =
2400\,\text{J}$; $P = 2400/10 = 240\,\text{W}$. **5.** Voltage is
energy per charge; danger is energy *delivered* (current through the
body times time). A car battery's $12\,\text{V}$ cannot push
dangerous current through dry skin, and a $500\,\text{kV}$ line at
microamp leakage is a fence, not a hazard: the ratio that matters is
energy to the tissue, and both voltage *and* available charge
current set it. **6.** $1\,\text{eV} = e \times 1\,\text{V} =
1.602\times10^{-19}\,\text{J}$; $25\,\text{keV} = 4.0\times10^{-15}\,
\text{J}$, enough for a television's electron beam to paint
phosphors. **7.** Motion along an equipotential has $\Delta V = 0$,
so zero work: a field with a component along the surface would do
work, contradiction. A crossing at an angle less than $90^\circ$
would let charges slide "for free," which is exactly what conductors
do at their surfaces until the geometry enforces the right angle.
**8.** C3's $U(x)$ and its slopes became $V(x)$ and $E = -dV/dx$
divided by charge: identical mathematics, different units. The
electron volt is the natural currency because the energies of atoms
are single electron-volts, which is why the quantum stages will
never write a joule.

</div>
</details>

:::

## Worked Example: The Accelerated Electron

**Problem.** An electron is accelerated from rest through a potential
difference of $500\,\text{V}$ in a vacuum tube. Compute its final
kinetic energy in electron-volts and joules, its speed, and decide
what the same arithmetic does for an X-ray tube at $25{,}000$ times
the voltage.

**Solution.** Energy gained: $K = e\Delta V = 500\,\text{eV}$:

$$
K = 500 \times 1.602\times10^{-19} = 8.01\times10^{-17}\,\text{J}
$$

Speed from $\tfrac{1}{2}m_ev^2 = K$:

$$
v = \sqrt{\frac{2K}{m_e}} = \sqrt{\frac{1.602\times10^{-16}}
{9.11\times10^{-31}}} \approx 1.3\times10^7\,\text{m/s}
$$

about $4.4\%$ of light speed. At $25\,\text{kV}$ the same arithmetic
gives $25\,\text{keV}$ and $v \approx 9.4\times10^7\,\text{m/s}$
($31\%$ of $c$), fast enough that hitting a metal target converts
the kinetic energy into X-rays: the tube's voltage *is* the photon
energy budget, one electron-volt per volt, and the whole of Stage
L's accelerators repeat this worked example at eleven more orders of
magnitude. $\blacksquare$

## Common Pitfalls

- **Reading voltage as energy.** Voltage is energy per charge; the
  energy a charge carries is $qV$, and the same voltage means
  different energy for different charges.
- **Confusing potential with potential energy.** $V$ belongs to the
  point in space; $U = qV$ belongs to a charge at that point, and
  the sign of $q$ decides the sign of $U$.
- **Adding potential like a vector.** It is a scalar: add signed
  numbers, with no components, which is why G4's bookkeeping beats
  G2's for complex distributions.
- **Believing the zero of potential is physical.** Only differences
  matter; "ground" is a chosen reference, and the same physics comes
  from any constant shift, exactly C3's potential-zero freedom.

## Cross-References

- **[C3: Potential Energy Diagrams](/course/c3-potential-energy-diagrams/)**:
  the slope rule this chapter divides by charge.
- **[G2: Coulomb's Law](/course/g2-coulombs-law/)**: the vector
  field the gradient recovers.
- **[G5: Capacitors and Dielectrics](/course/g5-capacitors-and-dielectrics/)**:
  where stored potential energy becomes a component.
- **[Stage K: Quantum Foundations](/hub/)**: the electron-volt as
  the native unit of atomic energies.
