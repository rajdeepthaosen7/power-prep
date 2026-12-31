## From series to parallel: the mirror image

In the last lesson $R$, $L$ and $C$ were in series. One **current** flowed through all three, and at resonance the inductor's **voltage** and the capacitor's **voltage** cancelled. The result was the smallest impedance and the largest current.

Now put the three side by side, in **parallel**. Everything turns round:
- one **voltage** now sits across all three branches,
- at resonance the inductor's **current** and the capacitor's **current** cancel,
- so the supply sees the **largest** impedance and draws the **smallest** current.

Picture two water tanks joined by a pipe at the bottom. Fill one a little higher and let go: the water rushes into the other tank, overshoots, rushes back, and keeps sloshing to and fro at its own rhythm. A pump connected to this pair hardly has to do anything; it only tops up what friction wastes. That is why a parallel $L$ and $C$ is called a **tank circuit**: it stores energy that sloshes between $L$ and $C$, while the supply only feeds the losses.

## Admittance: the right tool for parallel circuits

In a series circuit we added **impedances**, because the current is common and the voltages add. In a parallel circuit the **voltage** is common and the **currents** add. So it is easier to add the "ease of flow" of each branch than its opposition.

```definition
**Admittance** $Y = \dfrac{1}{Z}$, unit siemens (S). It tells how easily a branch lets current through: $I = V\,Y$. Admittances in **parallel add**, just as the flows in parallel pipes add.
- Resistor: $Y = \dfrac{1}{R} = G$, the **conductance**. For $R = 1\ \text{k}\Omega$, $G = 1$ mS.
- Capacitor: $Y = \dfrac{1}{-jX_C} = +j\omega C$ (its **susceptance** is $\omega C$).
- Inductor: $Y = \dfrac{1}{jX_L} = -j\dfrac{1}{\omega L}$ (using $\dfrac1j = -j$; its susceptance is $\dfrac{1}{\omega L}$).
```

Notice that the signs have swapped compared with impedance: the capacitor is now $+j$ and the inductor $-j$. Keep this in mind; it explains every "opposite" result in this lesson.

## The parallel RLC circuit

![A parallel RLC circuit fed with voltage V: branch currents I_R, I_L, I_C add up to the line current I; at resonance a large current swings round the L–C loop](fig:ec7-parallel-circuit)

Add the three admittances:

$$Y = \frac{1}{R} + j\omega C - j\frac{1}{\omega L} = G + j\left(\omega C - \frac{1}{\omega L}\right)$$

```formula
$$Y = G + j\left(\omega C - \frac{1}{\omega L}\right), \qquad |Y| = \sqrt{G^2 + \left(\omega C - \frac{1}{\omega L}\right)^2}, \qquad G = \frac1R$$
Line current $I = V\,Y$. Branch currents: $I_R = V/R$ (in phase with $V$), $I_C = V\omega C$ (90° ahead of $V$), $I_L = \dfrac{V}{\omega L}$ (90° behind $V$).
```

The capacitor's current is 90° ahead of the voltage, the inductor's current 90° behind. So in the line they **subtract**, just as $V_L$ and $V_C$ subtracted in the series circuit.

## The resonance condition

Resonance is again the point where the $j$-part vanishes, so the circuit behaves like a pure resistance:

$$\omega_0 C = \frac{1}{\omega_0 L}$$

Multiply both sides by $\omega_0 L$: $\omega_0^2LC = 1$, so

```formula
$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}} \qquad \text{(ideal parallel RLC: the same as series)}$$
```

The rhythm is set by $L$ and $C$ only, exactly as in series. (The practical tank, later, will change this slightly.)

## What happens at parallel resonance

Take the results one by one, and compare each with the series case.

**1. Admittance is minimum, so impedance is maximum.** At $\omega_0$ the bracket is zero and $Y = G$. Away from $\omega_0$, $|Y| = \sqrt{G^2 + B^2}$ is bigger than $G$. So $|Y|$ is smallest, and $|Z| = 1/|Y|$ is **largest**: $Z = R$.

