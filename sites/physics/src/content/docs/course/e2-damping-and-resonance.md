---
title: "E2: Damping and Forcing: Resonance"
description: "Why damping sets both the decay and the peak, the Q factor as the resonator's biography, the driven-oscillator response with its width and height, and the honest physics behind Tacoma Narrows and the Millennium Bridge."
date: 2026-11-30T00:00:00+00:00
tags:
  - physics
  - course
  - stage-e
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
    {"name": "Stage E", "url": "https://physics.wyattau.com/course/"},
    {"name": "E2: Resonance", "url": "https://physics.wyattau.com/course/e2-damping-and-resonance/"}
  ]
}
</script>

**Recall prompts.** Before reading: what happens when you push a swing
at exactly its natural frequency? What limits the amplitude's growth?
What does a high Q mean physically? Failure to answer is the signal to
read closely.

**The Defect.** Resonance is taught as a slogan, "push at the natural
frequency and the amplitude blows up," with damping mentioned as a
complication and the Q factor left out entirely. That leaves the
student unable to say why real resonators have finite peaks, why the
peak's width and height trade against each other, or why a bell rings
for seconds while a car's suspension must not ring at all. The second
defect is the copied explanation: Tacoma Narrows is cited as "resonance"
in textbooks that should know better, and the citation teaches students
to repeat causes they have not audited.

**The One-Line Reveal.** Damping is not a correction to resonance, it is
the thing that gives resonance its shape: the peak's height is $Q$ times
the static response and its width is $\omega_0/Q$, so a resonator's
ring-down time and its amplification are the same number, $Q$, worn in
two costumes.

**History.** The mathematics is eighteenth and nineteenth century, but
the public story is engineering. The Broughton Suspension Bridge
(Manchester, 1831) collapsed under marching soldiers, and the Angers
cable bridge disaster (1850) killed over two hundred, which is why
militaries ordered troops to break step on bridges. Tacoma Narrows
fell on 7 November 1940, four months after opening, and the film of
its torsional death became physics' most-watched clip; the "resonance"
explanation in textbooks was corrected in the engineering literature:
the bridge was destroyed by aeroelastic flutter, a self-feeding
interaction between the wind and the deck's motion, not by a periodic
push matching a natural frequency. London's Millennium Bridge opened
on 10 June 2000 and closed after two days: pedestrians' lateral sway
synchronised with the deck's lateral mode, a human-structure feedback
called synchronous lateral excitation, fixed by dampers rather than by
a new bridge. Both failures are in this chapter because both are
resonance's neighbours, and the difference is the lesson.

## 1. The Damped Oscillator

Add a drag force $-c\,v$ to E1's spring:

$$
m\ddot{x} + c\dot{x} + kx = 0
$$

With $\gamma = c/m$, the underdamped solution is a sinusoid with an
exponential envelope:

$$
x(t) = A\,e^{-\gamma t/2}\cos(\omega_d t + \varphi), \qquad
\omega_d = \sqrt{\omega_0^2 - \gamma^2/4}
$$

Three regimes divide the behaviour: underdamped ($\gamma < 2\omega_0$)
rings with decaying swings, critically damped ($\gamma = 2\omega_0$)
returns fastest without overshooting, and overdamped ($\gamma >
2\omega_0$) crawls back without ringing at all. Door closers are
critically damped by design; bells are far underdamped. The quality
factor packages the decay:

$$
Q = \frac{\omega_0}{\gamma}
$$

a high-Q oscillator rings for about $Q$ periods before its energy
falls by $e^{-2\pi}$, and a low-Q one dies within a cycle or two.

## 2. The Driven Oscillator and Its Peak

Drive the damped spring with $F_0\cos(\omega t)$ and the steady-state
amplitude is

$$
A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + (\gamma\omega)^2}}
$$

The denominator is smallest near $\omega_0$, and the peak sits at

$$
\omega_r = \sqrt{\omega_0^2 - \frac{\gamma^2}{2}}
$$

slightly below the natural frequency, approaching it as damping
vanishes. At the peak the amplitude is amplified roughly $Q$ times
over the static response, and the peak's width between half-power
points is $\Delta\omega \approx \gamma = \omega_0/Q$. So $Q$ sets both
the height and the sharpness, and the two cannot be chosen
independently: a radio's tuner is high-Q (sharp, selective), a car's
suspension is low-Q (broad, forgiving). Phase matters too: below
resonance the response follows the force, above it the response is
inverted, and at resonance the velocity is exactly in phase with the
force, which is why driving at resonance is so effective, the push
always arrives at the right moment of the swing.

