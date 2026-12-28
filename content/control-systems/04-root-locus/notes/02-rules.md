## From one condition to a set of rules

In lesson 1 we found that a point $s$ is on the root locus when the arrows from the poles and zeros to it satisfy the **angle condition**:

$$\sum(\text{angles from zeros}) - \sum(\text{angles from poles}) = \pm180^\circ(2q + 1)$$

Testing points one by one works, but it is slow. The sketching "rules" are nothing new. Each rule is just the angle condition (or the magnitude condition) looked at in one **special place** where the arrows become easy:

| Special place | What happens to the arrows | Rule it gives |
|---|---|---|
| a point **on the real axis** | every arrow points exactly left or right, or comes in mirror pairs | real-axis segments |
| a point **very far away** | all the arrows become almost parallel | asymptotes and centroid |
| along a real-axis segment | $K$ rises and falls like a hill or a valley | breakaway and break-in |
| a point **on the $j\omega$ axis** | the system is just on the edge of stability | $j\omega$ crossing (Routh) |
| a point **very close to a complex pole** | all other arrows hardly change | angle of departure |

As in lesson 1, $P$ = number of open-loop poles, $Z$ = number of finite zeros, and $K > 0$.

## Rule 1: which parts of the real axis are on the locus

Take a test point $\sigma$ on the real axis and look at the arrows that reach it from every pole and zero.

![A test point at −2 on the real axis: a complex pair gives +θ and −θ, a pole on the left gives 0°, a pole on the right gives 180°](fig:ct4-real-axis)

There are only three kinds of arrow:

1. **From a complex pair** (above and below the axis). The two arrows are mirror images: one makes $+\theta$, the other $-\theta$. Together they add **0°**. So complex poles and zeros never matter on the real axis.
2. **From a real pole or zero to the left** of the point. The arrow points to the right: **0°**.
3. **From a real pole or zero to the right** of the point. The arrow points to the left: **180°**.

So the total angle is $180^\circ \times$ (number of real poles and zeros to the right). Poles subtract and zeros add, but $+180^\circ$ and $-180^\circ$ point the same way, so the sign does not matter; only the count does. The angle condition wants an **odd** multiple of 180°. So:

```formula
**Real-axis rule:** a point on the real axis is on the locus if the number of **real** poles + zeros **to its right** is **odd**.
```

```example Real-axis parts of K/(s(s + 2))
:::given
Poles at 0 and −2, no zeros.
:::find
Which parts of the real axis are on the locus.
:::idea Stand on the axis and count what lies to your right.
:::step A point right of 0: nothing to its right
count 0, even → off
:::step A point between −2 and 0: only the pole 0 to its right
count 1, odd → on
:::step A point left of −2: both poles to its right
count 2, even → off
:::answer
Only the segment from −2 to 0, just as we found by solving the quadratic in lesson 1 ✓.
:::remember **Odd → on the locus.**
```

```example Which points are on the locus?
:::given
$G = \dfrac{Ks(s + 2)}{(s + 5)(s + 7)}$; test $-1, -4, -6, -10$.
:::find
Points on the locus.
:::idea Count poles and zeros together.
:::step −1: to its right, zero at 0 → 1
odd → on
:::step −4: zeros 0, −2 → 2
even → off
:::step −6: zeros 0, −2 and pole −5 → 3
odd → on
:::step −10: all four → 4
even → off
:::answer
−1 and −6. The real-axis parts are $(-7, -5)$ and $(-2, 0)$: two branches start at −5 and −7, break away as a complex pair, and come back to end at the zeros −2 and 0.
:::remember **−6 has 3: on.**
```

A **double pole** counts as two. For $K/(s(s + 6)^2)$, a point between 0 and −6 has one pole to its right (on); a point left of −6 has $1 + 2 = 3$ (on). So the locus runs straight through the double pole.

## Rule 2: asymptotes, the roads to infinity

Lesson 1 showed that $P - Z$ branches run off to infinity. In which directions?

**The direction.** Stand at a test point very, very far away. From there, all the poles and zeros look bunched together, like a group of houses seen from a hill top. Every arrow from them to you points in almost the **same direction**; call its angle $\theta$.

![Seen from a far-away point the arrows from all the poles are almost parallel, each at about the same angle θ; on the right, the asymptote directions for P − Z = 1, 2, 3 and 4](fig:ct4-far-away)

