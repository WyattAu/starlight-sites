---

date: 2026-07-23T21:57:32+01:00
title: "Electromagnetic Waves -- Electromagnetism"
tags:
  - Physics
  - University
description: "In free space (, ), take the curl of Faraday' s law: Comprehensive educational content coverage with definitions, worked examples, and practice"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "3 Electromagnetism", "url": "https://physics.wyattau.com/3-electromagnetism"}, {"name": "5_electromagnetic Waves", "url": "https://physics.wyattau.com/3-electromagnetism/electromagnetic-waves"}]
}
</script>

**History.** Maxwell died in 1879, eight years before anyone demonstrated that his predicted waves existed. Heinrich Hertz's 1887-88 experiments, an oscillator discharging across a spark gap and a loop detector across the room, produced standing waves in his laboratory, measured their wavelength, and showed their speed matched light's. Asked what use the discovery was, Hertz reportedly answered that it was probably of no use whatsoever; Guglielmo Marconi began radio transmissions eight years later. The waves' polarisation, which Hertz confirmed with wire-grid experiments, settled the older question Fresnel had raised for light: they are transverse, exactly as the equations demand.

### 5.1 The Wave Equation

In free space ($\rho = 0$, $\mathbf{J} = \mathbf{0}$), take the curl of Faraday's law:

$$
\nabla \times (\nabla \times \mathbf{E}) = -\frac{\partial}{\partial t}(\nabla \times \mathbf{B}) = -\mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
$$

Using the identity
$\nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E}$
and $\nabla \cdot \mathbf{E} = 0$:

$$
\nabla^2 \mathbf{E} = \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
$$

Similarly: $\nabla^2 \mathbf{B} = \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}$.

These are **wave equations** with wave speed
$c = 1/\sqrt{\mu_0 \varepsilon_0} \approx 3 \times 10^8$ m/s.

**Ponder (attempt the transversality).** That light is transverse was an experimental fact for fifty years before Maxwell. Attempt to derive it instead: take a plane wave $\mathbf{E} = \mathbf{E}_0 e^{i(\mathbf{k} \cdot \mathbf{r} - \omega t)}$ and apply $\nabla \cdot \mathbf{E} = 0$ to it. What does the computation forbid, and why is the absence of magnetic charge the deeper reason?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The derivatives turn $\nabla \cdot \mathbf{E} = 0$ into $i\mathbf{k} \cdot \mathbf{E}_0 = 0$: the field is perpendicular to its own propagation direction, with no freedom left. A longitudinal electric wave would need field lines beginning and ending along the direction of travel, which requires charge density in the wave; with $\rho = 0$ there is nothing to end on. Transversality is not an extra fact: it is [Gauss's law](/glossary/) wearing a travelling-wave costume.

</div>
</details>

### 5.2 Properties of EM Waves

**Theorem 5.1.** Electromagnetic waves in free space are:

1. **Transverse**: $\mathbf{E}$ and $\mathbf{B}$ are perpendicular to the direction of propagation.
2. **Mutually perpendicular**: $\mathbf{E} \perp \mathbf{B}$.
3. **In phase**: $E = cB$ at every point.
4. **Linearly polarised** (; other polarisations are superpositions).

**Energy.** The energy density of an EM wave is $u = \frac{1}{2}(\varepsilon_0 E^2 + B^2/\mu_0)$.

The **Poynting vector** $\mathbf{S} = \frac{1}{\mu_0}\mathbf{E} \times \mathbf{B}$ represents the
energy Flux ([power](/glossary/) per unit area).

### 5.3 Worked Example

**Problem.** Show that $\mathbf{E} = E_0 \cos(kz - \omega t)\,\hat{\mathbf{x}}$ satisfies the wave
Equation and find the associated $\mathbf{B}$ field.

_Solution._
$\nabla^2 \mathbf{E} = \frac{\partial^2 E_x}{\partial z^2}\hat{\mathbf{x}} = -k^2 E_0 \cos(kz - \omega t)\,\hat{\mathbf{x}}$.

$\frac{\partial^2 \mathbf{E}}{\partial t^2} = -\omega^2 E_0 \cos(kz - \omega t)\,\hat{\mathbf{x}}$.

The wave equation requires $k^2 = \mu_0 \varepsilon_0 \omega^2$ I.e., $\omega/k = c$.

From Faraday's law: $\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$.

$(\nabla \times \mathbf{E})_y = -\frac{\partial E_x}{\partial z} = k E_0 \sin(kz - \omega t)$

$\frac{\partial B_y}{\partial t} = -k E_0 \sin(kz - \omega t) \implies B_y = \frac{k}{\omega} E_0 \cos(kz - \omega t) = \frac{E_0}{c}\cos(kz - \omega t)$

So $\mathbf{B} = \frac{E_0}{c}\cos(kz - \omega t)\,\hat{\mathbf{y}}$. $\blacksquare$

**Ponder (attempt the energy route).** A [capacitor](/glossary/) charges up between parallel plates. Attempt to track where its stored energy physically enters: through the wires that connect it, or somewhere else? Compute the Poynting vector $\mathbf{S} = \mathbf{E} \times \mathbf{B}/\mu_0$ between the plates while $\mathbf{E}$ is growing, and give its direction.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Between the plates $\mathbf{E}$ points across the gap, and the [displacement](/glossary/) current gives an azimuthal $\mathbf{B}$, so $\mathbf{S} \propto \mathbf{E} \times \mathbf{B}$ points radially inward: energy flows in through the open sides of the gap, not down the wires. The same analysis around a current-carrying wire shows energy flowing into the copper from the fields outside it: conductors guide the fields; the fields carry the energy. Poynting's theorem is the bookkeeping that makes this precise.

</div>
</details>

### 5.4 Poynting's Theorem and Energy Conservation

Poynting's theorem is the statement of energy conservation for electromagnetic fields.

**Derivation.** Start with the two Maxwell equations containing time derivatives:

$$
\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \quad \nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}
$$

