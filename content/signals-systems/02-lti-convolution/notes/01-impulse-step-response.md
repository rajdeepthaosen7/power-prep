## One tap tells you everything

Hit a bell once with a small hammer and listen. You hear a ring that starts loud and slowly fades. That ring is the bell's **impulse response**. A musician who knows this one ring can tell you how the bell will sound when it is hit softly, hit hard, hit twice quickly, or hit again and again in a rhythm. Every one of those sounds is just many copies of the same ring, made louder or softer, started at different times, and added together.

An LTI system works exactly like the bell. Know how it answers **one sharp kick**, and you can work out its answer to **any** input. This whole chapter grows from that one idea:

1. **This lesson:** what the impulse response is, why it is enough, and how the step response comes from it.
2. **Lesson 2:** the adding-up of all the little rings. That adding-up is called **convolution**.
3. **Lesson 3:** reading causality and stability straight off the impulse response.
4. **Lesson 4:** what an LTI system does to sine waves.

## The two rules an LTI system obeys

Chapter 1 met these two properties. We need them again, so here they are with the reason each one matters.

```definition
- **Linear:** the system obeys **superposition**. If input $x_1$ gives output $y_1$ and input $x_2$ gives output $y_2$, then input $a x_1 + b x_2$ gives output $a y_1 + b y_2$, for any numbers $a$ and $b$.
- **Time-invariant:** the system behaves the same today as tomorrow. If $x(t)$ gives $y(t)$, then the delayed input $x(t - t_0)$ gives the equally delayed output $y(t - t_0)$.
A system that is both is a **linear time-invariant (LTI) system**.
```

What each rule buys us:

- **Linearity** says "scale and add". Hit the bell twice as hard and the ring is twice as loud. Hit it with two hammers and you hear the two rings added.
- **Time invariance** says "a later kick gives a later ring". Hit the bell at 3 o'clock instead of 2 o'clock and you hear the same ring, one hour later.

Here $t$ is time in seconds, $x(t)$ is the input signal and $y(t)$ is the output signal (both in whatever unit the signal has: volts, metres, and so on). For a discrete-time system, $n$ is the sample number (0, 1, 2, ...; no unit) and we write $x[n]$ and $y[n]$.

## The impulse response

Recall from Chapter 1: the **unit impulse** $\delta(t)$ is a pulse so narrow and so tall that its width is zero, while its **area is 1**. It is a perfect sharp kick at $t = 0$. In discrete time the unit impulse $\delta[n]$ is simpler still: it is 1 at $n = 0$ and 0 at every other $n$.

```definition
**Impulse response** $h(t)$: the output of the system when the input is the unit impulse $\delta(t)$, with the system **at rest** before the kick (all initial conditions zero: no stored charge, no motion, no old memory).
Discrete time: $h[n]$ is the output when the input is $\delta[n]$, again starting at rest.
```

"At rest" matters. If the bell were already ringing from an earlier hit, the sound after the new hit would be a mix of old and new, and it would not be the bell's own answer to one kick.

![An impulse goes in, the impulse response h(t) comes out: one kick, one ring](fig:ss2-impulse-response)

```example A three-sample system
:::given
A discrete system gives this output when the input is $\delta[n]$: $\given{h[0] = 1,\ h[1] = 1,\ h[2] = 1}$, and $h[n] = 0$ for every other $n$.
:::find
In words, what does the system do to one kick?
:::idea Give it one kick and listen. What comes out is its whole character.
:::step One kick of size 1 arrives at $n = 0$
output at $n = 0$: $h[0] = 1$
:::step The system still "remembers" the kick one sample later
output at $n = 1$: $h[1] = 1$
:::step and two samples later
output at $n = 2$: $h[2] = 1$
:::step After that it has forgotten it
output at $n = 3, 4, \dots$: $0$
:::answer
The system repeats each kick for three samples and then forgets it: a short echo of length 3. We will see shortly that this means it **adds up the last three inputs**.
:::remember **h[n] = answer to δ[n].**
```

