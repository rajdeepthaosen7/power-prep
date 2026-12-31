A first-order linear equation can always be solved by one trick: multiply by the **integrating factor**, and the left side becomes the derivative of a product. GATE uses this for decaying currents and voltages, and for "find $y$ at this point" questions.

## The integrating factor

```definition
- **Standard form:** $\dfrac{dy}{dx} + P(x)\,y = Q(x)$. The coefficient of $\dfrac{dy}{dx}$ must be 1 first.
- **Integrating factor (IF):** $e^{\int P\,dx}$.
```

```formula
- $y \cdot \text{IF} = \displaystyle\int Q \cdot \text{IF}\,dx + C$.
- **Product shortcut:** $x\dfrac{dy}{dx} + y = \dfrac{d}{dx}(xy)$, so $x y' + y = f(x)$ gives $xy = \int f\,dx + C$.
- **Growth and decay:** $\dfrac{dy}{dt} = ky$ gives $y(t) = y(t_0)\,e^{k(t - t_0)}$. It works backwards in time too.
- **Constant input:** $\dfrac{dy}{dt} + ay = b$ gives $y = \dfrac{b}{a} + \left(y(0) - \dfrac{b}{a}\right)e^{-at}$.
```

### Why the integrating factor works

Look at the product rule: $\dfrac{d}{dx}(uy) = u\dfrac{dy}{dx} + u'y$. The left side of our equation, $\dfrac{dy}{dx} + Py$, is almost of this form. It only lacks a factor $u$. So multiply the equation by an unknown $u$:

$$u\frac{dy}{dx} + uPy = uQ$$

For the left side to be exactly $\dfrac{d}{dx}(uy)$ we need $u' = uP$. That is a separable equation for $u$: $\dfrac{du}u = P\,dx$, so $\ln u = \int P\,dx$ and $u = e^{\int P\,dx}$. **This is where the strange factor comes from: it is chosen so that the left side closes up into one derivative.** Then integrate both sides.

### Why the answer to a constant input looks like this

$\dfrac{dy}{dt} + ay = b$. After a long time nothing changes any more: $\dfrac{dy}{dt} = 0$, so $y = \dfrac ba$. This is the **final value**. How does the distance $z = y - \dfrac ba$ from it behave? Put in: $\dfrac{dz}{dt} = -az$. So the distance dies away as $e^{-at}$. In words:

```remember
$$y = \text{final} + (\text{start} - \text{final})\,e^{-t/\tau}, \qquad \tau = \frac1a$$
This is the formula of every RC and RL circuit.
```

![Start, final value, and an exponential between them](fig:de-first)

```example Worked example 1: constant input
Solve $\dfrac{dy}{dx} + y = 1$ with $y(0) = 0$.
:::given $P = 1$, $Q = 1$, IF $= e^x$
:::find $y(x)$
:::idea Multiply by a factor that makes the left side one single derivative.
:::step $ye^x = \int e^x\,dx + C = e^x + C$, so $y = 1 + Ce^{-x}$.
$y(0) = 1 + C = 0$, so $C = -1$.
:::answer $\ans{y = 1 - e^{-x}}$
:::more **Filling a leaking bucket:** quick at first, then slower, until inflow equals leak.

**Wrong turns**
- 1 + e^(−x).
- C fixed before the PI is added.
- Factor e^(−x).

**Without calculation:** end value 1 (y′ = 0), start 0, time constant 1: y = end + (start − end)e^(−x/τ) ✓: this one line solves all first order steps: RC, RL, heat, motor.

**Numbers:** after 1: 0.632; 3: 0.95; 5: 0.993.

**Slope at the start** 1: straight on one would arrive at x = 1 ✓ measuring τ from a picture.

**With y(0) = 3:** 1 + 2e^(−x): falls to 1.

**Integrating factor idea:** (y e^x)′ = y′e^x + y e^x ✓: product rule backward.

**Separation works too:** dy/(1 − y) = dx: −ln(1 − y) = x ✓.

**Laplace:** 1/(s(s + 1)) ✓ third way.
:::remember **Factor e^(∫P dx).** This is the RC charging curve.
```

