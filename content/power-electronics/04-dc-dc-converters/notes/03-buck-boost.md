The buck only steps down and the boost only steps up. The **buck-boost converter** does both with one switch, one inductor and one diode. The price: its output is **reversed** (negative with respect to the common rail), and every part works harder. The trick is that the inductor is never connected to the source and the load at the same time. It fills from the source while S is on and empties into the load while S is off.

## How the buck-boost converter works

![The buck, boost and buck-boost choppers drawn with the same parts](fig:pe4-circuits)

In the third circuit the switch S is in series with the source, the inductor $L$ goes from the switch node down to the common rail, and the diode points **from the output back to the switch node**.

- **S on** (for $DT$): the inductor is across the source, $v_L = V_s$, and its current rises (flowing down through L). The diode is reverse biased. The capacitor alone feeds the load.
- **S off** (for $(1 - D)T$): the inductor current keeps flowing down through L. Its only path is up through the load and the capacitor and back through the diode. So the current flows **up** through the load: the bottom of the load is positive, the top negative. $v_L = -|V_o|$.

Volt-second balance:

$$V_s\,DT - |V_o|(1 - D)T = 0 \;\Rightarrow\; |V_o| = \frac{D}{1 - D}V_s$$

$D/(1 - D)$ is less than 1 for $D < 0.5$ (buck), equal to 1 at $D = 0.5$, and more than 1 for $D > 0.5$ (boost).

![Output-to-input ratio against duty ratio for the three basic choppers](fig:pe4-gain)

```formula
$$|V_o| = \frac{D}{1 - D}V_s \qquad \text{output reversed}$$
- Inductor voltage: $+V_s$ for $DT$, $-|V_o|$ for $(1 - D)T$.
- Steps down for $D < 0.5$, up for $D > 0.5$.
- $D = \dfrac{|V_o|}{V_s + |V_o|}$.
```

```remember
The **Ćuk** converter has the same ratio $D/(1 - D)$ and also reverses the output, but uses a capacitor to move energy, so its input and output currents are both smooth.
```

```example Worked example 1: duty range for a fixed output
:::given
A buck-boost converter must hold $|V_o| = 48$ V while its input $V_{DC}$ varies from 32 V to 72 V. Ideal parts, continuous current.
:::find
The range of duty ratio.
:::idea It can go up or down, all by D. The hardest case is the lowest input.
:::step $D = |V_o|/(V_s + |V_o|)$ at 32 V
$48/80 = 3/5$
:::step At 72 V
$48/120 = 2/5$
:::answer
$2/5 \le D \le 3/5$. (A higher input needs a smaller $D$.)
:::more **One tap for all water levels:** opened more when the pressure is low.

**Wrong turns**
- V_o/V_s = 48/32 = 1.5.
- D = V_s/(V_s + V_o): 0.4 for 32: exchanged.
- "D from 0.5 up": below ½ it steps down.

**Second way:** D/(1 − D) = 1.5: D = 0.6; = ⅔: 0.4 ✓.

**At 48 V input:** exactly 0.5 ✓ middle.

**Which D is hardest for the parts?** D = 0.6: coil current I_o/(1 − D) = 2.5 I_o. Switch voltage at 72 V: 120 V: so the worst current and the worst voltage come at different ends: design for both.

**Why not a buck or boost?** 32 to 72 V lies on both sides of 48.

**The minus sign:** output below common: for a positive output: four-switch or SEPIC converter.

**Range symmetrical (0.4, 0.6)** because 32 · 72 = 48² ✓.
:::remember **D = V_o/(V_s + V_o). D = ½: equal.**
```

## Currents and voltage stress

The load gets current only from the diode, during $(1 - D)T$; the capacitor has no average current. So

$$I_o = (1 - D)I_L \;\Rightarrow\; I_L = \frac{I_o}{1 - D}$$

The source gets current only through the switch, during $DT$, so $I_s = DI_L$. Add them: $I_s + I_o = I_L$. The inductor carries **both** the input and the output current, which is why it is bigger than in a buck or a boost.

