---

date: 2026-07-23T21:57:32+01:00
title: Special Relativity and Electromagnetism -- Electromagnetism (12_special relativity and electromagnetism 12)
tags:
  - Physics
  - University
description: "Study notes for Special Relativity and Electromagnetism with worked examples, practice problems, and key concepts for exam preparation."
---

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "physics", "url": "https://physics.wyattau.com"}, {"name": "3 Electromagnetism", "url": "https://physics.wyattau.com/3-electromagnetism"}, {"name": "12_special Relativity And Electromagnetism 12", "url": "https://physics.wyattau.com/3-electromagnetism/special-relativity-and-electromagnetism-12"}]}

</script>

**History.** Minkowski's 1908 geometry gave Maxwell's theory its final classical form: the four equations became one vector equation and one geometric identity, and Minkowski opened his colloquium with the line that space and time by themselves were doomed to fade away. The field's [momentum](/glossary/) had a stranger afterlife: Feynman's disk, a charged disk above a solenoid, sits perfectly still while the current flows, then spins when the current shuts off, because the momentum was never in the machinery, it was in the fields. And the field [angular momentum](/glossary/) of a charge-monopole pair, Dirac found in 1931, is quantised in units of hbar over two, which would make every charge in the universe an integer multiple if a single monopole exists anywhere.

**Ponder (attempt the counting).** The tensor $F^{\mu\nu}$ is a 4 by 4 matrix, so 16 slots. Attempt the accounting: what does antisymmetry $F^{\mu\nu} = -F^{\nu\mu}$ delete from the count, what does the zero diagonal delete, and how do the survivors split between $\mathbf{E}$ and $\mathbf{B}$? Then attempt the reverse: why could no symmetric object of the same rank carry the fields?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Antisymmetry deletes the 6 pairs above the diagonal (each is the negative of its partner); the zero diagonal deletes 4 more (antisymmetry forces it anyway); survivors: $16 - 6 - 4 = 6$, splitting as 3 electric and 3 magnetic. The reverse: a symmetric tensor cannot mix the fields the way boosts demand, since the boost's minus sign, $\Lambda$'s off-diagonal $-\gamma\beta$, is exactly the antisymmetry at [work](/glossary/). Six numbers, one object: the count is the unification made arithmetic.

</div>
</details>

### 12.1 Covariant Formulation

Maxwell's equations in covariant form using the field tensor $F^{\mu\nu}$:

$$
\partial_\mu F^{\mu\nu} = \mu_0 J^\nu \quad \text{(inhomogeneous)}
$$

$$
\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0 \quad \text{(homogeneous / Bianchi identity)}
$$

The electromagnetic field tensor:

$$
F^{\mu\nu} = \begin{pmatrix} 0 & -E_x/c & -E_y/c & -E_z/c \\ E_x/c & 0 & -B_z & B_y \\ E_y/c & B_z & 0 & -B_x \\ E_z/c & -B_y & B_x & 0 \end{pmatrix}
$$

The dual tensor: $\tilde{F}^{\mu\nu} = \frac{1}{2}\epsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}$.

The Lorentz force: $f^\mu = qF^{\mu\nu}u_\nu$ where $u^\nu = \gamma(c, \mathbf{v})$ is the
four-[velocity](/glossary/).

### 12.2 Lorentz Transformation of Fields

Under a boost with velocity $v$ along the $x$-axis:

$$
E'_x = E_x, \quad B'_x = B_x
$$

$$
E'_y = \gamma(E_y - vB_z), \quad B'_y = \gamma\!\left(B_y + \frac{v}{c^2}E_z\right)
$$

$$
E'_z = \gamma(E_z + vB_y), \quad B'_z = \gamma\!\left(B_z - \frac{v}{c^2}E_y\right)
$$

**Key insight:** $\mathbf{E}$ and $\mathbf{B}$ mix under Lorentz transformations. What appears as a
pure [electric field](/glossary/) in one frame becomes a mixture of electric and magnetic fields in another. There
is no frame-independent distinction between $\mathbf{E}$ and $\mathbf{B}$.

**Invariants:** $E^2 - c^2B^2$ and $\mathbf{E}\cdot\mathbf{B}$ are Lorentz invariants. A pure
radiation field ($E = cB$, $\mathbf{E}\perp\mathbf{B}$) satisfies both invariants being zero.

