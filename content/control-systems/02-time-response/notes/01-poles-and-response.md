## What "time response" means

Set a room thermostat from 20 °C to 25 °C. The room does not jump to 25 °C at that instant. The heater warms the air slowly; perhaps the room goes a little past 25 °C, cools back, and after some minutes it sits at about 25 °C. If you plot the room temperature against time, you get the **time response** of the heating system.

In control systems we write the input as $r(t)$ ("reference": what we ask for) and the output as $c(t)$ ("controlled variable": what we get). The **time response** is simply $c(t)$, the output as a function of time $t$ (seconds), after we apply some input.

Look at any such curve and you will always see two parts:

1. **The "getting there" part.** Rising, overshooting, swinging up and down. This part fades away as time goes on.
2. **The "where it ends up" part.** What is left after a long time.

![A step response split into its two parts: the transient (red) dies out, the steady state (green) stays](fig:ct2-transient-steady)

```definition
- **Transient response** $c_{tr}(t)$: the part of the output that dies out as time goes on ($c_{tr} \to 0$ as $t \to \infty$).
- **Steady-state response** $c_{ss}(t)$: the part that is left as $t \to \infty$.
$$c(t) = c_{tr}(t) + c_{ss}(t)$$
```

A good control system has:
- a transient that is **fast** (it gets there quickly) and **not too wavy** (little overshoot and ringing), and
- a steady state that is **close to what we asked for** (a small steady-state error, topic 5).

Later in this lesson we will see exactly **where** each part comes from: the steady state comes from the poles of the input, the transient from the poles of the system.

## The standard test inputs

A real system meets inputs that nobody knows in advance. A car's cruise control meets hills of every shape; a radar antenna follows planes flying in any pattern. We cannot test against every possible input. So engineers agree on a few **simple, standard inputs**. If a system does well on these, it usually does well on real inputs too, and they let us compare two systems fairly.

![The four standard test inputs, each the integral of the one before it](fig:ct2-test-inputs)

**1. Impulse $\delta(t)$: a sudden kick.** A very tall, very thin pulse at $t = 0$ whose **area is 1**. Think of hitting a bell once with a hammer and listening to how it rings. The response shows the system's own natural behaviour, with nothing of the input left over afterwards.

**2. Step $u(t)$: a sudden change that stays.** The input is 0 before $t = 0$ and 1 after it. Switching on a heater, setting a new speed on cruise control, turning a steering wheel to a new angle and holding it. This is the **most used** test input, because a sudden change is the hardest common test.

**3. Ramp $t\,u(t)$: a steadily changing input.** It rises at a constant rate (slope 1). A radar antenna following a plane that flies past at constant speed must turn at a steady rate. The ramp asks: "can the system keep up with something moving at a constant speed?"

**4. Parabola $\tfrac{t^2}{2}u(t)$: a steadily accelerating input.** Following a rocket that speeds up at a constant rate. It asks: "can the system keep up with something that is accelerating?"

### Their Laplace transforms, worked out

We need $R(s)$, the Laplace transform of each input. (The Laplace transform, from Chapter 1, turns a time function into a function of $s$; $s$ has the unit 1/second.)

**Step.** By the definition, $\mathcal L\{u(t)\} = \int_0^\infty 1\cdot e^{-st}dt = \left[\dfrac{e^{-st}}{-s}\right]_0^\infty = 0 - \dfrac{1}{-s} = \dfrac1s$.

**Ramp and parabola.** Now use one property instead of more integration: **integrating in time = dividing by $s$** (Chapter 1, Laplace toolkit). The ramp $t$ is the area under the step from 0 to $t$, so it is the integral of the step: $R(s) = \dfrac1s\cdot\dfrac1s = \dfrac{1}{s^2}$. The parabola $t^2/2$ is the integral of the ramp ($\int_0^t x\,dx = t^2/2$), so $R(s) = \dfrac{1}{s^3}$. That is why the parabola is written with the "/2": it makes the transform a clean $1/s^3$.