**Voltage across the switch.** With S off, the diode conducts and the switch node is clamped to the output's top, which is at $-|V_o|$. The other end of S is at $+V_s$. So S blocks

$$V_s - (-|V_o|) = V_s + |V_o|$$

The diode, when S is on, blocks the same $V_s + |V_o|$.

```formula
$$I_L = \frac{I_o}{1 - D} = I_s + I_o \qquad I_s = DI_L \qquad V_{sw,max} = V_{D,max} = V_s + |V_o|$$
- Peak current in S, D and L: $I_L + \Delta I/2$ with $\Delta I = V_sDT/L$.
```

```example Worked example 2: average inductor current
:::given
A buck-boost from 20 V: 1 mH, switch at 25 kHz with duty 0.75, capacitor 100 µF, load 10 Ω.
:::find
The average inductor current.
:::idea The coil feeds the load only in the off time, so it must carry much more.
:::step Output
$|V_o| = 20 \times 0.75/0.25 = 60$ V
:::step Load current
$60/10 = 6$ A
:::step Inductor current
$6/(1 - 0.75)$
:::answer
**24 A.** (Check: $I_s = 0.75 \times 24 = 18$ A, $20 \times 18 = 360$ W $= 60 \times 6$.)
:::more **A carrier who may walk only one quarter of the day must take four times the load.**

**Wrong turns**
- 6 A.
- 6/0.75 = 8.
- 18 A: source current.

**I_L = I_s + I_o = 18 + 6 = 24 ✓** the coil's current goes in turns to source and load.

**Ripple:** 20 · 0.75 · 40 µs/1 mH = 0.6 A: continuous ✓.

**Compare three ways to get 60 V from 20 V, 6 A:** boost: coil 18 A, switch blocks 60 V; buck-boost: 24 A and 80 V. So for pure step-up the boost is always the better; the buck-boost pays for its freedom.

**Loss in the coil** with 0.05 Ω: 29 W of 360: such high D are not built gladly.

**Output ripple:** 6 · 30 µs/100 µF = 1.8 V: too much: 1000 µF.

**Change one thing:** D = 0.5: 20 V, 2 A, I_L = 4 A.
:::remember **I_L = I_o/(1 − D) = I_s + I_o.**
```

```example Worked example 3: peak voltage across the switch
:::given
A buck-boost converts 24 V to 36 V for a 72 W load at 20 kHz with 2 mH and 1000 µF.
:::find
The peak voltage across the switch.
:::idea With the switch off, one side sits at the input, the other at the negative output.
:::step Switch off
the switch node sits at $-36$ V, the source side at $+24$ V
:::step Blocking voltage
$24 + 36$
:::step Is the ripple big enough to matter?
$I_o = 2$ A, $D = 36/60 = 0.6$, $\Delta V = 2 \times 0.6/(20\,000 \times 10^{-3}) = 0.06$ V: no
:::answer
**60 V.**
:::more **Standing between a cellar and an attic:** the height difference is both together.

**Wrong turns**
- 36: boost thinking.
- 24: buck thinking.
- 12: difference: sign of the output overlooked.

**The diode** sees the same 60 V while the switch is on ✓.

**Table of blocking voltages**

| type | switch and diode |
|---|---|
| buck | V_s |
| boost | V_o |
| buck-boost | V_s + V_o |

**Data not needed:** 72 W, 20 kHz, 2 mH, 1000 µF: a test of calm. (Ripple check as in the text: 0.06 V.)

**Peak current,** likely the second part: I_L = 2/0.4 = 5 A; ripple 24 · 30 µs/2 mH = 0.36: 5.18 A.

**Which MOSFET?** 100 V type: reserve for the spike from stray inductance.

**The flyback** is this converter with two windings: there V_s + V_o/n: isolation, and the sign can be chosen.
:::remember **V_sw = V_s + |V_o|.**
```

