## Properties of the Fourier transform

As with Laplace, we use properties instead of integrating every time.

```formula
| Property | $x(t)$ | $X(\omega)$ |
|---|---|---|
| Linearity | $ax_1 + bx_2$ | $aX_1 + bX_2$ |
| Time shift | $x(t - t_0)$ | $e^{-j\omega t_0}X(\omega)$ (only the phase changes) |
| Frequency shift | $e^{j\omega_0t}x(t)$ | $X(\omega - \omega_0)$ |
| **Modulation** | $x(t)\cos\omega_0t$ | $\tfrac12[X(\omega - \omega_0) + X(\omega + \omega_0)]$ |
| **Time scaling** | $x(at)$ | $\dfrac{1}{\vert a\vert }X\left(\dfrac\omega a\right)$ |
| Time reversal | $x(-t)$ | $X(-\omega)$ |
| Differentiation | $\dfrac{dx}{dt}$ | $j\omega X(\omega)$ |
| Multiply by $t$ | $t\,x(t)$ | $j\dfrac{dX}{d\omega}$ |
| **Convolution** | $x_1 * x_2$ | $X_1X_2$ |
| Multiplication | $x_1x_2$ | $\dfrac{1}{2\pi}X_1 * X_2$ |
| Parseval | $\int\vert x\vert ^2dt$ | $\dfrac{1}{2\pi}\int\vert X\vert ^2d\omega$ |
```

## Symmetry of the spectrum

```formula
| $x(t)$ | $X(\omega)$ |
|---|---|
| real | $X(-\omega) = X^*(\omega)$: $\vert X\vert $ even, phase odd |
| real and **even** | **real and even** |
| real and **odd** | **imaginary and odd** |
```

```example Odd real pulse pair
:::given
$f(t) = +\tfrac12$ for $0 < t < T/2$, $-\tfrac12$ for $-T/2 < t < 0$.
:::find
Nature of $F(\omega)$.
:::step Real, and $f(-t) = -f(t)$
real and odd
:::answer
$F(\omega)$ is **imaginary and odd**.
```

## Time scaling

```example Scaled pulses convolved
:::given
$x(t)$ = rect of height 1 on $|t| < 1$, $X(\omega) = \dfrac{2\sin\omega}{\omega}$. Find the transform of $y = x(2t) * x(t/2)$.
:::find
$Y(\omega)$.
:::step $x(2t)$: $\frac12X(\omega/2) = \frac12\cdot\dfrac{2\sin(\omega/2)}{\omega/2}$
$\dfrac{2\sin(\omega/2)}{\omega}$
:::step $x(t/2)$: $2X(2\omega) = 2\cdot\dfrac{2\sin2\omega}{2\omega}$
$\dfrac{2\sin2\omega}{\omega}$
:::step Convolution → product
$\dfrac{4}{\omega^2}\sin\dfrac\omega2\sin2\omega$
:::answer
$Y(\omega) = \dfrac{4}{\omega^2}\sin\left(\dfrac\omega2\right)\sin(2\omega)$.
```

## Modulation: shifting a spectrum

Multiplying a signal by $\cos\omega_0t$ copies its spectrum to $+\omega_0$ and $-\omega_0$ (each at half height).

```example Highest frequency after modulation
:::given
A signal band-limited to 5 kHz is multiplied by $\cos(2000\pi t)$ (1 kHz).
:::find
Maximum frequency in the product.
:::step Spectrum moves by ±1 kHz
band now from 0 to $5 + 1$ kHz
:::answer
6 kHz.
```

## Derivatives in frequency

$t\,x(t) \leftrightarrow j\,dX/d\omega$. So $\dfrac{dX}{d\omega}(0) = -j\int t\,x(t)\,dt$: for an **even** $x(t)$, $\int t\,x(t)\,dt = 0$, hence the slope of $X(\omega)$ at $\omega = 0$ is **zero**.

## How the exam asks it

```remember
- Delay → phase factor $e^{-j\omega t_0}$; magnitude unchanged.
- $x(at) \leftrightarrow \frac1{|a|}X(\omega/a)$: compress in time → expand in frequency.
- Modulation by $\cos\omega_0t$ → spectrum copies at $\pm\omega_0$.
- Real even ↔ real even; real odd ↔ imaginary odd.
- Convolution ↔ product.
```

```watchout
- Don't forget $\frac{1}{|a|}$ in scaling.
```

**Typical GATE-style question:** If x(t) has Fourier transform X(f), then x(t − t₀) has transform (A) X(f − t₀) (B) X(f)e^{−j2πft₀} (C) X(f)e^{j2πft₀} (D) X(f)/t₀. Answer: (B)
