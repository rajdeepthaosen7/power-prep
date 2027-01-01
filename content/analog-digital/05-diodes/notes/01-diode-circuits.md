## The idea: guess, solve, test

A diode in a circuit is either **on** or **off**. If someone told you which, the circuit would be simple: replace an "on" diode by a wire (or 0.7 V) and an "off" diode by a gap. But nobody tells you. So do what a doctor does: **guess, work with the guess, and test it.** If the test fails, turn the guess round.

This one method solves nearly every diode question.

## The p-n junction diode

```remember
- Arrow of the symbol: the direction in which it conducts, from **anode** (p) to **cathode** (n).
- It turns on when the anode is higher than the cathode by about **0.7 V** (Si), 0.3 V (Ge).
- $I = I_S(e^{V/\eta V_T} - 1)$, $V_T$ = 26 mV. The why is in the lesson before this one.
```

## Diode models (for circuit problems)

The true curve is an exponential. With it even one diode and one resistor give an equation that you can't solve by hand. So we draw the curve with straight lines.

| Model | When on | When off | Use it when |
|---|---|---|---|
| Ideal | a wire | a gap | voltages are large, or the question says "ideal" |
| Constant drop | 0.7 V | a gap | supply of a few volts |
| Piecewise linear | 0.7 V and $r_d$ in series | a gap | $r_d$ is given |

![Three pictures of the same diode](fig:ad5-models)

```example Worked example 1: piecewise-linear diode (GATE 2012)
A diode has $i = (v - 0.7)/500$ for $v \ge 0.7$ V. It is in series with 1 kΩ across 10 V. Find the current.
:::given $\given{0.7\ \text{V}},\ \given{r_d = 500\ \Omega},\ \given{R = 1000\ \Omega},\ \given{10\ \text{V}}$
:::find $i$
:::idea Read the formula: it is a battery of 0.7 V with 500 Ω in series.
:::step Voltage that is left for the resistors.
$10 - 0.7 = 9.3$ V
:::step Ohm.
$9.3/1500$
:::answer $\ans{i = 6.2\ \text{mA}}$
:::more **A toll of 0.7 at the gate, then a road with two stretches.**

**Wrong turns**
- 10/1.5 = 6.67: toll forgotten.
- 9.3 mA: 500 Ω forgotten.
- 10/1.5 − 0.7.

**Reading the formula:** i = (v − 0.7)/500 means v = 0.7 + 500i ✓: battery + resistor. Such translation is asked often: also for Zeners and solar cells.

**Diode voltage:** 0.7 + 3.1 = 3.8 V; resistor 6.2 V ✓ 10.

**Power in the diode:** 3.8 · 6.2 = 23.6 mW.

**Load line view:** line from (10 V, 0) to (0, 10 mA) meets the diode's line at (3.8 V, 6.2 mA) ✓ graphical way.

**500 Ω is far too much for a real diode** (1 to 20 Ω): the exam's exaggeration.

**With −10 V:** current 0, the diode bears the full 10 V.

**Small change of the source by 1 V:** Δi = 1/1500 = 0.67 mA: only resistances count.
:::remember **I = (V − 0.7)/(R + r).**
```

### The test

```remember
After solving, ask each diode:
- **Guessed on?** Its current must flow in the direction of the arrow. A negative current: wrong guess.
- **Guessed off?** Its anode must be lower than its cathode (or less than 0.7 V higher). Otherwise: wrong guess.
```