**Ponder (attempt the hiding place).** A charged disk sits above a solenoid carrying a steady current. Everything is at rest, yet $\mathbf{E} \times \mathbf{B} \ne 0$ in the space between: field momentum $\mathbf{g} = \varepsilon_0 \mathbf{E} \times \mathbf{B}$ exists in the static configuration. Attempt the bookkeeping: what happens to that momentum when the solenoid's current decays, and what does the disk do?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The decaying current induces an azimuthal $\mathbf{E}$ (Faraday), which exerts $q\mathbf{E}$ on the disk's charge: the disk spins up. Its angular momentum is exactly the field angular momentum $\int \mathbf{r} \times \mathbf{g}\, d^3r$ that evaporated with the fields: the books balance locally, no [torque](/glossary/) acted at a distance. The momentum was hiding in the static fields all along, which is the deepest answer to 'where is the momentum': in the fields, and only the field equations keep the ledger.

</div>
</details>

### 12.3 Electromagnetic Field Momentum and Angular Momentum

**Field momentum density:**

$$
\mathbf{g} = \frac{\mathbf{S}}{c^2} = \varepsilon_0\mathbf{E} \times \mathbf{B}
$$

**Field angular momentum:** $\mathbf{L} = \int \mathbf{r} \times \mathbf{g}\, d^3r$.

**Conservation:**
$\frac{d}{dt}\left(\mathbf{p}_{\text{mech}} + \mathbf{p}_{\text{field}\right) = 0}$.

For a charge and a magnetic monopole (if they exist), the field angular momentum
$\mathbf{L} = -qg\hat{\mathbf{r}}/(4\pi)$ is quantised in units of $\hbar/2$ Leading to the Dirac
charge quantisation condition $eg = n\hbar/2$.

### 12.4 Key Relationships

<div class="table-wrap">

| Quantity              | 3-vector form              | 4-vector / tensor form              |
| --------------------- | -------------------------- | ----------------------------------- |
| Potential             | $\phi$, $\mathbf{A}$       | $A^\mu = (\phi/c, \mathbf{A})$      |
| Fields                | $\mathbf{E}$, $\mathbf{B}$ | $F^{\mu\nu} = \partial^\mu A^\nu - \partial^\nu A^\mu$ |
| Charge-current        | $\rho$, $\mathbf{J}$       | $J^\mu = (c\rho, \mathbf{J})$       |
| Force density         | $\rho\mathbf{E} + \mathbf{J}\times\mathbf{B}$ | $f^\mu = F^{\mu\nu}J_\nu$ |
| Energy-momentum       | $u = \frac{1}{2}(\varepsilon_0 E^2 + B^2/\mu_0)$, $\mathbf{S}$ | $T^{\mu\nu}$ |

</div>

## Intuition

[Special relativity](/glossary/) and electromagnetism are inseparable: Maxwell's equations are already relativistically correct, and the electric and magnetic fields are merely different aspects of a single electromagnetic field tensor. What one observer calls a pure electric field, a moving observer sees as a mixture of electric and magnetic components. The field tensor $F^{\mu\nu}$ packages all six field components into a single mathematical object that transforms cleanly under Lorentz boosts. The Lorentz force law becomes a compact four-vector equation, and the [conservation of energy](/glossary/)-momentum extends to include field contributions. The key physical picture is that electricity and magnetism are not separate forces but different faces of the same relativistic coin, unified by the geometry of spacetime.

### 12.5 Common Pitfalls

- **Assuming $\mathbf{E}$ and $\mathbf{B}$ transform independently.** They do not; the field tensor
  transforms as a whole under Lorentz boosts. A pure electric field in one frame becomes a mixture
  in another.
- **Confusing the dual tensor $\tilde{F}^{\mu\nu}$ with $F^{\mu\nu}$.** The dual swaps electric and
  magnetic fields ($\mathbf{E} \to c\mathbf{B}$, $\mathbf{B} \to -\mathbf{E}/c$) and is used in the
  homogeneous Maxwell equation $\partial_\mu \tilde{F}^{\mu\nu} = 0$.
- **Forgetting that $F^{\mu\nu}$ is antisymmetric.** This antisymmetry encodes the fact that there
  are six independent field components (three for $\mathbf{E}$, three for $\mathbf{B}$).
- **Misapplying the Lorentz force formula.** The relativistic Lorentz force $f^\mu = qF^{\mu\nu}u_\nu$
  gives the four-force, not the three-force. The spatial components reduce to
  $d\mathbf{p}/dt = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ in the non-relativistic limit.

### 12.6 Worked Examples

**Problem 1.** Show that $\mathbf{E}\cdot\mathbf{B}$ is a Lorentz invariant.