Now apply the angle condition. Each of the $Z$ zeros adds $\theta$, each of the $P$ poles subtracts $\theta$:

$$Z\theta - P\theta = -(P - Z)\theta = \pm180^\circ(2q + 1)$$

So $\theta = \dfrac{(2q + 1)180^\circ}{P - Z}$ (the sign only picks the upper or lower half, and the locus is symmetric anyway). Taking $q = 0, 1, \dots, P - Z - 1$ gives all the different directions.

| $P - Z$ | Asymptote angles |
|---|---|
| 1 | 180° (along the negative real axis) |
| 2 | 90°, 270° (straight up and down) |
| 3 | 60°, 180°, 300° |
| 4 | 45°, 135°, 225°, 315° |

**The meeting point (centroid).** The far-away picture tells the direction of each asymptote but not where the lines start. For that we look at $G_0$ for large $s$ a little more carefully.

1. Multiply out the denominator: $D(s) = (s - p_1)(s - p_2)\cdots = s^P - (\Sigma p)\,s^{P - 1} + \dots$ (check with two poles: $(s - p_1)(s - p_2) = s^2 - (p_1 + p_2)s + p_1p_2$ ✓). Here $\Sigma p$ = sum of the poles.
2. In the same way $N(s) = s^Z - (\Sigma z)\,s^{Z - 1} + \dots$, with $\Sigma z$ = sum of the zeros.
3. Take out the top powers: $\dfrac{D}{N} = s^{P - Z}\cdot\dfrac{1 - \Sigma p/s + \dots}{1 - \Sigma z/s + \dots}$.
4. For large $s$, $\Sigma p/s$ and $\Sigma z/s$ are small, and for a small number $a$, $\dfrac{1}{1 - a} \approx 1 + a$. So the fraction is about $1 - \Sigma p/s + \Sigma z/s$.
5. Multiply back: $\dfrac{D}{N} \approx s^{P - Z} - (\Sigma p - \Sigma z)\,s^{P - Z - 1}$.

Now compare with $n$ poles all sitting at one point $\sigma_A$: $(s - \sigma_A)^n = s^n - n\sigma_A\,s^{n - 1} + \dots$. With $n = P - Z$ the two match when $n\sigma_A = \Sigma p - \Sigma z$.

**Meaning:** seen from far away, the whole system looks like $P - Z$ poles stacked at one point $\sigma_A$. And for poles stacked at one point, the locus is exactly a set of straight rays leaving that point at the angles found above. So the asymptotes all start from $\sigma_A$. Because complex poles come in pairs, their imaginary parts cancel in the sum, so $\sigma_A$ is always on the real axis.

```formula
$$\text{Asymptote angles} = \frac{(2q + 1)180^\circ}{P - Z},\quad q = 0, 1, \dots, P - Z - 1$$
$$\text{Centroid: }\ \sigma_A = \frac{\sum\text{poles} - \sum\text{zeros}}{P - Z}$$
```

Think of $\sigma_A$ as the "centre of gravity" of the poles, with the zeros counted as negative weights.

```example Asymptotes of a third-order type-1 system
:::given
$G = \dfrac{K}{s(s + 3)(s + 4)}$: poles 0, −3, −4; no zeros.
:::find
Asymptote angles and centroid.
:::idea Far away only the difference in number counts; the branches fly off like spokes.
:::step $P - Z = 3 - 0$
$3$
:::step Angles $(2q + 1)180^\circ/3$ for $q = 0, 1, 2$
$60^\circ, 180^\circ, 300^\circ$
:::step Sum of poles
$0 - 3 - 4 = -7$
:::step Centroid $-7/3$
$\ans{\sigma_A = -2.33}$
:::answer
Asymptotes at ±60° and 180° from −2.33. Sense check: the centroid lies among the poles, a little left of their middle ✓.
:::remember **Centroid = (Σpoles − Σzeros)/(P − Z), angles 180°(2q + 1)/(P − Z).**
```

A neat special case (GATE 2005): for $K/s^3$, all three poles sit at the origin, so the centroid is 0 and the locus **is** the three asymptotes: rays from the origin at 60°, 180° and 300°. Check: $s^3 = -K$ gives $s = K^{1/3}$ at angles 60°, 180°, 300°.

## Rule 3: breakaway and break-in points

On $K/(s(s + 2))$ the two poles slid together and met at −1 before leaving the axis. How do we find such a meeting point without solving the equation for every $K$?