```example Worked example 2: the obvious guess is wrong (GATE 2004)
5 V feeds node X through 1 kΩ. $D_1$ goes from X to ground. From X, another 1 kΩ and $D_2$ lead to $-8$ V. The diodes are ideal. Find the current in $D_1$.
:::given $\given{5\ \text{V}},\ \given{-8\ \text{V}}$, two times 1 kΩ
:::find $I_{D1}$
:::idea Guess both on. Then X is at 0 V.
:::step Into X: $5/1$. Out through $D_2$: $8/1$.
5 mA in, 8 mA out
:::step $D_1$ would have to bring 3 mA from ground up to X.
against its arrow: guess wrong
:::step $D_1$ off: one loop, $13$ V over 2 kΩ. X is at $5 - 6.5$.
$-1.5$ V: $D_1$ is shut, test passed
:::answer $\ans{I_{D1} = 0}$
:::more **A detective who tests his suspicion:** if the facts do not fit, he drops it without regret.

**Wrong turns**
- 5 mA: "D₁ takes all".
- −3 mA or 3 mA.
- X = 0 kept.

**The two tests**
- Diode guessed **on**: current must be along the arrow.
- Diode guessed **off**: voltage must be against the arrow.

**Final picture:** I = 13/2 = 6.5 mA from +5 to −8, X = −1.5 V: D₁ (from X to ground) sees −1.5 V: off ✓; D₂: 6.5 mA along ✓.

**When would D₁ conduct?** If X without it were above 0: lower resistor R: X = 5 − 13/(1 + R) > 0 → R > 1.6 kΩ. With 2 kΩ: 5 − 4 = 1 mA in D₁ ✓.

**Number of cases:** two diodes: 4; three: 8: a good first guess saves time: ask which end is pulled up strongly.

**With 0.7 V drops** the method is the same.

**This is the pattern of diode gates** in DTL.
:::remember **A negative diode current is not an answer. It is a message: guess again.**
```

```example Worked example 3: two sources share (GATE 2024)
10 V feeds a divider of two 1 kΩ. From its middle an ideal diode $D_2$ and 1 kΩ lead to node N. N has 1 kΩ to ground, and $D_1$ feeds it from $+3$ V. Find the current in $D_1$.
:::given $\given{10\ \text{V divider}},\ \given{3\ \text{V}}$, all resistors 1 kΩ
:::find $I_{D1}$
:::idea Replace the divider by its Thevenin source: 5 V behind 0.5 kΩ. Guess both on: N is at 3 V.
:::step N to ground takes
$3/1 = 3$ mA
:::step The left side brings
$(5 - 3)/1.5 = 1.33$ mA
:::step $D_1$ gives the rest. Both are positive: guess right.
$3 - 1.33$
:::answer $\ans{I_{D1} = 1.67\ \text{mA}}$
:::more **Two brothers feed one stove:** what one does not bring, the other must.

**Wrong turns**
- Left side with 1 kΩ only: 2 mA, so D₁ 1 mA: Thevenin's 0.5 kΩ forgotten.
- 10 V straight.
- 3 mA all from D₁.

**Test both:** D₁ +1.67 ✓; D₂ +1.33 ✓.

**If D₁ were off:** N = 5 · 1/2.5 = 2 V < 3 V: so D₁ must open ✓ second way to be sure.

**When does D₁ stop?** If the left side alone lifts N to 3 V: source 15 V: 7.5 · 1/2.5 = 3.

**Two-supply switchover:** this is how a device with adapter and battery works: the higher voltage feeds, the other diode shuts: no flicker at a power cut ✓.

**KCL at N:** 1.33 + 1.67 = 3 ✓.

**Divider's middle** is then at 3 + 1.33 = 4.33 V: current from 10 V: 5.67 mA, through the lower 1 kΩ 4.33 ✓.
:::remember **Don't forget the 0.5 kΩ inside the divider.**
```