**Impulse.** The step is the integral of the impulse (the area of the kick, which is 1, is collected at $t = 0$ and then stays). Going backwards, the impulse is the derivative of the step, and differentiating = multiplying by $s$: $R(s) = s\cdot\dfrac1s = 1$.

```formula
| Input | $r(t)$ | $R(s)$ | What it tests |
|---|---|---|---|
| Impulse | $\delta(t)$ | $1$ | the system's own natural behaviour |
| **Step** | $A\,u(t)$ | $A/s$ | a sudden change (most used) |
| Ramp | $A\,t$ | $A/s^2$ | following a constant speed |
| Parabola | $At^2/2$ | $A/s^3$ | following a constant acceleration |
| Sinusoid | $A\sin\omega t$ | $A\omega/(s^2+\omega^2)$ | frequency response (Chapter 5) |

$A$ = size of the input.
```

### One response gives you the others

Because the system is **linear and time-invariant**, the output transform is always $C(s) = T(s)\,R(s)$, where $T(s)$ is the closed-loop transfer function. Compare the ramp and the step:

$$C_{ramp}(s) = T(s)\cdot\frac{1}{s^2} = \frac1s\cdot\left[T(s)\cdot\frac1s\right] = \frac1s\,C_{step}(s)$$

Dividing by $s$ is integrating in time. So the ramp response is the integral of the step response. In the same way, the step response is the integral of the impulse response.

```remember
- Each test input is the integral of the one before it: impulse → step → ramp → parabola (one more $1/s$ each time).
- So each **response** is the integral of the one before it. The impulse response is the **derivative** of the step response.
- The impulse response is $g(t) = \mathcal L^{-1}\{T(s)\}$, because $R(s) = 1$.
```

## Where each part of the response comes from: poles

Recall from Chapter 1: the **poles** of $T(s)$ are the values of $s$ that make its denominator zero (the roots of the **characteristic equation**, denominator = 0). The **zeros** are the values that make the numerator zero.

Take a simple case to see what poles do: $T(s) = \dfrac{2}{s+2}$ with a unit step.

$$C(s) = \frac{2}{s(s+2)}$$

Break it into partial fractions (Chapter 1). The pole at $s = 0$ came from the **input** ($1/s$); the pole at $s = -2$ came from the **system**:

$$C(s) = \frac{1}{s} - \frac{1}{s+2} \quad\Rightarrow\quad c(t) = \underbrace{1}_{\text{input's pole}} - \underbrace{e^{-2t}}_{\text{system's pole}}$$

Now the two parts of the response stand out:
- The input's pole at $s = 0$ gave the constant 1. It stays for ever: that is the **steady state**.
- The system's pole at $s = -2$ gave $e^{-2t}$. It dies away: that is the **transient**.

This works for any system. Whatever $C(s)$ is, partial fractions split it into one simple term per pole, $\dfrac{k}{s - p}$, and each such term turns into $k\,e^{pt}$ in time. So:

```remember
**Each pole $p$ adds one term $k\,e^{pt}$ to the response.** The pole's position alone decides the shape of that term; the zeros and the input only decide its size $k$.
```

### What the position of a pole means

Write a pole as $p = -\sigma + j\omega$. Then $e^{pt} = e^{-\sigma t}\cdot e^{j\omega t}$. The two factors have clear jobs:

- $e^{-\sigma t}$ decays if $\sigma > 0$ (pole in the **left half**), grows if $\sigma < 0$ (pole in the **right half**), stays constant if $\sigma = 0$ (pole **on the $j\omega$ axis**). The larger $\sigma$, the faster it dies: the term falls to 37 % in $1/\sigma$ seconds.
- $e^{j\omega t} = \cos\omega t + j\sin\omega t$ (Euler's formula) is an oscillation at $\omega$ rad/s. Complex poles always come in pairs $-\sigma \pm j\omega$ (a polynomial with real coefficients has conjugate roots), and the imaginary parts of the two terms cancel, leaving a real wave $e^{-\sigma t}\sin(\omega t + \phi)$.

So the **real part** of a pole says how fast its term **dies** (or grows), and the **imaginary part** says how fast it **oscillates**. The grid shows all six cases side by side.

![Pole positions (top of each box) and the term each one puts into the response (bottom)](fig:ct2-pole-grid)

```formula
| Pole at | Term in $c(t)$ | Behaviour |
|---|---|---|
| $s = -a$ (real, left half) | $e^{-at}$ | dies out; faster for larger $a$ |
| $s = 0$ | constant | stays (this is how a step input produces the steady state) |
| $s = +a$ (right half) | $e^{at}$ | grows → **unstable** |
| $s = -\sigma \pm j\omega$ (complex, left half) | $e^{-\sigma t}\sin(\omega t + \phi)$ | decaying oscillation |
| $s = \pm j\omega$ (on the axis) | $\sin\omega t$ | oscillates for ever |
| $s = +\sigma \pm j\omega$ (complex, right half) | $e^{\sigma t}\sin(\omega t + \phi)$ | growing oscillation → unstable |
```

A system is **stable** when every term of its own (transient) response dies out. That happens only if **all its poles are in the left half** of the $s$-plane. With even one pole in the right half, one term grows without limit. Poles on the $j\omega$ axis (not repeated) give a term that neither dies nor grows: **marginally stable**. Chapter 3 tests all this without finding the poles.

Here is the whole picture on one map:

![Where a pole sits decides what its part of the response looks like](fig:ct2-poles)

One more fact we will use in topics 2 and 4: **a pole close to the $j\omega$ axis lasts long; a pole far to the left dies fast.** So the poles nearest the axis "dominate" the response.

## Order and type: counting poles

Two numbers describe a system at a glance. Both are counts of poles, but they count different things.

```definition
- **Order** of a system = the highest power of $s$ in the denominator of its transfer function = the **number of poles**.
- **Type** of a system = the number of poles **at the origin** ($1/s^N$ factors) in the **open-loop** transfer function $G(s)H(s)$. Type decides the steady-state error (topic 5).
```

**What order means physically.** Each pole comes from one **energy store**: a capacitor (electric field), an inductor (magnetic field), a mass (motion), a spring, a tank of water. An RC circuit has one store, so it is first order (topic 2). An RLC circuit has two, so it is second order (topic 3). More stores, more poles, more terms in the response.

**What type means physically.** A pole at the origin is a factor $1/s$, which is an **integrator**: its output is the running total (area) of its input. A motor is a good example: you give it a voltage, it gives a **speed**, and the **angle** is the integral of the speed. So a motor whose output is its angle has one $1/s$ in it. Type counts these integrators in the loop.

![Order counts every pole; type counts only the poles at the origin, i.e. the integrators in the loop](fig:ct2-order-type)

**Why type uses the open loop.** Type tells us how well the loop removes error. The error signal passes through everything in the loop, $G(s)H(s)$, before it comes back. An integrator inside the loop keeps adding up any error that remains and keeps pushing the output until the error is gone (topic 5 shows this). The closed-loop $T(s)$ hides these integrators: as the next example shows, $T(s)$ of a type-1 loop has no pole at the origin at all.

```example Order and type
:::given $\given{G(s) = \dfrac{10(s+2)}{s^2(s+5)(s+10)}}$, unity feedback ($H = 1$)
:::find Order and type
:::idea Order: the highest power of s below. Type: how many s stand free.
:::step Multiply out the powers of $s$ in the denominator: $s^2\times s\times s$
$s^4$ is the highest power, so 4 poles: $0, 0, -5, -10$
:::step Count only the factors at the origin
$s^2$ → two poles at $s = 0$
:::step The zero at $-2$ is in the numerator
it does not count for order or type
:::answer $\ans{\text{order } 4,\ \text{type } 2}$. Sense check: the picture above shows four crosses, two of them at the origin ✓.
:::more **Two questions, two answers:** "How many memories has the system?" → order. "How many pure integrators?" → type.

**Wrong turns**
- Order 3: s² counted once.
- Type 1 since "one factor s²".
- Order 5: zero added.

**What does each tell you?** Order: how many e-functions in the answer, how complicated. Type: which inputs are followed without error: type 2: step and ramp without, parabola with a constant error.

**The parabola error here:** $K_a = \lim s^2G = \dfrac{10\times2}{5\times10} = 0.4$; error 1/0.4 = 2.5. This is the usual next question.

**If a zero at the origin cancels:** $\dfrac{s(s + 2)}{s^2(s + 5)}$: type 1: cancel first.

**In real things:** motor with position output: type 1 (speed is integrated to angle); water tank level: type 1; a satellite turned by gas jets: type 2; an oven: type 0.

**Is this system stable when closed?** Not asked, but the error question makes sense only then: Routh.
:::remember **Zeros do not count.**
```

```example Type is counted in the open loop
:::given $\given{G(s) = \dfrac{4}{s(s+2)}}$, unity feedback
:::find Type, and whether the closed loop has a pole at the origin
:::idea In the closed loop the free s is no longer to be seen.
:::step $G$ has one factor $s$ in the denominator
type 1
:::step Closed loop: $T = \dfrac{G}{1+G}$; multiply top and bottom by $s(s+2)$
$T(s) = \dfrac{4}{s(s+2) + 4} = \dfrac{4}{s^2 + 2s + 4}$
:::step Put $s = 0$ in the denominator of $T$
$0 + 0 + 4 = 4 \ne 0$, so no closed-loop pole at the origin
:::answer $\ans{\text{type } 1}$, although $T(s)$ has no pole at $s = 0$. That is exactly why type is read from $G(s)H(s)$, never from $T(s)$.
:::more **The integrator hides in the loop:** closed, it becomes part of a swing, but it still does its work.

**Wrong turns**
- "T has no s below, so type 0": the classic trap.
- Type 2 since the order is 2.

**How to see the type in T, if only T is given** (unity feedback): $G = \dfrac{T}{1 - T} = \dfrac{4}{s^2 + 2s}$ ✓. Or quickly: last coefficients of numerator and denominator equal → type at least 1; last **two** equal → type at least 2. Here: 4 = 4 ✓, but 0 ≠ 2: type 1.

**With H ≠ 1:** type from GH for the loop's own error; for the true error use the equivalent unity system.

**Final value:** T(0) = 1: step followed exactly ✓ type 1.

**Closed loop:** ω_n = 2, ζ = 0.5: 16% overshoot.

**Exam wording:** "type and order of the system": type from open loop, order from both (the same number of poles).
:::remember **Read the type from GH.**
```

## The final value: where the response ends up

**From a differential equation.** In steady state nothing is changing any more, so every derivative is zero. Put all the derivatives equal to zero and solve what is left.

```example Steady state of a differential equation
:::given $\given{\ddot x + 6\dot x + 5x = 12(1 - e^{-2t})}$
:::find $\find{x(\infty)}$
:::idea At rest all derivatives are zero.
:::step As $t \to \infty$, $e^{-2t} \to 0$, so the right side becomes
$12\times(1 - 0) = 12$
:::step In steady state $\ddot x = 0$ and $\dot x = 0$
$0 + 0 + 5x = 12$
:::step Divide by 5
$x = 12/5 = 2.4$
:::answer $\ans{x(\infty) = 2.4}$. Check that a steady state exists: the roots of $s^2 + 6s + 5 = 0$ are $-1$ and $-5$, both in the left half, so the transient does die ✓.
:::more **A spring with a constant weight:** in the end it stands still at weight ÷ stiffness.

**Wrong turns**
- 12: divided by 1.
- $\dfrac{12}{1 + 6 + 5} = 1$: s = 1 put in by mistake.
- Solving the whole equation for two minutes: the end value needs none of it.

**By Laplace:** $X = \dfrac{12\cdot2}{s(s + 2)(s + 1)(s + 5)}$: sX at 0: 24/10 = 2.4 ✓.

**When is this shortcut forbidden?** If a root lies on the right or on the axis: $\ddot x - 6\dot x + 5x = 12$: the formula still says 2.4, but x runs away. And with a sine on the right there is no end value at all. So always first the roots.

**With $\ddot x + 6\dot x = 12$:** no x term: then $\dot x = 2$: x grows for ever: a ramp.

**In practice:** "steady state" of any circuit: L → wire, C → gap: is just this rule: derivatives = 0.
:::remember **5x = 12.** But check that it settles.
```

**From a transfer function: the final value theorem.** Where does it come from? The Laplace transform of a derivative is
$$\int_0^\infty \dot c(t)\,e^{-st}\,dt = sC(s) - c(0).$$
Now let $s \to 0$. Then $e^{-st} \to 1$, and the left side becomes the plain integral $\int_0^\infty \dot c\,dt = c(\infty) - c(0)$ (adding up all the small changes gives the total change). So $c(\infty) - c(0) = \lim_{s\to0}sC(s) - c(0)$. Cancel $c(0)$:

```formula
$$c(\infty) = \lim_{s\to0} s\,C(s) \qquad \text{(final value theorem)}$$
For a unit step input, $C(s) = T(s)/s$, so
$$c(\infty) = \lim_{s\to0} s\cdot T(s)\cdot\frac1s = T(0) = \textbf{DC gain}$$
**Valid only if every pole of $sC(s)$ is in the left half** (otherwise there is no final value to find).
```

The condition matters. For $T(s) = 1/(s - 1)$ the formula gives $T(0) = -1$, but the real output grows like $e^{t}$ for ever. The theorem gives a wrong answer without any warning, so always check the poles first.

## Solving a full step response by partial fractions

Here is the whole method on one system. It also shows a surprising effect: a zero in the right half plane.

```example Output of a system with a zero in the right half
:::given $\given{T(s) = \dfrac{2(s-1)}{(s+2)(s+1)}}$, unit step input
:::find $\find{c(t)}$
:::idea One term for each pole, each with its own e-function.
:::step Output transform $C = T\cdot\dfrac1s$, split into one term per pole
$C(s) = \dfrac{2(s-1)}{s(s+1)(s+2)} = \dfrac{k_1}{s} + \dfrac{k_2}{s+1} + \dfrac{k_3}{s+2}$
:::step $k_1$: cover up $s$, put $s = 0$ in the rest
$\dfrac{2(0-1)}{(0+1)(0+2)} = \dfrac{-2}{2} = -1$
:::step $k_2$: cover up $(s+1)$, put $s = -1$ in the rest
$\dfrac{2(-1-1)}{(-1)(-1+2)} = \dfrac{-4}{-1} = 4$
:::step $k_3$: cover up $(s+2)$, put $s = -2$ in the rest
$\dfrac{2(-2-1)}{(-2)(-2+1)} = \dfrac{-6}{2} = -3$
:::step Each term $\dfrac{k}{s+a}$ becomes $k\,e^{-at}$
$c(t) = -1 + 4e^{-t} - 3e^{-2t}$
:::answer $\ans{c(t) = -3e^{-2t} + 4e^{-t} - 1}$. Checks: $c(0) = -3 + 4 - 1 = 0$ ✓ (starts at rest); $c(\infty) = -1$ and $T(0) = \dfrac{2(-1)}{2\times1} = -1$ ✓.
:::more **Like a car that first rolls the wrong way:** look at the slope at the start: $c'(0) = -4 + 6 = +2$: up; but the end is −1: it starts in the **wrong** direction: this is what a zero in the right half does.

**Wrong turns**
- 1/s forgotten: this would be the impulse response.
- Sign in $k_3$: (−2)(−1) = 2.
- "RHP zero, so unstable": only poles decide.

**The highest point on the wrong side:** $-4e^{-t} + 6e^{-2t} = 0$: $e^{-t} = \frac23$: t = 0.405: c = −1 + 2.667 − 1.333 = 0.333: first a third upwards, then down to −1.

**Initial slope by theorem:** $\lim s\cdot sC = \lim\dfrac{2s(s - 1)}{(s + 1)(s + 2)} = 2$ ✓.

**Where in real life?** Water level in a boiler drum when more steam is drawn (first rises, "swell"); a hydro turbine: gate opened: power first falls; the boost converter. Such systems must be controlled slowly.

**Name:** non-minimum phase.
:::remember **Cover up, put in the pole. Check at t = 0 and ∞.**
```

Now look at the curve. It ends at $-1$, but it **starts by going up**.

![Step response of 2(s − 1)/((s + 1)(s + 2)): it first rises, then falls to −1](fig:ct2-rhp-zero)

Why? Differentiate: $\dot c(t) = 6e^{-2t} - 4e^{-t}$, so at $t = 0$ the slope is $6 - 4 = +2$: upward. The top is where $\dot c = 0$: $6e^{-2t} = 4e^{-t}$, so $e^{-t} = 2/3$, and there $c = -3\cdot\tfrac49 + 4\cdot\tfrac23 - 1 = 0.33$. After that the slow term pulls it down to $-1$. The cause is the numerator: $2(s - 1) = 2s - 2$. The $2s$ part acts like a derivative, which reacts at once and pushes upward; the $-2$ part acts more slowly and wins in the end.

```remember
- A **zero in the right half plane** (like $s - 1$) makes the response first move the **wrong way**. Such a system is called **non-minimum phase**. (A real example: an aircraft whose height first dips a little when the pilot pulls the elevator to climb.)
- In multiple-choice questions, check $c(0)$ and $c(\infty)$ against each option first: it usually leaves only one.
```

## Time invariance: a delayed input gives a delayed output

```definition
A system is **time-invariant** when delaying the input by $T$ seconds simply delays the output by $T$ seconds; nothing else changes. (The system behaves the same today as tomorrow.)
```

A block $e^{-sT}$ is a pure **time delay** of $T$ seconds: by the time-shift property, $\mathcal L\{f(t - T)u(t - T)\} = e^{-sT}F(s)$. So if input $r(t)$ gives output $c(t)$, then $r(t)$ first passed through $e^{-s}$ gives

$$C_{new}(s) = T(s)\,e^{-s}R(s) = e^{-s}\,C(s) \quad\Rightarrow\quad c_{new}(t) = c(t-1)\,u(t-1)$$

the same output, starting 1 s later. The $u(t - 1)$ says it is zero before 1 s.

![Passing the input through e^(−s) shifts the whole output 1 s to the right](fig:ct2-delay)

## How the exam asks it

```remember
- Response = transient (dies; from the system's poles) + steady state (stays; from the input's poles).
- Test inputs: impulse 1, step $1/s$, ramp $1/s^2$, parabola $1/s^3$; each is the integral of the one before.
- Impulse response $= \mathcal L^{-1}\{T(s)\}$ = derivative of the step response.
- Each pole $p$ gives a term $e^{pt}$: real part = decay rate, imaginary part = oscillation frequency.
- Left-half poles die out; right-half poles grow; $j\omega$-axis poles oscillate for ever.
- Order = number of poles; type = poles at origin in **open-loop** $GH$.
- Final value of a step response = $T(0)$ (DC gain); in a differential equation put all derivatives = 0.
- RHP zero → response starts the wrong way (non-minimum phase).
- Input through $e^{-s}$ → output $c(t-1)u(t-1)$.
```

```watchout
- Type is counted in the **open-loop** transfer function, not the closed-loop one.
- Use the final value theorem only if the system is stable; otherwise it gives a wrong number with no warning.
- A zero does not change the order or the type; only poles count.
```

**Typical GATE-style question:** A system has $G(s) = 10/(s^2+3s+2)$. The final value of its unit step response is (A) 10 (B) 5 (C) 2 (D) 0. Answer: (B). Its poles are $-1$ and $-2$ (stable), so the final value is $G(0) = 10/2 = 5$.
