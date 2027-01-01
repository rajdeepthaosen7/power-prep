## The idea: one recipe for all of them

You don't need ten formulas for ten circuits. You need one recipe and the courage to use it.

## How to solve any op-amp circuit

```remember
1. Is the feedback negative? Then $v_- = v_+$.
2. Find $v_+$ (no current goes in, so it is often a simple divider).
3. Now the − input has the same voltage. Write the currents there: what comes in through one resistor must go out through the other.
4. The output follows. Is it inside the rails?
```

## Inverting amplifier

$R_1$ from the source to −, $R_f$ from the output to −, + at ground.

![The inverting amplifier and its virtual ground](fig:ad7-inv)

- + is at ground, so − is at 0 V as well.
- The current through $R_1$ is $v_i/R_1$. It can't go into the op-amp, so it goes on through $R_f$.
- It starts at 0 V and flows through $R_f$, so the other end lies **lower**: $v_o = 0 - \dfrac{v_i}{R_1}R_f$.

```formula
$$v_o = -\frac{R_f}{R_1}v_i, \qquad R_{in} = R_1$$
```

**Picture it as a seesaw.** The pivot is the virtual ground. $R_1$ and $R_f$ are the two arms. Push one end up by $v_i$, the other goes down, in the ratio of the arms.

![The inverting amplifier is a seesaw; the pivot is the virtual ground](fig:ad7-seesaw)

```example Worked example 1: choose R₁ (GATE 2005)
The gain shall be between −10 and −25. $R_F$ may be at most 1 MΩ. The input resistance shall be as large as possible. Find $R_1$.
:::given $\given{|A|\ \text{from 10 to 25}},\ \given{R_F\le1\ \text{M}\Omega}$
:::find $R_1$
:::idea $R_{in} = R_1 = R_F/|A|$. Large top, small bottom.
:::step Largest $R_F$, smallest gain.
$1\ \text{M}/10$
:::answer $\ans{R_1 = 100\ \text{k}\Omega}$
:::more **The door is as wide as the first resistor:** want little current in, make it large.

**Wrong turns**
- 1 M/25 = 40 kΩ: fits gain 25, but smaller R_in ✓.
- Infinite.
- R₁ = 1 MΩ.

**How is the range set?** R₁ = 100 kΩ fixed, R_F from 1 MΩ up to 2.5 MΩ? Not allowed: max 1 MΩ. So for −25 the R₁ must be 40 kΩ ✓: read: largest possible within the allowed range: gain −10 with 100 kΩ.

**Need more?** T network (next), or a follower in front ✓.

**Why is R_F limited?** Bias current 80 nA · 1 MΩ = 80 mV of error ✓; noise; stray capacitance.

**Compensation:** resistor R₁ ∥ R_F at the + input ✓: MCQ: "purpose?".

**Source with 10 kΩ of its own:** adds to R₁: gain 9.1.

**Non-inverting** does not have this problem.
:::remember **R_in of an inverting amplifier is R₁, not infinite.**
```

```example Worked example 2: a T in the feedback (GATE 2003)
$R_1 = 1$ kΩ. From − 10 kΩ lead to a node T. From T 10 kΩ lead to the output and 1 kΩ to ground. Find the gain.
:::given $\given{1,\ 10,\ 10,\ 1\ \text{k}\Omega}$
:::find $v_o/v_i$
:::idea Take $v_i = 1$ V and walk along with the current.
:::step 1 mA goes through the first 10 kΩ.
T is at $-10$ V
:::step From ground to T through 1 kΩ.
10 mA more
:::step 11 mA through the last 10 kΩ.
$-10 - 110 = -120$ V
:::answer $\ans{-120}$
:::more **A river that takes in a side stream:** first 1, then 11.

**Wrong turns**
- −20: series 10 + 10.
- −10 · 11 = −110: the first −10 V forgotten ✓.
- 1 kΩ in parallel with something.

**Formula:** −(R₂ + R₄ + R₂R₄/R₃)/R₁ = −(10 + 10 + 100)/1 = −120 ✓: star-delta transformation behind it.

**With a single resistor:** 120 kΩ: here no gain; but with R₁ = 1 MΩ one would need 120 MΩ: T does it with 10 MΩ-class parts ✓.

**Price:** offset and noise are amplified about eleven times more ✓.

**v_i = 0.1 V:** −12 V: near the rail.

**If R₃ → ∞:** −20 ✓ test.

**Method:** walking with the current is quicker than any formula: works for ladders of all lengths ✓.

**The next example** is the same with the signal at +.
:::remember **A T gives a large gain with small resistors.**
```