**2. Line current is minimum** (with a voltage supply). $I = VY = V/R$, the smallest it can be. If instead the circuit is fed by a **current** source, the same fact shows up as the **voltage** across the tank being largest: $V = IR$.

**3. Line current is in phase with the voltage, pf = 1.** $Y = G$ has no angle.

**4. $I_L$ and $I_C$ are equal and opposite.** $I_C = V\omega_0C$ and $I_L = V/(\omega_0L)$ are equal in size at resonance and 180° apart. So they cancel **in the line**, but **not inside the loop**: a large current swings round and round between $L$ and $C$ (the red loop in the figure). This is the water sloshing between the two tanks.

**5. Below $\omega_0$ inductive, above $\omega_0$ capacitive** (the opposite of series!). Why? In parallel, the branch with the **smaller** reactance takes the **bigger** current and takes charge. Below $\omega_0$ the inductor's reactance $\omega L$ is small (it is nearly a short at low frequency), so the inductor's current wins and the line current lags: **inductive**. Above $\omega_0$ the capacitor's reactance is small, its current wins, the line current leads: **capacitive**.

![Phasor diagrams of the parallel circuit below, at and above resonance, with V as reference. At resonance I_L and I_C cancel and the line current equals I_R](fig:ec7-parallel-phasors)

![Parallel resonance curves: the impedance has a peak R at ω0, and the line current has a dip V/R at ω0](fig:ec7-parallel-curves)

```remember
At parallel resonance (with $R$, $L$, $C$ all in parallel):
- **Admittance minimum** → **impedance maximum** ($Z = R$).
- **Line current minimum** ($I = V/R$), in phase with $V$, **pf = 1**.
- $I_L = I_C$, 180° apart: a large current **circulates** between $L$ and $C$, while the line supplies only the loss current.
- **Below** $f_0$: inductive. **Above** $f_0$: capacitive (series is the other way round).
- A parallel resonant circuit is a **rejector circuit**: it rejects (offers the largest impedance to) its resonant frequency.
```

## Current magnification and Q

How big is the circulating current? Feed the tank with a current $I$. At resonance all of it goes through $R$ (the $L$ and $C$ currents cancel in the line), so $V = IR$. Then

$$I_C = V\,\omega_0C = IR\,\omega_0C = (\omega_0CR)\,I$$

The capacitor current is $\omega_0CR$ times the line current. Since $I_L = I_C$ at resonance, the inductor current is the same. This ratio is the $Q$ of the parallel circuit, and the effect is **current magnification**.

Two more forms follow. Since $\omega_0C = \dfrac{1}{\omega_0L}$, $Q = \dfrac{R}{\omega_0L}$. And since $\omega_0C = \dfrac{C}{\sqrt{LC}} = \sqrt{\dfrac CL}$, $Q = R\sqrt{\dfrac CL}$.

Check with the energy definition $Q = 2\pi\times\dfrac{\text{energy stored}}{\text{energy lost per cycle}}$. The stored energy at resonance is $\tfrac12CV_m^2$ ($V_m$ = peak voltage; it sloshes between $C$ and $L$ but the total stays constant, as in lesson 1). The power lost is $\dfrac{V_m^2}{2R}$ and a cycle lasts $\dfrac{2\pi}{\omega_0}$. So
$$Q = 2\pi\cdot\frac{\tfrac12CV_m^2}{\frac{V_m^2}{2R}\cdot\frac{2\pi}{\omega_0}} = \omega_0CR$$
which matches ✓.

```formula
**Parallel RLC:** $$Q = \omega_0CR = \frac{R}{\omega_0L} = R\sqrt{\frac CL}$$
**Current magnification:** $|I_L| = |I_C| = Q\,I$ at resonance.
```

Compare with series, $Q = \dfrac{1}{R}\sqrt{\dfrac LC}$. In series a **small** $R$ gives a high $Q$ (little friction in the path). In parallel a **large** $R$ gives a high $Q$, because a large parallel $R$ means a small leak beside the tank. An infinite parallel $R$ (no leak at all) gives infinite $Q$.

## Bandwidth of the parallel circuit

