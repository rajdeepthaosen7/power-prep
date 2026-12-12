An ideal transformer is two perfectly coupled coils with no losses. It changes voltage up and current down by the same ratio, so the power stays the same. Seen from the primary, a load on the secondary looks bigger or smaller by the square of the turns ratio.

## Ideal transformer

```definition
**Ideal transformer:** perfect coupling ($k = 1$), no losses, infinite inductances. Turns ratio $n = N_1 : N_2$.
$$\frac{V_1}{V_2} = \frac{N_1}{N_2} = n, \qquad \frac{I_1}{I_2} = \frac{N_2}{N_1} = \frac1n$$
```

## Impedance reflection

```formula
A load $Z_L$ on the secondary looks, from the primary, like
$$Z_{in} = n^2Z_L = \left(\frac{N_1}{N_2}\right)^2Z_L$$
Every impedance moves across the transformer multiplied by (turns ratio)² towards the side with more turns.
```

```example Matching a speaker
:::given
An 8 Ω speaker must look like 800 Ω to an amplifier.
:::find
Turns ratio.
:::step $n^2 = 800/8$
$100$
:::step $n = \sqrt{100}$
$10$
:::answer
**$N_1 : N_2 = 10 : 1$** — this gives maximum power transfer (impedance matching).
```

```remember
- An ideal transformer transfers power without loss: $V_1I_1 = V_2I_2$.
- With the dots at the same ends, primary and secondary voltages are in phase.
- To make an input look purely resistive at some frequency, reflect each L and C and pick the turns so the reactances cancel (resonance) and the resistance matches.
```

## How the exam asks it

```remember
- $V_1/V_2 = N_1/N_2 = a$; $I_1/I_2 = 1/a$.
- Load seen from primary: $Z' = a^2Z_L$.
```

**Typical GATE-style question:** A 10 Ω load is on the secondary of an ideal 5:1 step-down transformer. The impedance seen from the primary is (A) 2 Ω (B) 50 Ω (C) 250 Ω (D) 0.4 Ω. Answer: (C), $25 \times 10$.