## Why the impulse response is enough

This is the most important idea of the chapter, so we go slowly. We do it in discrete time first, because there each kick is just one number and nothing is hidden.

**Step 1: any input is a row of kicks.** Take the input $x[n]$ with $x[0] = 2$, $x[1] = 1$, $x[2] = 3$ (zero elsewhere). Look at it as three separate kicks:
- a kick of size 2 at $n = 0$, which is $2\,\delta[n]$;
- a kick of size 1 at $n = 1$, which is $1\,\delta[n - 1]$ (the impulse moved one sample later);
- a kick of size 3 at $n = 2$, which is $3\,\delta[n - 2]$.

Add them and you get back exactly $x[n]$. This works for any sequence: each sample $x[k]$ is a kick of size $x[k]$ placed at time $k$.

$$x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k]$$

Here $k$ is just a counter that runs over all the sample times; $x[k]$ is the **size** of the kick at time $k$, and $\delta[n - k]$ is an impulse **placed at** time $k$.

![Top: an input broken into three kicks. Middle: each kick gives its own scaled, delayed copy of h. Bottom: the copies add up to the output](fig:ss2-dt-superpose)

**Step 2: what does one kick give?** We know $\delta[n] \to h[n]$.
- By **time invariance**, an impulse placed at time $k$ gives the response placed at time $k$: $\delta[n - k] \to h[n - k]$.
- By **linearity** (scaling), a kick of size $x[k]$ gives a response $x[k]$ times as big: $x[k]\,\delta[n - k] \to x[k]\,h[n - k]$.

**Step 3: add the answers.** By **linearity** again (adding), the input that is the sum of all the kicks gives the sum of all the responses:

```formula
$$y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$$
Each input sample $x[k]$ starts its own copy of $h$, made $x[k]$ times bigger and started at time $k$. The output is the sum of all these copies.
```

So once we know $h[n]$, the output for any input is fixed. Nothing else about the system is needed. This sum is the **convolution sum**; lesson 2 builds the same thing for continuous time and studies how to compute it.

There is a second, equally useful way to read the same sum. Put $m = n - k$ (so $m$ counts "how many samples ago" the kick came). Then $k = n - m$ and

$$y[n] = \sum_{m} h[m]\,x[n - m] = h[0]\,x[n] + h[1]\,x[n - 1] + h[2]\,x[n - 2] + \dots$$

Read it aloud: **the output now is the present input times $h[0]$, plus the input one sample ago times $h[1]$, plus the input two samples ago times $h[2]$, and so on.** The impulse response is a list of **weights** on the present and past inputs.

```example The three-sample system, finished
:::given
$h[0] = h[1] = h[2] = 1$, zero elsewhere.
:::find
$y[n]$ for any input $x[n]$.
:::idea Each input sample is a kick of its own; the answers add up.
:::step Write the weighted sum $y[n] = \sum_m h[m]\,x[n - m]$
$y[n] = h[0]x[n] + h[1]x[n - 1] + h[2]x[n - 2]$
:::step Put in the weights
$y[n] = 1\cdot x[n] + 1\cdot x[n - 1] + 1\cdot x[n - 2]$
:::answer
$\ans{y[n] = x[n] + x[n - 1] + x[n - 2]}$: a 3-point **moving sum**. (Divide by 3 and it is a 3-point moving average.)
Sense check: put in $x[n] = \delta[n]$. Only one term is non-zero at each $n$, and we get 1, 1, 1 at $n = 0, 1, 2$ ✓.
:::remember **y[n] = Σh[m]x[n − m].**
```