**Look at $K$ along the real-axis segment.** From $1 + KG_0(s) = 0$, the gain needed to put a closed-loop pole at a point $s$ is

$$K = -\frac{1}{G_0(s)} = -\frac{D(s)}{N(s)}$$

(On a real-axis part of the locus, $G_0$ is negative, so this $K$ comes out positive.)

- **Between two poles:** $K = 0$ at each pole (branches start there) and $K > 0$ in between. A smooth curve that is zero at both ends and positive in the middle must have a **highest point**, like a hill. The two poles climb the hill from both sides as $K$ grows. At the top they meet. For any larger $K$ there is no point left on this segment, so the pair must **leave the axis**: that is the **breakaway point**.
- **Between two zeros** (or between a zero and $-\infty$): $K \to \infty$ at both ends (near a zero and far away, $K$ must be huge). So $K$ has a **lowest point**, like a valley. Two complex branches come down to the axis there and split, one to each end: that is the **break-in point**.

At the top of a hill or the bottom of a valley the curve is flat, so its **slope is zero**: $dK/ds = 0$.

![K along the real axis: a hill between the poles of K/(s(s+6)) with its top at −3, and a valley left of the zero of K(s+3)/(s(s+1)) with its bottom at −5.45](fig:ct4-k-along)

**A second way to see it.** At the meeting point the characteristic equation $F(s) = D(s) + KN(s) = 0$ has a **double root**. A double root makes both $F = 0$ and its slope $F' = D' + KN' = 0$. From the second, $K = -D'/N'$; from the first, $K = -D/N$. Setting them equal gives $D'N - DN' = 0$, which is exactly $dK/ds = 0$ (quotient rule: $\dfrac{dK}{ds} = -\dfrac{D'N - DN'}{N^2}$). Both pictures agree.

```formula
**Breakaway / break-in points:** $\;\dfrac{dK}{ds} = 0$ with $K = -\dfrac{D(s)}{N(s)}$, i.e. $\;D'(s)N(s) - D(s)N'(s) = 0$.
Keep only the roots that lie on a real-axis part of the locus (and give $K > 0$).
Two branches meet and leave at **±90°** to the real axis.
```

```example Two simple poles
:::given
$G = \dfrac{K}{s(s + 6)}$.
:::find
Breakaway point.
:::idea Two roots run toward each other and part where K is highest between them.
:::step $K = -s(s + 6) = -s^2 - 6s$; differentiate
$\dfrac{dK}{ds} = -2s - 6$
:::step Set to zero
$-2s - 6 = 0$
:::step Solve
$s = -3$
:::step $K$ there $= 3\times3$ (distances to the two poles)
$K = 9$
:::answer
$\ans{-3}$, midway between the two poles, at $K = 9$ (the top of the hill in the picture). For two simple real poles the breakaway is always the midpoint.
:::remember **dK/ds = 0. Two poles: the middle.**
```

```example Double pole
:::given
$G = \dfrac{K}{s(s + 6)^2}$.
:::find
Breakaway between 0 and −6.
:::idea The double pole pushes harder, so they part nearer to the single one.
:::step $K = -s(s + 6)^2$; product rule for the derivative of $s(s + 6)^2$
$(s + 6)^2 + s\cdot2(s + 6)$
:::step Take out the common factor $(s + 6)$
$(s + 6)(s + 6 + 2s) = (s + 6)(3s + 6)$
:::step Set to zero
$s = -6$ or $s = -2$
:::step $K$ at −2: distances 2, 4 and 4
$2\times4\times4 = 32$
:::answer
$\ans{s = -2}$ (the −6 is the double pole itself). Sense check: it is not the midpoint −3; the double pole at −6 pushes twice as hard, so the meeting point moves towards 0.
:::remember **Take only the solution on the locus.**
```

