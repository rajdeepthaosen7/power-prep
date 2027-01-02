## Why we classify systems

A system is known by its input-output relation, such as $y(t) = x(t)\cos t$. Six yes/no properties tell us a lot about it: does it have **memory**, is it **causal**, **linear**, **time-invariant**, **stable**, **invertible**? Systems that are both linear and time-invariant (**LTI**) are the most important of all: everything from Chapter 2 onwards (convolution, Fourier, Laplace) is built for them.

For each property you will get: the definition, the reason behind it, a test you can do in your head, and examples. A table at the end collects the common systems.

One habit helps with every property. **To prove a property holds, you must show it for every input and every time. To prove it fails, one counter-example is enough.** So when you suspect "no", hunt for one bad input or one bad time; when you suspect "yes", argue in general.

## 1. Memory

Think of a calculator that squares numbers: it answers from what you type now. A bank balance is different: it depends on every deposit you ever made. The first is memoryless, the second has memory.

```definition
A system is **memoryless** (static) if the output at each time depends only on the input at the **same** time. Otherwise it has **memory** (dynamic).

- Memoryless: $y(t) = 5x(t)$, $y(t) = x^2(t)$, $y(t) = x(t)\cos t$; a resistor ($v = Ri$).
- With memory: $y(t) = x(t - 1)$, $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$; a capacitor, an inductor; $y[n] = x[n] + x[n - 1]$.
```

![A time line seen from "now": a memoryless system reads only the input at the present instant (purple). Reading the past (green), such as x(t − 2) or an integral up to t, means memory. Reading the future (red), such as x(t + 1), makes a system non-causal](fig:sg1-time-window)

**How to check:** look at every place $x$ appears. If every one is $x(t)$ itself (the same instant), the system is memoryless. Multiplying by a function of time, like $\cos t$ or $t$, does not add memory: $\cos t$ is just a number that changes with the clock, not a stored input. A capacitor has memory because its voltage is $\frac{1}{C}\int i\,dt$, a sum over all past currents. A resistor has none because $v = Ri$ uses only today's current.

## 2. Causality

```definition
A system is **causal** if the output at any time depends only on the input at the **present and past** times, never on future input. Every real-time physical system is causal: it cannot react to an input that has not arrived yet.
```

**Why the test below works.** The output at time $t$ reads the input at some instant, the "argument" of $x$. If that instant is later than $t$, the system is reading the future. So we compare the argument with $t$. If we plot the argument against $t$, the line "argument $= t$" splits the picture: points below it are the past, points above are the future. A causal system's curve must stay on or below that line for **every** $t$.

![Each curve shows which instant of the input the system reads at time t. The dashed line is "now". Curves that rise above it, even for some t only, read the future: 2t for t > 0, −t for t < 0, and e^t always](fig:sg1-causality-map)

```remember
**Test:** look at every place where $x$ appears. For each argument (the thing inside the bracket of $x$, or the upper limit of an integral of $x$), ask: "is it **≤ t for every t**?"
- $x(t)$, $x(t - 2)$, $\int_{-\infty}^{t} x$: arguments $\le t$, so causal.
- $x(t + 1)$: at $t = 0$ it needs $x(1)$, the future: **non-causal**.
- $x(2t)$: at $t = 1$ it needs $x(2)$: non-causal. (For $t < 0$ it needs the past, but one bad $t$ is enough.)
- $x(-t)$: at $t = -1$ it needs $x(1)$: non-causal.
- $\int_{-\infty}^{5t} x(\tau)\,d\tau$: at $t = 1$ it needs $x$ up to time 5: non-causal.
- $x(\sin t)$: at $t = -\pi$ it needs $x(\sin(-\pi)) = x(0)$, and $0 > -\pi$ is the future: non-causal.
- $x(e^t)$: $e^t > t$ for every $t$ (at $t = 0$: $e^0 = 1 > 0$), so it always needs the future: non-causal.

A memoryless system is always causal.
```

Why is a memoryless system always causal? It reads only $x(t)$, and $t$ is not later than $t$. The reverse is false: $x(t - 2)$ has memory and is still causal.

**Check at both signs of $t$.** Many arguments behave differently for negative and positive time. $x(2t)$ reads the past when $t < 0$ (for $t = -1$ it reads $x(-2)$) but the future when $t > 0$. $x(t^2)$ is similar: at $t = 2$ it reads $x(4)$, the future, so it is non-causal, even though at $t = 0.5$ it reads $x(0.25)$, the past. Always try one negative and one positive time, and also a small one like $t = 0.5$.

