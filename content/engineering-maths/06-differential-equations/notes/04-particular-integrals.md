When the right side is not zero, the answer has two parts: the **complementary function** (the answer to the zero-right-side equation, from the last lesson) and one **particular integral** that produces the right side. This lesson shows how to guess that particular integral, and what an impulse on the right side does.

## Complete solution = CF + PI

```definition
- For $a\,y'' + b\,y' + c\,y = R(x)$: $\;y = y_c + y_p$.
- $y_c$, the **complementary function (CF)**, solves $ay'' + by' + cy = 0$ and holds both constants.
- $y_p$, a **particular integral (PI)**, is any one function that gives $R(x)$. It has no constants.
- Use the starting values only **after** adding $y_c$ and $y_p$.
```

### Why CF + PI

Push a child on a swing, always with the same rhythm. In the end the swing moves in **your** rhythm: that is the PI, the answer that is forced by the right side. But at the start there was some movement of its own from before: that is the CF. It dies away with friction.

In letters: let $y_p$ give $R$. Let $y$ be any other solution that also gives $R$. Then the difference $y - y_p$ gives $R - R = 0$, so it solves the equation with zero on the right: it is a CF. So **every** solution is $y_p$ plus some CF.

**Why do we guess the PI in the shape of $R$?** For the same reason as before: derivatives of $e^{ax}$ are $e^{ax}$, of polynomials are polynomials, of sine are sine and cosine. The shape stays, only the numbers in front must be found. For $e^{ax}$: put in $Ae^{ax}$ and get $A\,f(a)\,e^{ax} = e^{ax}$, so $A = \dfrac1{f(a)}$.

**And when $f(a) = 0$?** Then you push the swing in its own rhythm. Each push adds up and the swing goes higher and higher: **resonance**. The factor $x$ is this growth.

![Forced answer plus own movement](fig:de-cfpi)

| Right side $R(x)$ | Try for $y_p$ |
|---|---|
| a constant $k$ | a constant $A$; for $y'' + by' + cy = k$ with $c \ne 0$, $y_p = k/c$ |
| $e^{ax}$ | $Ae^{ax}$; short cut $y_p = \dfrac{e^{ax}}{f(a)}$ where $f(m)$ is the auxiliary polynomial |
| a polynomial of degree $n$ | a general polynomial of degree $n$ |
| $\sin\omega x$ or $\cos\omega x$ | $A\cos\omega x + B\sin\omega x$ |

```formula
- **If the trial already solves the CF** (for example $a$ is a root of $f(m) = 0$), multiply the trial by $x$; for a double root, by $x^2$.
- For $f(D)y = \sin\omega x$ with only even powers of $D$: $y_p = \dfrac{\sin\omega x}{f(-\omega^2)}$, if $f(-\omega^2) \ne 0$.
```

```example Worked example 1: a constant right side
Find the general solution of $y'' + 3y' + 2y = 4$.
:::given CF from $m^2 + 3m + 2 = 0$: $m = -1, -2$
:::find the PI and add it
:::idea Own behaviour plus what the input forces.
:::step Try $y_p = A$: then $2A = 4$, so $A = 2$.
:::answer $\ans{y = C_1e^{-x} + C_2e^{-2x} + 2}$
:::more **A pendulum pushed by steady wind:** it swings around a new resting place.

**Wrong turns**
- A = 4.
- PI multiplied by the constants.
- CF roots +1, +2.

**Meaning:** y → 2 whatever the start ✓: final value = input/(coefficient of y): dc gain ½.

**If the y term is missing:** y″ + 3y′ = 4: try Ax: 3A = 4: y_p = 4x/3 ✓: runs on.

**Operator way:** 4/(D² + 3D + 2) with D = 0: 2 ✓.

**CF = natural response, PI = forced response** ✓: transient and steady state of circuits.

**Laplace:** 4/(s(s + 1)(s + 2)): the part 2/s ✓ the same.

**Right side 4 + 6x:** add PI for 6x: 3x − 4.5 ✓: check: 3 · 3 + 2(3x − 4.5) = 6x ✓.

**Two free constants** remain: order 2.
:::remember **y = CF + PI.** Constant: divide by the y-coefficient.
```