```example Break-in with a zero
:::given
$s^2 + 2s + 5 + 6Ks = 0$, i.e. $G = \dfrac{6Ks}{s^2 + 2s + 5}$.
:::find
Where the locus enters the real axis.
:::idea Two branches come out of the complex plane and land on the axis, pulled by the zero.
:::step Poles from $s^2 + 2s + 5 = 0$
$s = -1 \pm j2$; zero at $s = 0$
:::step Real-axis part: only the zero is real, so the locus is left of 0
$(-\infty, 0)$
:::step $D = s^2 + 2s + 5$, $N = 6s$; work out $D'N$
$(2s + 2)(6s) = 12s^2 + 12s$
:::step Work out $DN'$
$(s^2 + 2s + 5)(6) = 6s^2 + 12s + 30$
:::step $D'N - DN' = 0$
$6s^2 - 30 = 0$
:::step Solve
$s^2 = 5$, so $s = \pm\sqrt5 = \pm2.236$
:::step Keep the root on the locus (left of the zero)
$s = -\sqrt5$
:::answer
$\ans{s = -\sqrt5}$. The complex branches move on a circle of radius $\sqrt5$ round the zero and meet the axis there. Check: the distance from the zero (0) to the pole $-1 + j2$ is $\sqrt{1 + 4} = \sqrt5$ too ✓.
:::remember **D′N = DN′. Two poles, one zero: circle round the zero.**
```

```remember
**Circle rule (two poles, one zero, $P - Z = 1$):** the complex part of the locus is a **circle centred at the zero**, with radius $= \sqrt{(\text{distance zero to pole 1})\times(\text{distance zero to pole 2})}$. (Easy to check with any point; the general proof is algebra you will not need.)
```

## Rule 4: where the locus crosses the $j\omega$ axis

A branch that crosses the $j\omega$ axis is a closed-loop pole at $s = j\omega$: a pure oscillation that neither grows nor dies. That is **marginal stability**, and chapter 3 gave a tool for exactly this: the Routh array. The $K$ that makes a whole row zero is the crossing gain, and the row above it (the auxiliary equation) gives $\omega$. A second way is to put $s = j\omega$ into the characteristic equation and set the real part and the imaginary part each to zero.

```formula
**$j\omega$ crossing:** marginal $K$ and $\omega$ from the Routh array (zero row + auxiliary equation), or put $s = j\omega$ and set real and imaginary parts to zero.
For a cubic $s^3 + as^2 + bs + c$: marginal when $ab = c$; crossing at $\omega = \sqrt b$.
```

```example Third-order type-1 system
:::given
$G = \dfrac{K}{s(s + 3)(s + 4)}$.
:::find
Asymptotes and $j\omega$ crossing.
:::idea Where do they fly to, and when do they cross into the unstable side?
:::step $P - Z = 3$; angles
$60^\circ, 180^\circ, 300^\circ$
:::step Centroid $(0 - 3 - 4)/3$
$-7/3$
:::step Characteristic: $s(s^2 + 7s + 12) + K$
$s^3 + 7s^2 + 12s + K$
:::step Routh $s^1$ row $= (7\times12 - K)/7$; it is zero when
$K = 7\times12 = 84$
:::step Auxiliary equation from the $s^2$ row
$7s^2 + 84 = 0$
:::step Solve
$s^2 = -12$, $s = \pm j\sqrt{12} = \pm j3.46$
:::step Check by $s = j\omega$: real part $K - 7\omega^2 = 0$, imaginary part $12\omega - \omega^3 = 0$
$\omega^2 = 12$, $K = 7\times12 = 84$ ✓
:::answer
Asymptotes at ±60° and 180° from −2.33; the locus crosses the $j\omega$ axis at $\pm j\sqrt{12}$ when $K = 84$. Stable for $0 < K < 84$.
:::remember **Crossing: Routh, s¹ row zero. K = 84, ω = √12.**
```

## Rule 5: angle of departure from a complex pole

A branch leaves a complex pole in some direction. Which one? Put a test point on that branch, **very close** to the pole $p_1$, say inside a tiny circle round it.

![The angle of departure from the pole −1 + j1 of 1/(s(s²+2s+2)): arrows from the other poles at 135° and 90°; the branch leaves at −45°](fig:ct4-departure)

- The arrows from **all the other** poles and zeros to the test point are practically the same as their arrows to $p_1$ itself, because the point is so close to $p_1$. We can measure those angles straight away.
- The arrow from $p_1$ to the test point is short, and it points along the branch. Its angle is the unknown **angle of departure** $\theta_d$.

Now apply the angle condition:

$$\sum\angle(\text{zeros}) - \theta_d - \sum\angle(\text{other poles}) = -180^\circ$$

Solve for $\theta_d$ (and remember $-180^\circ$ and $+180^\circ$ are the same direction):