```example Worked example 4: peak current from the source
:::given
A buck-boost from 50 V: $L = 0.6$ mH, switch at 10 kHz with duty 0.6, capacitor at 75 V (large), load 5 Ω.
:::find
The peak current drawn from the 50 V source.
:::idea Average of the coil plus half its ripple.
:::step Check the output
$50 \times 0.6/0.4 = 75$ V, as shown
:::step Average inductor current
$I_o = 75/5 = 15$ A; $I_L = 15/0.4 = 37.5$ A
:::step Ripple
$\Delta I = 50 \times 0.6 \times 10^{-4}/(0.6\times10^{-3}) = 5$ A
:::step The source carries $i_L$ while S is on; its peak is the inductor's peak
$37.5 + 2.5$
:::answer
**40.0 A.**
:::more **Mean and half the wave,** once more, with a larger lever.

**Wrong turns**
- 15 + 2.5: load current as mean.
- 37.5 + 5.
- 22.5 A: mean source current (0.6 · 37.5).

**Check by power:** 50 · 22.5 = 1125 = 75²/5 ✓.

**Lowest coil current** 35 A.

**The source current's shape:** zero for 40%, then a trapezoid from 35 to 40 A: hard for the source and its wires: an input capacitor is a must.

**rms of the source current:** ≈ 37.5√0.6 = 29 A.

**Units:** 50 V · 60 µs/0.6 mH = 5 A ✓.

**Change one thing:** L = 6 mH: 37.75 A: ten times the iron for 6% less peak: not worth it. Good designs live with 10 to 30% ripple.

**Same four steps** as in the boost: D, mean, ripple, add half.
:::remember **ΔI = V_sDT/L.**
```

## Output voltage ripple

While S is on, the diode is off and the capacitor alone carries the load current $I_o$ for the whole of $DT$. Its voltage falls by

$$\Delta V_o = \frac{\Delta Q}{C} = \frac{I_o\,DT}{C}$$

