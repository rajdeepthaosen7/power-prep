## Why another transform?

Many signals in electrical engineering (a step switched on, a growing exponential, the current in an RLC circuit after closing a switch) start at some instant and then change in complicated ways. The equations that describe them are **differential equations**. The **Laplace transform** turns such a signal into a function of a new variable $s$, in which

- **differentiation becomes multiplication by $s$**, and
- **convolution becomes ordinary multiplication**.

So calculus becomes algebra. Solve the algebra in $s$, then come back to time.

## The definition

```definition
The (unilateral, or one-sided) **Laplace transform** of $f(t)$ is
$$F(s) = \mathcal L\{f(t)\} = \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt, \qquad s = \sigma + j\omega$$
- $s$ is a **complex frequency**: $\sigma$ (neper/s) controls growth or decay, $\omega$ (rad/s) controls oscillation.
- "Unilateral" means we only look at $t \ge 0$; that is what we need for systems switched on at $t = 0$.
```

The factor $e^{-st} = e^{-\sigma t}e^{-j\omega t}$ is a decaying exponential (for $\sigma > 0$) that makes the integral finite even for signals that the Fourier transform cannot handle, like a step or a ramp.

```definition
**Region of convergence (ROC):** the values of $s$ for which the integral is finite. For a right-sided signal (zero before $t = 0$) the ROC is everything to the **right** of the right-most pole: $\text{Re}(s) > \sigma_0$.
```

## Working out the basic pairs

```example Transform of the unit step
:::given
$f(t) = u(t)$ (1 for $t \ge 0$).
:::find
$F(s)$.
:::step Definition
$\int_0^\infty e^{-st}\,dt$
:::step Integrate
$\left[\dfrac{e^{-st}}{-s}\right]_0^\infty$
:::step At $\infty$ the term is 0 (for Re $s > 0$); at 0 it is $-1/s$
$0 - \left(-\dfrac1s\right)$
:::answer
$\dfrac1s$, ROC: Re $s > 0$.
```

```example Transform of an exponential
:::given
$f(t) = e^{-at}u(t)$.
:::find
$F(s)$.
:::step Definition: combine the exponents
$\int_0^\infty e^{-(s+a)t}\,dt$
:::step Same as the step with $s$ replaced by $s + a$
$\dfrac{1}{s+a}$
:::answer
$\dfrac{1}{s+a}$, ROC: Re $s > -a$. (So $e^{+2t}$ gives $1/(s-2)$.)
```

From these two, and Euler's formula $\cos\omega t = \tfrac12(e^{j\omega t} + e^{-j\omega t})$, all the standard pairs follow:

```formula
| $f(t)$, $t \ge 0$ | $F(s)$ |
|---|---|
| $\delta(t)$ (impulse) | $1$ |
| $u(t)$ (step) | $\dfrac1s$ |
| $t\,u(t)$ (ramp) | $\dfrac{1}{s^2}$ |
| $t^n$ | $\dfrac{n!}{s^{n+1}}$ |
| $e^{-at}$ | $\dfrac{1}{s+a}$ |
| $t\,e^{-at}$ | $\dfrac{1}{(s+a)^2}$ |
| $\sin\omega t$ | $\dfrac{\omega}{s^2+\omega^2}$ |
| $\cos\omega t$ | $\dfrac{s}{s^2+\omega^2}$ |
| $e^{-at}\sin\omega t$ | $\dfrac{\omega}{(s+a)^2+\omega^2}$ |
| $e^{-at}\cos\omega t$ | $\dfrac{s+a}{(s+a)^2+\omega^2}$ |
```

```remember
- Each **pole** of $F(s)$ tells you a term in $f(t)$: pole at $-a$ → $e^{-at}$; double pole → $te^{-at}$; poles at $\pm j\omega$ → sine/cosine; complex poles $-a \pm j\omega$ → decaying sinusoid.
- A **delayed step** $u(t-1)$ is $\dfrac{e^{-s}}{s}$; $e^{-s}$ alone would be a delayed impulse $\delta(t-1)$.
```

## How the exam asks it

```remember
- $F(s) = \int_0^\infty f(t)e^{-st}dt$; $s = \sigma + j\omega$.
- Step $1/s$, ramp $1/s^2$, $e^{-at} \to 1/(s+a)$, $\sin \to \omega/(s^2+\omega^2)$, $\cos \to s/(s^2+\omega^2)$.
- $u(t - T) \to e^{-sT}/s$.
- ROC of a right-sided signal: to the right of the right-most pole.
```

```watchout
- $e^{+at}$ has its pole at $s = +a$ (right half plane): a **growing** signal.
- $\sin$ has $\omega$ in the numerator; $\cos$ has $s$.
```

**Typical GATE-style question:** The Laplace transform of e^{−at}u(t) is (A) 1/(s − a) (B) 1/(s + a) (C) a/(s + a) (D) s/(s + a). Answer: (B)
