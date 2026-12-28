A battery gives a fixed voltage, but a dc motor, a battery charger or the supply inside a computer needs a voltage you can set. A resistor in series could drop the extra volts, but it would waste the power as heat. A **chopper** does the job with almost no loss: it switches the supply **on and off** very fast, and the load sees the **average**. This note starts with the plainest chopper, the **step-down (buck) chopper**, and builds every result on one rule: **in steady state an inductor has no average voltage**.

## What a chopper is
<!-- exam: apsc -->

```definition
A **chopper** (dc–dc converter) turns a fixed dc voltage into a variable dc voltage by switching a semiconductor switch (thyristor, transistor, MOSFET or IGBT) **on and off**.
- $T_{on}$ = on time, $T_{off}$ = off time, $T = T_{on} + T_{off}$ = the period, $f = 1/T$ = the chopping frequency.
- **Duty ratio** (duty cycle) $D = \dfrac{T_{on}}{T}$, a number between 0 and 1. Some books write $\alpha$ or $\delta$ for it.
```

An ideal switch is either fully on (no voltage across it) or fully off (no current through it). Either way it takes **no power** ($v \times i = 0$). That is why a chopper is efficient: the power goes to the load, not into the switch.

There are two ways to change $D$:
- **Constant frequency (pulse-width modulation, PWM):** keep $T$ fixed and change $T_{on}$. This is the usual method, because the filter can be designed for one frequency.
- **Variable frequency:** keep $T_{on}$ (or $T_{off}$) fixed and change $T$. The ripple frequency then wanders, which makes filtering harder.

The three basic circuits use the same parts (a switch S, a diode D, an inductor L and a capacitor C) put in different places:

![The buck, boost and buck-boost choppers drawn with the same parts](fig:pe4-circuits)

## The step-down chopper with a resistive load

Put the switch S in series between the source $V_s$ and a resistor $R$. While S is on, the load gets $V_s$. While S is off, it gets 0. The load voltage is a train of pulses of height $V_s$ and width $DT$.

The **average** of such a pulse train is (area of one pulse) ÷ (period):

$$V_o = \frac{V_s \times DT}{T} = DV_s$$

The **rms** value is the square root of the average of $v^2$:

$$V_{rms} = \sqrt{\frac{V_s^2 \times DT}{T}} = \sqrt D\,V_s$$

```formula
$$V_o = DV_s = \frac{T_{on}}{T}V_s \qquad V_{rms} = \sqrt D\,V_s \qquad I_o = \frac{DV_s}{R}$$
- If the switch drops $v_{sw}$ while on, the pulse height is $V_s - v_{sw}$, so $V_o = D(V_s - v_{sw})$.
- Output power with a resistor: $P = V_{rms}^2/R = DV_s^2/R$ (not $V_o^2/R$, because the current is also a pulse train).
```

Why must a real chopper have a **freewheeling diode**? Almost every real load (a motor winding, a filter inductor) has inductance. When S opens, the inductor current cannot stop at once. Without a path, $L\,di/dt$ would make a huge voltage spike and destroy the switch. The diode across the load gives the current a path: it **freewheels** through the diode, and the load voltage sits at 0 (not negative) during $T_{off}$.

```example Worked example 1: the output-to-input ratio
:::given
A step-down chopper in continuous conduction with a constant duty ratio $D$.
:::find
$V_o/V_s$.
:::idea The switch lets the voltage through only part of the time. The average is that part.
:::step The load voltage
a pulse train: $V_s$ for $DT$, 0 for $(1 - D)T$
:::step Its average
$V_o = V_s\,DT/T = DV_s$
:::answer
$V_o/V_s = D$. (A boost gives $1/(1 - D)$; a buck-boost gives $D/(1 - D)$.)
:::remember **V_o = D·V_s.**
```

```example Worked example 2: a chopper with a 2 V drop
:::given
A dc chopper feeds a 10 Ω resistor from 220 V. The switch drops 2 V when on. The chopping frequency is 1 kHz and the duty cycle is 50%.
:::find
The average output voltage.
:::idea Each pulse is 2 V lower.
:::step Pulse height
$220 - 2 = 218$ V
:::step Average
$V_o = D \times 218 = 0.5 \times 218 = 109$ V
:::answer
**109 V.** (The frequency and the 10 Ω do not change the average.)
:::remember **(V_s − drop)·D.**
```