```example Worked example 2: an exponential right side
Find a particular integral of $y'' - y = e^{2x}$.
:::given $f(m) = m^2 - 1$ and $a = 2$
:::find $y_p = \dfrac{e^{2x}}{f(2)}$
:::idea An exponential comes back as an exponential.
:::step $f(2) = 4 - 1 = 3$.
:::answer $\ans{y_p = \tfrac13 e^{2x}}$
:::more **Shout e^(2x) into the cave: e^(2x) comes back, only weaker by a third.**

**Wrong turns**
- f(2) = 4 + 1.
- e^(2x)/(−3).
- CF with cos: m² − 1 gives e^(±x).

**Check:** (4/3 − 1/3)e^(2x) ✓.

**The same as transfer functions:** H(s) = 1/(s² − 1), at s = 2: ⅓ ✓: e^(st) are the eigenfunctions of linear systems: one thought for the whole of signals.

**Other inputs at once:** 5e^(−3x): 5/8; constant 7: −7 ✓ (a = 0); cosh 2x: ⅓ cosh 2x.

**e^(2x) · x:** needs a shift: e^(2x)/((D + 2)² − 1) x = e^(2x)(x/3 − 4/9) ✓ next step.

**General solution:** C₁e^x + C₂e^(−x) + ⅓e^(2x).

**When f(a) = 0:** next example.
:::remember **e^(ax)/f(a).**
```

```example Worked example 3: when the short cut fails
Find a particular integral of $y'' - y = e^{x}$.
:::given $f(1) = 0$, because $e^{x}$ is already in the CF $C_1e^{x} + C_2e^{-x}$
:::find $y_p = Axe^{x}$
:::idea If the input has the system's own rhythm, it builds up.
:::step $y_p'' = A(2 + x)e^{x}$, so $y_p'' - y_p = 2Ae^{x} = e^{x}$ and $A = \tfrac12$.
:::answer $\ans{y_p = \tfrac12 x e^{x}}$
:::more **Pushing a swing exactly in its own rhythm:** it goes higher and higher.

**Wrong turns**
- 1/0 "no solution".
- Ax e^x put in without the product rule.
- ½e^x.

**Rule:** x e^(ax)/f′(a): f′ = 2m: 2: ½ ✓: one line; double root: x²e^(ax)/f″(a).

**Where does it come from?** Like the repeated root: input root + own root equal ✓.

**In Laplace:** 1/((s − 1)²(s + 1)): double pole ✓.

**Alternative PI:** ½x e^x + 5e^x is as good: the difference lies in the CF ✓: so different books give different PIs: options may look different and be right.

**For sine:** y″ + y = sin x: −½x cos x ✓: true resonance: grows without friction: soldiers break step on a bridge.

**Right side e^x + e^(2x):** ½x e^x + ⅓e^(2x) ✓.
:::remember **f(a) = 0 → put an x in front.**
```

```example Worked example 4: a sine right side
Find a particular integral of $y'' + 4y = \sin x$.
:::given $f(D) = D^2 + 4$, with only even powers; $\omega = 1$
:::find $\dfrac{\sin x}{f(-1)}$
:::idea For a sine put D² = −ω².
:::step $f(-1) = -1 + 4 = 3$.
:::answer $\ans{y_p = \tfrac13\sin x}$
:::more **Shake the box at 1; the box likes 2:** it follows, a little weaker or stronger, in step.

**Wrong turns**
- D² = +1: 1/5.
- D = −1.
- CF forgotten: C₁ cos 2x + C₂ sin 2x.

**Check:** −⅓ sin x + 4/3 sin x = sin x ✓.

**Static answer** would be ¼: now ⅓: nearer to resonance: larger ✓.

**With other frequencies**

| input | PI |
|---|---|
| sin 1.9x | 2.56 sin 1.9x |
| sin 2x | −(x/4) cos 2x |
| sin 3x | −⅕ sin 3x |

✓ after resonance the sign turns: opposite phase.

**With a D term:** y″ + 2y′ + 4y = sin x: 1/(3 + 2D): multiply by (3 − 2D): (3 sin x − 2 cos x)/13 ✓.

**Circuit view:** H(j1) = 1/(4 − 1) ✓: phasors do the same.

**cos x** likewise ⅓ cos x.
:::remember **sin ωx/f(−ω²).**
```

