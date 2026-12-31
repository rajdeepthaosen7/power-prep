A differential equation connects an unknown function with its derivatives. Before solving one, GATE often asks you only to **name** it: its order, whether it is linear, whether it is an ordinary or a partial equation. This lesson does that, then solves the two easiest kinds: direct integration and separable equations.

## The idea: you know the change, find the thing

Hot tea stands on a table. You don't know a formula for its temperature. But you know how it **changes**: the hotter it is, the faster it cools. This sentence, "how fast it changes depends on how much there is", is a differential equation. Solving it means: from the rule of change, find the whole story from start to end.

Nearly all of electrical engineering speaks this way. A capacitor: $i = C\,\dfrac{dv}{dt}$. A coil: $v = L\,\dfrac{di}{dt}$. A machine shaft: torque = $J\,\dfrac{d\omega}{dt}$.

![The equation gives a small slope at every point; a solution follows the slopes from its starting point](fig:de-slope)

**Why are there constants in the answer?** The rule tells only the change. It doesn't tell where you began. Tea at 90° and tea at 60° obey the same rule. So a first-order equation needs one starting value. A second-order one tells the change of the change, so it needs two: where you are, and how fast you move.

## Words you must know

```definition
- **Ordinary differential equation (ODE):** one independent variable, so only ordinary derivatives like $\dfrac{dy}{dx}$.
- **Partial differential equation (PDE):** two or more independent variables, so partial derivatives like $\dfrac{\partial u}{\partial t}$.
- **Order:** the highest derivative that appears.
- **Degree:** the power of that highest derivative, once the equation is free of roots and fractions in the derivatives.
- **General solution:** has as many arbitrary constants as the order. A **particular solution** fixes them with given conditions.
- **Initial value problem (IVP):** all conditions given at one point, such as $y(0)$ and $y'(0)$.
```

```formula
- **Linear:** $y$ and its derivatives appear only to the first power, are never multiplied together, and sit inside no other function.
  General form: $a_n(x)y^{(n)} + \dots + a_1(x)y' + a_0(x)y = R(x)$. The coefficients $a_k(x)$ may be **any** functions of $x$.
- **Nonlinear** signs: $y^2$, $y\,y'$, $(y')^2$, $\sin y$, $e^{y'}$, $\sqrt{y}$.
- **Time-invariant** (constant coefficients): no coefficient depends on $t$. $t\,y'$ or $t^2y''$ makes it time-varying, but it can still be linear.
```

```example Worked example 1: order and degree
Find the order and degree of $\left(\dfrac{d^2y}{dx^2}\right)^3 + \left(\dfrac{dy}{dx}\right)^4 + y = 0$.
:::given the highest derivative is $y''$, raised to the power 3
:::find the order and the degree
:::idea Order: how often differentiated. Degree: the power on that highest one.
:::answer $\ans{\text{order } 2, \text{ degree } 3}$. The power 4 on $y'$ does not decide the degree.
:::remember **Order first, then its power.**
```

```example Worked example 2: linear or not?
Which of these are linear? (a) $t\,y' + y = \sin t$ (b) $y\,y' = 1$ (c) $y' + \sin y = 0$ (d) $y'' + 3y' + 2y = e^t$
:::given the tests in the box above
:::find which equations pass every test
:::idea The unknown must stand alone and simple.
:::step (a) $t$ multiplies $y'$, but $t$ is not the unknown: linear, time-varying.
(b) $y$ times $y'$: nonlinear. (c) $\sin y$: nonlinear. (d) constant coefficients: linear, time-invariant.
:::answer $\ans{(a) \text{ and } (d)}$
:::remember **No y·y′, no y², no sin y.** t may do what it wants.
```

## Direct integration and separable equations

```formula
- **Direct integration:** $\dfrac{dy}{dx} = f(x)$ gives $y = \displaystyle\int f(x)\,dx + C$.
- **Separable:** $\dfrac{dy}{dx} = f(x)\,g(y)$. Move all $y$ to one side: $\displaystyle\int \frac{dy}{g(y)} = \int f(x)\,dx + C$.
- **With a starting value** $y(x_0) = y_0$: $\;y(x) = y_0 + \displaystyle\int_{x_0}^{x} f(s)\,ds$ (for direct integration).
- **When the integral has no neat answer**, find the number with a numerical rule such as Simpson's rule:
  $\displaystyle\int_a^b f \approx \frac{h}{3}\big[f_0 + 4f_1 + f_2\big]$ with $h = \dfrac{b - a}{2}$.
```

### Why may we "separate" the letters?

$\dfrac{dy}{dx} = f(x)\,g(y)$ says: for a small step $dx$, $y$ grows by $dy = f(x)\,g(y)\,dx$. Divide by $g(y)$: $\dfrac{dy}{g(y)} = f(x)\,dx$. Now the left side knows only $y$, the right side only $x$. This holds for every small step, so the sums of all steps are equal too. And a sum of small steps is an integral. That is all.