```example Worked example 3: a single-pole double-throw switch
:::given
A pole P is switched between throw A (the + terminal of $V_{in}$) and throw B (the − terminal). P feeds a resistor through a series inductor L.
:::find
What converter this is.
:::idea The pole jumps between V and 0, and the coil smooths it out.
:::step Voltage at P
$V_{in}$ while on A, 0 while on B: a pulse train
:::step The inductor
it has no average voltage, so the resistor gets the average of the pulses, $DV_{in}$
:::step Compare with the real circuit
throw A is the transistor, throw B is the freewheeling diode
:::answer
A **step-down chopper (buck converter)**. A boost would have its inductor on the input side.
:::remember **Coil at the output: buck. At the input: boost.**
```

## The buck converter with L and C

Now add an inductor $L$ in series and a capacitor $C$ across the load (the first circuit in the figure above). $L$ smooths the current, $C$ smooths the voltage. Assume:
- **continuous conduction** (the inductor current never falls to zero), and
- $C$ is large, so $V_o$ is constant over a period.

**The key rule: volt-second balance.** In steady state the inductor current at the end of a period equals its value at the start. Since $v_L = L\,di/dt$, the change over one period is

$$\Delta i = \frac1L\int_0^T v_L\,dt = 0$$

So the **average inductor voltage over a period is zero**: the "volt-seconds" put in while S is on must be taken out while S is off.

- **S on** (for $DT$): the diode is reverse biased. $v_L = V_s - V_o$ (positive, so $i_L$ rises).
- **S off** (for $(1 - D)T$): $i_L$ keeps flowing through the diode. $v_L = 0 - V_o = -V_o$ (negative, so $i_L$ falls).

$$(V_s - V_o)DT + (-V_o)(1 - D)T = 0 \;\Rightarrow\; DV_s - DV_o - V_o + DV_o = 0 \;\Rightarrow\; V_o = DV_s$$

The same answer as with a resistor: the LC filter does not change the average, it only removes the pulses.

```formula
$$V_o = DV_s \qquad (\text{continuous conduction})$$
- Inductor voltage: $+(V_s - V_o)$ for $DT$, $-V_o$ for $(1 - D)T$.
- Volt-second balance: $(V_s - V_o)D = V_o(1 - D)$.
- Ideal parts, so power in = power out: $V_sI_s = V_oI_o$, which gives $I_s = DI_o$.
```

```remember
Volt-second balance on the inductor (average $v_L = 0$) and charge balance on the capacitor (average $i_C = 0$) solve **every** chopper. Write the inductor voltage in each state, multiply by the time, add, set to zero.
```

```example Worked example 4: duty cycle from the inductor voltage
:::given
A buck converter in steady state. The inductor voltage is +30 V while the switch is on and −20 V while it is off.
:::find
The duty cycle.
:::idea What the coil takes in it must give back, in volts times seconds.
:::step Volt-second balance
$30 \times D = 20 \times (1 - D)$
:::step Solve
$50D = 20$
:::step Check
off: $v_L = -V_o$, so $V_o = 20$ V; on: $V_s - V_o = 30$, so $V_s = 50$ V; $20/50 = 0.4$
:::answer
$D = $ **0.4**.
:::remember **V_on·D = V_off·(1 − D).**
```

```example Worked example 5: load power from the on time
:::given
A buck converter in continuous conduction: 48 V input, 24 Ω load, switching frequency 250 Hz, switch-on duration 1 ms.
:::find
The load power.
:::idea First D from the times, then the voltage, then the power.
:::step Period
$T = 1/250 = 4$ ms
:::step Duty ratio
$D = 1/4 = 0.25$
:::step Output voltage
$V_o = 0.25 \times 48 = 12$ V (smooth, because of the L and C)
:::step Power
$12^2/24 = 6$ W
:::answer
**6 W.** (Here $V_o$ is smooth, so $V_o^2/R$ is right. With a bare resistor and no filter the load would take $DV_s^2/R = 24$ W; the official GATE 2019 key accepts either 6 W or 24 W, because the question does not show the circuit.)
:::remember **D = T_on/T.**
```

## Feeding a battery or a motor

