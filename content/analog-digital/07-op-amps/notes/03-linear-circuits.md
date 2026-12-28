## How to solve any op-amp circuit

With negative feedback and an ideal op-amp, every circuit is solved with the same three steps:
1. **Virtual short:** write $v_- = v_+$.
2. **No input current:** write KCL at the − input (all current through the input resistor goes on through the feedback element).
3. Solve for $v_o$, then check it is inside the rails.

## Inverting amplifier

Input through $R_1$ to the − input; $R_f$ from output to − input; + input grounded.

```example Derive the inverting gain
:::given
Inverting amplifier with $R_1$ and $R_f$.
:::find
$v_o/v_i$.
:::idea The minus input sits at zero without being grounded. The current from R₁ has no way but through R_f.
:::step + is grounded → virtual ground
$v_- = 0$
:::step Current in $R_1$
$i = \dfrac{v_i - 0}{R_1}$
:::step No current into the op-amp → same $i$ flows through $R_f$
$i = \dfrac{0 - v_o}{R_f}$
:::step Equate
$\dfrac{v_i}{R_1} = -\dfrac{v_o}{R_f}$
:::answer
$v_o = -\dfrac{R_f}{R_1}v_i$. Input resistance $= R_1$ (the source sees $R_1$ to a virtual ground).
:::remember **v_o = −(R_f/R₁)v_i.**
```

![The inverting amplifier and its virtual ground](fig:ad7-inv)

## Non-inverting amplifier and buffer

Input at the + terminal; $R_1$ from − to ground; $R_f$ from output to −.

```formula
$$v_o = \left(1 + \frac{R_f}{R_1}\right)v_i \qquad R_{in} = \infty$$
**Voltage follower (buffer):** output tied straight to −, so $v_o = v_i$ (gain 1). Used to connect a weak source to a heavy load.
```

```example Non-inverting with rails
:::given
+2 V at the + input; $R$ from − to ground; $2R$ feedback; supply ±10 V.
:::find
$V_o$.
:::idea The minus input follows the plus. The output must be so large that a third of it is 2 V.
:::step Gain $1 + 2R/R$
$3$
:::step $3\times2$
$6$ V
:::step Check: $6 < 10$
not saturated
:::answer
6 V.
:::remember **1 + R_f/R₁, then check the rails.**
```

## Summing amplifier

Several inputs, each through its own resistor, to the − input (a virtual ground). The currents simply add at that node:

```formula
$$v_o = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \cdots\right)$$
With all resistors equal: $v_o = -(v_1 + v_2 + \cdots)$.
```

## Difference amplifier

$v_1$ through $R_1$ to −, $R_2$ feedback; $v_2$ through $R_1$ to +, $R_2$ from + to ground.

```formula
$$v_o = \frac{R_2}{R_1}(v_2 - v_1)$$
All four resistors equal: $v_o = v_2 - v_1$.
```

Its CMRR depends on how well the resistor ratios match; and its input resistance is only about $R_1$.

## Instrumentation amplifier

Built from **three op-amps**: two non-inverting buffers at the inputs (very high input resistance) followed by a difference amplifier. The gain is set by **one resistor** $R_G$ between the two buffers:

```formula
$$v_o = \left(1 + \frac{2R}{R_G}\right)(v_2 - v_1)$$
```

```remember
Requirements of an instrumentation amplifier: **high CMRR**, **high input impedance**, **high linearity**, low output impedance, low offset and drift, gain set easily. Used for small sensor signals (strain gauge bridges, thermocouples, ECG) riding on large common-mode noise.
```

## Voltage-to-current converter

Put the **load inside the feedback path** (output → load → − input) and a resistor $r$ from the − input to ground; drive the + input with a voltage $V_+$.

```example Current through a floating load
:::given
$V$ divided by $R_1$ (top) and $R_2$ (bottom) feeds the + input; load in the feedback path; $r$ from − to ground.
:::find
Load current.
:::idea The voltage on r is forced, so its current too. The load is in the same road and must take it.
:::step + input
$V_+ = \dfrac{R_2}{R_1 + R_2}V$
:::step Virtual short → voltage across $r$
$V_+$
:::step Current in $r$ = current in the load (no input current)
$I = \dfrac{V_+}{r}$
:::answer
$I = \dfrac{R_2}{R_1 + R_2}\cdot\dfrac{V}{r}$, whatever the load: a **current source** (transconductance amplifier).
:::remember **I = V₊/r, whatever the load.**
```

## Negative impedance converter

```example Input impedance
:::given
Input at +; impedance $Z$ from + to the output; $R_1$ from output to −; $R_2$ from − to ground.
:::find
$Z_{in} = v_{in}/i_{in}$.
:::idea The output is higher than the input, so the current through Z flows the wrong way, back to the source.
:::step Non-inverting action from + to output
$v_o = v_{in}\left(1 + \dfrac{R_1}{R_2}\right)$
:::step All input current flows through $Z$ (none into the op-amp)
$i_{in} = \dfrac{v_{in} - v_o}{Z}$
:::step Substitute
$i_{in} = \dfrac{v_{in} - v_{in} - v_{in}R_1/R_2}{Z} = -\dfrac{R_1}{R_2}\cdot\dfrac{v_{in}}{Z}$
:::answer
$Z_{in} = -Z\dfrac{R_2}{R_1}$: a **negative** impedance.
:::remember **Negative resistance.**
```

## Log amplifier

A transistor (or diode) in the feedback path, with the input through $R$ to the − input. The − input stays at 0 V, so the transistor's base–emitter junction carries the input current $v_i/R$, and the output equals **minus the base–emitter voltage**:

```formula
$$v_o = -V_{BE} = -V_T\ln\frac{v_i}{RI_s}$$
For a silicon transistor in normal conduction, $v_o \approx -0.7$ V.
```

Swapping the transistor and the resistor gives an **antilog (exponential)** amplifier.

## How the exam asks it

```remember
- Inverting: $-R_f/R_1$, $R_{in} = R_1$. Non-inverting: $1 + R_f/R_1$, $R_{in} = \infty$. Buffer: 1.
- Summer: $-R_f\sum v_k/R_k$. Difference: $(R_2/R_1)(v_2 - v_1)$.
- Instrumentation amp: 3 op-amps, high CMRR and input impedance, one gain resistor.
- Load in feedback + $r$ to ground → current source $V_+/r$.
- NIC: $Z_{in} = -ZR_2/R_1$. Log amp output ≈ −0.7 V.
```

```watchout
- Read where the input enters: − terminal → inverting formula; + terminal → non-inverting formula.
- Always check the answer against the supply rails.
```

**Typical GATE-style question:** A non-inverting amplifier has Rf = 9 kΩ and R1 = 1 kΩ. Its gain is (A) −9 (B) 9 (C) 10 (D) 0.9. Answer: (C)