```example Worked example 4: three diodes (GATE 2006)
10 V behind 1 Ω feeds node A. $D_1$ goes from A to ground. $D_2$ goes from A to B, with 1 Ω across it. B has 1 Ω to ground, $D_3$ from ground up to B, and 5 A pushed in. Which diodes are on?
:::given the circuit above, ideal diodes
:::find the three states
:::idea A strong source with a diode straight to ground: guess $D_1$ on, so A is at 0 V.
:::step B: 5 A into two 1 Ω side by side (one to ground, one to A).
$5\times0.5 = 2.5$ V
:::step $D_2$: from 0 V to 2.5 V. $D_3$: from 0 V to 2.5 V.
both shut
:::step $D_1$ carries 10 A from the source and 2.5 A from B.
12.5 A down the arrow: right
:::answer $\ans{D_1\ \text{on},\ D_2\ \text{off},\ D_3\ \text{off}}$
:::more **Find the strongest man first;** the others follow.

**Wrong turns**
- All on, "10 V pushes everything".
- D₂ on: A at 0 is below B.
- D₃ on: it points up to B, which is at +2.5.
- D₁'s current 10 only.

**Check B:** 2.5/1 + 2.5/1 = 5 A ✓.

**D₁:** from the source 10/1 = 10 A, plus 2.5 from B = 12.5 ✓.

**If the 5 A were drawn out of B instead:** B = −2.5 V: then D₂ (0 → −2.5) and D₃ (0 → −2.5) both want to open: B at 0: they share 5 A: in an ideal model the split is undetermined.

**8 cases,** one guess: experience: a diode from a strongly fed node directly to ground is on; its node becomes 0; then everything falls apart into easy pieces ✓.

**Marks:** such a 2-mark question takes 1 minute with a good start, 6 without.
:::remember **Begin with the diode that has the most push.**
```

```remember
**Several diodes to one point:**
- Cathodes joined at the output: the **highest** input wins.
- Anodes joined at the output: the **lowest** input wins.
```

## Rectifiers and filters (quick recap)

A transformer gives a sine. A diode lets only one half through. The mean of what comes through is the dc.

**Why $V_m/\pi$?** One hump of a sine has the area $\int_0^\pi V_m\sin\theta\,d\theta = 2V_m$. Half wave: one hump in $2\pi$. Full wave: two humps in $2\pi$.

$$V_{dc,half} = \frac{2V_m}{2\pi} = \frac{V_m}{\pi}, \qquad V_{dc,full} = \frac{2V_m}{\pi}$$

**Peak inverse voltage (PIV)** is the highest voltage a shut diode must bear. Don't learn it. Look at the two ends of the diode at the worst moment.

![What a shut diode sees: with a capacitor its two ends are pulled apart to 2Vm](fig:ad5-piv)

- **Half wave, resistor load:** no current, so the output end is at 0. The other end is at $-V_m$. PIV = $V_m$.
- **Half wave with capacitor:** the capacitor holds the output end at $+V_m$. The other end goes to $-V_m$. PIV = $2V_m$.
- **Centre tap:** the output is at $+V_m$ from the other half, this end is at $-V_m$. PIV = $2V_m$.
- **Bridge:** two diodes that are on tie the output directly across the input. A shut one simply lies across this voltage. PIV = $V_m$, with a capacitor too.

```remember
| Circuit | $V_{dc}$ (no filter) | PIV |
|---|---|---|
| Half-wave | $V_m/\pi$ | $V_m$; **$2V_m$ with a capacitor filter** |
| Centre-tap | $2V_m/\pi$ | $2V_m$ |
| Bridge | $2V_m/\pi$ | $V_m$ |
```

```example Worked example 5: PIV with a capacitor
A half-wave rectifier with a capacitor filter gets 10 V rms. Find the PIV.
:::given $\given{V_{rms} = 10\ \text{V}}$
:::find PIV
:::idea The capacitor holds one end at the top while the other end goes to the bottom.
:::step Peak.
$10\sqrt2 = 14.14$ V
:::step From top to bottom.
$2\times14.14$
:::answer $\ans{\text{PIV} = 28.3\ \text{V}}$
:::more **A man on a tower and one in a well:** the distance is tower plus well.

**Wrong turns**
- 14.1: right without a capacitor.
- 20 V: rms doubled.
- 10√2 · √2.

**When?** At the negative peak: anode −14.1, cathode held at +14.1 ✓.

**Table of PIV**

| circuit | bare | with C |
|---|---|---|
| half wave | V_m | 2V_m |
| centre tap | 2V_m | 2V_m |
| bridge | V_m | V_m |

V_m: from the centre to one end for the centre tap ✓.

**Which diode to buy?** 1N4001 has 50 V: enough; for 230 V half wave: 650 V: 1N4007 (1000 V).

**Load:** nearly no influence if ripple is small.

**A battery as load** (charger): V_m + E: 14.1 + 12 = 26 V: same thought.

**Also watch:** the switch-on current: empty capacitor = short: a few ohms or an NTC in series.
:::remember **With capacitor: 2Vm.**
```

