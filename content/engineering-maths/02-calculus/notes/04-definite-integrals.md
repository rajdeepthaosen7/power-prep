A definite integral $\int_a^b f(x)\,dx$ is the signed area under the curve from $a$ to $b$. GATE rarely asks for long integration. It asks for **short cuts**: odd functions, symmetry, integration by parts, and areas.

## What an integral does

You know the speed of a car at every moment and want the distance. If the speed were constant: speed × time. It is not constant, so cut the time into thin pieces. In each piece the speed hardly changes. Multiply and add all. **An integral is a sum of thin strips.**

![Thin strips; one more strip adds f(x) dx to the area](fig:cal-strips)

And why do we find it with an anti-derivative? Let $F(x)$ be the area up to $x$. One more strip adds $f(x)\,dx$. So $F$ grows at the rate $f(x)$, that is $F' = f$. **To find the area, look for the function whose slope is $f$.** This is the fundamental theorem of calculus: $\int_a^bf\,dx = F(b) - F(a)$.

## Standard integrals and integration by parts

```formula
- $\int x^n dx = \dfrac{x^{n+1}}{n+1}$ $(n \ne -1)$, $\;\int \dfrac1x dx = \ln|x|$, $\;\int e^{ax} dx = \dfrac{e^{ax}}{a}$.
- $\int \sin ax\, dx = -\dfrac{\cos ax}{a}$, $\;\int \cos ax\, dx = \dfrac{\sin ax}{a}$, $\;\int \dfrac{dx}{1 + x^2} = \tan^{-1}x$.
- **By parts:** $\int u\,v\,dx = u\int v\,dx - \int\left(u'\int v\,dx\right)dx$. Choose $u$ in the order **LIATE**: Log, Inverse trig, Algebraic, Trig, Exponential.
- Product to sum: $\sin A\cos B = \tfrac12[\sin(A + B) + \sin(A - B)]$, $\;\sin A\sin B = \tfrac12[\cos(A - B) - \cos(A + B)]$.
```

**Where "by parts" comes from.** It is the product rule read backwards. $(uw)' = u'w + uw'$. Integrate both sides and move one term over: $\int uw'\,dx = uw - \int u'w\,dx$. The hope is that $u'$ is simpler than $u$. That is the reason for LIATE: a logarithm or a power becomes simpler when differentiated, an exponential does not care.

```example Worked example 1: integration by parts
Find $\displaystyle\int_0^1 x e^{2x}\,dx$.
:::given $u = x$ (algebraic), $v = e^{2x}$ (exponential)
:::find the value
:::idea One part becomes simpler when differentiated: x. The other is easy to integrate.
:::step By parts.
$\left[x\dfrac{e^{2x}}{2}\right]_0^1 - \displaystyle\int_0^1 \dfrac{e^{2x}}{2}dx$
:::step First part: $\dfrac{e^2}{2}$. Second part: $\left[\dfrac{e^{2x}}{4}\right]_0^1 = \dfrac{e^2 - 1}{4}$.
$\dfrac{e^2}{2} - \dfrac{e^2 - 1}{4}$
:::answer $\ans{\dfrac{e^2 + 1}{4} \approx 2.10}$
:::remember **∫uv = u∫v − ∫(u′∫v).**
```

## Properties that save time

```formula
- **Odd function** ($f(-x) = -f(x)$): $\int_{-a}^{a} f(x)\,dx = 0$. **Even function**: $\int_{-a}^{a} f\,dx = 2\int_0^a f\,dx$.
- Odd $\times$ even = odd; odd $\times$ odd = even. $\sin$ is odd, $\cos$ is even.
- $\int_a^b f(x)\,dx = \int_a^b f(a + b - x)\,dx$ (the "$a + b - x$" trick).
- **Orthogonality** (integers $m \ne n$, both positive): $\int_0^{2\pi} \sin mx\sin nx\,dx = 0$, $\int_0^{2\pi} \cos mx\cos nx\,dx = 0$, and $\int_0^{2\pi} \sin mx\cos nx\,dx = 0$ for all integers. For $m = n \ne 0$: $\int_0^{2\pi} \sin^2 mx\,dx = \pi$.
- $\displaystyle\int_0^{\infty} \dfrac{\sin ax}{x}dx = \dfrac{\pi}{2}$ $(a > 0)$, so $\displaystyle\int_{-\infty}^{\infty} \dfrac{\sin ax}{x}dx = \pi$.
- $\displaystyle\int_0^{\infty} \dfrac{dx}{1 + x^2} = \dfrac{\pi}{2}$, $\;\displaystyle\int_0^{\infty} e^{-ax}dx = \dfrac1a$.
- **Wallis:** $\int_0^{\pi/2} \sin^2 x\,dx = \int_0^{\pi/2}\cos^2 x\,dx = \dfrac\pi4$.
```

### Why these short cuts are true

