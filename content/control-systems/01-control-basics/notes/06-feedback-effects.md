## What negative feedback buys, and what it costs

In topic 1 we saw feedback in action with plain numbers: a disturbance was divided by 501, a drift in the plant was divided by about 450. In topic 4 we derived the loop formula $T = \frac{G}{1 + GH}$. Now we put the two together and find out **exactly** what feedback does to a system, and why.

Think of feedback as a bargain at a shop. You **pay with gain** (the overall gain falls by the factor $1 + GH$). In return you **buy** accuracy, steadiness against disturbances, and speed. The one danger is that, if you push the bargain too far, the system may start to swing (instability).

Throughout this topic:
- $G$ = forward-path transfer function (amplifier, controller, plant);
- $H$ = feedback-path transfer function (sensor);
- $GH$ = loop gain; $T = \frac{C}{R} = \frac{G}{1 + GH}$ = closed-loop transfer function.

```remember
| Effect of negative feedback | Why |
|---|---|
| **Overall gain falls** from $G$ to $\dfrac{G}{1 + GH}$ | the fed-back signal opposes the input |
| **Sensitivity to parameter changes falls** by the factor $1 + GH$ | the loop corrects any change it can see (derived below) |
| **Disturbances and noise inside the loop are reduced** by $1 + GH$ | the error drives the correction |
| **Bandwidth increases** (faster response) | the loop pushes the poles further left |
| **Stability can change**: it can make a stable system unstable or an unstable one stable | the closed-loop poles move with the gain |

Feedback does **not** reduce bandwidth, and does **not** increase sensitivity.
```

Let us earn every row of this table.

## 1. The overall gain falls, and stops depending on $G$

From $T = \frac{G}{1 + GH}$: the bottom is bigger than 1 (for positive $GH$), so $T < G$. Feedback costs gain.

Now see what happens when the loop gain is **large**, $GH \gg 1$ (much bigger than 1). Then $1 + GH \approx GH$, and

$$T \approx \frac{G}{GH} = \frac1H$$

The overall gain depends **only on $H$**, not on $G$. This is the secret of every op-amp circuit. The op-amp's own gain $G$ is huge (about $10^5$) but changes a lot with temperature and from chip to chip. Two resistors set $H$. The circuit gain is $\frac1H$, as steady as the resistors.

```example Worked example 1: an op-amp amplifier
An amplifier with $G = 100\,000$ has feedback $H = 0.01$ (set by two resistors). Find the overall gain, and the gain if $G$ falls to half.
:::given
$G = 100\,000$, $H = 0.01$; then $G = 50\,000$.
:::find
$T$ in both cases.
:::idea With much loop gain only the two resistors count.
:::step Loop gain
$GH = 100\,000\times0.01 = 1000$
:::step Overall gain
$T = \dfrac{100\,000}{1 + 1000} = \dfrac{100\,000}{1001} = 99.90$
:::step Half the forward gain: loop gain
$50\,000\times0.01 = 500$
:::step Overall gain
$T = \dfrac{50\,000}{501} = 99.80$
:::answer
$G$ fell by 50 %, but $T$ only moved from 99.90 to 99.80, a 0.1 % change. Both are close to $\frac1H = 100$.
:::more **From ten thousand to a hundred:** you give away 99.9% of the gain. What for? For a value that depends only on two resistors: exact, steady, cheap.

**Wrong turns**
- "Gain halves, so output halves."
- H = 0.01 → gain 0.01: it is 1/H.

**How exact is "100"?** The error is $\dfrac{1}{GH} = 0.1\%$. If you want 0.01%: ten times more loop gain.

**The story:** in 1927 Harold Black sat on a ferry in New York and thought about amplifiers that distorted telephone calls. He wrote the idea on his newspaper: give a part of the output back to the input, in opposite sense. His patent took nine years, for nobody believed that throwing gain away could be useful. Today it is in every op-amp circuit.

**At high frequency** G falls, and so does the exactness.
:::remember **T ≈ 1/H.**
```

## 2. Sensitivity: how much a part's change shows in the output

A part of a system never stays exactly at its nominal value. A motor heats up, a transistor ages, a resistor has a ±5 % tolerance. We want a number that says how badly the **overall** transfer function suffers.