```example Worked example 2: the product shortcut
Solve $x\dfrac{dy}{dx} + y = x^2$ with $y(1) = 1$, for $x > 0$.
:::given the left side is $\dfrac{d}{dx}(xy)$
:::find $y(x)$
:::idea Sometimes it already is a product.
:::step $xy = \dfrac{x^3}{3} + C$. At $x = 1$: $1 = \tfrac13 + C$, so $C = \tfrac23$.
:::answer $\ans{y = \dfrac{x^2}{3} + \dfrac{2}{3x}}$
:::more **A gift already wrapped:** look before you calculate.

**Wrong turns**
- Factor e^x or e^(∫1/x) = x used on the undivided equation: then x² y′.
- y = x³/3 + ⅔: not divided by x.
- C = 1.

**The regular way:** ÷ x: y′ + y/x = x: IF = e^(ln x) = x: xy′ + y = x² ✓: back at the start: the equation was already multiplied.

**Check:** y′ = 2x/3 − 2/(3x²); xy′ + y = 2x²/3 − 2/(3x) + x²/3 + 2/(3x) = x² ✓.

**y(2)** = 4/3 + 1/3 = 5/3.

**At x = 0** it breaks off (1/x): interval x > 0; only with C = 0 it passes through 0 ✓.

**Other wrapped gifts:**
- y′ sin x + y cos x = (y sin x)′
- (xy′ − y)/x² = (y/x)′ ✓
- 2yy′ = (y²)′

**In exact equations** the same eye is needed.
:::remember **xy′ + y = (xy)′.**
```

```example Worked example 3: a ramp input
Solve $\dfrac{dy}{dx} + 2y = 4x$ with $y(0) = 0$.
:::given IF $= e^{2x}$
:::find $y(x)$
:::idea After a ramp the output follows as a ramp, a little behind.
:::step $ye^{2x} = \int 4x\,e^{2x}\,dx = (2x - 1)e^{2x} + C$ (by parts).
$y = 2x - 1 + Ce^{-2x}$; $y(0) = -1 + C = 0$, so $C = 1$.
:::answer $\ans{y = 2x - 1 + e^{-2x}}$. Check: $y' + 2y = 2 - 2e^{-2x} + 4x - 2 + 2e^{-2x} = 4x$.
:::more **A dog follows its walking master** always half a second behind.

**Wrong turns**
- y = 2x: put in: 2 + 4x ≠ 4x.
- By parts slip: (2x + 1)e^(2x).
- C = 0.

**Guess instead:** try y = ax + b: a + 2ax + 2b = 4x: a = 2, b = −1 ✓: ten seconds; then add Ce^(−2x).

**Steady lag:** the input wants 2x; output 2x − 1 = 2(x − ½): lag = time constant ½ ✓: same rule as in control: ramp error = 1/K_v.

**Values:** y(1) = 1.135; y(3) = 5.002.

**At the start:** y ≈ 2x²: soft start, since y′(0) = 0 ✓.

**Circuit:** RC with ramp voltage: thermometers in an oven that heats up show too little by slope × τ ✓.

**Superposition:** 4x + 6: add 3(1 − e^(−2x)).
:::remember **y = 2x − 1 + e^(−2x).**
```

```example Worked example 4: decay, forwards and backwards
A voltage obeys $\dfrac{dv}{dt} + 0.5v = 0$ with $v(0) = 10$. Find $v(2)$ and $v(-2)$.
:::given $v(t) = 10e^{-0.5t}$
:::find both values
:::idea Forward it dies, backward it was larger.
:::step $v(2) = 10e^{-1} = 3.68$. $v(-2) = 10e^{1} = 27.18$.
:::answer $\ans{3.68 \text{ and } 27.18}$. Going back in time, a decaying quantity was **larger**.
:::more **A film played backward:** the cooling tea gets hotter.

**Wrong turns**
- v(−2) = 3.68.
- 10 − 0.5 · 2 = 9: straight line.
- "Negative time not allowed".

**Product:** 3.68 · 27.18 = 100 = 10² ✓: geometric symmetry around t = 0.

**Half-life:** ln 2/0.5 = 1.386.

**Ratio over equal times** is always the same: each 2 units ÷ e ✓: a test for measured curves: on log paper a straight line.

**Age of wood by carbon-14:** exactly this backward way: half-life 5730 years: 25% left: 11,460 years ✓.

**Two measurements → constant:** v(1) = 6, v(3) = 1.5: ratio 4 in 2: k = ln 4/2 = 0.693.

**Units:** 0.5 per second; exponent has no unit.

**In circuits** the equation is usually valid only from the switching on: backward beyond this moment makes no sense ✓.
:::remember **e^(−0.5t): t = −2 → e⁺¹.**
```

