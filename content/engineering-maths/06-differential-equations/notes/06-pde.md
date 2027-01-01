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
:::more **Three characters:** the heat forgets, the wave remembers, the soap film is at rest.

**Wrong turns**
- (a) wave because 4 = c².
- (d) Laplace.
- u_t and u_tt misread.

**What do they do?**

| equation | behaviour | example |
|---|---|---|
| heat | smooths out | iron bar, skin effect, diffusion |
| wave | runs with speed c | line, string, light |
| Laplace | mean value of neighbours | field between plates |
| Poisson | with charge inside | pn junction |

✓.

**Speeds:** (b) c = 3; (a) diffusion constant 4: unit m²/s.

**Conditions needed:** heat: one start + borders; wave: two starts (place, speed) + borders; Laplace: only borders ✓ MCQ.

**Transmission line:** with R and G: telegraph equation: both u_tt and u_t: mixture.

**Schrödinger** has one t-derivative but an i: waves.
:::remember **One: heat. Two: wave. None: Laplace; with a source: Poisson.**
```

```example Worked example 2: classify by B² − 4AC
Classify (a) $u_{xx} + 4u_{xy} + 4u_{yy} = 0$ (b) $u_{xx} - u_{yy} = 0$ (c) $u_{xx} + u_{yy} = 0$.
:::given (a) $A = 1, B = 4, C = 4$ (b) $A = 1, B = 0, C = -1$ (c) $A = 1, B = 0, C = 1$
:::find $B^2 - 4AC$ for each
:::idea The same test as for conic sections.
:::step (a) $16 - 16 = 0$ (b) $0 + 4 = 4$ (c) $0 - 4 = -4$.
:::answer $\ans{\text{parabolic, hyperbolic, elliptic}}$
:::more **Parabola, hyperbola, ellipse:** old friends from school.

**Wrong turns**
- B = 2 in (a): the coefficient of u_xy is 4: whole B ✓; books that write 2B use B² − AC.
- (b) −4.
- Only second derivatives count; u_x, u_y do not matter ✓.

**Link with example 1:** heat (A = c, others 0): 0: parabolic; wave: hyperbolic; Laplace: elliptic ✓.

**Coefficients with x, y:** type changes from place to place: x u_xx + u_yy = 0: −4x: elliptic for x > 0, hyperbolic for x < 0 ✓ the usual harder version (Tricomi; flow around a wing at the speed of sound).

**(a) solved:** (D_x + 2D_y)² u = 0: u = f(y − 2x) + x g(y − 2x).

**(b)** f(x + y) + g(x − y) ✓: d'Alembert.

**Memory:** alphabet: elliptic, parabolic, hyperbolic: −, 0, +.
:::remember **B² − 4AC: < 0 elliptic, = 0 parabolic, > 0 hyperbolic.**
```

```example Worked example 3: is it harmonic?
Does $u = e^{x}\cos y$ satisfy Laplace's equation?
:::given $u_{xx} = e^{x}\cos y$ and $u_{yy} = -e^{x}\cos y$
:::find $u_{xx} + u_{yy}$
:::idea Harmonic: the bends in x and y cancel.
:::answer $\ans{0}$, so yes, $u$ is harmonic.
:::more **A stretched rubber sheet:** where it bends up in one direction, it bends down in the other.

**Wrong turns**
- u_yy = +e^x cos y: minus twice? cos → −sin → −cos: once ✓.
- u_x u_y computed.

**Why did we know it?** e^z = e^x cos y + i e^x sin y: real and imaginary parts of an analytic function are always harmonic ✓: complex variables.

**Conjugate:** v = e^x sin y ✓.

**Others:** x² − y² ✓; xy ✓; x² + y²: 4: no; ln(x² + y²) ✓ except at 0; x³ − 3xy² ✓.

**Find k:** u = e^(kx) cos 3y harmonic: k² = 9: k = ±3 ✓ typical NAT.

**No hills or valleys inside:** highest and lowest values stand on the border ✓: maximum principle: hence no charge can be held still by static fields (Earnshaw).

**Mean value:** in the centre of a circle stands the average of the rim.
:::remember **u_xx + u_yy = 0.**
```

## Separation of variables
<!-- gate: skip -->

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
:::more **A hot middle, cold ends:** the bump sinks but keeps its shape.

**Wrong turns**
- 3e^(−π²): L = π makes nπ/L = 1 ✓; with L = 1: e^(−π²t).
- Factor 3 forgotten.
- sin(π/2) = 0.

**Check:** u_t = −u; u_xx = −u ✓.

**With start 3 sin x + 2 sin 4x:** 3 sin x e^(−t) + 2 sin 4x e^(−16t) ✓: the fine wrinkle is gone 16 times faster.

**Any start:** Fourier sine series, each term with its own decay ✓.

**Time constant** in real life: L²/(π²c²): a rod twice as long cools four times more slowly ✓.

**Half value:** t = ln 2 = 0.69.

**End t → ∞:** 0; with ends at 10° and 30°: a straight line between ✓: steady part first, then the rest as here.

**Method name:** separation of variables: X(x)T(t).
:::remember **e^(−c²(nπ/L)²t).** Short waves die first.
```

```example Worked example 5: a vibrating string
Solve $u_{tt} = 4u_{xx}$ for $0 < x < \pi$ with ends fixed, $u(x, 0) = \sin x$ and $u_t(x, 0) = 0$.
:::given $c = 2$, $L = \pi$; one term with $n = 1$; zero starting speed, so no sine-in-time part
:::find $u(x, t)$
:::idea A string swings in place.
:::answer $\ans{u = \sin x\cos 2t}$
:::more **A guitar string plucked in a sine shape and let go.**

**Wrong turns**
- cos 4t: c² = 4: c = 2 ✓.
- e^(−4t): heat.
- sin 2t: that belongs to a string that is struck (start speed).

**Check:** u_tt = −4u; 4u_xx = −4u ✓.

**As two running waves:** ½[sin(x + 2t) + sin(x − 2t)] ✓: d'Alembert: standing wave = two that meet.

**Period:** π; at t = π/4 the string is flat but fastest.

**With u(x, 0) = 0, u_t = sin x:** ½ sin x sin 2t ✓: divide by nc.

**Overtones:** sin 3x: cos 6t: three times the pitch: all are whole multiples: therefore a string sounds musical and a drum does not ✓.

**Pitch:** f = c/2L, c = √(tension/mass per metre): tighten: higher.

**u(π/2, π/2)** = cos π = −1 ✓ typical number asked.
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