```definition
The **sensitivity** of the overall transfer function $T$ to a parameter $K$ is the per-unit change of $T$ divided by the per-unit change of $K$:
$$S_K^T = \frac{\Delta T/T}{\Delta K/K} = \frac{\partial T}{\partial K}\cdot\frac{K}{T}$$
"If $K$ changes by 1 %, $T$ changes by $S$ %." It has no unit. Small sensitivity is good.
```

**Open loop.** $T = G$. A 10 % change in $G$ is a 10 % change in $T$. Formally, $\frac{\partial T}{\partial G} = 1$ and $\frac{G}{T} = 1$, so $S_G^T = 1$.

**Closed loop, to the forward path $G$.** $T = \frac{G}{1 + GH}$. Differentiate with the quotient rule, $\frac{d}{dG}\left(\frac{u}{v}\right) = \frac{u'v - uv'}{v^2}$, with $u = G$ ($u' = 1$) and $v = 1 + GH$ ($v' = H$):

$$\frac{\partial T}{\partial G} = \frac{1\cdot(1 + GH) - G\cdot H}{(1 + GH)^2} = \frac{1}{(1 + GH)^2}$$

and $\frac{G}{T} = G\cdot\frac{1 + GH}{G} = 1 + GH$. Multiply:

$$S_G^T = \frac{1}{(1 + GH)^2}\times(1 + GH) = \frac{1}{1 + GH}$$

**Closed loop, to the feedback path $H$.** Now $u = G$ is a constant ($u' = 0$) and $v = 1 + GH$ ($v' = G$):

$$\frac{\partial T}{\partial H} = \frac{0 - G\cdot G}{(1 + GH)^2} = \frac{-G^2}{(1 + GH)^2}, \qquad \frac{H}{T} = \frac{H(1 + GH)}{G}$$

$$S_H^T = \frac{-G^2}{(1 + GH)^2}\times\frac{H(1 + GH)}{G} = \frac{-GH}{1 + GH}$$

When $GH$ is large this is about $-1$. That matches section 1: $T \approx \frac1H$, so a 1 % rise in $H$ gives about a 1 % **fall** in $T$. The loop can correct a fault in $G$ because it **measures the output through $H$**; but if $H$ itself is wrong, the loop has no way of knowing. It faithfully obeys a wrong measurement. A wrong speedometer makes a careful driver drive at the wrong speed.

```formula
- Open loop $T = G$: $S_G^T = 1$ (a 10 % change in $G$ gives a 10 % change in the output).
- Closed loop $T = \dfrac{G}{1 + GH}$: $\fx{S_G^T = \dfrac{1}{1 + GH}}$ (a change in the forward path is divided by $1 + GH$).
- But to the feedback element: $S_H^T = \dfrac{-GH}{1 + GH} \approx -1$ when $GH$ is large. **The feedback element must be accurate**; a 1 % error in $H$ gives about a 1 % error in $T$.
```

```example Worked example 2: an amplifier with a loose tolerance
An amplifier of gain $\given{200 \pm 20\%}$ is used with negative feedback of $\given{H = 0.045}$. Find the overall gain and its tolerance.
:::given
$G = 200$, change $\pm 20\%$; $H = 0.045$.
:::find
$T$ and its tolerance.
:::idea The gain goes down ten times, and so does its error.
:::step Loop gain
$GH = 200\times0.045 = 9$
:::step Overall gain. $\fx{T = G/(1 + GH)}$
$T = \dfrac{200}{1 + 9} = 20$
:::step Sensitivity. $\fx{S = 1/(1 + GH)}$
$S = \dfrac{1}{10} = 0.1$
:::step Change in $T$
$0.1\times20\% = 2\%$
:::answer
$\ans{T = 20 \pm 2\%}$
**Exact check** with $G = 240$: $GH = 10.8$, $T = 240/11.8 = 20.34$, about $+1.7\%$. With $G = 160$: $GH = 7.2$, $T = 160/8.2 = 19.51$, about $-2.4\%$. The sensitivity method gives the middle of these, quickly. Gain fell 10 times, and so did the spread: that is the bargain feedback offers.
:::more **The bargain:** divide the gain by 10, and the tolerance is divided by 10 as well.

**Wrong turns**
- 20 ± 20%: the feedback forgotten.
- $S = \dfrac{1}{GH} = 0.111$: near, but the 1 counts at such small loop gain.

**Why are the exact values not even (+1.7, −2.4)?** The curve T(G) is bent: it flattens for larger G. The sensitivity is the slope at the middle. For small changes both agree; for ±20% there is a little difference.

**Design backwards:** gain 20 wanted with at most 1%: S = 0.05: $1 + GH = 20$: so G must be 400, H = 0.0475. This is a typical exam question: from the tolerance to $1 + GH$, to G, to H.

**What if H itself has 1% tolerance?** Then T has nearly 1% more: feedback does not help there.
:::remember **S = 1/(1 + GH).**
```

