Measuring a resistance sounds easy: send a current, read the voltmeter and the ammeter, divide. But then the answer has the errors of **two meters** in it, and the meters disturb the circuit as well. Suppose you want 0.1 % accuracy and your meters are only 1 % good. What can you do? The trick is one we met in chapter 1: stop **reading** the meter, and use it only to say "equal". That is the bridge.

## Null methods

A null method compares the unknown with known standards and adjusts until a detector shows **zero**. The detector must be **sensitive**, but it need not be **accurate**, because nobody reads a value from it. All the accuracy comes from the standard resistors, and those can be made very exact.

```remember
Null methods (bridges, potentiometers) are more accurate than deflection methods, because the result depends on the **standards**, not on the calibration of the detector.
```

## The Wheatstone bridge

![The Wheatstone bridge](fig:me2-wheatstone)

Forget the diamond shape for a moment. There are just two chains of resistors across one battery. On the left, $P$ and $Q$ in series. On the right, $R$ and $S$ in series. Each chain divides the battery voltage. The galvanometer G joins their middle points.

If both middle points are at the **same voltage**, no current flows through G. That happens when both chains divide in the same way: the share across $P$ equals the share across $R$.

$$\frac{P}{P + Q} = \frac{R}{R + S} \quad\Rightarrow\quad PS = QR$$

So change $S$ until G reads zero, and the unknown is found from three known values. Notice that the battery voltage has dropped out: a weak battery makes no error.

```formula
$$\text{Balance:}\quad \frac PQ = \frac RS, \qquad R = S\,\frac PQ$$
**Easy to remember for any drawing:** the products of **opposite arms** are equal.
```

$P$ and $Q$ are called the **ratio arms**, and $S$ the standard arm. In a question with other letters, first find which arms are opposite. If $R_1, R_2$ are opposite and $R_3, R_4$ are opposite, then $R_1R_2 = R_3R_4$, so $R_1 = R_3R_4/R_2$.

```example Unknown resistance
:::given
$P = 100\ \Omega$, $Q = 1000\ \Omega$; balance with $S = 4250\ \Omega$.
:::find
Unknown R.
:::idea No current in the galvanometer means both sides divide the voltage alike. So the arms stand in the same ratio.
:::step $P/Q$
$0.1$
:::step $R = 4250\times0.1$
$425\ \Omega$
:::answer
425 Ω.
:::more **A pair of scales with unequal arms:** the short side carries ten times the weight of the long one.

**Wrong turns**
- 42 500 Ω: ratio turned round. Ask: P is the small ratio arm and stands beside R: so R is the smaller one too.
- P and S as neighbours: draw the square: R is joined to P, S to Q (or the way the book draws it): the products of **opposite** arms are equal: P·S = Q·R: 425 000 both ✓.

**How finely can one read?** S in steps of 1 Ω: R in steps of 0.1 Ω: that is why one takes the ratio 0.1.

**With a ratio of 1:** S = 425: only three digits. With 0.01: S = 42 500: a better resolution, but less sensitivity: the arms are too unequal.

**Error:** P, Q ±0.05%, S ±0.1%: R ±0.2%: 0.85 Ω.

**What does not matter:** battery voltage, galvanometer scale and resistance. What does: contact resistances (below 1 Ω: Kelvin double bridge) and thermal voltages: therefore measure with the battery reversed too and take the mean.
:::remember **R = S·P/Q.**
```

## Bridge sensitivity

How do you know the balance is good? Upset it a little and see how much G complains. Take four equal arms $R$ on a supply $E$. Each middle point is at $E/2$. Now let one arm grow from $R$ to $R + \Delta R$. That middle point moves from $E/2$ by about $\dfrac{E}{4}\cdot\dfrac{\Delta R}{R}$, and the other one does not move. The difference appears across G.

```formula
$$\Delta V \approx \frac E4\cdot\frac{\Delta R}{R}, \qquad \text{sensitivity} = \frac{\Delta V}{\Delta R} = \frac{E}{4R}\ \ (\text{four equal arms})$$
```

