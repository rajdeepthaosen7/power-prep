When the three phase loads are not equal, the neat √3 rules break. The neutral starts carrying current, or, with no neutral, the star point shifts. The way out is to go back to basics: KCL at the star point and one phase at a time.

## Unbalanced loads

When the three load impedances are not equal, per-phase shortcuts fail.

```remember
- **Four-wire star (with neutral):** each phase is independent: $I_a = V_{an}/Z_a$ etc.; the neutral carries $I_n = I_a + I_b + I_c$.
- **Three-wire star (no neutral):** the load star point floats. Find the **neutral shift voltage** (Millman's theorem):
$$V_{n'n} = \frac{V_{an}Y_a + V_{bn}Y_b + V_{cn}Y_c}{Y_a + Y_b + Y_c}$$
Then $V_{an'} = V_{an} - V_{n'n}$, etc. The shift is zero only if $V_{an}Y_a + V_{bn}Y_b + V_{cn}Y_c = 0$.
- **Delta loads:** each phase still sees its line voltage: $I_{ab} = V_{ab}/Z_{ab}$; line currents by KCL.
```

```example Neutral shift
:::given
Phase voltages 100 V (ABC); $Z_a = 10$ Ω, $Z_b = 10$ Ω, $Z_c = \infty$ (phase c open), no neutral.
:::find
Voltage across $Z_a$.
:::step With c open, $Z_a$ and $Z_b$ are in series across $V_{ab}$
$|V_{ab}| = 173.2$ V
:::step Equal impedances share it equally
$86.6$ V each
:::answer
**86.6 V** (not 100 V): the load star point has shifted.
```

## Polyphase systems in general

```formula
An $n$-phase balanced system has $n$ voltages displaced by $360^\circ/n$ (except **two-phase**, which uses 90°).
Balanced two-phase currents: $I_m\sin\omega t$ and $I_m\cos\omega t$ — 90° apart.
```

```example Two-phase three-wire power
:::given
Phase a: $v = 220\sin\omega t$, $i = 10\sin\omega t$. Phase b: $v = 220\cos\omega t$, $i = 10\cos\omega t$.
:::find
Total instantaneous power.
:::step $p = 2200\sin^2\omega t + 2200\cos^2\omega t$
$2200(\sin^2 + \cos^2)$
:::answer
**2200 W, constant** — a balanced polyphase system gives smooth power.
```

## Power measurement summary

| System | Wattmeters needed |
|---|---|
| 3-phase, 4-wire (any load) | 3 |
| 3-phase, 3-wire (any load) | 2 (Blondel's theorem: $n - 1$ for $n$ wires) |
| Balanced 3-phase (with neutral available) | 1 (× 3) |

## How the exam asks it

```remember
- Unbalanced star with neutral: each phase is separate; $I_N = I_R + I_Y + I_B$.
- Without neutral: find the neutral shift voltage first.
- Wattmeters needed $= $ wires $- 1$ (Blondel).
```

**Typical GATE-style question:** To measure power in a three-phase four-wire unbalanced system, the minimum number of wattmeters is (A) 1 (B) 2 (C) 3 (D) 4. Answer: (C).