![Bars of the gain spread: open loop −20 % to +20 %; closed loop about −2.4 % to +1.7 %](fig:ct1-sens-bars)

```example Worked example 3: which part needs the expensive component?
A loop has $G = 50$ and $H = 0.18$. (a) Find $T$. (b) $G$ drifts down 20 %: how much does $T$ change? (c) $H$ drifts up 1 %: how much does $T$ change?
:::given
$G = 50$, $H = 0.18$.
:::find
$T$, and the effect of each drift.
:::idea The loop forgives errors in G but not in H.
:::step Loop gain
$GH = 50\times0.18 = 9$
:::step (a) Overall gain
$T = \dfrac{50}{1 + 9} = 5$
:::step (b) $S_G^T = \dfrac{1}{1 + 9}$
$0.1$
:::step Change in $T$
$0.1\times(-20\%) = -2\%$
:::step (c) $S_H^T = \dfrac{-9}{1 + 9}$
$-0.9$
:::step Change in $T$
$-0.9\times(+1\%) = -0.9\%$
:::answer
(a) $\ans{T = 5}$; (b) about $-2\%$; (c) about $-0.9\%$.
A 20 % fault in $G$ hurts less than a 1 % fault in $H$ hurts per per cent. Spend money on the **sensor**, not on the amplifier.
:::more **The scale and the hand:** if your kitchen scale is wrong, you will weigh wrong, however careful your hand is. The hand (G) is corrected by looking at the scale (H); the scale by nobody.

**Wrong turns**
- Sign: H up → T **down**: since more is fed back.
- $S_H = -1$ exactly: only for very large loop gain; here −0.9.

**Sum rule:** $S_G - S_H = 0.1 + 0.9 = 1$ ✓ always.

**Per per cent:** 1% in G: 0.1%; 1% in H: 0.9%: nine times worse: = GH.

**Where the money goes:** a drive: a cheap motor, but an exact tachometer or encoder. A voltage regulator: an ordinary transistor, but a precise reference diode. Exam papers ask it as: "the output is most sensitive to changes in the parameter of …": the **feedback** element.
:::remember **S_G = 1/(1 + GH), S_H ≈ −1.** Spend money on the sensor.
```

## 3. Disturbance rejection

Take the loop with a disturbance $D$ entering between $G_1$ (controller) and $G_2$ (plant), unity feedback. Topic 4 found, by superposition,

$$C = \frac{G_1G_2}{1 + G_1G_2}R + \frac{G_2}{1 + G_1G_2}D$$

Without feedback, $D$ would reach the output as $G_2D$. With feedback, it is $\frac{G_2D}{1 + G_1G_2}$: **divided by $1 + G_1G_2$**. A big controller gain $G_1$ (the part **before** the point where $D$ enters) makes the upset small.

![Output change after a unit step disturbance: about 1 with no feedback, 1/5 with loop gain 4, 1/20 with loop gain 19; the bigger the loop gain, the smaller and quicker the upset](fig:ct1-dist-reject)

That is why an AVR holds the terminal voltage almost constant when the load changes, and a governor holds the speed when the grid demand changes.

**But not every kind of noise is rejected.** Noise that enters at the **sensor** (in the feedback path) looks to the loop exactly like a change in the reference. The loop cannot tell them apart, so it "corrects" the output to follow the noise. This is the same lesson as $S_H^T \approx -1$: the loop is only as good as its measurement.