```example Worked example 5: a full initial value problem
Solve $y'' + 3y' + 2y = 2$ with $y(0) = 0$ and $y'(0) = 0$.
:::given $y = C_1e^{-x} + C_2e^{-2x} + 1$
:::find $C_1, C_2$
:::idea First CF and PI, then the starting values, never before.
:::step $y(0) = C_1 + C_2 + 1 = 0$. $y'(0) = -C_1 - 2C_2 = 0$.
So $C_1 = -2C_2$, then $-C_2 + 1 = 0$: $C_2 = 1$, $C_1 = -2$.
:::answer $\ans{y = 1 - 2e^{-x} + e^{-2x}}$
:::more **First collect all parts of the machine, then adjust the screws.**

**Wrong turns**
- Constants from the CF alone: C₁ = C₂ = 0: y = 1: wrong start ✓.
- C₁ = 2.
- PI = 2.

**Check:** 1 − 2 + 1 = 0 ✓; 2 − 2 = 0 ✓; end 1.

**Nice form:** (1 − e^(−x))² ✓: never negative, no overshoot.

**y(1)** = 0.3996.

**Laplace:** 2/(s(s + 1)(s + 2)) = 1/s − 2/(s + 1) + 1/(s + 2) ✓.

**Start:** y ≈ x²: second order starts flat.

**Two equal RC stages with a buffer** give nearly such a curve; τ = 1 and ½.

**Impulse response:** derivative/2: e^(−x) − e^(−2x) ✓ (for input δ).

**Initial values not zero:** y(0) = 1, y′(0) = 0: then nothing moves: y = 1: already at rest ✓ think before calculating.
:::remember **Constants last.**
```

## Variation of parameters
<!-- gate: skip -->

```formula
- For $y'' + p\,y' + q\,y = R(x)$ with CF $C_1y_1 + C_2y_2$, find the **Wronskian** $W = y_1y_2' - y_2y_1'$.
- $y_p = -y_1\displaystyle\int \frac{y_2R}{W}\,dx + y_2\int \frac{y_1R}{W}\,dx$.
- Use it when $R$ is not in the trial table, such as $\sec x$, $\tan x$ or $\dfrac{e^{x}}{x}$.
```

```example Worked example 6: a right side not in the table
Find a particular integral of $y'' + y = \sec x$.
:::given $y_1 = \cos x$, $y_2 = \sin x$, $W = \cos^2 x + \sin^2 x = 1$
:::find both integrals
:::idea If the table fails, let the constants vary.
:::step $\int \sin x\sec x\,dx = \int \tan x\,dx = -\ln|\cos x|$.
$\int \cos x\sec x\,dx = x$.
:::answer $\ans{y_p = \cos x\,\ln|\cos x| + x\sin x}$
:::more **The constants learn to walk:** where the table is silent, let C₁ and C₂ change with x.

**Wrong turns**
- Table: A sec x: no.
- Signs: y_p = −y₁∫y₂r/W + y₂∫y₁r/W ✓ minus at the first.
- r taken before dividing by the leading coefficient.

**Check at small x:** y_p ≈ −x²/2 + x² = x²/2: y″ = 1 = sec 0 ✓.

**Which right sides need this method?** sec x, tan x, ln x, 1/x, e^x/x: everything that is not exponential, sine or polynomial ✓.

**For e^(2x)/x with double root 2:** y_p = x e^(2x) ln x (after dropping a CF part) ✓ a frequent question.

**W never zero** as long as y₁ and y₂ are independent: Abel: W = C e^(−∫P dx) ✓: "W(0) = 3, P = 2: W(1) = 3e^(−2)": one-mark question.

**General:** the convolution with sin x gives the same: ∫ sin(x − t) sec t dt ✓.
:::remember **W = y₁y₂′ − y₂y₁′.**
```

## An impulse on the right side

