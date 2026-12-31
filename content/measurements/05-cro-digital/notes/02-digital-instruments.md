Two people read the same pointer and get 7.4 and 7.5. That small quarrel, plus parallax and friction, is the limit of every pointer meter. So why not let the meter do the reading, and print the number? To do that, a voltage must be turned into a **count**. Every digital meter is a clever way of counting something: clock pulses, comparisons, or cycles.

## Digital voltmeter (DVM)

At the front there is an amplifier that takes almost no current. Then an **analog-to-digital converter (ADC)** turns the voltage into a number, and a display shows it.

```remember
Compared with a pointer meter: no reading or parallax error, high accuracy, **very high input resistance** (about 10 MΩ, so little loading), automatic range and polarity, and it can feed a computer.
```

## Number of digits and resolution

A place that can show 0 to 9 is a **full digit**. Many meters have one more place at the left that can show only **0 or 1** (the 0 is usually left dark). It is called a **half digit**. Why bother with half a digit? Because it doubles the range for very little cost: three digits stop at 999, and three and a half go on to **1999**.

![A 3½-digit display](fig:me5-digits)

Now the one rule for resolution. Think of the display and ask: **what is the smallest step it can make?** It is one count in the last digit.

**Case 1: the range is named by its full digits (1 V, 10 V, 100 V).** On the 1 V range a 3½-digit meter shows 0.000 to 1.999. The last digit is worth 0.001 V. With three full digits, 1 V is cut into $10^3$ steps. So resolution = range ÷ $10^3$. This is the textbook rule, and exam papers use it, also for a range such as 50 V: $50/1000 = 0.05$ V.

**Case 2: the maker names the same range by its top (2 V, 20 V, 200 V).** On the 2 V range the display is the very same 0.000 to 1.999. The last digit is still worth 0.001 V. There are 2000 steps from 0 to 1999, so resolution = $2/2000 = 0.001$ V. It would be wrong to say $2/1000$, because the half digit has already been counted in the "2".

Both cases are the same rule. Only the name of the range is different.

```formula
**Resolution = one count of the last digit.** $n$ = number of **full** digits.
- Ranges 1, 10, 100 V (and 50 V in APSC): resolution $= \dfrac{\text{range}}{10^n}$.
- Ranges 2, 20, 200 V of an $n\frac12$-digit meter: resolution $= \dfrac{\text{range}}{2 \times 10^n}$.
- $3\frac12$ digits: largest number **1999**; 1 V range → 0.001 V; 2 V range → 0.001 V.
```

```example The 3½-digit meter on 1 V and 50 V (JE PHE 2025)
Find the resolution of a $3\frac12$-digit voltmeter on its 1 V and 50 V ranges.
:::given $\given{n = 3}$ full digits, ranges $\given{1}$ V and $\given{50}$ V
:::find resolution on each
:::idea Three full digits make a thousand steps. The range is divided by them.
:::step Steps in the range.
$10^3 = 1000$
:::step 1 V range.
$1/1000 = 0.001$ V
:::step 50 V range.
$50/1000 = 0.05$ V
:::answer $\ans{0.001\ \text{V and } 0.05\ \text{V}}$
The official key gives the same.
:::more **A ruler with a thousand lines,** once for one metre, once for fifty.

**Wrong turns**
- 1/2000 = 0.5 mV: with the half digit: some books do; the official key here takes 10³.
- 50/3.5.
- 0.001 for both.

**What does "3½" mean?** Three places can show 0 to 9, the first only 0 or 1: up to 1999: "2000 counts". So on a "2 V" range the step is 1 mV as well ✓ the same number: 2/2000 = 1/1000: no contradiction if the range is named 2 V.

**4½ digits:** 10⁴: 0.1 mV on 1 V.

**Accuracy is something else:** ±(0.5% of reading + 1 digit): at 1.000 V: 5 mV + 1 mV = 6 mV: the last figure is then only decoration. Typical question: "50 V range, reads 10.00, ±0.5% ±2 counts": 0.05 + 0.02 ✓.

**Relation with bits:** 2000 counts ≈ 11 bits.

**Choose the range** just above the value: 0.9 V on the 50 V range would be shown as 0.90 ± 0.05: poor.
:::remember **Resolution = range/10ⁿ.** The half digit does not count here.
```

