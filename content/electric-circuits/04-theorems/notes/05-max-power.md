## The question

A source with internal resistance $R_s$ (or any circuit reduced to its Thevenin form: a voltage $V_{Th}$ in series with $R_{Th}$, lesson 3) feeds a load resistance $R_L$. We are free to choose $R_L$. Which load gets the **most power**?

Think of the two extreme loads first.

- **$R_L = 0$ (a short).** The current is as big as it can be, $V/R_s$. But the voltage across a short is zero, and power = voltage × current = 0.
- **$R_L = \infty$ (open).** The voltage across the load is the full $V$. But no current flows, so the power is again 0.

![Three loads on the same source: a short gets big current but no voltage, an open circuit gets full voltage but no current, and the matched load RL = Rs gets half of each, which is the most power](fig:ec4-mpt-extremes)

Zero at one end, zero at the other end, and positive in between. So somewhere in between there is a **best** load. Let us first find it by trying numbers, then prove it.

```example Table of load power
:::given
$V = 12$ V, $R_s = 3\ \Omega$.
:::find
Load power for $R_L$ = 1, 3 and 9 Ω.
:::idea A small load gets much current but little voltage; a large one the reverse. In between lies the best: load equal to the inner resistance.
:::step $R_L = 1$: $I = 12/(3+1) = 12/4 = 3$ A
$P = 3^2\times1 = 9\times1 = 9$ W
:::step $R_L = 3$: $I = 12/(3+3) = 12/6 = 2$ A
$P = 2^2\times3 = 4\times3 = 12$ W
:::step $R_L = 9$: $I = 12/(3+9) = 12/12 = 1$ A
$P = 1^2\times9 = 9$ W
:::answer
The most power (12 W $= 12^2/(4\times3)$ ✓) comes at $R_L = R_s = 3\ \Omega$. A smaller or a larger load both get less.
:::more **Cycling:** in a very low gear you pedal fast without force, in a very high one hard without speed. In between lies the best power.

**Did you see?** 1 Ω and 9 Ω give the same: since 1 × 9 = 3²: two loads with product $R_s^2$ get equal power. GATE: "a source gives equal power to 1 Ω and 9 Ω: inner resistance?" 3 Ω ✓ in one second.

**Wrong turns**
- Largest power at the largest current (0 Ω: 4 A, but 0 W).
- Largest at the largest voltage (open).

**Proof without calculus:** $P = \dfrac{V^2}{R_L + 2R_s + R_s^2/R_L}$: the sum $R_L + \dfrac{R_s^2}{R_L}$ is smallest when both parts are equal ✓: the same thought as in Kelvin's law.

**How flat is the top?** At $R_L = 2R_s$: 10.67 W: still 89%. So a mismatch of two does little harm.

**Load voltage at the match:** half of V.
:::remember **R_L = R_s: P = V²/4R_s.**
```

## Deriving the condition

The current in the loop is $I = \dfrac{V}{R_s + R_L}$, and the load power is $P_L = I^2R_L$:

```formula
$$I = \frac{V}{R_s + R_L}, \qquad P_L = I^2R_L = \frac{V^2R_L}{(R_s + R_L)^2}$$
```

**By calculus.** At the top of a hill the slope is zero. So set $dP_L/dR_L = 0$. Use the quotient rule, $\dfrac{d}{dx}\dfrac{u}{w} = \dfrac{u'w - uw'}{w^2}$, with $u = R_L$ (so $u' = 1$) and $w = (R_s + R_L)^2$ (so $w' = 2(R_s + R_L)$); the constant $V^2$ stays outside:

$$\frac{dP_L}{dR_L} = V^2\,\frac{(R_s+R_L)^2 - R_L\cdot2(R_s+R_L)}{(R_s+R_L)^4} = 0$$

The fraction is zero only when its top is zero. Divide the top by $(R_s + R_L)$, which is never zero:

