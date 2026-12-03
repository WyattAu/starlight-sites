---
title: "H3: Faraday's Induction: Changing Fields Make Fields"
description: "The August 1831 iron ring that kicked once and went quiet: flux and its rate of change, Lenz's minus sign as energy conservation's police, motional emf, the generator's peak voltage arithmetic, and why transformers run on AC."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-h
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
    {"name": "Stage H", "url": "https://physics.wyattau.com/course/"},
    {"name": "H3: Faraday's Induction", "url": "https://physics.wyattau.com/course/h3-faradays-induction/"}
  ]
}
</script>

**Recall prompts.** Before reading: does a coil in a steady magnetic
field produce current? What does the minus sign in Faraday's law
mean physically? Why does the world run on alternating current?
Failure to answer is the signal to read closely.

**The Defect.** Induction is taught as "changing flux makes emf," and
the sentence hides two puzzles. The first is the transient: Faraday's
original experiment kicked the galvanometer only when he *connected*
or *disconnected* the battery, and a steady current in the primary
coil did nothing, a result that confused him for weeks and that
students meet without the confusion that makes it instructive. The
second is the minus sign, presented as convention. It is not: Lenz's
sign is energy conservation's enforcement, the statement that
induction always opposes its own cause, and without it the universe
would have free energy.

**The One-Line Reveal.** The emf around a loop is the rate of change
of the magnetic flux through it, $\mathcal{E} = -d\Phi_B/dt$, and the
minus sign says the induced current always opposes the change that
made it: nature's bookkeeping refuses to be cheated, and every
generator, transformer, and induction stove is this law wearing
copper.

