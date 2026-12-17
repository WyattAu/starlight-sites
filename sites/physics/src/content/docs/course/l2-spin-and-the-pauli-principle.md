---
title: "L2: Spin and the Pauli Principle"
description: "The anomalous Zeeman effect that refused the orbit rules, Stern and Gerlach's 1922 two spots, Pauli's exclusion principle and his two-valuedness,"
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-l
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
    {"name": "Stage L", "url": "https://physics.wyattau.com/course/"},
    {"name": "L2: Spin and Pauli", "url": "https://physics.wyattau.com/course/l2-spin-and-the-pauli-principle/"}
  ]
}
</script>

**Recall prompts.** Before reading: why does the periodic table have
two elements in the first row and eight in the second? What did
Stern and Gerlach see? Is spin literal rotation? Failure to answer
is the signal to read closely.

**The Defect.** Spin is taught as "the electron spins like a top,"
which is false as mechanics and useless as explanation, and the
exclusion principle is quoted without the statistics behind it. The
physics: spin is *intrinsic* angular momentum with no classical
analogue (no tiny ball is rotating; the surface would outrun light),
measured by Stern and Gerlach's two discrete spots, and the Pauli
principle (no two identical fermions share a state) is what builds
the periodic table, holds white dwarfs up, and makes every
inert object solid.

**The One-Line Reveal.** The electron carries half a quantum of
intrinsic angular momentum, spin $\tfrac{1}{2}\hbar$, measured in
two and only two orientations; identical fermions refuse to share
states, and shell by shell that refusal writes the periodic table,
the size of matter, and the fate of collapsed stars.