$$R_s + R_L - 2R_L = 0 \quad\Rightarrow\quad R_L = R_s$$

**Without calculus.** Turn the power upside down and use $(R_s + R_L)^2 = (R_s - R_L)^2 + 4R_sR_L$:

$$\frac{V^2}{P_L} = \frac{(R_s + R_L)^2}{R_L} = \frac{(R_s - R_L)^2}{R_L} + 4R_s$$

The first term is a square divided by a positive number, so it is never negative, and it is **zero only when $R_L = R_s$**. So $V^2/P_L$ is smallest, and $P_L$ is largest, at $R_L = R_s$. And then $V^2/P_L = 4R_s$, which gives the maximum power directly.

```definition
**Maximum power transfer theorem (DC):** A load gets maximum power when its resistance **equals the Thevenin (source) resistance**: $R_L = R_{Th}$. Then
$$P_{max} = \frac{V_{Th}^2}{4R_{Th}}$$
In Norton form ($I_N$ with $R_N$ in parallel): $P_{max} = \dfrac{I_N^2R_N}{4}$.
```

At the match, the voltage splits equally: half of $V_{Th}$ across $R_{Th}$ and half across the load. So $P_{max} = \dfrac{(V_{Th}/2)^2}{R_{Th}} = \dfrac{V_{Th}^2}{4R_{Th}}$, the same answer again.

![Load power peaks at RL = Rth, where efficiency is only 50 %](fig:ec4-maxpower)

The curve is flat near its top. A load 2 times too big or 2 times too small still gets $4\times2/(1+2)^2 = 8/9$, about 89 %, of the maximum. So an exact match is not critical.

## Efficiency at maximum power

The same current $I$ flows through $R_s$ (inside the source) and $R_L$ (the load). The load gets $I^2R_L$; the source makes $I^2(R_s + R_L)$. So the **efficiency** $\eta$ (useful power ÷ power made) is

$$\eta = \frac{I^2R_L}{I^2(R_s + R_L)} = \frac{R_L}{R_s + R_L}$$

At $R_L = R_s$: $\eta = \dfrac{R_s}{2R_s} = \dfrac12$. Equal resistances in series with the same current take **equal** power, so half the power is wasted inside the source.

```remember
- Efficiency at maximum power transfer = **50 %**: half the power is lost inside the source.
- So if a load gets 30 W at maximum power transfer, the source **generates 60 W**.
- Power systems never work this way (they want high efficiency, so $R_L \gg R_s$, efficiency close to 100 %). Electronics and communication circuits (amplifier to speaker, antenna to receiver) do, because there the small signal power matters most, not the waste.
```

```example Power generated at maximum transfer
:::given
Under maximum power transfer, a source delivers 30 W to its load.
:::find
The power generated by the source.
:::idea At the match, load and inner resistance are equal and carry the same current. So the same heat is lost inside.
:::step At the match, the internal resistance takes the same power as the load
$30$ W lost inside
:::step Power generated
$30 + 30 = 60$ W
:::answer
60 W (efficiency $30/60 = 50\%$).
:::more **Half for the guest, half for the kitchen.**

**Wrong turns**
- 30 W, or 120.
- "50% always inside the source": with a Thevenin circuit that stands for a larger network, the **real** losses are higher: the half is only true for the equivalent: if the original has parallel branches, the source gives more than 60 W. Read "single source with series resistance".

**So why does no power station work at the match?** Half of all coal would heat the generators. There one wants efficiency: load resistance much larger than the inner one: 95% and more. Matching is for weak signals: antenna, loudspeaker, solar panel (its own MPPT), radio: where the power is small and precious.

**Efficiency in general:** $\eta = \dfrac{R_L}{R_L + R_s}$: 3 : 1 gives 75% with ¾ of the largest power: a good compromise.
:::remember **Match: 50% efficiency.**
```

## Using it on a real circuit: Thevenin first

