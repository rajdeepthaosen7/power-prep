## Thevenin's theorem

```definition
Any linear two-terminal network, seen from terminals a–b, can be replaced by **one voltage source $V_{Th}$ in series with one impedance $Z_{Th}$**.
- $V_{Th}$ = open-circuit voltage across a–b ($V_{oc}$).
- $Z_{Th}$ = impedance seen into a–b with all **independent** sources switched off (voltage sources shorted, current sources opened).
```

## Norton's theorem

```definition
The same network can be replaced by **one current source $I_N$ in parallel with one impedance $Z_N$**.
- $I_N$ = short-circuit current through a–b ($I_{sc}$).
- $Z_N = Z_{Th}$.
```

```formula
$$V_{Th} = I_N\,Z_{Th}, \qquad Z_{Th} = \frac{V_{oc}}{I_{sc}}$$
```

```example Thevenin with two resistors
:::given
12 V source, 4 Ω in series, then 12 Ω across terminals a–b.
:::find
$V_{Th}$ and $R_{Th}$.
:::step Open-circuit voltage by divider
$V_{Th} = 12\times\dfrac{12}{4+12}$
:::step Divide
$12\times0.75 = 9$ V
:::step Short the source: 4 Ω ∥ 12 Ω
$\dfrac{4\times12}{16} = 3\ \Omega$
:::answer
$V_{Th} = 9$ V, $R_{Th} = 3\ \Omega$. Check: $I_{sc} = 12/4 = 3$ A, and $9/3 = 3\ \Omega$ ✓.
```

## With dependent sources

A dependent source cannot be switched off, so $Z_{Th}$ is found in one of two ways:
1. **$V_{oc}/I_{sc}$**: find both with the dependent source in place.
2. **Test source**: switch off only the independent sources, apply a test voltage $V_t$ (or current) at a–b, find $I_t$; $Z_{Th} = V_t/I_t$.

```remember
- If the network has **only dependent sources** (no independent source), $V_{Th} = 0$ and the network is just an impedance, which may even be **negative**.
- A current-controlled voltage source $v = kI_x$ in series with the terminal behaves like a resistance $k$ when $I_x$ is the terminal current.
```

## AC Thevenin impedance

With AC sources, $Z_{Th}$ is a complex number. Add impedances as **phasors** (real parts and imaginary parts separately), never by magnitude.

```example Conjugate pair in parallel
:::given
Source shorted; $Z_1 = 10\angle-60^\circ$ and $Z_2 = 10\angle60^\circ$ in parallel; $Z_3 = 50\angle53.13^\circ$ in series to the terminal.
:::find
$Z_{Th}$.
:::step $Z_1 + Z_2$: imaginary parts cancel ($10\cos60^\circ = 5$ each)
$5 + 5 = 10\ \Omega$
:::step $Z_1Z_2$: magnitudes multiply, angles add
$100\angle0^\circ$
:::step Parallel
$100/10 = 10\ \Omega$
:::step $Z_3$ in rectangular form (3-4-5 triangle)
$30 + j40$
:::step Add
$40 + j40$
:::answer
$56.6\angle45^\circ\ \Omega$.
```

```remember
- At one frequency, $Z = R - jX$ is realised by **one resistor and one capacitor** in series ($X = 1/\omega C$); $R + jX$ by a resistor and an inductor. "Minimal realisation" means no extra elements.
- At $\omega = 5$ rad/s, $X_C = 0.667\ \Omega$ means $C = 1/(5\times0.667) = 0.3$ F.
```

```remember
- Thevenin ↔ Norton is just **source transformation**.
- Norton's equivalent = **current source in parallel with an impedance**; Thevenin's = voltage source in series with an impedance.
- An ideal voltage source has no Norton equivalent ($Z = 0$); an ideal current source has no Thevenin equivalent ($Z = \infty$).
```

```watchout
- When finding $R_{Th}$, look in **from the load terminals** with the load removed.
- Never switch off a dependent source.
```