Feed the tank from a current source $I$. The power in $R$ is $V^2/R$, and $V = I/|Y|$. Power falls to half when $V$ falls to $1/\sqrt2$ of its peak, that is when $|Y| = \sqrt2\,G$:

$$G^2 + B^2 = 2G^2 \ \Rightarrow\ B = \pm G, \quad\text{i.e.}\quad \omega C - \frac{1}{\omega L} = \pm G$$

This has exactly the shape of the series equation $\omega L - \dfrac{1}{\omega C} = \pm R$, with $L$ and $C$ swapped and $R$ replaced by $G$. (This swapping is called **duality**.) So the series answer $\omega_2 - \omega_1 = R/L$ becomes $G/C$:

$$BW = \omega_2 - \omega_1 = \frac{G}{C} = \frac{1}{RC}$$

and $\dfrac{\omega_0}{BW} = \omega_0RC = Q$ again. The geometric-mean rule $\omega_0 = \sqrt{\omega_1\omega_2}$ also carries over unchanged.

```formula
**Parallel RLC:** $$BW = \frac{1}{RC}\ \text{rad/s}, \qquad Q = \frac{\omega_0}{BW} = \frac{f_0}{BW}, \qquad \omega_0 = \sqrt{\omega_1\omega_2}$$
$Q = f_0/BW$ holds for **every** resonant circuit, series or parallel.
```

```example A parallel RLC tank fed by a current source
:::given $\given{R = 1\ \text{k}\Omega,\ L = 10\ \text{mH},\ C = 1\ \mu\text{F}}$ in parallel, fed by $\given{I = 10\ \text{mA}}$ at resonance
:::find $\find{\omega_0}$, the tank voltage $\find{V}$, $\find{I_C}$, $\find{Q}$ and the bandwidth
:::idea Now L and C stand side by side and hand the same current to each other in a circle. The source has to feed only R.
:::step $LC = 10\times10^{-3}\times1\times10^{-6}$
$10^{-8}$
:::step $\omega_0 = 1/\sqrt{10^{-8}}$
$10^4$ rad/s ($f_0 = 10^4/6.283 = 1592$ Hz)
:::step At resonance all of $I$ goes through $R$: $V = IR = 0.01\times1000$
$10$ V
:::step $I_C = V\omega_0C = 10\times10^4\times10^{-6}$
$0.1$ A $= 100$ mA
:::step $I_L = V/(\omega_0L) = 10/(10^4\times0.01) = 10/100$
$0.1$ A, equal to $I_C$ ✓
:::step $Q = I_C/I = 100/10$
$10$
:::step Check: $Q = R/(\omega_0L) = 1000/100$
$10$ ✓
:::step $BW = 1/(RC) = 1/(1000\times10^{-6})$
$1000$ rad/s
:::answer $\ans{\omega_0 = 10^4\ \text{rad/s},\ V = 10\ \text{V},\ I_C = I_L = 100\ \text{mA},\ Q = 10,\ BW = 1000\ \text{rad/s}}$. A 10 mA supply keeps 100 mA swinging in the tank. Check: $\omega_0/BW = 10^4/1000 = 10 = Q$ ✓.
:::more **Two children throwing a ball to each other:** nobody else has to supply balls, only replace the lost ones.

**Wrong turns**
- V = 10 mA × (R ∥ X_L ∥ X_C): X_L ∥ X_C is infinite at resonance, not 50 Ω.
- Q = ω₀L/R = 0.1: the series formula. In parallel it is upside down.
- I = 10 + 100 + 100 = 210 mA.
- BW = R/L = 10⁵.

**Which Q formula?** Think: is a large R good here? In parallel yes, since it takes little current: R must stand on top. In series R must be small: below.

**Energy:** ½ · 10⁻⁶ · 14.14² = 0.1 mJ stored; loss per radian: 0.1 W/10⁴ = 0.01 mJ: Q = 10 ✓.

**Change one thing:** R = 2 kΩ: V = 20 V, Q = 20, band 500. R taken away: with a true current source the voltage would grow without end.

**Fed by a voltage source** instead: V fixed, and at resonance the line current is the **smallest**: 10 mA. "Rejector circuit".

**Where it is met:** induction heating: the tank carries 1000 A, the inverter only 50.
:::remember **Parallel: currents are magnified. Q = R√(C/L).**
```