```example Worked example 4: how much loop gain do we need?
A plant $G_2 = \dfrac{1}{s + 1}$ suffers a step load disturbance. We want its steady effect on the output to be at most 5 % of what it would be without feedback. A controller $G_1 = K$ (a plain gain) is put before the plant, with unity feedback. Find the least $K$.
:::given
$G_2 = \dfrac{1}{s + 1}$, $G_1 = K$, unit step $D$.
:::find
Least $K$ for at most 5 % of the open-loop upset.
:::idea How many times weaker must the upset be?
:::step Without feedback: steady effect $= G_2(0)$
$\dfrac{1}{0 + 1} = 1$
:::step With feedback: steady effect $= \dfrac{G_2(0)}{1 + K\,G_2(0)}$
$\dfrac{1}{1 + K}$
:::step Require at most 5 % of 1
$\dfrac{1}{1 + K} \le 0.05$
:::step Turn it over
$1 + K \ge 20$
$K \ge 19$
:::answer
$\ans{K \ge 19}$. This is the bottom curve in the figure above.
:::more **Think in "times weaker":** 5% means 20 times weaker: $1 + K = 20$. One subtraction, finished.

**Wrong turns**
- K = 20: the 1 forgotten.
- $\dfrac{K}{1 + K}\le0.05$: that is the way of R.
- Turning the inequality: larger K is better, so "at least 19".

**Speed too:** pole at $-(1 + K) = -20$: the upset is not only small but also dies 20 times faster.

**What if the plant had DC gain 2?** Without: 2; with: $\dfrac{2}{1 + 2K}$; ratio $\dfrac{1}{1 + 2K}$: K = 9.5.

**To get exactly zero** no finite K is enough: put $\dfrac{K_i}{s}$ in the controller.

**The price:** the controller must be able to give this much, and noise of the sensor is amplified by 19 as well.
:::remember **1 + K ≥ 20.**
```

## 4. Bandwidth increases: the response gets faster

### The general result for a first-order system

Take a forward path $G(s) = \frac{K}{s + a}$ (gain $K$, one pole at $-a$, time constant $\frac1a$) and close a unity negative feedback loop round it:

$$T(s) = \frac{\frac{K}{s + a}}{1 + \frac{K}{s + a}}$$

Multiply top and bottom by $(s + a)$:

$$T(s) = \frac{K}{s + a + K}$$

Read off three facts:
- **The pole moves** from $-a$ to $-(a + K)$: farther left, so faster.
- **The time constant** falls from $\frac1a$ to $\frac{1}{a + K}$.
- **The DC gain** falls from $G(0) = \frac{K}{a}$ to $T(0) = \frac{K}{a + K}$.

![Left: closing the loop moves the pole from −a to −(a + K). Right: step responses scaled to end at 1; the closed loop (time constant 0.09 s) rises 11 times faster than the open loop (1 s), for a = 1 and K = 10](fig:ct1-bw-pole)

### Why a pole farther left means more bandwidth

**Bandwidth** is the range of frequencies the system passes well: the frequency at which the gain has fallen to $\frac{1}{\sqrt2} = 0.707$ of its DC value (the "−3 dB point"). For a first-order system $\frac{K}{s + a}$, put $s = j\omega$:

$$|G(j\omega)| = \frac{K}{\sqrt{a^2 + \omega^2}}$$

At $\omega = 0$ this is $\frac{K}{a}$. At $\omega = a$ it is $\frac{K}{\sqrt{2a^2}} = \frac{K}{a\sqrt2}$, which is $0.707$ of the DC value. So **the bandwidth of a first-order system equals the distance of its pole from the origin**: $\omega_{BW} = a$.

After closing the loop the pole is at $-(a + K)$, so the bandwidth becomes $a + K$. Bigger.

![Gain divided by DC gain against frequency: the open loop 10/(s + 1) falls to 0.707 at 1 rad/s; the closed loop 10/(s + 11) at 11 rad/s](fig:ct1-bw-freq)

**Speed and bandwidth are the same fact.** A system that can follow fast wiggles in its input (wide bandwidth) can also follow a sudden step quickly (small time constant). Here $\tau = \frac{1}{\omega_{BW}}$.

