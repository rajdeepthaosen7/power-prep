A buck chopper can only give **less** than its input. To get **more** (a 12 V battery running a 48 V load, a solar panel feeding a higher dc bus), move the inductor to the input side. Now the switch first **stores energy** in the inductor by shorting it across the source, and then **releases** it into the output on top of the source voltage. This is the **step-up (boost) chopper**.

## How the boost chopper works

Look at the second circuit: the inductor $L$ is in series with the source, the switch S goes from the inductor's far end to the bottom rail, and a diode D feeds the output capacitor $C$ and load $R$.

![The buck, boost and buck-boost choppers drawn with the same parts](fig:pe4-circuits)

- **S on** (for $DT$): the inductor is connected straight across the source, $v_L = V_s$, and its current rises. The diode is reverse biased (its anode is at 0, its cathode at $V_o$). The capacitor alone feeds the load.
- **S off** (for $(1 - D)T$): the inductor current cannot stop, so it pushes the diode on and flows into the output. Now $v_L = V_s - V_o$, which is negative (the output is higher than the source), so the current falls.

Volt-second balance on the inductor:

$$V_s\,DT + (V_s - V_o)(1 - D)T = 0 \;\Rightarrow\; V_s = V_o(1 - D) \;\Rightarrow\; V_o = \frac{V_s}{1 - D}$$

Since $1 - D = T_{off}/T$, this is also $V_o = V_s\,T/T_{off}$.

```formula
$$V_o = \frac{V_s}{1 - D} = V_s\frac{T}{T_{off}} \qquad (\text{continuous conduction})$$
- Inductor voltage: $+V_s$ for $DT$, $V_s - V_o$ (negative) for $(1 - D)T$.
- $D = 0$ gives $V_o = V_s$; $D = 0.5$ gives $2V_s$; $D \to 1$ sends $V_o$ very high (in an ideal circuit).
```

Why can the output never be **below** the input? With S always off, the source still reaches the output through L and D, so $V_o \ge V_s$ always.

```watchout
A boost does not scale with the pulse width. Halving $T_{on}$ does **not** halve the output: work out the new $D$ and use $V_s/(1 - D)$ again.
```

```example Worked example 1: the boost ratio
:::given
A boost converter in continuous conduction, duty ratio $D$.
:::find
$V_o/V_s$.
:::idea First the coil is filled from the source, then source and coil push together.
:::step Volt-second balance
$V_sD = (V_o - V_s)(1 - D)$
:::answer
$V_o/V_s = \dfrac{1}{1 - D}$.
:::remember **V_o = V_s/(1 − D).**
```

```example Worked example 2: switching frequency from the off time
:::given
A step-up chopper feeds 400 V dc from 250 V dc, continuous current, off time 20 µs.
:::find
The switching frequency.
:::idea The off part is V_s/V_o of the period.
:::step $V_o/V_s = T/T_{off}$
$T = 20 \times 400/250 = 32$ µs
:::step Frequency
$f = 1/(32\times10^{-6})$
:::answer
**31.25 kHz.**
:::remember **T = T_off·V_o/V_s.**
```

```example Worked example 3: pulse width from the off time
:::given
A step-up chopper: 100 V in, 300 V out, non-conducting time of the thyristor 100 µs.
:::find
The pulse width (on time).
:::idea The period first, then take off the off time.
:::step $T = T_{off}V_o/V_s$
$100 \times 3 = 300$ µs
:::step On time
$T_{on} = 300 - 100$
:::answer
**200 µs.**
:::remember **T_on = T − T_off.**
```

```example Worked example 4: halving the pulse width
:::given
A step-up chopper from 200 V gives 600 V with an on time of 200 µs. The frequency stays fixed and the on time is halved.
:::find
The new output voltage.
:::idea Work out D again; the output does not follow in proportion.
:::step First condition
$600 = 200/(1 - D)$, so $D = 2/3$ and $T = 200/(2/3) = 300$ µs
:::step New on time
100 µs, so $D = 1/3$
:::step New output
$200/(1 - 1/3) = 200 \times 1.5$
:::answer
**300 V** (not 400 V, which assumes the output falls in proportion).
:::remember **½ the pulse, D ⅔ → ⅓.**
```

