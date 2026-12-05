## Inverting amplifier

$R_1$ from the input to the − input, $R_f$ from the output to the − input, + grounded.

```formula
$$v_o = -\frac{R_f}{R_1}v_i, \qquad R_{in} = R_1$$
With impedances: $v_o = -\dfrac{Z_f}{Z_1}v_i$.
```

## Non-inverting amplifier and buffer

Input at +; $R_1$ from − to ground, $R_f$ from output to −.

```formula
$$v_o = \left(1 + \frac{R_f}{R_1}\right)v_i, \qquad R_{in} = \infty$$
Buffer (voltage follower): output tied to −, so $v_o = v_i$ (gain 1).
```

```example Non-inverting with rails
:::given
+2 V at the + input; $R$ from − to ground; $2R$ feedback; supply ±10 V.
:::find
$V_o$.
:::step Gain
$1 + 2R/R = 3$
:::step Output
$3\times2 = 6$ V
:::step Check rails
$6 < 10$, no saturation
:::answer
6 V
```

## Summing and difference amplifiers

```formula
Summing (inverting): $v_o = -R_f\left(\dfrac{v_1}{R_1} + \dfrac{v_2}{R_2} + \cdots\right)$

Difference (all four resistors $R$): $v_o = v_2 - v_1$ (input at + minus input at −)
```

## Integrator and differentiator

```formula
| Circuit | Feedback | $v_o$ | $\lvert H(j\omega)\rvert$ |
|---|---|---|---|
| Integrator | capacitor $C$ (input $R$) | $-\dfrac{1}{RC}\int v_i\,dt$ | $\dfrac{1}{\omega RC}$ (falls 20 dB/dec) |
| Differentiator | resistor $R$ (input $C$) | $-RC\dfrac{dv_i}{dt}$ | $\omega RC$ (**rises** linearly; amplifies noise) |
```

## Log amplifier

A diode or a transistor (base grounded) in the feedback path: the − input stays at 0 V, the input current $v_i/R$ flows into the transistor, and the output is the base-emitter voltage with a minus sign:

```remember
- $v_o \approx -V_{BE} = -0.7$ V for a silicon transistor (more exactly $-V_T\ln(I/I_s)$).
- Swap the transistor and resistor → antilog (exponential) amplifier.
```

## Voltage-to-current converter

```remember
- If the load is **inside** the feedback loop with a resistor $r$ to ground, the op-amp forces $v_{+}$ across $r$: load current $= v_+/r$, whatever the load. This is a **current source**.
```

## Negative impedance converter

```example Input impedance
:::given
Input at +, $Z$ from + to the output, $R_1$ (output to −) and $R_2$ (− to ground).
:::find
$Z_{in} = v_{in}/i_{in}$.
:::step Virtual short and divider
$v_o = v_{in}(1 + R_1/R_2)$
:::step Current through $Z$ (all of $i_{in}$)
$i_{in} = (v_{in} - v_o)/Z = -\dfrac{R_1}{R_2}\cdot\dfrac{v_{in}}{Z}$
:::answer
$Z_{in} = -Z\dfrac{R_2}{R_1}$: a **negative** impedance.
```

```watchout
- Inverting gain is $-R_f/R_1$; non-inverting is $1 + R_f/R_1$. Read where the input enters.
- A parallel $RC$ feedback impedance: add as $\dfrac{R X_C}{\sqrt{R^2 + X_C^2}}$, not $R + X_C$.
```