**Gain × bandwidth stays the same.** Open loop: $\frac{K}{a}\times a = K$. Closed loop: $\frac{K}{a + K}\times(a + K) = K$. Feedback trades DC gain for bandwidth, one for one. (This is the "gain-bandwidth product" of op-amps.)

```formula
For $G = \dfrac{K}{s + a}$ with unity negative feedback:
$$T = \frac{K}{s + a + K}: \quad \text{pole } -a \to -(a + K),\quad \tau = \frac{1}{a} \to \frac{1}{a + K},\quad \omega_{BW} = a \to a + K$$
DC gain $\frac{K}{a} \to \frac{K}{a + K}$; gain × bandwidth $= K$ in both cases.
```

```example Worked example 5: feedback speeds up a first-order system
$G(s) = \dfrac{10}{s + 1}$ is put in a unity negative feedback loop. Compare the open-loop and closed-loop pole, time constant, bandwidth and DC gain.
:::given
$G = \dfrac{10}{s + 1}$ ($K = 10$, $a = 1$), $H = 1$.
:::find
Closed-loop transfer function and its numbers.
:::idea Feedback gives away gain and gets speed.
:::step Loop formula
$T = \dfrac{10/(s + 1)}{1 + 10/(s + 1)}$
:::step Multiply top and bottom by $(s + 1)$
$T = \dfrac{10}{s + 1 + 10} = \dfrac{10}{s + 11}$
:::step Poles and time constants
open loop: $s = -1$, $\tau = 1$ s; closed loop: $s = -11$, $\tau = \tfrac{1}{11} = 0.091$ s
:::step Bandwidths (= pole distance)
1 rad/s → 11 rad/s
:::step DC gains
open loop $G(0) = 10$; closed loop $T(0) = \tfrac{10}{11} = 0.91$
:::answer
$\ans{\text{pole } -1 \to -11:\ 11 \text{ times faster; DC gain } 10 \to 0.91}$
Check gain × bandwidth: $10\times1 = 10$ and $0.91\times11 = 10$ ✓.
:::more **Two shops, one budget:** gain × bandwidth = 10 stays the same. You may choose: much gain and slow, or little gain and fast.

**Wrong turns**
- Time constant 11 s: it gets **shorter**.
- DC gain $\frac{10}{1} = 10$ for the closed loop.

**With the quick rule:** $a + K = 11$ ✓.

**In op-amps** this is the "gain-bandwidth product": 1 MHz: gain 100 → 10 kHz, gain 10 → 100 kHz: the same law.

**Settling:** open loop $4\tau = 4$ s; closed 0.36 s.

**Is feedback the creator of speed?** The plant is not faster. At the start the error is large, so the controller pushes with ten times the final force and then eases off. If the actuator cannot give so much (saturation), the gain in speed is lost. Good to remember in practice.
:::remember **Gain × bandwidth stays.**
```

## 5. Feedback changes stability, both ways

Closing a loop moves the poles (Worked example 5 moved $-1$ to $-11$). Moving poles can push them **into** the right half, or pull them **out** of it.

![Left: a stable plant K/(s + 1)³ in a unity loop settles for K = 2 but swings with growing amplitude for K = 12. Right: the unstable plant 1/(s − 1) runs away on its own, but with feedback gain 3 its pole moves to −2 and the output settles](fig:ct1-fb-stability)

### A stable plant made unstable by too much gain

$G = \frac{K}{(s + 1)^3}$ is stable on its own (three poles at $-1$). With unity feedback the characteristic equation is $1 + G = 0$:

$$(s + 1)^3 + K = 0 \quad\Rightarrow\quad s^3 + 3s^2 + 3s + 1 + K = 0$$

As $K$ grows the poles move. At the gain where a pair just reaches the $j\omega$ axis, $s = j\omega$ must satisfy the equation. Put $s = j\omega$ (using $j^2 = -1$, $j^3 = -j$):

$$-j\omega^3 - 3\omega^2 + 3j\omega + 1 + K = 0$$

Both the real part and the imaginary part must be zero:
- imaginary: $-\omega^3 + 3\omega = 0$, so $\omega^2 = 3$;
- real: $-3\omega^2 + 1 + K = 0$, so $-9 + 1 + K = 0$, giving $K = 8$.

