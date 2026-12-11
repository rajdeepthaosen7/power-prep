To put a signal into a computer we only record its value at regular instants, like frames of a film. The big question is how often is often enough. Sample too slowly and a fast signal pretends to be a slow one, the way car wheels in a film seem to turn backwards. That fake is called aliasing, and the sampling theorem tells you exactly how fast you must sample to avoid it.

## Sampling

```definition
**Sampling:** taking the values of a continuous signal $x(t)$ at equal intervals $T_s$: $x[n] = x(nT_s)$. **Sampling frequency** $f_s = 1/T_s$.
```

Ideal sampling = multiplying $x(t)$ by an impulse train. In frequency, this **repeats the spectrum** of $x(t)$ at every multiple of $f_s$:

```formula
$$X_s(f) = f_s\sum_{k=-\infty}^{\infty}X(f - kf_s)$$
```

## Sampling theorem

```definition
**Sampling (Nyquist) theorem:** a signal band-limited to $f_{max}$ can be recovered exactly from its samples if
$$f_s \ge 2f_{max}$$
- **Nyquist rate** $= 2f_{max}$ (minimum sampling rate).
- **Nyquist interval** $= \dfrac{1}{2f_{max}}$.
Recovery: pass the samples through an ideal low-pass filter with cutoff between $f_{max}$ and $f_s - f_{max}$.
```

```example Nyquist rate of a sum
:::given
$x(t) = 3\cos(50\pi t) + 10\sin(300\pi t) - \cos(100\pi t)$.
:::find
Nyquist rate.
:::step Frequencies: $\omega/2\pi$
25 Hz, 150 Hz, 50 Hz
:::step $f_{max}$
150 Hz
:::step Nyquist rate $= 2f_{max}$
300 Hz
:::answer
**300 Hz.**
```

```example Nyquist rate of a product
:::given
$s(t) = \sin(500\pi t)\sin(700\pi t)$.
:::find
Nyquist rate.
:::step Individual frequencies
250 Hz and 350 Hz
:::step Product gives difference and sum
100 Hz and 600 Hz
:::step $2\times600$
1200 Hz
:::answer
**1200 Hz.**
```

```remember
- **Sum** of signals: $f_{max}$ = largest component.
- **Product:** $f_{max}$ = sum of the highest frequencies.
- **Squaring** a signal doubles its bandwidth.
- **Time compression** by $a$ multiplies the bandwidth by $a$.
```

![Sampling copies the spectrum at every multiple of fs](fig:ss6-alias)

## Aliasing

```definition
**Aliasing:** if $f_s < 2f_{max}$, the repeated spectra overlap. High frequencies then "fold" and appear as false low frequencies; the signal cannot be recovered.
A frequency $f$ sampled at $f_s$ appears at $|f - kf_s|$ (the nearest image in $0$ to $f_s/2$).
```

```example Aliased frequency
:::given
A 70 Hz tone sampled at 100 Hz.
:::find
Frequency seen after reconstruction (LPF at 50 Hz).
:::step Images at $|70 - 100|$
30 Hz
:::answer
**It appears as 30 Hz.**
```

Prevent aliasing with an **anti-aliasing (low-pass) filter** before the sampler, and by sampling above the Nyquist rate (with a **guard band**).

## Practical sampling

- **Natural sampling:** pulses of finite width follow the signal shape.
- **Flat-top sampling (sample-and-hold):** each pulse holds the sampled value; causes **aperture effect** (high-frequency droop as a $\text{sinc}$), corrected by an equalizer.

## How the exam asks it

```remember
- Nyquist rate = $2f_m$ (highest frequency); Nyquist interval = $1/(2f_m)$.
- For $x(t)$ squared or multiplied, the highest frequency adds up: $x^2(t)$ has $2f_m$.
- A sampled sinusoid of frequency $f$ looks like $|f - kf_s|$ (alias).
- Anti-aliasing filter: low-pass before the sampler.
```

**Typical GATE-style question:** The Nyquist rate for x(t) = 5 cos(400πt) + 3 sin(1000πt) is (A) 400 Hz (B) 500 Hz (C) 1000 Hz (D) 1400 Hz. Answer: (C), because the highest frequency is 500 Hz.