## Non-inverting amplifier and buffer

The signal goes to +. $R_1$ from − to ground, $R_f$ from the output to −.

The − input follows the signal: it is at $v_i$. So $R_1$ has $v_i$ across it, and the current $v_i/R_1$ comes from the output through $R_f$. The output is $v_i + \dfrac{v_i}{R_1}R_f$.

```formula
$$v_o = \left(1 + \frac{R_f}{R_1}\right)v_i, \qquad R_{in} = \infty$$
**Follower (buffer):** output tied to −. $v_o = v_i$.
```

What is a gain of 1 good for? A weak source, like a pH probe with 100 MΩ, would break down under any load. The follower takes nothing from it and gives the same voltage with full strength.

```example Worked example 3: check the rails (GATE 2010)
2 V at +. $R$ from − to ground, $2R$ in the feedback, supply ±10 V. Find $V_o$.
:::given $\given{2\ \text{V}},\ \given{R_f = 2R_1}$
:::find $V_o$
:::idea A third of the output must be 2 V.
:::step Gain.
$1 + 2 = 3$
:::step Output, inside ±10?
$6$ V, yes
:::answer $\ans{6\ \text{V}}$
:::more **A recipe for three guests in a pot for ten:** fits; for four guests not.

**Wrong turns**
- −4.
- 2 · 2 = 4.
- Rails ignored ✓: habit: last look.

**With the load** of 1 kΩ: 6 mA: fine.

**Largest input:** 3.33 V ✓.

**With 4 V:** output 10 (or about 9 real): then v₋ = 3.33 ≠ 4: virtual short lost ✓: likely follow-up: "find v₋".

**Current in the divider:** 2 V/R.

**If the 2 V source has 10 kΩ:** no change: no input current ✓.

**A sine of 4 V peak:** top cut at 10 V: from 56° to 124° ✓.

**Gain by the lever picture:** pivot at ground, 2 V at arm R, output at arm 3R: 6 ✓: seesaw: helpful for all non-inverting.
:::remember **With 4 V at the input it would be 12: the answer would be the rail.**
```

```example Worked example 4: a T again, from the other side (GATE 2017)
$v_s$ goes through $2R$ to +, and $2R$ from + to ground. From − $R$ leads to ground and $R$ to a node T. From T $R$ leads to ground and $R$ to the output. Find $v_o$.
:::given the ladder of equal $R$
:::find $v_o$
:::idea Take $v_s = 2$ V and $R = 1$ kΩ. Then + is at 1 V.
:::step − at 1 V: 1 mA to ground, coming from T.
T is at 2 V
:::step From T to ground 2 mA; together from the output.
3 mA
:::step Output.
$2 + 3 = 5$ V for 2 V
:::answer $\ans{v_o = 2.5\,v_s}$
:::more **Climbing a ladder with equal rungs:** 1, 1, 2, 3, 5: Fibonacci!

**Wrong turns**
- v₊ = v_s ✓: divider halves it.
- 5.
- T treated as ground.

**Walk:** − at 1 V; 1 mA; T at 2 V; 2 mA down; 3 mA; output 5 V ✓: ratio 5/2 = 2.5.

**One more rung:** 8 mA, output 13 V ✓: 1, 2, 5, 13: every second Fibonacci number.

**No formula needed:** choose easy numbers and walk ✓: linear circuits allow any start value: the best trick of the lesson.

**Input resistance:** 4R.

**Compare with example 2:** there the start is a current, here a voltage; the walk is the same.

**With rails ±10:** v_s up to 4 V.

**Time** 40 seconds against 4 minutes with node equations.
:::remember **Choose easy numbers and climb.**
```

