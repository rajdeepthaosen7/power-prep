## Getting the start and the end without inverting

Often we only want to know two things about a signal: where it **starts** (just after $t = 0$, written $t = 0^+$) and where it **ends up** (as $t \to \infty$). Where does a capacitor voltage begin the moment a switch closes? What value does a motor speed finally settle at? Two theorems give these straight from $F(s)$, with no partial fractions at all.

```formula
$$\textbf{Initial value theorem:}\quad f(0^+) = \lim_{s\to\infty} sF(s)$$
$$\textbf{Final value theorem:}\quad f(\infty) = \lim_{s\to0} sF(s) \quad (\text{only if } f \text{ settles: all poles of } sF(s) \text{ in the left half})$$
```

These are not to be memorised as magic. Below we first see **why** they should be true (a picture), then **prove** them from the differentiation property of lesson 2, then see exactly **when the final value theorem lies** to you.

## The picture: $sF(s)$ is a weighted average

Write $sF(s)$ out with the definition:

$$sF(s) = \int_{0^-}^{\infty} f(t)\cdot\big(s\,e^{-st}\big)\,dt$$

The bracket $s\,e^{-st}$ is a **weight**. Its total area is always 1, whatever $s$ is (for a real $s > 0$):

$$\int_0^\infty s\,e^{-st}\,dt = s\cdot\frac1s = 1$$