```example Output sample by sample
:::given
$h[0] = 1$, $h[1] = 0.5$ (zero elsewhere). Input $x[0] = 2$, $x[1] = 4$ (zero elsewhere).
:::find
The output sequence $y[n]$.
:::idea Write one row for each kick, shifted, and add by columns.
:::step Copy started by the kick $x[0] = 2$: $2\times h[n]$
$2\times1 = 2$ at $n = 0$; $2\times0.5 = 1$ at $n = 1$
:::step Copy started by the kick $x[1] = 4$: $4\times h[n - 1]$
$4\times1 = 4$ at $n = 1$; $4\times0.5 = 2$ at $n = 2$
:::step Add at each $n$
$y[0] = 2$
$y[1] = 1 + 4 = 5$
$y[2] = 2$
:::answer
$\ans{y = 2,\ 5,\ 2}$ for $n = 0, 1, 2$. Sense check with the weights: $y[1] = h[0]x[1] + h[1]x[0] = 4 + 0.5\times2 = 5$ ✓.
:::remember **Scale, shift, add.**
```

The same argument works in continuous time. There the input is not a row of separate kicks but a smooth curve, so we chop it into very thin strips, treat each strip as a small impulse, and let the strips become infinitely thin. The sum becomes an integral. Lesson 2 does this step by step.

```remember
- An LTI system is **completely described** by its impulse response $h(t)$ or $h[n]$.
- Reason: any input is a sum of scaled, shifted impulses; time invariance shifts the response, linearity scales and adds the responses.
- $h[n]$ is the list of weights on the present and past inputs: $y[n] = h[0]x[n] + h[1]x[n - 1] + \dots$
```

## The step response

The unit step $u(t)$ is 0 before $t = 0$ and 1 after it: a switch turned on and left on. It is the most common test input in practice, because it is easy to make (just close a switch), while an impulse is hard to make (an infinitely tall, zero-width spike).

```definition
**Step response** $s(t)$: the output when the input is the unit step $u(t)$, starting at rest. Discrete: $s[n]$ is the output for the input $u[n]$.
```

The step response is not new information. It can be built from $h$, and $h$ can be got back from it.

### Discrete time first: the step is a pile of kicks

The discrete step $u[n]$ is 1 at $n = 0, 1, 2, \dots$ So it is a kick at 0, plus a kick at 1, plus a kick at 2, and so on:

$$u[n] = \delta[n] + \delta[n - 1] + \delta[n - 2] + \dots$$

Each kick $\delta[n - k]$ gives $h[n - k]$. Add them:

$$s[n] = h[n] + h[n - 1] + h[n - 2] + \dots$$

At a given $n$, this adds $h$ at $n$, at $n - 1$, at $n - 2$, ... all the way back. That is simply **every value of $h$ up to and including $n$**:

$$s[n] = \sum_{k=-\infty}^{n} h[k]$$

So the step response is the **running total** of the impulse response.

Going back is easy too. A single kick is "the step minus the step one sample later": $\delta[n] = u[n] - u[n - 1]$. Feed both parts through the system. By linearity and time invariance the output is $s[n] - s[n - 1]$. But the input is $\delta[n]$, so the output must be $h[n]$:

$$h[n] = s[n] - s[n - 1]$$

### Continuous time: the same with areas

In continuous time the running total becomes a **running area** (an integral), and the difference becomes a slope (a derivative).

**From $h$ to $s$.** The step $u(t)$ can be pictured as kicks packed side by side at every moment $\tau \ge 0$, each kick having a tiny area $d\tau$ ($\tau$, "tau", is just a name for the moment of a kick, in seconds). A kick at $\tau$ gives the response $h(t - \tau)\,d\tau$. Add all of them:

$$s(t) = \int_{0}^{\infty} h(t - \tau)\,d\tau$$

Now change the counting variable to $\lambda = t - \tau$ (how long ago the kick came). When $\tau = 0$, $\lambda = t$; when $\tau \to \infty$, $\lambda \to -\infty$; and $d\tau = -d\lambda$. Flipping the limits removes the minus sign:

$$s(t) = \int_{-\infty}^{t} h(\lambda)\,d\lambda$$

