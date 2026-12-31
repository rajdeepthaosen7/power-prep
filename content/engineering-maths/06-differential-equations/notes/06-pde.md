A partial differential equation has an unknown that depends on two or more variables, such as temperature $u(x, t)$ along a rod. GATE EE mostly asks you to **recognise** the famous ones. The rest of this lesson shows how separation of variables turns one PDE into two ODEs that you already know how to solve.

## The famous equations

```definition
- $u_x$ means $\dfrac{\partial u}{\partial x}$; $u_{xx}$ means $\dfrac{\partial^2 u}{\partial x^2}$; $\nabla^2u = u_{xx} + u_{yy}$ ($+\,u_{zz}$ in 3-D).
- **Heat (diffusion) equation:** $u_t = c^2\nabla^2u$. First derivative in time.
- **Wave equation:** $u_{tt} = c^2\nabla^2u$. Second derivative in time.
- **Laplace's equation:** $\nabla^2u = 0$. No time at all (a steady state).
- **Poisson's equation:** $\nabla^2u = f(x, y)$, Laplace with a source term.
```

### Where they come from

**Heat.** Take a short piece of a rod. Heat flows from hot to cold, the more the steeper the temperature falls. The piece gets warmer if more flows in on one side than flows out on the other, that is, if the **slope differs** at its two ends. A difference of slopes is a curvature, $u_{xx}$. So: speed of warming $u_t$ = constant × curvature $u_{xx}$. In a valley of the temperature curve (curved up) it gets warmer, on a hill colder. Everything becomes flat.

**Wave.** Take a short piece of a string. The tension pulls at both ends along the string. If the string is straight, the two pulls cancel. If it is curved, a force is left, proportional to the curvature. But force gives **acceleration**, $u_{tt}$, not speed. So $u_{tt} = c^2u_{xx}$. Because of the inertia the string shoots over the middle and comes back: it oscillates.

**Laplace.** Wait until the heat has come to rest: $u_t = 0$. Then $\nabla^2u = 0$. The potential $V$ in a space without charge obeys the same equation. With charge it is Poisson: $\nabla^2V = -\rho/\varepsilon$.

![Curvature decides: heat flows into the valley, a string is pulled back](fig:de-pde)

```formula
- **Type of** $A\,u_{xx} + B\,u_{xy} + C\,u_{yy} + (\text{lower terms}) = 0$, from $B^2 - 4AC$:
  - $B^2 - 4AC < 0$: **elliptic** (Laplace, Poisson)
  - $B^2 - 4AC = 0$: **parabolic** (heat)
  - $B^2 - 4AC > 0$: **hyperbolic** (wave)
- A function with $\nabla^2u = 0$ is called **harmonic**.
```

```example Worked example 1: name the equation
Name each: (a) $u_t = 4u_{xx}$ (b) $u_{tt} = 9u_{xx}$ (c) $u_{xx} + u_{yy} = 0$ (d) $u_{xx} + u_{yy} = xy$
:::given look at the time derivative and the right side
:::find the names
:::idea Count the time derivatives.
:::step (a) one $t$-derivative: heat. (b) two: wave. (c) no time, zero: Laplace. (d) no time, a source: Poisson.
:::answer $\ans{\text{heat, wave, Laplace, Poisson}}$
:::remember **One: heat. Two: wave. None: Laplace; with a source: Poisson.**
```

```example Worked example 2: classify by B² − 4AC
Classify (a) $u_{xx} + 4u_{xy} + 4u_{yy} = 0$ (b) $u_{xx} - u_{yy} = 0$ (c) $u_{xx} + u_{yy} = 0$.
:::given (a) $A = 1, B = 4, C = 4$ (b) $A = 1, B = 0, C = -1$ (c) $A = 1, B = 0, C = 1$
:::find $B^2 - 4AC$ for each
:::idea The same test as for conic sections.
:::step (a) $16 - 16 = 0$ (b) $0 + 4 = 4$ (c) $0 - 4 = -4$.
:::answer $\ans{\text{parabolic, hyperbolic, elliptic}}$
:::remember **B² − 4AC: < 0 elliptic, = 0 parabolic, > 0 hyperbolic.**
```

```example Worked example 3: is it harmonic?
Does $u = e^{x}\cos y$ satisfy Laplace's equation?
:::given $u_{xx} = e^{x}\cos y$ and $u_{yy} = -e^{x}\cos y$
:::find $u_{xx} + u_{yy}$
:::idea Harmonic: the bends in x and y cancel.
:::answer $\ans{0}$, so yes, $u$ is harmonic.
:::remember **u_xx + u_yy = 0.**
```

## Separation of variables

