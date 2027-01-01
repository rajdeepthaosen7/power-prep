## The whole chapter on one page

### Formulas

```formula
- $\lim_{x\to0}\dfrac{\sin x}{x} = 1$, $\lim_{x\to0}\dfrac{1 - \cos x}{x^2} = \tfrac12$, $\lim_{x\to0}\dfrac{e^x - 1}{x} = 1$, $\lim(1 + x)^{1/x} = e$. L'Hospital for $\tfrac00$, $\tfrac\infty\infty$.
- Continuous: LHL $=$ RHL $= f(a)$. Differentiable: LHD $=$ RHD. Piecewise joint: match values, then slopes.
- Chain rule: $\dfrac{d}{dx}f(g(x)) = f'(g(x))\,g'(x)$.
- MVT: $f'(c) = \dfrac{f(b) - f(a)}{b - a}$; quadratic: $c$ = midpoint. Rolle: $f(a) = f(b) \Rightarrow f'(c) = 0$.
- Max/min: $f' = 0$; $f'' < 0$ max, $f'' > 0$ min. Closed interval: also check both ends.
- $\dfrac{d}{dx}\displaystyle\int_a^x g(t)\,dt = g(x)$.
- By parts (LIATE): $\int uv = u\int v - \int u'\left(\int v\right)$.
- Odd integrand on $[-a, a]$: 0. $\int_a^b f(x)dx = \int_a^b f(a + b - x)dx$.
- $\int_{-\infty}^{\infty}\dfrac{\sin ax}{x}dx = \pi$, $\int_0^\infty\dfrac{dx}{1 + x^2} = \dfrac\pi2$.
- Polar area $\tfrac12\int r^2 d\theta$; cardioid $r = a(1 + \cos\theta)$: $\tfrac32\pi a^2$; $\oint(-y\,dx + x\,dy) = 2 \times$ area.
- Two variables: $rt - s^2 > 0$ (min if $r > 0$, max if $r < 0$), $< 0$ saddle. Euler: $xf_x + yf_y = nf$.
- Polar: $dx\,dy = r\,dr\,d\theta$. Change of variables: $dx\,dy = |J|\,du\,dv$.
- $\sum r^n = \dfrac1{1 - r}$, $\sum nr^n = \dfrac{r}{(1 - r)^2}$ ($|r| < 1$). Maclaurin coefficient of $x^n$: $\dfrac{f^{(n)}(0)}{n!}$.
- Cubic $ax^3 + bx^2 + cx + d$: sum of roots $-\tfrac ba$, product $-\tfrac da$. Orthogonal circles: $d^2 = r_1^2 + r_2^2$.
```

### Facts that GATE asks again and again

```remember
- $|x|$: continuous, not differentiable at 0. $x|x|$: differentiable, $f' = 2|x|$ not differentiable at 0. $(\max(0, x))^2$: differentiable with continuous derivative.
- The answer to "maximum on $[a, b]$" is very often at an end point.
- $f'' > 0$ everywhere: at most one local minimum, no local maximum (and maybe no minimum, like $e^x$).
- A cubic: at most two turning points, at most three real roots, at least one real root.
- $\int(x - [x])dx$ over any length-1 interval $= \tfrac12$.
- Distance $= \int|v|\,dt$, displacement $= \int v\,dt$.
- $f(x + y)$ type functions are minimized on a whole line.
- Even functions have only even powers in their Maclaurin series.
- Real coefficients: complex roots in conjugate pairs. Complex coefficients: no such rule.
```

### Traps

```watchout
- A critical point outside the interval does not count.
- "Maximum value" means $f(c)$, not $c$.
- Do not cancel positive and negative areas when the question asks for area or distance.
- Outer limits of a double integral must be numbers.
- In polar form, remember the extra $r$.
```

### How marks are spread
<!-- gate: skip -->

Calculus carries about 2 to 3 marks in a GATE EE paper. Maxima and minima comes almost every year; definite integrals and continuity or differentiability come most years; double integrals, series and roots of polynomials come now and then.