```example Worked example 5: duty cycle from the inductor voltage
:::given
A boost converter in steady state with continuous current. The inductor voltage is +15 V for the first part of each period $T_s$ (switch on) and −45 V for the rest.
:::find
The duty cycle.
:::idea Volt-seconds up equal volt-seconds down.
:::step Volt-second balance
$15D = 45(1 - D)$
:::step Solve
$60D = 45$
:::step Check
on: $V_{in} = 15$ V; off: $15 - V_o = -45$, so $V_o = 60$ V $= 15/(1 - 0.75)$
:::answer
$D = $ **0.75**.
:::remember **15D = 45(1 − D).**
```

```example Worked example 6: average inductor and capacitor voltage
:::given
A boost converter from $V_{dc}$ with a self-commutating switch at duty cycle $\delta$, in steady state.
:::find
The average voltage across the inductor and across the capacitor.
:::idea In the steady state a coil has no average voltage, a capacitor no average current.
:::step The inductor
steady state, so its average voltage is **0**
:::step The capacitor
it is across the output: $V_{dc}/(1 - \delta)$
:::answer
$V_L = 0$ and $V_C = \dfrac{V_{dc}}{1 - \delta}$.
:::remember **V_L = 0, V_C = V_o.**
```

## Currents in a boost chopper

The inductor is in series with the source, so the **source current is the inductor current**, $I_L$. The diode passes $I_L$ to the output only during $(1 - D)T$, and the capacitor has no average current, so the **load current equals the average diode current**:

$$I_o = (1 - D)I_L \;\Rightarrow\; I_L = I_s = \frac{I_o}{1 - D}$$

The same comes from power balance: $V_sI_s = V_oI_o$ with $V_o = V_s/(1 - D)$.

The switch carries $I_L$ during $DT$, so its average is $DI_L$ and its rms (small ripple) is $\sqrt D\,I_L$.

**Resistance seen by the source.** $R_{in} = V_s/I_s$. Put $V_s = (1 - D)V_o$ and $I_s = I_o/(1 - D)$:

$$R_{in} = \frac{(1 - D)V_o}{I_o/(1 - D)} = (1 - D)^2R$$

```formula
$$I_s = I_L = \frac{I_o}{1 - D} \qquad I_{D,avg} = I_o = (1 - D)I_L \qquad I_{sw,avg} = DI_L \qquad R_{in} = (1 - D)^2R$$
- Switch rms $\approx \sqrt D\,I_L$; diode rms $\approx \sqrt{1 - D}\,I_L$.
```

```example Worked example 7: load voltage and diode current
:::given
A boost from 20 V, duty cycle 0.5, inductor current 4 A (continuous), large output capacitor.
:::find
The average load voltage and the average diode current.
:::idea The coil's current goes to the output only while the switch is off.
:::step Output
$V_o = 20/(1 - 0.5) = 40$ V
:::step Diode
it carries 4 A for half of each period: $0.5 \times 4 = 2$ A
:::answer
**40 V and 2 A.**
:::remember **I_o = I_D = (1 − D)I_L.**
```

```example Worked example 8: average source current
:::given
A boost from 12 V: inductor 100 µH, MOSFET switched at 250 kHz with duty ratio 0.4, capacitor 470 µF, load 20 Ω. All ideal.
:::find
The average source current.
:::idea Power in equals power out.
:::step Output
$V_o = 12/0.6 = 20$ V
:::step Power
$20^2/20 = 20$ W
:::step Source current
$20/12$
:::answer
$5/3$ **A**.
:::remember **I_s = P_o/V_s.**
```

```example Worked example 9: resistance seen by the source
:::given
A boost from 15 V: 1 mH, switch at 25 kHz, duty 0.6, load 10 Ω.
:::find
The average resistance $R_{in}$ seen by the source.
:::idea The boost makes the load look smaller.
:::step $R_{in} = (1 - D)^2R$
$0.4^2 \times 10$
:::step Check
$V_o = 37.5$ V, $P = 140.6$ W, $I_s = 9.375$ A, $15/9.375 = 1.6$
:::answer
$R_{in} = $ **1.6 Ω**.
:::remember **R_in = (1 − D)²R.**
```