Compute $\mathbf{B} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{B})$:

$$
\mathbf{B} \cdot (\nabla \times \mathbf{E}) = -\mathbf{B} \cdot \frac{\partial \mathbf{B}}{\partial t} = -\frac{\partial}{\partial t}\left(\frac{B^2}{2}\right)
$$

$$
-\mathbf{E} \cdot (\nabla \times \mathbf{B}) = -\mu_0 \mathbf{E} \cdot \mathbf{J} - \mu_0 \varepsilon_0 \mathbf{E} \cdot \frac{\partial \mathbf{E}}{\partial t} = -\mu_0 \mathbf{E} \cdot \mathbf{J} - \frac{\partial}{\partial t}\left(\frac{\varepsilon_0 E^2}{2}\right)
$$

Using the vector identity
$\nabla \cdot (\mathbf{E} \times \mathbf{B}) = \mathbf{B} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{B})$:

$$
\nabla \cdot (\mathbf{E} \times \mathbf{B}) = -\mu_0 \mathbf{J} \cdot \mathbf{E} - \mu_0 \varepsilon_0 \frac{\partial}{\partial t}\left(\frac{E^2}{2}\right) - \frac{\partial}{\partial t}\left(\frac{B^2}{2}\right)
$$

Dividing by $\mu_0$ and rearranging:

$$
\boxed{-\nabla \cdot \mathbf{S} = \mathbf{J} \cdot \mathbf{E} + \frac{\partial u}{\partial t}}
$$

Where $\mathbf{S} = \frac{1}{\mu_0}\mathbf{E} \times \mathbf{B}$ is the Poynting vector and
$u = \frac{1}{2}\left(\varepsilon_0 E^2 + \frac{B^2}{\mu_0}\right)$ is the energy density.

**Interpretation:** The rate of energy leaving a volume equals the [work](/glossary/) done on charges plus The
rate of increase of field energy. In integral form:

$$
-\oint_S \mathbf{S} \cdot d\mathbf{A} = \frac{d}{dt}\int_V u\,dV + \int_V \mathbf{J} \cdot \mathbf{E}\,dV
$$