```example Worked example 1: is y(t) = ∫ x(τ) dτ from −∞ to −2t causal?
Test causality of $y(t) = \displaystyle\int_{-\infty}^{-2t} x(\tau)\,d\tau$.
:::given upper limit $-2t$
:::find causal or not
:::idea Does it ever need to know the future? One bad moment is enough.
:::step Try a negative time, $t = -1$.
upper limit $= -2 \times (-1) = +2$
$y(-1)$ needs $x$ up to time 2
:::step Compare with the present time.
$2 > -1$: input from the future is needed
:::answer $\ans{\text{non-causal}}$
**Tip:** for integrals, check the upper limit against $t$ at a negative time and at a positive time.
:::more **One bad moment is enough:** for positive t all looks fine (t = 1: up to −2: long past). Only negative times show the trouble. That is why one tests with t = −1.

**Wrong turns**
- Testing only t = 1.
- "Upper limit is negative, so past": −2t is not negative for negative t.

**More limits to try:** to t: causal. To t − 3: causal. To t/2: t = −1: −0.5: future ✗. To 2t: t = 1: 2 ✗. Only limits that are never later than t are allowed.

**Is it time-invariant?** No: the 2t in the limit. Linear: yes. Stable: no: a constant input gives an endless integral.

**In real time** nothing non-causal can be built; on a recording (music, pictures) it can: there the "future" lies already on the disk.
:::remember **Test t = −1: −2t is +2.**
```

```example Reading a discrete system
Is $y[n] = x[n] - 2x[n - 1] + x[n + 3]$ causal? Does it have memory?
:::given three terms with arguments $n$, $n - 1$, $n + 3$
:::find causal? memory?
:::idea Compare each bracket with n.
:::step Compare each argument with $n$.
$n \le n$: fine; $n - 1 \le n$: fine
$n + 3 > n$ for every $n$: future
:::step Memory: does it use any other instant?
yes, $n - 1$ and $n + 3$
:::answer $\ans{\text{non-causal, with memory}}$
One bad term spoils causality, however harmless the others are.
:::more **Read it as a rule for a clerk:** "take today's number, twice yesterday's, and the number that will come in three days": he cannot do it today.

**Wrong turns**
- Memory only for the past: also the future counts as "another moment".
- "It has only one future term, so nearly causal."

**How to save it:** wait three days: y[n − 3] = x[n − 3] − 2x[n − 4] + x[n]: causal: the same result, only later. That is how picture and sound filters are built: a small delay buys the look into the "future".

**Impulse response:** h[0] = 1, h[1] = −2, h[−3] = 1: a value at negative n: not causal ✓: for LTI systems this is the quickest test.
:::remember **n + 3 → future → not causal.**
```

## 3. Linearity

```definition
A system is **linear** if it obeys **superposition**, which has two parts:
1. **Additivity:** if $x_1 \to y_1$ and $x_2 \to y_2$, then $x_1 + x_2 \to y_1 + y_2$.
2. **Homogeneity (scaling):** if $x \to y$, then $a\,x \to a\,y$ for every number $a$.

Together: $a\,x_1 + b\,x_2 \to a\,y_1 + b\,y_2$.
```

Think of a pair of kitchen scales. Put on one bag, read 2 kg; another bag, 3 kg; both together, 5 kg. Double a bag, double the reading. That is superposition. A scale that always shows 0.5 kg too much fails it: two bags read 2.5 and 3.5 alone but 5.5 together, not 6.

**The test is "do it two ways and compare".** Route A: combine the inputs first, then pass them through the system. Route B: pass each input through the system, then combine the outputs in the same way. If the two results agree for every choice of inputs and numbers, the system is linear.

![Linearity (top): combining before the system must give the same result as combining after. Time invariance (bottom): delaying before the system must give the same result as delaying after](fig:sg1-two-routes)

**Why the quick tests below work.**
- **Zero in, zero out.** Take homogeneity with $a = 0$: the input $0 \cdot x = 0$ must give $0 \cdot y = 0$. So a linear system always answers zero input with zero output. $y = 2x + 3$ gives 3 for $x = 0$, so it fails at once.
- **First power only.** With $y = x^2$, doubling the input gives $(2x)^2 = 4x^2$, four times the output, not twice. Any power other than 1, and any curved function ($\sqrt{x}$, $e^x$, $\sin x$, $|x|$), bends the straight-line rule $a x \to a y$.
- **Multiplying by a function of time is fine.** For $y = t\,x(t)$: route A gives $t\,[a x_1 + b x_2] = a\,t x_1 + b\,t x_2$, which is route B. The factor $t$ is the same in both routes, so it simply comes along.
- **Changing the time inside $x$ is fine.** For $y(t) = x(2t)$: feed $a x_1 + b x_2$; the output is $a x_1(2t) + b x_2(2t) = a y_1 + b y_2$. The system only moves the input's values around in time; it never squares or bends them.
- **Two copies of $x$ multiplied together are not.** $y(t) = x(t)\,x(t - 1)$ doubles to four times its output when the input is doubled, just like $x^2$.