**Solution.** $\mathbf{E}\cdot\mathbf{B}$ is proportional to $\frac{1}{4}\tilde{F}^{\mu\nu}F_{\mu\nu}$.
Since this is a full contraction of two tensors, it is a scalar and thus invariant. Explicitly:
$\tilde{F}^{\mu\nu}F_{\mu\nu} = -4\mathbf{E}\cdot\mathbf{B}/c$. Under any Lorentz transformation,
both $F^{\mu\nu}$ and $\tilde{F}^{\mu\nu}$ transform as tensors, so their contraction is invariant.
$\blacksquare$

**Problem 2.** Derive the transformation of the Poynting vector under a Lorentz boost.

**Solution.** $\mathbf{S} = \mathbf{E} \times \mathbf{B} / \mu_0$ transforms as part of the
energy-momentum tensor $T^{\mu\nu}$. The components $T^{0i} = S_i/c$ transform under a boost:
$S'_x = S_x$, $S'_y = \gamma(S_y - v u)$, $S'_z = \gamma(S_z + v u)$ where $u$ is the energy density.
This shows that energy flux in one frame contributes to energy density in another. $\blacksquare$

### 12.7 Applications

- **Particle physics:** The covariant formulation is essential for quantum electrodynamics (QED),
  where $F^{\mu\nu}$ couples to the Dirac field via minimal coupling $\partial^\mu \to D^\mu$.
- **Plasma physics:** Relativistic plasmas require the covariant formulation for correct treatment
  of high-energy particle motion in strong electromagnetic fields.
- **Astrophysics:** Pulsar electrodynamics and magnetar fields involve enormous Lorentz factors
  where the field transformation laws govern radiation emission mechanisms.
- **Accelerator physics:** The design of particle accelerators requires precise knowledge of how
  electromagnetic fields appear in the rest frame of relativistic particle bunches.

<details>
<summary>Worked Example 12.1: Fields of a Moving Point Charge</summary>

A point charge $q$ at rest at the origin has
$\mathbf{E} = q\hat{\mathbf{r}}/(4\pi\varepsilon_0 r^2)$, $\mathbf{B} = 0$.

In a frame moving with velocity $v$ along the $x$-axis, the fields at the boosted position are:

$$
E'_y = \gamma\frac{qy'}{4\pi\varepsilon_0(r'^2 + \gamma^2 v^2 t'^2)^{3/2}}, \quad B'_z = -\frac{v}{c^2}E'_y
$$

At $t' = 0$: $\mathbf{E}'$ is still radial (from the instantaneous position) but with an enhanced
transverse component by factor $\gamma$. The magnetic field is
$\mathbf{B}' = -\mathbf{v} \times \mathbf{E}'/c^2$ Circulating around the direction of motion.

The Poynting vector $\mathbf{S}' = \mathbf{E}' \times \mathbf{B}'/\mu_0$ is nonzero even for a
uniformly moving charge (it points outward and forward, indicating energy flow in the direction of
motion).

For ultrarelativistic motion ($\gamma \gg 1$): the fields are concentrated in a thin disk of angular
width $\sim 1/\gamma$ around the plane perpendicular to the motion. This is the basis of
**synchrotron radiation** patterns.

</details>

:::note[Quick check]

1. (E) From the printed matrix, extract $F^{12}$, $F^{13}$, and $F^{23}$, and state which magnetic component each carries.
2. (M) Show that $f^\mu = q F^{\mu\nu} u_\nu$ reduces to $d\mathbf{p}/dt = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$: identify the $\gamma$ factors and take the non-relativistic limit of the spatial part.
3. (M) Prove $F^{\mu\nu} = -F^{\nu\mu}$ directly from the definition $F^{\mu\nu} = \partial^\mu A^\nu - \partial^\nu A^\mu$, and count the independent components.
4. (M) Sort Maxwell's four equations into the two tensor statements, decide which is inhomogeneous (source-carrying) and which is homogeneous, and match the homogeneous one to the dual tensor.
5. (M) Trap: 'under a Lorentz boost, $\mathbf{E}$ and $\mathbf{B}$ each transform separately, like ordinary vectors.' Decide what is wrong, and state what object transforms as a whole.
6. (M) Apply the dual transformation ($\mathbf{E} \to c\mathbf{B}$, $\mathbf{B} \to -\mathbf{E}/c$) to a plane wave with $\mathbf{E} = E_0\hat{\mathbf{x}}$, $\mathbf{B} = (E_0/c)\hat{\mathbf{y}}$, and decide what kind of transformation this is, given that both invariants survive untouched.
7. (M) A charge $q$ sits a distance $r$ from a small magnetic dipole $\mathbf{m}$. Compute the field momentum $\mathbf{p}_\text{field} = \mathbf{m} \times \mathbf{E}/c^2$, and decide how anything static can carry momentum.
8. (H) Synthesise: the charge-monopole field angular momentum $L = qg/(4\pi)$ quantised in units of $\hbar/2$ gives Dirac's $eg = n\hbar/2$. Decide what a single confirmed monopole would do to charge quantisation, and why the classical theory cannot deliver that conclusion alone.