```formula
$$\textbf{Departure from a complex pole:}\quad \theta_d = 180^\circ - \sum\angle(\text{other poles}) + \sum\angle(\text{zeros})$$
$$\textbf{Arrival at a complex zero:}\quad \theta_a = 180^\circ + \sum\angle(\text{poles}) - \sum\angle(\text{other zeros})$$
All angles are of arrows drawn **to** the complex pole (or zero) in question.
```

The arrival rule comes the same way: the unknown arrow now belongs to a zero, so it enters with a plus sign.

```example Departure from −1 + j1
:::given
$G = \dfrac{K}{s(s^2 + 2s + 2)}$: poles $0$ and $-1 \pm j1$.
:::find
Angle of departure from $-1 + j1$.
:::idea At the start the branch leaves so that the angles still add up to 180°.
:::step Arrow from the pole 0 to $-1 + j1$: 1 left, 1 up
$180^\circ - 45^\circ = 135^\circ$
:::step Arrow from the pole $-1 - j1$ to $-1 + j1$: straight up
$90^\circ$
:::step $\theta_d = 180^\circ - (135^\circ + 90^\circ)$
$180^\circ - 225^\circ = -45^\circ$
:::answer
$\ans{\theta_d = -45^\circ}$: the branch leaves heading down and to the right. By symmetry, the branch from $-1 - j1$ leaves at $+45^\circ$.
:::remember **θ_d = 180° − (other poles) + (zeros).**
```

```example Departure towards a break-in
:::given
$G = \dfrac{6Ks}{s^2 + 2s + 5}$: poles $-1 \pm j2$, zero at 0.
:::find
Angle of departure from $-1 + j2$.
:::idea The same; the zero's angle is added.
:::step Arrow from the zero 0 to $-1 + j2$: 1 left, 2 up
$180^\circ - \tan^{-1}(2) = 180^\circ - 63.4^\circ = 116.6^\circ$
:::step Arrow from the other pole $-1 - j2$: straight up
$90^\circ$
:::step $\theta_d = 180^\circ - 90^\circ + 116.6^\circ$
$206.6^\circ$, the same as $-153.4^\circ$
:::answer
$\ans{\theta_d = 206.6^\circ}$: the branch leaves to the **left and a little down**, on its way round the circle to the break-in point $-\sqrt5$. Sense check: on a circle centred at 0, the direction of travel is at right angles to the radius: $116.6^\circ + 90^\circ = 206.6^\circ$ ✓.
:::remember **Draw the arrows from each to the pole.**
```

## What adding a pole or a zero does

Here is the most useful idea for design. Start from $K/(s(s + 2))$ and add one more pole or zero.

![Before and after: K/(s(s+2)) goes straight up at −1; adding a pole at −4 bends the branches right into the unstable half; adding a zero at −3 instead bends them left into a circle](fig:ct4-add-pole-zero)

- **Before:** $P - Z = 2$, asymptotes at ±90° from −1. The branches go straight up and down; stable for every $K$.
- **Add a pole at −4:** now $P - Z = 3$, so the asymptotes tilt to ±60° from the centroid $(0 - 2 - 4)/3 = -2$. Lines at 60° from −2 must cross the $j\omega$ axis. Routh on $s^3 + 6s^2 + 8s + K$: crossing at $K = 6\times8 = 48$, $\omega = \sqrt8 = 2.83$. The breakaway also moves right, from −1 to −0.85. **Unstable for $K > 48$.**
- **Add a zero at −3 instead:** now $P - Z = 1$, one asymptote along the negative real axis. The branches are pulled into a circle round the zero (radius $\sqrt{3\times1} = \sqrt3$), breakaway at −1.27, break-in at −4.73. **Stable for every $K$**, and for large $K$ the poles are far to the left, so the response is faster.

An easy way to remember it: **poles push the branches away, zeros pull them in.**

```remember
- Adding a **pole** pulls the locus to the **right** (less stable).
- Adding a **zero** (on the left) pulls the locus to the **left** (more stable) — the idea behind PD and lead compensation.
```

## Putting the rules together: three full sketches

Use the rules in this order every time:

1. Mark the poles (×) and zeros (○). Count $P$, $Z$ and the branches ($= P$).
2. Real-axis segments (odd count to the right).
3. Asymptote angles and centroid ($P - Z$ of them).
4. Breakaway / break-in points ($dK/ds = 0$, keep the roots on the segments).
5. $j\omega$ crossing (Routh).
6. Departure / arrival angles (only for complex poles or zeros).
7. Join up: start at poles, end at zeros or along asymptotes, mirror about the real axis.

