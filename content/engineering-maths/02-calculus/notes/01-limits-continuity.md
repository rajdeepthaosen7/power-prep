Calculus starts with one question: what value does $f(x)$ get close to as $x$ gets close to a point? That value is the **limit**. Continuity and the derivative are both built on it. GATE asks about this almost every year, usually as "is this function continuous / differentiable at $x = 0$?".

## Why we need limits at all

A car passes a pole. How fast is it at **that very moment**? Speed is distance divided by time. But in one moment the distance is 0 and the time is 0, and $\frac00$ tells us nothing. So we cheat a little: take the distance in 1 second, then in 0.1 second, then in 0.01 second. The answers may go 21, 20.1, 20.01. We never reach zero time, but everybody can see where the numbers are going: **20**. That is a limit. It asks where the values are **heading**, not what happens at the point itself.

So whenever you see $\frac00$, don't say "impossible". Say: "two things become small together; which one is faster?"

## Limits

```definition
- **Limit:** $\lim_{x \to a} f(x) = L$ means $f(x)$ gets as close to $L$ as we like when $x$ is close enough to $a$ (but not equal to $a$).
- **Left-hand limit (LHL):** $\lim_{x \to a^-} f(x)$, coming from values smaller than $a$. **Right-hand limit (RHL):** $\lim_{x \to a^+} f(x)$, coming from bigger values.
- The limit exists **only when LHL = RHL**.
```

```formula
- $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$, $\quad \lim_{x \to 0} \dfrac{\tan x}{x} = 1$, $\quad \lim_{x \to 0} \dfrac{1 - \cos x}{x^2} = \dfrac12$.
- $\lim_{x \to 0} \dfrac{e^x - 1}{x} = 1$, $\quad \lim_{x \to 0} \dfrac{a^x - 1}{x} = \ln a$, $\quad \lim_{x \to 0} \dfrac{\ln(1 + x)}{x} = 1$.
- $\lim_{x \to 0} (1 + x)^{1/x} = e$, $\quad \lim_{x \to \infty} \left(1 + \dfrac{k}{x}\right)^{x} = e^{k}$.
- $\lim_{x \to a} \dfrac{x^n - a^n}{x - a} = na^{n-1}$.
- **L'Hospital's rule:** if putting $x = a$ gives $\dfrac00$ or $\dfrac{\infty}{\infty}$, then $\lim \dfrac{f}{g} = \lim \dfrac{f'}{g'}$. Repeat while the form stays $\dfrac00$.
```

### Why these limits are true

**$\frac{\sin x}{x} \to 1$.** Draw a circle of radius 1 and a small angle $x$. The arc has length $x$, the straight height has length $\sin x$, and the outer height is $\tan x$. From the picture $\sin x < x < \tan x$. Divide by $\sin x$: $1 < \frac{x}{\sin x} < \frac{1}{\cos x}$. When $x$ becomes small, $\cos x \to 1$, so $\frac{x}{\sin x}$ is squeezed between 1 and 1.

![For a small angle the height, the arc and the outer height become the same](fig:cal-sinx)

**$\frac{1 - \cos x}{x^2} \to \frac12$.** Write $1 - \cos x = 2\sin^2\frac x2$. For a small angle this is $2\left(\frac x2\right)^2 = \frac{x^2}{2}$.

**$\frac{e^x - 1}{x} \to 1$.** This is what makes the number $e$ special: the curve $e^x$ has slope exactly 1 where it crosses the axis. Near 0 it runs like the line $1 + x$. Turn it over and you get $\frac{\ln(1+x)}{x} \to 1$.

**$\left(1 + \frac kx\right)^x \to e^k$.** Take the logarithm: $x\ln\left(1 + \frac kx\right) \approx x\cdot\frac kx = k$. (This is money with interest added more and more often.)

**L'Hospital's rule.** Suppose $f$ and $g$ are both 0 at $a$. Very near $a$, each curve looks like a straight line through zero: $f \approx f'(a)(x - a)$ and $g \approx g'(a)(x - a)$. Divide: $(x - a)$ cancels, and only the slopes are left. Two runners start from the same line; after a short time the ratio of their distances is the ratio of their speeds. **This also shows why the form must be $\frac00$ (or $\frac\infty\infty$):** if they do not start from the same line, the speeds alone do not decide.

