## Two kinds of operations

We can change a signal in two ways:

- change its **values** (the vertical axis): multiply by a number, add a constant, add or multiply two signals;
- change its **time** (the horizontal axis): shift it, reverse it, squeeze or stretch it.

The first kind is easy. The second kind causes most mistakes in exams, so we go slowly.

## Operations on the values

```definition
- **Amplitude scaling:** $y(t) = A\,x(t)$. Every value is multiplied by $A$. ($A = -1$ turns the graph upside down.)
- **Adding a constant:** $y(t) = x(t) + c$ lifts the graph by $c$.
- **Addition** of two signals: $y(t) = x_1(t) + x_2(t)$, added point by point.
- **Multiplication** of two signals: $y(t) = x_1(t)\,x_2(t)$, multiplied point by point. Multiplying by $u(t)$ switches a signal on at $t = 0$.
```

## Time shift

```definition
$y(t) = x(t - t_0)$ is $x(t)$ **shifted** by $t_0$ seconds.
- $t_0 > 0$: the graph moves **right**: a **delay**. Whatever $x$ did at time 0, $y$ does at time $t_0$.
- $t_0 < 0$: the graph moves **left**: an **advance**.
```

**The safe way to think:** ask "when does $y$ do what $x$ did at $t = 0$?" Set the bracket equal to 0: $t - t_0 = 0$ gives $t = t_0$. So $x(t - 3)$ does at $t = 3$ what $x$ did at $t = 0$: a delay of 3 s.

```watchout
The minus sign fools people: $x(t - 3)$ moves **right** (later), $x(t + 3)$ moves **left** (earlier).
```

## Time reversal

```definition
$y(t) = x(-t)$ is the mirror image of $x(t)$ about the vertical axis. What $x$ did at $t = 2$, $y$ does at $t = -2$.
```

## Time scaling

```definition
$y(t) = x(at)$ with $a > 0$:
- $a > 1$: the signal is **compressed** (squeezed) towards $t = 0$; it happens faster. $x(2t)$ at $t = 1$ has the value $x(2)$.
- $0 < a < 1$: the signal is **expanded** (stretched); it happens slower. $x(t/2)$ at $t = 4$ has the value $x(2)$.
- A point of $x$ at time $t_x$ moves to time $t_x/a$.
```

![A pulse x(t) on 0 to 2 s, and the same pulse delayed x(t − 1), reversed x(−t) and compressed x(2t)](fig:sg1-operations)

## Shift and scale together: $x(at + b)$

Here people get it wrong most often. Two safe methods:

```remember
**Method 1: move the key points (best for MCQs).** A point of $x$ at time $t_x$ appears in $y(t) = x(at + b)$ at the time $t$ where the bracket equals $t_x$:
$$at + b = t_x \quad \Rightarrow \quad t = \frac{t_x - b}{a}$$
Do this for the start, the end and every corner of $x$.

**Method 2: shift first, then scale.** Write $v(t) = x(t + b)$ (shift by $-b$), then $y(t) = v(at)$ (scale). Never scale first unless you write the bracket as $a(t + b/a)$.
```

```example Worked example 1: which formula gives the shifted pulse
$f(t)$ is a pulse of height 1 from $t = 0$ to $t = 1$. $g(t)$ is a pulse of height 1 from $t = 3$ to $t = 5$. Which is right: $g(t) = f(2t - 3)$ or $g(t) = f\!\left(\dfrac{t}{2} - \dfrac{3}{2}\right)$?
:::given $f$ is 1 for $0 < t < 1$; $g$ is 1 for $3 < t < 5$
:::find the correct formula
:::step Width: $g$ is 2 s wide and $f$ is 1 s wide, so $g$ is $f$ **stretched** by 2. Stretching needs $a = 1/2$, so the bracket must start with $t/2$.
$f(2t - 3)$ would squeeze, not stretch: reject
:::step Try $f\!\left(\tfrac{t}{2} - \tfrac{3}{2}\right)$: find when the bracket is 0 (start of $f$). $\fx{at + b = t_x}$
$\tfrac{t}{2} - \tfrac{3}{2} = 0$
$t = 3$ ✓ (start of $g$)
:::step When the bracket is 1 (end of $f$).
$\tfrac{t}{2} - \tfrac{3}{2} = 1$
$\tfrac{t}{2} = 2.5$
$t = 5$ ✓ (end of $g$)
:::answer $\ans{g(t) = f\!\left(\tfrac{t}{2} - \tfrac{3}{2}\right)}$
**Trap:** $f\!\left(\tfrac{t}{2} - 3\right)$ is also stretched, but its bracket is 0 at $t = 6$, so it is on from 6 to 8.
```

