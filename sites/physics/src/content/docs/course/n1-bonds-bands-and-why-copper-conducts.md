---
title: "N1: Bonds, Bands, and Why Copper Conducts"
description: "Drude's 1900 classical electron gas and its instructive failures, Bloch's 1928 waves in periodic lattices, the bands that split from atomic levels as atoms crowd together, and the filled-versus-partial distinction that makes copper a metal and diamond a rock."
date: 2026-12-01T00:00:00+00:00
tags:
  - physics
  - course
  - stage-n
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
    {"name": "Stage N", "url": "https://physics.wyattau.com/course/"},
    {"name": "N1: Bonds and Bands", "url": "https://physics.wyattau.com/course/n1-bonds-bands-and-why-copper-conducts/"}
  ]
}
</script>

**Recall prompts.** Before reading: why does copper conduct and glass
not, when both contain oceans of electrons? What is a band? What
does the Fermi energy (M4) do in a solid? Failure to answer is the
signal to read closely.

**The Defect.** Metals are explained as "electron gases," which is
half a theory with a famous failure list. Drude's 1900 classical
gas got Ohm's law and the Wiedemann-Franz law (conductivity's ratio
to heat conductivity) right and got metals' heat capacity wrong by
a factor of a thousand, because it forgot that electrons are
fermions (L2's exclusion fills a Fermi sea whose only movers are
the M4 tail). The second defect: bands are drawn without their
origin, which is arithmetic: $N$ atoms bring $N$ atomic levels,
level spacing shrinks as the atoms crowd, and the levels smear into
*bands*, with filled bands unable to conduct and partially filled
bands conducting freely.

**The One-Line Reveal.** Crowding atoms splits each atomic level
into a band of $N$ closely spaced levels; a band completely filled
with paired electrons cannot conduct (nowhere to go), a partially
filled band conducts at Fermi speed, and the gap between bands is
why diamond is a rock, silicon is a semiconductor, and copper is a
wire.