Many choppers charge a battery or drive a dc motor. Model the load as an emf $E$ in series with a resistance $R$ (and an inductance). The chopper still sets the **average** voltage, $DV_s$. The inductor drops nothing on average, so

$$I_o = \frac{DV_s - E}{R}$$

The same idea works for **any** switching pattern: the average voltage at the switching node is (sum of voltage × time) ÷ period, and the inductor passes that average on to the load.

```formula
$$I_o = \frac{V_o - E}{R} = \frac{DV_s - E}{R}$$
- Power into the battery: $EI_o$; power lost in $R$: $I_o^2R$.
- The chopper can charge the battery only while $DV_s > E$.
```

```example Worked example 6: charging a 5 V battery
:::given
A step-down chopper from 20 V, duty ratio 0.4, with L and C large enough for continuous current and ripple-free capacitor voltage. The capacitor voltage charges a 5 V battery through 3 Ω.
:::find
The charging current.
:::idea The battery pushes back, so only the rest drives current.
:::step Capacitor (output) voltage
$0.4 \times 20 = 8$ V
:::step Current
$(8 - 5)/3 = 1$ A
:::answer
**1 A.** (Forgetting the battery gives $8/3 = 2.67$ A.)
:::remember **(DV_s − E)/R.**
```

```example Worked example 7: two sources, one inductor
:::given
Switch S1 connects a 10 V source to the inductor's input node for 0.2 ms; switch S2 connects a 5 V source to the same node for the other 0.3 ms of a 0.5 ms cycle (each through a series diode). Continuous inductor current, no capacitor ripple.
:::find
$V_o$.
:::idea The coil passes only the average of the node.
:::step Voltage at the node
10 V for 0.2 ms, 5 V for 0.3 ms
:::step Average over the cycle
$(10 \times 0.2 + 5 \times 0.3)/0.5 = 3.5/0.5$
:::step The inductor passes the average on
$V_o = $ the node's average
:::answer
$V_o = $ **7 V**. (The node never falls to 0, so the answer lies between 5 V and 10 V.)
:::remember **Area under the node voltage ÷ T.**
```

```example Worked example 8: two buck converters in parallel
:::given
Two buck converters with identical inductors feed a 1 Ω load from 100 V, 1 kHz. S1 is on from 0 to 0.5 ms, S2 from 0.5 to 1 ms. They share the load equally; continuous conduction; ripple-free capacitor voltage.
:::find
The average current of switch S1.
:::idea Each converter carries half the load current, and its switch half of the time.
:::step Each converter
$D = 0.5$, so $V_o = 0.5 \times 100 = 50$ V
:::step Load current
$50/1 = 50$ A, so each inductor carries 25 A on average
:::step S1 carries its inductor current only while on
$0.5 \times 25$
:::answer
**12.5 A.** (The two converters are simply switched half a period apart, which cuts the ripple.)
:::remember **I_sw = D·I_L.**
```

## Currents in the switch and the diode

Take the inductor current as nearly constant at $I_o$ (ripple small). In each period:
- the **switch** carries $I_o$ for $DT$, then nothing;
- the **diode** carries $I_o$ for $(1 - D)T$, then nothing;
- the **source** current is the switch current.

A current that is $I$ for a fraction $k$ of the time has average $kI$ and rms $\sqrt k\,I$.

With ripple $\Delta I$ (peak to peak), the inductor current swings from $I_o - \Delta I/2$ to $I_o + \Delta I/2$. The switch turns off at the top of the swing, so the **peak switch current** (and peak source current) is $I_o + \Delta I/2$. In a buck, the **capacitor** takes the ripple part of $i_L$ and the load takes the dc part, so the capacitor's peak-to-peak current equals $\Delta I$.

```formula
$$I_{sw,avg} = I_s = DI_o \qquad I_{D,avg} = (1 - D)I_o \qquad I_{sw,rms} \approx \sqrt D\,I_o$$
$$I_{peak} = I_o + \frac{\Delta I}{2}$$
- $i_C = i_L - I_o$: the capacitor carries only the ripple; its peak-to-peak current is $\Delta I$.
```