## Summing amplifier

Several sources, each with its own resistor, meet at the virtual ground. Each sends its current as if the others weren't there, because the node always stays at 0 V. The currents add.

```formula
$$v_o = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \dots\right)$$
```

With $R, 2R, 4R$ this is the weighted-resistor DAC.

```example Worked example 5: three inputs (GATE 2016)
$V_3$ goes through 1 Ω to −, feedback 9 Ω. $V_1$ goes through 1 Ω and $V_2$ through 4 Ω to +. Find the output.
:::given $\given{1,\ 9\ \Omega}$ at −, $\given{1,\ 4\ \Omega}$ at +
:::find $V_{out}$
:::idea Superposition: each input alone.
:::step + input: the nearer source (1 Ω) counts more.
$V_+ = 0.8V_1 + 0.2V_2$
:::step Gain for +, gain for −.
$10$ and $-9$
:::answer $\ans{8V_1 + 2V_2 - 9V_3}$
:::more **Three voices, one after another:** the others are switched to ground.

**Wrong turns**
- Weights reversed: 0.2 and 0.8 ✓: the smaller resistor pulls more.
- +9 instead of 10.
- V₁ and V₂ sums without divider.

**V₊ by Millman:** (V₁/1 + V₂/4)/(1 + ¼) = 0.8V₁ + 0.2V₂ ✓.

**Check with equal inputs of 1 V:** V₊ = 1; output 10 − 9 = 1 ✓ (difference amplifier with equal signals: follower).

**Sum of weights:** 8 + 2 − 9 = 1 ✓: always so if nothing leads from + to ground.

**Numbers:** V₁ = 1, V₂ = 1, V₃ = 1.5: −3.5.

**Resistor from + to ground of 4 Ω:** weights: 0.667, 0.167: new sum.

**Ohm values** in the exam are unreal: ratios only ✓.

**Non-inverting adder:** weights influence each other; inverting adder: independent ✓ MCQ.
:::remember **Weights at +: the other resistor over the sum.**
```

## Difference amplifier

$v_1$ through $R_1$ to −, $R_2$ in the feedback. $v_2$ through $R_1$ to +, $R_2$ from + to ground.

By superposition: $v_1$ alone gives $-\dfrac{R_2}{R_1}v_1$. $v_2$ alone gives $v_2\cdot\dfrac{R_2}{R_1 + R_2}\cdot\left(1 + \dfrac{R_2}{R_1}\right) = \dfrac{R_2}{R_1}v_2$. The divider has just the size that makes both sides equal. That is why it is there.

```formula
$$v_o = \frac{R_2}{R_1}(v_2 - v_1)$$
```

```example Worked example 6: resistors that don't match (GATE 2024)
− side: 10.5 kΩ and 101 kΩ. + side: 9.5 kΩ and 101.5 kΩ to ground. Find the CMRR in dB.
:::given $\given{10.5,\ 101}$ and $\given{9.5,\ 101.5\ \text{k}\Omega}$
:::find CMRR
:::idea Gain of each input alone. Then: what is their sum (common), what is their mean size (difference)?
:::step Input 1.
$-101/10.5 = -9.619$
:::step Input 2.
$\dfrac{101.5}{111}\times10.619 = 9.710$
:::step Common gain and difference gain.
$0.091$ and $9.665$
:::step Ratio.
$20\log106$
:::answer $\ans{40.5\ \text{dB}}$
:::more **Two scales that should be equal, but are 5% off:** the difference scale then also weighs the wind.

**Wrong turns**
- "Difference amplifier: CMRR infinite."
- 10 log.
- Only gains subtracted.

**Finish:** A_c = 0.091; A_d = (9.619 + 9.710)/2 = 9.665; ratio 106; 40.5 dB ✓.

**Estimate:** CMRR ≈ (1 + G)/(total mismatch): (1 + 10)/(0.105) = 105 ✓: 1% resistors with gain 10: at worst 11/0.04 = 275: 49 dB ✓ rule: resistors, not op-amps, limit.

**Trim:** a small potentiometer in one arm.

**Hum of 1 V:** 91 mV at the output.

**Condition for perfection:** R₂/R₁ = R₄/R₃ ✓: ratios, not values.

**Instrumentation amplifier** first amplifies the difference (×100), so CMRR grows by the same ✓: next example.

**Strain gauge:** 2.5 V common, 5 mV signal: 60 dB at least.
:::remember **A few per cent of mismatch destroy the CMRR. The op-amp was ideal!**
```

