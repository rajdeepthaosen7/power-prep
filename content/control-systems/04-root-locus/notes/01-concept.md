## The story: turning up a gain knob

Think of a motor that turns a dish antenna to point at a satellite. A sensor measures where the dish points, the error (wanted angle minus actual angle) goes to an amplifier, and the amplifier drives the motor. The amplifier has a **gain knob**. The gain is the number $K$ by which the amplifier multiplies the error.

Now turn the knob slowly and watch the dish after a sudden change of target:

- **Small $K$:** the dish creeps to the new angle. Slow, but no overshoot.
- **Bigger $K$:** it moves faster, goes a little past the target, and settles.
- **Much bigger $K$:** it swings past, comes back, swings again, like a child on a swing.
- In many systems, **too much $K$** makes the swinging grow instead of die out. The system is **unstable**.

Why does one knob change the behaviour so much? From chapters 2 and 3 we know the answer: the response is decided by the **closed-loop poles**. Real poles far to the left give a quick, smooth response; complex poles give oscillation; a pole in the right half of the $s$-plane means instability. **Turning the knob moves the closed-loop poles.**

The **root locus** is simply the map of where the closed-loop poles travel as the knob goes from $K = 0$ to $K = \infty$. One picture answers, for every $K$ at once: Is it stable? How much does it overshoot? How fast is it?

![A feedback loop with a gain knob K in the forward path, G(s) after it and H(s) in the feedback path](fig:ct4-loop)

## The symbols we need

Before any working, let us name every symbol.

```definition
- $s$: the complex frequency, $s = \sigma + j\omega$. Each value of $s$ is a **point** of the $s$-plane. $\sigma$ is the real part (unit 1/s), $\omega$ the imaginary part (rad/s). Example: $s = -2 + j3$ is 2 units left of the vertical axis and 3 units up.
- $K$: the **gain** set by the knob. A plain number, no unit, $K \ge 0$. Example: $K = 5$.
- $G_0(s)$: the loop transfer function with $K$ taken out, so $G(s)H(s) = K\,G_0(s)$. Write it as a fraction $G_0(s) = \dfrac{N(s)}{D(s)}$.
- **Open-loop poles**: the roots of $D(s) = 0$, drawn as **×**. **Open-loop zeros**: the roots of $N(s) = 0$, drawn as **○**. These are fixed; the knob does not move them.
- $P$ = number of open-loop poles, $Z$ = number of finite open-loop zeros. Example: $G_0 = \dfrac{s + 3}{s(s + 1)}$ has $P = 2$ (at 0 and −1) and $Z = 1$ (at −3).
- **Closed-loop poles**: the roots of the characteristic equation below. These **do** move when $K$ changes.
```

Where does the characteristic equation come from? For the loop in the picture, the closed-loop transfer function is

$$T(s) = \frac{C(s)}{R(s)} = \frac{K\,G(s)}{1 + K\,G(s)H(s)} = \frac{K\,G(s)}{1 + K\,G_0(s)}$$

The closed-loop poles are the values of $s$ that make the denominator zero. So $1 + KG_0(s) = 0$. Put $G_0 = N/D$ and multiply every term by $D(s)$:

$$D(s) + K\,N(s) = 0$$

```formula
**Characteristic equation (negative feedback):**
$$1 + K\,G_0(s) = 0 \quad\Longleftrightarrow\quad D(s) + K\,N(s) = 0$$
The **root locus** is the path of the roots of this equation in the $s$-plane as $K$ goes from 0 to ∞.
```

## Watching the poles move: $K/(s(s + 2))$

Let us take the simplest real case and actually **solve** for the poles at several values of $K$. Take $G(s)H(s) = \dfrac{K}{s(s + 2)}$. Here $N(s) = 1$ and $D(s) = s(s + 2) = s^2 + 2s$. The open-loop poles are $0$ and $-2$.

Characteristic equation: $s^2 + 2s + K = 0$. By the quadratic formula,

$$s = \frac{-2 \pm \sqrt{4 - 4K}}{2} = \frac{-2 \pm 2\sqrt{1 - K}}{2} = -1 \pm \sqrt{1 - K}$$

Now just put numbers in:

| $K$ | $\sqrt{1 - K}$ | Closed-loop poles | What the response does |
|---|---|---|---|
| 0 | 1 | $0$ and $-2$ | (no feedback acting) |
| 0.5 | 0.707 | $-0.29$ and $-1.71$ | slow, no overshoot |
| 0.75 | 0.5 | $-0.5$ and $-1.5$ | a bit faster, no overshoot |
| 1 | 0 | $-1$ and $-1$ (equal) | critically damped |
| 2 | $j1$ | $-1 \pm j1$ | quick, small overshoot |
| 5 | $j2$ | $-1 \pm j2$ | oscillates more |
| 10 | $j3$ | $-1 \pm j3$ | oscillates a lot |

(For $K > 1$, $1 - K$ is negative, and the square root of a negative number $-a$ is $j\sqrt{a}$. That is why the poles become complex.)

Mark these poles on the $s$-plane and the motion is plain to see:

![Closed-loop poles of s² + 2s + K = 0 for K = 0, 0.5, 0.75, 1, 2, 5 and 10: two real poles slide together, meet at −1, then split up and down the line σ = −1](fig:ct4-moving)

Read the picture slowly. Five facts come out, and each one is a general rule we will prove later:

1. At $K = 0$ the poles sit **exactly on the open-loop poles** (0 and −2).
2. As $K$ grows, the two real poles **slide towards each other** along the real axis.
3. At $K = 1$ they **meet** at −1. This meeting point is called the **breakaway point**.
4. For $K > 1$ they **leave the real axis** and move up and down along the line $\sigma = -1$, as a **mirror pair**.
5. They never go to the right of $\sigma = -1$, so they never cross into the right half plane: **stable for every $K > 0$**.

How does this match the response? Compare $s^2 + 2s + K$ with the standard second-order form $s^2 + 2\zeta\omega_n s + \omega_n^2$ (chapter 2; $\zeta$ = damping ratio, $\omega_n$ = natural frequency in rad/s). Then $\omega_n^2 = K$, so $\omega_n = \sqrt K$, and $2\zeta\omega_n = 2$, so $\zeta = 1/\sqrt K$. At $K = 0.5$, $\zeta = 1.41$ (overdamped). At $K = 2$, $\zeta = 0.707$. At $K = 10$, $\zeta = 0.316$. More gain, less damping.

![Step responses of the closed loop K/(s² + 2s + K) for K = 0.5, 2 and 10: slow and smooth, quick with small overshoot, fast but swinging](fig:ct4-steps)

So the whole knob story is in one picture. Here it is drawn as a continuous path:

![Root locus of K/(s(s+2)): the two poles meet at −1 and split up and down](fig:ct4-simple)

```example Poles of K/(s(s + 2)) for a given K
:::given
$G(s)H(s) = \dfrac{K}{s(s + 2)}$, characteristic equation $s^2 + 2s + K = 0$.
:::find
(a) The closed-loop poles at $K = 26$. (b) The $K$ for critical damping.
:::idea Turn up K and watch where the roots go.
:::step Roots are $-1 \pm \sqrt{1 - K}$; put $K = 26$
$1 - 26 = -25$
:::step Square root of a negative number
$\sqrt{-25} = j5$
:::step Poles
$\ans{s = -1 \pm j5}$
:::step Critical damping means two equal real poles, so the square root must be zero
$1 - K = 0$
:::step Solve
$\ans{K = 1}$
:::answer
(a) $-1 \pm j5$. (b) $K = 1$, with both poles at −1. Sense check: the pole pair stays on the line $\sigma = -1$ for every $K > 1$, as the picture shows ✓.
:::more **Two trains on one track run at each other, meet at −1, and then leave the track, one up, one down.**

**Wrong turns**
- Poles 0 and −2 given as the answer: these are the **open-loop** poles, true only for K = 0.
- √(1 − 26) = 5: the j lost: poles 4 and −6: "unstable".
- Critical at K = 4: from b² = 4c with a slip: 4 = 4K: K = 1 ✓.

**The trip with K**

| K | poles | behaviour |
|---|---|---|
| 0 | 0, −2 | open loop |
| 0.75 | −0.5, −1.5 | slow, no overshoot |
| 1 | −1, −1 | critical |
| 2 | −1 ± j1 | ζ = 0.707 |
| 26 | −1 ± j5 | ζ = 0.196, 53% overshoot |

**What gets better with K, what worse?** Rise time and steady error get better; overshoot worse; the settling time stays 4 s from K = 1 on, since σ = 1 does not move. A typical statement question.

**Could it ever get unstable?** No: the line stays at −1. A second-order system without zeros on the right is stable for every K: on paper. In the real world small extra time constants bend the lines to the right.
:::remember **Equal roots = critical damping.**
```

## Why we need a smarter way

