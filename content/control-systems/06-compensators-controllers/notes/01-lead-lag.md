## The story: one knob, two wishes

Think of an old room heater with only one knob. Turn it up and the room warms quickly, but it overshoots and gets too hot. Turn it down and it never overshoots, but it is slow and may never quite reach the temperature you want. One knob cannot give you "fast and accurate" **and** "calm" at the same time.

A feedback loop with only a gain $K$ has the same problem. Let us see it with real numbers.

Take a position control system: a motor turning a dish antenna. Its plant (the thing being controlled) is
$$G(s) = \frac{K}{s(s+2)}$$
with unity feedback. $K$ is the amplifier gain, the only knob we have. We want two things:

1. **Accuracy.** The antenna must follow a slowly turning target (a ramp input) with a small error. The steady-state error for a unit ramp is $1/K_v$, where $K_v$ is the **velocity error constant**, $K_v = \lim_{s\to0} sG(s)$ (unit: per second). We want the error at most 0.05, so $K_v \ge 20$.
2. **Calm response.** The step response should not overshoot much. We want the damping ratio $\zeta$ (zeta, no unit; 0 means endless swinging, 1 means no overshoot) near 0.5, which gives about 16% overshoot.

Now work out what $K$ does to each wish.

- **Accuracy:** $K_v = \lim_{s\to0} s\cdot\dfrac{K}{s(s+2)} = \dfrac{K}{2}$. For $K_v = 20$ we need $K = 40$.
- **Calmness:** the closed-loop characteristic equation is $s(s+2) + K = 0$, that is $s^2 + 2s + K = 0$. Compare with the standard form $s^2 + 2\zeta\omega_n s + \omega_n^2$ ($\omega_n$ = natural frequency, rad/s). So $\omega_n = \sqrt K$ and $2\zeta\omega_n = 2$, which gives $\zeta = 1/\sqrt K$. For $\zeta = 0.5$ we need $K = 4$.

The two wishes want two different settings of the same knob: 40 and 4.

```example One knob, two specifications
:::given
$G(s) = \dfrac{K}{s(s+2)}$, unity feedback. $K_v = K/2$ and $\zeta = 1/\sqrt K$.
:::find
$\zeta$, overshoot and ramp error for $K = 4$ and for $K = 40$.
:::idea One knob cannot serve two wishes: exact and calm.
:::step $K = 4$: $\zeta = 1/\sqrt4$
$\zeta = 0.5$, overshoot about 16%
:::step $K = 4$: $K_v = 4/2$
$K_v = 2$, ramp error $= 1/2 = 0.5$ (ten times too big)
:::step $K = 40$: $K_v = 40/2$
$K_v = 20$, ramp error $= 1/20 = 0.05$ (good)
:::step $K = 40$: $\zeta = 1/\sqrt{40} = 1/6.32$
$\zeta = 0.16$, overshoot about 60% (very poor)
:::answer
**No single $K$ meets both wishes.** Sense check: on the root locus of this plant the branches run straight up and down the line $\sigma = -1$, so raising $K$ only makes the poles more oscillatory.
:::more **A single tap for hot and strong:** turn it up, and it gets both.

**Wrong turns**
- "K = 20 as a compromise": ζ = 0.22, error 0.1: neither.
- K_v = K: the 2 forgotten.
- Overshoot read as better with large K.

**Where does ζ = 1/√K come from?** s² + 2s + K: ω_n = √K, 2ζω_n = 2 ✓.

**What stays the same for all K > 1?** Real part −1: settling time 4 s ✓: gain changes only the swinging, not the calming.

**Table**

| K | ζ | overshoot | ramp error |
|---|---|---|---|
| 4 | 0.5 | 16% | 0.5 |
| 10 | 0.32 | 35% | 0.2 |
| 40 | 0.16 | 60% | 0.05 |

✓.

**Two ways out:** change the poles (lead) or change only the low-frequency gain (lag): the next examples do both for this same antenna. Remember this table: it is the reason for the whole chapter.
:::remember **So a compensator is needed.**
```

![Left: turning K only slides the closed-loop poles up the line σ = −1. Right: K = 4 is calm but inaccurate, K = 40 is accurate but swings 60%](fig:ct6-one-knob)

The way out is to add a small extra block that changes the **shape** of the loop, not just its size.

```definition
A **compensator** $G_c(s)$ is a small network or controller placed in the loop (usually in series with the plant) to reshape its frequency response, so that the transient specifications (overshoot, speed) and the steady-state specification (error) can be met **together**, when adjusting the gain alone cannot.
```

There are two ways to fix our story, and they are the two compensators of this lesson:
- **Lead:** keep $K = 40$ for accuracy, and add **extra phase** near the crossover frequency to restore the damping.
- **Lag:** keep the calm amount of gain near crossover, and add **extra gain only at very low frequencies**, where accuracy is decided.

## One zero and one pole: where does lead or lag come from?

Both compensators are made of **one zero and one pole** on the negative real axis:
$$G_c(s) = \frac{s+z}{s+p}$$
Here $-z$ is the zero and $-p$ is the pole ($z$, $p$ positive numbers, unit rad/s).

Put $s = j\omega$ to see the phase at frequency $\omega$. A factor $(j\omega + z)$ has phase $\tan^{-1}(\omega/z)$, and a factor in the denominator subtracts its phase. So
$$\angle G_c(j\omega) = \tan^{-1}\frac{\omega}{z} - \tan^{-1}\frac{\omega}{p}$$

If $z < p$ (the zero is **nearer the origin**), then $\omega/z > \omega/p$ at every frequency, so the first angle is bigger and the total is **positive**: the output sine is **ahead** of the input. That is a **lead** network. If $p < z$ (the pole is nearer the origin), the total is **negative**: a **lag** network.

