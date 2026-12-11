A polar plot draws the same information as a Bode plot, but on one picture: for each frequency, put a dot at distance $|G|$ and angle $\angle G$, then join the dots.

The point to watch is **−1**. If the open loop $GH$ ever equals −1, then $1 + GH = 0$ and the closed loop has a pole right on the edge. The Nyquist test counts how the plot wraps around −1 to tell you whether the closed loop is stable, without solving for any roots.

## Polar plot

```definition
**Polar plot:** the curve traced by the tip of the phasor $G(j\omega)$ in the complex plane as $\omega$ goes from 0 to $\infty$. Each point has magnitude $|G(j\omega)|$ and angle $\angle G(j\omega)$.
```

```remember
Where the polar plot starts and ends (for $G = \dfrac{K(\ldots)}{s^N(\ldots)}$, $n$ poles, $m$ zeros):
- **Start ($\omega \to 0$):** type 0 → finite point $K$ on the positive real axis; type 1 → infinite, along −90°; type 2 → infinite, along −180°.
- **End ($\omega \to \infty$):** at the origin, approaching along the angle $-90^\circ(n - m)$ (strictly proper).
- **Crossing the negative real axis:** where $\angle G = -180^\circ$ (phase crossover frequency $\omega_{pc}$).
```

```example Crossing point with a time delay
:::given
$G(s) = \dfrac{\pi e^{-0.25s}}{s}$.
:::find
Where the plot crosses the negative real axis.
:::step Phase $= -\dfrac{\pi}{2} - 0.25\omega$; set equal to $-\pi$
$0.25\omega = \dfrac{\pi}{2}$
:::step Solve
$\omega_{pc} = 2\pi$ rad/s
:::step Magnitude there $= \pi/\omega$
$\dfrac{\pi}{2\pi} = 0.5$
:::answer
**At $(-0.5, j0)$.**
```

![Polar plot of 3/(s(s+1)(s+2)): it crosses the real axis at −0.5, short of −1](fig:ct5-nyquist)

## The Nyquist criterion

The Nyquist plot is the polar plot for $\omega$ from $-\infty$ to $+\infty$ (the mirror image is added) plus the image of the infinite semicircle. It maps the **Nyquist contour** (the whole right half-plane, traversed clockwise) through $G(s)H(s)$.

```formula
$$Z = N + P$$
- $P$ = number of **open-loop** poles ($GH$) in the right half-plane;
- $N$ = number of **clockwise** encirclements of the point $(-1, j0)$ by the Nyquist plot of $GH$ (anticlockwise counts as negative);
- $Z$ = number of **closed-loop** poles in the right half-plane.
The closed loop is **stable only if $Z = 0$**, i.e. $N = -P$ (the plot must encircle −1 **anticlockwise** $P$ times).
```

The same count can be done for $1 + GH$ around the **origin** (it is just the $GH$ plot shifted right by 1).

```example Counting RHP closed-loop poles
:::given
$G(s) = \dfrac{K}{(s + a)(s - b)(s + c)}$ (all constants positive). The plot of $1 + G$ encircles the origin once clockwise.
:::find
RHP poles of the closed loop.
:::step Open-loop RHP poles (from $s - b$)
$P = 1$
:::step Clockwise encirclements
$N = 1$
:::step $Z = N + P$
$2$
:::answer
**2 closed-loop poles in the RHP** — unstable.
```

```remember
- **Open-loop stable** ($P = 0$): the closed loop is stable iff the plot does **not** encircle −1. In practice: the polar plot must cross the negative real axis **to the right of −1**.
- If $|G(s)H(s)| < 1$ everywhere, the plot can never reach −1, so $N = 0$ and $Z = P$: stable iff **all open-loop poles are in the LHP**.
- The infinite semicircle maps to $\lim_{s\to\infty}GH$: the origin for strictly proper $GH$, a constant (ratio of leading coefficients) for proper $GH$.
- Poles of $GH$ on the $j\omega$ axis are avoided by small semicircles; each pole at the origin gives a large arc of $180^\circ$ in the plot.
```

```example Image of the infinite arc
:::given
$G(s)H(s) = \dfrac{3s + 5}{s - 1}$.
:::find
Where the infinite semicircle of the Nyquist contour maps.
:::step Let $s \to \infty$
$\dfrac{3s}{s}$
:::answer
**To the single point $GH = 3$.**
```

```watchout
- Count encirclements of **−1** for $GH$ (or of the origin for $1 + GH$) — not of the origin for $GH$.
- Always check $P$: forgetting an open-loop RHP pole gives the wrong answer.
```

## How the exam asks it

```remember
- $Z = N + P$: closed-loop RHP poles = clockwise encirclements of −1 + open-loop RHP poles.
- Open loop stable ($P = 0$): closed loop stable if −1 is not encircled.
- Crossing at $-a$ on the real axis: $GM = 1/a$.
- Type 1 starts from far away along −90°; type 2 along −180°.
```

**Typical GATE-style question:** The polar plot of an open-loop stable $G(s)H(s)$ crosses the negative real axis at −0.25. The gain margin is (A) 0.25 (B) 4 (C) −12 dB (D) cannot say. Answer: (B), $1/0.25 = 4$, that is 12 dB.