## Instrumentation amplifier

The difference amplifier has two faults: its input resistance is only about $R_1$, and to change the gain you must change two resistors exactly alike. The cure: two followers in front. And one clever step more: join their − inputs by a single resistor $R_G$.

![Instrumentation amplifier: the difference appears over R_G and drives one current through three resistors](fig:ad7-ina)

By the virtual shorts, the ends of $R_G$ are at $v_1$ and $v_2$. So the current is $\dfrac{v_2 - v_1}{R_G}$. It can come only from the outputs, through both resistors $R$. So between the two outputs there is this current times $(R_G + 2R)$.

```formula
$$v_o = \left(1 + \frac{2R}{R_G}\right)(v_2 - v_1)$$
```

What is **common** to both inputs makes no current in $R_G$, so it is not amplified at all in the first stage. That is why the CMRR is so high.

```example Worked example 7: with 2R in the middle (GATE 2014)
$R_G = 2R$, all other resistors $R$. Find the size of the gain.
:::given $\given{R_G = 2R}$
:::find gain for the difference
:::idea One current through $R$, $2R$, $R$.
:::step Factor.
$4R/2R = 2$
:::answer $\ans{2}$
:::more **A see-saw held by three equal pieces:** the middle one decides how strong.

**Wrong turns**
- 1 + 2R/R_G with R_G = R: 3.
- 1 + 1/2 = 1.5: only one R counted: formula 1 + 2R/R_G = 1 + 1 = 2 ✓.
- Second stage gain ≠ 1: here R, R: 1.

**Why so good?** Common signal: no current in R_G: passes with gain 1; difference: gain 2 ✓; the last stage removes the common part.

**One resistor sets the gain** ✓: R_G outside the chip: AD620: 1 + 49.4 k/R_G.

**R_G → ∞:** gain 1; R_G = R/50: 101.

**Input resistance** endless on both sides ✓: advantage over the simple difference amplifier.

**Largest common voltage:** first stage must not hit the rail ✓: V_c ± G V_d/2.

**Sign:** swap the inputs: −2.

**Uses:** ECG, scales, thermocouples.
:::remember **For the sign look which output goes to + of the last stage.**
```

```remember
An instrumentation amplifier needs: **high CMRR, high input impedance, high linearity**, low output impedance. (GATE 2015: "high output impedance" is the wrong one.)
```

## Voltage-to-current converter

Put the load itself into the feedback path, and a resistor $r$ from − to ground. The voltage over $r$ is forced to be $V_+$. So its current is $V_+/r$, and this same current must come through the load, whatever the load is.

```formula
$$I_L = \frac{V_+}{r}$$
```

## Negative impedance converter

$Z$ from + to the output, $R_1$ from the output to −, $R_2$ from − to ground. The output is **higher** than the input. So through $Z$ the current flows from the output **back to the source**. You apply a plus and the current comes out: a negative resistance.

```formula
$$v_o = v\left(1 + \frac{R_1}{R_2}\right)$$
$$i = \frac{v - v_o}{Z}$$
$$Z_{in} = -Z\frac{R_2}{R_1}$$
```

