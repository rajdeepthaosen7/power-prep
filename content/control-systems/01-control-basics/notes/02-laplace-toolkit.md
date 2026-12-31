## Why control engineers use the Laplace transform

A control system is described by **differential equations**. A motor's speed $\omega$ obeys $J\frac{d\omega}{dt} + B\omega = T$; a coil's current obeys $L\frac{di}{dt} + Ri = v$. Solving such equations again and again, for every input and every loop, is slow and full of chances to slip.

Remember how **logarithms** helped in school: they turn a hard job (multiplying big numbers) into an easy job (adding their logs). You do the easy job and then convert back. The **Laplace transform** does the same trick for calculus:

- it turns **differentiation** ($\frac{d}{dt}$) into **multiplication by $s$**,
- it turns **integration** ($\int dt$) into **division by $s$**.

So a differential equation becomes an **algebraic** equation, which we can rearrange like ordinary fractions. This topic builds only the toolkit this chapter needs, and it derives every piece. (The full theory, with regions of convergence, is in Signals & Systems.)

## The definition, and what it really does

```definition
The **Laplace transform** of a signal $f(t)$ that starts at $t = 0$ is
$$F(s) = \mathcal{L}\{f(t)\} = \int_0^{\infty} f(t)\,e^{-st}\,dt$$
- $t$ is time in seconds; $f(t)$ is zero for $t < 0$ (the signal "switches on" at $t = 0$).
- $s$ is a complex number, $s = \sigma + j\omega$, with unit "per second" (s⁻¹), so that $st$ has no unit. Example: $s = 2$ s⁻¹.
- Capital letters are used for transforms: $f(t) \leftrightarrow F(s)$, $c(t) \leftrightarrow C(s)$.
```

What does this integral **do**? It multiplies the signal by a **weight** $e^{-st}$ and adds up (integrates) the result over all time. Take $s$ as a plain positive number for a moment.

![Left: the weight e^(−st) starts at 1 and fades; a bigger s fades faster. Right: a step multiplied by e^(−t); the shaded area under the product is 1/s](fig:ct1-laplace-weight)

- The weight starts at 1 at $t = 0$ and fades away. A big $s$ fades fast, so $F(s)$ at big $s$ "looks" only at the early part of the signal. A small $s$ fades slowly, so $F(s)$ at small $s$ "looks" at the whole long-term behaviour.
- $F(s)$ is the **area** under $f(t)\,e^{-st}$. Each value of $s$ gives one number, so $F$ is a function of $s$.

Keep this picture. It will explain the initial and final value theorems at the end, with no magic.

## Deriving the standard pairs

Nothing in the table below needs to be memorised blind. Each line comes from the integral in two or three lines.

### Unit step: $u(t) \to \dfrac1s$

The **unit step** $u(t)$ is 0 before $t = 0$ and 1 after (a switch closed at $t = 0$). Put $f = 1$:

$$\int_0^\infty 1\cdot e^{-st}\,dt = \left[\frac{e^{-st}}{-s}\right]_0^\infty = 0 - \frac{1}{-s} = \frac1s$$

At $t = \infty$, $e^{-st} \to 0$ (we take the real part of $s$ positive, so the weight really fades). That is the shaded area in the figure: for $s = 1$ the area is exactly 1.

### Exponential: $e^{-at} \to \dfrac{1}{s + a}$

$$\int_0^\infty e^{-at}e^{-st}\,dt = \int_0^\infty e^{-(s+a)t}\,dt = \frac{1}{s + a}$$

It is just the step calculation with $s$ replaced by $s + a$. Note the sign: a **decaying** exponential $e^{-2t}$ gives $\frac{1}{s+2}$; a **growing** one $e^{+2t}$ gives $\frac{1}{s-2}$.

### Unit impulse: $\delta(t) \to 1$

The **unit impulse** $\delta(t)$ is a pulse so tall and so thin that only its **area (= 1)** matters; it sits at $t = 0$. Over that tiny instant the weight $e^{-s\cdot0} = 1$, so the area of (pulse × weight) is $1 \times 1 = 1$.

### Unit ramp: $t \to \dfrac{1}{s^2}$