For a second-order system we could solve the quadratic. Now try $\dfrac{K}{s(s + 1)(s + 2)}$. The characteristic equation is $s^3 + 3s^2 + 2s + K = 0$, a cubic. Solving a cubic again and again for every $K$ by hand is hopeless.

So we turn the question around. Instead of "for this $K$, where are the poles?", we ask:

> **Pick any point $s$ in the plane. Is there some positive $K$ that puts a closed-loop pole exactly here? If yes, what is that $K$?**

The answer comes from two simple conditions.

## The angle and magnitude conditions

Start from the characteristic equation and move the 1 across:

$$1 + K\,G_0(s) = 0 \quad\Longrightarrow\quad K\,G_0(s) = -1$$

Think of a complex number as an **arrow**: it has a length and a direction (angle). The number $-1$ is an arrow of **length 1** pointing to the **left**, that is at angle $180^\circ$.

Now $K$ is a positive real number. Multiplying by a positive number **stretches** an arrow but does **not turn** it. So:

- **Direction:** $G_0(s)$ itself must point to the left. Its angle must be $180^\circ$. Turning a further full circle ($360^\circ$) points the same way, so $180^\circ, 540^\circ, -180^\circ, \dots$ all count: any **odd multiple of 180°**.
- **Length:** $K \times |G_0(s)| = 1$, so $K = 1/|G_0(s)|$.

```formula
$$\textbf{Angle condition:}\quad \angle G_0(s) = \pm180^\circ(2q + 1), \quad q = 0, 1, 2, \dots$$
$$\textbf{Magnitude condition:}\quad K = \frac{1}{|G_0(s)|} = \frac{\prod\text{(distances from poles)}}{\prod\text{(distances from zeros)}}$$
```

- The **angle condition** decides **whether a point is on the locus**. It does not involve $K$ at all.
- The **magnitude condition** then gives the **value of $K$** at that point.

### Measuring the angle and the length with arrows

Write $G_0$ in factors: $G_0(s) = \dfrac{(s - z_1)(s - z_2)\cdots}{(s - p_1)(s - p_2)\cdots}$, where the $p$'s are the poles and the $z$'s the zeros.

Look at one factor, $s - p_1$. Since $p_1 + (s - p_1) = s$, the number $s - p_1$ is the **arrow that starts at the pole $p_1$ and ends at the test point $s$**. Its length is the distance from the pole to the point; its angle is measured from the positive real direction (pointing right), counter-clockwise.

Two facts about complex numbers finish the job:
- When you **multiply** complex numbers, lengths **multiply** and angles **add**.
- When you **divide**, lengths **divide** and angles **subtract**.

So the zeros (on top) add their angles and the poles (below) subtract theirs:

$$\angle G_0(s) = \sum(\text{angles of arrows from zeros}) - \sum(\text{angles of arrows from poles})$$
$$|G_0(s)| = \frac{\prod(\text{lengths of arrows from zeros})}{\prod(\text{lengths of arrows from poles})}$$

Flip the length formula over and you get the magnitude condition in the box: $K$ = product of distances from the poles ÷ product of distances from the zeros. If there are no zeros, the bottom product is just 1.

![Arrows from the poles 0 and −4 to the test point −2 + j2: angles 135° and 45°, both of length 2.83](fig:ct4-vectors)

```example Is a point on the locus?
:::given
$G_0 = \dfrac{1}{s(s + 4)}$. Test $\given{s = -2 + j2}$.
:::find
On the locus? $\find{K}$ there?
:::idea A point lies on the locus if the arrows' angles add up to 180°.
:::step Arrow from the pole at 0 to the point: 2 left, 2 up
it points up-left
:::step Its angle: $180^\circ$ minus the small angle $\tan^{-1}(2/2)$
$180^\circ - 45^\circ = 135^\circ$
:::step Arrow from the pole at −4 to the point: 2 right, 2 up
$\tan^{-1}(2/2) = 45^\circ$
:::step Poles subtract their angles: $\angle G_0 = -(135^\circ + 45^\circ)$
$-180^\circ$ ✓ on the locus
:::step Length from 0: $\sqrt{2^2 + 2^2}$
$\sqrt{8} = 2\sqrt2 = 2.83$
:::step Length from −4: also 2 across and 2 up
$2\sqrt2 = 2.83$
:::step $K$ = product of distances from poles
$2\sqrt2\times2\sqrt2 = 8$
:::answer
Yes, it is on the locus; $\ans{K = 8}$ there. Check: the closed loop $s^2 + 4s + 8 = 0$ has roots $-2 \pm j2$ ✓.
:::more **Two lighthouses:** you know where you are when both bearings fit.

**Wrong turns**
- Angle from 0 taken as 45°: the arrow points up and to the **left**: 135°.
- Arrow drawn from the point to the pole: turned round: always **from** the pole **to** the point.
- K = 2.83 + 2.83.
- −180° thought different from +180°: same thing.

**Second way:** put s into K = −s(s + 4): −(−2 + j2)(2 + j2) = −(−4 − 4) = 8 ✓. If K comes out **real and positive**, the point lies on the locus; complex or negative: not. One calculation answers both questions. With a calculator that knows complex numbers it is the quickest.

**By symmetry:** each point on the line σ = −2 has angles that add to 180° ✓: that is why the locus is that vertical line.

**ζ there:** 45°: 0.707, ω_n = √8 = 2.83.

**Change one thing:** the point −2 + j3: also on it, K = 13.
:::remember **Angle decides "on or off", distances give K.**
```