### Sketch 1 (easier): $K/(s(s + 1)(s + 2))$

![Building the sketch of K/(s(s+1)(s+2)) in three steps: real-axis parts, then asymptotes from −1, then the breakaway at −0.42 and crossings at ±j1.41](fig:ct4-third-steps)

```example Full sketch of K/(s(s + 1)(s + 2))
:::given
Poles 0, −1, −2; no zeros. $P = 3$, $Z = 0$, so 3 branches.
:::find
Every feature of the root locus, and the range of $K$ for stability.
:::idea Always the same order: axis, asymptotes, breakaway, crossing.
:::step Real axis: between 0 and −1 one pole to the right (odd)
on
:::step Between −1 and −2: two poles to the right (even)
off
:::step Left of −2: three poles to the right (odd)
on
:::step Asymptote angles, $P - Z = 3$
$60^\circ, 180^\circ, 300^\circ$
:::step Centroid
$(0 - 1 - 2)/3 = -1$
:::step $K = -(s^3 + 3s^2 + 2s)$; set $dK/ds = 0$
$3s^2 + 6s + 2 = 0$
:::step Quadratic formula
$s = \dfrac{-6 \pm \sqrt{36 - 24}}{6} = \dfrac{-6 \pm 3.464}{6}$
:::step Two roots
$s = -0.423$ or $s = -1.577$
:::step −1.577 lies between −1 and −2, which is not on the locus
reject; breakaway $= -0.423$
:::step $K$ at −0.423 = product of distances $0.423\times0.577\times1.577$
$0.244\times1.577 = 0.385$
:::step Characteristic equation $s^3 + 3s^2 + 2s + K$; marginal when $3\times2 = K$
$K = 6$
:::step Crossing frequency $\sqrt b = \sqrt2$
$\omega = 1.414$
:::answer
Branches from 0 and −1 meet at $-0.42$ ($K = 0.385$), break away, bend towards the ±60° asymptotes and cross the $j\omega$ axis at $\pm j1.41$ when $K = 6$. The third branch runs from −2 to $-\infty$. **Stable for $0 < K < 6$.**
:::remember **Stable for 0 < K < 6 (ab = c).**
```

![Root locus of K/(s(s+1)(s+2)) with all the rules marked](fig:ct4-third)

### Sketch 2 (a zero): $K(s + 3)/(s(s + 1))$

```example Full sketch of K(s + 3)/(s(s + 1))
:::given
Poles 0, −1; zero −3. $P = 2$, $Z = 1$.
:::find
Real-axis parts, asymptote, breakaway and break-in, stability.
:::idea The zero pulls both branches back, so it never becomes unstable.
:::step Real axis: between 0 and −1 (count 1)
on
:::step Between −1 and −3 (count 2)
off
:::step Left of −3 (count 3)
on
:::step $P - Z = 1$: one asymptote
$180^\circ$, along the negative real axis
:::step $D = s^2 + s$, $N = s + 3$; work out $D'N$
$(2s + 1)(s + 3) = 2s^2 + 7s + 3$
:::step Work out $DN'$
$(s^2 + s)\times1 = s^2 + s$
:::step $D'N - DN' = 0$
$s^2 + 6s + 3 = 0$
:::step Quadratic formula
$s = -3 \pm\sqrt{9 - 3} = -3 \pm \sqrt6 = -3 \pm 2.449$
:::step Roots: −0.551 (between 0 and −1) and −5.449 (left of −3); both on the locus
breakaway $-0.55$, break-in $-5.45$
:::step $K$ at the break-in = $5.449\times4.449 \div 2.449$
$24.24 \div 2.449 = 9.9$
:::step Check one point, $K = 2$: $s^2 + s + 2s + 6 = s^2 + 3s + 6$
$s = -1.5 \pm j1.936$
:::step Distance of that point from the zero −3: $\sqrt{1.5^2 + 1.936^2}$
$\sqrt{2.25 + 3.75} = \sqrt6$ ✓ on the circle
:::answer
A circle of radius $\sqrt6 = 2.45$ round the zero −3, leaving the axis at $-0.55$ and coming back at $-5.45$ ($K = 9.9$); then one branch ends at −3, the other runs to $-\infty$. All coefficients of $s^2 + (1 + K)s + 3K$ stay positive, so it is **stable for every $K > 0$**.
:::remember **A zero on the left helps.** Radius √(distances multiplied).
```

