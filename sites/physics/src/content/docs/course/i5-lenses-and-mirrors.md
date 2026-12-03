---
title: "I5: Lenses, Mirrors, and Image Formation"
description: "Alhazen's 1021 intromission theory and the camera obscura, Newton's 1668 reflecting telescope fleeing chromatic aberration, the thin-lens equation and its sign conventions, the eye's accommodation, and the Hubble mirror's 1.3-millimetre error."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-i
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
    {"name": "Stage I", "url": "https://physics.wyattau.com/course/"},
    {"name": "I5: Lenses and Mirrors", "url": "https://physics.wyattau.com/course/i5-lenses-and-mirrors/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does a converging lens do to
parallel rays? What is a virtual image? Why do older eyes need
reading glasses? Failure to answer is the signal to read closely.

**The Defect.** Lenses are taught through the thin-lens equation with
a sign convention students survive rather than understand. The
physical picture is simpler than the conventions: a lens bends rays
by refraction (I1's Snell at two surfaces), and an "image" is where
rays (or their back-projections) re-converge. The second defect is
the eye, the lens students carry everywhere and never study:
accommodation, near points, and the corrections (myopia's diverging
lenses, hyperopia's converging ones, presbyopia's inevitability)
are applied optics at its most personal.

**The One-Line Reveal.** A converging lens brings parallel rays to
its focal point, and every image is that same geometry solved for
where rays re-meet: $1/f = 1/d_o + 1/d_i$, with the sign telling you
which side the meeting is on and whether the image is real (rays
truly cross) or virtual (their back-projections do).

**History.** Ibn al-Haytham's *Book of Optics* (1021) established
that light enters the eye from objects (intromission, against the
Greek emission theory) and analysed the camera obscura; spectacles
appeared in Italy around 1286; Galileo ground his own lenses and
turned the telescope skyward in 1609, and van Leeuwenhoek's single-
bead microscopes opened the microworld. Newton's reflecting
telescope (1668) was built specifically to escape chromatic
aberration, the rainbow fringing that refraction's wavelength
dependence (I1's dispersion) gives every simple lens; achromatic
doublets (Hall 1733, Dollond 1758) later paired crown and flint
glass to cancel the dispersion. The modern cautionary tale is
Hubble's mirror: ground to a prescription whose test rig had a
1.3-millimetre spacing error, launched in 1990 with spherical
aberration, and repaired in orbit in 1993 with corrective optics,
the most expensive null test in history.

## 1. The Thin-Lens Equation and Its Signs

For a lens of focal length $f$, object distance $d_o$, image
distance $d_i$:

$$
\frac{1}{f} = \frac{1}{d_o} + \frac{1}{d_i}, \qquad
m = -\frac{d_i}{d_o}
$$

Conventions that carry the physics: $f > 0$ for converging lenses,
$f < 0$ for diverging; $d_i > 0$ places a *real* image on the far
side (rays genuinely cross, projectable on paper); $d_i < 0$ marks a
*virtual* image on the object's side (back-projected rays meeting
only in imagination, but perfectly projectable into your eye).
Objects inside a converging lens's focal length produce magnified
virtual images: the magnifying glass, whose magnification at the
near point is $1 + (25\,\text{cm})/f$. Mirrors obey the same
equation with their own signs, and the eye's cornea plus lens form
its own image on the retina, upside down as the brain has always
known.

## 2. The Human Eye, and Its Corrections

The eye's lens flexes: ciliary muscles relaxed pull it flat for
distance, squeezed round it for close work (**accommodation**). The
normal eye focuses infinity on the retina and accommodates down to a
$25\,\text{cm}$ near point. **Myopia** (eyeball too long) focuses
distant objects *before* the retina and needs diverging lenses;
**hyperopia** (too short) focuses close objects *behind* it and
needs converging ones; **presbyopia** stiffens the lens with age
until the near point drifts past arm's length, the reading-glasses
racket that eventually finds everyone. The corrections are thin-lens
algebra: place a lens that adds the eye's missing converging power
at infinity or at reading distance.

**Ponder (attempt the flip).** Attempt to explain why your retinal
image is upside down but the world looks right-side up, and what a
person wearing inverting prism glasses (the classic experiment)
experiences after a week.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The eye's lens casts an inverted image on the retina, and the brain
interprets its input consistently: "up" is defined by whatever
arrangement of retinal stimulation the body has learned to move
against. Subjects wearing inverting spectacles first see a world
flipped; after roughly a week of active adaptation, they function
in a right-side-up percept (Stratton's 1890s self-experiments,
modernized with mirrors), and removing the glasses flips them again.
The lesson: the sign convention of the retina is learned, not
wired, and the brain calibrates against action rather than against
anatomical orientation.

</div>
</details>

**Ponder (attempt Hubble's error).** Attempt to see how a
1.3-millimetre spacing error in a test rig ruined a
$2.4$-metre mirror: what the null corrector measures, how the error
propagated to the edge, and what the 1993 fix added.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The mirror was tested with a null corrector, an assembly of lenses
and a field lens positioned so that a perfect mirror returns light
to a point: any surface error shows as light where no light should
be. A spacing cap sat 1.3 mm off, the rig tested a slightly wrong
prescription, and the mirror was polished to match it: high too
much at the edge, spherical aberration of a few microns, tiny by
machinist standards and fatal to phase. Astronomers diagnosed the
shape exactly from star images in orbit, and COSTAR's corrective
mirror pairs pre-aberrated the light for the instruments; later
cameras carried corrected optics directly. The lesson is A3's:
measurement rigs are part of the experiment, and a millimetre of
fixture is worth microns of destiny.

</div>
</details>

:::note[Quick check]

1. (E) (E) An object sits $30\,\text{cm}$ from a $10\,\text{cm}$ converging
   lens. Compute the image distance, magnification, and image type.
2. (E) The same lens with the object at $5\,\text{cm}$ (inside $f$):
   compute the image distance and state the type and use.
3. (M) State the lensmaker's variables, and compute $f$ for a biconvex
   glass lens ($n = 1.5$, $R_1 = 20\,\text{cm}$, $R_2 = -20\,\text{cm}$).
4. (M) State why a diverging lens cannot form a real image from a real
   object, and what it can do in a compound system.
5. (M) Trap: "a virtual image is not real, so it cannot be photographed."
   Decide the error.
6. (M) A myope's far point is $50\,\text{cm}$. Compute the corrective
   lens power, and its type.
7. (H) A magnifier has $f = 5\,\text{cm}$. Compute its angular
   magnification used at the near point, and what limits it.
8. (H) Synthesise with I1 and I3: state which of I1's laws the lens
   surface applies twice, and which I3 limit caps the final image's
   sharpness no matter the prescription.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

Slot 1: the thin-lens equation is geometry plus the small-angle approximation.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $1/d_i = 1/10 - 1/30 = 1/15$, so $d_i = 15\,\text{cm}$ on the
far side; $m = -15/30 = -0.5$: half-size, inverted, real (projectable
on paper). The tempting shortcut is applying the thin-lens equation with signs from memory; the error is that sign conventions carry the geometry, and a flipped convention inverts the image decision. **2.** $1/d_i = 1/10 - 1/5 = -1/10$, so $d_i = -10\,\text{cm}$:
virtual, upright, magnified $m = +2$: the magnifying-glass case,
rays meeting only by back-projection, straight into the eye.
**3.** $1/f = (n-1)(1/R_1 - 1/R_2) = 0.5(1/0.20 + 1/0.20) = 5$, so
$f = 0.20\,\text{m}$: symmetry doubled the single surface's power,
the lensmaker's algebra. **4.** A diverging lens bends rays apart,
and no real object's rays can be made to cross through it: real
images need converging power somewhere, which is why telephoto
systems pair diverging elements with converging ones, the diverging
lens stretching the effective focal length between them.
**5.** Virtual images are photographed constantly: your webcam's
viewfinder, every magnifier shot, your own reflection in a mirror.
"Virtual" means rays do not cross *there*; the camera's lens re-images
the virtual object into a real photo without ceremony.
**6.** The corrective lens must put infinity's rays at the eye's far
point: $f = -50\,\text{cm}$, power $-2$ dioptres, diverging, pushing
the eye's focus back out to infinity. **7.** Magnification $= 1 +
25/5 = 6\times$ at the near point; beyond about $10\times$ simple
lenses drown in their own aberrations, which is why real microscopes
are compound and why Leeuwenhoek's beads were a dead end for power.
**8.** Each surface applies Snell's law (I1) twice per lens, the
same refraction that bends straws; and I3's diffraction limit caps
the final sharpness: the perfect prescription still blurs by
$1.22\lambda/D$, which is why grind quality has a floor and why
Hubble's fix was corrective optics, not a new prescription alone.

</div>
</details>

:::

## Worked Example: The Magnifying Glass

**Problem.** A $5\,\text{cm}$ converging lens is held so a stamp sits
$4\,\text{cm}$ from it. Compute the image distance, the linear
magnification, and the angular magnification versus viewing the
stamp unaided at the $25\,\text{cm}$ near point.

**Solution.** The image distance:

$$
\frac{1}{d_i} = \frac{1}{5} - \frac{1}{4} = -\frac{1}{20}
\quad\Rightarrow\quad d_i = -20\,\text{cm}
$$

virtual, upright, on the stamp's side. Linear magnification is
$m = -d_i/d_o = 20/4 = 5$: the image is five times larger. Angular
magnification: unaided, the stamp subtends an angle set by $25\,\text{cm}$;
with the lens, the eye views the virtual image at $20\,\text{cm}$
carrying five times the size, so the angular gain is
$(20/4) \times (25/20) = 25/4 = 6.25$, matching the near-point
formula's $1 + 25/f = 6$ to within rounding. The stamp reads at six
times the detail, paid for by the eye's accommodation working at
$20\,\text{cm}$ instead of $25$: magnification, comfort, and the
near point trade in every hand lens ever sold. $\blacksquare$

## Common Pitfalls

- **Treating the sign convention as arbitrary.** The signs encode
  which side rays cross on; flip them and virtual images masquerade
  as real ones, wrong on every subsequent calculation.
- **Confusing real with visible.** Both image types enter eyes and
  cameras; "real" means rays physically cross, which matters for
  projection and for burning paper, not for seeing.
- **Forgetting the eye's own lens.** The cornea does most of the
  focusing; spectacles merely adjust the total power, and
  prescriptions are additive in dioptres.
- **Expecting aberrations to vanish with care.** Spherical and
  chromatic aberration are built into simple surfaces; compound
  designs and mirrors (Newton's route) manage them, never erase
  them.

## Cross-References

- **[I1: Reflection and Refraction](/course/i1-reflection-refraction/)**:
  the surface law applied twice per lens.
- **[I3: Diffraction](/course/i3-diffraction-and-resolution/)**: the
  floor under every image's sharpness.
- **[I4: Polarisation](/course/i4-polarisation-the-transverse-clue/)**:
  the filters stacked in front of lenses.
- **[Stage J: Special Relativity](/hub/)**: the aether contradiction
  Fresnel's transverse wave created, and what resolved it.
