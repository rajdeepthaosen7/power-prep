## Why properties matter

Nobody integrates $\int f(t)e^{-st}dt$ for every new signal. Instead we build new transforms from the table of topic 1 using a handful of **properties**. Learn each by what it means in words.

```formula
| Property | Time domain | $s$ domain | In words |
|---|---|---|---|
| Linearity | $af(t) + bg(t)$ | $aF(s) + bG(s)$ | transform each part |
| **Time shift** | $f(t - T)\,u(t - T)$ | $e^{-sT}F(s)$ | delay by $T$ → multiply by $e^{-sT}$ |
| **Frequency shift** | $e^{-at}f(t)$ | $F(s + a)$ | multiply by $e^{-at}$ → replace $s$ by $s + a$ |
| Time scaling | $f(at)$ | $\dfrac1aF\left(\dfrac sa\right)$ | |
| **Differentiation** | $f'(t)$ | $sF(s) - f(0^-)$ | differentiate → multiply by $s$ |
| Second derivative | $f''(t)$ | $s^2F(s) - sf(0^-) - f'(0^-)$ | |
| **Integration** | $\int_0^t f(\tau)d\tau$ | $\dfrac{F(s)}{s}$ | integrate → divide by $s$ |
| **Multiply by $t$** | $t\,f(t)$ | $-\dfrac{dF(s)}{ds}$ | |
| **Convolution** | $f(t) * g(t)$ | $F(s)\,G(s)$ | the key to system analysis |
```

## Frequency shift

```example A growing sinusoid
:::given
$f(t) = e^{2t}\sin5t\,u(t)$.
:::find
$F(s)$.
:::step Start from $\sin5t$
$\dfrac{5}{s^2 + 25}$
:::step Multiplying by $e^{+2t}$ means $a = -2$: replace $s$ by $s - 2$
$\dfrac{5}{(s-2)^2 + 25}$
:::answer
$\dfrac{5}{(s-2)^2 + 25}$. (Watch the sign: $e^{+2t}$ → $s - 2$.)
```

## Time shift

```example A delayed ramp
:::given
$f(t) = (t - 2)\,u(t - 2)$.
:::find
$F(s)$.
:::step The ramp $t\,u(t)$
$\dfrac{1}{s^2}$
:::step Delay by 2
$\dfrac{e^{-2s}}{s^2}$
:::answer
$\dfrac{e^{-2s}}{s^2}$.
```

## Differentiation

```example Use the derivative instead of integrating
:::given
$\mathcal L\{2\sqrt{t/\pi}\} = s^{-3/2}$.
:::find
$\mathcal L\{1/\sqrt{\pi t}\}$.
:::step Notice: $\dfrac{d}{dt}\left(2\sqrt{t/\pi}\right) = 2\cdot\dfrac{1}{2\sqrt{\pi t}}$
$\dfrac{1}{\sqrt{\pi t}}$
:::step Differentiation rule with $f(0) = 0$
$s\cdot s^{-3/2}$
:::answer
$s^{-1/2}$.
```

## Multiplication by $t$

```example t times a function
:::given
$\mathcal L\{f\} = \dfrac{1}{s^2 + s + 1}$.
:::find
$\mathcal L\{t\,f(t)\}$.
:::step Rule: $-\dfrac{dF}{ds}$
derivative of $(s^2+s+1)^{-1}$
:::step Chain rule
$-(s^2+s+1)^{-2}(2s+1)$
:::step Minus sign in front
$\dfrac{2s+1}{(s^2+s+1)^2}$
:::answer
$\dfrac{2s+1}{(s^2+s+1)^2}$.
```

Check the table with this rule: $\mathcal L\{te^{-at}\} = -\dfrac{d}{ds}\dfrac{1}{s+a} = \dfrac{1}{(s+a)^2}$ ✓.

## Convolution

The output of an LTI system is the **convolution** of the input with the impulse response: $y = x * h$. In the $s$ domain this becomes a product:

```formula
$$Y(s) = X(s)\,H(s)$$
```

This one line is why the Laplace transform is the main tool of system analysis (topic 5).

## How the exam asks it

```remember
- Delay $T$ → $e^{-sT}$. Multiply by $e^{-at}$ → $F(s+a)$.
- $d/dt$ → $s$ (minus initial value). $\int$ → $1/s$.
- $t\,f(t)$ → $-dF/ds$.
- Convolution → product.
```

```watchout
- Time shift needs the **whole** function shifted: $f(t-T)u(t-T)$, not $f(t)u(t-T)$.
- Frequency shift sign: $e^{-at}$ → $s + a$; $e^{+at}$ → $s - a$.
```

**Typical GATE-style question:** The Laplace transform of t·e^{−2t}u(t) is (A) 1/(s + 2) (B) 1/(s + 2)² (C) 2/(s + 2)² (D) s/(s + 2)². Answer: (B)