```remember
**Quick tests**
- **Zero in, zero out:** a linear system must give $y = 0$ for $x = 0$. So $y = 2x + 3$ is **not** linear (it gives 3 for zero input). If this test passes, go on:
- **Look at how $x$ appears:** linear if $x$ appears only to the first power, multiplied by things that do not depend on $x$ (constants or functions of $t$), inside sums, derivatives, integrals or shifts.
- **Not linear:** $x^2$, $\sqrt{x}$, $|x|$, $e^{x}$, $\sin x$, $\max(0, x)$, $x(t)\,x(t - 1)$.

Multiplying by a function of **time** keeps linearity: $y(t) = t\,x(t)$ and $y(t) = x(t)\cos t$ are linear. Changing the time inside $x$ keeps linearity too: $x(2t)$, $x(-t)$, $x(\sin t)$, $x(e^{t})$ are all linear.
```

Note that zero-in-zero-out is a **necessary** test, not a sufficient one: $y = x^2$ passes it ($0^2 = 0$) and is still non-linear. So use it only to throw systems out quickly.

**Differential equations.** A system described by $\dfrac{dy}{dt} + 2y = x(t)$, starting **at rest** (output and its derivatives zero before the input arrives), is linear: derivatives and constant multiples both respect superposition. If it starts with a non-zero stored value (say $y(0) = 1$), then zero input still gives a non-zero output (the stored value dying away), so zero-in-zero-out fails.

```example Worked example 2: y(t) = max(0, x(t))
Is $y(t) = \max(0, x(t))$ linear? (It passes positive values and blocks negative ones, like an ideal diode.)
:::given $y = \max(0, x)$
:::find linear or not
:::idea Turn the input upside down. Does the output just turn too?
:::step Try homogeneity with $a = -1$ and $x(t) = 1$.
$x = 1$ gives $y = \max(0, 1) = 1$
$-x = -1$ gives $\max(0, -1) = 0$
:::step Compare with $a\,y = -1 \times 1 = -1$.
$0 \ne -1$
:::answer $\ans{\text{non-linear}}$
**One counter-example is enough** to prove a system non-linear.
:::more **Turn round and look:** a diode does not turn its output when the input is turned: it blocks. So not linear.

**Wrong turns**
- Testing with 2 instead of −1: max(0, 2) = 2·max(0, 1): seems linear! Positive factors do not find the fault. So always test also with **−1**.
- "It is made of straight lines": but with a bend at zero.

**The same trap:** y = |x|: passes the test with 2, fails with −1. y = Re{x}: fails with j.

**Other properties:** no memory, causal, time-invariant, stable: only the linearity is missing.

**What follows?** New frequencies appear: a sine in, half waves out: with dc and harmonics: that is just why a diode can rectify. A linear **time-invariant** system can never create new frequencies.
:::remember **One counter-example is enough.**
```

```example Proving linearity in full
Show that $y(t) = t\,x(t - 1)$ is linear.
:::given $y(t) = t\,x(t - 1)$
:::find check $a x_1 + b x_2 \to a y_1 + b y_2$
:::idea Mix first and then process, or process and then mix: the same?
:::step Outputs for $x_1$ and $x_2$ alone.
$y_1(t) = t\,x_1(t - 1)$, $y_2(t) = t\,x_2(t - 1)$
:::step Route A: feed $x_3 = a x_1 + b x_2$.
$y_3(t) = t\,x_3(t - 1) = t\,[a x_1(t - 1) + b x_2(t - 1)]$
$= a\,t\,x_1(t - 1) + b\,t\,x_2(t - 1)$
:::step Route B: combine the separate outputs.
$a y_1 + b y_2 = a\,t\,x_1(t - 1) + b\,t\,x_2(t - 1)$
:::answer $\ans{y_3 = a y_1 + b y_2:\ \text{linear}}$
The factor $t$ and the shift came along unchanged in both routes.
:::more **Two routes to the same house:** mix first, then process; or process first, then mix. If both arrive at the same place **for all** a, b and all inputs: linear.

**Wrong turns**
- Proving with one example: examples can only **disprove**.
- "The factor t makes it non-linear": it does not depend on x.

**A quick look:** x stands only to the first power, and no term without x: linear. Not linear: x², |x|, x·x(t−1), sin x, x + 3.

**Time-invariant?** No: the outer t. So: linear, time-varying, causal, with memory; stable? No: t grows without limit.

**The system in practice:** a volume knob that is turned up evenly: a modulator: $x(t)\cos\omega t$ is of the same kind: linear, but time-varying: that is why new frequencies can appear there.
:::remember **A factor t does no harm to linearity.**
```