So the loop is stable for $K < 8$ and unstable for $K > 8$ (Chapter 3 gets the same answer by the Routh test). Each pass round the loop the correction arrives late (three lags of $\frac{1}{s+1}$ each) and, with a big gain, too strong: the shower story of topic 1.

### An unstable plant made stable by feedback

$G = \frac{1}{s - 1}$ has a pole at $+1$: left alone, its output grows like $e^t$ (an inverted pendulum, a balancing scooter). Put a gain $K$ in front and close a unity loop:

$$T = \frac{\frac{K}{s - 1}}{1 + \frac{K}{s - 1}} = \frac{K}{s - 1 + K}$$

The pole is at $s = 1 - K$. For $K > 1$ it is in the left half: **stable**. Your hand balancing a stick on your palm is exactly this: an unstable plant kept upright by feedback from your eyes.

```example Worked example 6: stabilising an unstable plant
For $G = \dfrac{1}{s - 1}$ with a gain $K = 3$ in front and unity negative feedback, find the closed-loop pole and the final output for a unit step.
:::given
$G = \dfrac{1}{s - 1}$, $K = 3$, $H = 1$.
:::find
Closed-loop pole and $c(\infty)$.
:::idea Feedback can pull a runaway pole to the left, if the gain is large enough.
:::step Closed loop
$T = \dfrac{3}{s - 1 + 3} = \dfrac{3}{s + 2}$
:::step Pole
$s = -2$: left half, stable
:::step Final value for a unit step: DC gain
$T(0) = \dfrac{3}{2} = 1.5$
:::answer
Pole at $\ans{-2}$; output settles at $\ans{1.5}$. With $K = 0.5$ the pole would be at $+0.5$: still unstable. Enough gain is needed.
:::more **Balancing a stick on your hand:** left alone, it falls (pole on the right). With eyes and hand quick enough it stands. Too slow or too gentle a hand (small K): it falls all the same.

**Wrong turns**
- "Unstable plant, so the system is unstable": the closed loop decides.
- K > −1 or K > 0: from $s = 1 - K < 0$: **K > 1**.

**Here more gain is needed, not less:** usually too much gain makes a system unstable; with an unstable plant too little does. With more poles there is often a **window**: not too little, not too much.

**Final value 1.5, not 1:** type 0 loop; $T(0) = \dfrac{K}{K - 1}$: larger than 1! For large K near to 1.

**Real things:** rockets, magnetic levitation trains, modern fighter aircraft: all unstable by themselves, held only by feedback.
:::remember **s − 1 + K = 0: K > 1.**
```

## The cost side of the bargain

- **Gain is lost**, by the factor $1 + GH$. It must be made up with a bigger amplifier (cheap today).
- **A sensor is needed**, and it must be accurate ($S_H^T \approx -1$) and quiet (its noise is not rejected).
- **More parts, more cost** (topic 1).
- **The risk of instability** (section 5).

## How the exam asks it

```remember
- Negative feedback: lowers gain by $1 + GH$ ($T \approx \frac1H$ when $GH$ is large); lowers sensitivity ($S_G^T = \frac{1}{1 + GH}$); rejects disturbances inside the loop (divided by $1 + GH$); widens bandwidth ($a \to a + K$ for a first-order loop); may change stability either way.
- Open-loop sensitivity is 1.
- The feedback element itself must be accurate: $S_H^T = \frac{-GH}{1 + GH} \approx -1$. Sensor noise is not rejected.
- First-order loop $\frac{K}{s + a}$: closed-loop pole $-(a + K)$, time constant $\frac{1}{a + K}$, gain × bandwidth $= K$ constant.
```

```watchout
- "Negative feedback reduces bandwidth" is **false**: it increases it.
- "Negative feedback increases sensitivity" is **false**: it reduces it (except to $H$).
- A closed loop is not automatically stable: too much gain around a lagging plant makes it oscillate.
- Sensitivity is a **ratio of per-unit changes**, not a ratio of the changes themselves.
```

**Typical GATE-style question:** For $T = \frac{G}{1+GH}$ with $GH = 99$, the sensitivity of $T$ to $G$ is (A) 1 (B) 0.1 (C) 0.01 (D) 99. Answer: (C), $S = \frac{1}{1 + GH} = \frac{1}{100}$.