![Odd: the two halves cancel. Even: the two halves are equal](fig:cal-odd)

- **Odd and even.** For an odd function every strip on the right has a partner on the left with the opposite sign. They cancel. For an even function the partner is equal, so count one side twice.
- **$a + b - x$.** Read the curve from right to left instead of left to right. The area does not change.
- **Orthogonality.** $\sin mx\sin nx = \frac12[\cos(m - n)x - \cos(m + n)x]$. Each of these is a cosine that makes a **whole** number of turns from 0 to $2\pi$, so its hills and valleys cancel. Only when $m = n$ the first one becomes $\cos0 = 1$, and $\frac12\times2\pi = \pi$ is left. This is what makes Fourier series possible.
- **$\int_0^{2\pi}\sin^2 = \pi$.** $\sin^2 + \cos^2 = 1$, and both have the same shape, so each has the average $\frac12$. Half of $2\pi$ is $\pi$. (The same $\frac12$ gives the rms value $\frac{1}{\sqrt2}$.)

```example Worked example 2: an odd integrand
Find $\displaystyle\int_{-\pi}^{\pi} x^2\sin x\,dx$.
:::given $x^2$ is even, $\sin x$ is odd
:::find the value
:::idea Left and right cancel.
:::step Even $\times$ odd is odd, and the limits are symmetric.
the area left of 0 cancels the area right of 0
:::answer $\ans{0}$, without integrating.
:::remember **Odd function, symmetric limits: 0.**
```

```example Worked example 3: the a + b − x trick
Find $I = \displaystyle\int_0^{\pi/2} \dfrac{\sin x}{\sin x + \cos x}dx$.
:::given $a + b - x = \tfrac\pi2 - x$ turns $\sin$ into $\cos$
:::find $\find{I}$
:::idea Read it from the other end and add both; everything becomes 1.
:::step Replace $x$ by $\tfrac\pi2 - x$.
$I = \displaystyle\int_0^{\pi/2} \dfrac{\cos x}{\cos x + \sin x}dx$
:::step Add the two forms of $I$.
$2I = \displaystyle\int_0^{\pi/2} 1\,dx = \dfrac\pi2$
:::answer $\ans{I = \dfrac\pi4}$
:::remember **x → a + b − x. Result (b − a)/2.**
```

```example Worked example: an impossible-looking power (GATE 2026)
Find $I = \displaystyle\int_0^{\infty}\dfrac{x^{2026}}{(1 + x^{2026})(1 + x^2)}dx$.
:::given limits 0 and $\infty$, a huge power
:::find $\find{I}$
:::idea A power of 2026 cannot matter in any normal way. So look for a trick that makes it cancel. From 0 to $\infty$ the mirror is $x \to \frac1x$.
:::step Put $x = 1/u$, so $dx = -du/u^2$. The factor $\frac{dx}{1 + x^2}$ becomes $\frac{du}{1 + u^2}$, with the limits turned.
$I = \displaystyle\int_0^\infty\dfrac{1}{(1 + u^{2026})(1 + u^2)}du$
:::step Add the two forms. The tops add up to $1 + x^{2026}$, which cancels.
$2I = \displaystyle\int_0^\infty\dfrac{dx}{1 + x^2} = \dfrac\pi2$
:::answer $\ans{I = \dfrac\pi4}$. GATE asked for $I/\pi = 0.25$.
:::remember **Limits a to b: try $a + b - x$. Limits 0 to ∞: try $1/x$.**
```

```example Worked example 4: an average with product-to-sum
Find $\dfrac{1}{2\pi}\displaystyle\int_0^{2\pi} \sin(t - \tau)\cos\tau\,d\tau$ for a fixed $t$.
:::given $\given{\sin A\cos B = \tfrac12[\sin(A + B) + \sin(A - B)]}$ with $A = t - \tau$, $B = \tau$
:::find the value
:::idea Make a sum of the product; over a full turn only the constant stays.
:::step Rewrite the integrand.
$\tfrac12[\sin t + \sin(t - 2\tau)]$
:::step Over a full period of $\tau$, $\sin(t - 2\tau)$ averages to 0; $\sin t$ is a constant.
$\dfrac{1}{2\pi} \cdot \tfrac12 \cdot 2\pi\sin t$
:::answer $\ans{\tfrac12\sin t}$
:::remember **Average of any sine over a full period: 0.**
```

```example Worked example 5: the integral of the fractional part
$[x]$ is the largest integer $\le x$. Find $\displaystyle\int_{0}^{2} (x - [x])\,dx$.
:::given $x - [x]$ is a sawtooth: it rises from 0 to 1 on each unit interval, then drops
:::find the area
:::idea A row of equal triangles.
:::step Each unit interval is a triangle of base 1 and height 1.
area $\tfrac12$ each
:::step Two such intervals.
$2 \times \tfrac12$
:::answer $\ans{1}$. Any interval of length 1 gives $\tfrac12$, wherever it starts.
:::remember **½ for each unit.**
```