Here we need **integration by parts**, $\int u\,dv = uv - \int v\,du$. Take $u = t$ (so $du = dt$) and $dv = e^{-st}dt$ (so $v = -e^{-st}/s$):

$$\int_0^\infty t\,e^{-st}dt = \left[-\frac{t\,e^{-st}}{s}\right]_0^\infty + \frac1s\int_0^\infty e^{-st}dt = 0 + \frac1s\cdot\frac1s = \frac{1}{s^2}$$

(The bracket is zero at both ends: at $t = 0$ because of the factor $t$, at $t = \infty$ because $e^{-st}$ dies faster than $t$ grows.) Repeating the same step gives the pattern $\dfrac{t^n}{n!} \to \dfrac{1}{s^{n+1}}$: every extra power of $t$ brings one more $\frac1s$. For example $\dfrac{t^2}{2} \to \dfrac{1}{s^3}$, the **unit parabola**.

### Sine and cosine, through Euler's formula

**Euler's formula** links the exponential to sine and cosine: $e^{j\omega t} = \cos\omega t + j\sin\omega t$. Adding and subtracting it with $e^{-j\omega t} = \cos\omega t - j\sin\omega t$ gives

$$\cos\omega t = \frac{e^{j\omega t} + e^{-j\omega t}}{2}, \qquad \sin\omega t = \frac{e^{j\omega t} - e^{-j\omega t}}{2j}$$

Now use the exponential pair with $a = -j\omega$ and $a = +j\omega$:

$$\mathcal{L}\{e^{j\omega t}\} = \frac{1}{s - j\omega}, \qquad \mathcal{L}\{e^{-j\omega t}\} = \frac{1}{s + j\omega}$$

Put them over a common denominator, $(s - j\omega)(s + j\omega) = s^2 + \omega^2$:

$$\mathcal{L}\{\cos\omega t\} = \frac12\cdot\frac{(s + j\omega) + (s - j\omega)}{s^2 + \omega^2} = \frac12\cdot\frac{2s}{s^2 + \omega^2} = \frac{s}{s^2 + \omega^2}$$

$$\mathcal{L}\{\sin\omega t\} = \frac{1}{2j}\cdot\frac{(s + j\omega) - (s - j\omega)}{s^2 + \omega^2} = \frac{1}{2j}\cdot\frac{2j\omega}{s^2 + \omega^2} = \frac{\omega}{s^2 + \omega^2}$$

**Sense check that you have not swapped them:** near $t = 0$, $\sin\omega t \approx \omega t$, a ramp of slope $\omega$, whose transform is $\omega/s^2$. For large $s$ (which looks only at the early part), $\frac{\omega}{s^2 + \omega^2} \approx \frac{\omega}{s^2}$ ✓. And $\cos\omega t$ starts at 1, like a step: $\frac{s}{s^2 + \omega^2} \approx \frac{1}{s}$ for large $s$ ✓.

```formula
| $f(t)$ (for $t \ge 0$) | $F(s)$ | where it came from |
|---|---|---|
| unit impulse $\delta(t)$ | $1$ | area 1 × weight 1 |
| unit step $u(t)$ (or 1) | $\dfrac{1}{s}$ | the basic integral |
| unit ramp $t$ | $\dfrac{1}{s^2}$ | integration by parts |
| $\dfrac{t^n}{n!}$ | $\dfrac{1}{s^{n+1}}$ | one more $\frac1s$ per power of $t$ |
| $e^{-at}$ | $\dfrac{1}{s + a}$ | step with $s \to s + a$ |
| $t\,e^{-at}$ | $\dfrac{1}{(s + a)^2}$ | ramp with $s \to s + a$ (shift rule below) |
| $\sin\omega t$ | $\dfrac{\omega}{s^2 + \omega^2}$ | Euler |
| $\cos\omega t$ | $\dfrac{s}{s^2 + \omega^2}$ | Euler |
| $e^{-at}\sin\omega t$ | $\dfrac{\omega}{(s + a)^2 + \omega^2}$ | sine with $s \to s + a$ |
| $e^{-at}\cos\omega t$ | $\dfrac{s + a}{(s + a)^2 + \omega^2}$ | cosine with $s \to s + a$ |
```