```example Q from bandwidth (GATE 2022)
:::given A network resonant at $\given{f_0 = 150\ \text{kHz}}$ with bandwidth $\given{600\ \text{Hz}}$
:::find The quality factor $\find{Q}$
:::idea Q is just "how many bandwidths fit into f₀". Both in the same unit first.
:::step Same units: $150\ \text{kHz} = 150\,000$ Hz
$f_0 = 150\,000$ Hz
:::step $Q = f_0/BW = 150\,000/600$
$250$
:::answer $\ans{Q = 250}$. A very narrow band (0.4 % of $f_0$), so a very selective circuit. The trap is dividing 150 by 600 and getting 0.25.
:::more **How many slices fit into the cake?**

**Wrong turns**
- 0.25: 150/600.
- 0.004: turned round: that is 1/Q.
- 2π put in: both in Hz, so it cancels.

**The edges:** 149.7 and 150.3 kHz.

**What would it need?** Coil of 100 µH at 150 kHz: X = 94 Ω; series resistance 94/250 = 0.38 Ω: thick or stranded (Litz) wire.

**Is Q the same for series and parallel?** The definition f₀/BW holds for each resonant thing: circuit, antenna, bridge, quartz (Q = 100,000), pendulum clock. That is why the question does not say which network it is.

**How long does it ring?** About Q swings: 250 periods, 1.7 ms.

**Change one thing:** a second loss source with Q = 250: total 125 and band 1200 Hz.

**One mark, ten seconds:** just the units decide.
:::remember **kHz into Hz before dividing.**
```

## The ideal tank: pure L in parallel with pure C

Remove $R$ completely (no loss at all). Then the impedance of $L$ and $C$ in parallel is "product over sum":

$$Z = \frac{(j\omega L)\left(\dfrac{1}{j\omega C}\right)}{j\omega L + \dfrac{1}{j\omega C}}$$

Multiply the top and the bottom by $j\omega C$:
- top: $(j\omega L)\cdot1 = j\omega L$,
- bottom: $j\omega L\cdot j\omega C + 1 = j^2\omega^2LC + 1 = 1 - \omega^2LC$.

```formula
$$Z_{L\parallel C} = \frac{j\omega L}{1 - \omega^2LC}$$
At $\omega_0 = 1/\sqrt{LC}$ the bottom is zero, so $Z \to \infty$: the ideal tank is an **open circuit** at resonance and draws **zero** line current.
```

Follow this formula as $\omega$ rises (this is exactly what GATE 2015 asked):

1. **$\omega$ near 0:** the bottom is about 1, so $Z \approx j\omega L$: small, positive, **inductive** (the inductor is nearly a short at low frequency).
2. **$\omega$ just below $\omega_0$:** the bottom is a small positive number, so $Z$ is a huge **positive** $j$ value: $Z \to +j\infty$.
3. **$\omega$ just above $\omega_0$:** the bottom is a small **negative** number, so $Z \to -j\infty$: huge and **capacitive**.
4. **$\omega$ very large:** $\omega^2LC$ is much bigger than 1, so $Z \approx \dfrac{j\omega L}{-\omega^2LC} = \dfrac{-j}{\omega C}$, which goes towards 0 from the negative side (the capacitor shorts the tank).

The series $L$–$C$ is the exact opposite: $Z = j\left(\omega L - \dfrac{1}{\omega C}\right)$ starts at $-j\infty$ (capacitive), passes through **zero** at $\omega_0$ and rises as an inductor.

![Reactance against ω. Series L and C: rises from −∞, zero at ω0, then inductive. Parallel L and C: inductive rising to +∞ at ω0, then capacitive coming up from −∞ towards 0](fig:ec7-lc-reactance)