## 4. Time invariance

```definition
A system is **time-invariant** if delaying the input only delays the output by the same amount, without changing its shape:
$$\text{if } x(t) \to y(t), \text{ then } x(t - t_0) \to y(t - t_0) \text{ for every } t_0$$
The system behaves the same today as tomorrow. Otherwise it is **time-varying**.
```

A good oven is time-invariant: a cake put in at 2 pm comes out the same as one put in at 9 am, just later. An oven whose thermostat drifts during the day is time-varying: the same cake comes out differently depending on when it went in.

**The formal test** (use it when the quick test is unclear) is again "two routes" (lower half of the two-routes picture): (i) find the output for the delayed input $x(t - t_0)$; (ii) separately delay the original output, $y(t - t_0)$; (iii) if they are equal for every $t_0$, the system is time-invariant.

**Why the quick tests below work.**
- **A $t$ outside $x$.** In $y = t\,x(t)$ the factor $t$ is a clock reading. Delay the input and the system still multiplies by the clock time **now**, not by the clock time the input originally met. Formally: the delayed input gives $t\,x(t - t_0)$, but the delayed output is $(t - t_0)\,x(t - t_0)$. Different.
- **A changed time inside $x$.** $x(2t)$ squeezes time about the instant $t = 0$, so it cares where zero is. Delaying by $t_0$ before the squeeze becomes a delay of only $t_0/2$ after it (see Worked example 3 and the picture below).
- **Only shifts are safe.** $x(t - 2)$: the delayed input gives $x(t - t_0 - 2)$ and the delayed output is $x((t - t_0) - 2)$. Same. A constant shift does not care where zero is.

```remember
**Test in your head:**
- If $t$ appears **outside** $x(\cdot)$ as a multiplier or coefficient (for example $t\,x(t)$, $x(t)\cos t$, $(-1)^n x[n]$, $t^2\dfrac{d^2y}{dt^2}$), the system is **time-varying**.
- If the argument of $x$ is anything other than $t$ plus a constant (for example $x(2t)$, $x(-t)$, $x(t^2)$, $x(\sin t)$), it is **time-varying**.
- Integrals: $\int_{-\infty}^{t} x(\tau)\,d\tau$ is time-invariant; but $\int_{-\infty}^{t} x(\tau)\cos(3\tau)\,d\tau$ is **time-varying** (the weight $\cos 3\tau$ is tied to clock time).
- Differential equations with **constant** coefficients are time-invariant; with coefficients that depend on $t$, time-varying.
```

Things that **do not** spoil time invariance: squaring or any other function of $x$ alone ($x^2$, $\sin x$, $5x + 2$), and products of shifted copies ($x(t)\,x(t - 1)$). A delay passes straight through all of them, because none of them looks at the clock. So $x(t)\,x(t - 1)$ is non-linear but time-invariant, and $y = 5x(t) + 2$ is non-linear but time-invariant.

**Why the weighted integral is time-varying.** For $y(t) = \int_{-\infty}^{t} x(\tau)\cos 3\tau\,d\tau$, the input value arriving at clock time $\tau$ is multiplied by $\cos 3\tau$. Arrive at a different clock time and you get a different weight. Compare with the plain integrator, where every value is weighted by 1 whenever it arrives.

```example Worked example 3: y(t) = x(2t)
Is $y(t) = x(2t)$ time-invariant?
:::given $y(t) = x(2t)$
:::find TI or not
:::idea Delay before or after: does it come out the same?
:::step Feed the delayed input $x_2(t) = x(t - t_0)$. The system replaces $t$ by $2t$ **inside** $x_2$.
$y_2(t) = x_2(2t) = x(2t - t_0)$
:::step Delay the original output by $t_0$ (replace $t$ by $t - t_0$ everywhere).
$y(t - t_0) = x(2(t - t_0)) = x(2t - 2t_0)$
:::step Compare.
$x(2t - t_0) \ne x(2t - 2t_0)$
:::answer $\ans{\text{time-varying}}$
The system squeezes time about $t = 0$, so it cares where "zero" is.
:::more **Where is the fixed point?** The squeezing has its centre at t = 0. An event at 10 s comes at 5 s; one at 12 s at 6 s: a delay of 2 s became 1 s. So the system treats events differently, depending on the clock.

**Wrong turns**
- Writing $x(2(t - t_0))$ for both ways: the key is to put t₀ into x's **own** time.

**A test with a pulse:** x on (0, 2): y on (0, 1). Delay the input by 2: (2, 4): output (1, 2): moved by only 1 ✗.

**Causal?** No: t = 1 needs x(2).

**The rule of thumb:** time-invariant only if t stands alone inside x (factor exactly 1) and nowhere outside. x(−t) and x(t/2), x[2n]: all time-varying.
:::remember **x(2t): time-varying. Put t₀ only into x's own t.**
```

