A PT is the voltage version of the same trick. It sits across the line like a voltmeter and steps, say, 33 kV down to 110 V, so ordinary 110 V meters and relays can watch the line safely. Because the meters across it draw almost no current, it runs nearly open-circuited, which is exactly the opposite of a CT.

## Potential transformer (PT)

A PT is basically a small, very accurate step-down transformer. Its primary is connected **across** (in parallel with) the line, and the secondary (110 V) feeds voltmeters, wattmeter pressure coils and relay voltage coils, which are all **high-impedance** loads.

```formula
$$\frac{V_1}{V_2} \approx \frac{N_1}{N_2}, \qquad \text{line voltage} = \text{meter reading}\times K_n$$
```

```remember
- A PT works almost at **no load** (high-impedance burden), so the secondary is nearly an open circuit.
- Like an ordinary transformer, its **primary current depends on the secondary burden**.
- The secondary must **never be short-circuited**: that would draw a very large current and burn the winding. (Opposite to a CT.)
- One end of the secondary is earthed for safety.
- Above about 66 kV, **capacitive voltage transformers (CVT)** are used (a capacitor divider + small transformer) — cheaper, and the capacitors also serve for carrier communication.
```

## Errors of a PT

Because of the winding resistance and leakage reactance, the secondary voltage is not exactly $V_1/n$ and not exactly in phase.

```formula
- **Ratio error** $= \dfrac{K_n - R}{R}\times100\%$
- **Phase angle error:** angle between $V_1$ and the reversed $V_2$.
Errors grow with burden, so a PT is rated for a maximum VA burden for its accuracy class.
```

## CT versus PT

| Point | CT | PT |
|---|---|---|
| Connection of primary | **series** with line | **parallel** (across line) |
| Primary current set by | line load | secondary burden |
| Secondary rating | 5 A or 1 A | 110 V |
| Normal condition of secondary | nearly **short-circuited** (low-impedance burden) | nearly **open-circuited** (high-impedance burden) |
| Dangerous condition | **open** secondary | **short-circuited** secondary |
| Core flux | small in normal use | almost constant (like a power transformer) |

```example Using both with a wattmeter
:::given
A wattmeter is connected through a 100/5 A CT and an 11000/110 V PT. It reads 400 W.
:::find
Power in the line (ignoring errors).
:::step CT ratio
$20$
:::step PT ratio
$100$
:::step Multiplier $= 20\times100$
$2000$
:::step Power $= 400\times2000$
$800\,000$ W
:::answer
**800 kW.**
```

## How the exam asks it

```remember
- PT: primary **across** the line, secondary **110 V**, works nearly **open-circuited**.
- **Never short** a PT secondary (opposite of a CT).
- Line voltage = reading × nominal ratio.
- Power reading through a CT and a PT: multiply by **both** ratios.
```

**Typical GATE-style question:** A wattmeter is fed through a 100/5 A CT and a 11000/110 V PT and reads 400 W. The actual power is (A) 8 kW (B) 80 kW (C) 800 kW (D) 40 kW. Answer: (C), because 400 × 20 × 100 = 800 kW.