A digital meter's error is often given as "% of reading + counts". On a 4½-digit meter, 200 V range, one count is $200/20\,000 = 0.01$ V, so 10 counts are 0.1 V. (Chapter 1, errors.)

## Types of DVM (by ADC)

The story of the ADC is a race between **speed** and **quietness**.

**Ramp type.** Start a ramp from zero, start counting clock pulses, and stop when the ramp reaches the input. A higher voltage takes longer, so the count is bigger. It is simple. But a noise spike at the wrong moment stops the count early.

**Dual-slope type.** Do not trust one instant. **Add up** (integrate) the input for a fixed time $T_1$. Then put on a known reference of opposite sign and count the time $T_2$ it takes to come back to zero.

![Dual-slope conversion](fig:me5-dualslope)

The climb depends on the input, the fall depends on the reference, and both use the same resistor, capacitor and clock. So if those parts drift, the error cancels. Better still: the integrator takes the **average** over $T_1$. Mains hum of 50 Hz has an average of zero over a whole number of cycles. So if $T_1$ is 20 ms, 100 ms or 300 ms, the hum **disappears**.

```formula
$$V_{in} = V_{ref}\,\frac{T_2}{T_1}, \qquad \text{conversion time} = T_1 + T_2$$
Choose $T_1$ = whole cycles of the mains (multiples of 20 ms): 50 Hz noise averages to zero.
```

```example Dual-slope ADC with ripple
:::given
3-digit, 2 V full-scale dual-slope ADC; integration time 300 ms; input $(1 + \sin314t)$ V.
:::find
ADC output.
:::idea The ADC adds up for 300 ms. Whole cycles of the hum give zero.
:::step Frequency of the sine
$314/2\pi = 50$ Hz (period 20 ms)
:::step Cycles in 300 ms
$300/20 = 15$ whole cycles → sine averages to 0
:::step Average input
$1$ V
:::answer
**1.000.**
:::more **A cup held in the rain for whole waves of wind:** gusts and calms cancel, the mean remains.

**Wrong turns**
- 2.000: peak.
- 1.707: rms-like.
- "The sine makes it unstable".
- 1.225: √(1 + ½): rms: a dual-slope ADC measures the **mean**.

**When does the hum not vanish?** If the time is no whole multiple of 20 ms: e.g. 310 ms: half a wave is left: area 2/314 = 6.4 mVs over 310 ms: 0.02 V error: 1.02 ✓.

**So the time is chosen** 20, 40, 100, 300 ms: 100 ms suits both 50 Hz (5 cycles) and 60 Hz (6 cycles) ✓ the clever choice of world-wide meters.

**Display:** 1.000 with 3 digits + leading.

**Does R or C matter?** Up and down use the same: cancels; the clock too ✓. Only V_ref counts: the reason for its accuracy.

**Slow:** about 1 to 3 readings a second: you see it at your multimeter.
:::remember **Integrate over whole 20 ms: no mains hum.**
```

```example Conversion time
The first integration lasts 10 periods of 50 Hz. The reference is 2 V. How long is the whole conversion for a 1 V input?
:::given $T_1 = \given{10}$ periods of $\given{50}$ Hz, $\given{V_{ref} = 2}$ V, $\given{V_{in} = 1}$ V
:::find $T_1 + T_2$
:::idea Up for a fixed time with the input, down with the reference. The way down takes as long as the input is large.
:::step Up time.
$10 \times 20 = 200$ ms
:::step Down time, $T_2 = T_1V_{in}/V_{ref}$.
$200 \times 1/2 = 100$ ms
:::step Add.
$200 + 100 = 300$ ms
:::answer $\ans{0.3\ \text{s}}$
:::more **Climb with the guest's strength, come down with your own:** the time down tells how strong he was.

**Wrong turns**
- 200 or 100 only.
- 10 periods of 50 Hz = 500 ms.
- 200 + 200: full scale.
- V_ref/V_in: 400.

**Counts:** with a clock of 10 kHz: up 2000 counts, down 1000: the display 1.000 V if the up time is 2000 counts = V_ref 2.000 ✓: so the counter reads directly in volts: the trick of the design.

**Longest conversion** (2 V): 400 ms: 2.5 readings a second.

**A negative input:** the reference is switched to the other sign; polarity sign shown.

**If V_in is above V_ref:** T₂ > T₁: overflow: display "1   ".

**Compare:** SAR 10 µs, flash 10 ns: but this one kills noise: example 2.

**GATE form:** "T₂ given, find V_in": 100/200 · 2 = 1 ✓ backward.
:::remember **T₂ = T₁·V_in/V_ref.**
```