### 5.5 EM Wave Propagation: Worked Examples

**Intensity.** For a plane wave, the time-averaged Poynting vector is:

$$
\langle\mathbf{S}\rangle = \frac{E_0^2}{2\mu_0 c}\,\hat{\mathbf{k}} = \frac{1}{2}\varepsilon_0 c E_0^2\,\hat{\mathbf{k}}
$$

<details>
<summary>Example: Radiation pressure</summary>

A plane wave normally incident on a perfectly absorbing surface exerts a radiation pressure. The
[momentum](/glossary/) flux of the wave is $\langle S \rangle/c$ per unit area, so:

$$
P_{\mathrm{abs} = \frac{\langle S \rangle}{c} = \frac{\varepsilon_0 E_0^2}{2}}
$$

For a perfectly reflecting surface, the momentum transfer is doubled:

$$
P_{\mathrm{ref} = \frac{2\langle S \rangle}{c} = \varepsilon_0 E_0^2}
$$

A 1 kW/m$^2$ beam (like sunlight near Earth) exerts a pressure of about $3.3\ \mu$ Pa on a Perfect
absorber. $\blacksquare$

</details>

<details>
<summary>Example: Polarization of EM waves</summary>

**Linear polarization.** $\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}}$. The field
Oscillates in a fixed direction.

**Circular polarization.** Two orthogonal linear polarizations with a phase difference of $\pi/2$:

$$
\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}} \pm E_0\sin(kz - \omega t)\,\hat{\mathbf{y}}
$$

The tip of $\mathbf{E}$ traces a circle. The $+$ sign gives left-circular polarization (LCP) and the
$-$ sign gives right-circular polarization (RCP).

**Elliptical polarization.** The general case with arbitrary amplitudes and phase:

$$
\mathbf{E} = E_{0x}\cos(kz - \omega t)\,\hat{\mathbf{x}} + E_{0y}\cos(kz - \omega t + \delta)\,\hat{\mathbf{y}}
$$

$\blacksquare$

</details>

### 5.6 EM Waves in Conductors

In a conductor with conductivity $\sigma$ [Ohm's law](/glossary/) gives $\mathbf{J} = \sigma\mathbf{E}$.
Substituting into the Ampere-Maxwell law:

$$
\nabla \times \mathbf{B} = \mu_0\sigma\mathbf{E} + \mu_0\varepsilon_0\frac{\partial \mathbf{E}}{\partial t}
$$

For a monochromatic wave $\mathbf{E} = \mathbf{E}_0\,e^{-i\omega t}$ This leads to a complex Wave
number:

$$
\tilde{k}^2 = \mu_0\varepsilon_0\omega^2 + i\mu_0\sigma\omega
$$

Writing $\tilde{k} = k + i\kappa$ where $k$ is the real part (wave number) and $\kappa$ is the
Imaginary part (attenuation constant):

$$
\mathbf{E}(z,t) = \mathbf{E}_0\,e^{-\kappa z}\cos(kz - \omega t)
$$

The field decays exponentially. The **skin depth** is the distance over which the amplitude Falls by
a factor of $1/e$:

$$
\delta = \frac{1}{\kappa}
$$

For a good conductor ($\sigma \gg \varepsilon_0\omega$):

$$
\delta = \sqrt{\frac{2}{\mu_0\sigma\omega}}
$$

<details>
<summary>Example: Skin depth in copper at 60 Hz and 1 MHz</summary>

Copper: $\sigma = 5.96 \times 10^7$ S/m, $\mu_r \approx 1$.

At $f = 60$ Hz ($\omega = 2\pi \times 60$ rad/s):

$$
\delta = \sqrt{\frac{2}{4\pi \times 10^{-7} \times 5.96 \times 10^7 \times 2\pi \times 60}} \approx 8.5\ \mathrm{mm}
$$

At $f = 1$ MHz ($\omega = 2\pi \times 10^6$ rad/s):

$$
\delta = \sqrt{\frac{2}{4\pi \times 10^{-7} \times 5.96 \times 10^7 \times 2\pi \times 10^6}} \approx 65\ \mu\mathrm{m}
$$

The skin depth decreases as $1/\sqrt{f}$ So higher-frequency signals are confined to thinner Surface
layers. $\blacksquare$

</details>

### 5.7 Waveguides

Electromagnetic waves can be guided by hollow conducting pipes (waveguides). Consider a Rectangular
waveguide with dimensions $a$ (width) and $b$ (height).

**TE modes** (transverse electric, $E_z = 0$, $B_z \neq 0$). The lowest-order mode is
$\mathrm{TE_}{10}$ With fields:

$$
E_y = E_0 \sin\!\left(\frac{\pi x}{a}\right)\cos(k_g z - \omega t)
$$

$$
B_x = -\frac{k_g}{\omega}E_0 \sin\!\left(\frac{\pi x}{a}\right)\cos(k_g z - \omega t)
$$

$$
B_z = \frac{\pi}{\omega a}E_0 \cos\!\left(\frac{\pi x}{a}\right)\sin(k_g z - \omega t)
$$

Where the **guide wave number** is $k_g = \sqrt{(\omega/c)^2 - (\pi/a)^2}$.

**Cutoff frequency.** Waves propagate only when $\omega \gt \omega_c$ where:

$$
\omega_{c,mn} = c\pi\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}
$$