![x(2t) with a pulse on 0 to 2. Delaying the output by 2 puts the pulse on 2 to 3 (green). Delaying the input by 2 first and then squeezing puts it on 1 to 2 (red). The two routes disagree, so the system is time-varying](fig:sg1-ti-x2t)

```example The formal test for a discrete system
Is $y[n] = n\,x[n]$ time-invariant?
:::given $y[n] = n\,x[n]$; delay $n_0$
:::find TI or not
:::idea The factor n is a clock that does not wait.
:::step Route 1: feed the delayed input $x[n - n_0]$. The system multiplies by the current $n$.
$y_2[n] = n\,x[n - n_0]$
:::step Route 2: delay the original output (replace $n$ by $n - n_0$ everywhere).
$y[n - n_0] = (n - n_0)\,x[n - n_0]$
:::step Compare (try $n_0 = 1$, $n = 5$).
route 1: $5\,x[4]$; route 2: $4\,x[4]$
:::answer $\ans{\text{time-varying}}$
The multiplier is a clock reading, and the clock does not get delayed with the input.
:::more **A lazy teacher and a clock:** the marks are multiplied by the hour of the day: who comes later gets more. That is unfair to time: not invariant.

**Wrong turns**
- $y[n - n_0] = n\,x[n - n_0]$: forgot to replace the outer n.

**A test in ten seconds:** x = δ[n]: y = 0·δ = 0. x = δ[n − 1]: y = δ[n − 1]. The same impulse, one step later, gives another answer: time-varying ✓. The impulse is a good test tool.

**Linear?** Yes. **Stable?** No: n grows. **Memory?** None. **Causal?** Yes.

**In z:** n·x[n] ↔ −z dX/dz: not a multiplication by an H(z): for time-varying systems there is no transfer function.
:::remember **n or t outside of x → time-varying.**
```

```example Worked example 4: a running average with a weight
Is $y(t) = e^{-t}\displaystyle\int_{-\infty}^{t} e^{\tau}x(\tau)\,d\tau$ linear, time-invariant and causal?
:::given $y(t) = e^{-t}\int_{-\infty}^{t} e^{\tau}x(\tau)\,d\tau$
:::find the three properties
:::idea Take the outer factor inside and only t − τ is left.
:::step Linear: $x$ appears to the first power inside an integral, multiplied by functions of time only.
linear
:::step Causal: the integral stops at $t$.
causal
:::step Time-invariance: take $e^{-t}$ inside the integral.
$y(t) = \int_{-\infty}^{t} e^{-t}e^{\tau}x(\tau)\,d\tau = \int_{-\infty}^{t} e^{-(t - \tau)}x(\tau)\,d\tau$
the weight depends only on the gap $t - \tau$ ("how long ago"), not on clock time
so a delayed input gives the same output delayed: time-invariant
:::answer $\ans{\text{linear, time-invariant and causal}}$
**Lesson:** a factor of $t$ outside an integral does not always mean time-varying; combine it with the inside first. (This is an RC low-pass filter with $RC = 1$ s.)
:::more **The clock is fooled by itself:** $e^{-t}$ outside and $e^{\tau}$ inside work together: what remains is only **how long ago** something happened.

**Wrong turns**
- Seeing an outer function of t and calling it time-varying at once.
- Calling it unstable because of $e^{\tau}$.

**What does it do?** Fresh inputs count fully, old ones less and less: "forgetting memory". $h(t) = e^{-t}u(t)$: area 1: stable, DC gain 1.

**Change one thing:** $e^{-2t}$ outside, $e^{\tau}$ inside: $e^{-2t + \tau} = e^{-(t - \tau)}e^{-t}$: a rest $e^{-t}$ is left: time-varying. So both exponents must fit.

**As a circuit:** the output voltage of an R-C low-pass: $RC = 1$ s: its differential equation: $y' + y = x$ ✓.
:::remember **Depends on t − τ only → LTI.**
```