```example A point that is not on the locus
:::given
$G_0 = \dfrac{1}{s(s + 2)}$. Test $\given{s = j1}$ and $\given{s = -1 + j2}$.
:::find
Which point is on the locus, and $\find{K}$ there.
:::idea Only the angle can say no.
:::step $s = j1$: arrow from 0 points straight up
$90^\circ$
:::step Arrow from −2 to $j1$: 2 right, 1 up
$\tan^{-1}(1/2) = 26.6^\circ$
:::step Total
$\angle G_0 = -(90^\circ + 26.6^\circ) = -116.6^\circ$ ✗ not an odd multiple of 180°
:::step $s = -1 + j2$: arrow from 0 is 1 left, 2 up
$180^\circ - \tan^{-1}(2/1) = 180^\circ - 63.4^\circ = 116.6^\circ$
:::step Arrow from −2 is 1 right, 2 up
$\tan^{-1}(2/1) = 63.4^\circ$
:::step Total
$\angle G_0 = -(116.6^\circ + 63.4^\circ) = -180^\circ$ ✓
:::step Lengths: both arrows are 1 across and 2 up
$\sqrt{1 + 4} = \sqrt5$ each
:::step $K = \sqrt5\times\sqrt5$
$\ans{K = 5}$
:::answer
$j1$ is **not** on the locus (no $K$ makes this system oscillate at 1 rad/s). $-1 + j2$ **is**, at $K = 5$. Sense check: the table above gave $-1 \pm j2$ at $K = 5$ ✓.
:::more **A key that does not fit, however hard you push:** K cannot repair a wrong angle.

**Wrong turns**
- K for j1 "calculated" from the lengths: 1 · √5 = 2.24: without the angle test it means nothing. The most common loss of marks here.
- tan⁻¹(2/1) used for the arrow from −2 to j1.

**Second way:** K = −s(s + 2) at j1: −(j1)(2 + j1) = 1 − j2: complex: not on it ✓. At −1 + j2: −(−1 + j2)(1 + j2) = −(−1 − 4) = 5 ✓.

**Meaning:** not on the locus = "with gain alone you never get this pole".

**And if one wants it all the same?** Then a compensator must bring the missing angle: at j1 −116.6°: missing −63.4°. For a point further left one needs positive angle: a **lead** compensator. This number is exactly the "angle deficiency" of the design questions.

**Change one thing:** a pole at −2 + j1? Angle: 180 − 26.6 + 90 = 243.4: no. Only the line σ = −1 and the axis between 0 and −2.
:::remember **Sum of angles ≠ 180° → no K at all.**
```

## Where the locus starts and where it ends

Go back to the characteristic equation in its polynomial form, $D(s) + K\,N(s) = 0$, and look at the two ends of the knob.

**Knob at zero ($K = 0$).** The equation becomes $D(s) = 0$. Its roots are the **open-loop poles**. In plain words: with no gain, nothing is fed back, and the system just has the poles it was born with. So **every branch starts at an open-loop pole.**

**Knob at full ($K \to \infty$).** Divide every term by $K$:

$$\frac{D(s)}{K} + N(s) = 0$$

As $K$ becomes huge, the first term shrinks to nothing (for any finite $s$), and we are left with $N(s) = 0$. Its roots are the **open-loop zeros**. So **branches end at the open-loop zeros.**