The theorem talks about $R_{Th}$, so first reduce the circuit to its Thevenin form (lesson 3), with the load removed.

```example Maximum power from a divider circuit
:::given
12 V source, 4 Ω in series, 12 Ω across terminals a–b; a variable load $R_L$ across a–b.
:::find
$R_L$ for maximum power, and that power.
:::idea First make the box into one battery with one resistor. Only then does the rule "load = inner resistance" hold.
:::step Thevenin voltage (divider)
$12\times\dfrac{12}{16} = 9$ V
:::step Thevenin resistance (source shorted): $4\parallel12$
$\dfrac{4\times12}{16} = 3\ \Omega$
:::step Best load
$R_L = 3\ \Omega$
:::step $P_{max} = V_{Th}^2/(4R_{Th})$
$\dfrac{9^2}{4\times3} = \dfrac{81}{12} = 6.75$ W
:::answer
$R_L = 3\ \Omega$, 6.75 W. Note: the best load is **not** 4 Ω (the resistor next to the source) and not 12 Ω. It is what the load "sees" looking back.
:::more **Ask what the load sees when it looks back.**

**Wrong turns**
- 4 Ω → load gets: $\dfrac{9^2\times4}{49} = 6.61$ W: nearly as much: so the options are close: calculate exactly.
- $\dfrac{12^2}{4\times4} = 9$ W: source voltage used.
- 12 ∥ load forgotten.

**What does the source really give?** Load 4.5 V, 1.5 A; the 12 Ω: 0.375 A; source 1.875 A × 12 = 22.5 W: efficiency 30%, not 50% ✓ (see the note before).

**Typical chain in GATE:** network → $V_{Th}$ → $R_{Th}$ → P: three small steps; the marks are lost in $R_{Th}$, mostly with a dependent source.

**If the 12 Ω itself is the thing asked** ("which R across a-b"), then it is not part of the network: $R_{Th} = 4$. So first underline what is the load.

**With two sources** find $V_{Th}$ by superposition or Millman, then the same.
:::remember **Match to R_Th, not to the nearest resistor.**
```

The same works with dependent sources, as long as $R_{Th}$ is positive. In lesson 4 we found 28 V with 8 Ω, so the best load there is 8 Ω and $P_{max} = 28^2/(4\times8) = 784/32 = 24.5$ W. (With a negative $R_{Th}$ there is no maximum: the formula would give a negative "best load", which no real resistor can be.)

## AC sources: the conjugate match

Now the source has an impedance $Z_s = R_s + jX_s$ ($X_s$ = its reactance in ohms, positive if inductive). The load is $Z_L = R_L + jX_L$. Let $V$ be the **rms** source voltage. The current has size $|I| = \dfrac{V}{|Z_s + Z_L|}$, and only the load's **resistance** takes real power:

$$P_L = |I|^2R_L = \frac{V^2R_L}{(R_s + R_L)^2 + (X_s + X_L)^2}$$

We have two knobs, $R_L$ and $X_L$. Look at $X_L$ first. It appears only in the bottom, in the term $(X_s + X_L)^2$, which can never be negative. The bottom is smallest (and so the power largest) when this term is **zero**: $X_L = -X_s$. The load's reactance **cancels** the source's reactance. An inductive source needs a capacitive load, and the other way round. (This is resonance: the loop then acts like pure resistance.)

With the reactances gone, we are back to the DC problem, so $R_L = R_s$.

![Impedance plane: Zs = Rs + jXs and the best load Zs* = Rs - jXs are mirror images about the R axis; added together the reactances cancel and leave 2Rs](fig:ec4-conjugate)

```formula
| Load allowed | Best load | Maximum power |
|---|---|---|
| Any complex $Z_L$ | $Z_L = Z_s^* = R_s - jX_s$ (**complex conjugate**: reactances cancel) | $\dfrac{V_{rms}^2}{4R_s}$ |
| Pure resistance only | $R_L = \lvert Z_s\rvert = \sqrt{R_s^2 + X_s^2}$ | less than above |
| Only $X_L$ adjustable ($R_L$ fixed) | $X_L = -X_s$ | $\dfrac{V^2R_L}{(R_s + R_L)^2}$ |
```

