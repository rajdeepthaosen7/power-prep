## Why control engineers use the Laplace transform

A control system is described by **differential equations**: a motor's speed obeys $J\frac{d\omega}{dt} + B\omega = T$, a circuit's current obeys $L\frac{di}{dt} + Ri = v$. Solving such equations every time is slow. The **Laplace transform** turns differentiation into multiplication by $s$, so a differential equation becomes an **algebraic** equation that we can rearrange like ordinary fractions. This topic gives only the toolkit this chapter needs; the full theory is in Signals & Systems.

```definition
The **Laplace transform** of a signal $f(t)$ that starts at $t = 0$ is
$$F(s) = \mathcal{L}\{f(t)\} = \int_0^{\infty} f(t)\,e^{-st}\,dt$$
$s$ is a complex variable, $s = \sigma + j\omega$, measured in "per second" (s⁻¹). Capital letters are used for transforms: $f(t) \leftrightarrow F(s)$, $c(t) \leftrightarrow C(s)$.
```

## Standard pairs

```formula
| $f(t)$ (for $t \ge 0$) | $F(s)$ |
|---|---|
| unit impulse $\delta(t)$ | $1$ |
| unit step $u(t)$ (or 1) | $\dfrac{1}{s}$ |
| unit ramp $t$ | $\dfrac{1}{s^2}$ |
| $\dfrac{t^n}{n!}$ | $\dfrac{1}{s^{n+1}}$ |
| $e^{-at}$ | $\dfrac{1}{s + a}$ |
| $t\,e^{-at}$ | $\dfrac{1}{(s + a)^2}$ |
| $\sin\omega t$ | $\dfrac{\omega}{s^2 + \omega^2}$ |
| $\cos\omega t$ | $\dfrac{s}{s^2 + \omega^2}$ |
| $e^{-at}\sin\omega t$ | $\dfrac{\omega}{(s + a)^2 + \omega^2}$ |
| $e^{-at}\cos\omega t$ | $\dfrac{s + a}{(s + a)^2 + \omega^2}$ |
```

**Pattern:** multiplying by $e^{-at}$ in time replaces $s$ by $s + a$ (compare the sine and the damped sine).

## Properties we need

```remember
1. **Linearity:** $\mathcal{L}\{a f + b g\} = aF(s) + bG(s)$.
2. **Derivative:** $\mathcal{L}\left\{\dfrac{df}{dt}\right\} = sF(s) - f(0)$; with zero initial value simply $sF(s)$. A second derivative gives $s^2F(s)$ (zero initial conditions).
3. **Integral:** $\mathcal{L}\left\{\int_0^t f\,d\tau\right\} = \dfrac{F(s)}{s}$. So $\dfrac{1}{s}$ in a block diagram is an **integrator**.
4. **Delay:** $\mathcal{L}\{f(t - T)u(t - T)\} = e^{-sT}F(s)$.
5. **Final value theorem:** $\displaystyle f(\infty) = \lim_{s \to 0} sF(s)$, valid only if $f(t)$ settles to a final value (all poles of $sF(s)$ in the left half of the s-plane).
6. **Initial value theorem:** $\displaystyle f(0^+) = \lim_{s \to \infty} sF(s)$.
```

```example Worked example 1: a differential equation becomes algebra
A system obeys $\dfrac{dy}{dt} + 3y = 6x$, starting from rest. Write the equation in the s-domain and find $Y(s)$ when $x$ is a unit step.
:::given $y' + 3y = 6x$, zero initial value, $x = u(t)$
:::find $Y(s)$
:::step Transform each term (derivative → multiply by $s$). $\fx{\mathcal{L}\{y'\} = sY}$
$sY(s) + 3Y(s) = 6X(s)$
:::step Take $Y$ out as a common factor.
$(s + 3)Y(s) = 6X(s)$
$Y(s) = \dfrac{6}{s + 3}X(s)$
:::step Unit step: $X(s) = 1/s$.
$Y(s) = \dfrac{6}{s(s + 3)}$
:::step Final value check. $\fx{y(\infty) = \lim_{s\to0} sY(s)}$
$s \times \dfrac{6}{s(s + 3)} = \dfrac{6}{s + 3} \to \dfrac{6}{3} = 2$
:::answer $\ans{Y(s) = \dfrac{6}{s(s + 3)}}$, and $y$ settles at 2.
**Sense check:** in steady state $y' = 0$, so $3y = 6 \times 1$ gives $y = 2$. ✓
```

```example Worked example 2: transform of a damped signal
Find the Laplace transform of $f(t) = e^{-2t}(\sin 5t + \cos 5t)$ and its value at $s = 0$.
:::given $a = 2$, $\omega = 5$
:::find $F(s)$ and $F(0)$
:::step Damped sine. $\fx{\frac{\omega}{(s + a)^2 + \omega^2}}$
$\dfrac{5}{(s + 2)^2 + 25}$
:::step Damped cosine. $\fx{\frac{s + a}{(s + a)^2 + \omega^2}}$
$\dfrac{s + 2}{(s + 2)^2 + 25}$
:::step Add.
$F(s) = \dfrac{s + 7}{(s + 2)^2 + 25}$
:::step Put $s = 0$.
$F(0) = \dfrac{7}{4 + 25} = \dfrac{7}{29} \approx 0.241$
:::answer $\ans{F(s) = \dfrac{s + 7}{(s + 2)^2 + 25},\ F(0) \approx 0.24}$
If $f(t)$ is the **impulse response** of a system, $F(0)$ is its **DC gain** (Topic 3).
```

## How the exam asks it

- Laplace turns $d/dt$ into $s$ and $\int dt$ into $1/s$ (zero initial conditions).
- Pairs: $\delta \to 1$, $u \to 1/s$, $t \to 1/s^2$, $e^{-at} \to 1/(s + a)$, $\sin\omega t \to \omega/(s^2 + \omega^2)$, $\cos\omega t \to s/(s^2 + \omega^2)$; $e^{-at}$ shifts $s$ to $s + a$.
- Final value $= \lim_{s\to0} sF(s)$ (only if the signal settles).

**Typical GATE-style question:** The final value of $f(t)$ whose transform is $F(s) = 5/(s(s+2))$ is (A) 0 (B) 2.5 (C) 5 (D) infinite. Answer: (B), $\lim sF(s) = 5/2$.