**History.** The anomalous Zeeman effect (spectral lines splitting
into patterns the Bohr-Sommerfeld rules could not count) was the
puzzle; Otto Stern and Walther Gerlach's 1922 experiment sent
silver atoms through a magnetic-field gradient expecting a
continuous smear (any orientation allowed classically) and found
*two sharp spots*: the electron's magnetic moment had exactly two
orientations in space. Wolfgang Pauli, in 1925, named the rule
("two-valuedness") that no two electrons share all quantum numbers,
explaining shells; that same year Samuel Goudsmit and George
Uhlenbeck, graduate students in Leiden, proposed that the two
values were an electron's own angular momentum, spin
$\tfrac{1}{2}\hbar$. Pauli initially opposed the idea, and Lorentz
showed the classical rotating-ball picture demanded surface speeds
beyond light; the resolution (Dirac's 1928 relativistic equation)
made spin a quantum-relativistic property with no classical
picture at all. The exclusion principle's deep form is
statistics: fermions (half-integer spin) antisymmetrize their
states, which is why matter has volume.

## 1. Spin: Intrinsic, Quantized, Real

Spin is angular momentum an electron owns regardless of position or
motion, magnitude $\sqrt{3}/2\,\hbar$ with measured components of
$\pm\tfrac{1}{2}\hbar$ along any axis. Stern-Gerlach's two spots
are the measurement: a gradient of magnetic field sorts the two
spin orientations into two beams, no smear. Spin couples to
magnetic fields, which is why it carries a magnetic moment (E1's
torsional oscillator and L3's NMR both live on this), and it is
half-integer, which forces fermion statistics. The classical
picture fails twice: a spinning ball's surface exceeds light speed
by a factor far past ten, and rotating the apparatus by
$360^\circ$ returns the electron's state with a *minus* sign,
needing $720^\circ$ to be sure, a fact no top shares.

## 2. Pauli, Shells, and the Periodic Table

**Pauli exclusion:** no two identical fermions occupy the same
quantum state. Hydrogen's ground state (one spatial state, two spin
options) holds exactly two electrons: helium is full, chemically
inert, and the table's first period closes. Lithium's third
electron must start the $n = 2$ shell (eight slots: $2s$ plus three
$2p$ orbitals, two spins each), and the shells fill outward: two,
eight, eight, eighteen, the noble gases standing at the closed
rows. The same principle at cosmic scale is **degeneracy
pressure**: squeeze fermions into too-small spaces and the
uncertainty principle's kinetic bill (K5) rises without any force
opposing, which holds white dwarfs against collapse and, at higher
density, forms neutron stars: matter's last walls are symmetry,
not stone.

**Ponder (attempt the two spots).** Attempt the classical
prediction for Stern-Gerlach: a beam of atoms with *any* orientation
of magnetic moment passing a gradient. What pattern lands, and what
pattern did the screen show? Then attempt the quantum answer.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Classically: magnetic moments pointing at random angles deflect
continuously, so the screen shows a smear from maximum deflection
to minimum. The screen showed two round spots, full deflection up
or down, nothing between: space quantization, the electron's spin
component taking exactly $\pm\tfrac{1}{2}\hbar$. The quantum
answer: spin-$\tfrac{1}{2}$ states have two possible measurements
along any axis, and the gradient is measuring, not pushing. The
experiment ran *after* the theory expected discreteness but
*before* spin was proposed, and the two spots were the data that
made "two-valuedness" respectable enough for Pauli to accept the
spin idea he had at first rejected.

</div>
</details>

**Ponder (attempt the table).** Attempt to build the periodic
table's first three periods from shells alone: two electrons per
orbital, orbitals per shell $2n^2$ worth, and predict the noble
gases' positions. Then attempt neon's eight slots and decide why
chemistry repeats by row.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Shell $n$ holds $2n^2$ electrons: $2$ in $n = 1$, $8$ in $n = 2$,
$18$ in $n = 3$, with subshell energies ordering the fills. Noble
gases stand where shells close: helium at $2$, neon at $10$
($2 + 8$), argon at $18$. Chemistry repeats by row because the
*outer* electrons decide bonding, and closed shells are chemically
inert: one outer electron (alkalis) is eager to leave, one short of
closed (halogens) is eager to take. The whole table is Pauli's
arithmetic plus energy ordering: no force law needed for the
architecture, only symmetry and shells.

</div>
</details>

The trap is assuming the naive reading suffices: the mistake is treating a surface-level answer as the mechanism. The naive reading is the trap: the mistake is assuming the obvious answer survives the standard's scrutiny.
:::note[Quick check]

1. (E) State the electron's spin magnitude and its measured components,
   and what Stern-Gerlach displayed.
2. (E) Compute the classical spinning-ball surface speed for a
   $2.8\times10^{-15}\,\text{m}$ electron carrying $\hbar/2$
   angular momentum, and decide what the number means.
3. (M) State Pauli's principle, and give the two spin slots of the $1s$
   orbital as its first application.
4. (M) Shell arithmetic: compute the capacities of $n = 1, 2, 3$ shells,
   and the noble-gas totals.
5. (M) Trap: "Pauli exclusion is a repulsive force keeping electrons
   apart." Decide what it actually is, and what holds white dwarfs
   up.
6. (M) Decide why two electrons in the same orbital must have opposite
   spins, and what quantum numbers distinguish them.
7. (H) Explain what degeneracy pressure is, computing nothing: one
   sentence from K5's confinement energy.
8. (H) Synthesise with L1 and K5: state which quantum numbers L1's
   treatment already had, what spin adds, and which K5 principle
   the degeneracy pressure of white dwarfs cashes.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 5: the 720-degree return distinguishes spin from rotation; ask what top can claim that. Slot 8: the degeneracy pressure is the kinetic energy of confinement, not a force between electrons.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Magnitude $\sqrt{3}\,\hbar/2$, measured components
$\pm\hbar/2$ along any axis; Stern-Gerlach's two spots were the
display, space quantization on a screen. The tempting shortcut is reading spin as literal rotation; the mistake is that spin-1/2 needs two full turns, and no classical rotation reproduces the statistics the Pauli principle encodes.
**2.** $v = \omega r$ with $\omega = (\hbar/2)/I$ and
$I = \tfrac{2}{5}mr^2$: $v = (\hbar/2)(2/5) \times 1/(mr^2) \times
r = \hbar/(5mr) = 1.055\times10^{-34}/(5 \times 9.11\times10^{-31}
\times 2.8\times10^{-15}) \approx 8\times10^9\,\text{m/s}$: twenty
times light speed, the number that kills the ball and announces a
quantum property with no classical model.
**3.** No two identical fermions share a complete quantum state;
the $1s$ orbital's two slots are $(n=1, l=0, m=0, s=+\tfrac{1}{2})$
and $(n=1, l=0, m=0, s=-\tfrac{1}{2})$, differing only in spin:
helium's two electrons, Pauli's first application.
**4.** Capacities $2$, $8$, $18$; noble-gas totals $2$, $10$, $28$
with subshell ordering making observed closures at $2$, $10$, and
$18$: the periods' arithmetic, electron by electron.
**5.** It is not a force: it is a symmetry requirement (fermion
states must antisymmetrize, making double occupancy amplitude
zero). White dwarfs stand on degeneracy pressure, the kinetic bill
of squeezing fermions, which no force opposes because no force is
needed: confinement charges, gravity pays.
**6.** Same orbital means same $n, l, m$; the Pauli principle
leaves exactly one quantum number to differ, the spin, so the pair
must be $\pm\tfrac{1}{2}$: two per orbital, three axes of the
$p$ orbitals, eight per shell's second row.
**7.** Degeneracy pressure is the K5 confinement cost: pack
fermions closer and each wavefunction's $\Delta x$ shrinks, so
$\Delta p$ and the kinetic energy rise with no counter-force,
purely from wave arithmetic plus exclusion.
**8.** L1 had $n$ (and by 1926's refinements, $l$ and $m$); spin
adds the fourth number and the exclusion that fills shells in
order; white dwarfs cash K5's confinement-energy currency at
stellar density: the atom's lesson repeated at a star's gravity.

The trap is modelling spin as a classical ball's rotation: the error
is that the model demands surface speeds beyond light and misses the
two-turn return of spin-1/2, and calling exclusion a repulsive force
cannot explain white dwarfs, which stand on degeneracy pressure
instead.

</div>
</details>

:::

## Worked Example: The First Three Periods

**Problem.** Build the electron configurations of hydrogen through
argon, using shells ($1s$; then $2s, 2p$; then $3s, 3p$), Pauli's
two per orbital, and Hund's rule (maximise parallel spins within a
subshell). Predict nitrogen's and neon's electron counts and
chemical characters, and decide what argon's closed shell implies.

**Solution.** $1s$ holds two: helium closed. The $n = 2$ shell holds
eight ($2s^2 2p^6$): lithium ($1s^2 2s^1$) starts it eager to lose
one electron; nitrogen ($1s^2 2s^2 2p^3$) has three parallel spins
in three separate $p$ orbitals (Hund), half-filled and notably
stable; neon ($1s^2 2s^2 2p^6$) closes the shell: inert, and the
end of the second period. Argon ($3s^2 3p^6$ over the neon core)
closes the third row: $18$ electrons, inert again. The table's
period-2 repetition is now arithmetic: alkali metals are one
electron past a closed shell, halogens one short, and the columns
recur because the outer-shell occupancy recurs, Pauli's exclusion
sorting electrons into seats and chemistry reading the seating
chart. Every line of this worked example is exclusion plus energy
ordering, and the periodic table is the output. $\blacksquare$

## Common Pitfalls

- **Picturing spin as rotation.** No surface, no ball, no classical
  model: spin is intrinsic angular momentum, and the $720^\circ$
  return is the give-away that no top behaves so.
- **Calling exclusion a force.** It is a symmetry constraint;
  degeneracy pressure is its energy consequence, and no repulsion
  term exists in the Hamiltonian.
- **Forgetting bosons.** Integer-spin particles (photons, helium-4
  atoms) *condense* into shared states, the opposite statistics
  that runs lasers and superfluids (Stage N).
- **Skipping Hund's rule in configurations.** Electrons enter
  $p$ orbitals singly with parallel spins before pairing: ignoring
  this mispredicts magnetism and the chromium table's oddities.

## Cross-References

- **[L1: The Hydrogen Atom](/course/l1-the-hydrogen-atom/)**: the
  quantum numbers spin completes.
- **[K5: The Uncertainty Principle](/course/k5-the-uncertainty-principle/)**:
  the confinement energy degeneracy pressure cashes.
- **[E2: Resonance](/course/e2-damping-and-resonance/)**: the
  magnetic moments behind NMR's frequencies.
- **[Stage N: Condensed Matter](/hub/)**: the statistics that build
  metals, magnets, and superfluids.
