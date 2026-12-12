## Symmetry saves work

Before integrating, look at the shape of the wave. Symmetry tells you, without any calculation, which coefficients are zero.

## Even and odd symmetry

```definition
- **Even:** $x(-t) = x(t)$ (mirror image about the vertical axis). Example: $\cos t$, $|t|$.
- **Odd:** $x(-t) = -x(t)$ (rotation by 180° about the origin). Example: $\sin t$, $t$.
```

Since $\cos$ is even and $\sin$ is odd, and (even × odd) integrates to zero over a symmetric interval:

```formula
| Symmetry | $a_0$ | $a_n$ (cosine) | $b_n$ (sine) |
|---|---|---|---|
| Even | may be non-zero | present | **0** |
| Odd | **0** | **0** | present |
```

```remember
- **Even function → DC and cosine terms only (no sine terms).**
- **Odd function → sine terms only.**
- Shifting a wave up or down (adding DC) destroys odd symmetry but not the harmonic content: "odd after removing the DC" → $a_n = 0$.
```

## Half-wave symmetry

```definition
**Half-wave symmetry:** $x\left(t + \dfrac{T_0}{2}\right) = -x(t)$ — the second half-cycle is the first half-cycle turned upside down.
```

```remember
- Half-wave symmetry → **only odd harmonics** (1, 3, 5, …) and **no DC**.
- Most AC waveforms in power engineering (square waves, magnetising current, converter currents) have half-wave symmetry, so they have no even harmonics.
```

## Combinations

```formula
| Symmetry | Terms present |
|---|---|
| Even + half-wave | odd-harmonic cosines only |
| Odd + half-wave | odd-harmonic sines only (e.g. square wave about $t = 0$) |
| None | everything |
```

```example Reading a wave
:::given
A square wave that is $+1$ for $-T/4 < t < T/4$ and $-1$ for the rest of the period.
:::find
Which terms are present?
:::step Mirror about $t = 0$
even → no sines
:::step Second half = first half inverted
half-wave → odd harmonics only, no DC
:::answer
Only $a_n$ for odd $n$: $x = \dfrac4\pi\left(\cos\omega_0t - \dfrac13\cos3\omega_0t + \dfrac15\cos5\omega_0t - \cdots\right)$.
```

```example Square wave shifted to 0 and 2
:::given
$x(t) = 2$ for half a period and $0$ for the other half.
:::find
DC and harmonics.
:::step Average
$a_0 = 1$
:::step Remove DC: left with a ±1 square wave
odd harmonics only, amplitude $4/n\pi$
:::answer
$x = 1 + \dfrac4\pi(\sin\omega_0t + \tfrac13\sin3\omega_0t + \cdots)$ (time origin at a rising edge). The second harmonic is zero.
```

## How the exam asks it

```remember
- Even → no sines. Odd → no DC, no cosines.
- Half-wave symmetry → only odd harmonics, no DC.
- Look at the wave after removing its DC.
```

```watchout
- "Even function" (symmetry) is not the same as "even harmonics".
```

**Typical GATE-style question:** A periodic signal with half-wave symmetry, x(t ± T/2) = −x(t), contains (A) only odd harmonics (B) only even harmonics (C) only cosine terms (D) a dc term. Answer: (A)