```example Worked example 3: direct integration
Solve $\dfrac{dy}{dx} = e^{-2x}$.
:::given $y = \int e^{-2x}\,dx$
:::find the general solution
:::idea Only x on the right: integrate and be done.
:::step $\int e^{ax}\,dx = \dfrac{e^{ax}}{a}$ with $a = -2$.
:::answer $\ans{y = -\tfrac12 e^{-2x} + K}$
:::remember **Don't forget the constant.**
```

```example Worked example 4: separate the variables
Solve $\dfrac{dy}{dx} = xy$ with $y(0) = 2$.
:::given $\dfrac{dy}{y} = x\,dx$
:::find $y(x)$
:::idea All y to one side, all x to the other.
:::step $\ln|y| = \dfrac{x^2}{2} + C$, so $y = Ae^{x^2/2}$.
$y(0) = A = 2$.
:::answer $\ans{y = 2e^{x^2/2}}$
:::remember **dy/y = x dx.**
```

```example Worked example 5: a nonlinear separable equation
Solve $\dfrac{dy}{dx} = 1 + y^2$ with $y(0) = 0$.
:::given $\dfrac{dy}{1 + y^2} = dx$
:::find $y(x)$
:::idea The same, with another known integral.
:::step $\tan^{-1} y = x + C$; $y(0) = 0$ gives $C = 0$.
:::answer $\ans{y = \tan x}$
:::remember **∫dy/(1 + y²) = tan⁻¹y.**
```

```example Worked example 6: a chain of two equations
Given $\dot x_1 = x_2$ and $\dot x_2 = 1$ for $t \ge 0$, with $x_1(0) = 0$ and $x_2(0) = 0$, find $x_1(2)$.
:::given solve the second equation first, then feed it into the first
:::find $x_1(t)$
:::idea The second does not need the first, so begin there.
:::step $x_2 = t$ (it starts at 0 and grows at rate 1).
$\dot x_1 = t$, so $x_1 = \dfrac{t^2}{2}$.
:::answer $\ans{x_1(2) = 2}$
:::remember **Speed t → distance t²/2.**
```

```example Worked example 7: a number from an integral with no closed form
Find $y(1)$ if $\dfrac{dy}{dt} = e^{-t^2}$ and $y(0) = 0$.
:::given $y(1) = \displaystyle\int_0^1 e^{-t^2}\,dt$, which has no answer in simple functions
:::find the value by Simpson's rule with $h = 0.5$
:::idea No formula exists, so measure the area.
:::step $f(0) = 1$, $f(0.5) = e^{-0.25} = 0.7788$, $f(1) = e^{-1} = 0.3679$.
$\dfrac{0.5}{3}\big[1 + 4(0.7788) + 0.3679\big] = \dfrac{4.4831}{6}$
:::answer $\ans{y(1) \approx 0.747}$
:::remember **Simpson: h/3(1, 4, 1).**
```

```remember
- Count the constants: a first-order equation has one, a second-order equation two.
- "Linear" is about $y$, not about $x$ or $t$. $t^2y''$ and $8t\,y$ are linear terms.
- If $\dfrac{dy}{dx}$ equals a function of $x$ alone, just integrate.
```

```watchout
- Do not forget the $+C$; then use the given condition to find it.
- $\int e^{-3x}\,dx = -\tfrac13 e^{-3x}$, not $-3e^{-3x}$.
- An equation in one variable is never a PDE, whatever its order.
```

## Exercise 6A

1. Find the order and degree of $y''' + 2(y'')^2 + y = x$.
2. Is $x^2y'' + xy' + y = \ln x$ linear?
3. Is $y' = \sqrt{y}$ linear?
4. Solve $\dfrac{dy}{dx} = \cos 2x$.
5. Solve $\dfrac{dy}{dx} = 3x^2$ with $y(1) = 2$.
6. Solve $\dfrac{dy}{dx} = -2y$ with $y(0) = 5$.
7. Solve $\dfrac{dy}{dx} = \dfrac{x}{y}$ with $y(0) = 1$.
8. Solve $\dfrac{dy}{dx} = e^{x - y}$ with $y(0) = 0$.
9. If $\dot x_1 = 3x_2$, $\dot x_2 = 2$, $x_1(0) = 1$, $x_2(0) = 0$, find $x_1(1)$.
10. Is $\dfrac{\partial u}{\partial t} = \dfrac{\partial^2 u}{\partial x^2}$ an ODE or a PDE, and what is its order?

**Answers:** 1. order 3, degree 1 2. Yes 3. No 4. $y = \tfrac12\sin 2x + C$ 5. $y = x^3 + 1$ 6. $y = 5e^{-2x}$ 7. $y^2 = x^2 + 1$ 8. $y = x$ 9. 4 10. PDE, order 2
