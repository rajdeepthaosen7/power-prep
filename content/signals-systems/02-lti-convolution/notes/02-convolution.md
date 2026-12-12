Convolution is how an LTI system adds up its responses to all the little kicks that make up the input. Picture it as sliding: flip one signal, slide it across the other, and at each position add up how much they overlap. In the exam you rarely integrate; you use the shape rules or jump to Laplace, where convolution becomes plain multiplication.

## The convolution integral

```formula
$$y(t) = x(t) * h(t) = \int_{-\infty}^{\infty}x(\tau)\,h(t - \tau)\,d\tau$$
Discrete: $$y[n] = \sum_{k=-\infty}^{\infty}x[k]\,h[n - k]$$
```

**Graphical method ("flip and slide"):**
1. Draw $x(\tau)$.
2. Flip $h$ to get $h(-\tau)$, then shift it by $t$: $h(t - \tau)$.
3. Multiply the two and find the area under the product. That area is $y(t)$.
4. Repeat for every $t$ (slide).

![Convolving two equal rectangular pulses gives a triangle](fig:ss2-conv)

## Properties

```remember
- **Commutative:** $x * h = h * x$.
- **Associative:** $(x * h_1) * h_2 = x * (h_1 * h_2)$ → **cascade** of systems: overall $h = h_1 * h_2$ (in $s$: $H_1H_2$).
- **Distributive:** $x * (h_1 + h_2) = x * h_1 + x * h_2$ → **parallel** systems: $h = h_1 + h_2$.
- **Impulse:** $x(t) * \delta(t - t_0) = x(t - t_0)$ (convolving with a delayed impulse just shifts).
- **Width:** if $x$ lasts from $a_1$ to $b_1$ and $h$ from $a_2$ to $b_2$, then $y$ lasts from $a_1 + a_2$ to $b_1 + b_2$. Length (discrete): $N_1 + N_2 - 1$.
- **Area:** area of $y$ = (area of $x$) × (area of $h$).
- **Scaling:** if $z = x * y$, then $z(ct) = c\,[x(ct) * y(ct)]$ for $c > 0$.
- $x(t) * x(-t)$ is the **autocorrelation** of $x$: always **even**.
```

## Using Laplace (the easy way)

Convolution in time = multiplication in $s$:

```formula
$$x(t) * h(t) \ \leftrightarrow\ X(s)H(s)$$
```

```example Convolution of two exponentials
:::given
$x(t) = e^{-t}u(t)$, $y(t) = e^{-2t}u(t)$.
:::find
$z = x * y$.
:::step Transform and multiply
$\dfrac{1}{(s+1)(s+2)}$
:::step Partial fractions
$\dfrac{1}{s+1} - \dfrac{1}{s+2}$
:::step Inverse transform
$e^{-t} - e^{-2t}$, for $t > 0$
:::answer
**$z(t) = (e^{-t} - e^{-2t})u(t)$.**
```

```example Ramp impulse response with a delayed step
:::given
$h(t) = t\,u(t)$, input $u(t - 1)$.
:::find
Output.
:::step Step response (input $u(t)$): $\int_0^t\tau\,d\tau$
$\dfrac{t^2}{2}u(t)$
:::step Input is delayed by 1, so delay the whole output
$\dfrac{(t - 1)^2}{2}u(t - 1)$
:::answer
**$y(t) = \dfrac{(t-1)^2}{2}u(t - 1)$.**
```

```example Two rectangles in cascade
:::given
$g(t) = 1$ for $0 < t < 1$ (zero elsewhere). Two such blocks in cascade.
:::find
Peak of the overall impulse response.
:::step Overall $h = g * g$: two equal rectangles give a triangle from 0 to 2
peak at $t = 1$
:::step Peak = full overlap area $= 1\times1$
$1$
:::answer
**Peak = 1** (a triangle of base 2, height 1).
```

## Discrete convolution by hand

```example Cascade of two discrete systems
:::given
$h_1[n] = \delta[n - 1] + \delta[n + 1]$, $h_2[n] = \delta[n] + \delta[n - 1]$.
:::find
Overall impulse response.
:::step $\delta[n - 1] * (\delta[n] + \delta[n - 1])$ (shifts add)
$\delta[n - 1] + \delta[n - 2]$
:::step $\delta[n + 1] * (\delta[n] + \delta[n - 1])$
$\delta[n + 1] + \delta[n]$
:::answer
**$h[n] = \delta[n-2] + \delta[n-1] + \delta[n] + \delta[n+1]$.**
```

```watchout
- Never **multiply** impulse responses for a cascade; multiply **transfer functions**.
- $\delta[n]\cdot\delta[n - 1] = 0$ (product), but $\delta[n] * \delta[n - 1] = \delta[n - 1]$ (convolution).
```

## How the exam asks it

```remember
- $y(t) = x(t) * h(t)$; in Laplace: $Y(s) = X(s)H(s)$.
- Width of the result = sum of widths; start time = sum of start times; area = product of areas.
- $x(t) * \delta(t - t_0) = x(t - t_0)$.
- Discrete: length of $x[n] * h[n]$ = $N_1 + N_2 - 1$.
```

**Typical GATE-style question:** Two sequences of lengths 4 and 3 are convolved. The length of the result is (A) 7 (B) 12 (C) 6 (D) 4. Answer: (C)