## Where a unique solution exists

```formula
- Write the equation in standard form $y' + P(x)y = Q(x)$.
- If $P$ and $Q$ are continuous on an open interval that contains $x_0$, the problem $y(x_0) = y_0$ has **exactly one** solution on that interval.
- The interval ends where $P$ or $Q$ breaks down (usually where the old coefficient of $y'$ is zero).
- Any smaller interval that still contains $x_0$ also works; an interval that crosses a break point does not.
```

### Why a break point stops the solution

$P$ says how strongly $y$ pulls on its own change. Where $P$ becomes infinite, the slope may become infinite, and the solution can run off to infinity there. Behind this wall the starting value has no more say: you could continue there with any constant. So the promise "exactly one solution" holds only up to the first wall on each side of the starting point.

```example Worked example 5: the interval for a unique solution
On which interval is $(x^2 - 4)\dfrac{dy}{dx} + xy = 1$, $y(1) = 0$, sure to have a unique solution?
:::given divide by $x^2 - 4$: $P = \dfrac{x}{x^2 - 4}$, $Q = \dfrac{1}{x^2 - 4}$
:::find the break points and the piece holding $x_0 = 1$
:::idea Bring it to the plain form, and look where it breaks.
:::step $P$ and $Q$ break at $x = \pm 2$. The start point $1$ lies between them.
:::answer $\ans{-2 < x < 2}$, or any open interval inside it that contains 1.
:::more **A bridge between two gaps:** one can walk only up to the edges.

**Wrong turns**
- x > 2.
- All x except ±2: three separate pieces ✓: one start point lives only in one.
- 1 included at the ends.

**Start value elsewhere:** y(3) = 0: interval (2, ∞); y(−5): (−∞, −2) ✓.

**Theorem:** P and Q continuous → exactly one solution on the whole piece ✓. For nonlinear equations the piece may be smaller (tan x!).

**Real solution:** IF = √(4 − x²) (up to sign): y = −[sin⁻¹(x/2) − π/6]/√(4 − x²): at ±2 it runs away ✓: the edges are real.

**GATE form:** "the largest interval in which a unique solution exists": first divide by the leading coefficient, then list zeros.

**Hidden breaks:** tan x: at π/2; ln x: x > 0; √x: x ≥ 0 ✓.

**Quick:** 20 seconds; no solving.
:::remember **The piece between the breaks that holds the start.**
```

```remember
- Make the coefficient of $y'$ equal to 1 before you read off $P$.
- $y' - ky = 0$ (note the minus) means growth: $y = Ce^{kt}$.
- Check your answer with the starting value, then with the equation.
```

```watchout
- $e^{\int P\,dx}$, not $e^{P}$: with $P = 2x$ the IF is $e^{x^2}$.
- For the existence question, the interval must contain the start point **and** no break point.
- $i(4) = 10$ with $i' = 0.2i$: write $i = 10e^{0.2(t - 4)}$ straight away; do not solve for $C$ from $t = 0$.
```

## Exercise 6B

1. Solve $y' + 3y = 0$ with $y(0) = 2$.
2. Solve $y' + y = 2$ with $y(0) = 0$.
3. Solve $y' - y = e^{x}$ with $y(0) = 0$.
4. Solve $x y' + y = 2x$ with $y(1) = 3$.
5. Solve $y' + y = x$ with $y(0) = 0$.
6. $i' = -0.5i$ and $i(2) = 4$. Find $i(0)$.
7. $\dfrac{dq}{dt} = 0.1q$ and $q(5) = 20$. Find $q(0)$ (2 decimals).
8. Find the integrating factor of $y' + \dfrac{2}{x}y = x$.
9. Solve $y' + \dfrac{2}{x}y = x$ for $x > 0$ with $y(1) = 0$.
10. Give the largest interval for a unique solution of $(t - 3)y' + y = t$, $y(1) = 0$.

**Answers:** 1. $2e^{-3x}$ 2. $2 - 2e^{-x}$ 3. $xe^{x}$ 4. $y = x + \tfrac2x$ 5. $x - 1 + e^{-x}$ 6. $4e \approx 10.87$ 7. $20e^{-0.5} \approx 12.13$ 8. $x^2$ 9. $y = \tfrac{x^2}{4} - \tfrac{1}{4x^2}$ 10. $t < 3$, that is $(-\infty, 3)$