```example Worked example 1: a standard limit
Find $\lim_{x \to 0} \dfrac{\sin 3x}{x}$.
:::given $\given{\dfrac{\sin 3x}{x}}$ as $x \to 0$
:::find the limit
:::idea For small angles the sine is the angle itself.
:::step Make the angle and the denominator match: multiply and divide by 3.
$\dfrac{\sin 3x}{x} = 3 \cdot \dfrac{\sin 3x}{3x}$
:::step As $x \to 0$, $3x \to 0$ too, so $\dfrac{\sin 3x}{3x} \to 1$.
$3 \times 1$
:::answer $\ans{3}$
:::more **A small piece of a circle looks straight:** arc and height are the same: sin 0.03 = 0.029996.

**Wrong turns**
- 1: "sin x/x = 1": here the angle is 3x, below stands x.
- 0/0 = 0 or "does not exist".
- Degrees: the rule only holds in radians (in degrees π/180).

**Test with a number:** x = 0.01: sin 0.03/0.01 = 2.9996 ✓: the quickest check of each limit with the GATE calculator.

**Relatives**

| limit at 0 | value |
|---|---|
| tan kx/x | k |
| (1 − cos x)/x² | ½ |
| (eˣ − 1)/x | 1 |
| ln(1 + x)/x | 1 |
| sin 3x/sin 5x | 3/5 |

**Change one thing:** x → ∞ instead of 0: sin 3x/x → 0, because the top stays below 1: always look first **where** x goes.

**Where is it used?** The sinc function in signals: its value at 0 is this limit.
:::remember **sin(kx)/x → k.**
```

```example Worked example 2: L'Hospital's rule used three times
Find $\lim_{x \to 0} \dfrac{x - \sin x}{x^3}$.
:::given putting $x = 0$ gives $\dfrac00$
:::find the limit
:::idea Both go to zero: then the slopes decide who is faster.
:::step Differentiate top and bottom.
$\dfrac{1 - \cos x}{3x^2}$, still $\dfrac00$
:::step Again.
$\dfrac{\sin x}{6x}$, still $\dfrac00$
:::step Again.
$\dfrac{\cos x}{6} \to \dfrac16$
:::answer $\ans{\dfrac16}$
:::more **A runner and his shadow:** x and sin x start together with the same speed and even the same bending; only at the third order do they part.

**Wrong turns**
- Quotient rule: top and bottom are differentiated **separately**.
- Going on when it is no longer 0/0: after the third step cos 0/6 is no 0/0: stop.
- Answer 0: "x and sin x cancel".

**By series, in one line:** sin x = x − x³/6 + x⁵/120: x − sin x = x³/6: divided by x³: 1/6 ✓. For everything around 0 the series is quicker than L'Hospital: know five of them: sin, cos, eˣ, ln(1 + x), (1 + x)ⁿ.

**Test:** x = 0.1: (0.1 − 0.0998334)/0.001 = 0.1666 ✓. With x = 0.0001 the calculator says nonsense (digits lost): do not take x too small.

**Change one thing:** below x²: 0; below x⁴: ∞ (no limit).

**When is L'Hospital allowed?** 0/0 or ∞/∞ only; 0·∞ and ∞ − ∞ must first be turned into a fraction.
:::remember **0/0 → differentiate top and bottom, again if need be.**
```

## Continuity

```definition
- $f$ is **continuous at $x = a$** when three things agree: LHL $=$ RHL $= f(a)$.
- Polynomials, $\sin$, $\cos$, $e^x$ are continuous everywhere. $\ln x$ is continuous for $x > 0$. A fraction is continuous wherever its denominator is not zero.
- Sums, products and compositions of continuous functions are continuous.
```

