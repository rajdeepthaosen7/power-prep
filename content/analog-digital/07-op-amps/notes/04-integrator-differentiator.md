## The idea: a bucket under a tap

Open a tap and hold a bucket under it. The water level tells you how much has flowed **in total**. The bucket integrates. In electronics the bucket is a capacitor: its voltage is the sum of all current that came in.

But a plain RC circuit is a bad integrator: the fuller the capacitor, the less current flows in. The op-amp cures it. The capacitor's near end is held at 0 V, so the input always sees the same, and the current never slackens.

## Replacing resistors by impedances

Nothing in the seesaw argument needed resistors. The same current goes through both elements. So for any two impedances:

```formula
$$\frac{V_o(s)}{V_i(s)} = -\frac{Z_f(s)}{Z_1(s)}, \qquad Z_C = \frac1{sC}$$
```

## The integrator

$R$ at the input, $C$ in the feedback.

- Current into the node: $v_i/R$.
- It all flows into the capacitor: its voltage grows by $\dfrac1C\int i\,dt$.
- One end is at 0 V, so the output is minus this voltage.

```formula
$$v_o = -\frac1{RC}\int v_i\,dt$$
$$H = -\frac1{sRC}$$
$$|H| = \frac1{\omega RC}$$
```

![An integrator turns a square wave into a triangle wave](fig:ad7-integ)

```remember
- Constant input: ramp. Square: triangle. Sine: cosine.
- High frequency: the bucket has no time to fill, so the output is small: −20 dB per decade.
- dc: it fills without end, and the output runs to the rail. Real integrators have a large resistor across $C$.
```

```example Worked example 1: slope of the ramp
$R = 10$ kΩ, $C = 0.1$ µF, the input is a square wave of ±1 V at 500 Hz. Find the peak-to-peak output.
:::given $\given{RC = 1\ \text{ms}},\ \given{\pm1\ \text{V}},\ \given{T/2 = 1\ \text{ms}}$
:::find $V_{pp}$
:::idea Slope times half a period.
:::step Slope.
$1/0.001 = 1000$ V/s
:::step Times 1 ms.
$1$ V
:::answer $\ans{V_{pp} = 1\ \text{V, a triangle}}$
:::more **A tap that is turned from filling to draining each millisecond:** the level draws a zig-zag.

**Wrong turns**
- 2 V: ±1 as 2 V.
- Peak 1 V: it is ±0.5 ✓.
- T instead of T/2.

**Finish:** 1000 V/s · 1 ms = 1 V ✓.

**Sign:** input + → output falls ✓: triangle upside down.

**Twice the frequency:** half: 0.5 V ✓: integrator as a low-pass: 1/f.

**Input with a mean of 0.1 V:** drifts by −100 V/s: rail: R_F needed ✓.

**Fundamental only:** 4/π · 1/(ωRC) = 0.405 V peak; triangle's fundamental 8/π² · 0.5 = 0.405 ✓ same.

**Function generator:** Schmitt trigger + integrator: square and triangle ✓: frequency by R.

**Charge view:** 0.1 mA · 1 ms = 0.1 µC on 0.1 µF: 1 V ✓.
:::remember **ΔV = V·t/RC.**
```

```example Worked example 2: a real op-amp as integrator (GATE 2015)
$R = 1$ kΩ, $C = 1$ µF, op-amp gain $A = 1000$ (otherwise ideal). A step of 1 mV is applied. Find the time constant of the output.
:::given $\given{RC = 1\ \text{ms}},\ \given{A = 1000}$
:::find $\tau$
:::idea The capacitor lies between − and output. If − moves by $v$, the output moves by $-1000v$. So the capacitor's voltage changes by $1001v$.
:::step Seen from the input it is 1001 times larger.
$C_{eff} = 1001\ \mu\text{F}$
:::step Time constant.
$R\,C_{eff}$
:::answer $\ans{\tau = 1001\ \text{ms}}$
:::more **A lazy giant:** the capacitor looks a thousand times larger from the input side.

**Wrong turns**
- 1 ms: plain RC.
- 1000 ms: nearly: C(1 + A) ✓: options 1000 and 1001 may both stand there.
- "Integrator has no time constant": ideal: infinite.

**Final value:** −1000 · 1 mV = −1 V ✓.

**For t ≪ 1 s:** slope −1 V/s = −1 mV/1 ms ✓: like an ideal integrator: good for the first 5 to 10% of τ.

**In the Bode plot:** flat gain 1000 to 0.16 Hz, then −20 dB/dec: crosses 1 at 159 Hz ✓.

**Miller effect:** in transistors the enemy, here the friend ✓: also the inner compensation of every op-amp: 30 pF acts like 1 nF and more.

**With R_F parallel:** τ = R_F C.

**Transfer:** −1000/(1 + 1.001s).
:::remember **A gain that is not infinite gives an RC circuit with a giant capacitor (Miller).**
```

## The differentiator