```example Differential equations
Classify (a) $\dfrac{dy}{dt} + 3y = x(t)$, starting at rest, and (b) $\dfrac{dy}{dt} + t\,y = x(t)$, starting at rest.
:::given two first-order equations
:::find linear? time-invariant?
:::idea In an equation look at the coefficients.
:::step (a) Every term is first power in $y$ or $x$, and the system starts at rest.
linear
:::step (a) The coefficients 1 and 3 do not change with time.
time-invariant, so (a) is LTI
:::step (b) Still first power in $y$ and $x$, at rest.
linear
:::step (b) The coefficient $t$ is a clock reading.
time-varying
:::answer $\ans{(a)\ \text{LTI};\ (b)\ \text{linear, time-varying}}$
A circuit whose R, L and C values are fixed gives constant coefficients; that is why ordinary circuits are LTI.
:::more **Look only at two things:** (1) do y and x appear to the first power, without products? (2) are the coefficients numbers?

**Wrong turns**
- Calling ty non-linear: t is not the output.
- Forgetting "at rest": with a stored starting value the output is not zero for zero input: then strictly not linear.

**More to practise**

| equation | linear | time-invariant |
|---|---|---|
| $y' + 2y = x + 3$ | no | yes |
| $y' + y^2 = x$ | no | yes |
| $y' + e^{-t}y = x$ | yes | no |
| $y\,y' = x$ | no | yes |

**In life:** a rocket gets lighter while it burns fuel: m(t): time-varying. A pendulum with large swings: sin θ: non-linear. For small swings sin θ ≈ θ: linear: that is why engineers love small signals.
:::remember **Fixed: time-invariant. With t: varying. y², sin y: non-linear.**
```

## 5. Stability (BIBO)

```definition
A system is **BIBO stable** (Bounded Input, Bounded Output) if **every** bounded input gives a bounded output. "Bounded" means the size never exceeds some finite number: $|x(t)| \le M < \infty$ for all $t$.

To prove a system **unstable**, one bounded input that gives an unbounded output is enough.
```

Think of a speaker: a normal-sized music signal should give a normal-sized sound. If some ordinary input can make the output grow without end (a howl that keeps building), the system is unstable.

**How to prove stability.** Assume $|x| \le M$ and push that bound through the formula step by step, using simple facts like $|\cos t| \le 1$ and $|a + b| \le |a| + |b|$. If you end with $|y| \le$ (some fixed number), it is stable. For example, for $y = x(t)\cos t$: $|y| = |x|\,|\cos t| \le M \times 1 = M$.

**How to prove instability.** Find one bounded input whose output grows forever. The step $u(t)$ and the constant 1 are the usual choices, because they keep "feeding" the system.

![Left: the integrator turns the bounded step into a ramp that eventually passes any bound M, so it is unstable. Right: x(t) cos t with |x| ≤ M stays inside the band from −M to M, so it is stable](fig:sg1-stability)

```remember
- **Integrator** $y(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$: input $u(t)$ (bounded by 1) gives the ramp $t\,u(t)$, which grows without limit: **unstable**. Likewise the **accumulator** $y[n] = \sum_{k=-\infty}^{n} x[k]$ or $x[0] + x[1] + \dots + x[n]$ (input 1 gives $n + 1$).
- $y(t) = x(t)\cos t$: $|y| \le |x| \le M$: stable.
- $y(t) = t\,x(t)$: input 1 gives $t$, unbounded: unstable.
- $y(t) = e^{-|x(t)|}$: $|x| \ge 0$, so $0 < y \le 1$ for **any** input, even an unbounded one: stable.
- An LTI system whose impulse response is $u(t)$ is exactly the integrator: unstable.
```

Some more, with the reason:
- $y = \sin[x(t)]$: $|\sin(\text{anything})| \le 1$, so stable, whatever the input. (It is also non-linear.)
- $y = x^2(t)$: $|y| \le M^2$, stable.
- $y = 5x + 2$: $|y| \le 5M + 2$, stable.
- **Differentiator** $y = dx/dt$: the bounded step $u(t)$ gives $\delta(t)$, an impulse, which is not bounded. Unstable.
- **Sampler** (output made of impulses at the sample times): unbounded output for a bounded input, so it is listed as not stable.