For the $\mathrm{TE_}{10}$ mode: $f_c = \frac{c}{2a}$.

**Phase and group velocities.** In a waveguide, the phase [velocity](/glossary/) exceeds $c$:

$$
v_p = \frac{\omega}{k_g} = \frac{c}{\sqrt{1 - (\omega_c/\omega)^2}} \gt c
$$

The group velocity (signal velocity) is less than $c$:

$$
v_g = \frac{d\omega}{dk_g} = c\sqrt{1 - (\omega_c/\omega)^2} \lt c
$$

They satisfy $v_p\,v_g = c^2$.

:::caution
[special relativity](/glossary/). No information or energy travels faster than $c$; the signal velocity is the
group velocity $v_g \lt c$. The phase velocity is the speed of the wave crests, which is a purely
Kinematic quantity.

### 5.8 Electric Dipole Radiation

An oscillating electric dipole is the simplest source of electromagnetic radiation.

Consider a dipole $\mathbf{p}(t) = p_0\cos(\omega t)\,\hat{\mathbf{z}}$. In the **radiation zone**
($r \gg \lambda$), the fields are:

$$
\mathbf{E} = -\frac{\mu_0 p_0 \omega^2}{4\pi}\frac{\sin\theta}{r}\cos[\omega(t - r/c)]\,\hat{\boldsymbol{\theta}}
$$

$$
\mathbf{B} = -\frac{\mu_0 p_0 \omega^2}{4\pi c}\frac{\sin\theta}{r}\cos[\omega(t - r/c)]\,\hat{\boldsymbol{\phi}}
$$

The fields fall off as $1/r$ (not $1/r^2$ as for static fields), which is characteristic of
Radiation.

**Radiation pattern.** The intensity varies as $\sin^2\theta$ With maximum radiation in the
Equatorial plane ($\theta = \pi/2$) and zero along the dipole axis ($\theta = 0, \pi$).

**Total radiated power.** Integrating the Poynting vector over a sphere:

$$
P = \frac{\mu_0 p_0^2 \omega^4}{12\pi c}
$$

**Larmor formula.** For a point charge $q$ undergoing [acceleration](/glossary/) $a$:

$$
P = \frac{q^2 a^2}{6\pi\varepsilon_0 c^3}
$$

This is the non-relativistic limit and is valid whenever $v \ll c$.

<details>
<summary>Derivation: Power radiated by an oscillating dipole</summary>

The time-averaged Poynting vector magnitude in the radiation zone:

$$
\langle S \rangle = \frac{1}{2\mu_0}\lvert E_\theta\rvert\,\lvert B_\phi\rvert = \frac{\mu_0 p_0^2\omega^4}{32\pi^2 c}\frac{\sin^2\theta}{r^2}
$$

The total power through a sphere of radius $r$:

$$
P = \int_0^{2\pi}\!\!\int_0^\pi \langle S \rangle\, r^2\sin\theta\,d\theta\,d\phi = \frac{\mu_0 p_0^2\omega^4}{32\pi^2 c} \cdot 2\pi \int_0^\pi \sin^3\theta\,d\theta
$$

Using $\int_0^\pi \sin^3\theta\,d\theta = 4/3$:

$$
P = \frac{\mu_0 p_0^2\omega^4}{32\pi^2 c} \cdot 2\pi \cdot \frac{4}{3} = \frac{\mu_0 p_0^2\omega^4}{12\pi c}
$$

$\blacksquare$

</details>

## Intuition

Electromagnetic waves are self-sustaining ripples in the electric and magnetic fields that regenerate each other as they propagate. A changing [electric field](/glossary/) creates a magnetic field, which in turn creates an electric field, and this feedback loop allows the wave to travel through empty space. The energy carried by the wave is split equally between the electric and magnetic components, stored in the field configuration itself. Radiation from an accelerating charge becomes more intense at higher frequencies because the charge's acceleration changes direction faster, producing stronger field ripples. The inverse-square law for intensity reflects how the wave's energy spreads over an expanding sphere.
:::

### 5.9 Reflection and Transmission at Normal Incidence

A plane wave crossing the flat boundary between two lossless dielectrics, index $n_1$ on
the incident side and $n_2$ beyond, splits into reflected and transmitted waves. At normal
incidence the two boundary conditions inherited from Maxwell's equations, continuity of
tangential $\mathbf{E}$ and of tangential $\mathbf{B}$, suffice to pin all three
amplitudes, because each medium ties its own fields together through the transverse
relation $B = nE/c$. Writing $r$ and $t$ for the reflected and transmitted amplitude
fractions of the incident electric amplitude:

$$
r = \frac{n_1 - n_2}{n_1 + n_2}, \qquad t = \frac{2n_1}{n_1 + n_2}
$$

The intensity fractions follow by dividing each wave's Poynting flux by the incident one,
and they close the energy budget exactly:

$$
R = r^2, \qquad T = \frac{n_2}{n_1}\,t^2 = \frac{4n_1 n_2}{(n_1 + n_2)^2}, \qquad R + T = 1
$$

A negative $r$ is the phase story: reflection off the optically denser medium
($n_2 \gt n_1$) flips the electric amplitude's sign, a $\pi$ phase jump, while reflection
off a rarer medium carries no flip. Oblique incidence, Brewster's angle, and the
polarization-resolved general case belong to the Fresnel treatment in the optics track;
this normal-incidence core is what that machinery reduces to at zero angle.

:::note[Quick check]

1. (E) Air into crown glass ($n_2 = 1.5$): compute $r$, $t$, $R$, and $T$, and verify the
   two intensity fractions close the energy budget.
2. (E) The return trip, glass into air: compute $r$ and $t$, decide whether the reflected
   wave flips phase, and reconcile the sign with the density rule.
3. (H) Derive $r$ from scratch: write all three waves' tangential fields at the interface,
   impose the two continuity conditions, and eliminate the transmitted amplitude.
4. (M) An amplitude transmission exceeding unity: choose indices that produce one, compute
   the intensity fraction $T$, and resolve the apparent energy violation.
5. (M) Prove $R + T = 1$ from the coefficient formulas alone, and name the physical
   principle the algebra is restating.
6. (M) The $n_2 \to \infty$ limit: evaluate $r$, $t$, and $R$, and connect the outcome to
   the conductor-side reflection behaviour of Section 5.6.
7. (H) Verify from the formulas that $r$ and $t$ carry no dependence on the incident
   field's polarization direction, and explain why tilting the interface breaks that
   democracy.