```example Conjugate match
:::given
A source of 100 V (rms) with $Z_s = 3 + j4\ \Omega$.
:::find
The best load and the maximum power.
:::idea A coil inside holds the current back. A capacitor of equal size in the load cancels it; then match the resistances.
:::step Conjugate of $Z_s$
$Z_L = 3 - j4\ \Omega$
:::step Loop impedance: reactances cancel
$(3 + 3) + j(4 - 4) = 6\ \Omega$
:::step Current
$100/6 = 16.67$ A
:::step Load power $= I^2R_L$
$16.67^2\times3 = 277.8\times3 = 833$ W
:::step Check by formula $V^2/(4R_s)$
$\dfrac{100^2}{4\times3} = \dfrac{10000}{12} = 833$ W ✓
:::answer
$Z_L = 3 - j4\ \Omega$ (a resistor with a capacitor), 833 W.
:::more **A swing set right:** coil and capacitor pass their energy to and fro between them and do not trouble the source any more.

**Wrong turns**
- $Z_L = Z_s$: $\dfrac{100}{10} = 10$ A: 300 W only.
- $|Z_s| = 5$ Ω: 100²·5/(8² + 4²) = 625 W: right only for a pure resistor.
- Peak instead of rms: with 100 V peak: 417 W.

**This is resonance:** the loop has only resistance. Load voltage: $16.67\times5 = 83$ V, inner voltage the same.

**Element:** at 50 Hz: $C = \dfrac{1}{314\times4} = 796$ µF.

**If only the load's X can be changed:** X = −4. If only R: next example. If R and X are both given limits, take the nearest.

**In radio** exactly this is the "antenna matching". In power: a capacitor bank at the load compensates the line's reactance only partly: for voltage, not for match.
:::remember **Z_L = Z_s* (sign of j turned).**
```

```watchout
$P_{max} = V^2/(4R_s)$ needs the **rms** voltage. If the source is given as $v(t) = V_m\cos\omega t$, then $V_{rms} = V_m/\sqrt2$ and $P_{max} = V_m^2/(8R_s)$.
```

## When the load must be a pure resistance

Often the load is a plain resistor (a heater, a lamp), so we cannot cancel the reactance. Only $R_L$ can change, and $X_L = 0$:

$$P_L = \frac{V^2R_L}{(R_s + R_L)^2 + X_s^2}$$

Set $dP_L/dR_L = 0$ with the quotient rule as before. The top of the derivative must be zero:

$$(R_s + R_L)^2 + X_s^2 - R_L\cdot2(R_s + R_L) = 0$$

Open the brackets: $R_s^2 + 2R_sR_L + R_L^2 + X_s^2 - 2R_sR_L - 2R_L^2 = 0$. The $2R_sR_L$ terms cancel, leaving

$$R_s^2 + X_s^2 - R_L^2 = 0 \quad\Rightarrow\quad R_L = \sqrt{R_s^2 + X_s^2} = |Z_s|$$

So a resistive load should equal the **size** of the source impedance, not its real part. (The DC rule $R_L = R_s$ is just the special case $X_s = 0$.)

![Power in a resistive load fed from Zs = 4 + j3: the curve peaks at RL = 5 ohm, the magnitude of Zs, not at 4 ohm, the real part; the dashed line shows the higher maximum a conjugate load would get](fig:ec4-resistive-load)