<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $F^{12} = -B_z$, $F^{13} = +B_y$, $F^{23} = -B_x$ in the printed convention: the magnetic components live in the spatial block, and each off-diagonal slot is one signed field component. The tempting shortcut is boosting to the rest frame and back without tracking simultaneity; the error is that field components mix under Lorentz transformations, so frame-by-frame reasoning must bookkeep the tensor, not the vector. **2.** The spatial part is $f^i = q(F^{i0}u_0 + F^{ij}u_j) = q\gamma(E_i + (\mathbf{v} \times \mathbf{B})_i)$; dividing the force rate by $\gamma$ to get $d\mathbf{p}/dt$ leaves $q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$: the three-force survives as the $\gamma \to 1$ shadow of a four-force. **3.** Swapping $\mu$ and $\nu$ exchanges the two terms: $F^{\nu\mu} = \partial^\nu A^\mu - \partial^\mu A^\nu = -F^{\mu\nu}$. Count: $16 - 4$ diagonal (forced zero) $- 6$ mirrored pairs $= 6$ independent, three electric and three magnetic. **4.** Inhomogeneous: $\partial_\mu F^{\mu\nu} = \mu_0 J^\nu$, carrying Gauss and Ampere-Maxwell: sources appear. Homogeneous: $\partial_\mu \tilde{F}^{\mu\nu} = 0$, carrying Faraday's law and the no-monopole condition: pure geometry, no sources, the dual tensor's job. **5.** Wrong: they are the rows and columns of one tensor, and a boost mixes them the way a rotation mixes x and y. $F^{\mu\nu}$ transforms as a whole, $F' = \Lambda F \Lambda^T$; a pure electric field in one frame is generically a mixture in every other, as the invariants classify. **6.** The transformed fields are $\mathbf{E}' = c\mathbf{B} = E_0\hat{\mathbf{y}}$ and $\mathbf{B}' = -\mathbf{E}/c = -(E_0/c)\hat{\mathbf{x}}$: the wave's polarisation rotates by a quarter turn and reverses. Both invariants stay zero, so this is a symmetry of null fields, the duality rotation: physically distinct only if monopoles existed to break it. **7.** $\mathbf{p}_\text{field} = \mathbf{m} \times \mathbf{E}/c^2 = \mu_0 q(\mathbf{m} \times \hat{\mathbf{r}})/(4\pi r^2)$, nonzero despite total stasis: the crossed static fields carry momentum density $\varepsilon_0 \mathbf{E} \times \mathbf{B}$. Static momentum is fine because momentum conservation counts the fields, not only the machinery. **8.** One confirmed monopole would force every charge in the universe to $eg = n\hbar/2$: charge quantisation explained rather than observed. The classical theory supplies the angular momentum $L = qg/4\pi$ but not the quantisation: the $\hbar/2$ enters from quantum mechanics, so the conclusion is a quantum flag planted in a classical chapter, and no monopole has ever been found.

</div>
</details>

:::

## Cross-References

- [Electromagnetic Waves](/3-electromagnetism/electromagnetic-waves/) -- The plane-wave solutions and energy-momentum tensor provide the starting point for the covariant field analysis.
- [Special Relativity and Electromagnetism (Ch. 7)](/3-electromagnetism/special-relativity-and-electromagnetism/) -- The field tensor and Lorentz transformation laws are developed in detail in the earlier chapter on special relativity.
- [Radiation from Accelerating Charges](/3-electromagnetism/radiation-from-accelerating-charges/) -- The synchrotron radiation patterns arise from the field configurations of ultrarelativistic charges treated here.

- [Calculus](https://mathematics.wyattau.com/docs/calculus)
- [Linear Algebra](https://mathematics.wyattau.com/2-linear-algebra/)
- [Vector Calculus](https://mathematics.wyattau.com/docs/vector-calculus)
- [Quantum Computing](https://computer-science.wyattau.com/docs/quantum-computing)

## Related in this track

- [Advanced Electrodynamics](/3-electromagnetism/advanced-electrodynamics/)
- [Electrodynamics](/3-electromagnetism/electrodynamics/)
- [Electromagnetic Waves](/3-electromagnetism/electromagnetic-waves/)
- [Magnetostatics](/3-electromagnetism/magnetostatics/)