**History.** Paul Drude applied Maxwell's kinetic theory to metals
in 1900, treating electrons as a classical gas: Ohm's law emerged,
the ratio of electrical to thermal conductivity (Wiedemann-Franz)
matched experiment within $10\%$, and the specific heat prediction
failed spectacularly (metals' electrons contributed almost nothing,
against the classical $3kT/2$ per electron). The failures waited
for quantum mechanics: Sommerfeld's 1927 revision imposed Fermi
statistics (M4's sea), solving the heat capacity instantly, and
Felix Bloch's 1928 theorem described electron waves in periodic
lattices (Bloch waves, plane waves modulated by the lattice's
periodicity). Alan Wilson's 1931 band theory classified conductors,
semiconductors, and insulators by filling and gap, and the
transistor's 1947 invention (N2) grew directly from Wilson's
classification.

## 1. Bonds First: Ionic, Covalent, Metallic

Solids hold together by three bond families. **Ionic** (salt):
electrons transfer, ions attract electrostatically (G2's law
through the lattice), brittle and high-melting. **Covalent**
(diamond, silicon): electrons shared between neighbours, bonds
directional and strong, the crystal an extended molecule. **Metallic**
(copper): the valence electrons detach and roam, leaving ion cores
in a shared sea; the bond is nondirectional, which is why metals
bend rather than shatter, and the sea *is* the conductor. Van der
Waals bonding (M5's liquid crystals, graphite's layers) holds
neutral bodies by induced dipoles, weakest of the four.

## 2. Bands: Where the Levels Went

Bring $N$ atoms together and each atom's discrete level splits $N$
ways by the Pauli principle (L2: no two electrons share a state).
At solid-state spacing ($2$-$3\,\text{Å}$), the splittings are so
dense that each atomic level becomes a continuous **band**, with
gaps between bands where no states exist. Filling order: each band
holds $2N$ electrons (two spins per level). **Metals** have a
partially filled band (copper's $4s$ band is half-full): electrons
at the Fermi surface can absorb any small energy and move, so a
field accelerates them and current flows. **Insulators** have a
filled band separated from the next band by a large gap (glass:
about $9\,\text{eV}$): thermal energies cannot promote electrons,
and the filled band cannot carry net current by symmetry. **Semiconductors**
are small-gap insulators (silicon: $1.1\,\text{eV}$), where
thermal excitation across the gap is rare but nonzero, and N2
controls it by doping.

**Ponder (attempt Drude's ledger).** Attempt Drude's classical
ledger honestly: list the model's three successes and three
failures, and decide which failure the Fermi sea fixed and how.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Successes: Ohm's law with a sensible relaxation time; the
Wiedemann-Franz ratio within ten per cent; the qualitative response
to fields. Failures: electron heat capacity predicted at
$\tfrac{3}{2}kT$ per electron (a thousand times too big);
electronic mean free paths demanded (classically) absurd hundreds
of lattice spacings; and sign puzzles in the Hall effect. Sommerfeld's
fix: electrons fill a Fermi sea (M4), so only the $\sim 1\%$ within
$kT$ of the Fermi energy participate, killing the heat capacity
excess, and the Fermi velocity (not thermal velocity) sets the
transport, dissolving the mean-free-path puzzle: the classical
model was right about collisions and wrong about who was moving.

</div>
</details>

**Ponder (attempt the bands).** Attempt to see the band's birth: two
hydrogen atoms bring two $1s$ levels that split into bonding and
antibonding (C3's well, doubled); four atoms split four ways. Extrapolate
to $10^{23}$ atoms and decide what happens to the spacing and the
bands.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Two atoms: two levels split by the interaction, bonding lower,
antibonding higher. $N$ atoms: $N$ levels spread across the same
total energy range, spacing $\propto 1/N$, so at $10^{23}$ atoms
the spacing is $10^{-23}$ of the band width, far below any
resolvable energy: a continuum, a band. K4's two-level ponder
(1.2 Å argon, 27 cm^-1) is the $N = 2$ case; the solid is the same
arithmetic with $10^{23}$ atoms, and the band's width measures the
overlap while the gap measures the isolation: chemistry grown
continuous by repetition.

</div>
</details>

:::note[Quick check]

1. (E) (E) State the three bond families and their representative solids.
2. (E) Compute the density of states argument: how many electron states
   fit in copper's $4s$ band if copper has $10^{23}$ atoms, and how
   many conduction electrons it has.
3. (M) State why a completely filled band carries no net current, from
   the symmetry of filled states.
4. (M) Compute the band gap of silicon in joules, and the wavelength of
   the photon that can promote an electron across it.
5. (M) Trap: "metals conduct because their electrons are free, while
   insulators have none." Decide the error and the correct
   distinction.
6. (M) Compute copper's Fermi velocity from $E_F = 7\,\text{eV}$
   (M4), and compare with drift velocity (H1).
7. (H) Decide why diamond is transparent and silicon is opaque, from
   the gap and visible light's energy.
8. (H) Synthesise with M4 and L2: state what the Fermi sea owes to the
   Pauli principle, and why only the $kT$-tail near $E_F$
   participates in conduction.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: bands come from splitting atomic levels as atoms crowd together.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Ionic (NaCl), covalent (diamond, silicon), metallic (copper),
with van der Waals as the fourth, weakest family (graphite layers,
M5's liquid crystals). The tempting shortcut is reading conduction from atom count; the error is that band structure, not electron number alone, decides, and a half-filled band is what makes copper a conductor.
**2.** One $4s$ level per atom gives $10^{23}$ levels, $2\times
10^{23}$ electron slots; copper contributes one conduction electron
per atom: $10^{23}$ electrons in $2\times10^{23}$ slots, a half-
filled band, the metal's fingerprint.
**3.** In a filled band every state pairs with a state of opposite
velocity ($\pm k$), so for every electron moving right another
moves left: net current zero, and no small field can change that
because there are no empty states to redistribute into.
**4.** Silicon's gap $1.1\,\text{eV} \approx 1.76\times10^{-19}\,
\text{J}$; the promoting photon needs $\lambda \le hc/E \approx
1.1\,\mu\text{m}$: infrared and shorter wavelengths are absorbed,
visible light partially penetrates (silicon's faint red sheen).
**5.** Both classes have oceans of electrons; the difference is
band filling. Metals: partially filled band, states available at
the Fermi surface. Insulators: full bands plus a gap too wide for
thermal promotion: availability, not abundance.
**6.** $v_F = \sqrt{2E_F/m} = \sqrt{2 \times 7 \times 1.6\times
10^{-19}/9.11\times10^{-31}} \approx 1.6\times10^6\,\text{m/s}$,
against drift's $0.7\,\text{mm/s}$: the sea ripples at Fermi speed
while the current crawls, two speeds for two questions.
**7.** Diamond's gap $5.5\,\text{eV}$ exceeds visible photons'
$1.8$-$3.1\,\text{eV}$, so visible light cannot promote electrons
and passes through: transparent. Silicon's $1.1\,\text{eV}$ is
below visible, so visible photons promote electrons and are
absorbed: opaque. Transparency is band-gap arithmetic, which is
why glass (like diamond) is an oxide with a wide gap.
**8.** The Fermi sea is Pauli's sea: two electrons per level,
climbing to $E_F$ (L2's arithmetic at $10^{23}$ scale). Conduction
involves only electrons within $kT \approx 0.025\,\text{eV}$ of
$E_F$, one part in $250$ at room temperature: M4's tail is who
moves, and the sea's depth is why metals' heat capacity looked
classically impossible (Drude's error).

</div>
</details>

:::

## Worked Example: Why Diamond Sparkles and Silicon Doesn't

**Problem.** Diamond's band gap is $5.5\,\text{eV}$; silicon's is
$1.1\,\text{eV}$. Compute each against the visible spectrum's
photon energies ($1.8$ to $3.1\,\text{eV}$), state what fraction of
visible light each absorbs, and decide why jewellery and solar
cells chose different stones.

**Solution.** Diamond: every visible photon carries less than
$5.5\,\text{eV}$, so none can promote an electron across the gap;
visible light passes without absorption, and only ultraviolet
($\lambda < 225\,\text{nm}$) is stopped. The crystal is transparent,
and its sparkle is all refraction (I1's high index, $n = 2.4$,
giving a $24.4^\circ$ critical angle and total internal
reflection's glitter). Silicon: every visible photon exceeds
$1.1\,\text{eV}$, so all visible light is absorbed promoting
electrons, and only infrared passes. The crystal is opaque, and the
same absorption makes it a solar cell: photons above the gap
generate electron-hole pairs that the junction collects. One
number, $E_g$, separates a gemstone from a power plant: jewellery
wants the wide gap (transparency), photovoltaics want the narrow
one (absorption), and the band's edge is where each material's
optical career is decided. $\blacksquare$

## Common Pitfalls

- **Explaining conductivity by "free electrons" alone.** The sea is
  everywhere; conduction needs an *unfilled band*, and the
  availability of empty states at the Fermi surface is the metal's
  actual credential.
- **Forgetting Pauli in the solid.** The $N$-fold level splitting is
  exclusion's demand: without it, all electrons would sit in one
  level and no bands would form.
- **Confusing band gap with bond strength.** Diamond's gap is about
  electronic excitation; its hardness is covalent bond geometry.
  The same crystal can be hard, transparent, and an insulator for
  three separate reasons.
- **Applying the free-electron model everywhere.** It works for
  simple metals; semiconductors' doped bands, transition metals'
  $d$-bands, and every real band structure need Bloch's periodic
  potential, and the corrections are N2's subject.

## Cross-References

- **[M4: Quantum Statistics](/course/m4-quantum-statistics/)**: the
  Fermi sea and its tail.
- **[L2: Spin and Pauli](/course/l2-spin-and-the-pauli-principle/)**:
  the exclusion that splits the levels.
- **[I1: Reflection and Refraction](/course/i1-reflection-refraction/)**:
  the optics the gap decides.
- **[N2: Semiconductors](/course/n2-semiconductors-and-the-band-gap/)**:
  the gap, engineered.