```example Sensitivity
:::given
All four arms 1 kΩ, supply 100 V; one arm becomes 1010 Ω.
:::find
Output and sensitivity.
:::idea One arm a little off tips the bridge a little. With four equal arms a quarter of the change arrives.
:::step $\Delta R/R = 10/1000$
$0.01$
:::step $\Delta V = \dfrac{100}{4}\times0.01$
$0.25$ V
:::step Per ohm: $0.25/10$
$25$ mV/Ω
:::answer
About 0.25 V; sensitivity 25 mV/Ω.
:::more **Four children on a cross-shaped seesaw:** one gets a bit heavier: the seesaw tips by a quarter of it.

**Wrong turns**
- 1 V: $E\,\dfrac{\Delta R}{R}$: the 4 forgotten.
- 50 mV/Ω: half.

**Exact value:** $100\left(\dfrac{1010}{2010} - \dfrac12\right) = 0.2488$ V: 0.5% less than 0.25: the bridge is slightly curved: error about $\dfrac12\dfrac{\Delta R}{R}$.

**More active arms:**

| arms that change | output |
|---|---|
| 1 (quarter bridge) | E/4 · x |
| 2 (half bridge) | E/2 · x |
| 4 (full bridge) | E · x |

In a load cell two gauges are stretched and two pressed: full bridge: four times the signal, exactly linear, and temperature cancels itself. GATE likes this comparison.

**Heat:** 50 V on 1 kΩ: 2.5 W: too much for real resistors: in practice 5 to 10 V.

**With a galvanometer:** Thevenin: 0.25 V behind 1 kΩ.
:::remember **ΔV = (E/4)·ΔR/R.**
```

The factor $\frac14$ is the best you can get. If the two arms of a chain are very different, the middle point moves less for the same change. So a bridge is most **sensitive when its arms are about equal**. This same circuit, with a strain gauge as one arm, will measure tiny changes in chapter 6.

## When the bridge is not balanced: the GATE problems
<!-- exam: gate -->

GATE likes to ask about a bridge that is **out of** balance, because that is how sensors work. There is only one method, and it always works: **two dividers, and subtract.**

```example Worked example 3: a strain gauge at its largest current (GATE 2013)
All four arms are 300 Ω. One of them is a strain gauge that may carry at most 20 mA. The bridge gets the largest voltage allowed, and the gauge then rises by 1 %. Find the output.
:::given $\given{R = 300\ \Omega}\ \text{(four arms)},\ \given{I_{\max} = 20\ \text{mA}},\ \given{\Delta R/R = 0.01}$
:::find $V_0$
:::idea First find the supply from the current limit. Each side of the bridge is just two resistors in series.
:::step Supply: the gauge and its partner in series.
$E = 0.02\times600 = 12$ V
:::step The side that does not change.
$12\times\tfrac12 = 6$ V
:::step The side with the gauge at 303 Ω.
$12\times303/603 = 6.02985$ V
:::step Subtract.
$29.85$ mV
:::answer $\ans{V_0 = 29.85\ \text{mV}}$
:::more **The gauge is a thin foil:** with too much current it heats itself and shows a stretch that does not exist. So the current limit comes first.

**Wrong turns**
- 0.02 × 300 = 6 V as the supply: it is the voltage of one arm.
- 0.02 × 1200.
- The current of the gauge taken as 20 mA **after** the change: tiny difference: ignore.

**How large is the stretch?** Gauge factor 2: $\dfrac{\Delta R}{R} = 2\varepsilon$: ε = 0.005 = 5000 microstrain: very much: steel works at below 1500. So real outputs are some millivolts: an amplifier with high common-mode rejection is needed: both points stand at 6 V, and only 30 mV of difference count.

**CMRR question from it:** 6 V common, 30 mV signal: for 1% error: $\dfrac{6}{0.0003} = 20\,000$: 86 dB.

**Temperature:** a second gauge that is not stretched, in the neighbouring arm: "dummy": both warm alike: the ratio stays.
:::remember **The quick formula $\frac E4\cdot\frac{\Delta R}{R}$ gives 30 mV.** Use it to check, and use the exact way when the options are close.
```