The s-plane shows the same thing. From any test point above the real axis, draw lines to the zero and to the pole. The angle of each line is measured from the positive real axis. The point **nearer the origin** is seen at the **bigger** angle.

![From a test point, the zero nearer the origin gives θz bigger than θp, so the net angle is positive (lead); swap them and it is negative (lag)](fig:ct6-pz-angles)

Books also write the same networks in "time-constant" form. Take out the factors $z$ and $p$:
$$\frac{s+z}{s+p} = \frac{z}{p}\cdot\frac{1 + s/z}{1 + s/p}$$
Write $T = 1/p$ (the pole's time constant, in seconds). For a lead, $1/z$ is bigger than $1/p$, so write $1/z = aT$ with $a = p/z > 1$. For a lag, write $1/z = T$ and $1/p = bT$ with $b = z/p > 1$.

```definition
- **Lead compensator:** $G_c(s) = \dfrac{1 + aTs}{1 + Ts}$, $a > 1$. Zero at $-1/(aT)$, pole at $-1/T$: the **zero is nearer the origin**. Pole-zero form: $\dfrac{s + z}{s + p}$ with $z < p$. It gives positive phase.
- **Lag compensator:** $G_c(s) = \dfrac{1 + Ts}{1 + bTs}$, $b > 1$. Zero at $-1/T$, pole at $-1/(bT)$: the **pole is nearer the origin**. Pole-zero form: $\dfrac{s + z}{s + p}$ with $p < z$. It gives negative phase.
- $T$ is a time constant in seconds; $a$ and $b$ are plain numbers. A gain factor in front (like the 10 in $10(s+1)/(s+10)$) does **not** decide lead or lag.
```

```example Lead or lag?
:::given
$C_1 = \dfrac{10(s + 1)}{s + 10}$, $C_2 = \dfrac{s + 10}{10(s + 1)}$, $C_3 = \dfrac{1 + 0.5s}{1 + s}$.
:::find
The type of each.
:::idea Which lies nearer to the origin?
:::step $C_1$: zero at $-1$, pole at $-10$
zero nearer the origin: **lead**
:::step $C_2$: zero at $-10$, pole at $-1$
pole nearer the origin: **lag**
:::step $C_3$: zero where $1 + 0.5s = 0$, pole where $1 + s = 0$
zero at $-2$, pole at $-1$
:::step Compare
pole nearer the origin: **lag**
:::answer
$\ans{C_1 \text{ lead};\ C_2 \text{ and } C_3 \text{ lag}}$. Sense check for $C_3$: in time-constant form the bigger time constant (1 s) is in the denominator, so it is a lag ✓.
:::more **Who stands nearer to the door (the origin) gives the name.**

**Wrong turns**
- C₂ called lead because 10 is larger.
- C₃: 0.5 and 1 read as corner frequencies: they are times: corners 2 and 1 ✓: the trap.
- Factor 10 in front matters: no: only size.

**Three quick signs of a lead**
- zero nearer to the origin
- larger time constant on top
- gain grows with frequency ✓

**C₁ = 1/C₂:** each the mirror of the other.

**Maximum angles:** C₁: a = 10: 54.9°; C₃: a = 2: −19.5° ✓.

**As filters:** lead = high-pass kind (sees changes), lag = low-pass kind (sees the long term) ✓.

**As controllers:** lead ≈ PD, lag ≈ PI ✓ MCQ.

**(s + 2)/(s + 2):** neither. **(s − 1)/(s + 1):** all-pass, not a compensator.

**Time per option:** 5 seconds.
:::remember **Zero nearer: lead. Pole nearer: lag.**
```

```watchout
In time-constant form compare the **time constants**. Lead: the bigger time constant is on top ($aT > T$). Lag: the bigger one is at the bottom ($bT > T$). Turning time constants into corner frequencies flips the order: a big time constant means a corner **near** the origin.
```

## Building them from R and C

### The RC lead network

Put a resistor $R_1$ with a capacitor $C$ across it in the series path, and a resistor $R_2$ from the output to the common line. Take the output across $R_2$, with nothing connected to the output (no load).

![The RC lead network (R1 parallel C in series, R2 across the output) and the RC lag network (R1 in series, R2 and C in series across the output)](fig:ct6-rc-networks)

**First, the physical picture.** At very low frequency a capacitor is an open circuit, so $R_1$ and $R_2$ form a plain voltage divider: the output is only $R_2/(R_1 + R_2)$ of the input. At very high frequency the capacitor is a short circuit that bypasses $R_1$, so the output equals the input. The network lets high frequencies through more easily than low ones, and a gain that rises with frequency comes with positive phase. So it leads.

**Now the maths.** The series part is $R_1$ in parallel with $1/(Cs)$:
$$Z_1 = \frac{R_1\cdot\frac{1}{Cs}}{R_1 + \frac{1}{Cs}} = \frac{R_1}{1 + R_1Cs}$$

Voltage divider:
$$\frac{V_o}{V_i} = \frac{R_2}{R_2 + Z_1} = \frac{R_2}{R_2 + \dfrac{R_1}{1 + R_1Cs}}$$

Multiply top and bottom by $(1 + R_1Cs)$:
$$\frac{V_o}{V_i} = \frac{R_2(1 + R_1Cs)}{R_2(1 + R_1Cs) + R_1} = \frac{R_2(1 + R_1Cs)}{(R_1 + R_2) + R_1R_2Cs}$$

Take $(R_1 + R_2)$ out of the bottom:
$$\frac{V_o}{V_i} = \frac{R_2}{R_1 + R_2}\cdot\frac{1 + R_1Cs}{1 + \dfrac{R_1R_2}{R_1 + R_2}Cs}$$

Compare with $\dfrac{1}{a}\cdot\dfrac{1 + aTs}{1 + Ts}$: the top time constant is $aT = R_1C$, the bottom one is $T = \dfrac{R_1R_2}{R_1 + R_2}C$, and their ratio is $a = \dfrac{R_1 + R_2}{R_2}$, which is always bigger than 1. The front factor $R_2/(R_1 + R_2)$ is exactly $1/a$.

```formula
**RC lead network:**
$$\frac{V_o}{V_i} = \frac{R_2}{R_1 + R_2}\cdot\frac{1 + R_1Cs}{1 + \frac{R_1R_2}{R_1 + R_2}Cs} = \frac{1}{a}\cdot\frac{1 + aTs}{1 + Ts}$$
$$aT = R_1C, \qquad T = \frac{R_1R_2}{R_1 + R_2}C, \qquad a = \frac{R_1 + R_2}{R_2} > 1$$
```

The passive network **loses gain**: its low-frequency gain is only $1/a$. So in practice an amplifier of gain $a$ follows it, and the pair together is $\dfrac{1 + aTs}{1 + Ts}$. That is why most problems simply write the lead in that form.

### The RC lag network

Now put $R_1$ alone in the series path, and across the output put $R_2$ **in series with** $C$.

**Physical picture.** At low frequency the capacitor is open, no current flows, there is no drop across $R_1$, so the output equals the input (gain 1). At high frequency the capacitor is a short and $R_1$, $R_2$ divide: gain $R_2/(R_1 + R_2)$. The network passes low frequencies more easily: a low-pass shape, which comes with negative phase. It lags.

**Maths.** The output branch is $R_2 + \dfrac{1}{Cs}$, so
$$\frac{V_o}{V_i} = \frac{R_2 + \frac{1}{Cs}}{R_1 + R_2 + \frac{1}{Cs}}$$
Multiply top and bottom by $Cs$:
$$\frac{V_o}{V_i} = \frac{1 + R_2Cs}{1 + (R_1 + R_2)Cs}$$

```formula
**RC lag network:**
$$\frac{V_o}{V_i} = \frac{1 + R_2Cs}{1 + (R_1 + R_2)Cs} = \frac{1 + Ts}{1 + bTs}, \qquad T = R_2C,\quad b = \frac{R_1 + R_2}{R_2} > 1$$
Gain 1 at low frequency, $1/b$ at high frequency.
```

```example An RC lead network
:::given
$R_1 = 100$ kΩ, $R_2 = 25$ kΩ, $C = 1$ µF.
:::find
Its transfer function, the maximum phase lead and where it occurs.
:::idea The capacitor lets quick changes pass by R₁.
:::step $aT = R_1C = 100\times10^3\times1\times10^{-6}$
$aT = 0.1$ s
:::step $a = (R_1 + R_2)/R_2 = 125/25$
$a = 5$
:::step $T = aT/a = 0.1/5$
$T = 0.02$ s
:::step Transfer function
$\dfrac{V_o}{V_i} = \dfrac{1}{5}\cdot\dfrac{1 + 0.1s}{1 + 0.02s}$ (zero at $-10$, pole at $-50$)
:::step $\sin\phi_m = (a-1)/(a+1) = 4/6$ (formula derived in the next section)
$0.667$, so $\phi_m = 41.8^\circ$
:::step $\omega_m = \sqrt{10\times50} = \sqrt{500}$
$\omega_m = 22.4$ rad/s
:::answer
$\ans{\tfrac15(1 + 0.1s)/(1 + 0.02s),\ 41.8^\circ \text{ at } 22.4 \text{ rad/s}}$. Sense check: 22.4 lies between the corners 10 and 50 ✓; an amplifier of gain 5 is needed to make up the $1/5$ loss.
:::more **A narrow gate with a side door for people in a hurry:** quick signals slip through the capacitor.

**Wrong turns**
- a = 100/25 = 4.
- T = 0.1.
- dc gain 1: it is ⅕ ✓: divider.

**Ends:** dc: 25/125 = 0.2; high frequency: C short: 1 ✓: so a = 5 is also "high gain/low gain".

**The loss of 14 dB** must be made up by an amplifier with gain 5 ✓ typical statement.

**The angle at 22.4:** tan⁻¹2.24 − tan⁻¹0.447 = 65.9 − 24.1 = 41.8 ✓.

**Passive lag:** R₁ in series, R₂ + C to ground: (1 + R₂Cs)/(1 + (R₁ + R₂)Cs) ✓ dc gain 1.

**How large may a be?** More than 15: angle hardly grows (61° at 15), but noise is amplified ✓; for more than 60°: two in a row.

**The same circuit** in an oscilloscope probe: with C₂ too: R₁C₁ = R₂C₂: flat ✓.
:::remember **a = (R₁ + R₂)/R₂, ω_m = √(corner · corner).**
```

### The op-amp version

A passive network has two practical troubles: it loses gain (the $1/a$), and whatever is connected to its output **loads** it and changes its time constants. An op-amp circuit removes both.

Use the standard inverting amplifier, whose gain is $-Z_2/Z_1$ ($Z_1$ = input impedance, $Z_2$ = feedback impedance). Make $Z_1$ = $R_1$ parallel $C_1$ and $Z_2$ = $R_2$ parallel $C_2$. We found above that $R$ parallel $C$ is $\dfrac{R}{1 + RCs}$. So
$$\frac{V}{V_i} = -\frac{Z_2}{Z_1} = -\frac{R_2/(1 + R_2C_2s)}{R_1/(1 + R_1C_1s)} = -\frac{R_2}{R_1}\cdot\frac{1 + R_1C_1s}{1 + R_2C_2s}$$

A second inverting stage of gain $-R_4/R_3$ removes the minus sign.

![Op-amp compensator: Z1 = R1 parallel C1, Z2 = R2 parallel C2, then a sign-changing stage](fig:ct6-opamp-comp)

```formula
**Op-amp lead or lag:**
$$\frac{V_o}{V_i} = \frac{R_2R_4}{R_1R_3}\cdot\frac{1 + R_1C_1s}{1 + R_2C_2s}$$
**Lead** if $R_1C_1 > R_2C_2$; **lag** if $R_1C_1 < R_2C_2$. The gain is set freely by the resistors, and the low output impedance means no loading.
```

For example, $R_1 = R_2 = 1$ MΩ, $C_1 = 1$ µF, $C_2 = 0.1$ µF and $R_3 = R_4$ give $\dfrac{1 + s}{1 + 0.1s}$: a lead with $a = 10$.

## The lead network's phase: where is it biggest, and how big?

Take the lead $G_c(s) = \dfrac{1 + aTs}{1 + Ts}$. At $s = j\omega$ its phase is
$$\phi(\omega) = \tan^{-1}(aT\omega) - \tan^{-1}(T\omega)$$

At very low $\omega$ both angles are nearly zero, so $\phi \approx 0$. At very high $\omega$ both angles are nearly 90°, so again $\phi \approx 0$. In between it is positive. So it rises to a peak and falls again, like a hill. Where is the top of the hill?

### Finding the peak by differentiation

To keep it tidy, write $x = T\omega$ (a plain number). Then $\phi = \tan^{-1}(ax) - \tan^{-1}(x)$. Use $\dfrac{d}{dx}\tan^{-1}(u) = \dfrac{1}{1 + u^2}\dfrac{du}{dx}$:
$$\frac{d\phi}{dx} = \frac{a}{1 + a^2x^2} - \frac{1}{1 + x^2}$$

At the top of the hill the slope is zero:
$$\frac{a}{1 + a^2x^2} = \frac{1}{1 + x^2}$$

Cross-multiply:
$$a(1 + x^2) = 1 + a^2x^2 \quad\Rightarrow\quad a + ax^2 = 1 + a^2x^2$$

Move terms: $a - 1 = a^2x^2 - ax^2 = ax^2(a - 1)$. Divide by $(a - 1)$, which is not zero because $a > 1$:
$$1 = ax^2 \quad\Rightarrow\quad x = \frac{1}{\sqrt a}$$

Since $x = T\omega$, the peak is at
$$\omega_m = \frac{1}{T\sqrt a}$$

**What this means.** The two corner frequencies are $\omega_z = 1/(aT)$ (the zero) and $\omega_p = 1/T$ (the pole). Their product is $\dfrac{1}{aT^2}$, so $\sqrt{\omega_z\omega_p} = \dfrac{1}{T\sqrt a} = \omega_m$. The peak sits at the **geometric mean** of the two corners. On a log-frequency axis (as in a Bode plot) the geometric mean is exactly **half-way** between them, because $\log\omega_m = \tfrac12(\log\omega_z + \log\omega_p)$.

### How big is the peak?

Use $\tan(A - B) = \dfrac{\tan A - \tan B}{1 + \tan A\tan B}$ with $\tan A = ax$ and $\tan B = x$:
$$\tan\phi = \frac{ax - x}{1 + ax^2} = \frac{(a - 1)x}{1 + ax^2}$$

At the peak $x = 1/\sqrt a$, so $ax^2 = 1$:
$$\tan\phi_m = \frac{(a - 1)/\sqrt a}{1 + 1} = \frac{a - 1}{2\sqrt a}$$

Now draw a right triangle with this tangent: opposite side $a - 1$, adjacent side $2\sqrt a$. By Pythagoras the hypotenuse is
$$\sqrt{(a - 1)^2 + 4a} = \sqrt{a^2 - 2a + 1 + 4a} = \sqrt{a^2 + 2a + 1} = a + 1$$

So the sine is opposite over hypotenuse:
$$\sin\phi_m = \frac{a - 1}{a + 1}$$

![Right triangle with sides a − 1 and 2√a: the hypotenuse is exactly a + 1. For a = 4 it is the 3-4-5 triangle](fig:ct6-phi-triangle)

Turn it around to get $a$ from a wanted $\phi_m$: $(a + 1)\sin\phi_m = a - 1$, so $a(1 - \sin\phi_m) = 1 + \sin\phi_m$, giving $a = \dfrac{1 + \sin\phi_m}{1 - \sin\phi_m}$.

### How much gain does it add at $\omega_m$?

At $\omega_m$: $aT\omega_m = \sqrt a$ and $T\omega_m = 1/\sqrt a$. So
$$|G_c(j\omega_m)| = \frac{|1 + j\sqrt a|}{|1 + j/\sqrt a|} = \frac{\sqrt{1 + a}}{\sqrt{(a + 1)/a}} = \sqrt a$$

In decibels, $20\log\sqrt a = 10\log a$. The network's total rise from low to high frequency is $20\log a$ dB, so at $\omega_m$ it has climbed **exactly half-way**, just as $\omega_m$ is half-way along the frequency axis.

![Bode plot of a lead network with a = 10, T = 0.1 s: gain rises from 0 to 20 dB; phase peaks at 54.9° at ωm = 3.16 rad/s, half-way between the corners 1 and 10, where the gain is 10 dB](fig:ct6-lead-bode)

```formula
**Lead network $\dfrac{1 + aTs}{1 + Ts}$, $a > 1$:**
$$\omega_m = \frac{1}{T\sqrt a} = \sqrt{\omega_z\,\omega_p}, \qquad \sin\phi_m = \frac{a - 1}{a + 1}, \qquad a = \frac{1 + \sin\phi_m}{1 - \sin\phi_m}$$
Gain added at $\omega_m$: $10\log a$ dB (half of the full rise $20\log a$).
In pole-zero form $\dfrac{s + z}{s + p}$: $\sin\phi_m = \dfrac{p - z}{p + z}$, $\omega_m = \sqrt{zp}$.
```

```remember
| $a$ | 2 | 3 | 4 | 5.83 | 10 | 14 | $\infty$ |
|---|---|---|---|---|---|---|---|
| $\phi_m$ | 19.5° | 30° | 36.9° | 45° | 54.9° | 60° | 90° |

A single lead stage is kept below about 60°: beyond that $a$ grows very fast, and so do the high-frequency gain and noise. For more lead, use two stages in series.
```

```example Maximum lead
:::given
$G_c(s) = \dfrac{1 + 0.4s}{1 + 0.1s}$.
:::find
Maximum phase lead and where it occurs.
:::idea It helps most in the middle between the two corners.
:::step Read the time constants: $aT = 0.4$, $T = 0.1$
$a = 0.4/0.1 = 4$
:::step $\sin\phi_m = (4 - 1)/(4 + 1)$
$3/5 = 0.6$
:::step $\phi_m = \sin^{-1}0.6$
$36.9^\circ$
:::step $\sqrt a = \sqrt4$
$2$
:::step $\omega_m = 1/(T\sqrt a) = 1/(0.1\times2)$
$5$ rad/s
:::answer
$\ans{36.9^\circ \text{ at } 5 \text{ rad/s}}$. Sense check: the corners are 2.5 and 10 rad/s, and $\sqrt{2.5\times10} = 5$ ✓. The gain added there is $10\log4 = 6$ dB.
:::more **A shoulder lift works best in the middle of the climb.**

**Wrong turns**
- (0.4 − 0.1)/(0.4 + 0.1) = 0.6 ✓ the same: no trap here, but with a swapped you get a minus: lag.
- ω_m = 6.25: arithmetic mean: it is the geometric ✓.
- tan φ = 0.6.

**Direct:** φ = tan⁻¹2 − tan⁻¹0.5 = 63.4 − 26.6 = 36.9 ✓.

**tan form:** tan φ_m = (a − 1)/(2√a) = 3/4 ✓.

**Table to know**

| a | φ_m | dB at ω_m |
|---|---|---|
| 3 | 30° | 4.8 |
| 4 | 36.9° | 6 |
| 5.8 | 45° | 7.7 |
| 10 | 54.9° | 10 |
| 14 | 60° | 11.4 |

✓.

**Backward:** φ_m = 30° wanted: a = (1 + 0.5)/(1 − 0.5) = 3 ✓.

**Polar plot** of the lead: a half circle: the tangent from the origin gives sin φ_m ✓ a neat proof: radius (a − 1)/2, centre (a + 1)/2.
:::remember **sin φ_m = (a − 1)/(a + 1).**
```

The same reasoning for a lag $\dfrac{1 + Ts}{1 + bTs}$ gives a phase **dip** of the same shape: maximum lag $\sin^{-1}\dfrac{b - 1}{b + 1}$ at $\omega = \dfrac{1}{T\sqrt b}$. But, as we will see, a lag network is not used for its dip; the dip is kept out of the way.

![Lead adds a bump of positive phase; lag adds a dip of negative phase](fig:ct6-leadlag)

## What a lead network does to the system

**On the Bode plot.** The lead adds positive phase near the gain crossover frequency $\omega_{gc}$ (the frequency where the loop gain is 1, i.e. 0 dB). The phase margin (PM) is $180^\circ$ plus the loop phase at $\omega_{gc}$, so extra phase there means **more phase margin**, which means **less overshoot**. The lead also adds gain at high frequencies, so the 0 dB crossing moves to a higher frequency: **more bandwidth**, so a **faster** response (smaller rise time).

**On the root locus.** The lead's zero sits nearer the origin than its pole, so it pulls the locus to the left. A simple way to see it: the asymptotes of the locus meet the real axis at the centroid
$$\sigma_a = \frac{\sum(\text{poles}) - \sum(\text{zeros})}{n - m}$$
($n$ = number of poles, $m$ = number of zeros). For our antenna without compensation, $\sigma_a = (0 - 2)/2 = -1$. With the lead we design below (zero at $-4.42$, pole at $-17.7$): $\sigma_a = (0 - 2 - 17.7 + 4.42)/2 = -7.6$. The branches now head for a line much further left, so the closed-loop poles have a bigger negative real part: they die out faster and are better damped.

![Root loci of the antenna: without compensation (poles stuck on σ = −1), with a lead (branches pulled far left), with a lag (almost unchanged)](fig:ct6-rl-compare)

**On the step response.** All three designs in the picture have $K_v = 20$. The lead cuts the overshoot from 60% to about 22% and reaches its peak in 0.3 s.

![Step responses: no compensator (K = 40) overshoots 60%; lead: 22% and fast; lag: 22% but slower with a slow creep](fig:ct6-step-compare)

```remember
Effects of **lead**: increases the **phase margin** and the **bandwidth** → **faster response** (smaller rise time) and **less overshoot**; pulls the root locus to the left (more stable). It is a **high-pass** shape, so it also passes more **noise**. It does **not** improve the steady-state error much.
```

## Designing a lead compensator, step by step

The plan follows from what we have learnt:

1. Set the gain $K$ to meet the **steady-state** spec. (The lead has gain 1 at low frequency, so it will not spoil this.)
2. Find the phase margin of $KG$. The shortfall from the wanted PM is the phase the lead must supply.
3. Add a safety margin of about 5° to 12°. **Why:** the lead's extra gain moves the crossover to a higher frequency, where the plant's own phase is worse, so some of the new margin is eaten.
4. Get $a$ from $\sin\phi_m = (a - 1)/(a + 1)$.
5. Put the peak where it is needed: at the **new** crossover. The lead adds $10\log a$ dB at $\omega_m$, so the new crossover is where the plant's gain is $-10\log a$ dB. Choose $\omega_m$ = that frequency.
6. $T = \dfrac{1}{\omega_m\sqrt a}$. Then check the PM.

```example Lead design for the antenna
:::given
$G(s) = \dfrac{K}{s(s+2)}$. Wanted: $K_v = 20$ and $\text{PM} \ge 45^\circ$.
:::find
A lead compensator $\dfrac{1 + aTs}{1 + Ts}$.
:::idea First K from the error, then see how much phase is missing, then place the lead at the new crossover.
:::step Gain for $K_v$: $K/2 = 20$
$K = 40$
:::step Old crossover: $|G(j\omega)| = 1$ means $\omega\sqrt{\omega^2 + 4} = 40$; square, with $x = \omega^2$
$x^2 + 4x - 1600 = 0$
:::step $x = (-4 + \sqrt{16 + 6400})/2 = (-4 + 80.1)/2$
$x = 38.05$, $\omega = 6.17$ rad/s
:::step Plant phase there: $-90^\circ - \tan^{-1}(6.17/2) = -90^\circ - 72.0^\circ$
$-162^\circ$, so $\text{PM} = 180 - 162 = 18^\circ$
:::step Lead needed: $45 - 18 = 27^\circ$, plus about $10^\circ$ safety
$\phi_m \approx 37^\circ$
:::step $\sin37^\circ = 0.602$; $a = 1.602/0.398$
$a \approx 4$
:::step Lead adds $10\log4 = 6$ dB at $\omega_m$; new crossover where plant gain $= -6$ dB, i.e. $|G| = 0.5$
$\omega\sqrt{\omega^2 + 4} = 80$
:::step $x^2 + 4x - 6400 = 0$; $x = (-4 + \sqrt{25616})/2 = (-4 + 160.05)/2$
$x = 78.0$, $\omega_m = 8.83$ rad/s
:::step $T = 1/(\omega_m\sqrt a) = 1/(8.83\times2)$
$T = 0.0566$ s
:::step $aT = 4\times0.0566$
$aT = 0.226$ s
:::step Check: plant phase at 8.83 is $-90^\circ - \tan^{-1}(4.42) = -167.2^\circ$; add $36.9^\circ$
$-130.4^\circ$, so $\text{PM} \approx 49.6^\circ$
:::answer
$\ans{G_c(s) = \dfrac{1 + 0.226s}{1 + 0.0566s}}$ (zero at $-4.42$, pole at $-17.7$) with $K = 40$. PM rises from 18° to about 50° ✓, and the crossover rises from 6.2 to 8.8 rad/s (faster). Notice the plant itself lost 5° of margin (18° down to 12.8°) when the crossover moved: that is what the safety margin was for.
:::more **A tailor adds seam allowance,** because the cloth shrinks in washing.

**Wrong turns**
- Old crossover kept as ω_m: then the real one has moved to where less lead is ✓.
- 27° without reserve: ends at 40°.
- K changed by the compensator: dc gain 1: no.

**Overshoot:** from about 60% to 20%; speed: crossover 6.2 → 8.8.

**Order of work in five words:** error, crossover, missing, place, check ✓.

**What does it cost?** High-frequency gain × 4: noise and motor effort: the motor gets a kick four times as strong at a step.

**When does lead fail?** If the plant's phase falls steeply near the crossover (delay, resonance): the crossover runs away faster than the lead helps ✓: then lag.

**On the root locus:** the lead pulls the branches to the left: from −1 to about −3.6 ✓.

**In GATE** only parts of it are asked: K from K_v, a from φ, ω_m, or "which compensator gives this".
:::remember **Take a few degrees more, as the crossover moves up.**
```

```watchout
- Put $\omega_m$ at the **new** crossover, not at the old one. At the old one, the lead's extra gain would push the crossover away from its own peak.
- If the plant's phase falls very steeply near crossover, the crossover keeps running away from the lead's help; a lead then fails and a lag (or lag-lead) is used.
- A passive lead loses gain $1/a$; an amplifier of gain $a$ must make it up, or $K_v$ falls.
```

## The lag compensator: gain where it is needed, none where it hurts

### The idea

Go back to the story. $K = 4$ gave a lovely response ($\zeta = 0.5$) but $K_v = 2$ was ten times too small. What if the loop had gain 4 near the crossover (where damping is decided) but ten times more at very low frequency (where the steady-state error is decided)? The steady-state error depends only on the limit $s \to 0$, that is, on the gain at $\omega \to 0$.

A lag in pole-zero form does exactly that. At $s = 0$: $\dfrac{s + z}{s + p} = \dfrac{z}{p}$, bigger than 1 when $p < z$. At high frequency: $\dfrac{s + z}{s + p} \to 1$. So it **multiplies the low-frequency gain by $z/p$** and leaves the high-frequency gain alone.

The time-constant form $\dfrac{1 + Ts}{1 + bTs}$ is the same shape divided by $b$: gain 1 at low frequency, $1/b$ at high frequency. Used with the full gain ($K = 40$), it **cuts the high-frequency gain by $b$** and leaves the low-frequency gain alone. Both views give the same loop: big gain at $\omega \to 0$, small gain near crossover.

### The trap: the lag's phase dip, and why it goes a decade below crossover

The lag network also brings its phase dip. If the dip sat near the crossover it would **reduce** the phase margin, the very thing we want to protect. So the zero and pole are placed far below the crossover, where the dip does no harm.

How far? Look at the lag's phase at $\omega = 10/T$, a decade above its zero corner:
$$\phi = \tan^{-1}(T\omega) - \tan^{-1}(bT\omega) = \tan^{-1}(10) - \tan^{-1}(10b)$$

For a big number $x$, $\tan^{-1}x \approx 90^\circ - \dfrac{57.3^\circ}{x}$ (the angle left over is about $1/x$ radian). So
$$\phi \approx \left(90^\circ - 5.7^\circ\right) - \left(90^\circ - \frac{5.7^\circ}{b}\right) = -5.7^\circ\left(1 - \frac1b\right)$$
For $b = 10$ this is about $-5^\circ$. So: **put the lag's zero corner a decade below the new crossover, and allow about 5° extra in the phase margin.** By then the gain drop of $20\log b$ dB has fully happened, and only about 5° of the dip is left.

![Lag design: the lag pushes the high-frequency gain down by 19 dB, the crossover moves from 6.2 to 1.7 rad/s where the plant's phase is much better; the lag's own dip sits a decade lower](fig:ct6-lag-bode)

### On the root locus: a tiny pair near the origin

In the story, keep $K = 4$ and add $\dfrac{s + 0.1}{s + 0.01}$. The zero and pole are very close together and very close to the origin (a **dipole**). Seen from the closed-loop poles near $-1 \pm j1.73$, the lines to the zero and to the pole point almost the same way, so their angles nearly cancel. The root locus near those poles hardly moves. But the low-frequency gain is multiplied by $z/p = 0.1/0.01 = 10$.

```example How little the lag's dipole disturbs the poles
:::given
Dominant pole $s_1 = -1 + j1.73$; lag zero at $-0.1$, lag pole at $-0.01$; $K = 4$.
:::find
The net angle the lag adds at $s_1$, and the new $K_v$.
:::idea Zero and pole so near together hardly turn anything, but at s = 0 their ratio counts fully.
:::step Line from the zero: $s_1 - (-0.1) = -0.9 + j1.73$; angle $= 180^\circ - \tan^{-1}(1.73/0.9)$
$180^\circ - 62.5^\circ = 117.5^\circ$
:::step Line from the pole: $s_1 - (-0.01) = -0.99 + j1.73$; angle $= 180^\circ - \tan^{-1}(1.73/0.99)$
$180^\circ - 60.2^\circ = 119.8^\circ$
:::step Net angle $= \theta_z - \theta_p$
$117.5^\circ - 119.8^\circ = -2.3^\circ$
:::step $K_v = \lim_{s\to0} s\cdot\dfrac{4}{s(s+2)}\cdot\dfrac{s + 0.1}{s + 0.01} = \dfrac{4}{2}\times\dfrac{0.1}{0.01}$
$2\times10 = 20$
:::answer
Only $-2.3^\circ$: the poles barely move ($\zeta$ stays near 0.49), yet $\ans{K_v = 20}$ ✓. The price is a third closed-loop pole near the dipole (at about $-0.1$), which gives a small, slow creep at the end of the step response.
:::more **Two hands on the same spot of the wheel:** one turns left, one right: nothing moves; but on the weighing scale both count.

**Wrong turns**
- K_v = 2 + 10.
- Ratio upside down: 0.2.
- −2.3° called useless: it is wished ✓.

**Why so near to the origin?** Seen from s₁ (2 away) the pair looks like one point ✓: 0.09 apart.

**Slow creep:** closed-loop pole at about −0.1: time constant 10 s; its share is small: a few percent ✓: the price.

**With −1 and −0.1 instead:** same ratio, but angle −27°: damages the poles ✓.

**Compare in the Bode plot:** lag corner a decade below the crossover: −5.7° at most: the same rule in other words.

**PI is the extreme case:** pole at 0: ratio endless: error zero ✓.

**Exam number:** "by what factor does the lag improve the ramp error?" z/p = 10.
:::remember **K_v × z/p, the poles stay.**
```

### Lag design, step by step

1. Set $K$ for the steady-state spec.
2. Find the frequency where the plant's phase is $-180^\circ + \text{PM}_{\text{wanted}} + 5^\circ$. This will be the **new** crossover.
3. Read the plant's gain there in dB. Choose $b$ so that $20\log b$ equals it: the lag pulls the gain down to 0 dB there.
4. Zero corner $1/T$ = new crossover ÷ 10. Pole corner $= 1/(bT)$.

```example Lag design for the antenna
:::given
$G(s) = \dfrac{40}{s(s+2)}$ (already $K_v = 20$). Wanted $\text{PM} \ge 45^\circ$.
:::find
A lag $\dfrac{1 + Ts}{1 + bTs}$.
:::idea The lag lowers the gain, so the crossover moves to where the phase is still good.
:::step Wanted plant phase: $-180 + 45 + 5$
$-130^\circ$
:::step $-90^\circ - \tan^{-1}(\omega/2) = -130^\circ$
$\tan^{-1}(\omega/2) = 40^\circ$
:::step $\omega/2 = \tan40^\circ = 0.839$
$\omega = 1.68$ rad/s (new crossover)
:::step Plant gain there: $40/(1.68\times\sqrt{1.68^2 + 4}) = 40/(1.68\times2.61)$
$40/4.39 = 9.1$ (19.2 dB)
:::step $20\log b = 19.2$ dB
$b \approx 9$
:::step Zero corner $= 1.68/10$
$1/T \approx 0.17$ rad/s, $T \approx 6$ s
:::step $bT = 9\times6$
$54$ s (pole corner $1/54 = 0.0185$ rad/s)
:::answer
$\ans{G_c(s) = \dfrac{1 + 6s}{1 + 54s}}$. PM comes out about 45° ✓, $K_v$ stays 20. Compare with the lead design: the lead **raised** the crossover to 8.8 rad/s; the lag **lowered** it to 1.7 rad/s. Same specs met, but the lag system is about five times slower.
:::more **Turn the volume down for the high notes only:** the deep notes (error) stay loud.

**Wrong turns**
- Using the lag's phase to help: it only hurts; one uses its **weakening** ✓: the main misunderstanding.
- Zero at the crossover itself.
- b = 19.2.

**Check:** crossover 1.70; PM = 90 − 40.4 − 5.0 = 44.6° ✓.

**Side by side**

| | lead | lag |
|---|---|---|
| crossover | 8.8 | 1.7 |
| speed | quick | slow |
| noise | more | less |
| parts | amplifier needed | large C |

✓ MCQ table.

**T = 6 s with RC:** 1 MΩ and 6 µF: big: today a digital program does it.

**Both together** (lag-lead): next example: quick and exact.

**Choice rule:** need speed or phase: lead; need only accuracy: lag.
:::remember **Calmer, but slower.** Zero a decade below.
```

```remember
Effects of **lag**: raises the low-frequency gain → **smaller steady-state error**; lowers the crossover and **bandwidth** → **slower response**; little change in PM if its corners are placed well (about a decade) below the crossover. It is a **low-pass** shape, so it **reduces noise**. On the root locus it is a dipole near the origin.
```

## Lag-lead: both jobs at once

When both the transient and the steady state need help, use the two in series: a **lag section at low frequency** (accuracy) and a **lead section near crossover** (damping and speed):
$$G_c(s) = \frac{1 + T_1s}{1 + bT_1s}\cdot\frac{1 + aT_2s}{1 + T_2s}, \qquad bT_1 > T_1 > aT_2 > T_2$$
The first fraction is the lag part, the second the lead part.

Often $a = b$, so the gain is 1 at both ends and dips in the middle. A single passive RC network with two capacitors can give this. It does the same work as a **PID** controller (next lesson).

![Bode plot of a lag-lead network: the gain dips by 20 dB in the middle; the phase first dips (lag part, near 0.03 rad/s) then rises (lead part, near 6.3 rad/s)](fig:ct6-laglead-bode)

**How to read any such network:** list all corner frequencies in rising order. A **pole corner followed by a zero corner** is a lag section; a **zero corner followed by a pole corner** is a lead section. The phase extreme of each section is near the geometric mean of its two corners.

```example Reading a lag-lead network
:::given
$G_c(s) = \dfrac{(1 + 10s)(1 + 0.5s)}{(1 + 100s)(1 + 0.05s)}$.
:::find
Which part is lag, which is lead, and roughly where each acts.
:::idea Put the corners in order.
:::step Corners: $1/100$, $1/10$, $1/0.5$, $1/0.05$
pole 0.01, zero 0.1, zero 2, pole 20
:::step 0.01 (pole) then 0.1 (zero)
lag section; largest lag near $\sqrt{0.01\times0.1} = 0.032$ rad/s
:::step 2 (zero) then 20 (pole)
lead section; largest lead near $\sqrt{2\times20} = 6.3$ rad/s
:::step Gain at the ends: $s \to 0$ gives 1; $s \to \infty$ gives $(10\times0.5)/(100\times0.05)$
$5/5 = 1$
:::answer
$\ans{\text{lag between 0.01 and 0.1, lead between 2 and 20}}$. Sense check: gain 1 at both ends, as for a lag-lead with $a = b = 10$ ✓.
:::more **A long and a short lever in one tool.**

**Wrong turns**
- 10 and 0.5 taken as corner frequencies.
- Sum of leads.
- Final gain 100.

**Largest angles:** both parts have ratio 10: ±54.9° ✓; between them (0.45 rad/s) about zero.

**Size plot:** falls 20 dB from 0.01 to 0.1, flat at −20 dB, rises from 2 to 20 back to 0 ✓: a bath tub: so mid frequencies are weakened: crossover lies there.

**This tub is a PID** in disguise: lag = I, lead = D ✓; ideal PID: pole at 0 and no upper pole.

**Passive circuit:** possible with only two R and two C, if both ratios are equal (10 and 10) ✓.

**Crossover should be** near 6.3 to use the lead.

**Phase starts and ends at 0** since equal number of poles and zeros ✓.

**Quick check of a drawing:** first pole then zero: down; first zero then pole: up.
:::remember **Pole first: lag part. Zero first: lead part.**
```

```watchout
Some networks are built the other way round, with the lead at the lower frequency and the lag at the higher. Never judge by the name or the overall shape; always list the corners in order and read each pair.
```

## How the exam asks it

```remember
- Why compensate: one gain cannot meet both the transient and the steady-state spec.
- Lead $\dfrac{1 + aTs}{1 + Ts}$ ($a > 1$): zero nearer the origin; RC form $aT = R_1C$, $a = (R_1 + R_2)/R_2$.
- $\omega_m = 1/(T\sqrt a) = \sqrt{\omega_z\omega_p}$ (geometric mean, half-way on a log scale); $\sin\phi_m = (a - 1)/(a + 1)$; gain $10\log a$ dB at $\omega_m$.
- Lead: more PM and bandwidth, faster, less overshoot; high-pass (noise); locus pulled left.
- Lag $\dfrac{1 + Ts}{1 + bTs}$ ($b > 1$): pole nearer the origin; improves steady-state error; lowers bandwidth, slower; low-pass; corners a decade below crossover (about 5° lost).
- Lag-lead: lag part at low frequency, lead part near crossover; like PID.
- PD ≈ lead, PI ≈ lag.
```

```watchout
- The gain factor in front never decides lead or lag; only the positions of the zero and the pole do.
- In $K\dfrac{1 + s/a}{1 + s/b}$ the zero is at $-a$ and the pole at $-b$: lead needs $a < b$, and then $\sin\phi_m = \dfrac{b - a}{b + a}$, $\omega_m = \sqrt{ab}$.
- "Lead increases rise time" is wrong: lead **decreases** rise time (faster) and decreases overshoot.
```

**Typical GATE-style question:** For $G_c(s) = (1 + 0.3s)/(1 + 0.1s)$, the maximum phase lead is (A) 30° (B) 45° (C) 60° (D) 90°. Answer: (A), $a = 3$, $\sin\phi_m = 2/4$.