```example Worked example 3: making a piecewise function continuous
$f(x) = \begin{cases} kx + 1, & x \le 2 \\ x^2 - 1, & x > 2 \end{cases}$. Find $k$ so that $f$ is continuous at $x = 2$.
:::given the two pieces meet at $x = 2$
:::find $\find{k}$
:::idea The two pieces of road must meet at the same height.
:::step LHL $= f(2)$ from the first piece.
$2k + 1$
:::step RHL from the second piece.
$4 - 1 = 3$
:::step Set them equal.
$2k + 1 = 3$
:::answer $\ans{k = 1}$
:::more **Two teams build a bridge from both banks:** in the middle the heights must agree.

**Wrong turns**
- k from f(2) = 0.
- x² − 1 with x = 2: 3 ✓ not 4.
- Slopes made equal: that is a further demand (differentiable): k = 4, which would contradict k = 1: so this f can be made continuous, but never smooth.

**Three things must agree:** left limit, right limit, value at the point. If the value at the point is given separately ("f(2) = 5"), it too must be 3.

**Kinds of breaks:** jump (left ≠ right), hole (limit exists, value wrong), pole (runs to infinity).

**Typical exam form:** $\dfrac{\sin 5x}{x}$ for x ≠ 0, and k at 0: k = 5: limit and continuity in one question.

**In circuits:** capacitor voltage and coil current are continuous in time; their slopes jump: just "continuous but not smooth": f with k = 1 is such a curve.
:::remember **Left value = right value.**
```

## Differentiability

```definition
- **Derivative at $a$:** $f'(a) = \lim_{h \to 0} \dfrac{f(a + h) - f(a)}{h}$.
- **Left derivative (LHD)** uses $h \to 0^-$, **right derivative (RHD)** uses $h \to 0^+$. $f$ is **differentiable at $a$** when LHD $=$ RHD.
- A graph with a sharp corner or a cusp at $a$ is **not** differentiable there.
```

```formula
- Differentiable $\Rightarrow$ continuous. The reverse is **not** true ($|x|$ is continuous at 0 but has a corner).
- For a piecewise function at the joining point $a$: (1) values must match (continuity), (2) slopes of the two pieces at $a$ must match (differentiability).
- $|x|$: continuous everywhere, not differentiable at 0. $\quad x|x|$: differentiable everywhere, its derivative $2|x|$ is continuous but not differentiable at 0.
- $(\max(0, x))^2$: differentiable, derivative $2\max(0, x)$ is continuous.
```

### Why differentiable needs more than continuous

Think of a road. **Continuous** means there is no step or gap: you can drive over it. **Differentiable** means there is also no sharp bend: the steering wheel need not jump. A road with a gap surely has no direction at the gap, so without continuity there is no slope. But a road with a sharp corner has no gap, and still two directions at the corner. So smooth implies joined, but joined does not imply smooth.

In formula: if the slope exists, then $f(a + h) - f(a) \approx f'(a)h$, and this goes to 0 with $h$. So the values must join.

```example Worked example 4: |x| at x = 0
Is $f(x) = |x|$ differentiable at $x = 0$?
:::given $f(x) = -x$ for $x < 0$ and $f(x) = x$ for $x \ge 0$
:::find LHD and RHD at 0
:::idea A corner has two slopes.
:::step Left piece $-x$ has slope $-1$.
LHD $= -1$
:::step Right piece $x$ has slope $+1$.
RHD $= +1$
:::answer $\ans{\text{Not differentiable at } 0}$ (a corner). It is still continuous: both pieces give 0 at $x = 0$.
:::more **A mountain hut roof turned round:** in the tip one cannot lay a single tangent.

**Wrong turns**
- "Derivative 0, as it is the lowest point".
- "Not continuous": it can be drawn without lifting the pen.
- Average of −1 and 1.

**Variants of the exam**

| function | at 0 |
|---|---|
| \|x\| | corner |
| x·\|x\| | smooth: slope 2\|x\| = 0 |
| \|x\|³ | smooth |
| \|sin x\| | corner |
| x^(1/3) | vertical tangent: no derivative |

**How many corners has** |x − 1| + |x + 1|? Two: at ±1; between them the function is flat: 2.

**One-way street:** differentiable → continuous; not the other way: this pair is asked in words nearly every year.

**In electronics:** a full-wave rectifier makes |sin|: the corners are what gives the harmonics.
:::remember **|x|: continuous, no derivative at 0.**
```

