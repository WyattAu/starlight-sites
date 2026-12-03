---
title: "H7: AC Circuits and Resonance"
description: "The war of the currents that Edison lost on I-squared-R arithmetic: rms values, reactances of coils and capacitors, the RLC resonance frequency, the power factor your utility bills, and the tuned circuit inside every radio."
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
    {"name": "H7: AC Circuits", "url": "https://physics.wyattau.com/course/h7-ac-circuits-and-resonance/"}
  ]
}
</script>

**Recall prompts.** Before reading: what does "120 volts AC" mean,
when the peak is higher? What do capacitors and inductors do to AC
that resistors do not? What happens when drive frequency matches a
circuit's natural frequency? Failure to answer is the signal to read
closely.

**The Defect.** AC circuits are taught as impedance formulas, and
three things vanish. The rms value, the number every wall socket
quotes, is a *power equivalence*, not an average, and the distinction
matters when the peak is $1.4$ times the quoted value. Inductors and
capacitors do not dissipate: they *store and return* energy, which is
why they introduce phase shifts and why their opposition ("reactance")
costs no joules. And resonance is E2's peak rebuilt from circuit
parts: the same Q, the same sharpness trade, now with a frequency
$1/\sqrt{LC}$ that the radio industry tuned the whole twentieth
century around.

**The One-Line Reveal.** AC's rms value makes it power-equivalent to
DC, resistors burn with $I^2R$ while inductors and capacitors merely
phase-shift, and the series RLC circuit's impedance collapses at
$\omega_0 = 1/\sqrt{LC}$: resonance, with E2's peak height-width
trade priced in ohms.

**History.** The "war of the currents" ran through the 1880s-90s:
Thomas Edison's DC empire against George Westinghouse and Nikola
Tesla's polyphase AC. Edison staged public electrocutions of animals
and backed the first electric chair (1890) to brand AC as deadly;
Westinghouse lit the 1893 Chicago World's Fair with Tesla's
polyphase system and powered Niagara Falls in 1896, and the war
ended on arithmetic, not safety: H6's $I^2R$ line losses fall with
transmission voltage, transformers (H3's induction in a core)
transform it only if the current alternates, and DC offered no
cheap transformer. The safety campaigns left a permanent popular
muddle, which this chapter's traps repair. Resonance became radio:
every receiver from Hertz's loop to the superheterodyne tunes with
an RLC circuit, and the $1/\sqrt{LC}$ dial was twentieth-century
engineering's most-turned knob.

## 1. RMS: the Power Equivalence

The wall socket's $120\,\text{V}$ (rms) means $V(t) = V_0\sin(\omega t)$
with peak

$$
V_0 = \sqrt{2}\,V_\text{rms} \approx 170\,\text{V}
$$

The rms is defined so that AC and DC of the same number deliver the
same average power to a resistor:

$$
P_\text{avg} = I_\text{rms}^2 R = V_\text{rms}^2/R
$$

The $\sqrt{2}$ factors float through every AC calculation, and the
insulation on your wiring must survive the $170\,\text{V}$ peak, not
the quoted rms.

## 2. Reactance, Impedance, and the Resonant Peak

Inductors and capacitors oppose AC with *reactance*, measured in
ohms but burning nothing:

$$
X_L = \omega L \ \ (\text{voltage leads current}), \qquad
X_C = \frac{1}{\omega C} \ \ (\text{current leads voltage})
$$

A series RLC circuit's total opposition is the impedance

$$
Z = \sqrt{R^2 + (X_L - X_C)^2}
$$

with current $I = V_\text{rms}/Z$. As frequency sweeps, $X_L$ grows
and $X_C$ shrinks; they cancel exactly at

$$
\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}
$$

where $Z = R$ and the current peaks, E2's resonance with circuit
coordinates. The phase difference $\tan\varphi = (X_L - X_C)/R$
explains the power factor: at resonance the circuit looks purely
resistive, and the utility's meters bill only the in-phase power.