**History.** Michael Faraday, Director of the Royal Institution, had
written in his notebook years earlier: "Convert magnetism into
electricity." On 29 August 1831 he wound two coils on a soft iron
ring, connected the primary to a battery, and watched the secondary's
galvanometer kick once and fall silent. He had expected a steady
current; the ring delivered only a pulse at switch-on and another at
switch-off, and the weeks of follow-up (moving coils, moving
magnets, the copper disc generator spinning in a field) established
the rule: only *change* counts. Joseph Henry in Princeton had seen
the same effect by 1830 but published late, and the priority argument
ran quietly for years. Heinrich Lenz formulated the direction rule in
1834, and its meaning as energy conservation became clear once the
dynamo industry (Hippolyte Pixii's 1832 generator onward) tried to
power the world: induction delivering more than it costs would be a
perpetual-motion machine, and the minus sign is the law that says no.

## 1. Flux and Its Rate

The magnetic flux through a loop is

$$
\Phi_B = BA\cos\theta
$$

field strength times area times alignment. Faraday's law makes the
induced emf the flux's rate of change:

$$
\mathcal{E} = -N\frac{d\Phi_B}{dt}
$$

with $N$ the number of turns. Change $\Phi_B$ by moving a magnet,
moving the loop, rotating the loop, or changing $B$ itself: the law
does not care what causes the change, only that it happens. A
perfectly steady field does nothing, which is the transient's
lesson: the field is not the source, its *change* is.

## 2. Lenz's Minus Sign, and the Generator

The induced current's direction opposes the flux change: approach a
north pole and the coil's face becomes a north pole to repel it;
withdraw and the face flips to south to hold on. The minus sign is
conservation's signature. If induction aided the change, a small
nudge would grow without limit: the coil would amplify its own
disturbance forever, and the world would be a free-energy machine.
Instead, every watt extracted from a generator appears as extra
torque the crank must supply, and the throttle on a power station's
steam valve is literally where the electricity comes from.

Rotate a loop at angular speed $\omega$ in field $B$, and its flux
is $BA\cos(\omega t)$, giving

$$
\mathcal{E} = BA\omega\sin(\omega t)
$$

a sinusoidal emf with peak $BA\omega$: the generator, and the reason
the world's electricity is alternating. Alternation is not a taste;
it is what rotation produces, and transformers (H3's second gift)
work only on changing currents, which made AC the only candidate for
long-distance transmission once voltage transformation entered the
budget.

**Ponder (attempt the kick).** Faraday's ring kicked only at
switch-on and switch-off. Attempt to explain what the secondary coil
"felt" during the steady interval, and why the kick's direction
flipped between the two events.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

During the steady interval the flux through the secondary was
constant, so $d\Phi/dt = 0$ and no emf existed: the coil felt a
field but no *news* about the field. At switch-on the flux grew from
zero, and the induced current ran to oppose the growth; at
switch-off it collapsed, and the current reversed to oppose the
loss, trying to sustain what was leaving. The two kicks are the same
law run in opposite directions, and Faraday's weeks of confusion
were the discovery that the field alone is inert: only its history
of change is electrically audible.

</div>
</details>

**Ponder (attempt the minus).** Attempt to construct a world where
the induced current *aids* the flux change: start a magnet moving
toward a coil, follow the loop of cause and effect, and identify
where the free energy appears and which conservation law dies.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Aiding means the induced current's field points with the change, so
the flux grows faster, which induces more current, which grows the
flux faster still: an exponential runaway from a one-joule push. The
coil becomes a perpetual-motion engine, extracting unlimited energy
from nothing, violating C2's work-energy ledger and F4's first law
at once. Lenz's sign closes the loop: the induced current opposes
the approach, so the pusher feels drag and must pay for every joule
the coil delivers. The minus sign is not a convention; it is the
place in the equation where energy conservation lives in a
magnetic context.

</div>
</details>

:::note[Quick check]

1. (E) A loop of area $0.02\,\text{m}^2$ sits perpendicular to a field
   that grows from $0.1\,\text{T}$ to $0.5\,\text{T}$ in $0.4\,\text{s}$.
   Compute the emf, and the current for a $2\,\Omega$ loop.
2. (E) Compute the peak emf of a square loop ($10\,\text{cm}$ side,
   $50$ turns) spinning at $3000\,\text{rpm}$ in a $0.30\,\text{T}$
   field, and its rms value.
3. (M) State the four ways to change $\Phi_B$, and which one the world's
   generators use.
4. (M) Derive the motional emf of a rod of length $L$ sliding at $v$
   perpendicular to $B$, and state where the work comes from.
5. (M) Trap: "a transformer works on any current, because any current
   makes a magnetic field." Decide the error and why the world's
   grid chose AC.
6. (M) A transformer steps $230\,\text{V}$ down to $12\,\text{V}$ with a
   $100$-turn primary. Compute the secondary turns, and the primary
   current for a $24\,\text{W}$ load (ideal transformer).
7. (H) Decide why a magnet falling through a copper pipe slows to a
   crawl, and what happens to the lost potential energy.
8. (H) Synthesise with H2 and F4: state which of Ampère's and Faraday's
   laws pair as causes, and how the minus sign enforces the first
   law's ledger inside an inductor.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\mathcal{E} = A\,\Delta B/\Delta t = 0.02 \times 0.4/0.4 =
0.02\,\text{V}$; current $0.02/2 = 10\,\text{mA}$. The tempting shortcut is reading changing flux as changing field only; the mistake is that area change or orientation change drives EMF too, and a spinning loop in a constant field still induces current. **2.** Peak
$\mathcal{E}_0 = N\,BA\omega = 50 \times 0.30 \times 0.01 \times
(3000 \times 2\pi/60) = 50 \times 0.30 \times 0.01 \times 314
\approx 47.1\,\text{V}$; rms $= 47.1/\sqrt{2} \approx 33\,\text{V}$,
a wall-socket-scale number from a hand-sized coil. **3.** Change
$B$ (electromagnets), change $A$ (sliding rods), change $\theta$
(rotating loops), or move the loop through a nonuniform field
(motional emf); generators use the rotation route, converting
torque into sinusoidal emf. **4.** Charges in the moving rod feel
$q\mathbf{v}\times\mathbf{B}$ along the rod, giving
$\mathcal{E} = BLv$; the *mechanical* drag of the induced current's
opposition supplies the energy, and whoever pulls the rod pays.
**5.** A steady current makes a steady field, which induces
nothing: transformers need *changing* flux, hence AC. The grid chose
AC because only AC transforms voltages up for transmission and down
for use, and transmission losses fall as voltage squares.
**6.** $N_s = N_p V_s/V_p = 100 \times 12/230 \approx 5.2$ turns;
primary current $I_p = P/V_p = 24/230 \approx 0.10\,\text{A}$
against the secondary's $2\,\text{A}$: the transformer trades
current for voltage, conserving power ideally.
**7.** The falling magnet changes flux in the pipe, inducing eddy
currents whose fields oppose the motion (Lenz), so the magnet
terminal-velocities down the pipe; the lost potential energy becomes
heat in the copper's resistance, which is why magnetic braking is
smooth, contactless, and always lossy. **8.** Ampère's law: currents
make fields; Faraday's: changing fields make currents, the reverse
pair that closes the loop. In an inductor, pushing current against
the induced emf stores energy at $\tfrac{1}{2}LI^2$, and opening the
circuit releases it as a spark: the first law's ledger with the
minus sign as its auditor.

</div>
</details>

:::

## Worked Example: The Bicycle Dynamo

**Problem.** A bicycle dynamo spins a magnet past a coil delivering
$6\,\text{V}$ rms at $20\,\text{Hz}$ to a lamp drawing $3\,\text{W}$.
Compute the peak voltage, the current, and the extra pedalling power
the rider supplies, and decide where the drag comes from.

**Solution.** The peak emf is

$$
\mathcal{E}_0 = \sqrt{2} \times 6.0 \approx 8.5\,\text{V}
$$

The lamp's current is $I = P/V = 3/6 = 0.5\,\text{A}$ rms. The rider
must supply $3\,\text{W}$ (plus the dynamo's losses, which in
cheap hub dynamos roughly double the bill): the lamp's light is paid in leg torque, because the
induced current's field opposes the magnet's rotation, Lenz's minus
sign made mechanical. Switch off the lamp and the drag vanishes, a
fact every cyclist knows and every dynamo proves: the electrical
load, not the magnet, creates the resistance, and Faraday's law with
Lenz's sign is the contract that connects the leg's work to the
lamp's watts. $\blacksquare$

## Common Pitfalls

- **Expecting steady fields to induce.** The law's operand is
  $d\Phi/dt$, not $\Phi$: a coil parked in a field generates nothing,
  however strong.
- **Reading the minus sign as bookkeeping.** It is Lenz's law, the
  physical direction of the induced current, and the reason
  generators have drag and transformers obey conservation.
- **Forgetting the $N$ turns.** Emf scales with the loop count;
  a thousand-turn coil multiplies a tiny per-turn emf into a usable
  voltage, which is why real generators are bundles of loops.
- **Assuming induction is lossless.** Eddy currents in any nearby
  conductor heat it; transformer cores are laminated specifically to
  break the eddy paths, and the laminations are Faraday's law
  applied against itself.

## Cross-References

- **[H2: Ampere's Law](/course/h2-amperes-law/)**: the fields whose
  change this law converts.
- **[F4: The First Law](/course/f4-the-first-law/)**: the ledger the
  minus sign enforces.
- **[E2: Damping and Resonance](/course/e2-damping-and-resonance/)**:
  inductance as the third circuit element, ready for H7.
- **[H4: Maxwell's Synthesis](/course/h4-maxwells-synthesis/)**: the
  law as Maxwell inherited it, and what he added.