**From $s$ to $h$.** Take a short pulse: a step at 0 minus a step at $\Delta$ (a small time), divided by $\Delta$. That is a pulse of width $\Delta$ and height $1/\Delta$, area 1. As $\Delta \to 0$ it becomes $\delta(t)$. By linearity and time invariance its output is $\dfrac{s(t) - s(t - \Delta)}{\Delta}$, which as $\Delta \to 0$ is exactly the slope $\dfrac{ds}{dt}$. So the impulse response is the slope of the step response.

```formula
$$s(t) = \int_{-\infty}^{t} h(\tau)\,d\tau, \qquad h(t) = \frac{ds(t)}{dt}$$
Discrete time: $$s[n] = \sum_{k=-\infty}^{n} h[k], \qquad h[n] = s[n] - s[n - 1]$$
The step response is the running area (running total) of the impulse response.
```

**A water-tank picture.** Let $h(t)$ be the rate at which water flows into a tank (litres per second), and $s(t)$ the water level. The level at time $t$ is all the water that has flowed in up to $t$: the running area under the flow. And the rate of flow is the slope of the level. That is the pair of formulas above.

![h(t) = e^(-t)u(t) (blue) and its running area s(t) = 1 - e^(-t) (green). At t = 1 the shaded area is 0.63](fig:ss2-step-running-area)

The same reasoning goes one more step: the ramp $t\,u(t)$ is the running area of the step, so the **ramp response** is the running area of the step response.

```example Step response of two delayed kicks
:::given
$\given{h(t) = \delta(t - 1) + \delta(t - 3)}$.
:::find
The step response at $t = 2$.
:::idea The step response collects what of h has already come.
:::step Running area of $\delta(t - 1)$: zero before 1, then the area 1 stays
$u(t - 1)$
:::step Running area of $\delta(t - 3)$
$u(t - 3)$
:::step Add
$s(t) = u(t - 1) + u(t - 3)$
:::step At $t = 2$: the first step is on, the second not yet
$s(2) = 1 + 0$
:::answer
$\ans{s(2) = 1}$. Only the impulse at $t = 1$ has been "collected" by time 2; the one at $t = 3$ has not arrived yet.
:::remember **s(t) = area of h up to t.**
```

![The two kicks of h(t) and the staircase s(t) they build: at t = 2 only the first step has been climbed](fig:ss2-two-kicks-staircase)

```example Impulse response from a step response
:::given
Step response $\given{s(t) = (1 - e^{-2t})\,u(t)}$.
:::find
$h(t)$.
:::idea And back: the slope of the step response.
:::step For $t > 0$, $s = 1 - e^{-2t}$. Differentiate $e^{-2t}$
$\dfrac{d}{dt}e^{-2t} = -2e^{-2t}$
:::step So the slope of $1 - e^{-2t}$ is
$0 - (-2e^{-2t}) = 2e^{-2t}$
:::step For $t < 0$, $s = 0$, so the slope is 0
$h = 0$ for $t < 0$
:::step Any jump in $s$ at $t = 0$ would add an impulse. Jump $= s(0^+) - s(0^-)$
$(1 - e^{0}) - 0 = 0$, so no jump and no impulse
:::answer
$\ans{h(t) = 2e^{-2t}\,u(t)}$.
Sense check: total area of $h$ $= 2\times\dfrac12 = 1$, which is the final value of $s$ ✓.
:::remember **h = ds/dt; a jump in s gives an impulse.**
```

```example An integrator
:::given
A block $\dfrac{1}{s}$ (an **integrator**: its output is the running area of its input), starting at rest. Input $u(t)$.
:::find
The output.
:::idea Adding up a steady 1 makes a ramp.
:::step Impulse response of an integrator: the running area of $\delta(t)$
$h(t) = u(t)$
:::step Step response = running area of $h$: area of a height-1 strip from 0 to $t$
$\displaystyle\int_0^t 1\,d\tau = t$ for $t > 0$
:::answer
$\ans{y(t) = t\,u(t)}$, the unit ramp. Integrate a switch-on and you get a steadily growing ramp.
:::remember **1/s: integrate.**
```