```example Worked example 6: worst case of the mains (GATE 2021)
A bridge with a capacitor is fed with 230 V rms ± 20 %. What is the worst PIV?
:::given $\given{230\ \text{V}},\ \given{+20\ \%}$
:::find PIV
:::idea Bridge: once the peak. Worst case: mains high.
:::step Highest rms.
$230\times1.2 = 276$ V
:::step Peak.
$276\sqrt2$
:::answer $\ans{390.3\ \text{V}}$
:::more **Build the bridge for the flood year,** not for the mean year.

**Wrong turns**
- 325 V: nominal.
- 780: doubled.
- 230 · 0.8.
- 276.

**Why does the bridge need only once?** Two diodes share the way: when two conduct, each of the other two lies directly across the dc voltage ✓.

**With drops:** 390.3 − 0.7 = 389.6: ignored.

**In practice** one takes twice: 800 V, since lightning and switching bring spikes of kV; a varistor cuts them.

**Capacitor:** must bear 390 V too: 400 V types are tight: 450 V.

**Indian mains:** 230 ± 10% officially; ±20% in villages is real.

**Three-phase bridge:** PIV = √3V_m(phase) = 1.05 V_dc.

**GATE NAT:** range about 389 to 391: keep √2 with four digits.
:::remember **Bridge once, centre tap twice.**
```

**How large is the ripple?** Between two peaks the capacitor alone feeds the load. It gives away the charge $Q = It$, and a capacitor that loses $Q$ falls by $Q/C$. The time between peaks is about $1/f$ for half wave and $1/2f$ for full wave:

```formula
$$\Delta V_{half} \approx \frac{I_{dc}}{fC}, \qquad \Delta V_{full} \approx \frac{I_{dc}}{2fC}$$
```

```example Worked example 7: ripple
A full-wave rectifier on 50 Hz has 1000 µF and gives 0.5 A. How large is the ripple?
:::given $\given{I = 0.5\ \text{A}},\ \given{C = 1000\ \mu\text{F}},\ \given{f = 50\ \text{Hz}}$
:::find $\Delta V$
:::idea Charge given away between two peaks, over $C$.
:::step Time between peaks.
$1/100 = 10$ ms
:::step Charge.
$0.5\times0.01 = 5$ mC
:::step Over $C$.
$5/1$
:::answer $\ans{\Delta V = 5\ \text{V peak to peak}}$
:::more **A water tank between two deliveries:** what is drunk until the next lorry comes lowers the level.

**Wrong turns**
- 20 ms: half wave: 10 V.
- µF typed as mF.
- 2.5: peak instead of peak to peak.

**Is 5 V much?** With a 20 V peak: 25%: too much. For 1 V: 5000 µF.

**Rule of thumb for phones and radios:** 2000 µF per ampere gives 5 V ✓; or choose a regulator behind it that swallows the ripple.

**The truth is a bit better:** the capacitor is loaded a few ms before the peak: discharge only about 7 to 8 ms.

**dc value:** V_m − ΔV/2.

**rms of the ripple:** ΔV/(2√3) = 1.44 V (triangle) ✓.

**Diode current:** short pulses, 5 to 10 times the load current: heats transformer and diodes, spoils the mains with harmonics.

**At 100 kHz** (SMPS) the same job needs 2.5 µF ✓: the reason for small chargers.
:::remember **ΔV = I·t/C.**
```