## The properties, each with its reason

### 1. Linearity

The integral of a sum is the sum of the integrals, and a constant comes outside: $\mathcal{L}\{af + bg\} = aF(s) + bG(s)$. So $3 + 5e^{-2t} \to \frac3s + \frac{5}{s + 2}$.

### 2. Derivative: $\dfrac{df}{dt} \to sF(s) - f(0)$

This is the heart of the whole method, so let us derive it. Integrate by parts with $u = e^{-st}$ and $dv = f'(t)\,dt$ (so $v = f$):

$$\int_0^\infty f'(t)\,e^{-st}dt = \Big[f(t)\,e^{-st}\Big]_0^\infty - \int_0^\infty f(t)\,(-s)e^{-st}dt = \big(0 - f(0)\big) + sF(s)$$

So differentiating in time = multiplying by $s$ (and subtracting the starting value). When the system starts **at rest** ($f(0) = 0$), it is simply $sF(s)$. Doing it twice gives $s^2F(s) - sf(0) - f'(0)$, which is $s^2F(s)$ from rest.

### 3. Integral: $\displaystyle\int_0^t f\,d\tau \to \frac{F(s)}{s}$, so $\frac1s$ is an integrator

Call the running integral $g(t) = \int_0^t f\,d\tau$. Then $g' = f$, and $g(0) = 0$ (nothing has been added up yet). Apply the derivative rule to $g$: $F(s) = sG(s) - 0$. So $G(s) = F(s)/s$.

![A constant input of 1 into a block 1/s; the output is a ramp whose height at any time equals the area of the input so far](fig:ct1-integrator)

This is why a block marked $\frac1s$ in a diagram is called an **integrator**: its output is the **running total** of its input. Feed it a constant (a step, $\frac1s$) and out comes a steadily rising ramp ($\frac{1}{s^2}$), just as a tank filled at a steady rate has a steadily rising level. Two integrators in a row turn a step into a parabola ($\frac{1}{s^3}$).

### 4. Shift in $s$: $e^{-at}f(t) \to F(s + a)$

$$\int_0^\infty e^{-at}f(t)\,e^{-st}dt = \int_0^\infty f(t)\,e^{-(s + a)t}dt = F(s + a)$$

Multiplying by $e^{-at}$ just joins the weight; the integral is the old one with $s + a$ in place of $s$. In pictures, $e^{-at}$ squeezes the signal inside a shrinking envelope:

![A damped sine e^(−0.4t) sin 3t swinging inside the dashed envelope ±e^(−0.4t)](fig:ct1-damped-sine)

That is how every "damped" line of the table was made: write the undamped pair, then replace **every** $s$ by $s + a$. In $\frac{s}{s^2 + \omega^2}$ the top $s$ changes too, giving $\frac{s + a}{(s + a)^2 + \omega^2}$.

### 5. Delay: $f(t - T)\,u(t - T) \to e^{-sT}F(s)$

A **delayed** signal is the same shape, switched on $T$ seconds later (water reaching a tap at the far end of a pipe; the hot water in the shower story of topic 1).

![A signal f(t) and its copy delayed by T: the dashed copy is zero until T and then has the same shape](fig:ct1-delay)

Substitute $\tau = t - T$ (so $t = \tau + T$) in the integral; the delayed copy is zero for $t < T$, so the integral starts at $\tau = 0$:

$$\int_T^\infty f(t - T)\,e^{-st}dt = \int_0^\infty f(\tau)\,e^{-s(\tau + T)}d\tau = e^{-sT}\int_0^\infty f(\tau)\,e^{-s\tau}d\tau = e^{-sT}F(s)$$

So a delay of $T$ seconds = multiply by $e^{-sT}$. A pure delay block is written $e^{-sT}$.