```example Ideal tank below and above resonance
:::given $\given{L = 1\ \text{mH},\ C = 1\ \mu\text{F}}$ in parallel (no resistance)
:::find $\find{\omega_0}$ and $Z$ at $\omega = 10^4$ and $10^5$ rad/s
:::idea Below resonance the coil is the easier way and rules; above, the capacitor. At resonance itself nothing gets through.
:::step $LC = 10^{-3}\times10^{-6}$
$10^{-9}$, so $\omega_0 = 1/\sqrt{10^{-9}} = 31\,623$ rad/s
:::step At $\omega = 10^4$: $\omega^2LC = 10^8\times10^{-9}$
$0.1$
:::step $\omega L = 10^4\times10^{-3}$
$10\ \Omega$
:::step $Z = \dfrac{j10}{1 - 0.1} = \dfrac{j10}{0.9}$
$+j11.1\ \Omega$ (inductive)
:::step At $\omega = 10^5$: $\omega^2LC = 10^{10}\times10^{-9}$
$10$
:::step $\omega L = 10^5\times10^{-3}$
$100\ \Omega$
:::step $Z = \dfrac{j100}{1 - 10} = \dfrac{j100}{-9}$
$-j11.1\ \Omega$ (capacitive)
:::answer $\ans{\omega_0 \approx 31\,600\ \text{rad/s};\ Z = +j11.1\ \Omega \text{ below},\ -j11.1\ \Omega \text{ above}}$. Below $\omega_0$ inductive, above capacitive, just as the curve shows ✓. (The two sizes match because $10^4$ and $10^5$ are the same factor, about 3.16, either side of $\omega_0$.)
:::more **Two doors side by side:** the crowd goes through the easier one, and the circuit gets its character.

**Wrong turns**
- Series thinking: Z = j10 − j100 = −j90.
- The sign of 1 − ω²LC ignored: +j11.1 both times.
- At ω₀ Z = 0: no: infinite.

**Second way, at 10⁴:** X_L = 10, X_C = 100. Coil current 10 times the capacitor's; the difference is 9 parts of 10: Z a little **larger** than 10: 11.1 ✓. Surprise: the second door makes it harder, since its current runs backwards and is taken off.

**At very low and high frequency:** coil = short, capacitor = short: Z goes to 0 at both ends and to infinity in the middle.

**Table to remember**

| | below ω₀ | above ω₀ |
|---|---|---|
| series | capacitive | inductive |
| parallel | inductive | capacitive |

**Where it is met:** power systems: capacitor bank and transformer form such a tank. If ω₀ lies on the 5th or 7th harmonic, a small harmonic current makes a large voltage.
:::remember **Parallel: below inductive, above capacitive. The reverse of series.**
```

## The practical tank: a real coil in parallel with C

A real coil always has some winding resistance $R$, and that $R$ sits **in series with $L$ inside the coil branch**, not across the tank. A good capacitor has almost no loss. So the practical tank is: ($R$ in series with $L$) in parallel with $C$.

![Practical tank: a coil (R in series with L) in parallel with C, and its phasor diagram at resonance: the upward part of the coil current is cancelled by I_C, leaving a small line current in phase with V](fig:ec7-practical-tank)

**The picture first.** The coil current lags $V$ by an angle $\phi$ less than 90° (the coil is part resistance, part inductance; $\tan\phi = \omega L/R$). Split it into a part along $V$, $I_{coil}\cos\phi$, and a part 90° behind $V$, $I_{coil}\sin\phi$. The capacitor current $I_C$ is 90° **ahead** of $V$. Resonance (unity power factor) needs $I_C$ to cancel exactly the lagging part:
$$I_C = I_{coil}\sin\phi$$
What is left in the line is $I = I_{coil}\cos\phi$, small and in phase with $V$.

**Now the algebra.** The coil branch has $Z = R + j\omega L$. Its admittance, multiplying top and bottom by the conjugate $R - j\omega L$:
$$\frac{1}{R + j\omega L} = \frac{R - j\omega L}{R^2 + \omega^2L^2}$$
Add the capacitor's $j\omega C$:
$$Y = \frac{R}{R^2 + \omega^2L^2} + j\left(\omega C - \frac{\omega L}{R^2 + \omega^2L^2}\right)$$