```example Worked example 9: average diode current
:::given
A chopper from 100 V with duty ratio 0.8 feeds an inductive load of 10 Ω (ripple-free current) with a freewheeling diode.
:::find
The average diode current.
:::idea The diode carries the current when the switch does not.
:::step Load voltage and current
$0.8 \times 100 = 80$ V; $80/10 = 8$ A
:::step The diode carries it during the off time
$(1 - 0.8) \times 8$
:::answer
**1.6 A.** (6.4 A is the switch's average.)
:::remember **I_D = (1 − D)·I.**
```

```example Worked example 10: peak switch current from the capacitor ripple
:::given
A buck converter from 24 V switched at 100 kHz, duty 50%. The capacitor ripple current $\Delta i_c$ is 1.6 A peak to peak; the load current $I_0$ is 5 A dc.
:::find
The peak current in the switch.
:::idea The capacitor takes all the ripple, so its ripple is the coil's.
:::step Inductor ripple
$\Delta I = \Delta i_c = 1.6$ A (the capacitor takes all the ripple)
:::step Peak inductor current
$I_0 + \Delta I/2 = 5 + 0.8$
:::step The switch carries $i_L$ while on
its peak is the inductor's peak
:::answer
**5.8 A.**
:::remember **Peak = I + ΔI/2.**
```

## Ripple in the inductor current

![Buck chopper: the output pulses average to D·Vs, and the inductor current ripples around Io](fig:pe4-buck)

While S is on, the inductor has $V_s - V_o$ across it, so its current rises in a straight line:

$$\Delta I = \frac{(V_s - V_o)\,DT}{L}$$

Put $V_o = DV_s$:

$$\Delta I = \frac{V_s(1 - D)DT}{L} = \frac{V_sD(1 - D)}{fL}$$

(The off interval gives the same: $\Delta I = V_o(1 - D)T/L$. In steady state the rise must equal the fall.)

$D(1 - D)$ is 0 at $D = 0$ and $D = 1$ and largest at $D = 0.5$, where it is $1/4$. So:

```formula
$$\Delta I = \frac{V_sD(1 - D)}{fL} \qquad \Delta I_{max} = \frac{V_s}{4fL}\;\text{ at } D = 0.5$$
- Ripple falls as $f$ or $L$ rises. The **average** current depends on $D$ only, so raising $f$ cuts the ripple without changing the average.
- The same formula holds for a motor or $R$-$L$ load when $L/R \gg T$.
```

```example Worked example 11: ripple from the diode voltage
:::given
A chopper from 100 V with a 1 mH inductor and a large capacitor. The diode voltage $v_D$ is 100 V from 0 to 0.05 ms and 0 from 0.05 to 0.1 ms, repeating.
:::find
The peak-to-peak inductor current ripple.
:::idea The diode sees V_s while the switch is on. So its picture shows D.
:::step Read the graph
$T = 0.1$ ms, $DT = 0.05$ ms, $D = 0.5$
:::step Output voltage
$V_o = 0.5 \times 100 = 50$ V
:::step Ripple (on interval)
$\Delta I = (100 - 50) \times 0.05\times10^{-3}/10^{-3}$
:::answer
**2.5 A.**
:::remember **ΔI = (V_s − V_o)DT/L.**
```

```example Worked example 12: ripple against duty ratio
:::given
A fixed-frequency chopper feeding an $R$-$L$ load; $D$ is raised from 25% to 75%.
:::find
How the load current ripple changes.
:::idea At D = 0 or 1 nothing is switched, so no ripple. It is most in the middle.
:::step The ripple goes as $D(1 - D)$
0.1875 at 0.25, 0.25 at 0.5, 0.1875 at 0.75
:::answer
It **rises to a maximum at 50%**, then falls.
:::remember **ΔI ∝ D(1 − D).**
```

## Ripple in the output voltage

The capacitor carries $i_C = i_L - I_o$: a triangle of peak-to-peak height $\Delta I$ around zero. While $i_C$ is positive (half of each period, $T/2$), the capacitor charges. The charge it gains is the area of that positive triangle:

$$\Delta Q = \frac12 \times \frac T2 \times \frac{\Delta I}{2} = \frac{\Delta I\,T}{8}$$

and $\Delta V_o = \Delta Q/C$:

```formula
$$\Delta V_o = \frac{\Delta I}{8fC} = \frac{V_sD(1 - D)}{8LCf^2}$$
- The capacitor current crosses zero in the middle of each slope; its slope while S is on is $(V_s - V_o)/L$, while off $-V_o/L$.
```