```remember
1. **Linearity:** $\mathcal{L}\{a f + b g\} = aF(s) + bG(s)$.
2. **Derivative:** $\mathcal{L}\left\{\dfrac{df}{dt}\right\} = sF(s) - f(0)$; from rest simply $sF(s)$. Second derivative from rest: $s^2F(s)$.
3. **Integral:** $\mathcal{L}\left\{\int_0^t f\,d\tau\right\} = \dfrac{F(s)}{s}$. So $\dfrac{1}{s}$ in a block diagram is an **integrator**.
4. **Shift in $s$:** $\mathcal{L}\{e^{-at}f(t)\} = F(s + a)$.
5. **Delay:** $\mathcal{L}\{f(t - T)u(t - T)\} = e^{-sT}F(s)$.
```

```example Worked example 1: a differential equation becomes algebra
A system obeys $\dfrac{dy}{dt} + 3y = 6x$, starting from rest. Write the equation in the s-domain and find $Y(s)$ when $x$ is a unit step.
:::given
$y' + 3y = 6x$, zero initial value, $x = u(t)$.
:::find
$Y(s)$, and the final value of $y$.
:::idea Laplace turns "slope" into "times s". Then it is only school algebra.
:::step Transform each term (derivative → multiply by $s$). $\fx{\mathcal{L}\{y'\} = sY}$
$sY(s) + 3Y(s) = 6X(s)$
:::step Take $Y$ out as a common factor.
$(s + 3)Y(s) = 6X(s)$
$Y(s) = \dfrac{6}{s + 3}X(s)$
:::step Unit step: $X(s) = 1/s$.
$Y(s) = \dfrac{6}{s(s + 3)}$
:::step Final value (theorem derived below). $\fx{y(\infty) = \lim_{s\to0} sY(s)}$
$sY(s) = s\times\dfrac{6}{s(s + 3)} = \dfrac{6}{s + 3}$
$s \to 0$: $\dfrac{6}{3} = 2$
:::answer
$\ans{Y(s) = \dfrac{6}{s(s + 3)}}$, and $y$ settles at 2.
**Sense check:** in steady state $y$ stops changing, so $y' = 0$, and $3y = 6\times1$ gives $y = 2$ ✓.
:::more **What is gained?** Instead of guessing a solution with $e^{mt}$, you do one division. The whole time story is then in the poles: $s = 0$ (from the step: the part that stays) and $s = -3$ (from the system: the part that dies): $y = 2 - 2e^{-3t}$.

**Wrong turns**
- Final value of Y itself instead of $sY$: infinite.
- Forgetting the 1/s of the step: that would be the impulse response.
- Starting value not zero: $\mathcal{L}\{y'\} = sY - y(0)$.

**Read off without Laplace:** time constant: bring to the form $\frac13y' + y = 2x$: $\tau = \frac13$ s, final value 2 ✓. For first order this is the quickest way.

**The same as a circuit:** R-L with $L = 1$, $R = 3$, source 6 V: the current goes to $6/3 = 2$ A ✓. So you have already solved this equation many times.
:::remember **d/dt → s, step → 1/s, end value → s·Y at s = 0.**
```

```example Worked example 2: transform of a damped signal
Find the Laplace transform of $f(t) = e^{-2t}(\sin 5t + \cos 5t)$ and its value at $s = 0$.
:::given
$a = 2$, $\omega = 5$.
:::find
$F(s)$ and $F(0)$.
:::idea A damping e^(−at) only moves s to s + a.
:::step Damped sine. $\fx{\frac{\omega}{(s + a)^2 + \omega^2}}$
$\dfrac{5}{(s + 2)^2 + 25}$
:::step Damped cosine. $\fx{\frac{s + a}{(s + a)^2 + \omega^2}}$
$\dfrac{s + 2}{(s + 2)^2 + 25}$
:::step Add (linearity): the tops add over the same bottom.
$5 + s + 2 = s + 7$
$F(s) = \dfrac{s + 7}{(s + 2)^2 + 25}$
:::step Put $s = 0$: bottom
$(0 + 2)^2 + 25 = 4 + 25 = 29$
:::step Top
$0 + 7 = 7$
$F(0) = \dfrac{7}{29} \approx 0.241$
:::answer
$\ans{F(s) = \dfrac{s + 7}{(s + 2)^2 + 25},\ F(0) \approx 0.24}$
$F(0) = \int_0^\infty f(t)\,dt$ (the weight is 1 when $s = 0$): the total area under $f$. If $f$ is the **impulse response** of a system, this area is its **DC gain** (topic 3).
:::more **Why does damping shift?** In the integral stands $e^{-st}\cdot e^{-2t} = e^{-(s+2)t}$: wherever there was s, there is now s + 2. Nothing else happens.

**Wrong turns**
- For the cosine writing only s on top: it must be **s + 2** too.
- $(s+2)^2 + 5$: ω must be squared.

**Backwards** (more often asked): given $\dfrac{s + 7}{s^2 + 4s + 29}$: complete the square: $(s+2)^2 + 25$; split the top: $(s + 2) + 5$: cosine and sine ✓.

**Poles:** $-2\pm j5$: real part = damping, imaginary part = speed of the swing. You can see the picture of the signal from the bottom alone.

**Check at the start:** $f(0) = 1$; and $\lim sF = \dfrac{s^2}{s^2} = 1$ ✓.
:::remember **sin: ω on top. cos: s + a on top.**
```