```example Worked example 10: rms switch current
:::given
A boost raises 360 V to 400 V at 4 kW; continuous, nearly flat inductor current.
:::find
The rms current in the switch.
:::idea The switch carries the input current for a small part of the time.
:::step Duty
$1 - D = 360/400 = 0.9$, $D = 0.1$
:::step Input current
$4000/360 = 11.1$ A
:::step Switch rms
$11.1 \times \sqrt{0.1}$
:::answer
About **3.51 A**. (11.1 A is the inductor current, 1.11 A the switch average.)
:::remember **I_rms = I_s√D.**
```

```example Worked example 11: a current source switched into a battery
:::given
A constant current source $I = 10$ A. A power MOSFET across it is on for a duty cycle 0.4; when it is off, the current flows through a diode into a battery $V = 15$ V.
:::find
The power delivered by the current source.
:::idea A current source gives power only when there is voltage across it.
:::step Voltage across the source
0 while the MOSFET is on, 15 V while it is off
:::step Average
$(1 - 0.4) \times 15 = 9$ V
:::step Power
$9 \times 10$
:::answer
**90 W**, all of it into the battery. (Using $D$ instead of $1 - D$ gives 60 W.) This is the output half of a boost: the switch shorts the source during $DT$.
:::remember **P = I·V·(1 − D).**
```

## Ripple and peak current

While S is on, $v_L = V_s$, so the inductor current rises by

$$\Delta I = \frac{V_s\,DT}{L} = \frac{V_sD}{fL}$$

The peak current (in the inductor, the switch, the diode and the source) is $I_L + \Delta I/2$.

While S is on, the capacitor alone feeds the load, so it loses $I_o\,DT$ of charge: $\Delta V_o = I_oD/(fC)$.

```formula
$$\Delta I = \frac{V_sD}{fL} \qquad I_{peak} = I_L + \frac{\Delta I}{2} \qquad \Delta V_o = \frac{I_oD}{fC}$$
```

```example Worked example 12: peak-to-peak source current ripple
:::given
The boost of Worked example 8: 12 V, 100 µH, 250 kHz, $D = 0.4$.
:::find
The peak-to-peak source current ripple.
:::idea While the switch is on the whole source voltage lies on the coil.
:::step On time
$0.4/250\,000 = 1.6$ µs
:::step Ripple
$\Delta I = 12 \times 1.6\times10^{-6}/(100\times10^{-6})$
:::answer
**0.192 A.** (The source current is the inductor current.)
:::remember **ΔI = V_s·DT/L.**
```

```example Worked example 13: peak inductor current
:::given
A boost from 20 V with $L = 2$ mH at 500 Hz, continuous current, ripple-free output of 40 V across a 10 Ω load.
:::find
The peak inductor current.
:::idea Average, plus half of the ripple.
:::step Duty
$40 = 20/(1 - D)$, so $D = 0.5$
:::step Average inductor current
$I_o = 4$ A, $I_L = 4/0.5 = 8$ A
:::step Ripple
$\Delta I = 20 \times 0.5 \times 2\times10^{-3}/(2\times10^{-3}) = 10$ A
:::step Peak
$8 + 10/2$
:::answer
**13 A.**
:::remember **I_L = I_o/(1 − D), peak = I_L + ΔI/2.**
```

## The edge of continuous conduction (boost)
<!-- exam: gate -->

As in the buck, the inductor current is a triangle whose average is $I_L$. It just touches zero when

$$I_L = \frac{\Delta I}{2} = \frac{V_sDT}{2L}$$

and below that the current is discontinuous (and $V_o$ rises above $V_s/(1 - D)$). At the boundary the current rises from 0 to $\Delta I$ during $DT$ and falls back to 0 exactly at the end of the period.

```formula
$$\text{Boundary: } I_L = \frac{I_o}{1 - D} = \frac{V_sDT}{2L} \;\Rightarrow\; L_{crit} = \frac{V_sDT(1 - D)}{2I_o} = \frac{D(1 - D)^2R}{2f}$$
```