```example Worked example 8: a mean value, half by half (GATE 2017)
A source $\pi\sin\omega t$ V feeds, through a resistor $R$ (voltage $v_1$), two diodes back to back in parallel and then a load $R$ (voltage $v_2$). $D_3$ lies across the load and conducts when $v_2$ wants to go negative. Find the dc parts of $v_1$ and $v_2$.
:::given $\given{V_m = \pi}$, ideal diodes
:::find mean of $v_1$, $v_2$
:::idea The two diodes in parallel are always a wire. So only $D_3$ matters. Treat each half alone.
:::step Positive half: two equal resistors share. A half wave with peak $\pi/2$ has the mean
$(\pi/2)/\pi = 0.5$ V each
:::step Negative half: $D_3$ shorts the load. All of it is over the first resistor.
$v_1$: $-\pi/\pi = -1$ V, $v_2$: 0
:::step Add.
$v_1 = 0.5 - 1$, $v_2 = 0.5 + 0$
:::answer $\ans{-0.5\ \text{V and}\ 0.5\ \text{V}}$
:::more **A different story in each half,** then the mean of both.

**Wrong turns**
- D₁ and D₂ thought to rectify: back to back in parallel = a wire for both directions ✓.
- V₂ negative too.
- Mean of a half wave = V_m/2.

**Finished:** v₂: +0.5 V; negative half: 0: mean 0.5. v₁: +0.5 from the positive half, −(π)/π = −1 from the negative: −0.5 V ✓. Sum v₁ + v₂ = 0 = mean of the source ✓: the best check.

**Why does a circuit without a dc source have dc voltage?** The diode treats the halves differently.

**Reading trick:** the amplitude π is chosen since the mean of a half sine is V_m/π: gives 1.

**With real diodes** of 0.7 V: numbers change, method not.

**General plan for all "find the average" questions:** (1) which diodes in each half; (2) draw; (3) area; (4) ÷ full period.
:::remember **Sine circuits with diodes: one half at a time.**
```

## Clippers and clampers

![Clipper and clamper outputs for a sine input](fig:ad5-clip)

### Clipper: a fence at the output

The input comes through a resistor. At the output a diode with a battery waits. As long as the diode is off, the output simply follows the input. When the output reaches the level of the battery (plus 0.7 V), the diode opens and holds it there. The surplus falls over the resistor.

So a clipper needs only one question: **at which output voltage does each branch open?**

![The fence: a branch opens when the output reaches its battery](fig:ad5-clipper)

```example Worked example 9: one branch holds, the other only shares (GATE 2003)
$10\sin\omega t$ comes through 10 kΩ to the output. Branch 1: a diode pointing **up** to the output, with 10 kΩ and a battery that puts its lower end at $-4$ V. Branch 2: a diode pointing **down**, into a battery of $+4$ V. Find the highest and lowest output.
:::given $\given{\pm10\ \text{V}},\ \given{+4\ \text{V}}$ without a resistor, $\given{-4\ \text{V}}$ with 10 kΩ
:::find $V_{max}$, $V_{min}$
:::idea A branch without a resistor holds hard. A branch with one makes a divider.
:::step Output wants to go above $+4$: branch 2 opens.
$V_{max} = +4$ V
:::step Output goes below $-4$: branch 1 opens. Now $-10$ and $-4$ are joined by two equal resistors.
$(-10 - 4)/2$
:::answer $\ans{+4\ \text{V and}\ -7\ \text{V}}$
:::more **A wall of concrete and a wall of rubber.**

**Wrong turns**
- V_min = −4: rubber taken as concrete.
- V_max as a divider: no resistor stands in that branch.
- −10.

**Finished:** V_min = (−10 − 4)/2 = −7 V.

**Between −4 and +4:** output = input (no current, no drop over 10 kΩ) ✓.

**Transfer picture:** slope ½ below −4, slope 1 in the middle, 0 above +4: GATE likes to show this line and ask for the circuit: slope = R₂/(R₁ + R₂); 0 means "no resistor".

**Input for V_max:** from +4 V on.

**Meaning:** protection of an ADC input: hard limit at the supply; soft one for rounding the sound of a guitar ("overdrive").

**Another resistor in the lower branch, 5 kΩ:** (−10 · 5 − 4 · 10)/15 = −6 V.
:::remember **Two equal resistors: the middle.**
```