```example Worked example 3: a pulse built from two steps
A switch applies 1 V at $t = 0$ and removes it at $t = 2$ s. Find the transform of this pulse.
:::given
$f(t) = 1$ for $0 \le t < 2$, zero otherwise.
:::find
$F(s)$.
:::idea Switch on, then switch on a minus two seconds later.
:::step Write the pulse as a step minus a delayed step.
$f(t) = u(t) - u(t - 2)$
:::step Transform the step.
$\dfrac1s$
:::step Transform the delayed step. $\fx{\text{delay } T \to e^{-sT}}$
$e^{-2s}\cdot\dfrac1s$
:::step Subtract.
$F(s) = \dfrac{1 - e^{-2s}}{s}$
:::answer
$\ans{F(s) = \dfrac{1 - e^{-2s}}{s}}$
Sense check: at $s \to 0$, $1 - e^{-2s} \approx 2s$, so $F \to 2$: the area of a 1 V, 2 s pulse is 2 ✓.
:::more **Building with bricks:** steps are bricks. Any stair-shaped signal can be built from them: up, down, up again: each jump one brick, each with its own delay.

**Wrong turns**
- Only $\dfrac{e^{-2s}}{s}$: that is the brick that takes away.
- $e^{+2s}$: that would be a signal known two seconds before.

**Two more for practice**
- height 5 from 1 to 3 s: $\dfrac{5(e^{-s} - e^{-3s})}{s}$
- up 1 at 0, up again at 1, down to 0 at 2: $\dfrac{1 + e^{-s} - 2e^{-2s}}{s}$

**Repeated for ever** with period T: divide by $1 - e^{-sT}$: that is the rule for periodic signals.

**No pole at 0?** At s = 0 the top is zero too: so F is finite there: a signal that ends has no poles at all.
:::remember **Delay T → e^(−sT).**
```

## Going back from $F(s)$ to $f(t)$: partial fractions

To read a time answer off an $F(s)$, split it into pieces that are in the table. For $\frac{2}{s(s + 2)}$, write

$$\frac{2}{s(s + 2)} = \frac{A}{s} + \frac{B}{s + 2}$$

**Cover-up trick, with the reason:** multiply both sides by $s$, giving $\frac{2}{s + 2} = A + \frac{Bs}{s + 2}$, then put $s = 0$: the $B$ term vanishes and $A = \frac22 = 1$. In the same way multiply by $(s + 2)$ and put $s = -2$: $B = \frac{2}{-2} = -1$. So

$$\frac{2}{s(s + 2)} = \frac1s - \frac{1}{s + 2} \quad\Rightarrow\quad f(t) = 1 - e^{-2t}$$

You can see the final value 1 and the speed ($e^{-2t}$) straight away. We will use this often.

## Initial and final value theorems: the reasoning

Often we only want to know **where a signal ends up** (the steady-state output) or **where it starts**. The weight picture gives both without finding $f(t)$.

**Final value.** Go back to the derivative rule, written as an integral:

$$\int_0^\infty f'(t)\,e^{-st}dt = sF(s) - f(0)$$

