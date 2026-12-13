## The whole chapter on one page

This page gathers the chapter in one place for revision. Every line below was worked out in Topics 1 to 7; if a line looks unfamiliar, go back to that topic and redo its worked example rather than learning the line by heart.

The basic signals form one family: each is the running integral of the one before it, and each is the derivative of the one after it.

![The impulse, step and ramp: integrate to move right, differentiate to move left. The sign function, the rectangular pulse and the discrete impulse are all built from steps](fig:sg1-summary-family)

### Formulas

```formula
- Sampling: $x[n] = x(nT_s)$.
- Even part $x_e = \frac{x(t) + x(-t)}{2}$, odd part $x_o = \frac{x(t) - x(-t)}{2}$.
- Period of $\cos\omega t$ and of $e^{j\omega t}$: $2\pi/\omega$. Sum of periodic signals: $T_0$ = LCM of periods (only if their ratio is rational).
- $\cos\Omega_0 n$ periodic only if $\Omega_0/2\pi = m/N$ (rational); $N_0 = N$ in lowest terms.
- $r(t) = t\,u(t)$, $r' = u$, $u' = \delta$, $\int_{-\infty}^{t}\delta = u$; $\text{sgn}(t) = 2u(t) - 1$.
- $\int x(t)\delta(t - t_0)\,dt = x(t_0)$; $\delta(at) = \delta(t)/|a|$; $\delta[n] = u[n] - u[n - 1]$.
- $x(at + b)$: a point of $x$ at $t_x$ moves to $t = (t_x - b)/a$.
- $E = \int x^2\,dt$; $P = \lim \frac{1}{2T}\int_{-T}^{T}x^2\,dt$; periodic: $P = \frac{1}{T_0}\int_{T_0}x^2$.
- $e^{-at}u(t)$: $E = 1/2a$. Pulse $A$, width $T$: $E = A^2T$. Ramp 0 → $A$ over $T$: $E = A^2T/3$. Energy of $A\,x(at + b)$ = $A^2E/|a|$.
- Average $= \frac1T\int_0^T x$; RMS $= \sqrt{\frac1T\int_0^T x^2}$. Ramp piece $a \to b$: mean square $\frac{a^2 + ab + b^2}{3}$.
- DC + sinusoids of different frequencies: $X_{\text{rms}}^2 = A_0^2 + \sum A_k^2/2$.
```

For average and RMS values, it helps to see the standard waveforms side by side (all for peak $A$). The RMS is never below the average, and the two are equal only for a steady DC.

![Average (red) and RMS (green) of the standard waveforms, as fractions of the peak A](fig:sg1-summary-avg-rms)

### One-line facts that are asked again and again

```remember
- Area under $\delta(t)$ is 1; $\delta(t)$ is even; $\int_{-\infty}^{t}\delta(\tau)d\tau = u(t)$.
- $\delta[n] = 1$ at $n = 0$, else 0.
- Energy signal: $P = 0$. Power signal: $E = \infty$. Every non-zero periodic signal is a power signal. $e^{t}u(t)$, $r(t)$, $n\,u[n]$: neither.
- $\sin(\Omega_0 n)u[n]$: power signal; $e^{-|n|}$: energy signal.
- Sine: RMS $= V_m/\sqrt2$; half-wave rectified sine: avg $V_m/\pi$, RMS $V_m/2$; full-wave: avg $2V_m/\pi$, RMS $V_m/\sqrt2$; sawtooth 0 → $A$: avg $A/2$, RMS $A/\sqrt3$; square $\pm A$: RMS $A$.
- Half-wave rectified square wave of peak $A$ (duty ½): RMS $A/\sqrt2$.
- Time shift changes neither average nor RMS; $k\,x(t)$ has average $k\bar x$ and RMS $|k|X_{\text{rms}}$.
- Integrator, accumulator, $t\,x(t)$: unstable. $e^{-|x(t)|}$: always bounded.
- $x(2t)$, $x(-t)$, $x(\sin t)$, $x(e^t)$: linear, time-varying, non-causal.
- $x(t)\cos t$: linear, time-varying, causal, stable. $\max(0, x)$: non-linear, time-invariant.
- $\int_{-\infty}^{t}x(\tau)\cos(3\tau)\,d\tau$: time-varying and unstable.
- A differential equation with coefficients in $t$ (such as $t^2y'' + 7ty' + 8ty = 10\sin t$) is linear but time-varying.
- Ideal impulse sampler $\sum x(kT)\delta(t - kT)$: linear, time-varying.
- $y[n] = (1 + (-1)^n)x[n]$: not invertible (odd samples lost), time-varying.
- LTI: $x(t - \tau)$ into $h(t - \tau)$ gives $y(t - 2\tau)$.
- $x(t)\,x(t - 1)$ and $5x(t) + 2$: non-linear but time-invariant. $\sin[x(t)]$: non-linear, stable.
- $x(t^2)$: linear, non-causal (at $t = 2$ it reads $x(4)$), time-varying.
- Differentiator $dx/dt$: unstable (a step gives an impulse) and not invertible (a constant is lost).
- $\dfrac{dy}{dt} + 2y = x$ starting at rest: LTI. The identity system $y = x$ has every good property.
```

### The six system tests in one picture

![For each property, the question to ask and some systems that fail it](fig:sg1-summary-tests)

### Traps

```watchout
- $x(t - 3)$ is a **delay** (moves right).
- In $x(at + b)$, do not scale first; move each point to $t = (t_x - b)/a$.
- Do not forget $1/|a|$ when the impulse is $\delta(at - b)$: $\delta(2t - 2) = \tfrac12\delta(t - 1)$.
- RMS values do not add; mean squares do (for different frequencies only).
- $\cos n$ (discrete) is **not** periodic.
- A signal cannot be both an energy and a power signal.
- One counter-example is enough to show "non-linear", "time-varying", "non-causal" or "unstable".
```