```example Worked example 5: a weighted sum that stays bounded
Is $y[n] = x[0] + \tfrac12 x[1] + \tfrac14 x[2] + \dots + \tfrac{1}{2^n}x[n]$ BIBO stable?
:::given weights $1, \tfrac12, \tfrac14, \dots$
:::find stable or not
:::idea The weights halve each time, so the sum has an end.
:::step Bounded input: $|x[k]| \le M$ for every $k$.
$|y[n]| \le M\left(1 + \tfrac12 + \tfrac14 + \dots + \tfrac{1}{2^n}\right)$
:::step The bracket is part of a geometric series that never reaches 2.
$1 + \tfrac12 + \tfrac14 + \dots < 2$
:::step So the output is bounded.
$|y[n]| < 2M$
:::answer $\ans{\text{BIBO stable}}$
Without the halving weights ($y[n] = x[0] + \dots + x[n]$), the input $x = 1$ gives $y[n] = n + 1 \to \infty$: unstable.
:::more **A cake:** eat half, then half of the rest, and so on: you never eat more than the whole. The sum of the weights stays below 2.

**Wrong turns**
- "Infinitely many terms, so infinite."
- Testing with one input only.

**The general test for sums:** add the sizes of all weights. Finite: stable. For LTI systems the weights are h[n]: $\sum|h[n]| < \infty$.

**Is it LTI here?** No! The weight belongs to the number k of the input, not to n − k: x[0] always has weight 1. So it is linear but time-varying. (With weights $\frac{1}{2^{n-k}}$ it would be LTI: the usual forgetting filter.)

**Signs do not help:** weights 1, −1, 1, −1 … : the input 1, −1, 1 … makes it grow: unstable.
:::remember **Bounded: Σ|weights| finite.**
```

```example A product of samples
Is $y[n] = x[n]\,x[n - 2]$ stable? Is it linear? Time-invariant?
:::given $y[n] = x[n]\,x[n - 2]$
:::find three properties
:::idea A product of two samples: double the input, four times the output.
:::step Stability: assume $|x| \le M$.
$|y[n]| = |x[n]|\,|x[n - 2]| \le M \times M = M^2$
stable
:::step Linearity: double the input.
$2x[n] \times 2x[n - 2] = 4y[n]$, not $2y[n]$
non-linear
:::step Time invariance: no $n$ outside $x$, and only constant shifts inside.
time-invariant
:::answer $\ans{\text{stable, non-linear, time-invariant}}$
:::more **Three questions, each with its own trick:** stable: put in the largest value M. Linear: double it. Time-invariant: is there an n outside x?

**Wrong turns**
- "Not linear, so not stable": they have nothing to do with each other.
- $4y$ read as "still proportional".

**Causal?** Yes, n and n − 2. Memory? Yes, two samples.

**Where is a product used?** In measuring: the average of x[n]x[n − 2] tells how similar the signal is to itself two samples later: **autocorrelation**: so one finds the period of a noisy signal, or the pitch of a voice.

**Compare with** $x[n]\cdot c[n]$ with a fixed known c: that is linear: only the product of the input **with itself** is not.
:::remember **Stable, but not linear.**
```

## 6. Invertibility

```definition
A system is **invertible** if different inputs always give different outputs, so the input can be found back from the output (an "inverse system" exists).

- Invertible: $y = 3x$ (inverse $x = y/3$); $y(t) = x(t - 2)$ (inverse: advance by 2); $y(t) = x(2t)$ (inverse: $x(t) = y(t/2)$).
- Not invertible: $y = x^2$ ($x = 2$ and $x = -2$ give the same 4); $y = \dfrac{dx}{dt}$ (a constant added to $x$ is lost); $y[n] = (1 + (-1)^n)\,x[n]$ (every odd-numbered sample is multiplied by 0 and lost).
```

Think of a code: you can decode a message only if no two different messages turn into the same code word. Once two inputs share an output, the output cannot tell you which one came in.

![Left: y = x² sends both 2 and −2 to 4, so the input cannot be found back. Right: (1 + (−1)^n) x[n] doubles the even samples and wipes out the odd ones (red ×)](fig:sg1-not-invertible)

**How to show "not invertible":** find two different inputs with the same output. For the differentiator, take $x_1 = \sin t$ and $x_2 = \sin t + 5$: both give $\cos t$. For the first difference $y[n] = x[n] - x[n - 1]$, the inputs $x = 0$ and $x = 7$ (a constant) both give 0. **How to show "invertible":** write down the inverse that undoes it. For $y(t) = x(2t)$, put $t/2$ in place of $t$: $y(t/2) = x(t)$.

## LTI systems and delays

An **LTI** system is completely described by its **impulse response** $h(t)$, its output when the input is $\delta(t)$ (Chapter 2). One simple fact is needed already. A system with impulse response $h(t - \tau)$ answers an impulse exactly as $h(t)$ does, only $\tau$ later. So it behaves like the system $h(t)$ followed by a delay box of $\tau$. Delays in a chain simply add up.