![f(t), a unit pulse on 0 to 1, and g(t), a unit pulse on 3 to 5](fig:q-gate2010-50)

## Operations on discrete signals

```definition
- **Shift:** $x[n - k]$ delays by $k$ samples ($k$ must be a whole number).
- **Reversal:** $x[-n]$.
- **Decimation (down-sampling):** $x[Mn]$ keeps only every $M$-th sample ($x[0], x[M], x[2M], \dots$). The samples in between are **lost**.
- **Interpolation (up-sampling):** $x[n/M]$ for $n$ a multiple of $M$, and 0 (or a filled-in value) otherwise. It spreads the samples apart.
```

Because decimation throws samples away, the **order** of operations matters for discrete signals. Use Method 2 (shift first) and check by substitution.

```example Worked example 2: the steps that make x[3 − 4n]
Starting from $x[n]$, which procedure gives $y[n] = x[3 - 4n]$? (i) advance by 3, keep every 4th sample, reverse; or (ii) keep every 4th sample, reverse, delay by 3.
:::given target $y[n] = x[3 - 4n]$
:::find the right procedure
:::step Procedure (i): advance by 3.
$z_1[n] = x[n + 3]$
:::step Keep every 4th sample (replace $n$ by $4n$).
$z_2[n] = z_1[4n] = x[4n + 3]$
:::step Reverse (replace $n$ by $-n$).
$z_3[n] = z_2[-n] = x[-4n + 3] = x[3 - 4n]$ ✓
:::step Procedure (ii): keep every 4th, then reverse.
$v_1[n] = x[4n]$, then $v_2[n] = v_1[-n] = x[-4n]$
:::step Delay $v_2$ by 3 (replace $n$ by $n - 3$).
$v_2[n - 3] = x[-4(n - 3)] = x[12 - 4n]$ ✗
:::answer $\ans{\text{(i): advance by 3, keep every 4th sample, then reverse}}$
**Rule seen here:** each step replaces $n$ in the **current** signal; a later step acts on the whole bracket built so far.
```

```remember
**How the operations change size measures** (used in Topics 5 and 6)
- Shift: energy, power, average and RMS do **not** change (the same waveform, only later).
- Reversal: they do not change either.
- Amplitude scaling by $A$: energy and power multiply by $A^2$; RMS by $|A|$; average by $A$.
- Time scaling $x(at)$: energy divides by $|a|$ (the signal lasts $1/|a|$ as long); for a periodic signal the average, RMS and power do **not** change.
```

## How the exam asks it

- $x(t - t_0)$: delay by $t_0$ (right); $x(-t)$: mirror; $x(at)$: compress if $a > 1$, stretch if $a < 1$.
- For $x(at + b)$: a point at $t_x$ moves to $t = (t_x - b)/a$. Or shift first, then scale.
- Discrete: $x[Mn]$ keeps every $M$-th sample and loses the rest; order of operations matters; check by substituting.

**Typical GATE-style question:** If x(t) is nonzero only for 0 ≤ t ≤ 4, then x(2t − 2) is nonzero for (A) 0 ≤ t ≤ 2 (B) 1 ≤ t ≤ 3 (C) 2 ≤ t ≤ 6 (D) −1 ≤ t ≤ 1. Answer: (B)
