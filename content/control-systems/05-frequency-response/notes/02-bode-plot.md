Multiplying many factors together is hard work. Adding straight lines is easy. A Bode plot turns the first job into the second: on a log scale every factor of the transfer function becomes a straight line, and you just add the lines.

So learn the few building blocks below, place each one at its corner frequency, and add up the slopes as you move right. Every pole bends the line down by another 20 dB per decade.

## Why Bode plots?

A Bode plot is two graphs against $\log\omega$:
- **magnitude** in decibels: $20\log_{10}|G(j\omega)|$;
- **phase** in degrees.

Because logs turn products into sums, the plot of $G = G_1G_2G_3\ldots$ is just the **sum** of simple straight-line pieces.

```remember
- Decade = factor of 10 in frequency; octave = factor of 2.
- $-20$ dB/decade $= -6$ dB/octave.
- $20\log2 = 6$ dB, $20\log10 = 20$ dB, $20\log\sqrt2 = 3$ dB.
```

## The building blocks

| Factor | Magnitude (asymptote) | Phase |
|---|---|---|
| Constant $K$ | flat at $20\log K$ | 0° (or −180° if $K < 0$) |
| Pole at origin $1/s$ | line of **−20 dB/dec**, 0 dB at $\omega = 1$ | **−90°** |
| Zero at origin $s$ | **+20 dB/dec** | +90° |
| Simple pole $\dfrac{1}{1 + s/a}$ | 0 dB up to $a$, then **−20 dB/dec** | 0 → −90°, −45° at $\omega = a$ |
| Simple zero $1 + s/a$ | 0 dB up to $a$, then **+20 dB/dec** | 0 → +90° |
| Quadratic pole (ω$_n$, ζ) | 0 dB up to $\omega_n$, then **−40 dB/dec**; a peak if ζ is small | 0 → −180°, −90° at $\omega_n$ |

```formula
Error of the asymptote for a simple pole: **−3 dB at the corner**, −1 dB one octave either side.
High-frequency slope $= -20(n - m)$ dB/decade for $n$ poles and $m$ zeros.
High-frequency phase (minimum phase) $= -90^\circ(n - m)$.
```

```example Slope of a 4th-order system
:::given
A 4th-order all-pole system.
:::find
High-frequency slope.
:::step Each pole adds −20 dB/dec
$4\times(-20)$
:::answer
**−80 dB/decade.**
```

![Each corner bends the straight-line plot down by another 20 dB/decade](fig:ct5-bode)

## Drawing an asymptotic Bode plot

1. Write $G(j\omega)$ in **time-constant form**: $K\dfrac{(1 + s/z_1)\ldots}{s^N(1 + s/p_1)\ldots}$.
2. Start at low frequency: the line $\dfrac{K}{\omega^N}$ (slope $-20N$ dB/dec, passing through $20\log K$ at $\omega = 1$).
3. At each corner frequency change the slope: −20 for a pole, +20 for a zero (−40/+40 for quadratics).
4. Add the phases of all factors.

```example Plot from two points
:::given
A straight-line Bode magnitude with $32$ dB at 1 rad/s and $-8$ dB at 10 rad/s; phase always negative.
:::find
$G(s)$.
:::step Slope over one decade
$-8 - 32 = -40$ dB/dec → two poles at the origin
:::step At $\omega = 1$: $20\log K = 32$
$K = 10^{1.6} = 39.8$
:::answer
**$G(s) = \dfrac{39.8}{s^2}$.**
```

```example Reading a type-1 plot
:::given
$G(s) = \dfrac{100}{s(1 + s/10)}$.
:::find
Magnitude at $\omega = 1$, slopes, gain crossover (asymptotic).
:::step At $\omega = 1$ (below the corner): $20\log100$
$40$ dB, slope −20 dB/dec
:::step At $\omega = 10$ (corner): fall of 20 dB per decade
$20$ dB, slope becomes −40 dB/dec
:::step From 20 dB at 10 rad/s, falling 40 dB/dec, reaching 0 dB after half a decade
$\omega_{gc} = 10\times10^{0.5} = 31.6$ rad/s
:::answer
**40 dB at 1 rad/s; −20 then −40 dB/dec; gain crossover ≈ 31.6 rad/s.**
```

## Resonance peak in an RLC circuit

For a series RLC circuit with output across $C$, the transfer function is second-order. At $\omega_0 = 1/\sqrt{LC}$ the capacitor voltage is $Q$ times the input, so the Bode peak is about $20\log Q$.

```example Finding R from the peak
:::given
$L = 1$ mH, $C = 250$ µF, peak 26 dB at 2000 rad/s.
:::find
$R$.
:::step $26$ dB as a ratio
$Q = 10^{26/20} \approx 20$
:::step $Q = \omega_0L/R$ → $R = 2000\times10^{-3}/20$
$0.1$ Ω
:::answer
**R = 0.10 Ω.**
```

```watchout
A Bode magnitude plot that is **flat** with phase going to −180° is an **all-pass** with a RHP zero (non-minimum phase). The magnitude alone cannot tell you the phase for such systems.
```

## How the exam asks it

```remember
- $1/s$: −20 dB/dec through 0 dB at $\omega = 1$; phase −90°.
- Each simple pole: −20 dB/dec after its corner, −45° at the corner, −3 dB error there.
- Final slope $= -20(n - m)$ dB/dec; final phase $= -90^\circ(n - m)$ (minimum phase).
- Read $K$ from the low-frequency line: for type 1, the line meets 0 dB at $\omega = K$.
```

**Typical GATE-style question:** The asymptotic Bode magnitude of a system falls at −20 dB/decade, then −40, then −60. With no zeros, the system has (A) 1 pole (B) 2 poles (C) 3 poles (D) 3 poles and 1 zero. Answer: (C).