```example Worked example 10: asked for the input (GATE 2014)
$v_i$ comes through 10 kΩ. The load is 10 kΩ. Across it: a diode down into $-1$ V, and a diode up from $-2$ V. For which $v_i$ is there no clipping?
:::given fences at $\given{-1\ \text{V}}$ and $\given{-2\ \text{V}}$ of the **output**
:::find range of $v_i$
:::idea Between the fences no diode conducts, and the output is just half the input.
:::step Output between $-2$ and $-1$ V.
$v_o = v_i/2$
:::step So the input is twice as much.
between $-4$ and $-2$ V
:::answer $\ans{-4\ \text{V} < v_i < -2\ \text{V}}$
:::more **The fence stands in the garden, but you are asked where the ball was thrown from.**

**Wrong turns**
- −2 to −1: output.
- −1 to −0.5: divided.
- Positive range: both fences are negative.

**What happens outside?** v_i > −2: the upper diode holds −1; v_i < −4: the lower holds −2. For v_i = 0 the output is −1 V!: a surprise: the "limiter" is active even at zero input.

**The middle:** v_i = −3 → −1.5 ✓ slope ½.

**Without the load** the range would be −2 to −1.

**With load R_L:** factor (10 + R_L)/R_L.

**Thevenin** first: v_i/2 behind 5 kΩ: then an ordinary clipper with fences −2, −1: ✓ always reduce first.

**Two batteries of the same sign:** the band does not contain zero: allowed.
:::remember **The fence stands at the output. The question may ask for the input.**
```

```example Worked example 11: Zener and diode (GATE 2011)
$V_i$ comes through 1 kΩ. Across the output: a 10 V Zener (cathode on top), and a diode pointing down into $+5$ V. Drops are 0.7 V. Find the limits of the output.
:::given $\given{V_Z = 10},\ \given{5\ \text{V}},\ \given{0.7\ \text{V}}$
:::find upper and lower limit
:::idea Who opens first on each side?
:::step Going up: diode at $5 + 0.7$, Zener at 10. The diode is first.
5.7 V
:::step Going down: the Zener works as a plain diode.
$-0.7$ V
:::answer $\ans{\text{from}\ -0.7\ \text{to}\ 5.7\ \text{V}}$
:::more **Two security guards at one door:** the one who stands nearer acts first.

**Wrong turns**
- 10 V as the upper limit.
- 10.7.
- −10: Zener thought to break in both directions.
- −0.7 for 5 V diode: it is far reversed: silent.

**Table**

| v_o wants to be | who | limit |
|---|---|---|
| above 5.7 | diode + 5 V | 5.7 |
| below −0.7 | Zener forward | −0.7 |

**When would the Zener work as a Zener?** If the 5 V were above 9.3 V.

**Input 20 V:** current (20 − 5.7)/1 = 14.3 mA into the 5 V source: it must be able to **take** current: ordinary supplies cannot: a weak point in practice.

**This is a logic level protector:** −0.7 to 5.7 V: inside each chip such diodes sit at each pin ✓.

**Two Zeners back to back:** ±(V_Z + 0.7): symmetrical clipper.
:::remember **The first one to open rules. The Zener never sees 10 V.**
```

### Clamper: lift the whole wave

Now put a **capacitor** in series and a diode from the output to ground, pointing **up**.

1. The first time the input goes negative, the diode opens and holds the output at 0. The capacitor charges to $V_m$.
2. From now on nothing can discharge it (the diode is shut, the load is large). So it is a **battery of $V_m$ in series** with the source.
3. Output = input + $V_m$. The wave has the same shape, but it runs from 0 to $2V_m$.

![A clamper: the capacitor becomes a battery and lifts the wave](fig:ad5-clamper)

Turn the diode round and the wave hangs from 0 down to $-2V_m$. The rule: **the output stays on the side to which the diode's arrow points.** Up arrow: above zero.

It works only if the capacitor does not lose charge in one period: $RC\gg T$.