**Resonant frequency.** Set the $j$-part to zero at $\omega_0$:
$$\omega_0C = \frac{\omega_0L}{R^2 + \omega_0^2L^2}$$
Cancel $\omega_0$ and cross-multiply: $R^2 + \omega_0^2L^2 = \dfrac{L}{C}$. Then $\omega_0^2L^2 = \dfrac{L}{C} - R^2$; divide by $L^2$:

$$\omega_0^2 = \frac{1}{LC} - \frac{R^2}{L^2}$$

**Dynamic impedance.** At $\omega_0$ only the real part of $Y$ is left: $Y = \dfrac{R}{R^2 + \omega_0^2L^2}$. But we just found $R^2 + \omega_0^2L^2 = \dfrac LC$. So $Y = \dfrac{R}{L/C} = \dfrac{CR}{L}$, and the impedance is its inverse.

```definition
**Dynamic impedance** $Z_D$: the impedance of a practical tank at resonance. It is purely resistive (although the tank is made of a coil and a capacitor) and very large for a good coil. Unit: ohm. Check: H/(F·Ω) works out to Ω.
```

```formula
**Practical tank** (coil $R$–$L$ in parallel with $C$):
$$\omega_0 = \sqrt{\frac{1}{LC} - \frac{R^2}{L^2}} = \frac{1}{\sqrt{LC}}\sqrt{1 - \frac{R^2C}{L}}$$
$$Z_D = \frac{L}{CR}$$
For a good coil ($R$ small) the $R^2/L^2$ term is negligible: $\omega_0 \approx \dfrac{1}{\sqrt{LC}}$ and $Z_D \approx Q^2R = Q\,\omega_0L$, where $Q = \dfrac{\omega_0L}{R}$ is the coil's quality factor.
Current magnification: $\dfrac{I_C}{I} = Q$ (the coil's $Q$).
```

Three things to read from these results:
- **$R$ lowers the resonant frequency** (a little for a good coil, a lot for a poor one).
- **If $R^2 > L/C$, there is no resonance at all**: $\omega_0^2$ would be negative. The coil is then so lossy that the capacitor can never cancel its lagging current.
- **$Z_D = L/(CR)$ grows as $R$ falls.** Less loss, higher impedance, smaller line current. A lossless coil gives $Z_D = \infty$, the ideal tank again.

Where do $Z_D \approx Q^2R$ and the current magnification come from? When $R$ is small, $\omega_0^2L^2 \approx L/C$, so $Z_D = \dfrac{L/C}{R} \approx \dfrac{\omega_0^2L^2}{R} = \left(\dfrac{\omega_0L}{R}\right)^2R = Q^2R$. And $\dfrac{I_C}{I} = \dfrac{V\omega_0C}{V/Z_D} = \omega_0C\cdot\dfrac{L}{CR} = \dfrac{\omega_0L}{R} = Q$ (this one is exact).