**Ponder (attempt the war).** Attempt to decide the War of Currents
on physics alone: what could DC not do that AC could, what role did
H3's transformer play, and what did Edison's safety campaign get
right that the record should keep?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

DC of Edison's era could not have its voltage transformed cheaply:
long lines had to run at lamp voltage, and $I^2R$ losses ate the
grid. AC steps up for transmission and down for use, so power moved
at $100{,}000\,\text{V}$ and arrived at $110$: the transformer, built
on Faraday's induction, was the war's decisive weapon. Edison was
right that higher voltage is more dangerous per contact, and the
campaign's underlying physics (H6's energy delivered, not volts
alone) was sound; what lost the war was that no DC transformer
existed. Today HVDC transmission revives his current for exactly
the lines where AC's reactance hurts: physics won twice, at
different distances.

</div>
</details>

**Ponder (attempt the tank).** At resonance, current peaks. Attempt
to audit where the energy is during a cycle: what do $L$ and $C$ do
with the joules they borrow, and why does the source only pay the
resistor?

<details class="wn-spoiler">
<summary>The resolution</summary>
<div class="wn-spoiler-body">

Energy sloshes between the capacitor's field ($\tfrac{1}{2}CV^2$,
G5's storage) and the inductor's field ($\tfrac{1}{2}LI^2$), trading
twice per cycle at rate $\omega_0$: a tank circuit ringing like E2's
high-Q bell. The source only supplies what the resistor dissipates,
plus whatever primed the tank; at exact resonance the current is in
phase with the drive, the power factor is one, and the peak's height
is $Q = \omega_0 L/R$ times the off-resonance response. The same
energy bookkeeping as E2's wheel and bell, with copper and vacuum
for the spring and flywheel.

</div>
</details>

:::note[Quick check]

1. (E) Compute the peak voltage of a $230\,\text{V}$ rms supply, and the
   rms current for a $2\,\text{kW}$ kettle.
2. (E) Compute $X_L$ for $L = 50\,\text{mH}$ at $60\,\text{Hz}$, and
   $X_C$ for $C = 10\,\mu\text{F}$ at the same frequency.
3. (M) A series RLC has $R = 20\,\Omega$, $L = 0.10\,\text{H}$, $C =
   10\,\mu\text{F}$. Compute $f_0$, and the current at resonance for
   $V = 20\,\text{V}$ rms.
4. (M) State what inductors and capacitors do with the energy they
   borrow, and why neither appears on your electricity bill.
5. (M) Trap: "AC won the war of currents because AC is safer." Decide
   the physics that actually decided it.
6. (M) Compute the Q of the circuit in item 3, and its bandwidth in
   hertz.
7. (H) A circuit draws $10\,\text{A}$ rms at $230\,\text{V}$ rms with
   power factor $0.6$ lagging. Compute the real power, and what a
   capacitor bank does to the factor.
8. (H) Synthesise with E2 and H3: state what the RLC peak shares with
   E2's resonance (height-width trade), and what the transformer
   and the tuned circuit each do with Faraday's law.


<details class="wn-spoiler">
<summary>Nudge</summary>
<div class="wn-spoiler-body">

See the chapter for the mechanism behind each answer; the trap vocabulary names the tempting path that fails.

</div>
</details>

<details class="wn-spoiler">
<summary>Answers</summary>
<div class="wn-spoiler-body">

