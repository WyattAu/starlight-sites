---

date: 2026-07-23T21:57:32+01:00
title: "The Wave Equation"
tags:
  - Physics
  - University
description: "In vacuum, with no sources ( ), Maxwell' s equations give: Comprehensive educational content coverage with definitions, worked examples, and practice"
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "4 Optics And Waves", "url": "https://physics.wyattau.com/4-optics-and-waves"}, {"name": "1_the Wave Equation", "url": "https://physics.wyattau.com/4-optics-and-waves/the-wave-equation"}]
}
</script>

### 1.1 Derivation from Maxwell's Equations

In vacuum, with no sources ($\rho = 0$, $\mathbf{J} = \mathbf{0}$), Maxwell's equations give:

$$
\nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E} = -\nabla^2 \mathbf{E}
$$

From Faraday's law: $\nabla \times \mathbf{E} = -\partial \mathbf{B}/\partial t$ So:

$$
\nabla \times \left(-\frac{\partial \mathbf{B}}{\partial t}\right) = -\frac{\partial}{\partial t}(\nabla \times \mathbf{B}) = -\mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
$$

Hence:

$$
\nabla^2 \mathbf{E} = \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}
$$

This is the **[electromagnetic wave](/glossary/) equation** with wave speed $c = 1/\sqrt{\mu_0 \varepsilon_0}$.

The same equation holds for $\mathbf{B}$:

$$
\nabla^2 \mathbf{B} = \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{B}}{\partial t^2}
$$

### 1.2 General Solutions

The one-dimensional wave equation:

$$
\frac{\partial^2 u}{\partial x^2} = \frac{1}{v^2}\frac{\partial^2 u}{\partial t^2}
$$