```example Resistive load on a complex source
:::given
$Z_s = 4 + j3\ \Omega$; the load must be purely resistive; source voltage $V$ (rms).
:::find
Best $R_L$, and how much power it gets compared with $R_L = 4\ \Omega$ and with a conjugate load.
:::idea If the load may only be a resistor, it cannot cancel the coil. The best it can do is to be as large as the **size** of the inner impedance.
:::step $|Z_s|^2 = 4^2 + 3^2$
$16 + 9 = 25$
:::step Square root
$R_L = 5\ \Omega$
:::step Power at 5 Ω: bottom $= (4+5)^2 + 3^2$
$81 + 9 = 90$, so $P = 5V^2/90 = 0.0556\,V^2$
:::step Power at 4 Ω: bottom $= (4+4)^2 + 3^2$
$64 + 9 = 73$, so $P = 4V^2/73 = 0.0548\,V^2$
:::step Conjugate load $4 - j3$: $V^2/(4\times4)$
$0.0625\,V^2$
:::answer
$R_L = 5\ \Omega$ = the magnitude of $Z_s$. It beats 4 Ω (the real part). The conjugate $4 - j3$ would give more, but it is not resistive, so it is not allowed here.
:::more **A key that is too simple for the lock:** the best simple key is as long as the lock is deep.

**Wrong turns**
- 4 Ω: the real part.
- 7 Ω: 4 + 3.
- Power by $\dfrac{V^2}{4R}$: no: the formula belongs to the conjugate match.

**Formula for this case:** $P = \dfrac{V^2}{2(R_s + |Z_s|)} = \dfrac{V^2}{18}$ ✓ 0.0556.

**Three cases side by side** (V = 100):

| load | P |
|---|---|
| conjugate 4 − j3 | 625 W |
| best resistor 5 Ω | 556 W |
| 4 Ω | 548 W |

**If the load has a fixed X and a variable R:** $R_L = |Z_s + jX_L|$ = $\sqrt{R_s^2 + (X_s + X_L)^2}$: the general rule: all that cannot be changed counts as part of the source. With it every variation can be solved: for a fixed $X_L$, add it first.

**With a transformer:** only the size of the load can be changed ($n^2$): again equal sizes: $n^2Z_L = |Z_s|$.
:::remember **Only R allowed: R_L = |Z_s|.**
```

```remember
- If the load's size can change but its power-factor angle is fixed, the best is $|Z_L| = |Z_s|$. A pure resistor is the case "angle = 0", which is why $R_L = |Z_s|$.
```

## When the source side can be changed

The theorem answers "which **load**?" for a **fixed** source. If instead the **load is fixed** and we can change a resistance on the **source side**, the answer is different. The load power is $I^2R_L$ with $R_L$ fixed, so we simply want the **biggest current**: make the source resistance as **small as possible**.

```example Variable resistor across the series resistor
:::given
10 V source → 6 Ω in series → 3 Ω load. A variable $R$ is connected across (in parallel with) the 6 Ω.
:::find
$R$ for maximum load power.
:::idea Here the load is fixed and the source side can be changed. More current is always better, so make the source side as small as possible.
:::step The load is fixed; load power $= I^2\times3$ grows with the current
we want the smallest series resistance
:::step $R$ in parallel with 6 Ω is smallest (zero) when $R = 0$
series resistance $= 0$
:::step Load voltage
$10$ V
:::step Load power
$10^2/3 = 100/3 = 33.3$ W
:::answer
$R = 0$. (Using "$R_L = R_s$" here, to make the source side 3 Ω, would give only $10^2\times3/36 = 8.3$ W, which is wrong.)
:::more **Who is being changed, the guest or the road?** If the guest is fixed, make the road as short as possible.

**Wrong turns**
- R = 6 Ω: 3 Ω in series: "matched".
- R = ∞: 10²·3/81 = 3.7 W: the least.

**Test at the ends:** for variable things on the source side the best is always at an end of the range: 0 or ∞. So try both ends: ten seconds.

**A trap in the other direction:** a fixed resistor in series **with the variable load**: "find $R_L$ for most power **in $R_L$**": then the fixed one belongs to the source. And "for most power in both together": add both: other answer.

**Example:** source 10 V, 2 Ω inside; load = 3 Ω fixed + R variable: most power in R: R = 5; most in the 3 Ω: R = 0; most in the pair: 3 + R = 2: impossible: R = 0. Three questions, three answers: read whose power is meant.
:::remember **Matching only when the LOAD varies.**
```