A third of a second is fine for a hand meter, but hopeless for a fast signal. So two faster kinds exist.

**Successive approximation.** Play "higher or lower". Is it more than half the range? Yes: more than three quarters? Each question settles one bit, so $n$ bits need only $n$ steps.

**Flash.** Ask **all** the questions at once with $2^n - 1$ comparators. It finishes in one step. It is the fastest, and it becomes very costly, since every extra bit doubles the comparators.

```remember
| ADC | Speed | Known for |
|---|---|---|
| **Flash** | **fastest** | $2^n - 1$ comparators |
| Successive approximation | fast | $n$ steps for $n$ bits |
| Ramp (counter) | slow | simple, disturbed by noise |
| **Dual slope** | slowest | **most accurate, rejects mains hum**; used in DVMs |

An $n$-bit ADC cuts its range into $2^n$ steps: step = range ÷ $2^n$. An 8-bit, 5 V converter has a step of 19.5 mV.
```

## Digital storage oscilloscope (DSO)

Take samples of a signal very fast, turn each into a number, and keep them in memory. Now a flash that happened once can be looked at for as long as you like, even the part **before** the trigger. Two numbers describe it, and they do different jobs: **samples per second** decide how finely the wave is cut in time, and **bits** decide how finely it is cut in height.

```example Samples per cycle
:::given
DSO with a 10-bit, $10^7$ samples/s ADC; input 100 kHz sine.
:::find
Samples per cycle.
:::idea How many shots fit into one cycle of the signal?
:::step $10^7/10^5$
$100$
:::answer
**$10^2$ samples per cycle.**
:::more **A film camera:** a hundred pictures of each turn of the wheel: smooth motion.

**Wrong turns**
- 10 bits worked in: 2¹⁰: resolution in voltage, not in time.
- 0.01.
- 2: Nyquist's minimum.

**How many are needed?**

| samples per cycle | what you see |
|---|---|
| below 2 | a wrong, slow wave (aliasing) |
| 2 to 5 | right frequency, shape poor |
| 10 | good for viewing |
| 100 | nearly perfect |

So this scope is good up to about 1 MHz for viewing, 5 MHz in theory ✓.

**A sample each** 100 ns; between two samples at the steepest place the sine rises by 6.3% of the peak.

**Memory:** 10,000 points hold 1 ms = 100 cycles.

**Alias example:** 9.9 MHz sampled with 10 MS/s looks like 100 kHz! ✓: turn the time knob: if the picture changes oddly, be suspicious.

**10 bits:** 1024 steps: ordinary scopes have 8.
:::remember **Sample rate/signal frequency.**
```

The 10 bits do not enter: they give the height, not the time.

## Digital frequency meter

Open a gate for exactly 1 s and count the cycles that pass. The count **is** the frequency. For a slow signal of, say, 3 Hz, this gives a count of only 3, and one count of error is 33 %. So turn it round: let **one cycle of the signal** hold the gate open, and count a fast clock. This is the **period** mode. It is better at low frequency.

If both modes show the **same number** with a 1 s gate and a 100 MHz clock, then $f = \dfrac{10^8}{f}$, so $f = 10^4$ Hz.

```remember
- Frequency: **pulse counter**. A single fast event (transient): **digital storage oscilloscope**. Harmonics: **spectrum analyser**.
- Low frequency: measure the **period**.
- An electronic rms meter answers slowly because of its **averaging** step.
```

## How the exam asks it

- $3\frac12$ digits: largest number **1999**.
- Resolution = one count: 1 V range, 0.001 V; 50 V range, 0.05 V; 2 V range, 0.001 V.
- Dual slope: average over $T_1$; $V_{in} = V_{ref}T_2/T_1$; rejects hum. Flash: fastest.
- Samples per cycle = sampling rate ÷ signal frequency.

**Typical GATE-style question:** A 3½-digit DVM on its 2 V range (display 0.000 to 1.999 V) has a resolution of (A) 1 mV (B) 0.1 mV (C) 10 mV (D) 0.01 mV. Answer: (A), one count of the last digit.