(The same holds for a boost. It is **not** the buck's $\Delta I/(8fC)$, because here the capacitor current jumps, it does not ripple smoothly.)

```formula
$$\Delta V_o = \frac{I_oD}{fC} = \frac{I_o\,T_{on}}{C}$$
```

```example Worked example 5: capacitor from the current waveform
:::given
A buck-boost inductor current rises from 12 A to 16 A in 20 µs and falls back to 12 A in the next 30 µs, repeating. The output ripple is 1 V peak to peak.
:::find
The output capacitor (µF).
:::idea While the switch is on the capacitor feeds the load alone.
:::step Read the graph
$T_{on} = 20$ µs, $T = 50$ µs, $D = 0.4$; average $I_L = 14$ A
:::step Load current
$I_o = (1 - D)I_L = 0.6 \times 14 = 8.4$ A
:::step The capacitor alone carries $I_o$ for $T_{on}$
$C = I_oT_{on}/\Delta V_o = 8.4 \times 20\times10^{-6}/1$
:::answer
$C = 168$ **µF**.
:::more **While the shop is closed the store must feed the customers.**

**Wrong turns**
- I_o = 14 A: 280 µF.
- Time 30 µs: 252.
- Mean 12 or 16.
- ΔI/(8fC): buck formula.

**Why not the off time?** Then the capacitor is loaded with i_L − I_o = 5.6 A on average for 30 µs = 168 µC ✓ same charge: second way.

**Same for the boost:** C = I_oDT/ΔV: both have a pulsing output current.

**V_s and V_o unknown?** From L: with L = 100 µH: V_s = 4/20 µs · 100 µ = 20 V, V_o = 13.3 V ✓ ratio 0.667 = 0.4/0.6.

**Practice:** the capacitor's inner resistance (ESR) adds: 16 A · 0.02 Ω = 0.32 V: often more than the calculated ripple: several capacitors in parallel.

**Double the frequency:** half of C.
:::remember **C = I_oDT/ΔV.**
```

## When there is no steady state
<!-- exam: gate -->

Volt-second balance is a **result** of steady state, not a law. It holds only if the circuit can reach a steady state. Suppose the output of a buck-boost is not a resistor but a **battery** of fixed voltage $E$. The output can no longer adjust itself, so the duty ratio alone decides what happens:

- Q on for $DT$: $v_L = +V_s$, the current rises by $V_sDT/L$.
- Q off for $(1 - D)T$: $v_L = -E$, the current falls by $E(1 - D)T/L$.

Only one duty ratio balances the two, the one with $DV_s = (1 - D)E$. With a larger $D$, the current gains a little every cycle and keeps growing (until something burns). With a smaller $D$, it falls to zero in each cycle (discontinuous conduction). In such a question, follow the current cycle by cycle.

```formula
Net change of inductor current in one cycle: $\Delta i = \dfrac{V_sDT - E(1 - D)T}{L}$
- $\Delta i = 0$: steady state. $\Delta i > 0$: the current grows every cycle.
```

```example Worked example 6: energy after ten cycles
:::given
A 50 V source, a 10 mH inductor and a MOSFET Q in a buck-boost cell. With Q off, the inductor current flows through diode D into a 50 V battery, so the inductor then sees −50 V. Q switches at 10 kHz, duty 0.6; the inductor starts at zero current.
:::find
The energy in the inductor at the end of 10 complete cycles (mJ).
:::idea If the coil gets more than it gives, the current climbs step by step.
:::step Period and times
$T = 100\ \mu$s: on for 60 µs, off for 40 µs
:::step Q on
$v_L = +50$ V: rise $= 50 \times 60\times10^{-6}/(10\times10^{-3}) = 0.3$ A
:::step Q off
$v_L = -50$ V: fall $= 50 \times 40\times10^{-6}/(10\times10^{-3}) = 0.2$ A
:::step Net gain per cycle
$0.3 - 0.2 = 0.1$ A; the current never reaches zero, so after 10 cycles $i = 1$ A
:::step Energy
$\dfrac12 \times 10\times10^{-3} \times 1^2 = 5\times10^{-3}$ J
:::answer
**5.00 mJ.** (Balance would need $D = 0.5$; at $D = 0.6$ the current climbs by 0.1 A every cycle. Reading the battery the wrong way round gives $v_L = +50$ V in both states and 125 mJ.)
:::more **A child on stairs: three up, two down:** after ten rounds ten steps higher.

**Wrong turns**
- Steady state assumed: "D = 0.6, V_o = 75": the battery fixes 50 V.
- Peak of the last cycle, 1.2 A: 7.2 mJ: energy asked at the **end**.
- 10 · ½L(0.1)² = 0.5 mJ: squares do not add like that.

**Net voltage view:** mean coil voltage 50(0.6 − 0.4) = 10 V for 1 ms: 10 · 1 ms/10 mH = 1 A ✓ one line.

**For how long does it go on?** Until resistance or saturation: 1 A per ms: dangerous: a real circuit needs current control.

**With D = 0.5:** balance; with 0.4: starts at 0 each time: discontinuous.

**Energy given to the battery meanwhile:** each cycle mean current in the off time × 50 V · 40 µs: sum: starts 0.3 → 0.1 and so on: about 13 mJ.

**Lesson:** V-s balance is a **result** of steady state, not a law.
:::remember **Net per cycle: (V_onT_on − V_offT_off)/L; energy ½LI².**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC has asked the buck-boost only through its ratio, alongside the buck and boost: $|V_o| = DV_s/(1 - D)$, with the output **reversed**. Learn the three ratios together.

```remember
- Buck $D$; boost $1/(1 - D)$; buck-boost $D/(1 - D)$ (inverted).
- Buck-boost steps down for $D < 0.5$ and up for $D > 0.5$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks:
- the duty range for a fixed output from a varying input;
- the inductor current $I_o/(1 - D)$ and the switch's blocking voltage $V_s + |V_o|$;
- the peak source current $I_L + \Delta I/2$;
- the output ripple $I_oDT/C$;
- odd circuits where the inductor voltage never reverses (integrate instead).

```remember
- $I_L = I_s + I_o$; $V_{sw} = V_s + |V_o|$.
- Output ripple: $\Delta V_o = I_oT_{on}/C$.
```