**But usually there are fewer zeros than poles.** $P$ branches start, only $Z$ zeros are there to receive them. Where do the other $P - Z$ go? Use the magnitude condition: $|G_0(s)| = 1/K$, which goes to **zero** as $K \to \infty$. $G_0$ can become tiny in only two ways: near a zero, or at a point **very far away** (for large $s$, $G_0$ behaves like $1/s^{P - Z}$, which shrinks as $s$ grows). So the extra $P - Z$ branches **run off to infinity**. Lesson 2 shows the straight lines (asymptotes) they follow.

Let us see this happen with numbers. Take $G(s)H(s) = \dfrac{K(s + 4)}{(s + 1)(s + 2)}$: poles at −1 and −2, one zero at −4, so $P = 2$, $Z = 1$.

Characteristic equation: $(s + 1)(s + 2) + K(s + 4) = s^2 + 3s + 2 + Ks + 4K = s^2 + (3 + K)s + (2 + 4K) = 0$.

| $K$ | Equation | Roots |
|---|---|---|
| 0 | $s^2 + 3s + 2$ | $-1$, $-2$ (the poles) |
| 1 | $s^2 + 4s + 6$ | $-2 \pm j1.41$ |
| 10 | $s^2 + 13s + 42$ | $-6$, $-7$ |
| 100 | $s^2 + 103s + 402$ | $-4.06$, $-98.9$ |

At $K = 100$ one root has nearly reached the zero at −4, while the other has gone far to the left, on its way to $-\infty$.

![Root locus of K(s+4)/((s+1)(s+2)): branches start at the poles −1 and −2, go round a circle, come back to the real axis; one ends at the zero −4, the other runs to −∞](fig:ct4-start-end)

```example The angle condition with a zero
:::given
$G_0 = \dfrac{s + 4}{(s + 1)(s + 2)}$; the table says $\given{s = -2 + j1.414}$ is a closed-loop pole at $K = 1$.
:::find
Check it with the angle and magnitude conditions.
:::idea Zeros add, poles take off.
:::step Arrow from the zero −4: 2 right, 1.414 up
$\tan^{-1}(1.414/2) = \tan^{-1}(0.707) = 35.3^\circ$
:::step Arrow from the pole −1: 1 left, 1.414 up
$180^\circ - \tan^{-1}(1.414) = 180^\circ - 54.7^\circ = 125.3^\circ$
:::step Arrow from the pole −2: straight up
$90^\circ$
:::step Zeros add, poles subtract
$\fx{35.3^\circ - 125.3^\circ - 90^\circ} = -180^\circ$ ✓
:::step Length from −1: $\sqrt{1 + 2}$
$\sqrt3 = 1.732$
:::step Length from −2
$1.414$
:::step Length from −4: $\sqrt{4 + 2}$
$\sqrt6 = 2.449$
:::step $K$ = (product from poles) ÷ (product from zeros) $= 1.732\times1.414 \div 2.449$
$2.449 \div 2.449 = 1$
:::answer
The point is on the locus and $\ans{K = 1}$, exactly as the table said ✓. Note how the zero's angle came in with a **plus** sign.
:::more **Helpers and hinderers in a tug of war of angles.**

**Wrong turns**
- Zero subtracted: −250.6°.
- K = product to zeros over product to poles: here also 1! By chance. For other points upside down.
- Angle from −1: 54.7°: the point is left of −1: 125.3°.

**Second way by polynomial:** (s + 1)(s + 2) + (s + 4) = s² + 4s + 6: roots −2 ± j√2 ✓. For second order always the quickest check.

**The shape:** two poles, one zero to the left: a circle round the zero with radius √((4 − 1)(4 − 2)) = √6 = 2.449 ✓: exactly the length found from −4. So each complex point of this locus has the distance 2.449 from −4.

**Where the circle meets the axis:** −4 ± 2.449: −1.55 and −6.45: breakaway and break-in.

**What does the zero do?** Pulls to the left: more damping: PD action.

**Change one thing:** K = 2: s² + 5s + 10: −2.5 ± j1.94: distance from −4: √(2.25 + 3.75) = √6 ✓.
:::remember **K = Π(to poles)/Π(to zeros).**
```

## How many branches, and why the picture is a mirror image

**Number of branches.** $D(s) + KN(s)$ is a polynomial of degree $P$ (when $P \ge Z$, which is true for real systems). A polynomial of degree $P$ always has $P$ roots. So for every $K$ there are $P$ closed-loop poles, and as $K$ is turned they trace out **$P$ branches**. A small turn of the knob moves each root only a little, so each branch is a **continuous** curve, with no jumps.