```example Worked example 13: inductor value from the capacitor current
:::given
A buck converter in continuous conduction from 30 V. In one 50 µs period the capacitor current rises in a straight line from −0.1 A (at 0) to +0.1 A (at 30 µs), then falls back to −0.1 A (at 50 µs).
:::find
$L$.
:::idea The capacitor's current climbs while the switch is on. It has the same ripple as the coil.
:::step The rising part is the on time
$DT = 30$ µs, $T = 50$ µs, $D = 0.6$
:::step Output voltage
$V_o = 0.6 \times 30 = 18$ V
:::step $i_C$ and $i_L$ have the same ripple
$\Delta I = 0.1 - (-0.1) = 0.2$ A
:::step On interval: $L\,\Delta I = (V_s - V_o)DT$
$L = (30 - 18) \times 30\times10^{-6}/0.2$
:::answer
$L = 1.8$ **mH**.
:::remember **L = (V_s − V_o)DT/ΔI.**
```

## The edge of continuous conduction
<!-- exam: gate -->

![Inductor current at the same duty ratio as the load current falls: continuous, at the boundary, discontinuous](fig:pe4-ripple)

The inductor current is a triangle of height $\Delta I$ sitting on top of its minimum value. Its average is the load current $I_o$, so the minimum is $I_o - \Delta I/2$. As the load gets lighter, $I_o$ falls but $\Delta I$ does not (it depends only on $V_s$, $D$, $f$ and $L$). When $I_o = \Delta I/2$, the bottom of the triangle just touches zero: this is the **boundary** of continuous conduction. Below it, the diode cannot carry negative current, so $i_L$ stays at zero for part of each period: **discontinuous conduction**. Then $V_o$ rises above $DV_s$ and the simple formula fails.

At the boundary, using the off interval:

$$\frac{V_o}{R} = I_o = \frac{\Delta I}{2} = \frac{V_o(1 - D)T}{2L}$$

Cancel $V_o$:

```formula
$$\text{Boundary: } \frac{1}{R} = \frac{(1 - D)T}{2L} \;\Rightarrow\; R_{crit} = \frac{2L}{(1 - D)T}, \quad L_{crit} = \frac{(1 - D)R}{2f}, \quad D = 1 - \frac{2L}{RT}$$
- Continuous conduction needs $R < R_{crit}$ (heavier load) or $L > L_{crit}$.
```

```example Worked example 14: the resistance that makes the current just continuous
:::given
A buck converter from 60 V, 100 kHz, $D = 0.6$, $V_o = 36$ V ripple-free, $L = 5$ mH, variable load resistance $R$.
:::find
$R$ for which $i_L$ is just continuous.
:::idea The current just touches zero when its average is half the ripple.
:::step Ripple (off interval)
$\Delta I = 36 \times 0.4 \times 10^{-5}/(5\times10^{-3}) = 0.0288$ A
:::step Boundary
$I_o = \Delta I/2 = 0.0144$ A
:::step Resistance
$R = 36/0.0144$
:::answer
$R = 2500$ **Ω**. (Same as $2L/((1 - D)T) = 0.01/(0.4\times10^{-5})$.)
:::remember **I = ΔI/2; R = 2L/((1 − D)T).**
```

```example Worked example 15: the boundary duty ratio
:::given
A buck chopper from $V_s$ with period $T$, inductor $L$, load $R$ and a ripple-free output.
:::find
$D$ at the boundary of continuous and discontinuous conduction.
:::idea The same line, solved for D.
:::step Boundary
$\dfrac{V_o}{R} = \dfrac{V_o(1 - D)T}{2L}$
:::step Solve for $D$
$1 - D = \dfrac{2L}{RT}$
:::answer
$D = 1 - \dfrac{2L}{RT}$.
:::remember **1 − D = 2L/(RT).**
```

## Harmonics in the output
<!-- exam: apsc -->

The chopper's output (before any filter) is a pulse train of height $V_s$, width $DT$ and period $T$. Its Fourier series has a dc term $DV_s$ and harmonics at $f, 2f, 3f, \dots$ The amplitude of the $n$th harmonic is

$$V_n = \frac{2V_s}{n\pi}\sin(n\pi D)$$