8. (E) Light passes through a window pane ($n = 1.5$) with two surfaces at normal
   incidence. Estimate the delivered intensity fraction, ignoring multiple internal
   reflections.

<details class="wn-spoiler">
<summary>Nudges (slots 3 and 7)</summary>

Slot 3: continuity of tangential $\mathbf{E}$ ties the three electric amplitudes together,
and continuity of tangential $\mathbf{B}$ brings the indices in through $B = nE/c$; two
equations, two unknown ratios.

Slot 7: rotate the incident polarization by ninety degrees about the propagation axis and
ask what at the geometry could possibly change; then tilt the interface and watch the two
field components face different boundary demands.

</details>

<details class="wn-spoiler">
<summary>Answers</summary>

**1.** The amplitude ratios are $r = (1 - 1.5)/(2.5) = -0.2$ and
$t = 2/2.5 = 0.8$, so $R = 0.04$ and $T = 1.5 \times 0.64 = 0.96$, summing to one. Four
per cent of the intensity bounces, the standard number behind every uncoated glass
surface. **2.** Now $r = (1.5 - 1)/(2.5) = +0.2$ and $t = 3/2.5 = 1.2$: the reflection
comes back with its sign intact, no $\pi$ jump, since the wave now bounces off the rarer
medium. The sign of $r$ tracks which side is denser, not the direction of travel.
**3.** At the surface $E_I + E_R = E_T$ and $n_1(E_I - E_R) = n_2 E_T$, the sign flip
entering because the reflected wave travels backward and its $\mathbf{B}$ reverses.
Dividing the second equation by the first gives $n_1(1 - r) = n_2(1 + r)$, so
$r = (n_1 - n_2)/(n_1 + n_2)$ with no transmitted amplitude left in the result.
**4.** Glass into air gives $t = 1.2 \gt 1$: amplitude ratio, not energy ratio. The
intensity weighting is $T = (n_2/n_1)t^2 = (1/1.5)(1.44) = 0.96$, under one as demanded;
the transmitted medium also carries its fields at different wave speed, so equal amplitudes
do not mean equal flux. **5.** Substituting, $R + T =
\frac{(n_1 - n_2)^2 + 4n_1 n_2}{(n_1 + n_2)^2} = \frac{(n_1 + n_2)^2}{(n_1 + n_2)^2} = 1$.
The algebra restates [conservation of energy](/glossary/) at a source-free, lossless boundary: whatever
flux does not return continues through. **6.** The ratios run to $r = -1$, $t = 0$,
$R = 1$: a vanishingly dense medium returns everything and transmits nothing, with the $\pi$
flip intact. Section 5.6's conductors sit at the same extreme, their skin-depth attenuation
driving the effective index to this limit. **7.** Both boundary conditions involve only
magnitudes transverse to the surface, and every transverse direction meets the same
boundary at the same geometry, so rotating the polarization changes nothing: the formulas
are polarization-blind. Tilted, the field splits into components in and out of the plane of
incidence, and each faces a different mix of continuity demands, which is exactly where
Brewster's angle and distinct $s$ and $p$ coefficients arise. **8.** Each surface
transmits $T = 0.96$, so two surfaces deliver $0.96^2 \approx 0.92$: roughly eight per cent
of the light lost to the pair of reflections, the faint ghost image visible in every shop
window.

The block-specific trap is billing energy by amplitude: $t$ may exceed one and $r$ may be
negative, and only after squaring $r$ and weighting $t^2$ by the index ratio do the books
close at $R + T = 1$.

</details>

:::

### 5.10 Common Mistakes

**Mistake 1: Assuming $\mathbf{E}$ and $\mathbf{B}$ are in the same direction**
In an [electromagnetic wave](/glossary/), $\mathbf{E}$ and $\mathbf{B}$ are perpendicular to each other and both are perpendicular to the direction of propagation. This is a transverse wave. Students sometimes draw $\mathbf{E}$ and $\mathbf{B}$ parallel, which violates Maxwell's equations. The relation $\mathbf{B} = \hat{\mathbf{k}} \times \mathbf{E}/c$ enforces orthogonality.

