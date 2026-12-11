Once a signal is a list of samples, its spectrum is found with the discrete-time Fourier transform. The one big difference from the continuous case: the spectrum of a sampled signal always repeats every 2π, so you only ever need to look at one stretch, from −π to π.

## Discrete-time Fourier transform

```formula
$$X(e^{j\omega}) = \sum_{n=-\infty}^{\infty}x[n]e^{-j\omega n}, \qquad x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\omega})e^{j\omega n}d\omega$$
It exists if $\sum|x[n]| < \infty$ (or the ROC of $X(z)$ includes the unit circle): $X(e^{j\omega}) = X(z)|_{z = e^{j\omega}}$.
```

```remember
- The DTFT is **periodic with period $2\pi$** (because $e^{-j(\omega + 2\pi)n} = e^{-j\omega n}$).
- $\omega = 0$ is the lowest frequency; $\omega = \pi$ is the **highest** frequency a discrete signal can have.
- Digital frequency and analog frequency: $\omega = 2\pi f/f_s$.
```

## Frequency response of simple systems

```example Two-point averager
:::given
$h[n] = \{1, 1\}$ at $n = 0, 1$.
:::find
Magnitude response.
:::step $H(e^{j\omega}) = 1 + e^{-j\omega}$; take $e^{-j\omega/2}$ out
$e^{-j\omega/2}(e^{j\omega/2} + e^{-j\omega/2})$
:::step
$2\cos(\omega/2)\,e^{-j\omega/2}$
:::step $|H|$
$2|\cos(\omega/2)|$: 2 at $\omega = 0$, 0 at $\omega = \pi$
:::answer
**Cosine-shaped low-pass**, with linear phase $-\omega/2$.
```

```remember
- $\{1, -1\}$ (difference) → $2|\sin(\omega/2)|$: **high-pass**.
- Poles near $z = 1$ (and zeros near $z = -1$) → **low-pass**; poles near $z = -1$ → **high-pass**; poles near $e^{\pm j\omega_0}$ → **band-pass** around $\omega_0$.
```

## Key DTFT pairs and properties

```formula
- $\delta[n] \leftrightarrow 1$; $\delta[n - k] \leftrightarrow e^{-j\omega k}$
- $a^nu[n] \leftrightarrow \dfrac{1}{1 - ae^{-j\omega}}$, $|a| < 1$
- Convolution ↔ product; time shift ↔ linear phase; $x[-n] \leftrightarrow X(e^{-j\omega})$
- Parseval: $\sum|x[n]|^2 = \dfrac{1}{2\pi}\int_{-\pi}^{\pi}|X(e^{j\omega})|^2d\omega$
```

## DFT in brief

The **DFT** takes $N$ samples of one period of the DTFT: $X[k] = \sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N}$. The **FFT** computes it in $\frac N2\log_2N$ complex multiplications instead of $N^2$.

## How the exam asks it

```remember
- DTFT $X(e^{j\omega})$ is periodic with period $2\pi$.
- $a^n u[n] \leftrightarrow \dfrac{1}{1 - ae^{-j\omega}}$ for $|a| < 1$.
- An N-point DFT samples the DTFT at N equally spaced frequencies; frequency spacing $f_s/N$.
- Direct DFT needs about $N^2$ multiplications; FFT about $(N/2)\log_2 N$.
```

**Typical GATE-style question:** The DTFT of any discrete-time sequence is periodic with period (A) π (B) 2π (C) N (D) 1. Answer: (B)