```example Worked example 5: finding two constants (GATE 2017 style)
$f(x) = \begin{cases} x^2, & x < 1 \\ ax + b, & x \ge 1 \end{cases}$ is differentiable at $x = 1$. Find $a$ and $b$.
:::given two pieces that must join smoothly at $x = 1$
:::find $\find{a, b}$
:::idea Smooth means: same height and same slope.
:::step Values match: $1^2 = a + b$.
$a + b = 1$
:::step Slopes match: derivative of $x^2$ at 1 is $2$; derivative of $ax + b$ is $a$.
$a = 2$
:::step Put $a = 2$ in the first equation.
$b = -1$
:::answer $\ans{a = 2, \; b = -1}$, one unique pair.
:::more **A railway switch:** the rail must meet the other in the same place **and** in the same direction, or the train jumps.

**Wrong turns**
- Only continuity: a + b = 1 has endless solutions.
- a = 1 from x² = ax.
- Slope of x² at 1 as 1.

**Picture:** 2x − 1 is just the tangent of x² at (1, 1): of course: the only line that joins smoothly.

**Same task with** x² and ax² + bx + c: two conditions, three letters: then also the second derivative.

**Order of work:** first heights, then slopes; if only slopes are matched, the curve may still have a jump and then has no derivative at all: a trap: "a = 2 with any b"? No.

**Numbers** near the joint: 0.99² = 0.9801; 2 · 1.01 − 1 = 1.02: slopes 1.99 and 2 ✓.

**Used in** roads, cam discs, splines in CAD: a corner in the slope means a jolt in the acceleration.
:::remember **Two conditions, two unknowns.**
```

## Rules of differentiation and the chain rule

```formula
- $\dfrac{d}{dx}x^n = nx^{n-1}$, $\;(e^x)' = e^x$, $\;(\ln x)' = \dfrac1x$, $\;(\sin x)' = \cos x$, $\;(\cos x)' = -\sin x$, $\;(\tan x)' = \sec^2 x$, $\;(a^x)' = a^x \ln a$.
- Product: $(uv)' = u'v + uv'$. Quotient: $\left(\dfrac uv\right)' = \dfrac{u'v - uv'}{v^2}$.
- **Chain rule:** $\dfrac{d}{dx} f(g(x)) = f'(g(x)) \cdot g'(x)$. Work from the outside in.
```

### Why these rules look as they do

- **Product rule.** Think of a rectangle with sides $u$ and $v$. Both grow a little. The new area is a strip $v\,du$ on one side and a strip $u\,dv$ on the other. (The tiny corner $du\,dv$ is too small to count.) So $(uv)' = u'v + uv'$.
- **Chain rule.** Gear wheels. If wheel 1 turns wheel 2 three times as fast, and wheel 2 turns wheel 3 twice as fast, then wheel 3 is $3\times2$ times as fast. Speeds multiply.
- **$x^n$.** It is a product of $n$ factors $x$. By the product rule each factor is differentiated once, and leaves $x^{n-1}$. There are $n$ such terms.

```example Worked example 6: chain rule
Find $\dfrac{dy}{dx}$ for $y = \sin(x^2 + 1)$ and for $y = e^{\cos x}$.
:::given two composite functions
:::find their derivatives
:::idea Peel it from the outside in.
:::step First: outside is $\sin$, inside is $x^2 + 1$.
$\cos(x^2 + 1) \cdot 2x$
:::step Second: outside is $e^{(\,)}$, inside is $\cos x$.
$e^{\cos x} \cdot (-\sin x)$
:::answer $\ans{2x\cos(x^2 + 1)}$ and $\ans{-\sin x \, e^{\cos x}}$
:::more **Gears:** if the first wheel turns 3 times as fast as the hand and the second 2 times as fast as the first: 6 times.

**Wrong turns**
- cos(x² + 1) without 2x: the most frequent mistake of all calculus.
- cos(2x).
- $e^{-\sin x}$: the exponent differentiated in place.
- $\cos x\cdot e^{\cos x - 1}$: power rule used for an e-function.

**Test at a point:** x = 0: first slope 0; second 0 ✓ (both even functions: flat at 0).

**Three layers:** sin²(3x): 2 sin 3x · cos 3x · 3 = 3 sin 6x.

**With x in base and exponent:** xˣ: take the logarithm: xˣ(ln x + 1): neither rule alone will do.

**Turned round** it is substitution in integrals: if you see f(inside)·inside′, the integral is easy: ∫2x cos(x² + 1)dx = sin(x² + 1).

**In physics:** dP/dt = (dP/dI)(dI/dt): two linked rates: always this rule.
:::remember **Slope of outside × slope of inside.**
```