(we used the step's result $\int_0^\infty e^{-st}dt = 1/s$). So $sF(s)$ is a **weighted average of $f(t)$**: like a final exam mark made of 30 % of the first test and 70 % of the second, it is $f$ at different times, mixed in proportions that add up to 1.

![The weight s·e^(-st) for three values of s: for a large s it is crowded near t = 0+, for a small s it is spread far out](fig:ss5-weight-window)

Now move $s$:
- **$s$ very large:** the weight is a tall, thin spike that lives only in the first $1/s$ seconds. The average sees only the values of $f$ just after $t = 0$. So $sF(s) \to f(0^+)$.
- **$s$ very small:** the weight is low and spread over a very long time (about $1/s$ seconds). The early part of $f$ hardly counts; the average is ruled by the far end. So, **if $f$ settles to a final value**, $sF(s) \to f(\infty)$.

The picture already shows the catch in the second case: an average of a signal that keeps swinging or keeps growing is not a "final value". We will come back to that.

## Proof of the initial value theorem

Start from the differentiation property (lesson 2):

$$\int_{0^-}^{\infty} f'(t)\,e^{-st}\,dt = sF(s) - f(0^-)$$

Split the integral on the left at $t = 0^+$ into two pieces.

1. **From $0^-$ to $0^+$**, a gap of zero width. If $f$ jumps at $t = 0$, $f'$ has an impulse there whose size is the jump. Inside this tiny gap $e^{-st} = 1$, so this piece is just the jump: $f(0^+) - f(0^-)$. It does not depend on $s$ at all.
2. **From $0^+$ to $\infty$**, where $f'$ is an ordinary function. As $s \to \infty$, $e^{-st}$ crushes every $t > 0$ to zero, so this piece $\to 0$.

![f(t) jumps from 1 to 3 at t = 0, so f'(t) has an impulse of size 2 at t = 0 plus a smooth part; for a large s the factor e^(-st) wipes out the smooth part but not the impulse](fig:ss5-ivt-proof)

So as $s \to \infty$, the left side tends to $f(0^+) - f(0^-)$. The right side tends to $\lim sF(s) - f(0^-)$. Set them equal:

$$f(0^+) - f(0^-) = \lim_{s\to\infty} sF(s) - f(0^-) \quad\Rightarrow\quad f(0^+) = \lim_{s\to\infty} sF(s)$$

The $f(0^-)$ cancels. Notice what the proof did **not** need: anything about the poles. Only the first instant matters, so **the initial value theorem works even for unstable signals.**

**One condition.** The proof assumed $f$ has no impulse **at** $t = 0$ itself. An impulse in $f$ shows up as a constant term in $F(s)$ (lesson 3: equal degrees). Then $sF(s) \to \infty$. In that case, take the constant out first (that is the impulse) and apply the theorem to the proper part that is left.

```formula
$$f(0^+) = \lim_{s\to\infty} sF(s) \qquad \text{for a strictly proper } F(s) \text{ (degree of top < degree of bottom)}$$
Valid whatever the poles are. If the degrees are equal, remove the constant (an impulse at $t = 0$) first.
```

### The degree-gap shortcut

Let the top of $F(s)$ have degree $m$ and leading coefficient $b$, and the bottom have degree $n$ and leading coefficient $a$. Multiplying by $s$ raises the top's degree to $m + 1$. For very large $s$ only the highest powers matter, so $sF(s) \approx \dfrac{b\,s^{m+1}}{a\,s^n}$.

- **Gap $n - m = 1$:** the powers are equal, so $sF(s) \to \dfrac{b}{a}$, the ratio of the leading coefficients.
- **Gap 2 or more:** the bottom wins, so $sF(s) \to 0$. The signal starts at 0.
- **Gap 0:** there is an impulse at $t = 0$ (see the condition above).

![How a signal starts: degree gap 2 or more starts at 0; gap 1 starts at the ratio of leading coefficients; gap 0 has an impulse at t = 0](fig:ss5-ivt-degree)

```remember
- Initial value: degree gap ≥ 2 → $f(0^+) = 0$; gap 1 → $f(0^+)$ = (leading coefficient of top) ÷ (leading coefficient of bottom); gap 0 → impulse at $t = 0$.
- The initial value theorem does **not** care where the poles are.
```

```example Degree one apart
:::given
$X(s) = \dfrac{3s + 5}{s^2 + 10s + 21}$.
:::find
$x(0^+)$.
:::idea What happens at once is seen at very large s.
:::step Multiply by $s$
$sX(s) = \dfrac{3s^2 + 5s}{s^2 + 10s + 21}$
:::step Divide top and bottom by $s^2$
$\dfrac{3 + 5/s}{1 + 10/s + 21/s^2}$
:::step As $s \to \infty$ every term with $s$ underneath goes to 0
$\dfrac{3}{1} = 3$
:::answer
$x(0^+) = 3$. (GATE 2014.) Trap: $5/21$ is $X(0)$, the value of the transform at $s = 0$, which is not the initial value of anything.
:::more **The first moment of a race:** only the fastest count: the highest powers.

**Wrong turns**
- 5/21.
- 0.
- ∞.

**Rule by the gap (n below minus m above):** gap 1: ratio of the leading numbers; gap ≥ 2: 0; gap 0: impulse, divide first ✓: no calculation at all.

**By partial fractions:** poles −3, −7: (−9 + 5)/4 = −1; (−21 + 5)/(−4) = 4: sum 3 ✓.

**So x(t)** = −e^(−3t) + 4e^(−7t): final 0.

**Physical use:** initial current when a coil and a capacitor are switched: from I(s) without inverse.

**x′(0⁺):** lim s(sX − 3) = −25: check with x(t): 3 − 28 = −25 ✓.

**In the exam** 10 seconds.
:::remember **f(0⁺) = lim sF at s → ∞: only the highest powers.**
```

```example Degree two apart, and its final value
:::given
$F(s) = \dfrac{5}{s(s^2 + 3s + 2)}$.
:::find
$f(0^+)$ and $f(\infty)$.
:::idea Large s for the start, small s for the end.
:::step Numerator degree 0, denominator degree 3; $sF(s)$
$\dfrac{5}{s^2 + 3s + 2}$
:::step $s \to \infty$: the bottom grows, the top stays 5
$f(0^+) = 0$
:::step Final value: poles of $sF(s)$ are the roots of $s^2 + 3s + 2 = (s+1)(s+2)$, at $-1$ and $-2$, both in the left half
theorem valid
:::step $s \to 0$
$\dfrac{5}{0 + 0 + 2} = \dfrac52$
:::answer
$f(0^+) = 0$ and $f(\infty) = 5/2$. (GATE 2004, asked word for word in APSC AE (PHE) 2024 Q34: the answer for the **initial** value is 0; $5/2$ is the trap, being the **final** value.)
:::more **Start and end of a journey** read from the ticket, without travelling.

**Wrong turns**
- 5/2 for the start.
- 5: "leading number".
- Final 0.

**Whole signal:** 2.5 − 5e^(−t) + 2.5e^(−2t): 0 ✓, 2.5 ✓.

**Slope at 0:** 0 (gap 3); curvature 5 ✓.

**Which question was asked?** Underline "initial" or "final": the APSC options hold both.

**Memory:** beginning = **big** s; end = small s. (Time and s are opposites.)

**Test with 1/s:** both give 1 ✓; with 1/(s + 1): 1 and 0 ✓: a mini-check if you forget which is which.

**Unit of the answer:** that of f.
:::remember **End: put s = 0 in sF, but only if it settles.**
```

```example A system with a right-half pole
:::given
$X(s) = \dfrac{s + 2}{s^2 + 2s - 2}$ (one root of the denominator is positive: $-1 + \sqrt3 \approx 0.73$).
:::find
$x(0^+)$.
:::idea At the start no one knows yet that it will run away.
:::step $sX = \dfrac{s^2 + 2s}{s^2 + 2s - 2}$: equal degrees, leading coefficients 1 and 1
$\to 1$
:::answer
$x(0^+) = 1$. The unstable pole does not matter for the initial value. (The value $X(0) = -1$ is **not** an initial value.)
:::more **On the first step you cannot see that the ladder will break.**

**Wrong turns**
- −1.
- "Does not exist, unstable".
- 2.

**Final value:** no: pole at +0.73: grows ✓.

**Why does the start theorem not need stability?** As s → ∞ one is far to the right of all poles, inside the ROC ✓. For the end one must go to s = 0: there a pole may be in the way.

**The two parts of x(t):** the values at the roots are (r + 2)/(2r + 2): r = 0.732: 0.789; r = −2.732: 0.211: sum 1 ✓.

**e^(3t):** s/(s − 3) → 1 ✓.

**MSQ statement:** "initial value theorem is valid for all rational proper X" true; the final value theorem needs all poles of sF on the left.
:::remember **Initial value holds for unstable ones too.**
```

```example Equal degrees: take the impulse out first
:::given
$X(s) = \dfrac{s+2}{s+1}$.
:::find
$x(0^+)$.
:::idea With an impulse in it, first take it out.
:::step Blindly: $sX = \dfrac{s^2 + 2s}{s+1}$ grows without limit as $s \to \infty$
not usable
:::step Divide: $s + 2 = 1\cdot(s+1) + 1$
$X = 1 + \dfrac{1}{s+1}$
:::step The "1" is $\delta(t)$, sitting at $t = 0$, gone at $0^+$. Apply the theorem to $\dfrac{1}{s+1}$
$\lim_{s\to\infty}\dfrac{s}{s+1} = 1$
:::answer
$x(t) = \delta(t) + e^{-t}$, so $x(0^+) = 1$.
:::more **First let the bang fade away,** then listen.

**Wrong turns**
- ∞.
- 2 (at s = 0).
- 1 by "ratio of leading numbers": right number by accident: here the ratio is the size of the impulse! With (3s + 5)/(s + 1): impulse 3, x(0⁺) = 2 ✓ shows the difference.

**Circuit:** a voltage step's derivative on R + C: current with an impulse: e.g. admittance (s + 2)/(s + 1).

**0⁻, 0, 0⁺:** x(0⁻) = 0; at 0 the δ; x(0⁺) = 1 ✓.

**Short way:** remainder of the division over the leading term below: 1/1.

**For s²-types:** (s² + 1)/(s² + 3s + 2): 1 and the rest (−3s − 1)/(s² + 3s + 2): x(0⁺) = −3 ✓ negative though all looks positive.
:::remember **Divide first.**
```

### Bonus: the starting slope

Apply the same theorem to $f'(t)$. If $f$ jumps at $t = 0$, $f'$ contains an impulse of size $f(0^+) - f(0^-)$, which we must remove first; what is left has transform $sF(s) - f(0^+)$. So

$$f'(0^+) = \lim_{s\to\infty} s\big[sF(s) - f(0^+)\big]$$

```example Starting slope of (1 + 2t)e^(-t)
:::given
$F(s) = \dfrac{s+3}{(s+1)^2}$, so $f(0^+) = 1$ (gap 1, coefficients 1/1).
:::find
$f'(0^+)$.
:::idea The slope is again a derivative, so the same rule once more.
:::step $sF - 1 = \dfrac{s(s+3) - (s+1)^2}{(s+1)^2}$
$\dfrac{s^2 + 3s - s^2 - 2s - 1}{(s+1)^2} = \dfrac{s - 1}{(s+1)^2}$
:::step Multiply by $s$
$\dfrac{s^2 - s}{(s+1)^2}$
:::step $s \to \infty$: equal degrees, coefficients 1/1
$1$
:::answer
$f'(0^+) = 1$. Check with lesson 3's answer $f = (1 + 2t)e^{-t}$: $f' = 2e^{-t} - (1+2t)e^{-t} = (1 - 2t)e^{-t}$, which is 1 at $t = 0$ ✓.
:::more **How quickly does the car leave the line?**

**Wrong turns**
- 3.
- s²F without taking off f(0): ∞.
- −1: the pole's slope only.

**Series trick:** F at large s: (s + 3)/(s² + 2s + 1) = 1/s + 1/s² − 3/s³ by long division: the coefficients are f(0), f′(0), f″(0) ✓: 1, 1, −3: all derivatives in one go. Check: f″ = (−3 + 2t)e^(−t): −3 ✓.

**Use:** di/dt at switching: first slope of a current: V/L ✓.

**For gap 2** the slope is lim s²F directly.

**In control:** first movement in the wrong direction (negative slope): zero in the right half plane ✓.

**With derivative rule:** L{f′} = sF − f(0): then the start theorem again ✓ nothing new to learn.
:::remember **f′(0⁺) = lim s[sF − f(0⁺)].**
```

## Proof of the final value theorem, and when it works

**First way (the differentiation property).** Let $s \to 0$ in the same equation. Then $e^{-st} \to 1$ and the left side becomes

$$\int_{0^-}^{\infty} f'(t)\,dt = f(\infty) - f(0^-)$$

(the total change of $f$ from start to end), **provided $f$ actually has an end value**. Setting it equal to $\lim_{s\to0}sF(s) - f(0^-)$ gives $f(\infty) = \lim_{s\to0} sF(s)$. But notice the proviso. Putting $s = 0$ inside the integral is only allowed if the integral still makes sense at $s = 0$, which needs $f$ to settle. The formula itself cannot tell you whether that is so.

**Second way (partial fractions), which also tells us when.** Split $F(s)$ into partial fractions (lesson 3). Suppose $F(s)$ has at most a single pole at the origin:

$$F(s) = \frac{A}{s} + (\text{terms from the other poles}) \quad\Rightarrow\quad f(t) = A + (\text{terms from the other poles})$$

- If **every other pole is in the left half**, every other term dies out (lesson 1), and $f(\infty) = A$.
- Multiply by $s$: $sF(s) = A + s\cdot(\text{other terms})$. The other terms are finite at $s = 0$ (none of their poles is at 0), so $s \cdot(\dots) \to 0$ and $sF(s) \to A$. The formula gives the right answer.
- If any other pole is **on the $j\omega$ axis**, its term keeps swinging for ever; if any pole is **in the right half**, its term grows without limit; if the pole at the origin is **double**, there is a ramp. In all these cases $f$ has **no** final value, whatever number the formula gives.

Multiplying by $s$ removes exactly one pole at the origin, so the whole condition fits in one line:

```formula
$$f(\infty) = \lim_{s\to0} sF(s) \qquad \text{only if every pole of } sF(s) \text{ is in the open left half}$$
(A single pole of $F(s)$ at the origin is fine: the $s$ cancels it.)
- A pole of $sF(s)$ on the $j\omega$ axis → $f$ keeps oscillating: **no final value**.
- A pole in the right half → $f$ grows without limit: **unbounded**.
Always check the poles **first**.
```

![Four cases: stable poles (settles, formula right); poles on the j-omega axis (oscillates, formula says 0); a right-half pole (grows, formula says -1); a double pole of F at 0 (ramp, no final value)](fig:ss5-fvt-cases)

### A fast way to check a quadratic

For $s^2 + bs + c$, the two roots $r_1, r_2$ satisfy $r_1 + r_2 = -b$ and $r_1 r_2 = c$ (multiply out $(s - r_1)(s - r_2)$ and compare). If $b > 0$ and $c > 0$:
- real roots: their product is positive, so they have the same sign; their sum is negative, so both are negative;
- complex roots $\alpha \pm j\beta$: their sum $2\alpha = -b$ is negative, so $\alpha < 0$.

So **a quadratic with all three coefficients positive has both roots in the left half**, and a quadratic with a negative or missing coefficient does not. For cubic and higher polynomials, positive coefficients are needed but are **not enough**: $s^3 + s^2 + 2s + 8 = (s+2)(s^2 - s + 4)$ has two roots in the right half. There, use the Routh test (Control Systems).

```example A valid case
:::given
$Y(s) = \dfrac{10}{s(s^2 + s + 100\sqrt2)}$.
:::find
$y(\infty)$.
:::idea First ask: does it settle at all?
:::step Poles of $sY$: roots of $s^2 + s + 100\sqrt2$; all three coefficients positive
left half, theorem valid
:::step $sY = \dfrac{10}{s^2 + s + 100\sqrt2}$; put $s = 0$
$\dfrac{10}{100\sqrt2}$
:::answer
$y(\infty) = \dfrac{1}{10\sqrt2}$. (GATE 2019.)
:::more **A pendulum with friction will come to rest:** where? put s = 0.

**Wrong turns**
- 10/100 = 0.1.
- 0.
- Roots calculated: unnecessary.

**Size:** 1/14.14 = 0.0707 ✓.

**Test of stability for second order:** all coefficients of the same sign ✓; for third order Routh (ab > c).

**How does it get there?** ζ = 1/(2√141.4) = 0.042: long swinging: 4/0.5 = 8 s; first peak nearly double: 0.133.

**The strange √2** is decoration.

**Pole at s = 0 of Y** is allowed: just one: it is the steady part; sY removes it ✓. Two poles at 0: ramp: ∞.

**Sentence for the paper:** "sY(s) has all poles in the left half plane, so the theorem holds", and then the value.
:::remember **All poles of sF on the left → put s = 0.**
```

```example A sine has no final value
:::given
$F(s) = \dfrac{\omega}{s^2 + \omega^2}$.
:::find
$f(\infty)$.
:::idea A sine never comes to rest.
:::step Poles at $\pm j\omega$: on the axis
theorem not valid
:::step What the formula would say: $s\cdot\dfrac{\omega}{s^2+\omega^2}$ at $s = 0$
$0$ (a false answer)
:::answer
No final value: $f = \sin\omega t$ keeps oscillating. Answer "none of the above" (GATE 1995). Blindly using the formula gives 0, which is wrong.
:::more **Ask a clock pendulum where it will stop:** it will not.

**Wrong turns**
- 0.
- ω.
- ±1.
- "Average 0, so 0".

**Rule:** poles **on** the axis (except one at 0) or right of it: no final value ✓.

**The number 0 has a meaning:** it is the mean value. For 1 − cos: 1 ✓.

**With tiny damping:** e^(−0.001t) sin ωt: final value 0: true. So a small change of the pole changes the whole statement: the theorem is strict.

**Initial value:** 0 ✓ valid.

**In an MCQ** the option "0" always stands there, and "cannot be determined / none" is right.

**cos ωt:** s²/(s² + ω²) at 0: 0: same trap.
:::remember **Poles on the jω axis → no final value.**
```

```example An unbounded signal
:::given
$Y(s) = \dfrac{1}{s(s - 1)}$.
:::find
Its final value.
:::idea The formula gives a number even when there is no end value.
:::step Poles of $sY = \dfrac{1}{s-1}$: at $s = +1$, the right half
theorem not valid
:::step The actual signal: cover-up gives $\dfrac{1}{s-1} - \dfrac1s$
$y = e^t - 1$
:::answer
Unbounded. The formula would wrongly give $-1$. (AEGCL 2023; GATE EC 2007 asked the same.)
:::more **A bank account at compound interest** has no end value.

**Wrong turns**
- −1.
- 1.
- 0.

**Look for the sign:** s − 1 below: a minus in the denominator → stop ✓ first look.

**The −1** in the formula is the part that is left if one forgets e^t: y = e^t − 1.

**Same with feedback:** 1/(s − 1) with K = 3 in negative feedback: 3/(s + 2): stable, final 1.5 ✓: now allowed.

**Values:** t = 1: 1.72; t = 5: 147.

**Two exams, same question:** so it is worth learning: "unbounded".

**Checklist for final value questions:** (1) write sF and cancel; (2) roots; (3) all left? (4) s = 0. Step 3 is the one that costs marks.
:::remember **Pole on the right → runs away.**
```

```example The formula gives the average, not a final value
:::given
$F(s) = \dfrac{1}{s(s^2 + 4)}$, whose signal is $\dfrac14(1 - \cos2t)$ (lesson 3).
:::find
Is $f(\infty) = \lim sF(s)$?
:::idea Here the formula gives only the middle of the swing.
:::step Poles of $sF = \dfrac{1}{s^2+4}$: at $\pm j2$, on the axis
theorem not valid
:::step The formula: $\dfrac{1}{0 + 4}$
$\dfrac14$
:::answer
No final value: $f$ swings between 0 and 0.5 for ever. The formula's $1/4$ is only the **average** level of the swing, exactly what the weighted-average picture predicts. It is not a final value.
:::more **A swing's middle position is not its place of rest.**

**Wrong turns**
- ¼.
- ½.
- 0.

**Still useful:** if you want the dc part of a periodic signal, sF at 0 gives it ✓: mean output of a converter.

**Proof:** a pole at 0 has the residue ¼: this is the constant term; the rest only swings ✓.

**With damping term s:** 1/(s(s² + 0.1s + 4)): final ¼ ✓ real.

**So three cases**

| poles of sF | formula gives |
|---|---|
| all left | end value |
| simple pair on the axis | mean value |
| right half | nonsense |

**Exam sentence:** "does not exist; oscillates between 0 and 0.5".
:::remember **Check the poles before the formula.**
```

## A use you will meet again: dc gain

If a stable system $H(s)$ gets a unit step, the output is $Y(s) = H(s)/s$. Then $sY(s) = H(s)$, and the final value theorem gives

$$y(\infty) = \lim_{s\to0} H(s) = H(0)$$

$H(0)$ is called the **dc gain**: the factor by which a steady (dc) input is finally multiplied.

```example Final value of a step response
:::given
$F(s) = \dfrac{10}{s(s + 5)}$.
:::find
$f(\infty)$.
:::idea A pole at 0 from the step, the other dies away.
:::step Poles of $sF = \dfrac{10}{s+5}$: at $-5$, left half
valid
:::step Put $s = 0$
$\dfrac{10}{5} = 2$
:::answer
$f(\infty) = 2$. Sense check by inverting: $\dfrac{10}{s(s+5)} = \dfrac2s - \dfrac{2}{s+5}$, so $f = 2 - 2e^{-5t} \to 2$ ✓.
:::more **A bath tub with a leak:** the level where in and out are equal.

**Wrong turns**
- 10.
- 50.
- 0 ("5 dies").

**DC thinking:** a step into 10/(s + 5): gain at dc 2 ✓: capacitor open, coil closed.

**How fast?** τ = 0.2 s; 98% after 0.8 s ✓.

**Start:** 0, slope 10.

**With input 3u(t):** 6.

**With ramp:** ∞; follows with slope 2.

**Closed loop:** if 10/(s + 5) stands in unity feedback: 10/(s + 15): 0.667: error ⅓ = 1/(1 + 2) ✓ control: K_p = 2.

**This is the easy version** for warming up: in GATE the same step hides behind a block diagram or an RC network: always "put s = 0, check left".
:::remember **10/5 = 2.**
```

## How the exam asks it

```remember
- $f(0^+) = \lim_{s\to\infty}sF(s)$: always valid for a strictly proper $F$, stable or not; degree gap ≥ 2 → 0; gap 1 → ratio of leading coefficients; gap 0 → impulse at 0 (remove it first).
- $f(\infty) = \lim_{s\to0}sF(s)$: only if all poles of $sF(s)$ are in the open left half (one pole of $F$ at the origin is fine).
- $j\omega$-axis poles → oscillates (no final value); right-half poles → unbounded.
- Quadratic: all coefficients positive ⇔ both roots in the left half.
- Step response of a stable system ends at $H(0)$, the dc gain.
```

```watchout
- Check stability **before** the final value theorem, never after.
- The initial value is a limit at $s \to \infty$, not the value $F(0)$; the final value is a limit of $sF(s)$, not of $F(s)$.
- When the final value theorem is not valid, the formula still produces a number (0, −1, an average). That number is a trap.
```

**Typical GATE-style question:** The final value of f(t) whose transform is F(s) = 10/(s(s + 5)) is (A) 10 (B) 0 (C) 2 (D) 5. Answer: (C)