```example Worked example 8: negative input resistance (GATE 2004)
10 kΩ from − to ground, 100 kΩ in the feedback, 1 MΩ from the output to +. Find the input resistance at +.
:::given $\given{10,\ 100\ \text{k}\Omega},\ \given{1\ \text{M}\Omega}$
:::find $R_{in}$
:::idea Take 1 V at the input.
:::step Output.
$11$ V
:::step Current through 1 MΩ into the circuit.
$(1 - 11)/1\ \text{M} = -10\ \mu\text{A}$
:::answer $\ans{R_{in} = -100\ \text{k}\Omega}$
:::more **A shop that pays you for buying:** push voltage in, and current comes back.

**Wrong turns**
- +100 kΩ.
- 1 MΩ: other end thought at ground ✓.
- 1 MΩ/11 = 91 k.

**Formula:** −R · R₁/R_f = −1 M · 10/100 = −100 kΩ ✓; or R/(1 − G) = 1 M/(1 − 11) ✓: Miller's theorem with positive gain: learn this one.

**With gain exactly 1:** endless: **bootstrapping** ✓; gain below 1: larger than R; negative gain: smaller (Miller).

**Stable?** Only if the source resistance is below 100 kΩ ✓: else positive feedback wins: latches.

**Use:** cancels losses: oscillator: −R beside an LC with loss +R ✓; Howland current source.

**Power:** 1 V, 10 µA: 10 µW from the op-amp's supply: no miracle.

**Quick:** 1 V test source: always.
:::remember **The source is paid instead of paying.**
```

## Log amplifier

A transistor in the feedback, the input through $R$. The − input stays at 0 V. The current $v_i/R$ must go through the transistor, and a transistor needs just that $V_{BE}$ which belongs to this current: $V_{BE} = V_T\ln(I/I_S)$.

```formula
$$v_o = -V_T\ln\frac{v_i}{RI_S}$$
For silicon about −0.7 V.
```

Change transistor and resistor and you get the **antilog** amplifier. Log, add, antilog: this is how analog circuits multiply.

```example Worked example 9: walk along a chain (GATE 2025)
Four 10 kΩ in a row from ground: ground, − of op-amp 1, output of op-amp 1, − of op-amp 2, output. $V_{in}$ is applied between the two + inputs: $V_2$ at op-amp 2 and $V_1$ at op-amp 1. Find the gain.
:::given all resistors equal
:::find $V_{out}/(V_2 - V_1)$
:::idea Each op-amp makes its − equal to its +.
:::step Op-amp 1: gain 2.
its output is $2V_1$
:::step Between $2V_1$ and $V_2$ there is one resistor, and the next has the same current.
$V_{out} = V_2 + (V_2 - 2V_1)$
:::answer $\ans{V_{out} = 2(V_2 - V_1):\ \text{gain } 2}$
:::more **A chain walk:** from ground step by step to the output.

**Wrong turns**
- 1.
- V_out = 2V₂ − V₁.
- Signs of V_in.

**Finish:** V_out = V₂ + (V₂ − 2V₁) = 2V₂ − 2V₁ = 2V_in ✓.

**This is the two-op-amp instrumentation amplifier** ✓: saves one op-amp; both inputs endless.

**With other ratios:** R₄/R₃ = R₁/R₂ needed for good CMRR; gain 1 + R₄/R₃ ✓.

**Extra R_G between the two − inputs:** + 2R/R_G ✓.

**Common voltage 3 V on both:** op-amp 1 gives 6 V; output 0 ✓: watch the rail of op-amp 1.

**Weak point:** V₁ goes through two op-amps, V₂ through one: at high f no longer in step: CMRR falls ✓.

**Test with numbers:** V₁ = 0, V₂ = 1: 2 ✓; V₁ = 1, V₂ = 0: −2 ✓.
:::remember **A difference amplifier with infinite input resistance and only two op-amps.**
```

## The reason behind each result

```remember
- **Inverting gain:** one current through two resistors, pivot at 0 V.
- **Non-inverting gain:** the divider must return exactly the input.
- **Summing:** the virtual ground keeps the sources apart.
- **Instrumentation:** only the difference drives a current through $R_G$.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Gain of inverting and non-inverting amplifiers, follower, adder.
- Uses of an instrumentation amplifier.
```

### What GATE asks

```remember
- Ladders and T networks. Two op-amps in a row.
- Input resistance, also negative. CMRR with unequal resistors.
```

**Typical GATE-style question:** A non-inverting amplifier has $R_f$ = 9 kΩ and $R_1$ = 1 kΩ. Its gain is (A) −9 (B) 9 (C) 10 (D) 0.9. Answer: (C)