```example Discrete step response
:::given
$h[n] = (0.5)^n\,u[n]$, that is $h = 1, 0.5, 0.25, 0.125, \dots$ for $n = 0, 1, 2, 3, \dots$
:::find
$s[n]$ for $n = 0, 1, 2$, and its final value.
:::idea In discrete time: keep adding.
:::step $s[0] = h[0]$
$1$
:::step $s[1] = s[0] + h[1]$
$1 + 0.5 = 1.5$
:::step $s[2] = s[1] + h[2]$
$1.5 + 0.25 = 1.75$
:::step Final value: the whole geometric series $1 + 0.5 + 0.25 + \dots = \dfrac{1}{1 - 0.5}$
$2$
:::answer
$\ans{s = 1,\ 1.5,\ 1.75,\ \dots \to 2}$. Check the way back: $h[2] = s[2] - s[1] = 1.75 - 1.5 = 0.25$ ✓.
:::remember **s[n] = Σh, h[n] = s[n] − s[n − 1].** End: 1/(1 − a).
```

## Impulse response from a differential equation

Many systems are described by a differential equation, such as an RC circuit: $RC\,\dfrac{dy}{dt} + y = x$. How do we get $h(t)$ from such an equation? Take the simplest one and reason it out.

$$\frac{dy}{dt} + a\,y = x(t), \qquad a > 0$$

Put $x = \delta(t)$ and the system at rest.

1. **Before the kick** ($t < 0$): nothing has happened, so $y = 0$.
2. **At the kick:** integrate both sides from just before 0 (written $0^-$) to just after 0 ($0^+$). The left side gives $y(0^+) - y(0^-) + a\!\int_{0^-}^{0^+} y\,dt$. The last integral is over zero width of a finite $y$, so it is 0. The right side is the area of $\delta$, which is 1. So $y(0^+) - 0 = 1$: **the kick makes the output jump to 1.**
3. **After the kick** ($t > 0$): the input is zero again, so $\dfrac{dy}{dt} = -a\,y$. The only function whose slope is $-a$ times itself is $C\,e^{-at}$. From step 2, $y(0^+) = 1$, so $C = 1$.

Joining the three parts: $y(t) = e^{-at}$ for $t > 0$ and 0 before.

```formula
$$\frac{dy}{dt} + a\,y = x(t) \quad\Rightarrow\quad h(t) = e^{-at}\,u(t)$$
The kick puts a jump into the output; after that the system "rings" on its own, by its own equation.
```

The bell picture again: the hammer gives the bell a sudden start, and after that the bell rings with its own natural behaviour.

**The short way (Laplace, Chapter 5).** With zero initial conditions, the Laplace transform turns $\dfrac{dy}{dt}$ into $sY(s)$ and $\delta(t)$ into 1. So $sY + aY = 1$, $Y = \dfrac{1}{s + a}$, and the table gives $e^{-at}u(t)$. This $Y(s)$ for an impulse input is the **transfer function** $H(s)$. You will meet it properly in Chapter 5; here it is only a quick check.

```example First-order system
:::given
$\dfrac{dy}{dt} + y = \delta(t)$, zero initial condition.
:::find
$y(t)$.
:::idea The kick makes a jump to 1, then it dies away.
:::step Compare with $\dfrac{dy}{dt} + a\,y = x$
$a = 1$
:::step The kick makes $y$ jump from 0 to 1; afterwards $y' = -y$
$y = e^{-t}$ for $t > 0$
:::step Before the kick
$y = 0$ for $t < 0$
:::answer
$\ans{y(t) = e^{-t}\,u(t)}$. The $u(t)$ is essential: $e^{-t}$ alone would be non-zero (and huge) for negative $t$, before anything happened.
:::remember **y′ + ay = x → h = e^(−at)u(t).**
```