```example Worked example 14: inductor at the boundary
:::given
A boost regulates 48 V from 24 V at 120 W, 50 kHz, and works at the boundary of continuous and discontinuous conduction.
:::find
The boost inductor (µH).
:::idea At the border the current falls just to zero, so the ripple is twice the average.
:::step Duty
$48 = 24/(1 - D)$, $D = 0.5$
:::step Input current
$120/24 = 5$ A $= I_L$
:::step Boundary
$\Delta I = 2I_L = 10$ A
:::step $L = V_sDT/\Delta I$
$24 \times 0.5 \times 20\times10^{-6}/10$
:::answer
$L = 24$ **µH**.
:::remember **ΔI = 2I_L, L = V_sDT/ΔI.**
```

```example Worked example 15: input voltage from a boundary waveform
:::given
A boost: the inductor current rises from 0 to 6 A in the first 10 µs and falls to 0 in the next 10 µs of each cycle. $R = 10$ Ω, $C = 500$ µF, output ripple negligible.
:::find
$V_{dc}$.
:::idea The triangle's average is half its height. Then power in equals power out.
:::step The current just reaches zero at the end of the period
the formula of continuous conduction still holds: $D = 10/20 = 0.5$, $V_o = 2V_{dc}$
:::step Average inductor (input) current
the triangle's average: $6/2 = 3$ A
:::step Power balance
$V_{dc} \times 3 = (2V_{dc})^2/10$
:::step Solve
$30 = 4V_{dc}$
:::answer
$V_{dc} = $ **7.5 V**.
:::remember **At the border: I_s = peak/2, D from the times.**
```

## Discontinuous conduction into a battery
<!-- exam: gate -->

When a boost charges a **fixed-voltage battery** $E$ from a lower source $V_s$, the output cannot rise, so the duty ratio no longer sets the output. Instead, check whether the current reaches zero:
1. On time: $i_L$ rises from 0 by $V_sDT/L$.
2. Off time: $v_L = V_s - E$ (negative), so the current falls at $(E - V_s)/L$ and reaches zero after $t_f = L\,I_{peak}/(E - V_s)$.
3. If $DT + t_f < T$, the current is **discontinuous**: it stays at zero for the rest of the period.

The energy (or power) is then found from the triangle of current.

```example Worked example 16: power from one battery to another
:::given
A boost converter: battery B1 = 50 V, $L = 5$ mH, switch at 5 kHz with duty 0.4, diode to battery B2 = 150 V. Steady state, ideal parts.
:::find
The power transferred from B1 to B2.
:::idea Check first: is the coil empty before the period ends? Then the average is only a part of the triangle.
:::step On time
$T = 200$ µs, $DT = 80$ µs; peak $= 50 \times 80\times10^{-6}/(5\times10^{-3}) = 0.8$ A
:::step Fall time
$v_L = 50 - 150 = -100$ V; $t_f = 5\times10^{-3} \times 0.8/100 = 40$ µs
:::step Conduction mode
$80 + 40 = 120$ µs $< 200$ µs: **discontinuous**
:::step Average inductor (B1) current
$\dfrac12 \times 0.8 \times 120/200 = 0.24$ A
:::step Power
$50 \times 0.24 = 12$ W (check: B2 gets $150 \times \tfrac12 \times 0.8 \times 40/200 = 12$ W)
:::answer
**12 W.**
:::remember **Discontinuous: I = ½·I_p·(T_on + T_fall)/T.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks for the boost ratio and simple timing:
- $V_o/V_s = 1/(1 - D)$ (AE PHE 2024);
- the on time (pulse width) from the off time and the voltages (AE PHE 2024: 200 µs);
- what happens when the pulse width is halved at a fixed frequency (AEGCL 2023: 600 V becomes 300 V).

```remember
- Boost: $V_o = V_s/(1 - D) = V_sT/T_{off}$.
- Find $T$ from $T_{off}$ first, then $T_{on} = T - T_{off}$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks for currents and ripple, and sets traps with the boundary and with a battery load:
- source current $= I_L = I_o/(1 - D)$; diode average $= I_o$; $R_{in} = (1 - D)^2R$;
- ripple $V_sDT/L$ and peak $I_L + \Delta I/2$;
- at the boundary the inductor current is a triangle from 0, with average $\Delta I/2$;
- into a fixed battery, check for discontinuous conduction and use the triangle.

```remember
- On: $v_L = V_s$; off: $v_L = V_s - V_o$.
- Boundary: $I_L = V_sDT/(2L)$.
- Power out = power in: the fastest check on any boost answer.
```