```formula
- Try $u(x, t) = X(x)\,T(t)$ and divide by $XT$. One side depends on $x$ only, the other on $t$ only, so both equal the same constant, written $-k^2$.
- **Heat** $u_t = c^2u_{xx}$: $\;X'' + k^2X = 0$ and $T' + c^2k^2T = 0$, so $u = (A\cos kx + B\sin kx)\,e^{-c^2k^2t}$.
- **Rod** $0 < x < L$ with both ends at 0: $k = \dfrac{n\pi}{L}$, and $u = \displaystyle\sum b_n \sin\frac{n\pi x}{L}\,e^{-c^2n^2\pi^2t/L^2}$.
- **String** $u_{tt} = c^2u_{xx}$ with both ends fixed: $u = \displaystyle\sum \sin\frac{n\pi x}{L}\left(a_n\cos\frac{n\pi ct}{L} + b_n\sin\frac{n\pi ct}{L}\right)$.
- **d'Alembert:** every solution of $u_{tt} = c^2u_{xx}$ has the form $f(x - ct) + g(x + ct)$.
```

### Why both sides must be a constant, and why it is negative

After dividing, the left side depends only on $t$ and the right side only on $x$. Change $t$ and hold $x$ fixed: the right side can't change. So the left side can't either. Both are the same constant.

If this constant were positive, $T$ would grow for ever: a rod that heats itself up. And $X$ could not be 0 at both ends. So it is negative, written $-k^2$. Then $X$ is a sine, and the ends at 0 allow only those sines that fit into the rod: half a wave, two halves, three. That is why $k = n\pi/L$: the same as the tones of a guitar string.

```example Worked example 4: heat in a rod
Solve $u_t = u_{xx}$ for $0 < x < \pi$ with $u(0, t) = u(\pi, t) = 0$ and $u(x, 0) = 3\sin x$. Find $u(\pi/2, 1)$.
:::given $L = \pi$, $c = 1$; the start is one sine term with $n = 1$
:::find $u(x, t)$
:::idea A sine keeps its form and only gets smaller.
:::step $u = 3\sin x\,e^{-t}$.
At $x = \pi/2$, $t = 1$: $3 \times 1 \times e^{-1}$.
:::answer $\ans{u(\pi/2, 1) = 3/e \approx 1.10}$
:::remember **e^(−c²(nπ/L)²t).** Short waves die first.
```

```example Worked example 5: a vibrating string
Solve $u_{tt} = 4u_{xx}$ for $0 < x < \pi$ with ends fixed, $u(x, 0) = \sin x$ and $u_t(x, 0) = 0$.
:::given $c = 2$, $L = \pi$; one term with $n = 1$; zero starting speed, so no sine-in-time part
:::find $u(x, t)$
:::idea A string swings in place.
:::answer $\ans{u = \sin x\cos 2t}$
:::remember **sin(nπx/L)·cos(cnπt/L).**
```

```remember
- Count the time derivatives: one is heat, two is wave, none is Laplace (or Poisson with a source).
- Heat solutions **decay** with $e^{-(\dots)t}$; wave solutions **oscillate** with $\cos$ and $\sin$ in time.
- Laplace: elliptic. Heat: parabolic. Wave: hyperbolic.
```

```watchout
- The wave equation has $u_{tt} - c^2\nabla^2u = 0$: a **minus** between the time part and the space part. With a plus it would be elliptic.
- In $B^2 - 4AC$, $B$ is the whole coefficient of $u_{xy}$ (not half of it).
- $\nabla^2u = 0$ in 2-D still counts as Laplace's equation, not Poisson's.
```

## Exercise 6F

1. Name $\dfrac{\partial u}{\partial t} = k\left(\dfrac{\partial^2 u}{\partial x^2} + \dfrac{\partial^2 u}{\partial y^2}\right)$.
2. Name $\dfrac{\partial^2 \phi}{\partial x^2} + \dfrac{\partial^2 \phi}{\partial y^2} + \dfrac{\partial^2 \phi}{\partial z^2} = -\dfrac{\rho}{\varepsilon}$.
3. Classify $u_{xx} + 2u_{xy} + u_{yy} = 0$.
4. Classify $u_{xx} + u_{xy} + u_{yy} = 0$.
5. Classify $u_{xx} - 4u_{yy} = 0$.
6. Is $u = x^2 - y^2$ harmonic?
7. Is $u = x^2 + y^2$ harmonic?
8. Solve $u_t = 2u_{xx}$, $0 < x < \pi$, ends at 0, $u(x, 0) = \sin 2x$.
9. Solve $u_{tt} = u_{xx}$, $0 < x < \pi$, ends fixed, $u(x, 0) = 2\sin 3x$, $u_t(x, 0) = 0$.
10. Is $u = \sin(x - 3t)$ a solution of $u_{tt} = 9u_{xx}$?

**Answers:** 1. heat equation (2-D) 2. Poisson's equation 3. parabolic 4. elliptic 5. hyperbolic 6. Yes 7. No ($\nabla^2u = 4$) 8. $u = e^{-8t}\sin 2x$ 9. $u = 2\sin 3x\cos 3t$ 10. Yes
