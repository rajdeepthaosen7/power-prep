## The idea

Suppose we connect different loads, one by one, to two terminals a–b of a big circuit. We do not want to solve the whole circuit for every load. **Thevenin's theorem** says the big circuit, as far as the load can tell, behaves exactly like **one source and one resistance**.

```definition
**Thevenin's theorem:** Any linear two-terminal network can be replaced, at its terminals a–b, by an **ideal voltage source $V_{Th}$ in series with an impedance $Z_{Th}$**.
- $V_{Th}$ = the **open-circuit voltage** at a–b (load removed).
- $Z_{Th}$ = the impedance seen looking into a–b with all **independent** sources switched off (voltage sources shorted, current sources opened).
```

```definition
**Norton's theorem:** The same network can be replaced by an **ideal current source $I_N$ in parallel with an impedance $Z_N$**.
- $I_N$ = the **short-circuit current** through a–b.
- $Z_N = Z_{Th}$.
```

The two are linked by source transformation (topic 2):

```formula
$$V_{Th} = I_N\,Z_{Th}, \qquad Z_{Th} = \frac{V_{oc}}{I_{sc}}$$
```

```remember
- Thevenin = voltage source **in series** with an impedance.
- Norton = current source **in parallel** with an impedance.
```

![Any linear circuit, seen from two terminals, is one source and one resistor](fig:ec4-thevenin)

## Method, step by step

1. **Remove the load** from a–b.
2. Find $V_{oc}$ across a–b (any method: divider, nodal, superposition). This is $V_{Th}$.
3. Switch off the independent sources and find the resistance seen from a–b. This is $R_{Th}$. (Or find $I_{sc}$ and use $V_{oc}/I_{sc}$.)
4. Draw $V_{Th}$ in series with $R_{Th}$, put the load back, and find what you need.

```example Thevenin of a divider
:::given
12 V source; 4 Ω in series; 12 Ω across terminals a–b.
:::find
$V_{Th}$, $R_{Th}$, and the current in a 6 Ω load.
:::step Open-circuit voltage (divider): $12\times\dfrac{12}{4+12}$
$12\times0.75 = 9$ V
:::step Short the 12 V source; looking in: 4 Ω ∥ 12 Ω
$\dfrac{4\times12}{4+12} = 3\ \Omega$
:::step Load current
$\dfrac{9}{3 + 6} = 1$ A
:::answer
$V_{Th} = 9$ V, $R_{Th} = 3\ \Omega$, $I_{load} = 1$ A. Check: $I_{sc} = 12/4 = 3$ A and $9/3 = 3\ \Omega$ ✓.
```

```example Norton equivalent
:::given
Same circuit.
:::find
Norton equivalent.
:::step Short a–b: the 12 Ω is shorted, current $= 12/4$
$I_N = 3$ A
:::step $R_N = R_{Th}$
$3\ \Omega$
:::answer
3 A in parallel with 3 Ω. Transform back: $3\times3 = 9$ V in series with 3 Ω ✓.
```

## Thevenin with AC (impedances)

With AC sources everything is the same, but $Z_{Th}$ is a **complex** impedance. Add series impedances as complex numbers, and combine parallel ones by product ÷ sum — never by adding magnitudes.

```example Thevenin impedance with phasors
:::given
Source $100\angle0^\circ$ V in series with $Z_1 = 10\angle-60^\circ\ \Omega$; $Z_2 = 10\angle60^\circ\ \Omega$ across to the return line; then $Z_3 = 50\angle53.13^\circ\ \Omega$ in series to terminal a.
:::find
$Z_{Th}$.
:::step Short the source: $Z_1 \parallel Z_2$. Sum in rectangular form: $10\cos60^\circ = 5$ each, $\pm j8.66$ cancel
$Z_1 + Z_2 = 10$
:::step Product: magnitudes multiply, angles add
$Z_1Z_2 = 100\angle0^\circ$
:::step Parallel
$100/10 = 10\ \Omega$
:::step $Z_3$ in rectangular form (3-4-5 triangle: $\cos53.13^\circ = 0.6$)
$30 + j40$
:::step Add
$10 + 30 + j40 = 40 + j40$
:::answer
$Z_{Th} = 40\sqrt2\angle45^\circ = 56.6\angle45^\circ\ \Omega$.
```

### What does an impedance "look like"?

At one frequency, any impedance $Z = R + jX$ can be built from:
- a resistor and an **inductor** in series if $X > 0$ ($X = \omega L$);
- a resistor and a **capacitor** in series if $X < 0$ ($|X| = 1/\omega C$).

```example Minimal realisation
:::given
$Z_0 = 2.38 - j0.667\ \Omega$ at $\omega = 5$ rad/s.
:::find
What two elements realise it, and their values.
:::step Negative imaginary part
capacitive
:::step $C = 1/(\omega|X|) = 1/(5\times0.667)$
$0.3$ F
:::answer
A 2.38 Ω resistor in series with a 0.3 F capacitor: **a resistor and a capacitor**.
```

## How the exam asks it

```remember
- Thevenin: $V_{oc}$ in series with $Z_{Th}$. Norton: $I_{sc}$ in parallel with $Z_{Th}$.
- $Z_{Th}$: switch off independent sources, look in from the load terminals; or $V_{oc}/I_{sc}$.
- AC: use complex impedances; $X < 0$ → R + C; $X > 0$ → R + L.
- Ideal voltage source: no Norton form; ideal current source: no Thevenin form.
```

```watchout
- Remove the load before finding $V_{oc}$ and $Z_{Th}$.
- Never add impedance magnitudes; add complex numbers.
```

**Typical GATE-style question:** A circuit gives 12 V on open circuit and 3 A on short circuit at its terminals. $R_{th}$ is (A) 36 Ω (B) 4 Ω (C) 0.25 Ω (D) 9 Ω. Answer: (B), $12/3$.