```formula
- For $y'' + b\,y' + c\,y = \delta(t)$ (coefficient of $y''$ equal to 1): across $t = 0$, $y$ does **not** jump, but $y'$ jumps by exactly 1.
  So $y(0^+) = y(0^-)$ and $y'(0^+) = y'(0^-) + 1$.
- If the coefficient of $y''$ is $a$, the jump in $y'$ is $\dfrac1a$. For $k\,\delta(t)$ it is $\dfrac{k}{a}$.
- A step input $u(t)$ makes no jump in $y$ or $y'$; only $y''$ jumps.
```

### Why $y'$ jumps and $y$ does not

Think of a ball ($y$ is its place, $y'$ its speed). An impulse is a hit with a hammer: very strong, very short. The ball is still at the same place just after the hit, but its **speed** has changed at once.

In letters: integrate the equation over a tiny time around 0. The impulse gives 1. $\int y''dt$ is the jump of $y'$. The terms with $y'$ and $y$ give nothing, because they are finite and the time is tiny. So the jump of $y'$ is 1. In a circuit: an impulse of voltage changes the current in a coil at once.

```example Worked example 7: the jump made by an impulse
$y'' + 3y' + 2y = \delta(t)$ with $y(0^-) = 1$ and $y'(0^-) = 0$. Find $y(0^+)$ and $y'(0^+)$.
:::given integrate both sides from $0^-$ to $0^+$: only $y''$ and $\delta$ give anything
:::find the jumps
:::idea A hammer blow changes the speed at once, but not the place.
:::step $y'(0^+) - y'(0^-) = 1$. $y$ itself is continuous.
:::answer $\ans{y(0^+) = 1, \; y'(0^+) = 1}$
:::more **A billiard ball is hit:** it is still at its place, but already runs.

**Wrong turns**
- y jumps to 2.
- y′(0⁺) = 0.
- Terms 3y′ and 2y also counted: their integrals over zero time vanish ✓.

**After that** free motion: y = 3e^(−t) − 2e^(−2t): y(0) = 1, y′ = −3 + 4 = 1 ✓.

**With 5δ:** jump 5; with 2y″: jump 1/2 ✓: divide by the leading coefficient.

**With δ′ on the right:** y itself jumps by 1 and y′ by −3 ✓: a zero in the transfer function.

**Order one:** y′ + y = δ: y jumps by 1.

**Circuits:** impulse voltage on a coil: current jumps by 1/L; impulse current into C: voltage jumps by 1/C ✓.

**Laplace** with 0⁻ values does all this by itself ✓: hence L⁻ is used.

**Physics:** m Δv = impulse.
:::remember **y′ jumps by 1, y does not.**
```

```remember
- PI for a constant right side $k$: just $k/c$ (the number in front of $y$).
- First check whether the right side already appears in the CF; if it does, multiply your trial by $x$.
- The constants $C_1, C_2$ live only in the CF. Fix them last, with the full $y$.
```

```watchout
- Do not apply $y(0)$ and $y'(0)$ to the CF alone; add the PI first.
- $\dfrac{e^{ax}}{f(a)}$ needs $f(a) \ne 0$.
- After an impulse, $y'(0^+)$ is not $y'(0^-)$; after a step it is.
```

## Exercise 6D

1. Find the PI of $y'' + y' + y = 3$.
2. Find the PI of $y'' + 2y' + y = e^{x}$.
3. Find the PI of $y'' - 3y' + 2y = e^{2x}$.
4. Find the PI of $y'' + 9y = \cos 2x$.
5. Find the PI of $y'' + y = x^2$.
6. Solve $y'' - y = 1$ with $y(0) = 0$, $y'(0) = 0$.
7. Solve $y'' + 4y = 8$ with $y(0) = 0$, $y'(0) = 0$.
8. Find the PI of $y'' + y = \tan x$ by variation of parameters.
9. $y'' + 4y' + 4y = \delta(t)$, $y(0^-) = 0$, $y'(0^-) = -1$. Find $y'(0^+)$.
10. $2y'' + y = 6\,\delta(t)$, $y'(0^-) = 0$. Find $y'(0^+)$.

**Answers:** 1. 3 2. $\tfrac14 e^{x}$ 3. $xe^{2x}$ 4. $\tfrac15\cos 2x$ 5. $x^2 - 2$ 6. $\cosh x - 1$ 7. $2 - 2\cos 2x$ 8. $-\cos x\,\ln|\sec x + \tan x|$ 9. 0 10. 3