```example Dynamic impedance of a radio tank
:::given A coil $\given{L = 0.25\ \text{mH}}$ with $\given{R = 10\ \Omega}$, in parallel with $\given{C = 100\ \text{pF}}$
:::find $\find{f_0}$ and $\find{Z_D}$
:::idea The better the coil, the higher the wall the tank puts up at its frequency. That is how a radio picks one station.
:::step $LC = 0.25\times10^{-3}\times100\times10^{-12}$
$2.5\times10^{-14}$
:::step $\dfrac{1}{LC} = 1/(2.5\times10^{-14})$
$4\times10^{13}$
:::step $L^2 = (0.25\times10^{-3})^2$
$6.25\times10^{-8}$
:::step $\dfrac{R^2}{L^2} = \dfrac{100}{6.25\times10^{-8}}$
$1.6\times10^{9}$ (about 25 000 times smaller than $4\times10^{13}$, so negligible)
:::step $\omega_0 \approx \sqrt{4\times10^{13}}$
$6.32\times10^6$ rad/s
:::step $f_0 = 6.32\times10^6/6.283$
$1.007\times10^6$ Hz
:::step $Z_D = \dfrac{L}{CR} = \dfrac{0.25\times10^{-3}}{100\times10^{-12}\times10}$
$\dfrac{0.25\times10^{-3}}{10^{-9}} = 2.5\times10^5\ \Omega$
:::step Check by $Q^2R$: $Q = \omega_0L/R = 6.32\times10^6\times0.25\times10^{-3}/10$
$Q = 1581/10 = 158$, and $158^2\times10 \approx 250\,000\ \Omega$ ✓
:::answer $\ans{f_0 \approx 1\ \text{MHz},\ Z_D = 250\ \text{k}\Omega}$. A coil of only 10 Ω resistance makes a tank that looks like a quarter of a megohm to the supply at 1 MHz.
:::more **A poor little 10 Ω that plays a quarter of a megohm.**

**Wrong turns**
- Z_D = R = 10 Ω: at resonance only R stays: true in series.
- C = 100 pF typed as 10⁻¹¹.
- Z = √(L/C) = 1581 Ω: that is the reactance of each branch.

**Ladder of three numbers:** R = 10, X = 1581, Z_D = 250,000: each is Q = 158 times the one before ✓. That is the best way to hold it: X = QR, Z_D = QX.

**Band:** f₀/Q = 6.4 kHz: just right for one medium wave station (about 9 to 10 kHz apart).

**Change one thing:** C to 400 pF: f₀ halves to 0.5 MHz, Z_D falls to 62.5 kΩ. The usual tuning capacitor sweeps just this range: 500 to 1500 kHz.

**Loaded** by the next stage with 250 kΩ: Z = 125 kΩ, Q = 79, band 12.7 kHz: selectivity lost. Therefore input stages have a high resistance.

**When may R²/L² be left out?** Q > 10: error below 0.5%.
:::remember **Z_D = L/CR.**
```

```example A lossy coil shifts the resonance
:::given Coil $\given{L = 10\ \text{mH},\ R = 50\ \Omega}$, in parallel with $\given{C = 1\ \mu\text{F}}$, supply $\given{V = 10\ \text{V}}$ at resonance
:::find $\find{\omega_0}$, $\find{Z_D}$, the line current and $I_C$
:::idea With a poor coil the coil's current lags less than 90°, so the balance is found at a lower frequency.
:::step $\dfrac{1}{LC} = \dfrac{1}{10^{-2}\times10^{-6}}$
$10^8$
:::step $\dfrac{R^2}{L^2} = \dfrac{2500}{10^{-4}}$
$2.5\times10^7$ (no longer negligible)
:::step $\omega_0^2 = 10^8 - 2.5\times10^7$
$7.5\times10^7$
:::step $\omega_0 = \sqrt{7.5\times10^7}$
$8660$ rad/s (the ideal tank would give $10\,000$)
:::step $Z_D = \dfrac{L}{CR} = \dfrac{0.01}{10^{-6}\times50}$
$\dfrac{0.01}{5\times10^{-5}} = 200\ \Omega$
:::step Line current $I = V/Z_D = 10/200$
$0.05$ A
:::step $I_C = V\omega_0C = 10\times8660\times10^{-6}$
$0.0866$ A
:::step Magnification $I_C/I = 0.0866/0.05$
$1.73$, and the coil's $Q = \omega_0L/R = 86.6/50 = 1.73$ ✓
:::answer $\ans{\omega_0 = 8660\ \text{rad/s},\ Z_D = 200\ \Omega,\ I = 50\ \text{mA},\ I_C = 86.6\ \text{mA}}$. The resistance pulled $\omega_0$ down by 13 %. Check that resonance is possible: $\sqrt{L/C} = \sqrt{0.01/10^{-6}} = 100\ \Omega$, and $R = 50\ \Omega$ is below it ✓.
:::more **A lame swing:** it moves slower, and it magnifies little.

**Wrong turns**
- ω₀ = 10⁴: only for good coils.
- Z_D = L/CR with ω₀ = 10⁴ put somewhere: Z_D has no ω in it, always exact.
- I_L = I_C: not here: coil current = 10/|50 + j86.6| = 0.1 A.

**Triangle of currents:** coil 100 mA at −60°: across part 100 · sin 60° = 86.6 = I_C ✓, in-phase part 50 mA = line ✓. "Resonance" in parallel means just this: the across parts cancel.

**Limit:** R > √(L/C) = 100 Ω: root negative: no resonance at any frequency; the circuit is always capacitive in its upper part. A likely question: "for which R is resonance impossible?"

**Special case:** resistances in **both** branches equal to √(L/C): Z = √(L/C) at every frequency: resonant always. A famous MCQ.

**Is this also the frequency of the largest Z?** Not exactly: for low Q the maximum lies a little higher; exam: unity pf is the definition.

**Series twin** with the same parts: ω₀ = 10⁴ exactly, Q = 2.
:::remember **ω₀² = 1/LC − R²/L².**
```