(Taking the time origin at the centre of the pulse, $b_n = 0$ and $a_n = \frac2T\int_{-DT/2}^{DT/2} V_s\cos(n\omega t)\,dt = \frac{2V_s}{n\pi}\sin(n\pi D)$.)

So the $n$th harmonic **vanishes** when $n\pi D$ is a multiple of $\pi$, that is when $D = 1/n, 2/n, \dots$

```formula
$$V_n = \frac{2V_s}{n\pi}\sin(n\pi D) \qquad V_n = 0 \text{ when } D = \frac kn$$
- $D = 1/2$ removes all **even** harmonics; $D = 1/3$ (or $2/3$) removes the 3rd.
- The fundamental is largest at $D = 1/2$: $2V_s/\pi$.
```

```example Worked example 16: removing the third harmonic
:::given
A dc chopper.
:::find
The duty cycle that removes the 3rd harmonic from the output.
:::idea The pulse width can be chosen so that a harmonic fits in just as often plus as minus.
:::step Condition
$\sin(3\pi D) = 0$, so $3\pi D = \pi$ or $2\pi$
:::answer
$D = 1/3$ (or $2/3$). $D = 1/2$ removes the even harmonics, not the 3rd.
:::remember **sin nπD = 0 → D = 1/n.**
```

## A regulated supply (SMPS)
<!-- exam: apsc -->

A **switched-mode power supply (SMPS)** is a chopper (buck, boost, flyback and so on) with a feedback loop. It measures $V_o$ and adjusts $D$ so that $V_o$ stays fixed even when the input voltage or the load changes. It gives a **controlled (regulated) dc** supply. Compared with a linear regulator (a transistor that drops the extra volts), an SMPS is far more efficient and, because it switches at a high frequency, its inductors, capacitors and transformers are small and light. Its drawback is switching noise (EMI).

```example Worked example 17: a buck converter as a regulated supply
:::given
A buck converter is used as a regulated dc supply.
:::find
What happens to the input, the output and the duty ratio.
:::idea The supply may wobble, the controller changes D against it.
:::step What "regulated" means
$V_o$ must stay constant
:::step The controller
as $V_s$ fluctuates, it sets $D = V_o/V_s$
:::answer
The **input may fluctuate, and the output is kept constant by adjusting the duty ratio**. (Changing $D$ with a fixed input to vary the output is a variable-voltage drive, not a regulated supply.)
:::remember **V_o fixed, D = V_o/V_s moves.**
```

```example Worked example 18: what an SMPS is for
:::given
An SMPS.
:::find
Its use.
:::idea Fast chopping plus feedback.
:::step It is a chopper with feedback
the output is dc, held at a set value
:::answer
Obtaining a **controlled dc power supply**. It does not give ac and it does not store power.
:::remember **SMPS: steady DC, small and light.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the basics in one line:
- the buck ratio $V_o/V_s = D$ (APGCL 2023, also GATE 2002);
- the average output with a switch drop (AE PHE 2024: $0.5 \times 218 = 109$ V);
- what a regulated supply does with the duty ratio (APDCL 2023) and what an SMPS is for (Junior Manager AEGCL 2023);
- the duty cycle that removes a harmonic (APDCL 2023: $D = 1/3$ for the 3rd).

```remember
- Buck: $V_o = DV_s$, $V_{rms} = \sqrt D\,V_s$ (resistive load).
- With a switch drop: $V_o = D(V_s - v_{sw})$.
- $n$th harmonic is zero when $D = k/n$.
```

### What GATE asks
<!-- exam: gate -->

GATE gives a circuit or a waveform and asks for one number. The tools:
- volt-second balance (find $D$ or $V_o$ from the inductor voltage);
- the average of the switching-node voltage, also for odd circuits (two sources, a battery load, two converters in parallel);
- switch and diode currents ($DI_o$, $(1 - D)I_o$, peak $I_o + \Delta I/2$);
- ripple $\Delta I = (V_s - V_o)DT/L$ and $\Delta V_o = \Delta I/(8fC)$;
- the boundary of continuous conduction, $I_o = \Delta I/2$.

```remember
- $\Delta I = V_sD(1 - D)/(fL)$, largest at $D = 0.5$.
- Boundary: $R_{crit} = 2L/((1 - D)T)$, $D = 1 - 2L/RT$.
- The capacitor current has the same peak-to-peak ripple as the inductor current.
```