Now let $s \to 0$. The weight $e^{-st}$ becomes 1 everywhere (it stops fading), so the left side becomes $\int_0^\infty f'(t)\,dt$, the **total change** of $f$ from start to end, which is $f(\infty) - f(0)$. So

$$f(\infty) - f(0) = \lim_{s\to0} sF(s) - f(0) \quad\Rightarrow\quad f(\infty) = \lim_{s \to 0} sF(s)$$

**Initial value.** Now let $s \to \infty$. The weight fades almost at once, so it only sees an instant near $t = 0^+$ (just after zero), where $f'$ is finite; the left side goes to 0. So $0 = \lim_{s\to\infty}sF(s) - f(0^+)$, which gives $f(0^+) = \lim_{s \to \infty} sF(s)$.

### When the final value theorem lies

The step "let $s \to 0$ inside the integral" is honest **only if $f(t)$ really settles** to a final value. If it does not, the formula still produces a number, and that number is rubbish.

![Three cases. 2/(s(s+2)) settles at 1 and the FVT gives 1, correct. 1/(s−1) grows without limit but the FVT gives 0, wrong. 2/(s²+4) swings for ever but the FVT gives 0, wrong](fig:ct1-fvt-fail)

- $F(s) = \frac{1}{s - 1}$ is $e^{t}$, which grows for ever. Yet $sF(s) = \frac{s}{s - 1} \to 0$ as $s \to 0$. The theorem says "0". Wrong.
- $F(s) = \frac{2}{s^2 + 4}$ is $\sin 2t$, which never settles. The theorem again says "0". Wrong.

The poles tell you in advance (a **pole** is a value of $s$ that makes $F$ infinite; topic 3). $e^{t}$ has a pole at $s = +1$, in the right half; $\sin 2t$ has poles at $\pm j2$, on the imaginary axis. A signal settles only when every pole of $sF(s)$ has a **negative real part**. (A single pole of $F$ at $s = 0$ is allowed, because the extra $s$ cancels it: that pole is just the constant final value.)

```formula
**Final value theorem:** $\displaystyle f(\infty) = \lim_{s \to 0} sF(s)$, valid **only if** all poles of $sF(s)$ are in the left half of the s-plane.

**Initial value theorem:** $\displaystyle f(0^+) = \lim_{s \to \infty} sF(s)$, valid when $F(s)$ is a proper fraction (degree of the top less than degree of the bottom).
```

```example Worked example 4: initial and final values
For $F(s) = \dfrac{10}{s(s + 5)}$ find $f(0^+)$ and $f(\infty)$. Then do the same for $G(s) = \dfrac{4s + 1}{s^2 + 2s + 5}$.
:::given
$F(s) = \dfrac{10}{s(s + 5)}$, $G(s) = \dfrac{4s + 1}{s^2 + 2s + 5}$.
:::find
Initial and final values.
:::idea Small s tells the far end of time, large s the beginning.
:::step $sF(s)$
$s\times\dfrac{10}{s(s + 5)} = \dfrac{10}{s + 5}$
:::step Final value: pole of $sF$ at $-5$ (left half), so the theorem holds. Put $s = 0$.
$\dfrac{10}{5} = 2$
:::step Initial value: $s \to \infty$
$\dfrac{10}{s + 5} \to 0$
:::step $sG(s)$
$\dfrac{4s^2 + s}{s^2 + 2s + 5}$
:::step Initial value: for very large $s$ only the highest powers matter.
$\dfrac{4s^2}{s^2} = 4$
:::answer
$f(0^+) = 0$, $\ans{f(\infty) = 2}$; $\ans{g(0^+) = 4}$.
Sense check: $F = \frac{10}{s(s+5)} = \frac2s - \frac{2}{s+5}$, so $f = 2 - 2e^{-5t}$: starts at 0, ends at 2 ✓.
:::more **For G also ask for the end:** $sG$ at s = 0: 0. Its poles $-1\pm j2$ are on the left ✓: so it dies away.

**Wrong turns**
- Exchanging the two limits. A help: *start* of time = **large** s: both ends are crossed: small ↔ large.
- Using F instead of sF.

**Why does it start at 4?** Degree of the bottom one more than the top: starts with a jump to the ratio of the leading numbers: 4. Two more (as in F): starts at 0. So look at the degrees: you know the start without any limit.

**And the slope at the start?** For F: next step: $s\cdot sF = \dfrac{10s}{s + 5} \to 10$: slope 10 ✓ ($2\times5$).

**In questions** these two theorems save the partial fractions: use them always when only the beginning or the end is asked.
:::remember **Start: s → ∞. End: s → 0. Always of s·F.**
```