![Root locus of K(s+3)/(s(s+1)): a circle of radius √6 centred at the zero −3, breakaway −0.55, break-in −5.45](fig:ct4-zero-circle)

### Sketch 3 (harder, complex poles): $K/(s(s^2 + 2s + 2))$

```example Full sketch of K/(s(s² + 2s + 2))
:::given
Poles 0 and $-1 \pm j1$; no zeros. $P = 3$.
:::find
Every feature of the locus.
:::idea No real breakaway if dK/ds = 0 has no real solution.
:::step Real axis: complex poles do not count; left of 0 the count is 1
$(-\infty, 0)$ on
:::step Asymptotes, $P - Z = 3$
$60^\circ, 180^\circ, 300^\circ$
:::step Centroid: the imaginary parts cancel
$(0 - 1 - 1)/3 = -0.67$
:::step $K = -(s^3 + 2s^2 + 2s)$; $dK/ds = 0$
$3s^2 + 4s + 2 = 0$
:::step Discriminant
$16 - 24 = -8 < 0$: no real root, so **no breakaway point**
:::step Departure from $-1 + j1$ (Rule 5)
$-45^\circ$
:::step Characteristic $s^3 + 2s^2 + 2s + K$; marginal when $2\times2 = K$
$K = 4$
:::step Crossing frequency $\sqrt2$
$\omega = 1.414$
:::answer
The real branch runs from 0 to $-\infty$. The complex branches leave $-1 \pm j1$ at $\mp45^\circ$, bend round and follow the ±60° asymptotes from −0.67, crossing the $j\omega$ axis at $\pm j1.41$ when $K = 4$. **Stable for $0 < K < 4$.**
:::remember **Then the departure angle shows the way.**
```

![Root locus of K/(s(s²+2s+2)): branches leave the complex poles at ∓45°, follow the ±60° asymptotes from −0.67 and cross at ±j1.41 when K = 4](fig:ct4-complex)

## Reading damping ratio and gain from the locus

The locus shows every possible pair of poles. Usually we want the pair with a given damping ratio $\zeta$. Where is it?

From chapter 2, a complex pole is $-\zeta\omega_n + j\omega_n\sqrt{1 - \zeta^2}$. Its distance from the origin is $\sqrt{\zeta^2\omega_n^2 + \omega_n^2(1 - \zeta^2)} = \omega_n$. If $\theta$ is the angle between the line to the pole and the **negative real axis**, then $\cos\theta = \dfrac{\zeta\omega_n}{\omega_n} = \zeta$. So all poles with the same $\zeta$ lie on one straight ray from the origin: the **$\zeta$ line**.

```formula
**Constant-$\zeta$ line:** a ray from the origin at angle $\theta = \cos^{-1}\zeta$ from the negative real axis.
$\zeta = 0.5 \to 60^\circ$, $\ \zeta = 0.707 \to 45^\circ$, $\ \zeta = 0.866 \to 30^\circ$.
Where it cuts the locus are the poles with that $\zeta$; the magnitude condition there gives $K$.
```

![ζ = 0.5 lines (60° from the negative real axis) cutting the loci of K/(s(s+2)) at −1 + j1.73 (K = 4) and of K/(s(s+1)(s+2)) at −0.33 + j0.58 (K = 1.04)](fig:ct4-zeta-line)

```example Gain for ζ = 0.5 (second order)
:::given
$G = \dfrac{K}{s(s + 2)}$; want $\given{\zeta = 0.5}$.
:::find
The closed-loop poles and $\find{K}$.
:::idea A fixed ζ is a line from the origin. Where it cuts the locus, there is the pole.
:::step $\zeta$ line angle $\cos^{-1}0.5$
$60^\circ$ from the negative real axis
:::step The complex part of the locus is the line $\sigma = -1$; on the $\zeta$ line, height = $1\times\tan60^\circ$
$1.732$
:::step Pole
$s = -1 + j1.732$
:::step Distance from 0: $\sqrt{1 + 3}$
$2$
:::step Distance from −2: also 1 across, 1.732 up
$2$
:::step $K = 2\times2$
$\ans{K = 4}$
:::answer
$K = 4$, poles $-1 \pm j1.73$. Check with lesson 1: $\zeta = 1/\sqrt K = 1/2$ ✓.
:::remember **K = product of the distances.**
```

