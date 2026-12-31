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