```example Worked example 5: the final value trap
Find the final value of $f(t)$ if $F(s) = \dfrac{5}{s(s - 2)}$.
:::given
$F(s) = \dfrac{5}{s(s - 2)}$
:::find
$f(\infty)$, if it exists.
:::idea The theorem gives a number even when the signal runs away. So look at the poles first.
:::step Blind use of the theorem
$sF = \dfrac{5}{s - 2} \to \dfrac{5}{-2} = -2.5$
:::step Check the poles of $sF(s)$ first
pole at $s = +2$: right half
:::step Partial fractions to see the truth: cover-up at $s = 0$ and $s = 2$
$A = \dfrac{5}{0 - 2} = -2.5$, $B = \dfrac{5}{2} = 2.5$
$f(t) = -2.5 + 2.5e^{2t}$
:::answer
$f(t)$ grows without limit; there is **no** final value. The answer "−2.5" is wrong.
Lesson: check the poles **before** using the final value theorem.
:::more **A map with one missing sign:** the theorem only calculates; it does not look. It is **your** job to look at the poles.

**When is it allowed?** All poles of $sF$ strictly on the left.

| F(s) | sF has poles | end value |
|---|---|---|
| $\frac{5}{s(s+2)}$ | −2 | 2.5 ✓ |
| $\frac{5}{s(s-2)}$ | +2 | none: runs away |
| $\frac{5}{s^2+4}$ | ±j2 | none: swings for ever |
| $\frac{5}{s^2(s+2)}$ | 0 | none: grows as a ramp |

**Wrong turns**
- Taking 0 for the sine: $s\cdot\frac{5}{s^2 + 4}\to0$: but a sine has no end value.

**In exams** the option "−2.5" stands there on purpose, next to "does not exist". If a question on the final value looks too easy, look at the poles.
:::remember **Only if all poles of sF lie on the left.**
```

## How the exam asks it

```remember
- Laplace turns $\frac{d}{dt}$ into $s$ and $\int dt$ into $\frac1s$ (from rest). That is why $\frac1s$ is an integrator.
- Pairs: $\delta \to 1$, $u \to \frac1s$, $t \to \frac{1}{s^2}$, $e^{-at} \to \frac{1}{s + a}$, $\sin\omega t \to \frac{\omega}{s^2 + \omega^2}$, $\cos\omega t \to \frac{s}{s^2 + \omega^2}$.
- $e^{-at}$ times a signal: replace every $s$ by $s + a$. Delay $T$: multiply by $e^{-sT}$.
- Final value $= \lim_{s\to0} sF(s)$ only if the signal settles (poles of $sF$ in the left half). Initial value $= \lim_{s\to\infty} sF(s)$.
- $F(0)$ = total area under $f(t)$.
```

```watchout
- $\sin\omega t$ has $\omega$ on top; $\cos\omega t$ has $s$ on top. Check with "sine starts at 0, cosine starts at 1".
- $e^{+at}$ gives $\frac{1}{s - a}$ (pole in the right half), not $\frac{1}{s + a}$.
- In the damped pairs, change **every** $s$, including the $s$ on top of the cosine.
- The final value theorem gives a number even for a growing or oscillating signal. Check the poles first.
```

**Typical GATE-style question:** The final value of $f(t)$ whose transform is $F(s) = \frac{5}{s(s+2)}$ is (A) 0 (B) 2.5 (C) 5 (D) infinite. Answer: (B). $sF(s) = \frac{5}{s + 2}$ has its only pole at $-2$, so the theorem applies, and $\frac{5}{2} = 2.5$.