**Mistake 2: Confusing phase velocity with group velocity**
In free space, phase velocity $v_p = \omega/k = c$ and group velocity $v_g = d\omega/dk = c$ are equal. In dispersive media or waveguides, they differ: $v_p > c$ is possible while $v_g < c$ always holds. Information travels at the group velocity, not the phase velocity. Phase velocity exceeding $c$ does not violate relativity.

**Mistake 3: Forgetting that the Poynting vector represents energy flux**
The Poynting vector $\mathbf{S} = \mathbf{E} \times \mathbf{B}/\mu_0$ gives the rate of energy flow per unit area. Students sometimes confuse energy density ($u = \frac{1}{2}(\varepsilon_0 E^2 + B^2/\mu_0)$) with energy flux. The time-averaged Poynting vector gives the intensity, which is what a detector measures.

:::note[Quick check]

1. (E) An FM broadcast station transmits at $f = 100\,\text{MHz}$. Compute the wavelength and wavenumber $k$, and decide whether a quarter-wave antenna ($\lambda/4$) would be taller than 1 metre.
2. (M) For $\mathbf{E} = E_0 \cos(kz - \omega t)\,\hat{\mathbf{x}}$, use Faraday's law to derive the associated $\mathbf{B}$ field: its magnitude, direction, and the relation between $k$, $\omega$, and $c$.
3. (M) Sunlight delivers $I = 1361\,\text{W/m}^2$ at Earth's orbit. Compute the peak electric field via $I = E_0^2/(2\mu_0 c)$, then the peak magnetic field, and check their ratio against $c$.
4. (M) Classify propagation in (a) a dielectric, (b) a plasma below its plasma frequency, (c) a good conductor. Use $n^2$ in each case, and decide why AM signals skip off the ionosphere at night while FM does not.
5. (M) Trap: a student draws $\mathbf{E}$ and $\mathbf{B}$ parallel in a plane wave travelling along $\hat{\mathbf{z}}$. Decide which Maxwell equation this violates, and state what $\mathbf{B} = \hat{\mathbf{k}} \times \mathbf{E}/c$ enforces.
6. (H) Reproduce Poynting's theorem: dot $\mathbf{B}$ into curl-$\mathbf{E}$ and $\mathbf{E}$ into curl-$\mathbf{B}$, subtract, and use the product rule to identify the energy density $u$, the flux $\mathbf{S}$, and the work term $\mathbf{J} \cdot \mathbf{E}$.
7. (M) Compute copper's skin depth ($\sigma = 5.96 \times 10^7$) at 50 Hz and at 1 GHz via $\delta = \sqrt{2/\mu_0 \sigma \omega}$, and decide why power lines are thick aluminium while RF interconnects only need surface plating.
8. (H) In a hollow waveguide, measurements show $v_p = \omega/k > c$ while $v_g = d\omega/dk < c$. Decide whether relativity is violated, which velocity carries information, and why the waveguide's dispersion makes this possible at all.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\lambda = c/f = 3 \times 10^8 / 10^8 = 3\,\text{m}$, and $k = 2\pi/\lambda \approx 2.1\,\text{rad/m}$; the quarter-wave antenna is $0.75\,\text{m}$, under a metre. The verification hook: real FM antenna masts match this length. The tempting shortcut is propagating E and ignoring B; the error is that Faraday's law couples them, so a lone transverse E field without its B partner violates the equations. **2.** $\nabla \times \mathbf{E} = E_0 k \sin(kz - \omega t)\,\hat{\mathbf{y}}$ and $-\partial \mathbf{B}/\partial t$ must equal it, so $\mathbf{B} = (E_0 k/\omega)\cos(kz - \omega t)\,\hat{\mathbf{y}}$: perpendicular to both $\mathbf{E}$ and the travel direction, with $B_0 = (k/\omega) E_0 = E_0/c$ once $\omega/k = c$. **3.** $E_0 = \sqrt{2 \mu_0 c I} = \sqrt{2 (1.257 \times 10^{-6})(3 \times 10^8)(1361)} \approx 1010\,\text{V/m}$, and $B_0 = E_0/c \approx 3.4\,\mu\text{T}$, about a tenth of Earth's surface field: the check is that $B_0 = E_0/c$ exactly, which is the in-phase relation of Theorem 5.1. **4.** (a) Dielectric: $n^2 > 1$, propagates slower than $c$. (b) Plasma below the plasma frequency: $n^2 < 0$, the field is evanescent and reflects. (c) Conductor: $n$ complex, penetration limited to the skin depth. The ionosphere is a plasma whose cutoff sits between AM and FM frequencies: AM (below cutoff) reflects and skips, FM (above) punches through to space. **5.** Faraday's law kills it: with $\mathbf{E} \parallel \mathbf{B}$ both along $\hat{\mathbf{x}}$ and travelling along $\hat{\mathbf{z}}$, $\nabla \times \mathbf{E}$ points along $\hat{\mathbf{y}}$ while $\partial \mathbf{B}/\partial t$ points along $\hat{\mathbf{x}}$, so the equation cannot hold for any phase relation. $\mathbf{B} = \hat{\mathbf{k}} \times \mathbf{E}/c$ enforces the triad: $\mathbf{E} \perp \mathbf{B} \perp \hat{\mathbf{k}}$, mutually perpendicular and in phase. **6.** $\mathbf{B} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{B}) = \nabla \cdot (\mathbf{E} \times \mathbf{B})$ is the product-rule identity; substituting the two curl equations gives $\partial_t (\varepsilon_0 E^2/2 + B^2/2\mu_0) + \nabla \cdot (\mathbf{E} \times \mathbf{B}/\mu_0) = -\mathbf{J} \cdot \mathbf{E}$. Reading: field energy density $u$, flux $\mathbf{S}$ leaving, and $-\mathbf{J} \cdot \mathbf{E}$ the rate fields do work on charges. **7.** $\delta(50\,\text{Hz}) = \sqrt{2/(4\pi \times 10^{-7} \cdot 5.96 \times 10^7 \cdot 314)} \approx 9.2\,\text{mm}$; $\delta(1\,\text{GHz}) \approx 2.1\,\mu\text{m}$. The decision: 50 Hz current fills the conductor (resistance cares about bulk area), while GHz current rides a micrometre skin, so surface plating suffices and bulk purity does not. **8.** No violation: $v_p$ is the phase pattern's speed and can exceed $c$ (waveguide $v_p = c/\sqrt{1 - (\omega_c/\omega)^2}$), but signals travel at $v_g < c$, so information and energy stay subluminal. The waveguide disperses because $\omega^2 = \omega_c^2 + c^2 k^2$ makes $d\omega/dk$ depend on frequency: the dispersion relation is what breaks the vacuum's $v_p = v_g$ coincidence.

</div>
</details>

:::

## Cross-References

- [Potentials and Gauge Transformations](/3-electromagnetism/potentials-and-gauge-transformations/) -- The scalar and vector potentials simplify the derivation of radiation fields from accelerated charges.
- [Special Relativity and Electromagnetism](/3-electromagnetism/special-relativity-and-electromagnetism/) -- The relativistic invariance of Maxwell's equations shows that EM waves propagate at $c$ in all frames.
- [Radiation from Accelerating Charges](/3-electromagnetism/radiation-from-accelerating-charges/) -- The Larmor formula and dipole radiation patterns extend the plane-wave analysis to realistic sources.
- [Lasers](/4-optics-and-waves/lasers/) -- Laser cavity modes are solutions of the wave equation with boundary conditions, connecting EM wave theory to laser physics.
- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Advanced Electrodynamics](/3-electromagnetism/advanced-electrodynamics/)
- [Electrodynamics](/3-electromagnetism/electrodynamics/)
- [Magnetostatics](/3-electromagnetism/magnetostatics/)
- [Maxwell's Equations](/3-electromagnetism/maxwell-s-equations/)