**Ponder (attempt the bridge).** Attempt to explain Tacoma Narrows as
resonance, then audit the explanation: what would the periodic push
have to be, and what does the film show about the source of energy?
Then attempt the flutter explanation and decide which one the
evidence supports.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Resonance needs a periodic driving force at the natural frequency, and
a steady wind supplies no such period. The film shows the deck
twisting steadily, and the mechanism is flutter: the deck's torsion
changes the wind's angle of attack, the changed aerodynamic force
feeds more torsion, and the feedback loop extracts energy from the
airflow monotonically. It is self-excitation, closer to a violin
string driven by a bow (a steady source turned into oscillation by
feedback) than to a swing pushed periodically. The evidence supports
flutter: the wind was steady, the mode was torsional, and modern
bridges are wind-tunnel tested for flutter speed, not for resonance
with the wind. The textbook version survives because "resonance" is
the phrase on hand, which is exactly how unaudited causes propagate.

</div>
</details>

**Ponder (attempt the trade).** A bell and a car suspension are both
mass-spring systems. Attempt to decide which should have high Q and
which low, what each choice costs, and where the damping comes from in
each device.

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

The bell wants high Q: it stores energy as sound and releases it
slowly, and its damping is radiation into the air plus internal
friction in the bronze. The suspension wants low Q: it must absorb a
bump once and return to rest, so shock absorbers dissipate the energy
in oil deliberately. The cost of high Q is selectivity and long
ringing (a bell sounds long but would make a terrible isolator); the
cost of low Q is weak amplification and broad response (a suspension
cannot amplify anything, which is the point). Q is not a quality
score, despite the name: it is a design parameter, and the right value
depends on whether you are storing energy or destroying it.

</div>
</details>

:::note[Quick check]

1. (E) A system with $m = 0.5\,\text{kg}$, $k = 200\,\text{N/m}$, and
   $c = 4\,\text{N}\,\text{s/m}$: compute $\omega_0$, $\gamma$, and $Q$.
2. (E) For the same system, compute the decay time for the amplitude to
   fall to $1/e$, and the number of swings visible before the motion
   is effectively gone.
3. (M) Compute the resonance frequency $\omega_r$ versus $\omega_0$, and
   decide how much the peak moves for this damping level.
4. (M) Derive the half-power width $\Delta\omega \approx \gamma$ from the
   response formula, and state what it measures physically.
5. (M) Trap: "at resonance the amplitude grows without limit." Decide the
   three things that stop it in real systems.
6. (M) A radio tuner needs to separate stations $200\,\text{kHz}$ apart at
   $100\,\text{MHz}$. Estimate the Q required, and decide why the
   filter is electrical rather than mechanical.
7. (H) The Taipei 101 damper is a $660\,\text{t}$ pendulum tuned to the
   building's $6.7\,\text{s}$ sway period. Compute the pendulum length,
   and decide what the damper does with the building's energy.
8. (H) Synthesise with E1 and C3: the response peak sits at
   $\sqrt{\omega_0^2 - \gamma^2/2}$. Decide what this means for the
   resonance of two wells of different curvature at equal damping, and
   which well rings longer.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** $\omega_0 = \sqrt{200/0.5} = 20\,\text{rad/s}$;