## Variable resistance with a fixed reactance

A source $V$ feeds a variable resistor $R$ in series with a fixed reactance $X$ (no other resistance). The power in $R$ is

$$P = |I|^2R = \frac{V^2R}{R^2 + X^2}$$

This is the resistive-load case with $R_s = 0$, so the best $R$ is $|Z_s| = |X|$. A quick check without calculus: $R^2 + X^2 - 2R|X| = (R - |X|)^2 \ge 0$, so the bottom is at least $2R|X|$, and $P \le \dfrac{V^2}{2|X|}$, reached when $R = |X|$.

**Where does the current phasor go?** As $R$ goes from 0 to ∞:

- At $R = 0$: $I = V/(jX)$, size $V/X$, 90° behind $V$ (for an inductive $X$).
- At $R = \infty$: $I = 0$.
- Always, the voltage across $R$ (in phase with $I$) and the voltage across $X$ (90° from $I$) are at right angles and add up to $V$.

Call $\phi$ the angle by which $I$ lags $V$. The reactance voltage is $V\sin\phi$, so $|I| = V\sin\phi/X = (V/X)\sin\phi$. A point whose distance from the origin is (diameter) × sin(angle) lies on a **circle through the origin** with that diameter. So the tip of $I$ runs along a **semicircle of diameter $V/X$**.

![As R goes from 0 to infinity, the tip of the current phasor moves along a semicircle of diameter V / X, from V / X at 90 degrees lag to zero; the point farthest along V is at R = X, the maximum-power point](fig:ec4-current-locus)

The power is $V$ times the part of $I$ **along** $V$. On the semicircle, that part is largest at the point farthest to the right, which is one radius, $V/(2X)$, at 45° lag, that is, at $R = X$. So $P_{max} = V\times\dfrac{V}{2X} = \dfrac{V^2}{2X}$: the same answer from the picture.

```remember
- $V$ feeds a variable $R$ in series with a fixed $X$: $P = \dfrac{V^2R}{R^2 + X^2}$, largest at $R = |X|$, giving $P_{max} = \dfrac{V^2}{2|X|}$.
- As $R$ goes from 0 to ∞, the current phasor $I = V/(R + jX)$ traces a **semicircle** of diameter $V/X$ (at $R = 0$, $I = V/X$ at 90°; at $R = \infty$, $I = 0$). This circle is the seed of the induction-motor circle diagram.
```

## How the exam asks it

```remember
- DC: $R_L = R_{Th}$, $P_{max} = V_{Th}^2/4R_{Th} = I_N^2R_N/4$, efficiency 50 %.
- Efficiency $\eta = R_L/(R_L + R_{Th})$; power systems run with $R_L \gg R_{Th}$.
- AC, any load: $Z_L = Z_s^*$, $P_{max} = V_{rms}^2/4R_s$. AC, resistive load: $R_L = |Z_s|$.
- Fixed load, variable source resistance → make it zero.
- Current locus with variable $R$ and fixed $X$: semicircle, diameter $V/X$; $P_{max} = V^2/2X$ at $R = X$.
```

```watchout
- Load power at maximum transfer is half of the power **generated**.
- Resistive load on a complex source: use the magnitude $|Z_s|$, not the real part.
- Find $R_{Th}$ with the load removed; the best load is not "the resistor next to it".
- Peak voltage given? Convert to rms first.
```

**Typical GATE-style question:** A source of 20 V with 5 Ω internal resistance feeds a variable load. The maximum power is (A) 80 W (B) 40 W (C) 20 W (D) 10 W. Answer: (C), $20^2/(4 \times 5)$.