![x(t − τ) is x(t) through a delay τ. The system h(t − τ) is h(t) followed by another delay τ. Two delays in a row give y(t − 2τ)](fig:sg1-lti-delays)

```remember
A system with impulse response $h(t - \tau)$ is the system $h(t)$ followed by a delay of $\tau$ (its answer to an impulse comes $\tau$ later). So:
- input $x(t)$ into $h(t)$ gives $y(t)$;
- input $x(t - \tau)$ into $h(t)$ gives $y(t - \tau)$ (time invariance);
- input $x(t - \tau)$ into $h(t - \tau)$ gives a further delay: $\fx{y(t - 2\tau)}$.
```

The identity system $y = x$ (output equals input) is the simplest LTI system of all: memoryless, causal, linear, time-invariant, stable and invertible (it is its own inverse).

## Properties of common systems

```formula
| System | Memory | Causal | Linear | Time-inv. | Stable |
|---|---|---|---|---|---|
| $y = a\,x(t)$ | no | yes | yes | yes | yes |
| $y = x(t - t_0)$, $t_0 > 0$ | yes | yes | yes | yes | yes |
| $y = x(t + 1)$ | yes | no | yes | yes | yes |
| $y = x(2t)$ | yes | no | yes | no | yes |
| $y = x(-t)$ | yes | no | yes | no | yes |
| $y = x(t)\cos t$ | no | yes | yes | no | yes |
| $y = t\,x(t)$ | no | yes | yes | no | no |
| $y = x^2(t)$ | no | yes | no | yes | yes |
| $y = \int_{-\infty}^{t} x\,d\tau$ | yes | yes | yes | yes | no |
| $y = dx/dt$ | yes (1) | yes | yes | yes | no |
| $y = \sum_k x(kT)\delta(t - kT)$ (sampler) | no | yes | yes | no | no (2) |

(1) A derivative needs values just before $t$, so it counts as having memory. (2) Its output is made of impulses, which are not bounded.
```

How to read the sampler's row: it is **linear** (sampling a sum gives the sum of the samples), but **time-varying**, because the sample instants $kT$ are fixed on the clock: delay the input by half a sample period and the samples land on different input values, not just later.

```example Five properties in one go
Classify $y(t) = 4x(t - 3) + x(t)$ (initially nothing stored).
:::given $y(t) = 4x(t - 3) + x(t)$
:::find memory, causal, linear, TI, stable
:::idea Go through the five questions one by one.
:::step Memory: uses $x(t - 3)$.
has memory
:::step Causal: arguments $t - 3$ and $t$, both $\le t$.
causal
:::step Linear: first power, constant multipliers, no added constant.
linear
:::step Time-invariant: no $t$ outside, only constant shifts.
time-invariant
:::step Stable: $|y| \le 4M + M$.
$|y| \le 5M$: stable
:::answer $\ans{\text{memory, causal, linear, time-invariant, stable}}$
:::more **A checklist for the exam** (30 seconds):
1. other times than t? → memory
2. later times? → not causal
3. powers, products, constants? → not linear
4. t outside, or t with a factor? → time-varying
5. can it grow without limit for a limited input? → unstable

**Wrong turns**
- Memory and causality mixed.
- "+ x(t)" is no added constant.

**What does this system do?** The sound and, 3 seconds later, an echo four times as loud. $h(t) = \delta(t) + 4\delta(t - 3)$; $\int|h| = 5$ ✓ stable.

**H(s)** = $1 + 4e^{-3s}$: zeros, but no poles: such "finite" systems are always stable. In digital form: FIR filters.
:::remember **Memory, future, factor, clock, bound.**
```

## How the exam asks it

```remember
- Memoryless: only $x$ at the same time. Causal: no future input (check every argument and every upper limit at a negative and a positive $t$).
- Linear: zero in, zero out, and $x$ only to the first power (multipliers may depend on $t$).
- Time-invariant: no $t$ outside $x$, argument of $x$ is $t$ + constant, constant coefficients.
- BIBO stable: every bounded input gives a bounded output; integrator and accumulator are unstable.
- Invertible: input can be recovered; $x^2$, $d/dt$ and systems that zero out samples are not.
- $x(t - \tau)$ into $h(t - \tau)$ gives $y(t - 2\tau)$.
- To prove "no", one counter-example is enough; to prove "yes", argue for every input.
```

**Typical GATE-style question:** The system y(t) = x(t) cos t is (A) linear and time-invariant (B) linear and time-varying (C) nonlinear and time-invariant (D) nonlinear and time-varying. Answer: (B)