```example Worked example 4: sensitivity with unequal arms (GATE 2025)
10 V feeds a bridge. One side is $R = 50\ \Omega$ in series with $S = 5\ \text{k}\Omega$. The other side is fixed. How many mV does the output change for 1 Ω of change in $R$?
:::given $\given{E = 10\ \text{V}},\ \given{R = 50\ \Omega},\ \given{S = 5000\ \Omega}$
:::find $dV/dR$
:::idea Only one divider contains $R$. The other point stands still. So look only at this one.
:::step Voltage across $R$.
$V = \dfrac{ER}{R + S}$
:::step Slope.
$\dfrac{dV}{dR} = \dfrac{ES}{(R + S)^2}$
:::step Numbers.
$10\times5000/5050^2 = 1.96\times10^{-3}$
:::answer $\ans{1.96\ \text{mV}/\Omega}$
:::more **Two unequal partners:** when 1% of the voltage stands on R, its changes are hardly heard.

**Wrong turns**
- $\dfrac{E}{4R} = 50$ mV/Ω: only for equal arms.
- $\dfrac{E}{R + S} = 1.98$: as if the current stayed constant: near, but the option is there too.
- Wrong element: change in S: $\dfrac{ER}{(R + S)^2} = 0.0196$ mV/Ω.

**A quick feeling:** current 10/5050 = 1.98 mA: 1 Ω more: about 1.98 mV; a bit less, as the current falls ✓.

**Best S for given R and E:** differentiate: S = R: 50 mV/Ω. But then R carries 100 mA: 0.5 W: with a Pt-100 one accepts the dull bridge to keep the sensor cool: a real design choice: so the "bad" values of the question have a reason.

**Exact for +1 Ω:** $10\times\left(\dfrac{51}{5051} - \dfrac{50}{5050}\right) = 0.10097 - 0.09901 = 1.96$ mV ✓.
:::remember **Sensitivity $= \dfrac{ES}{(R + S)^2}$.** With $R = S$ it is $\dfrac{E}{4R}$, the largest possible. Here the arms are 1 to 100, so the bridge is dull.
```

```example Worked example 5: the best ratio (GATE 2015)
On one side of the bridge the arms are $pR$ and $R(1 + x)$, on the other $pR$ and $R$. For which $p$ is the output largest?
:::given $\given{pR,\ R(1 + x)}$ and $\given{pR,\ R}$
:::find $p$
:::idea Write the two dividers, subtract, and find where the result is largest.
:::step Subtract the two dividers.
$\dfrac{V_0}{E} = \dfrac{p}{p + 1} - \dfrac{p}{p + 1 + x} = \dfrac{px}{(p + 1)(p + 1 + x)}$
:::step Turn it over and look for the smallest value of
$\dfrac{(p + 1)(p + 1 + x)}{p} = p + (2 + x) + \dfrac{1 + x}{p}$
:::step A sum $p + \dfrac{k}{p}$ is smallest when both parts are equal.
$p^2 = 1 + x$
:::answer $\ans{p = \sqrt{1 + x}}$
:::more **Where the seesaw is most lively:** with equal arms.

**Wrong turns**
- p as large as possible: "more ratio, more output": the output falls again: 0.25x at p = 1, but only 0.083x at p = 10.
- $p = 1 + x$: root forgotten.

**Test:** x = 0.21: p = 1.1: $\dfrac{1.1\times0.21}{2.1\times2.31} = 0.04762$; p = 1: $\dfrac{0.21}{2\times2.21} = 0.04751$: nearly the same: the top is flat ✓.

**The trick "turn it over"** saves the fraction rule: for $\dfrac{p}{(p + a)(p + b)}$ the best is always $p = \sqrt{ab}$: here a = 1, b = 1 + x ✓. The same form appears in: best load of a source ($R_L = \sqrt{R_s\cdot R_s}$), best gear, maximum of $\dfrac{x}{(x + 1)(x + 4)}$ at 2. Learn it once.

**In practice** the ratio is chosen as 1 for small changes; larger ratios are used when linearity is more important than output: with p = 10 the bridge is ten times more linear.
:::remember **For small $x$, $p \approx 1$: equal arms are the most sensitive, as we said.**
```

## Low and high resistances

The Wheatstone bridge works well from about 1 Ω to 100 kΩ. Below and above that, two different enemies appear, and each one called for a new instrument.

### Too low: the wires are bigger than the thing you measure

Suppose the unknown is the winding of a big motor, 0.005 Ω. The copper leads and the screwed contacts may be 0.005 Ω themselves. The bridge would measure all of it together and be 100 % wrong.

**Lord Kelvin's answer** has two parts.

![Kelvin double bridge](fig:me2-kelvin)

First, give each low resistance **four terminals**: two outer ones bring the heavy current in, and two inner ones only sense the voltage. The drop in the current leads is now outside the measurement.

Second, one bad piece is left: the link $r$ that joins the unknown to the standard. Should we count its drop with $R$ or with $S$? Kelvin added a **second pair of ratio arms** $p$ and $q$ across it. They split the drop across $r$ in the same ratio as $P$ and $Q$, so each side gets its fair part and $r$ disappears from the answer.

```remember
**Kelvin double bridge**: for **low** resistance (below 1 Ω, even milliohms): windings, cables, ammeter shunts, contacts. The second pair of ratio arms removes the effect of **lead and contact resistance**. Still $R = S\,P/Q$.
```

### Why the second pair removes the link
<!-- exam: gate -->