Has the general solution (d'Alembert’s solution):

$$
u(x, t) = f(x - vt) + g(x + vt)
$$

Where $f$ is a wave travelling in the $+x$ direction and $g$ in the $-x$ direction.

**Proof.** Substitute $u = f(x - vt)$. Let $\xi = x - vt$. Then $\partial u/\partial x = f'(\xi)$
$\partial^2 u/\partial x^2 = f''(\xi)$, $\partial u/\partial t = -vf'(\xi)$
$\partial^2 u/\partial t^2 = v^2 f''(\xi)$. The wave equation gives $f'' = (v^2/v^2)f''$ Which Is
identically satisfied. The same holds for $g(x + vt)$. By linearity, the sum is also a solution.
$\blacksquare$

<details>
<summary>Worked Example: Verifying a wave solution</summary>

**Problem.** A string under tension has the wave equation
$\partial^2 y/\partial t^2 = 100\,\partial^2 y/\partial x^2$. Verify that
$y(x,t) = 0.03\sin(5x - 50t)$ is a solution. Find the wave speed, wavelength, frequency, and
propagation direction.

**Solution.** The wave speed is $v = \sqrt{100} = 10$ m/s. Comparing with the standard form
$y = A\sin(kx - \omega t)$: $A = 0.03$ m, $k = 5$ rad/m, $\omega = 50$ rad/s.

Verification: $\partial^2 y/\partial x^2 = -25 \times 0.03\sin(5x - 50t)$ and
$\partial^2 y/\partial t^2 = -2500 \times 0.03\sin(5x - 50t)$ So
$\partial^2 y/\partial t^2 = 100 \times \partial^2 y/\partial x^2$. $\checkmark$

Wavelength: $\lambda = 2\pi/k = 2\pi/5 \approx 1.26$ m. Frequency:
$f = \omega/(2\pi) = 50/(2\pi) \approx 7.96$ Hz. Direction: the argument $5x - 50t$ indicates
propagation in the $+x$ direction.

</details>

### 1.3 Complex Representation

It is convenient to write monochromatic waves as:

$$
\mathbf{E}(\mathbf{r}, t) = \mathrm{Re}\left[\tilde{\mathbf{E}}\, e^{i(\mathbf{k}\cdot\mathbf{r} - \omega t)}\right]
$$

Where $\tilde{\mathbf{E}}$ is the complex amplitude, $\mathbf{k}$ is the wave vector, and $\omega$
is The angular frequency. The dispersion relation is $\omega = ck = c|\mathbf{k}|$.

The wave vector satisfies $|\mathbf{k}| = 2\pi/\lambda$ and $\omega = 2\pi\nu$.

When computing intensities, the complex representation simplifies the algebra. For a plane wave with
Complex amplitude $\tilde{E}$:

$$
I = \frac{1}{2}c\varepsilon_0 |\tilde{E}|^2
$$

<details>
<summary>Worked Example: Complex amplitude and intensity</summary>

**Problem.** A plane wave propagating in the $+z$ direction has complex amplitude
$\tilde{\mathbf{E}} = (10 + 5i)\hat{\mathbf{x}}$ V/m in vacuum. Find the real [electric field](/glossary/), the
Intensity, and the phase of the wave relative to $\cos(kz - \omega t)$.

**Solution.** $|\tilde{E}| = \sqrt{10^2 + 5^2} = \sqrt{125} \approx 11.18$ V/m. Phase:
$\phi = \arctan(5/10) = 26.57°$.

Real field: $\mathbf{E}(z,t) = 11.18\cos(kz - \omega t + 26.57°)\,\hat{\mathbf{x}}$ V/m.

Intensity:
$I = \frac{1}{2}c\varepsilon_0 |\tilde{E}|^2 = \frac{1}{2}(3 \times 10^8)(8.854 \times 10^{-12})(125) = 0.166$
W/m$^2$.

</details>

### 1.4 Standing Waves

When two waves of equal amplitude and frequency travel in opposite directions, their superposition
Produces a **standing wave**. Consider:

$$
u_1 = A\sin(kx - \omega t), \quad u_2 = A\sin(kx + \omega t)
$$

Using the identity $\sin\alpha + \sin\beta = 2\sin\frac{\alpha+\beta}{2}\cos\frac{\alpha-\beta}{2}$:

$$
u(x,t) = 2A\sin(kx)\cos(\omega t)
$$

This is a standing wave with the following properties:

- **Nodes** (points of zero [displacement](/glossary/)): $kx = m\pi$ I.e., $x = m\lambda/2$ for
  $m = 0, 1, 2, \ldots$
- **Antinodes** (points of maximum displacement): $kx = (m + 1/2)\pi$ I.e., $x = (2m+1)\lambda/4$.
- All points between two nodes oscillate **in phase** (or in antiphase with adjacent segments).
- The standing wave does not transport energy in either direction.

**Standing waves on a string of length $L$ fixed at both ends.** The boundary conditions
$u(0,t) = 0$ And $u(L,t) = 0$ require $\sin(kL) = 0$ So:

$$
k_n L = n\pi \implies \lambda_n = \frac{2L}{n}, \quad f_n = \frac{nv}{2L}, \quad n = 1, 2, 3, \ldots
$$

The allowed frequencies are integer multiples of the **fundamental frequency** $f_1 = v/(2L)$. The
general solution is a superposition of all normal modes:

$$
u(x,t) = \sum_{n=1}^{\infty} \left(A_n \sin k_n x \cos \omega_n t + B_n \sin k_n x \sin \omega_n t\right)
$$

**Standing waves on a string fixed at one end ($x = 0$) and free at the other ($x = L$).** The free
end requires $\partial u/\partial x|_{x=L} = 0$ Giving $\cos(kL) = 0$ So:

$$
k_n L = (n + 1/2)\pi \implies f_n = \frac{(2n+1)v}{4L}, \quad n = 0, 1, 2, \ldots
$$

Only odd harmonics are present. A pipe open at one end and closed at the other behaves analogously
for sound waves.

<details>
<summary>Worked Example: Guitar string harmonics</summary>

**Problem.** A guitar string of length $L = 0.65$ m is fixed at both ends. The fundamental frequency
Is $f_1 = 330$ Hz (the note E4). Find the wave speed, the frequency of the third harmonic, and the
Positions of the nodes for the third harmonic.

**Solution.** Wave speed: $v = 2Lf_1 = 2 \times 0.65 \times 330 = 429$ m/s.

Third harmonic: $f_3 = 3f_1 = 990$ Hz. Wavelength: $\lambda_3 = 2L/3 = 0.433$ m.

Nodes at $x = m\lambda_3/2 = m(0.433/2) = 0.217m$ for $m = 0, 1, 2, 3$. Positions:
$x = 0, 0.217, 0.433, 0.650$ m (the endpoints and two interior nodes).

</details>

### 1.5 Energy Transport by Waves

For a transverse wave on a string of linear mass density $\mu$ under tension $T$ With
$v = \sqrt{T/\mu}$:

**[Kinetic energy](/glossary/)** of an element $dx$:

$$
dK = \frac{1}{2}\mu\,dx\left(\frac{\partial u}{\partial t}\right)^2
$$

**[Potential energy](/glossary/)** (from stretching the string):

$$
dU = \frac{1}{2}T\,dx\left(\frac{\partial u}{\partial x}\right)^2
$$

**Proof that kinetic and potential energies are equal.** For a rightward-travelling wave
$u = f(x - vt)$:

$$
\frac{\partial u}{\partial t} = -vf'(x - vt) = -v\frac{\partial u}{\partial x}
$$

Since $v^2 = T/\mu$ (i.e., $T = \mu v^2$):

$$
dU = \frac{1}{2}\mu v^2\left(\frac{\partial u}{\partial x}\right)^2 = \frac{1}{2}\mu\left(\frac{\partial u}{\partial t}\right)^2 = dK \quad \blacksquare
$$

The total energy density (energy per unit length) is:

$$
\frac{dE}{dx} = dK + dU = \mu\left(\frac{\partial u}{\partial t}\right)^2
$$

**Energy flux ([power](/glossary/)):** The rate of energy transport past a point is:

$$
P = -T\frac{\partial u}{\partial x}\frac{\partial u}{\partial t} = \mu v\left(\frac{\partial u}{\partial t}\right)^2
$$

For a sinusoidal wave $u = A\sin(kx - \omega t)$ The time-averaged power is:

$$
\langle P \rangle = \frac{1}{2}\mu v \omega^2 A^2
$$

The **intensity** (power per unit area, generalising to 3D) is:

$$
I = \frac{1}{2}\rho v \omega^2 A^2
$$

Where $\rho$ is the mass density of the medium.

<details>
<summary>Worked Example: Wave energy and power on a string</summary>

**Problem.** A steel wire of diameter 1.0 mm and density $7800$ kg/m$^3$ is under 500 N of tension.
A sinusoidal wave of amplitude 5.0 mm and frequency 200 Hz propagates along it. Find (a) the wave
Speed, (b) the average power, and (c) the intensity (power per unit cross-sectional area).

**Solution.** Cross-sectional area:
$A_{\mathrm{wire} = \pi(0.5 \times 10^{-3})^2 = 7.85 \times 10^{-7}}$ m$^2$. Linear density:
$\mu = \rho A_{\mathrm{wire} = 7800 \times 7.85 \times 10^{-7} = 6.12 \times 10^{-3}}$ kg/m.

(a) $v = \sqrt{T/\mu} = \sqrt{500/(6.12 \times 10^{-3})} = \sqrt{8.17 \times 10^4} = 286$ m/s.

(b) $\omega = 2\pi \times 200 = 1257$ rad/s.
$\langle P \rangle = \frac{1}{2}\mu v \omega^2 A^2 = \frac{1}{2}(6.12 \times 10^{-3})(286)(1257)^2(5.0 \times 10^{-3})^2$
$= \frac{1}{2}(6.12 \times 10^{-3})(286)(1.58 \times 10^6)(2.5 \times 10^{-5}) = 34.7$ W.

(c) Intensity:
$I = \langle P \rangle/A_{\mathrm{wire} = 34.7/(7.85 \times 10^{-7}) = 4.42 \times 10^7}$ W/m$^2$.

</details>

### 1.6 Wave Packets and Group Velocity

A real wave is never perfectly monochromatic. A **wave packet** is a superposition of plane waves
with a narrow range of frequencies and wave vectors:

$$
\psi(x,t) = \int_{-\infty}^{\infty} A(k)\, e^{i(kx - \omega(k)t)}\,dk
$$

Where $A(k)$ is the spectral amplitude, peaked around $k_0$ with width $\Delta k$.

Expanding the dispersion relation around $k_0$:

$$
\omega(k) \approx \omega_0 + v_g(k - k_0) + \frac{1}{2}\alpha(k - k_0)^2
$$

Where $v_g = \left.d\omega/dk\right|_{k_0}$ is the **group [velocity](/glossary/)** and $\alpha = d^2\omega/dk^2$
is the **group velocity dispersion** (GVD).

Substituting and carrying out the Gaussian integral (for a Gaussian envelope $A(k)$):

$$
|\psi(x,t)|^2 \propto \exp\left(-\frac{(x - v_g t)^2}{2\sigma_x^2(t)}\right)
$$

Where $\sigma_x(t) = \sigma_x(0)\sqrt{1 + (\alpha t / 2\sigma_x^2(0))^2}$.

The envelope moves at $v_g$ While individual wave crests move at the **phase velocity**
$v_p = \omega/k$. The packet **broadens** over time due to GVD.

- In a **non-dispersive** medium ($\omega \propto k$ So $v_g = v_p$): the packet propagates without
  distortion.
- In a **normally dispersive** medium ($d^2\omega/dk^2 \gt 0$): $v_g \lt v_p$ and the packet
  broadens.

**Relation to the wave equation.** The 1D wave equation
$\partial^2 u/\partial t^2 = v^2\partial^2 u/\partial x^2$ Has dispersion relation
$\omega = \pm vk$ Giving $v_g = v_p = v$, it is non-dispersive.

<details>
<summary>Worked Example: Group velocity in a dispersive medium</summary>

**Problem.** A dispersive medium has the dispersion relation $\omega = \alpha k^2$ with
$\alpha = 5.0 \times 10^3$ m$^2$/s. For a wave packet centred at $k_0 = 200$ rad/m, Find (a) the
phase velocity, (b) the group velocity, and (c) the time for the packet width to Double, given an
initial width $\sigma_0 = 0.01$ m.

**Solution.**

(a) Phase velocity: $v_p = \omega/k = \alpha k_0 = 5.0 \times 10^3 \times 200 = 1.0 \times 10^6$
m/s.

(b) Group velocity:
$v_g = d\omega/dk = 2\alpha k_0 = 2 \times 5.0 \times 10^3 \times 200 = 2.0 \times 10^6$ m/s.

(c) GVD: $\alpha_{\mathrm{GVD} = d^2\omega/dk^2 = 2\alpha = 1.0 \times 10^4}$ m$^2$/s. The packet
width doubles when $1 + (\alpha_{\mathrm{GVD}\, t / 2\sigma_0^2)^2 = 4}$:
$\alpha_{\mathrm{GVD}\, t / 2\sigma_0^2 = \sqrt{3}}$
$t = 2\sigma_0^2\sqrt{3}/\alpha_{\mathrm{GVD} = 2(10^{-4})(1.732)/(10^4) = 3.46 \times 10^{-8}}$ s
$= 34.6$ ns.

</details>

:::caution
packet envelope and equals The energy transport velocity in lossless media. However, it is only
equal to the signal velocity In regions of weak, normal dispersion. Near absorption resonances,
$v_g$ can exceed $c$ or become Negative, this does not violate causality, since the true signal
velocity (front velocity) never Exceeds $c$.

## Intuition

Waves are disturbances that travel without the medium itself moving. Throw a stone into a pond and the ripples spread outward, but the water molecules mostly bob up and down. The wave equation captures this essential behavior: the second time derivative equals a constant times the second spatial derivative, meaning the [acceleration](/glossary/) of any point is proportional to how different its neighbors are from it. Standing waves are like a dance where two identical waves moving in opposite directions create a pattern of fixed nodes and oscillating antinodes. A guitar string vibrates this way: the ends cannot move, so only certain frequencies fit. Group velocity is how fast information or energy travels, while phase velocity is how fast individual crests move. In dispersive media, these differ, which is why ocean waves can have crests moving faster than the overall wave front.
:::

### 1.7 Common Mistakes

**Mistake 1: Confusing phase velocity with group velocity**
Phase velocity $v_p = \omega/k$ is the speed of individual wave crests, while group velocity $v_g = d\omega/dk$ is the speed of the wave packet envelope (and hence of information). In non-dispersive media they are equal, but in dispersive media they differ. A common error is assuming energy travels at the phase velocity, which is incorrect when dispersion is present.

**Mistake 2: Forgetting that standing waves do not transport energy**
A standing wave is a superposition of two counter-propagating waves of equal amplitude. The net energy flux is zero because the energy flowing in one direction is exactly cancelled by energy flowing in the other. Students sometimes assume standing waves carry energy because individual travelling waves do. The energy in a standing wave oscillates between kinetic and potential forms but does not propagate.

**Mistake 3: Misapplying superposition to non-linear media**
The superposition principle applies only to linear media. In non-linear optics (e.g., high-intensity lasers in certain crystals), waves interact and the total field is not directly the sum of individual fields. The wave equation itself is derived from Maxwell's equations, which are linear in vacuum, but material responses can introduce non-linearity.

### 1.8 Attenuation of Travelling Waves in Absorbing Media

The ideal wave equation conserves amplitude: a solution propagates forever without losing energy. Real media dissipate part of the wave's energy as it passes -- internal [friction](/glossary/) in a rope, viscosity in air, resonant absorption by atoms in glass -- so a travelling wave decays as it advances. This loss is **attenuation**, and because each thin slab of material removes a fixed *fraction* of whatever energy enters it, the decay is exponential in distance.

**Deriving the exponential law.** Add a resistive (damping) term to the one-dimensional wave equation, with $\gamma$ measuring the dissipative force per unit mass:

$$
\frac{\partial^2 u}{\partial t^2} + \gamma \frac{\partial u}{\partial t} = v^2 \frac{\partial^2 u}{\partial x^2}
$$

Substituting a harmonic wave $u = A e^{i(kx - \omega t)}$ gives $-\omega^2 - i\gamma\omega = -v^2 k^2$, so the wave number is complex. Writing $k = k' + i\alpha/2$, where for weak damping ($\gamma \ll \omega$) $\alpha \approx \gamma/2v$:

$$
e^{ikx} = e^{ik'x}\, e^{-\alpha x/2}
$$

The real part $k'$ still sets the wavelength and phase speed; the imaginary part makes the amplitude fall exponentially with distance. Since intensity is proportional to amplitude squared, the intensity obeys the **exponential attenuation law**:

$$
I(x) = I_0\, e^{-\alpha x}
$$

**The attenuation coefficient and its units.** In differential form the law reads $dI = -\alpha I\, dx$: a slab of thickness $dx$ absorbs the fraction $\alpha\, dx$ of the intensity entering it, never a fixed amount. Integrating this proportionality produces the exponential. The coefficient $\alpha$ carries units of $\mathrm{m^{-1}}$ in SI, and the dimensionless product $\alpha x$ is quoted in **nepers** (Np). Note the factor of two: $\alpha$ multiplies intensity, while the amplitude coefficient is $\alpha/2$. Mixing the two is a classic source of factor-of-two errors, because "the attenuation coefficient" appears in both roles across the literature.

**Beer-Lambert law for optics.** Microscopically, if absorbers of number density $n$ each present an absorption cross-section $\sigma$, then $\alpha = n\sigma$ and a beam of initial irradiance $I_0$ emerges from thickness $x$ as

$$
I = I_0\, e^{-\sigma n x}
$$

Quantitative chemistry uses a decadic version, the **Beer-Lambert law**: $I = I_0\, 10^{-\varepsilon c l}$, where $c$ is the molar concentration, $l$ the path length, and $\varepsilon$ the molar (decadic) absorption coefficient in $\mathrm{L\,mol^{-1}\,cm^{-1}}$. The absorbance $A = \varepsilon c l$ is additive: doubling concentration or path length adds equal absorbance increments, which is the basis of quantitative spectrophotometry. Converting between forms, $\alpha = (\ln 10)\,\varepsilon c \approx 2.303\,\varepsilon c$, and the transmittance is $T = I/I_0 = 10^{-A}$.

**The decibel formulation.** Engineers quote loss as

$$
\mathrm{Attenuation\ (dB)} = 10 \log_{10}\!\left(\frac{I_0}{I}\right) = -10 \log_{10}\!\left(\frac{I}{I_0}\right)
$$

For a uniform medium this becomes a **dB-per-length** figure, and the logarithm makes losses simply additive along a path. Converting a neper coefficient: $\alpha_{\mathrm{dB}} = 10\,\alpha \log_{10} e \approx 4.343\,\alpha$ (with $\alpha$ in $\mathrm{m^{-1}}$ giving $\alpha_{\mathrm{dB}}$ in dB/m). Handy anchors: 3 dB is a factor of two in power, 10 dB is a factor of ten. Silica optical fibre at 1550 nm loses about 0.2 dB/km, so a 100 km span attenuates 20 dB and delivers $10^{-2}$ of the launch power -- one percent, not the naive 96% a linear reading of "0.2 per cent per km" would suggest. The engineering consequences for fibre systems are developed in the optical fibres chapter.

**Penetration depth.** The **penetration depth** (intensity e-folding length) is

$$
\delta = \frac{1}{\alpha}
$$

At one depth the surviving fraction is $e^{-1} \approx 37\%$; at two depths $13.5\%$; at three depths $5\%$. The closely related **half-value layer**, the thickness that halves the beam, is $x_{1/2} = \ln 2 / \alpha \approx 0.693\,\delta$. For the fibre above, $\alpha = 0.2/4.343 \approx 4.6 \times 10^{-5}\ \mathrm{m^{-1}}$, so $\delta \approx 22$ km -- transmission over tens of kilometres without amplification is what makes long-haul fibre economical. Electromagnetic waves entering a conductor decay the same way, with the **skin depth** $\delta_s = \sqrt{2/\mu\sigma\omega}$ playing the penetration-depth role: about 9 mm in copper at 50 Hz, but only about 2 $\mu$m at 1 GHz, which is why high-frequency current rides on a wire's surface.

**Attenuation across wave types.**

- **Light in glass.** Clear window glass transmits roughly 97% of visible light through a 3 mm pane, so $\alpha \approx 10\ \mathrm{m^{-1}}$ and $\delta \approx 10$ cm. Compare the fibre value of $\delta \approx 22$ km: ultrapure silica is roughly five orders of magnitude more transparent than ordinary glass, one of the most striking feats of materials engineering.
- **X-rays in matter.** Attenuation is tabulated as the **mass attenuation coefficient** $\mu/\rho$ (area per unit mass), so $I = I_0\, e^{-(\mu/\rho)\rho x}$ with $\rho$ the density. Diagnostic beams are halved by a few centimetres of soft tissue, while bone -- rich in calcium, with a much larger photoelectric cross-section -- attenuates far more strongly. Radiographic image contrast is differential attenuation made visible.
- **Ultrasound in tissue.** Soft tissue absorbs sound at roughly $0.5$ dB per cm per MHz. A 3 MHz probe imaging a structure 10 cm deep loses $0.5 \times 3 \times 20 = 30$ dB on the round trip, a factor of a thousand in returned echo power. Since attenuation grows with frequency while resolution improves with it, transducer choice is a penetration-versus-detail trade-off: abdominal imaging uses 2--3.5 MHz, superficial structures tolerate 10 MHz or more.

**Attenuation is not geometric spreading.** A point source in a lossless three-dimensional medium still weakens as $1/r^2$ because a fixed power spreads over an ever-larger sphere -- no energy is removed. True attenuation requires the medium to absorb or scatter energy out of the beam. Both effects can act at once (ultrasound loses energy to absorption *and* spreads), and distinguishing them matters: spreading losses depend on geometry alone, while absorption losses depend on path length through material.

:::note[Quick check]

1. (E) For glass with intensity coefficient $\alpha = 10\ \mathrm{m^{-1}}$, compute the transmitted fraction through a 5 mm pane and the thickness that would transmit exactly half.
2. (E) Show that if intensity decays as $I = I_0 e^{-\alpha x}$, the wave amplitude must decay as
   $A_0 e^{-\alpha x/2}$, and connect the factor of one half to how intensity depends on amplitude.
3. (M) Derive $\alpha_{\mathrm{dB}} = 4.343\,\alpha$ starting from the decibel definition
   $10\log_{10}(I_0/I)$, and explain why engineers quote fibre loss in dB/km rather than nepers per metre.
4. (M) A spectrophotometer reads transmittance $T = 0.10$ through a 1 cm cuvette. Predict the
   transmittance when the same solution fills a 3 cm cuvette, and express the change in absorbance units.
5. (H) Ultrasound in soft tissue loses roughly 0.5 dB per cm per MHz. For a 3 MHz probe imaging
   10 cm deep, compute the round-trip loss in dB and justify why abdominal imaging drops to 2--3.5 MHz.
6. (H) Radiography quotes half-value layers rather than penetration depths. Express the HVL in terms
   of $\alpha$, and argue why a 50% thickness is more operationally useful in shielding [work](/glossary/) than a 37% one.
7. (M) Evaluate the surviving intensity fraction at one, two, and three penetration depths, and
   explain why $\delta = 1/\alpha$ is the natural yardstick even though about 5% of the beam survives at $3\delta$.
8. (H) A student computes the power arriving at the far end of 100 km of 0.2 dB/km fibre as 20% of
   the launch power by multiplying 0.2 by 100. Diagnose the flawed step and give the correct fraction.

<details class="wn-spoiler">
<summary>Nudges (slots 4 and 8)</summary>
<div class="wn-spoiler-body">

Slot 4: absorbance is the logarithm of the reciprocal transmittance, and it scales in
proportion to path length; convert the 1 cm reading to absorbance first, then scale and
convert back.

Slot 8: ask what a decibel actually measures before doing the arithmetic -- the product
of the per-km figure and the distance is a dB total, not a percentage.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $T = e^{-10 \times 0.005} = e^{-0.05} \approx 0.951$, so about 95% gets through. The
half-transmitting thickness is $x_{1/2} = \ln 2/\alpha = 0.0693$ m, about 6.9 cm -- an order
of magnitude beyond the pane, which is why ordinary glass looks clear over millimetre paths.

**2.** Intensity is proportional to amplitude squared, $I \propto A^2$, so requiring
$A^2(x) = A_0^2 e^{-\alpha x}$ forces $A(x) = A_0 e^{-\alpha x/2}$. The exponent halves
because squaring the amplitude doubles the exponent. This is exactly the factor of two
between the intensity coefficient $\alpha$ and the amplitude coefficient $\alpha/2$ that
the complex-wave-number derivation produced directly.

**3.** Over unit length the loss in dB is $10\log_{10}(e^{\alpha}) = 10\,\alpha\log_{10} e$
$= 4.343\,\alpha$. Engineers prefer dB because cascaded sections add: a 12 km span at
0.25 dB/km plus two connectors at 0.5 dB each is one short sum, whereas nepers would need
the same addition after unit conversion anyway and lab power meters read in dBm.

**4.** $A_1 = -\log_{10}(0.10) = 1.0$. Path length triples, and absorbance is linear in
path length, so $A_3 = 3.0$ and $T_3 = 10^{-3} = 0.001$. The transmittance falls a
thousandfold, not threefold: each centimetre removes 90% of what the previous centimetre
left, and the remainders compound.

**5.** Round-trip path is 20 cm, so the loss is $0.5 \times 3 \times 20 = 30$ dB, a
factor of $10^3$ in echo power -- and the noise floor does not drop to match. At 2.5 MHz
the same trip costs 25 dB instead of 30, so lowering the frequency buys usable echoes from
deep structures at the price of coarser detail, since resolution scales with wavelength.

**6.** $x_{1/2} = \ln 2/\alpha \approx 0.693/\alpha$. Shielding requirements are naturally
stated as "halve it again": stacking two half-value layers gives a quarter, three give an
eighth, so a specification sheet in HVLs matches how regulators and safety officers think
about dose reduction behind successive shields.

**7.** $e^{-1} \approx 37\%$, $e^{-2} \approx 13.5\%$, $e^{-3} \approx 5\%$. The depth is
the natural yardstick because it is the length over which the beam loses 1/e of its
power -- the single scale the differential law $dI = -\alpha I\, dx$ contains, from which
every other percentage follows by one exponentiation.

**8.** The product $0.2 \times 100 = 20$ is a dB figure, not a percentage: 20 dB of loss
leaves $10^{-20/10} = 10^{-2}$ of the launch power, i.e. 1%. The student treated a
logarithmic unit as a linear ratio. Always convert dB to a power factor before quoting
what a link delivers.

The block-specific trap is reading a dB-per-length figure as a linear percentage: attenuation compounds multiplicatively, and the tempting step of multiplying the per-km loss by the distance and subtracting from 100% instead of exponentiating errs by orders of magnitude over long paths.

</div>
</details>

:::

## Cross-References

- **[Maxwell's Equations](/3-electromagnetism/maxwell-s-equations/)**: The electromagnetic wave equation is derived from Maxwell's equations in free space by taking curls of Faraday's and Ampere-Maxwell's laws.
- **[Electrodynamics](/3-electromagnetism/electrodynamics/)**: Electrodynamics provides the foundation for understanding how changing electric and magnetic fields propagate as waves.
- **[Interference](/4-optics-and-waves/interference/)**: The superposition of wave solutions to the wave equation produces interference patterns used in Young's double slit and Fabry-Perot interferometers.
- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Optical Fibres](/4-optics-and-waves/optical-fibres/)
- [Coherence](/4-optics-and-waves/coherence/)
- [Coherence Theory](/4-optics-and-waves/coherence-theory/)
- [Coherence Theory](/4-optics-and-waves/coherence-theory-16/)
- [Common Pitfalls](/4-optics-and-waves/common-pitfalls/)