$C$ at the input, $R$ in the feedback. Now the current is $C\,\dfrac{dv_i}{dt}$: a capacitor carries current only while its voltage **changes**. This current goes through $R$.

```formula
$$v_o = -RC\frac{dv_i}{dt}$$
$$H = -sRC$$
$$|H| = \omega RC$$
```

```remember
- Ramp: constant. Triangle: square. Square: sharp spikes at each edge.
- The gain **grows** with frequency: +20 dB per decade. So it amplifies hiss and crackle most of all. A small resistor in series with $C$ sets a limit.
```

```example Worked example 3: ramp in, flat out
$R = 10$ kΩ, $C = 0.1$ µF. The input rises by 2 V in each ms. Find the output.
:::given $\given{RC = 10^{-3}\ \text{s}},\ \given{2000\ \text{V/s}}$
:::find $v_o$
:::idea Slope times RC, with a minus.
:::step Multiply.
$-10^{-3}\times2000$
:::answer $\ans{v_o = -2\ \text{V}}$
:::more **A speedometer:** shows how fast, not how far.

**Wrong turns**
- −2t.
- +2.
- 2 V/ms read as 2 V/s.

**Finish:** −RC · slope = −2 V ✓.

**Triangle in → square out** ✓: the reverse of the integrator: pair for MCQ.

**Falling back with 4 V/ms:** +4 V.

**Sine in:** −ωRC cos: gain grows with f: noise ✓: 1 mV at 1 MHz: gain 6283: 6 V!: so a real one has R₁ in series with C: gain limited: high-pass ✓.

**Square wave in:** needles at the edges, up to the rail.

**Stability:** the C turns the phase inside the loop: rings ✓: second reason for R₁.

**In PID** the D part is exactly this with the small R₁.

**Unit:** s · V/s = V ✓.
:::remember **As long as it rises, the output stands still.**
```

```example Worked example 4: two capacitors (GATE 2022)
$C_f$ lies in the feedback, $C_c$ from the output to ground. A current source draws $I_{in}$ out of the − input. Find $I_{out}/I_{in}$, with $I_{out}$ the current in $C_c$.
:::given $\given{C_f},\ \given{C_c}$, − at virtual ground
:::find current gain
:::idea Both capacitors have the same voltage across them, $v_o$ to 0 V.
:::step Currents are proportional to the capacitances.
$I = C\,\dfrac{dv_o}{dt}$
:::answer $\ans{I_{out}/I_{in} = C_c/C_f}$
:::more **Two buckets under the same rain:** the larger one collects more.

**Wrong turns**
- C_f/C_c.
- 1: series thinking ✓: same current: no: the op-amp gives the rest.
- 1 + C_c/C_f: the op-amp's whole current ✓.

**Why same voltage?** One end of C_f is virtual ground: 0 V; the other v_o; C_c: v_o and 0 ✓.

**It is a current amplifier** ✓: with resistors: R_f/R_c.

**Numbers:** 1 nF and 100 nF: 100 times.

**Direction:** current drawn out of − : flows from the output through C_f: v_o rises: C_c is charged positive ✓: sign +.

**dc current:** ramp to the rail: only for ac or short times.

**Switched capacitor filters** in chips are made by such ratios: exact to 0.1% ✓: although each capacitor alone is off by 20%.
:::remember **Same voltage, larger capacitor, more current.**
```

## The all-pass filter (phase shifter)

$V_{in}$ goes through $R_1$ to −, with an equal $R_1$ in the feedback. $V_{in}$ also goes through $R$ to +, with $C$ from + to ground.

**First by looking at the ends.** Low frequency: $C$ is a gap, + is at $V_{in}$, − too, no current in $R_1$: output $= V_{in}$. High frequency: $C$ is a wire, + at ground: an inverter, output $= -V_{in}$. So the size is the same at both ends, but the phase has gone from 0 to 180°.

**Now exactly.** $V_+ = \dfrac{V_{in}}{1 + sRC}$. From the equal resistors, − is the middle between $V_{in}$ and $V_o$: $V_o = 2V_+ - V_{in}$.

```formula
$$H = \frac{1 - sRC}{1 + sRC}$$
$$|H| = 1$$
$$\text{phase} = -2\tan^{-1}(\omega RC)$$
```

Top and bottom are mirror images: the same length, opposite angles. So the length cancels and the angle doubles. At $\omega = 1/RC$ the phase is $-90°$. The greatest shift is 180° (GATE 2003).

## The reason behind each result

```remember
- **Integrator:** the virtual ground keeps the filling current independent of the level.
- **Triangle from square:** constant current, constant slope.
- **Differentiator is noisy:** noise changes fast.
- **All-pass:** numerator and denominator are mirror images.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Output wave of an integrator or differentiator.
- Which one has the capacitor in the feedback.
```

### What GATE asks

```remember
- Integrator with dc or with finite gain.
- Largest phase shift of an all-pass.
```

**Typical GATE-style question:** A square wave is applied to an op-amp integrator. The output is (A) a square wave (B) a triangular wave (C) a sine wave (D) spikes. Answer: (B)