You need not believe this, you can see it in four lines. A heavy current $I$ flows through $R$, then the link, then $S$. Let the voltage across the link be $e$. The second pair $p$, $q$ divides it: the part $\dfrac{p}{p + q}e$ lies on the side of $R$.

At balance, G sees the same voltage from both sides. The outer pair takes the share $\dfrac{P}{P + Q}$ of the whole drop:

$$\frac{P}{P + Q}(IR + e + IS) = IR + \frac{p}{p + q}e$$

Now make $\dfrac pq = \dfrac PQ$. Then the two terms with $e$ are equal, and they cancel. What is left is $\dfrac{P}{P+Q}(R + S) = R$, that is

$$\frac RS = \frac PQ$$

The link has gone, whatever its resistance is. So in a real bridge the two pairs are turned by **one common knob**, to keep $p/q = P/Q$ always true.

### Too high: the current creeps over the surface

Now measure the insulation of a cable, 500 MΩ. At 500 V the current through it is only 1 µA. But the surface of the insulation is a little dirty and damp, and another microampere creeps over the **surface**. In an ordinary ammeter-voltmeter test the meter adds both, so the insulation looks half as good as it is. This is why a high resistance cannot be measured in the simple way: the **leakage current cannot be neglected**.

![The guard ring](fig:me2-guard)

The cure is a **guard ring**: a metal ring round the measuring plate, connected so that the surface current goes home by its own path and never enters the meter.

```remember
| Resistance | Method | Its enemy |
|---|---|---|
| **Low** (below 1 Ω) | **Kelvin double bridge**, potentiometer | leads and contacts |
| **Medium** (1 Ω to 100 kΩ) | **Wheatstone bridge**; Carey-Foster bridge to compare two **nearly equal** resistances | |
| **High** (above 100 kΩ) | **Megger**, loss of charge, direct deflection with **guard ring** | surface leakage |
```

**Loss of charge** is a neat way to measure a very high resistance. Charge a capacitor $C$ to $V$, let it leak through the unknown for a time $t$, and see what voltage $v$ is left: $R = \dfrac{t}{C\ln(V/v)}$.

## The megger
<!-- gate: skip -->

An electrician must check insulation at a pole or in a cellar, with no laboratory and no mains. The **megger** was made for that: a high-voltage source and a megohm meter in one box.

![Inside a megger](fig:me2-megger)

**The source.** Insulation that looks fine at 1.5 V may fail at 500 V, so it must be tested at a high voltage. A small permanent-magnet **generator turned by hand** gives 500 V, 1000 V or more, dc.

**The problem.** Nobody turns a handle at a perfectly steady speed, so the voltage goes up and down. In an ordinary meter the reading would go up and down with it.

**The clever part.** Take away the spring and use **two coils** on one spindle, just like the power factor meter.

- The **control (pressure) coil** is joined straight across the generator. It always pushes the needle towards **∞**.
- The **deflecting (current) coil** is in series with the insulation. Its current is $V/R$. It pushes the needle towards **0**.

If the voltage rises by 10 %, both pushes rise by 10 %, and the balance point stays where it was. The needle shows the **ratio** of the two currents, which is the resistance. Check the two ends in your head. Terminals open: no current in the deflecting coil, so the needle goes to **∞**. Terminals shorted: a large current, so the needle goes to **0**. Handle not turning: no push at all, so the needle rests **anywhere**.

**The speed.** The handle is turned at about **160 r.p.m.** Inside there is a centrifugal clutch that **slips** above the right speed, so turning faster does not raise the voltage further. Then the reading is steady, which matters because a long cable takes a charging current whenever the voltage changes. APSC asked this speed in JM APGCL 2023, and 160 r.p.m. was one of its options.

```remember
**Megger**: measures **very high (insulation) resistance**. Hand-driven generator, **about 160 r.p.m.**, slipping clutch. Two crossed coils, **no spring**, reads the ratio $V/I$. It is a **deflection** instrument, **not a null method**. Open: ∞. Shorted: 0.
```

## How the exam asks it

- Balance: opposite arms multiply to the same value.
- Four equal arms: sensitivity $E/4R$. With 100 V and 1 kΩ: 25 mV/Ω.
- Low: Kelvin double. Medium: Wheatstone. High: megger. Nearly equal: Carey-Foster.
- High resistance by ammeter and voltmeter: fails because of leakage current.
- Megger: 160 r.p.m., not a null instrument.

**Typical GATE-style question:** Kelvin's double bridge is used to measure (A) high resistance (B) medium resistance (C) low resistance below 1 Ω (D) inductance. Answer: (C)