```example Worked example 7: continuity of a composite function
$g(x) = x + 1$ and $f(x) = \begin{cases} 1 - x, & x \le 0 \\ x^2, & x > 0 \end{cases}$. Where can $f(g(x))$ be discontinuous?
:::given $f$ has its only joint at input 0
:::find the points where $f(g(x))$ may break
:::idea Look where the inner one reaches the break of the outer one.
:::step $f(g(x))$ can only break where $g(x)$ passes through 0.
$x + 1 = 0$, so $x = -1$
:::step Check $f$ at 0: left piece gives $1 - 0 = 1$, right piece gives $0^2 = 0$. They differ.
$f$ jumps at input 0
:::answer $\ans{\text{one discontinuity, at } x = -1}$. Only look where the inside function hits a joint of the outside function.
:::more **A pothole at kilometre 0 of the inner road:** you feel it when **your** clock brings you there, at x = −1.

**Wrong turns**
- x = 0: the place of f's break taken for that of the composite.
- x = +1.
- g is continuous, so f(g) too.

**Written out:** x ≤ −1: 1 − (x + 1) = −x: at −1: 1; x > −1: (x + 1)²: near 0: jump from 1 to 0 ✓.

**The other order g(f(x)):** f(x) + 1: breaks where f breaks: x = 0. So f∘g and g∘f have different places: read which one is asked.

**If g reached 0 several times** (g = x² − 1): possible breaks at ±1.

**Might the break be hidden?** Yes: if g only touches 0 from one side: g = x²: f(x²) uses only the piece for > 0 except at x = 0 itself: there f(0) = 1, around it x⁴ → 0: a hole. So always look from which side the inner function comes.
:::remember **g(x) = break point.**
```

```remember
- Limit exists $\iff$ LHL $=$ RHL. Continuous $\iff$ LHL $=$ RHL $= f(a)$. Differentiable $\iff$ LHD $=$ RHD.
- Differentiable $\Rightarrow$ continuous, never the other way round.
- Piecewise at a joint: match values, then match slopes.
```

```watchout
- L'Hospital's rule works only for $\dfrac00$ or $\dfrac\infty\infty$. Check the form first.
- In L'Hospital's rule, differentiate top and bottom **separately**, not with the quotient rule.
- A function like $\dfrac{\sin t}{t}$ is not defined at $t = 0$ by itself; GATE usually means the value 1 there (its limit).
```

## Exercise 2A

1. Find $\lim_{x \to 0} \dfrac{\sin 5x}{\sin 2x}$.
2. Find $\lim_{x \to 0} \dfrac{e^{2x} - 1}{x}$.
3. Find $\lim_{x \to 0} \dfrac{1 - \cos 4x}{x^2}$.
4. Find $\lim_{x \to 2} \dfrac{x^3 - 8}{x - 2}$.
5. Find $\lim_{x \to \infty} \left(1 + \dfrac{3}{x}\right)^{x}$.
6. Find $k$ so that $f(x) = \dfrac{x^2 - 9}{x - 3}$ for $x \ne 3$ and $f(3) = k$ is continuous at 3.
7. Is $f(x) = |x - 2|$ differentiable at $x = 2$?
8. $f(x) = x^3$ for $x < 1$ and $f(x) = ax + b$ for $x \ge 1$ is differentiable at 1. Find $a$ and $b$.
9. Find $\dfrac{d}{dx}\ln(\sin x)$.
10. Find $\dfrac{d}{dx}e^{x^2}$ at $x = 1$.

**Answers:** 1. $\tfrac52$ 2. 2 3. 8 4. 12 5. $e^3$ 6. $k = 6$ 7. No (corner; LHD $= -1$, RHD $= 1$) 8. $a = 3$, $b = -2$ 9. $\cot x$ 10. $2e$