```example Gain for ζ = 0.5 (third order)
:::given
$G = \dfrac{K}{s(s + 1)(s + 2)}$; want $\given{\zeta = 0.5}$. The $\zeta$ line cuts the locus at $\given{s = -0.333 + j0.577}$ (found by trying points along the line).
:::find
Check this point and find $\find{K}$.
:::idea First check the point by the angle, then measure for K.
:::step Arrow from 0: it lies on the $\zeta$ line
angle $120^\circ$, length $0.667$
:::step Arrow from −1: 0.667 right, 0.577 up; angle $\tan^{-1}(0.577/0.667)$
$\tan^{-1}(0.865) = 40.9^\circ$
:::step Its length $\sqrt{0.667^2 + 0.577^2}$
$\sqrt{0.445 + 0.333} = \sqrt{0.778} = 0.882$
:::step Arrow from −2: 1.667 right, 0.577 up; angle $\tan^{-1}(0.577/1.667)$
$\tan^{-1}(0.346) = 19.1^\circ$
:::step Its length $\sqrt{1.667^2 + 0.577^2}$
$\sqrt{2.779 + 0.333} = \sqrt{3.112} = 1.764$
:::step Angle check
$-(120^\circ + 40.9^\circ + 19.1^\circ) = -180^\circ$ ✓
:::step $K = 0.667\times0.882\times1.764$
$0.588\times1.764 = 1.04$
:::step Third pole: the sum of the three closed-loop poles stays $-3$ (the $s^2$ coefficient)
$-3 - 2\times(-0.333) = -2.33$
:::answer
$\ans{K \approx 1.04}$, poles $-0.33 \pm j0.58$ and $-2.33$. The third pole is about 7 times further left, so the complex pair dominates and the response is close to a true $\zeta = 0.5$ second-order one.
:::remember **The sum of the poles stays the same: gives the third.**
```

## The rules on one page

```formula
| Rule | What it gives | Where it comes from |
|---|---|---|
| 1. Real-axis segments | a point on the real axis is on the locus if the number of real poles + zeros **to its right** is **odd** | each one on the right adds 180°, complex pairs cancel |
| 2a. Asymptotes | $P - Z$ branches go to infinity, at angles $\dfrac{(2q + 1)180^\circ}{P - Z}$ | from far away all arrows are parallel |
| 2b. Centroid | asymptotes meet at $\sigma = \dfrac{\sum\text{poles} - \sum\text{zeros}}{P - Z}$ | large-$s$ expansion of $G_0$ |
| 3. Breakaway / break-in | where $\dfrac{dK}{ds} = 0$ (with $K = -1/G_0(s)$) and the point lies on a real-axis segment | top of the $K$ hill / bottom of the valley; double root |
| 4. $j\omega$ crossing | from the Routh array: the marginal $K$ and $\omega$ | crossing = marginal stability |
| 5. Angle of departure (from a complex pole) | $180^\circ - \sum\angle(\text{other poles}) + \sum\angle(\text{zeros})$ | angle condition just next to the pole |
```

## How the exam asks it

```remember
- Real axis: odd count to the right.
- Asymptote angles $(2q+1)180^\circ/(P - Z)$; centroid $(\Sigma p - \Sigma z)/(P - Z)$.
- Breakaway: $dK/ds = 0$. Two simple poles: midpoint. $K/(s(s+6)^2)$: −2.
- $j\omega$ crossing from Routh; cubic $s^3 + as^2 + bs + c$: $K$ from $ab = c$, $\omega = \sqrt b$.
- Departure $\theta_d = 180^\circ - \Sigma\angle\text{(other poles)} + \Sigma\angle\text{(zeros)}$.
- $\zeta$ line at $\cos^{-1}\zeta$ from the negative real axis; $K$ there by the magnitude condition.
```

```watchout
- Count only **real** poles and zeros for the real-axis rule (complex pairs cancel out).
- A $dK/ds = 0$ root is valid only if it lies on the locus.
- The midpoint rule for breakaway is only for **two simple** poles; a double pole or a third pole moves it.
- The branch from a pole at the origin moves **left**, so $s = 0$ is not a $j\omega$ crossing for $K > 0$.
```

**Typical GATE-style question:** For $G(s)H(s) = K/(s(s+2)(s+4))$, the centroid of the asymptotes is at (A) −1 (B) −2 (C) −3 (D) −6. Answer: (B), $(0-2-4)/3$.