**Symmetry.** All the coefficients of $D(s) + KN(s)$ are real numbers (they come from real resistors, masses, springs and a real gain). A polynomial with real coefficients can only have complex roots in **conjugate pairs** $a \pm jb$. A conjugate pair is a mirror image in the real axis. So the whole locus is **symmetric about the real axis**: draw the top half and copy it below.

```remember
- **Starts** ($K = 0$) at the **open-loop poles**.
- **Ends** ($K \to \infty$) at the **open-loop zeros**; branches without a finite zero go to infinity along asymptotes.
- Number of branches = number of open-loop poles (= order of the closed loop).
- The locus is **symmetric about the real axis** (complex roots come in conjugate pairs).
```

## Positive feedback: the angle becomes 0°

All of the above is for the usual **negative** feedback. If the feedback signal is **added** instead of subtracted, the closed-loop transfer function is $\dfrac{KG}{1 - KGH}$, and the characteristic equation becomes

$$1 - K\,G_0(s) = 0 \quad\Longrightarrow\quad K\,G_0(s) = +1$$

Now $+1$ is an arrow pointing to the **right**, at $0^\circ$. So the angle condition becomes $\angle G_0 = 0^\circ, \pm360^\circ, \dots$ (**even** multiples of 180°). This is the same as negative feedback with a negative gain $K < 0$. Its locus is called the **complementary root locus**, and it covers exactly the parts that the ordinary locus leaves out.

```example Which feedback gives this locus?
:::given
A locus lies entirely on the real axis. It starts at −1 and −2; the branch from −1 moves **right** towards $+\infty$ and the branch from −2 moves **left** towards $-\infty$.
:::find
Is the loop negative or positive feedback, and what is the closed-loop transfer function?
:::idea If the angles add up to 0° it is positive feedback.
:::step Test a point on this locus, say $s = 0$ (right of both poles). Arrow from −1 points right
$0^\circ$
:::step Arrow from −2 also points right
$0^\circ$
:::step Total angle
$-(0^\circ + 0^\circ) = 0^\circ$: an **even** multiple of 180°
:::step So the angle condition is the positive-feedback one; characteristic equation
$(s + 1)(s + 2) - K = 0$
:::answer
Positive feedback: $T = \ans{\dfrac{K}{(s + 1)(s + 2) - K}}$. For normal negative feedback the part **between** −1 and −2 would be on the locus and the branches would break away there (like $K/(s(s + 2))$ above).
:::more **A microphone before its own loudspeaker:** the more gain, the further things run away.

**Wrong turns**
- "All on the real axis, so negative feedback with large damping".
- T with + K.
- Only one branch looked at.

**Second way:** (s + 1)(s + 2) = K: s = −1.5 ± √(0.25 + K): one goes right, one left ✓; never complex.

**When unstable?** K > 2: the right one crosses 0: at s = 0: K = 1 · 2 = 2 ✓.

**Rules for positive feedback ("complementary locus")**
- Axis: on where the count to the right is **even** (0 included).
- Asymptotes: 360° · q/(P − Z): 0°, 180° here.
- Departure: 0° instead of 180° in the formula.
- The rest unchanged.

**The same picture comes** with negative feedback and negative K. GATE asks "root locus for K < 0".

**A trap:** a factor (1 − s) in the numerator: the minus at s makes an ordinary loop into this kind: right-half-plane zero.
:::remember **Parts of the axis are then just the other way round.**
```

## How the exam asks it

```remember
- Root locus = closed-loop poles as $K$: 0 → ∞. Characteristic equation $1 + KG_0 = 0$, i.e. $D + KN = 0$.
- Angle condition: $\angle G_0$ = odd multiple of 180° → point on locus. Magnitude condition → $K$.
- $K$ = (product of distances from poles) ÷ (product of distances from zeros).
- From poles to zeros (or infinity); $P$ branches; symmetric about the real axis.
- Positive feedback (or $K < 0$): angle condition becomes 0° (even multiples of 180°).
```

```watchout
- Angles from zeros are **added**, from poles **subtracted**.
- Measure every angle from the **positive real direction** (pointing right), with the arrow drawn **from** the pole or zero **to** the test point.
- The magnitude condition gives $K$ only for a point that already passes the angle condition.
```

**Typical GATE-style question:** A point $s_0$ lies on the root locus of $G(s)H(s)$ if (A) $|GH| = 1$ at $s_0$ (B) $\angle GH = \pm 180^\circ$ at $s_0$ (C) $GH = 0$ (D) $|GH| = 0$. Answer: (B); the magnitude condition then gives the K.