```watchout
- In a **practical** tank, $\omega_0 = 1/\sqrt{LC}$ is only an approximation; the exact value has $-R^2/L^2$ under the root. Use the exact form when $R$ is not small.
- "Resonance" here means **unity power factor**. For a very lossy coil, the frequency of the very largest $|Z|$ is slightly different from this, but exams always take $Z_D = L/(CR)$ at the unity-pf frequency.
- In parallel, a **bigger** $R$ across the tank means a **higher** $Q$; a bigger $R$ in series with the coil means a **lower** $Q$. Look at where the resistance sits.
```

## Series versus parallel resonance

| | Series RLC | Parallel (tank) |
|---|---|---|
| Resonant frequency | $1/\sqrt{LC}$ | $1/\sqrt{LC}$ (ideal); $\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$ (coil with $R$) |
| Impedance at $f_0$ | **minimum** ($R$) | **maximum** ($R$, or $L/CR$ for a practical tank) |
| Current at $f_0$ | **maximum** ($V/R$) | **minimum** (line current) |
| Power factor at $f_0$ | 1 | 1 |
| What cancels | $V_L$ and $V_C$ | $I_L$ and $I_C$ |
| Magnification | voltage: $V_L = V_C = QV$ | current: $I_L = I_C = QI$ |
| $Q$ | $\frac{\omega_0L}{R} = \frac1R\sqrt{\frac LC}$ | $\omega_0CR = R\sqrt{\frac CL}$ (parallel $R$); $\frac{\omega_0L}{R}$ (coil) |
| Bandwidth | $R/L$ rad/s | $1/(RC)$ rad/s |
| Below $f_0$ | capacitive | inductive |
| Above $f_0$ | inductive | capacitive |
| Pure L and C only | $Z = 0$ (short) | $Z = \infty$ (open) |
| Called | acceptor circuit | rejector circuit |

## How the exam asks it

```remember
- Parallel RLC: $Y = G + j(\omega C - 1/\omega L)$; $\omega_0 = 1/\sqrt{LC}$; $Y$ minimum, $Z$ maximum $= R$; line current minimum; pf = 1.
- $I_L = I_C = QI$ (current magnification); $Q = \omega_0CR = R/(\omega_0L)$; $BW = 1/(RC)$; $Q = f_0/BW$.
- Ideal $L \parallel C$: $Z = \dfrac{j\omega L}{1 - \omega^2LC}$; inductive rising to $+\infty$ below $\omega_0$, capacitive from $-\infty$ towards 0 above it; $Z = \infty$ and line current 0 at $\omega_0$.
- Practical tank: $\omega_0 = \sqrt{\dfrac{1}{LC} - \dfrac{R^2}{L^2}}$; dynamic impedance $Z_D = \dfrac{L}{CR} \approx Q^2R$; no resonance if $R > \sqrt{L/C}$.
- Series = acceptor ($Z$ min); parallel = rejector ($Z$ max).
```

```watchout
- Do not carry series habits into parallel: in parallel, **below** resonance is **inductive**.
- The series $L$–$C$ curve (capacitive, then zero at $\omega_0$, then inductive) is the classic wrong option for a parallel $L$–$C$ question, and the other way round.
- $Q = f_0/BW$ needs $f_0$ and $BW$ in the **same unit**.
```

**Typical GATE-style question:** At resonance, a parallel LC tank circuit offers (A) zero impedance (B) maximum impedance (C) impedance equal to R (D) capacitive impedance. Answer: **(B)**. The $L$ and $C$ currents cancel in the line, so the supply draws the least current and sees the largest impedance (infinite for a lossless tank).