$\gamma = c/m = 8\,\text{s}^{-1}$; $Q = 20/8 = 2.5$, a low-Q system. The tempting shortcut is driving at the natural frequency to maximise amplitude in every damped system; the error is that damping shifts the peak below the undamped frequency, and the shift is the resonance's signature.
**2.** Envelope $e^{-\gamma t/2}$ gives $\tau = 2/\gamma =
0.25\,\text{s}$; with period $0.31\,\text{s}$, about one visible swing
before the motion dies: the car-suspension regime.
**3.** $\omega_r = \sqrt{400 - 32} = 19.2\,\text{rad/s}$ against
$\omega_0 = 20$: a $4\%$ shift, small because $Q$ is small but the
damping is moderate; at $Q = 50$ the shift would be $0.01\%$.
**4.** Set the denominator's damping term equal to the detuning term
at half power: $(\gamma\omega)^2 \approx (\omega_0^2 - \omega^2)^2$
gives $\Delta\omega \approx \gamma$. It measures how far you can push
the drive before the response halves: the resonator's selectivity.
**5.** Damping removes energy at a rate that balances the drive at a
finite amplitude; nonlinearity detunes the oscillator as it grows
(the frequency shifts away from the drive); and failure, the spring
breaks or the bridge falls, ends the experiment. The unbounded
amplitude is a property of the linear equation, not of any device.
**6.** $Q \approx f/\Delta f = 10^8/2\times10^5 = 500$; electrical LC
circuits reach $Q$ in the hundreds with ordinary components, while
building-sized or
mechanical resonators at $100\,\text{MHz}$ are impractical, which is
why tuning is done in the electronics.
**7.** $L = g(T/2\pi)^2 = 9.81(6.7/6.283)^2 \approx 11.2\,\text{m}$;
the damper is tuned slightly detuned from the building's mode so that
it absorbs vibrational energy and dissipates it internally, reducing
the sway amplitude by tens of percent on windy days.
**8.** The stiffer well has larger $\omega_0$, so at equal $\gamma$ it
has higher $Q = \omega_0/\gamma$ and rings longer, with a taller,
narrower peak: the curvature that C3 set and E1's frequency used now
decides the resonator's lifetime.

</div>
</details>

:::

## Worked Example: The Quarter-Car Suspension

**Problem.** One corner of a car carries $m = 250\,\text{kg}$ on a
spring of $k = 20{,}000\,\text{N/m}$. Compute the natural frequency, the
damping coefficient for critical damping, and the response for a shock
absorber providing $35\%$ of critical damping. Decide whether the
suspension is underdamped and what that buys.

**Solution.** The natural frequency is

$$
\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{80} \approx 8.94\,\text{rad/s},
\qquad f_0 \approx 1.42\,\text{Hz}
$$

Critical damping needs $c_\text{crit} = 2\sqrt{km} = 2\sqrt{5\times10^6}
\approx 4472\,\text{N}\,\text{s/m}$. At $\zeta = 0.35$, the absorber
provides $c \approx 1565\,\text{N}\,\text{s/m}$, giving
$\gamma = c/m = 6.26\,\text{s}^{-1}$ and

$$
Q = \frac{\omega_0}{\gamma} \approx 1.4, \qquad
\omega_r = \sqrt{\omega_0^2 - \gamma^2/2} \approx 7.9\,\text{rad/s}
$$

The system is underdamped but barely: about one visible overshoot per
bump, peak amplification under $1.6\times$, and a broad response with
no sharp resonance to catch a road's periodicities. Push damping toward
critical and the ride stiffens with no overshoot; cut it toward $Q = 5$
and the car bounces several times per bump. The $35\%$ choice is the
engineering compromise between isolation (needs low force) and
settlement (needs fast decay), computed from the same numbers this
chapter's response formula carries. $\blacksquare$

## Common Pitfalls

- **Calling every oscillator failure "resonance."** Flutter, galloping,
  and vortex shedding are self-excited instabilities with their own
  mechanisms; resonance needs a periodic drive at a natural frequency.
- **Confusing resonance frequency with natural frequency.** Damping
  pulls the peak to $\sqrt{\omega_0^2 - \gamma^2/2}$, measurably below
  $\omega_0$ at low Q.
- **Reading Q as a quality score.** It is a decay-to-bandwidth ratio;
  high Q is right for storing and selecting, low Q for absorbing and
  isolating.
- **Forgetting the phase flip.** The response leads below resonance and
  inverts above it; driving slightly above resonance is the standard
  trick for vibration isolation, because then the transmitted force
  opposes the motion.

## Cross-References

- **[E1: Oscillators](/course/e1-oscillators/)**: the undamped motion
  this chapter's $\gamma$ modifies.
- **[E4: Superposition and Music](/course/e4-superposition-and-music/)**:
  the standing-wave resonances of strings and pipes, each with its own
  Q.
- **[D4: Tides](/course/d4-tides-and-three-bodies/)**: the Bay of
  Fundy as a resonant bay, and why its amplification beats the open
  ocean's.
- **[C5: Angular Momentum](/course/c5-angular-momentum-conservation/)**:
  nutation dampers, the spacecraft version of a shock absorber.