**1.** Peak $V_0 = \sqrt{2} \times 230 \approx 325\,\text{V}$,
which the insulation sees twice per cycle; kettle current $I =
2000/230 \approx 8.7\,\text{A}$ rms. The tempting shortcut is adding reactances like resistances; the mistake is that inductive and capacitive reactance carry opposite phase, and the difference, not the sum, sets the impedance. **2.** $X_L = 2\pi \times 60
\times 0.05 \approx 18.8\,\Omega$; $X_C = 1/(2\pi \times 60 \times
10^{-5}) \approx 265\,\Omega$: at house frequencies, capacitors
pass, inductors resist. **3.** $f_0 = 1/(2\pi\sqrt{10^{-2} \times
10^{-5}}) = 1/(2\pi\times10^{-3.5}) \approx 159\,\text{Hz}$; at
resonance $I = V/R = 1\,\text{A}$. **4.** They store it in fields
($\tfrac{1}{2}LI^2$, $\tfrac{1}{2}CV^2$) and hand it back each half
cycle: net dissipation zero, so the meter reads only the resistor's
share, with the phase shift as the tell. **5.** AC won on
transformation economics: $I^2R$ losses demand high transmission
voltage, and only AC had a cheap transformer. AC at lamp voltage is
at least as hazardous as DC at the same voltage; the safety
campaign was marketing around a real but secondary fact.
**6.** $Q = \omega_0 L/R = (2\pi \times 159)(0.10)/20 \approx 5.0$;
bandwidth $f_0/Q \approx 32\,\text{Hz}$: a broad, forgiving peak,
the suspension-like design point. **7.** Real power $P =
VI\cos\varphi = 230 \times 10 \times 0.6 = 1380\,\text{W}$, though
the wires carry $2300\,\text{VA}$: capacitor banks cancel the
inductive lag, raising the factor toward one and freeing wire
capacity without adding a watt of load. **8.** The peak's height and
width trade through one number, Q, exactly as E2's did; the
transformer uses Faraday's law on an iron core to move voltage, and
the tuned circuit uses the same law's coupling to select a
frequency: one law, two industries.

</div>
</details>

:::

## Worked Example: The Radio's Tuned Front End

**Problem.** A receiver's input circuit has $L = 200\,\mu\text{H}$
and a variable capacitor swept from $50\,\text{pF}$ to $500\,\text{pF}$,
with coil resistance $R = 5\,\Omega$. Compute the tuning range, the
Q at mid-band, and the bandwidth there, and decide what sets how
many stations the dial can separate.

**Solution.** The tuning range spans

$$
f_\text{low} = \frac{1}{2\pi\sqrt{2\times10^{-4} \times 5\times
10^{-10}}} \approx 503\,\text{kHz}, \qquad f_\text{high} =
\frac{1}{2\pi\sqrt{2\times10^{-4} \times 5\times10^{-11}}} \approx
1.59\,\text{MHz}
$$

covering the AM broadcast band. At mid-band ($f \approx 890\,\text{kHz}$):

$$
Q = \frac{2\pi f L}{R} = \frac{2\pi \times 8.9\times10^5 \times
2\times10^{-4}}{5} \approx 224
$$

so the bandwidth is $f/Q \approx 4\,\text{kHz}$, about one AM
channel's audio width: adjacent stations at $10\,\text{kHz}$ spacing
sit far outside the peak and are rejected. Station separation is
therefore set by the coil's resistance, the one loss in the tank:
lower $R$ means higher Q, narrower windows, and more stations on the
dial, which is why receiver designers spent a century fighting
copper. $\blacksquare$

## Common Pitfalls

- **Reading rms as average.** The average of a sine is zero; the rms
is the power-equivalent, and the peak is $\sqrt{2}$ above it.
- **Calling reactance resistance.** Reactance stores and returns
energy with a phase shift; only resistance dissipates, and the
utility's power factor records the difference.
- **Believing AC's war was won on safety.** It was won on
transformation economics, with safety arguments as the campaign's
advertising; the record should credit the transformer.
- **Ignoring resonance's selectivity.** A high-Q tank amplifies only
its band; tuned circuits are filters first and amplifiers second,
which is why every receiver starts with one.

## Cross-References

- **[E2: Damping and Resonance](/course/e2-damping-and-resonance/)**:
  the peak, the Q, and the width in mechanical costume.
- **[H6: DC Circuits](/course/h6-dc-circuits/)**: the conservation
  rules that survive alternation unchanged.
- **[H3: Faraday's Induction](/course/h3-faradays-induction/)**: the
  transformer's law, and AC's reason to exist.
- **[Stage I: Optics](/hub/)**: the same wave, now at frequencies
  the eye answers.
