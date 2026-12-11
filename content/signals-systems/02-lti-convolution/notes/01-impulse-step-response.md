Hit a bell once with a hammer and listen: that ring is the bell's impulse response, and it tells you everything about the bell. An LTI system works the same way. Know how it responds to one sharp kick δ(t), and you can work out its response to any input, because any input is just a string of little kicks. This note finds that response; the next one adds the kicks up.

## What is an LTI system?

```definition
- **Linear:** obeys superposition — if $x_1 \to y_1$ and $x_2 \to y_2$, then $ax_1 + bx_2 \to ay_1 + by_2$.
- **Time-invariant:** a delayed input gives an equally delayed output — if $x(t) \to y(t)$, then $x(t - t_0) \to y(t - t_0)$.
A system that is both is an **LTI system**. It is completely described by one signal: its **impulse response** $h(t)$ (or $h[n]$).
```

## Impulse response

```definition
**Impulse response** $h(t)$: the output when the input is the unit impulse $\delta(t)$ and the system starts at rest (zero initial conditions).
```

Why is it enough? Any input can be written as a sum of shifted, scaled impulses. By linearity and time invariance, the output is the same sum of shifted, scaled impulse responses. That sum is the **convolution** (topic 2).

```formula
Discrete time: $$y[n] = \sum_{k} h[k]\,x[n - k]$$
So if $h[0] = h[1] = h[2] = 1$ (zero elsewhere): $y[n] = x[n] + x[n - 1] + x[n - 2]$ (a moving sum).
```

## Step response

```formula
Step response $s(t)$ = output for input $u(t)$:
$$s(t) = \int_{-\infty}^{t}h(\tau)\,d\tau, \qquad h(t) = \frac{ds(t)}{dt}$$
Discrete time: $s[n] = \sum_{k=-\infty}^{n}h[k]$, $h[n] = s[n] - s[n - 1]$.
```

```example Step response from impulses
:::given
$h(t) = \delta(t - 1) + \delta(t - 3)$.
:::find
Step response at $t = 2$.
:::step Integrate $h$: each impulse becomes a step
$s(t) = u(t - 1) + u(t - 3)$
:::step At $t = 2$
$1 + 0 = 1$
:::answer
**$s(2) = 1$.**
```

## Impulse response from a differential equation

Take the Laplace transform with zero initial conditions and put $X(s) = 1$.

```example First-order system
:::given
$\dfrac{dy}{dt} + y = \delta(t)$, zero initial condition.
:::find
$y(t)$.
:::step Laplace transform
$sY + Y = 1$
:::step Solve
$Y = \dfrac{1}{s + 1}$
:::step Inverse transform
$y(t) = e^{-t}u(t)$
:::answer
**$e^{-t}u(t)$** — this is the impulse response of $H(s) = \dfrac{1}{s+1}$.
```

## Eigenfunctions: exponentials pass through unchanged

```definition
A signal is an **eigenfunction** of a system if the output is the **same signal times a constant**: $x(t) \to kx(t)$. The constant $k$ is the eigenvalue.
For every LTI system, $e^{st}$ (with complex $s$) is an eigenfunction:
$$e^{st} \to H(s)\,e^{st}$$
```

```remember
- An LTI system **never creates new frequencies**. A sinusoid in gives a sinusoid of the **same frequency** out; only amplitude and phase change.
- $e^{-\alpha t}\sin\omega t$ (a complex exponential pair) comes out as $Ke^{-\alpha t}\sin(\omega t + \phi)$ — same $\alpha$, same $\omega$.
- $\sin\omega t \to |H(j\omega)|\sin(\omega t + \angle H(j\omega))$ in steady state.
```

## How the exam asks it

```remember
- Impulse response $h(t)$ fully describes an LTI system; $H(s) = \mathcal{L}\{h(t)\}$.
- Step response $s(t) = \int h\,dt$, so $h(t) = ds/dt$.
- $e^{st}$ is an eigenfunction: output = $H(s)\,e^{st}$.
- From $y' + ay = x$: $h(t) = e^{-at}u(t)$.
```

**Typical GATE-style question:** The step response of an LTI system is (1 − e^{−2t})u(t). Its impulse response is (A) e^{−2t}u(t) (B) 2e^{−2t}u(t) (C) (1 − e^{−2t})u(t) (D) δ(t). Answer: (B)