```example Worked example 6: distance and displacement
A particle moves with velocity $v = \cos t$ m/s from $t = 0$. Find the displacement and the distance covered by $t = \pi$.
:::given displacement $= \int v\,dt$, distance $= \int |v|\,dt$
:::find both
:::idea Displacement: where you are. Distance: how far you walked.
:::step Displacement.
$\int_0^{\pi}\cos t\,dt = [\sin t]_0^\pi = 0$
:::step Distance: $v > 0$ up to $\tfrac\pi2$, then $v < 0$. Split.
$\int_0^{\pi/2}\cos t\,dt + \int_{\pi/2}^{\pi}(-\cos t)\,dt = 1 + 1$
:::answer $\ans{\text{displacement } 0 \text{ m, distance } 2 \text{ m}}$. The particle went 1 m out and came back.
:::remember **Distance = ∫|v|. Split where v = 0.**
```

## Area

```formula
- Area between $y = f(x)$ (upper) and $y = g(x)$ (lower) from $a$ to $b$: $\int_a^b [f(x) - g(x)]\,dx$. Find $a$, $b$ where the curves meet.
- Area in polar form $r = r(\theta)$: $A = \dfrac12\displaystyle\int r^2\,d\theta$.
- Circle of radius $a$: $\pi a^2$. Ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$: $\pi ab$. The square $|x| + |y| = 1$ (a diamond): area 2.
- Cardioid $r = a(1 + \cos\theta)$: area $\dfrac{3\pi a^2}{2}$.
- The line integral $\oint(-y\,dx + x\,dy)$ around a closed curve equals **twice the area** inside it (Green's theorem, Chapter 4).
```

**Why $\frac12r^2d\theta$?** In polar form we cut the area like a pizza, not in strips. A thin slice is nearly a triangle with height $r$ and base $r\,d\theta$. Its area is $\frac12\times r\times r\,d\theta$.

```example Worked example 7: area between two curves
Find the area between $y = x$ and $y = x^2$.
:::given the curves meet where $x = x^2$
:::find the area
:::idea Upper minus lower, between the meeting points.
:::step Meeting points.
$x = 0, \; x = 1$
:::step Between them $x > x^2$ (try $x = 0.5$: $0.5 > 0.25$).
$\int_0^1 (x - x^2)\,dx = \tfrac12 - \tfrac13$
:::answer $\ans{\tfrac16}$
:::remember **∫(upper − lower)dx.**
```

```example Worked example 8: area of a cardioid
Find the area inside $r = 1 + \cos\theta$.
:::given $\given{A = \tfrac12\int_0^{2\pi} r^2\,d\theta}$
:::find $\find{A}$
:::idea Thin slices like a pizza from the centre.
:::step Expand $r^2$.
$1 + 2\cos\theta + \cos^2\theta$
:::step Over $0$ to $2\pi$: $\int 1 = 2\pi$, $\int\cos\theta = 0$, $\int\cos^2\theta = \pi$.
$2\pi + 0 + \pi = 3\pi$
:::answer $\ans{A = \tfrac12 \times 3\pi = \tfrac{3\pi}{2} \approx 4.71}$
:::remember **½∫r²dθ.**
```

```remember
- Symmetric limits: check odd/even first. Odd integrand gives 0.
- Distance uses $|v|$; split where $v$ changes sign.
- Polar area $\tfrac12\int r^2 d\theta$.
```

```watchout
- Orthogonality of $\sin mx\sin nx$ needs **integers** and a **full period**; it fails for $n = -m$ (then the product is $-\sin^2 mx$).
- For area, do not let positive and negative parts cancel: split at the crossing points.
```

## Exercise 2D

1. Find $\displaystyle\int_0^{1} xe^{x}\,dx$.
2. Find $\displaystyle\int_{-1}^{1} x^3\cos x\,dx$.
3. Find $\displaystyle\int_0^{\pi} \sin^2 x\,dx$.
4. Find $\displaystyle\int_0^{2\pi} \sin 2x\sin 3x\,dx$.
5. Find $\displaystyle\int_{-\infty}^{\infty} \dfrac{\sin 4x}{x}dx$.
6. Find $\displaystyle\int_{0.5}^{1.5} (x - [x])\,dx$.
7. Find the area between $y = x^2$ and $y = 4$.
8. Find the area inside $r = 2(1 + \cos\theta)$.
9. Velocity $v = \sin t$ m/s. Find the distance covered from $t = 0$ to $t = 2\pi$.
10. Find $\displaystyle\int_0^{\pi/2} \dfrac{\cos x}{\sin x + \cos x}dx$.

**Answers:** 1. 1 2. 0 3. $\tfrac\pi2$ 4. 0 5. $\pi$ 6. $\tfrac12$ 7. $\tfrac{32}{3}$ 8. $6\pi$ 9. 4 m 10. $\tfrac\pi4$