```example Worked example 12: clamper
A sine of 10 V peak goes to an ideal clamper whose diode points down (from output to ground). Between which values does the output swing?
:::given $\given{V_m = 10\ \text{V}}$, arrow down
:::find limits
:::idea Arrow down: the output cannot go above 0.
:::step The capacitor charges to 10 V in the positive peak.
output = input − 10
:::step Limits.
$10 - 10$ and $-10 - 10$
:::answer $\ans{0\ \text{and}\ -20\ \text{V}}$
:::more **A lift that moves the whole house down,** without changing its height.

**Wrong turns**
- 0 and −10.
- −10 and +10: capacitor forgotten.
- 0 and +20: arrow up.
- Half wave: "diode cuts": it only adjusts once.

**Rule:** the diode's arrow shows where the wave is pushed: down → all below 0; up → all above ✓.

**With a real diode:** +0.7 to −19.3.

**With a battery of 3 V in series** (arrow down): top at 3: from 3 to −17.

**Condition:** RC ≫ T, else the wave sags.

**First quarter:** the capacitor must first fill: the clamp works from the first peak on.

**PIV:** 20 V.

**Where?** Television: "dc restorer"; the front of a voltage doubler ✓ next example; the bootstrap that drives upper MOSFETs.

**The mean** goes from 0 to −10 ✓ = −V_C.
:::remember **Peak to peak stays 20 V.**
```

### Voltage doubler: a clamper and a rectifier

Put a rectifier with a capacitor behind a clamper. The clamped wave has the peak $2V_m$, and the last capacitor keeps this peak. So from 5 V peak you get 10 V dc.

```example Worked example 13: the sign (GATE 2008)
A source $5\sin\omega t$ feeds $C_1$ (+ marked on the source side). From behind $C_1$ a diode leads down to ground. A second diode leads from the output towards the same point. $C_2$ is across the output, with + marked at the top. Find both voltages.
:::given $\given{V_m = 5\ \text{V}}$, no load
:::find $v_{C1}$, $v_{C2}$
:::idea First the clamper: arrow down, so its output is never above 0. Then the second diode keeps the **lowest** value.
:::step $C_1$ charges in the positive peak.
$v_{C1} = 5$ V
:::step The clamped wave runs from 0 to $-10$ V. $D_2$ passes on its lowest value.
$v_{C2} = -10$ V
:::answer $\ans{5\ \text{V},\ -10\ \text{V}}$
:::more **Two buckets, one lifted on top of the other.**

**Wrong turns**
- +10: arrow of the second diode not seen.
- C₂ = −5: only one step.
- C₁ = −5: marks not read.

**Doubler:** clamp + peak detector: 2V_m ✓.

**With load:** voltage drops: it falls with I/(fC), so only for small currents.

**More stages:** Cockcroft-Walton: each adds 2V_m: with it the first atom was split by machine in 1932; today in TV sets, X-ray devices, mosquito bats (400 V from 1.5 V battery + transformer).

**PIV of each diode:** 2V_m = 10 V.

**Both diodes turned:** +10.

**How long until ready?** Several periods: C₂ gets half of the rest each time: −5, −7.5, −8.75 (for equal capacitors) ✓ without load it reaches 10.

**Exam trap** is always the sign: draw the arrow, ask which plate it feeds.
:::remember **Size is easy. Watch the arrow for the sign.**
```

The **full-wave doubler** is simpler: one half wave fills one capacitor, the other half fills the second, and the load sees both in series. GATE 2015: 100 V peak, large $RC$: 200 V.

## The reason behind each result

```remember
- **Guess and test:** a diode has only two states, so a wrong guess shows itself.
- **PIV:** look at both ends of the shut diode.
- **Clipper:** a branch opens and holds its battery voltage.
- **Clamper:** a capacitor that cannot discharge is a battery.
- **Doubler:** clamper, then peak rectifier.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $V_{dc}$ and PIV of half wave, centre tap and bridge.
- Clipper: part of the wave removed. Clamper: dc level shifted.
```

### What GATE asks

```remember
- Which diode is on, and the current through it.
- Limits of a clipper, or its transfer curve.
- Doubler with signs. Mean value half by half.
```

**Typical GATE-style question:** A sine wave of 10 V peak is applied to an ideal positive clamper. The output swings between (A) −10 V and +10 V (B) 0 and +20 V (C) 0 and +10 V (D) −20 V and 0. Answer: (B)