```example A gain in front
:::given
$\dfrac{dy}{dt} + 3y = 2x(t)$.
:::find
$h(t)$ and the final value of the step response.
:::idea The factor in front makes the jump larger.
:::step The input enters as $2x$, so the kick has area 2 and the jump is 2
$y(0^+) = 2$
:::step After the kick $y' = -3y$
$h(t) = 2e^{-3t}\,u(t)$
:::step Step response: running area of $h$. $\int_0^\infty 2e^{-3t}\,dt = 2\times\dfrac13$
$\dfrac23$
:::answer
$\ans{h(t) = 2e^{-3t}u(t)}$, and the step response settles at $\ans{2/3}$.
Sense check from the equation: when the output has settled, $y' = 0$, so $3y = 2\times1$ and $y = 2/3$ ✓.
:::remember **h = be^(−at)u, end of the step b/a.**
```

```watchout
- The impulse response is defined **at rest**. A response that includes old initial conditions is not $h(t)$.
- $h(t)$ of a physical (causal) system must carry $u(t)$: $e^{-t}$ and $e^{-t}u(t)$ are different answers.
- When you differentiate a step response, check for a **jump at $t = 0$**: a jump of size $J$ adds $J\,\delta(t)$ to $h(t)$. For example $s(t) = e^{-t}u(t)$ jumps by 1, so $h(t) = \delta(t) - e^{-t}u(t)$.
```

## A first look at exponentials and sine waves

Lesson 4 studies this fully; here is the short version, because some exam questions on impulse response ask it.

Feed the system an exponential $e^{st}$ that has been running for all time ($s$ is a constant, possibly complex, unit 1/s). Every delayed copy of an exponential is the **same exponential times a number**: $e^{s(t - \tau)} = e^{-s\tau}\,e^{st}$. The output is a weighted sum of delayed copies of the input, so it is a weighted sum of "number × $e^{st}$", which is just one bigger number × $e^{st}$. The shape survives.

```definition
A signal is an **eigenfunction** (eigen-signal) of a system if the output is the **same signal times a constant**: $x(t) \to k\,x(t)$. The constant $k$ is the **eigenvalue**.
For every LTI system, $e^{st}$ (with complex $s$) is an eigenfunction:
$$e^{st} \to H(s)\,e^{st}$$
where the number $H(s)$ depends on the system and on $s$, not on $t$.
```

```remember
- An LTI system **never creates new frequencies**. A sinusoid in gives a sinusoid of the **same frequency** out (in steady state); only amplitude and phase change.
- $e^{-\alpha t}\sin\omega t$ (made of the exponentials with $s = -\alpha \pm j\omega$) comes out as $Ke^{-\alpha t}\sin(\omega t + \phi)$: same $\alpha$, same $\omega$.
- $\sin\omega t \to |H(j\omega)|\sin(\omega t + \angle H(j\omega))$ in steady state.
```

## How the exam asks it

```remember
- Impulse response $h(t)$: output for $\delta(t)$, starting at rest. It fully describes an LTI system.
- Discrete: $y[n] = \sum_k h[k]\,x[n - k] = h[0]x[n] + h[1]x[n-1] + \dots$; $h = 1, 1, 1$ (at $n = 0, 1, 2$) gives a 3-point moving sum.
- Step response $s(t) = \int_{-\infty}^{t} h\,d\tau$ (running area), so $h(t) = ds/dt$. Discrete: $s[n] = \sum_{k \le n} h[k]$, $h[n] = s[n] - s[n-1]$.
- Ramp response = running area of the step response.
- From $y' + ay = x$: $h(t) = e^{-at}u(t)$; $H(s) = \dfrac{1}{s + a}$.
- Integrator ($1/s$): $h = u(t)$, step response $= t\,u(t)$.
- $e^{st}$ is an eigenfunction: output $= H(s)\,e^{st}$.
```

**Typical GATE-style question:** The step response of an LTI system is (1 − e^{−2t})u(t). Its impulse response is (A) e^{−2t}u(t) (B) 2e^{−2t}u(t) (C) (1 − e^{−2t})u(t) (D) δ(t). Answer: (B)
