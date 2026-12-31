## Why convert from one set to another?

In lesson 1 we met four ways to describe the same black box: Z, Y, h and ABCD. They are like the same distance written in metres, feet or kilometres. The box does not change; only the way of writing it changes.

We need to move between them for three reasons:

1. A question gives one set and asks for another ("the Z parameters are …, find $h_{21}$").
2. Each way of **joining** boxes is easy in one set only. Boxes in a chain need ABCD; boxes side by side need Y; and so on.
3. One set may be easy to **measure** for a given circuit and another easy to **use**.

All conversions come from one idea: **take the two equations of the set you have, and rearrange them so that the causes of the set you want are on the right.** Nothing more. Let us do the three most useful ones in full.

## Z from Y: the matrix inverse

Write both sets in matrix form, with $\mathbf V$ the column of the two voltages and $\mathbf I$ the column of the two currents:
$$\mathbf V = Z\,\mathbf I \qquad\text{and}\qquad \mathbf I = Y\,\mathbf V$$
Put the second into the first: $\mathbf V = Z\,Y\,\mathbf V$. This holds for **every** pair of voltages, so $ZY$ must be the identity matrix (the matrix that changes nothing). So $Z$ and $Y$ undo each other: each is the **inverse** of the other.

How do we invert a 2 × 2 matrix? Do it by plain elimination, so we see where the rule comes from. Start from the Y equations:
$$I_1 = Y_{11}V_1 + Y_{12}V_2 \qquad (1)$$
$$I_2 = Y_{21}V_1 + Y_{22}V_2 \qquad (2)$$
To find $V_1$, remove $V_2$: multiply (1) by $Y_{22}$ and (2) by $Y_{12}$, then subtract:
$$Y_{22}I_1 - Y_{12}I_2 = (Y_{11}Y_{22} - Y_{12}Y_{21})\,V_1$$
The bracket is the **determinant** of Y; call it $\Delta_Y$. So
$$V_1 = \frac{Y_{22}}{\Delta_Y}I_1 + \frac{-Y_{12}}{\Delta_Y}I_2$$
In the same way (multiply (1) by $Y_{21}$, (2) by $Y_{11}$, subtract), $V_2 = \dfrac{-Y_{21}}{\Delta_Y}I_1 + \dfrac{Y_{11}}{\Delta_Y}I_2$. These are Z equations, so we can read off the Z parameters.

```formula
$$Z = Y^{-1}:\quad Z_{11} = \frac{Y_{22}}{\Delta_Y},\ \ Z_{12} = \frac{-Y_{12}}{\Delta_Y},\ \ Z_{21} = \frac{-Y_{21}}{\Delta_Y},\ \ Z_{22} = \frac{Y_{11}}{\Delta_Y},\qquad \Delta_Y = Y_{11}Y_{22} - Y_{12}Y_{21}$$
**Rule for any 2 × 2 inverse:** swap the two diagonal terms, change the sign of the two off-diagonal terms, divide all four by the determinant. The same rule gives $Y = Z^{-1}$ with $\Delta_Z = Z_{11}Z_{22} - Z_{12}Z_{21}$.
```

Notice that $Z_{11}$ comes from $Y_{22}$, not from $1/Y_{11}$. This is the matrix reason behind the lesson 1 trap $Y_{11} \ne 1/Z_{11}$.

```example Y of the T network by inverting Z
:::given
From lesson 1, the T (10 Ω, 50 Ω shunt, 5 Ω) has $\given{Z_{11} = 60,\ Z_{12} = Z_{21} = 50,\ Z_{22} = 55\ \Omega}$.
:::find
The Y parameters.
:::idea Y is Z turned over, but as a whole matrix: swap the diagonal, change the sign of the others, divide by the determinant.
:::step Determinant $\Delta_Z = Z_{11}Z_{22} - Z_{12}Z_{21} = 60\times55 - 50\times50$
$3300 - 2500 = 800\ \Omega^2$
:::step $Y_{11} = Z_{22}/\Delta_Z = 55/800$
$0.06875$ S
:::step $Y_{12} = Y_{21} = -Z_{12}/\Delta_Z = -50/800$
$-0.0625$ S
:::step $Y_{22} = Z_{11}/\Delta_Z = 60/800$
$0.075$ S
:::answer
$\ans{Y_{11} = 0.06875,\ Y_{12} = Y_{21} = -0.0625,\ Y_{22} = 0.075\ \text{S}}$: exactly what the short-circuit tests gave in lesson 1 ✓. Two routes, one answer.
:::more **Turn the whole glove inside out,** not finger by finger.

**Wrong turns**
- 1/60, 1/50, 1/55.
- Diagonal not exchanged: Y₁₁ = 60/800.
- Δ = 3300 + 2500.
- Sign of the off-diagonals.

**Proof in one multiplication:** 60 · 0.06875 − 50 · 0.0625 = 4.125 − 3.125 = 1 ✓; 60 · (−0.0625) + 50 · 0.075 = 0 ✓.

**When impossible?** Δ = 0: all four equal (a shunt element alone): Z = [R, R; R, R]: no Y ✓.

**2 × 2 inverse as a rhyme:** "swap the main, negate the side, divide by delta": used in state space, normal equations, everywhere.

**1/Y₁₁ = 14.5 Ω** is Z_in with short at the far end; Z₁₁ = 60 with open end: the two extremes: for every load the input lies between 14.5 and 60 ✓ a nice check: with 20 Ω: 26.7.

**Units:** Ω/Ω² = S ✓.
:::remember **Never turn over single entries.**
```

```example Z of the π network by inverting Y
:::given
From lesson 1, the π (10 Ω shunt, 5 Ω series, 20 Ω shunt) has $\given{Y_{11} = 0.3,\ Y_{12} = Y_{21} = -0.2,\ Y_{22} = 0.25\ \text{S}}$.
:::find
The Z parameters.
:::idea The way back is the same recipe with Y in place of Z.
:::step $\Delta_Y = 0.3\times0.25 - (-0.2)\times(-0.2)$
$0.075 - 0.04 = 0.035\ \text{S}^2$
:::step $Z_{11} = Y_{22}/\Delta_Y = 0.25/0.035$
$7.14\ \Omega$
:::step $Z_{12} = Z_{21} = -Y_{12}/\Delta_Y = 0.2/0.035$
$5.71\ \Omega$
:::step $Z_{22} = Y_{11}/\Delta_Y = 0.3/0.035$
$8.57\ \Omega$
:::answer
$\ans{Z_{11} = 7.14,\ Z_{12} = Z_{21} = 5.71,\ Z_{22} = 8.57\ \Omega}$: the same as the open-circuit tests in lesson 1 ✓.
:::more **The way home is the way there,** only with the signs read the other way.

**Wrong turns**
- Δ = 0.075 + 0.04: minus times minus is plus, then subtract.
- Z₁₂ = −5.71.
- 1/0.3.

**With whole numbers:** multiply Y by 20: [6, −4; −4, 5]: Δ = 14; inverse [5, 4; 4, 6]/14; × 20: 100/14 = 7.14 ✓, 80/14 = 5.71 ✓: decimals avoided: a good habit.

**The T behind it:** arms 1.43, 2.86, shunt 5.71 ✓ delta-star.

**Ybus → Zbus** in power systems is just this for n buses: Z₁₁ is the Thevenin impedance of bus 1 for fault current ✓: 1/7.14.

**Sense check:** Z₁₁ < 10 (its shunt) ✓; Z₁₂ smaller than both.

**If the bridge is cut** (Y_c = 0): Z₁₁ = 10, Z₂₂ = 20, Z₁₂ = 0 ✓ two separate boxes.
:::remember **Two boxes, same recipe, both directions.**
```

**When the inverse fails.** If the determinant is zero, we cannot divide by it, and the other set does not exist. A single shunt impedance $Z$ has $Z_{11} = Z_{12} = Z_{21} = Z_{22} = Z$, so $\Delta_Z = Z^2 - Z^2 = 0$: no Y parameters, just as lesson 1 found by the short test.

## ABCD from Z

We want $V_1$ and $I_1$ in terms of $V_2$ and $-I_2$. Start from the Z equations:
$$V_1 = Z_{11}I_1 + Z_{12}I_2 \qquad (3)$$
$$V_2 = Z_{21}I_1 + Z_{22}I_2 \qquad (4)$$

1. **Get $I_1$ from (4).** $Z_{21}I_1 = V_2 - Z_{22}I_2$, so
$$I_1 = \frac{1}{Z_{21}}V_2 + \frac{Z_{22}}{Z_{21}}(-I_2)$$
That is the second ABCD equation: $C = 1/Z_{21}$ and $D = Z_{22}/Z_{21}$.
2. **Put this $I_1$ into (3).**
$$V_1 = \frac{Z_{11}}{Z_{21}}V_2 + \frac{Z_{11}Z_{22}}{Z_{21}}(-I_2) + Z_{12}I_2$$
3. **Collect the $(-I_2)$ terms.** $Z_{12}I_2 = -Z_{12}(-I_2) = -\dfrac{Z_{12}Z_{21}}{Z_{21}}(-I_2)$, so the coefficient of $(-I_2)$ is $\dfrac{Z_{11}Z_{22} - Z_{12}Z_{21}}{Z_{21}} = \dfrac{\Delta_Z}{Z_{21}}$.

```formula
$$A = \frac{Z_{11}}{Z_{21}},\qquad B = \frac{\Delta_Z}{Z_{21}},\qquad C = \frac{1}{Z_{21}},\qquad D = \frac{Z_{22}}{Z_{21}}$$
All four are divided by the **forward transfer** term $Z_{21}$. Going back: $Z_{11} = A/C$, $Z_{12} = (AD - BC)/C$, $Z_{21} = 1/C$, $Z_{22} = D/C$.
```

Each result makes physical sense. $C = 1/Z_{21}$: with port 2 open, $V_2 = Z_{21}I_1$, so $I_1/V_2 = 1/Z_{21}$. $A = Z_{11}/Z_{21}$: with port 2 open, $V_1/V_2 = (Z_{11}I_1)/(Z_{21}I_1)$. The conversion is just the open test seen twice.

```example ABCD of the T from its Z
:::given
$\given{Z_{11} = 60,\ Z_{12} = Z_{21} = 50,\ Z_{22} = 55\ \Omega}$, $\Delta_Z = 800$.
:::find
$\find{A, B, C, D}$.
:::idea Everything is divided by Z₂₁, because A and C are "input per output".
:::step $A = Z_{11}/Z_{21} = 60/50$
$1.2$
:::step $B = \Delta_Z/Z_{21} = 800/50$
$16\ \Omega$
:::step $C = 1/Z_{21} = 1/50$
$0.02$ S
:::step $D = Z_{22}/Z_{21} = 55/50$
$1.1$
:::answer
$\ans{A = 1.2,\ B = 16\ \Omega,\ C = 0.02\ \text{S},\ D = 1.1}$, the same as the direct tests of lesson 1 ✓.
Notice: if $Z_{21} = 0$ (port 1 cannot affect port 2 at all), ABCD does not exist.
:::more **Four numbers divided by the same one:** the transfer.

**Wrong turns**
- Divided by Z₁₂: equal here, but wrong for amplifiers.
- B = Z₂₂/Z₂₁.
- D = Z₁₁/Z₂₁.

**Derivation in two lines:** open: V₁ = 60I₁, V₂ = 50I₁ → A, C ✓. Short: 0 = 50I₁ + 55I₂ → −I₂ = (50/55)I₁ → D = 1.1; V₁ = 60I₁ + 50I₂ = (60 − 45.45)I₁ → B = 14.545 · 1.1 = 16 ✓.

**Back:** Z₁₁ = A/C = 60, Z₂₂ = D/C = 55, Z₁₂ = 1/C (reciprocal) ✓: when C = 0 (series element) no Z.

**Table to memorise only this:** A = Z₁₁/Z₂₁, C = 1/Z₂₁; the rest by AD − BC = 1 and D = Z₂₂/Z₂₁ ✓.

**In one step for loads:** V₁/V₂ = A + B/Z_L: with 20 Ω: 1.2 + 0.8 = 2 ✓ (example 9).
:::remember **A = Z₁₁/Z₂₁, C = 1/Z₂₁.**
```

## h from Z

Now we want $V_1$ and $I_2$ in terms of $I_1$ and $V_2$.

1. **Get $I_2$ from (4).** $Z_{22}I_2 = V_2 - Z_{21}I_1$, so
$$I_2 = -\frac{Z_{21}}{Z_{22}}I_1 + \frac{1}{Z_{22}}V_2$$
That gives $h_{21} = -Z_{21}/Z_{22}$ and $h_{22} = 1/Z_{22}$.
2. **Put it into (3).**
$$V_1 = Z_{11}I_1 + Z_{12}\left(-\frac{Z_{21}}{Z_{22}}I_1 + \frac{1}{Z_{22}}V_2\right) = \frac{Z_{11}Z_{22} - Z_{12}Z_{21}}{Z_{22}}I_1 + \frac{Z_{12}}{Z_{22}}V_2$$

```formula
$$h_{11} = \frac{\Delta_Z}{Z_{22}},\qquad h_{12} = \frac{Z_{12}}{Z_{22}},\qquad h_{21} = -\frac{Z_{21}}{Z_{22}},\qquad h_{22} = \frac{1}{Z_{22}}$$
All four are divided by $Z_{22}$, because $I_2$ was taken out of the $Z_{22}$ equation.
```

```example h of the T from its Z
:::given
$\given{Z_{11} = 60,\ Z_{12} = Z_{21} = 50,\ Z_{22} = 55\ \Omega}$, $\Delta_Z = 800$.
:::find
The h parameters.
:::idea For h everything is divided by Z₂₂.
:::step $h_{11} = \Delta_Z/Z_{22} = 800/55$
$14.55\ \Omega$
:::step $h_{12} = Z_{12}/Z_{22} = 50/55$
$0.909$
:::step $h_{21} = -Z_{21}/Z_{22} = -50/55$
$-0.909$
:::step $h_{22} = 1/Z_{22} = 1/55$
$0.0182$ S
:::answer
$\ans{h_{11} = 14.55\ \Omega,\ h_{12} = 0.909,\ h_{21} = -0.909,\ h_{22} = 0.0182\ \text{S}}$, matching lesson 1 ✓. Also $h_{12} = -h_{21}$ ✓ (reciprocal).
:::more **Same guests, another table order.**

**Wrong turns**
- h₁₁ = Z₁₁.
- h₂₂ = 55.
- h₂₁ positive.
- Division by Z₁₁ (that is g).

**Why Z₂₂?** Solve the second Z equation for I₂: I₂ = (V₂ − Z₂₁I₁)/Z₂₂ ✓: gives h₂₁ and h₂₂ at once; put it into the first: h₁₁, h₁₂.

**So no table is needed:** each conversion is "solve for the quantities on the left side".

**Series-parallel connection** of two boxes (input in series, output in parallel): h adds ✓: feedback amplifiers.

| connection | what adds |
|---|---|
| series-series | Z |
| parallel-parallel | Y |
| series-parallel | h |
| parallel-series | g |
| chain | ABCD multiply |

**From Y:** h₁₁ = 1/Y₁₁ = 14.55 ✓ quick test.
:::remember **h: ÷ Z₂₂. ABCD: ÷ Z₂₁.**
```

The same method, used on the other sets, fills the whole table below. You do not need to learn it by heart: in the exam, write down the two equations you have and rearrange them, as we just did. The table is for revision and for checking.

```formula
**Conversion table** ($\Delta_Z = Z_{11}Z_{22} - Z_{12}Z_{21}$, $\Delta_Y = Y_{11}Y_{22} - Y_{12}Y_{21}$, $\Delta_h = h_{11}h_{22} - h_{12}h_{21}$, $\Delta_T = AD - BC$)

| Want Z | from Y | from h | from ABCD |
|---|---|---|---|
| $Z_{11}$ | $Y_{22}/\Delta_Y$ | $\Delta_h/h_{22}$ | $A/C$ |
| $Z_{12}$ | $-Y_{12}/\Delta_Y$ | $h_{12}/h_{22}$ | $\Delta_T/C$ |
| $Z_{21}$ | $-Y_{21}/\Delta_Y$ | $-h_{21}/h_{22}$ | $1/C$ |
| $Z_{22}$ | $Y_{11}/\Delta_Y$ | $1/h_{22}$ | $D/C$ |

| Want Y | from Z | from h | from ABCD |
|---|---|---|---|
| $Y_{11}$ | $Z_{22}/\Delta_Z$ | $1/h_{11}$ | $D/B$ |
| $Y_{12}$ | $-Z_{12}/\Delta_Z$ | $-h_{12}/h_{11}$ | $-\Delta_T/B$ |
| $Y_{21}$ | $-Z_{21}/\Delta_Z$ | $h_{21}/h_{11}$ | $-1/B$ |
| $Y_{22}$ | $Z_{11}/\Delta_Z$ | $\Delta_h/h_{11}$ | $A/B$ |

| Want h | from Z | from Y | from ABCD |
|---|---|---|---|
| $h_{11}$ | $\Delta_Z/Z_{22}$ | $1/Y_{11}$ | $B/D$ |
| $h_{12}$ | $Z_{12}/Z_{22}$ | $-Y_{12}/Y_{11}$ | $\Delta_T/D$ |
| $h_{21}$ | $-Z_{21}/Z_{22}$ | $Y_{21}/Y_{11}$ | $-1/D$ |
| $h_{22}$ | $1/Z_{22}$ | $\Delta_Y/Y_{11}$ | $C/D$ |

| Want ABCD | from Z | from Y | from h |
|---|---|---|---|
| $A$ | $Z_{11}/Z_{21}$ | $-Y_{22}/Y_{21}$ | $-\Delta_h/h_{21}$ |
| $B$ | $\Delta_Z/Z_{21}$ | $-1/Y_{21}$ | $-h_{11}/h_{21}$ |
| $C$ | $1/Z_{21}$ | $-\Delta_Y/Y_{21}$ | $-h_{22}/h_{21}$ |
| $D$ | $Z_{22}/Z_{21}$ | $-Y_{11}/Y_{21}$ | $-1/h_{21}$ |
```

```remember
- Z and Y: inverse matrices (swap the diagonal, negate the off-diagonal, divide by $\Delta$). $Y_{11} \ne 1/Z_{11}$.
- ABCD from Z: all over $Z_{21}$. Z from ABCD: all over $C$. h from Z: all over $Z_{22}$. h from Y: all over $Y_{11}$.
- Z exists only if $C \ne 0$; Y exists only if $B \ne 0$; ABCD exists only if $Z_{21} \ne 0$.
- g is the inverse of h, just as Y is the inverse of Z.
```

## Joining two-ports together

Big circuits are often built by joining small boxes. The beauty of two-ports is that **if we pick the right set, the parameters of the whole are simply added or multiplied.** There are four ways to join two boxes $N_a$ and $N_b$, and each one matches one set. The trick to see which: ask **what is shared** and **what adds**.

One condition hides behind all of this: after joining, each box must still obey the port condition (the same current in and out at each of its ports). For boxes with a common bottom wire joined in parallel–parallel or in a chain, this is always true. For series joins it can fail, because the wiring may short part of a box. Exam questions assume it holds; in the lab, an ideal 1 : 1 transformer at one port makes it safe.

### Series–series: add the Z matrices

![Series–series: the same current flows through both boxes at each port](fig:ec10-conn-series)

Look at the input side. Current $I_1$ enters the top box, comes out of it, and goes straight into the bottom box. So **both boxes carry the same $I_1$**, just like two resistors in series carry the same current. The voltages stack up: $V_1 = V_{1a} + V_{1b}$. The output side is the same: same $I_2$, $V_2 = V_{2a} + V_{2b}$.

Now write each box in Z (causes: the currents, which are shared):
$$V_1 = (Z_{11a}I_1 + Z_{12a}I_2) + (Z_{11b}I_1 + Z_{12b}I_2) = (Z_{11a} + Z_{11b})I_1 + (Z_{12a} + Z_{12b})I_2$$
and the same for $V_2$. So the whole box has $Z_{11} = Z_{11a} + Z_{11b}$, and so on for each term.

```formula
**Series–series:** $\;[Z] = [Z_a] + [Z_b]$ (add term by term). Z is used because its causes, the currents, are what the two boxes share.
```

```example A resistor in the common wire
:::given
A T with arms $\given{10\ \Omega}$, $\given{5\ \Omega}$ and shunt $\given{40\ \Omega}$, and a separate $\given{10\ \Omega}$ resistor put into the common bottom wire (in series–series with the T).
:::find
The Z matrix of the combination.
:::idea Boxes in series share the current, so voltages add, and so do the Z's. The common 10 Ω is felt in all four tests.
:::step Z of the T: $Z_{11} = 10 + 40$, $Z_{22} = 5 + 40$, $Z_{12} = Z_{21} = 40$
$\begin{bmatrix}50 & 40\\ 40 & 45\end{bmatrix}$
:::step A lone resistor $R$ in the common wire: every open test sees it, so all four terms are $R$
$\begin{bmatrix}10 & 10\\ 10 & 10\end{bmatrix}$
:::step Add term by term
$\begin{bmatrix}60 & 50\\ 50 & 55\end{bmatrix}$
:::answer
$\ans{Z_{11} = 60,\ Z_{12} = Z_{21} = 50,\ Z_{22} = 55\ \Omega}$. Sense check: the 10 Ω in the common wire is simply in series with the 40 Ω shunt, which gives our old T with a 50 Ω shunt ✓.
:::more **One toll gate on the common way home:** all cars from both sides pay there.

**Wrong turns**
- 10 added only to Z₁₁ and Z₂₂: forgets that I₂ also drops voltage in the common wire.
- Parallel to the 40 Ω.
- Y added.

**By eye:** 40 + 10 = 50 in one line ✓.

**In transistor circuits:** emitter resistor R_E without a capacitor: exactly this "common wire": input resistance grows by (β + 1)R_E: series feedback ✓.

**In measurement:** a common earth wire for two sensors: one disturbs the other: "earth loop": Z₁₂ = 10 is the disturbance: therefore separate returns.

**A warning (Brune's test):** adding Z is allowed only if the joining does not upset the port condition (current in = current out): with two T's having through wires at the bottom it is fine if one is turned properly; not for each circuit ✓ MSQ material.

**With transformers** (1 : 1) always allowed.
:::remember **Series: Z adds.**
```

### Parallel–parallel: add the Y matrices

![Parallel–parallel: both boxes see the same port voltages](fig:ec10-conn-parallel)

Now the top terminals of both boxes are joined, and so are the bottom ones, at each port. So **both boxes see the same $V_1$ and the same $V_2$**, like two resistors in parallel see the same voltage. The currents split and add: $I_1 = I_{1a} + I_{1b}$, $I_2 = I_{2a} + I_{2b}$. The shared quantities are the voltages, which are the causes in Y:
$$I_1 = (Y_{11a}V_1 + Y_{12a}V_2) + (Y_{11b}V_1 + Y_{12b}V_2)$$

```formula
**Parallel–parallel:** $\;[Y] = [Y_a] + [Y_b]$.
```

This gives a neat second method for a **bridged T**: it is a plain T in parallel–parallel with the bridging element.

![A bridged T is a T network in parallel with a series element](fig:ec10-bridged-t)

```example Bridged T by adding Y matrices
:::given
The bridged T of lesson 1: T arms $\given{6\ \Omega}$ (port 1 side), $\given{2\ \Omega}$ (port 2 side), shunt $\given{4\ \Omega}$; bridge $\given{1\ \Omega}$.
:::find
$\find{Z_{21}}$ of the whole.
:::idea The bridge lies beside the T, same voltages on both. So add the Y's and turn back to Z.
:::step Z of the T alone: $Z_{11} = 6 + 4$, $Z_{22} = 2 + 4$, $Z_{12} = Z_{21} = 4$
$\begin{bmatrix}10 & 4\\ 4 & 6\end{bmatrix}$
:::step $\Delta_Z = 10\times6 - 4\times4$
$60 - 16 = 44$
:::step Y of the T: swap the diagonal, negate the rest, divide by 44
$\dfrac{1}{44}\begin{bmatrix}6 & -4\\ -4 & 10\end{bmatrix}$
:::step Y of a series element $R = 1\ \Omega$: $\begin{bmatrix}1/R & -1/R\\ -1/R & 1/R\end{bmatrix}$, written over 44
$\dfrac{1}{44}\begin{bmatrix}44 & -44\\ -44 & 44\end{bmatrix}$
:::step Add
$\dfrac{1}{44}\begin{bmatrix}50 & -48\\ -48 & 54\end{bmatrix}$
:::step $\Delta_Y = \dfrac{50\times54 - 48\times48}{44\times44}$
$\dfrac{2700 - 2304}{1936} = \dfrac{396}{1936}$
:::step $Z_{21} = -Y_{21}/\Delta_Y = \dfrac{48}{44}\times\dfrac{1936}{396}$
$\dfrac{48\times44}{396} = \dfrac{2112}{396} = 5.33\ \Omega$
:::answer
$\ans{Z_{21} = 5.33\ \Omega}$, the same $16/3$ we got in lesson 1 by following the current ✓. The direct route was quicker here; the Y route never needs you to guess how the current splits.
:::more **Two bridges over the same river:** traffic adds.

**Wrong turns**
- Z added.
- Signs in Y₂₁: −4 − 44 = −48.
- Δ without the square of 44.
- Answer −5.33.

**Compare the ways**

| way | time |
|---|---|
| current sharing | 1.5 min |
| delta-star | 0.5 min |
| Y matrices | 3 min |

The matrix wins only when the parts are known already as boxes.

**The other entries:** Z₁₁ = 54 · 44/396 = 6 ✓ (0.667 + 5.333), Z₂₂ = 50/9 = 5.56 ✓.

**Tidy arithmetic:** keep the common factor 1/44 outside until the end ✓.

**Twin-T notch filter:** two T's in parallel: Y₂₁ of one is the negative of the other at one frequency: sum 0: no signal: ω = 1/RC: calculated in just this manner ✓.
:::remember **Parallel: Y adds. Cascade: ABCD multiply.**
```

### Series–parallel: add the h matrices

![Series–parallel: the inputs share a current, the outputs share a voltage](fig:ec10-conn-hybrid)

Inputs in series: the boxes **share $I_1$** and their $V_1$'s add. Outputs in parallel: the boxes **share $V_2$** and their $I_2$'s add. The set whose causes are exactly $I_1$ and $V_2$ is h. So:

```formula
**Series–parallel:** $\;[h] = [h_a] + [h_b]$. (The opposite join, inputs in parallel and outputs in series, adds the **g** matrices.)
```

This is the join in a transistor amplifier with "series" feedback at the input and "shunt" sampling at the output, which is one reason transistor circuits are worked in h.

### Cascade (chain): multiply the ABCD matrices

![Cascade: what comes out of the first box goes into the second](fig:ec10-conn-cascade)

In a chain, the output of $N_1$ is the input of $N_2$. The voltage is handed over unchanged: $V_{2}$ of $N_1$ = $V_{1}$ of $N_2$. The current that **leaves** $N_1$ **enters** $N_2$: $(-I_2)$ of $N_1$ = $I_1$ of $N_2$. That is exactly why ABCD uses $-I_2$.

Work backwards from the load. $N_2$ turns the final output $(V_2, -I_2)$ into the middle values $(V_m, I_m)$:
$$\begin{bmatrix}V_m\\I_m\end{bmatrix} = T_2\begin{bmatrix}V_2\\-I_2\end{bmatrix}$$
where $T_2$ is the ABCD matrix of $N_2$. Then $N_1$ turns the middle values into the input:
$$\begin{bmatrix}V_1\\I_1\end{bmatrix} = T_1\begin{bmatrix}V_m\\I_m\end{bmatrix} = T_1T_2\begin{bmatrix}V_2\\-I_2\end{bmatrix}$$

```formula
**Cascade:** $\;\begin{bmatrix}A & B\\ C & D\end{bmatrix} = \begin{bmatrix}A_1 & B_1\\ C_1 & D_1\end{bmatrix}\begin{bmatrix}A_2 & B_2\\ C_2 & D_2\end{bmatrix}$ (source side first). Row × column: $A = A_1A_2 + B_1C_2$, $B = A_1B_2 + B_1D_2$, $C = C_1A_2 + D_1C_2$, $D = C_1B_2 + D_1D_2$.
Matrix multiplication is not like ordinary multiplication: **the order matters**.
```

```example An L-section, both ways round
:::given
A series $\given{2\ \Omega}$ and a shunt $\given{4\ \Omega}$ (shunt admittance $0.25$ S).
:::find
ABCD with (i) the series arm first, (ii) the shunt arm first.
:::idea In a chain what leaves the first box enters the second: multiply, in the order of the chain. Turned round it is another circuit.
:::step Series element: $\begin{bmatrix}1 & 2\\0 & 1\end{bmatrix}$; shunt element: $\begin{bmatrix}1 & 0\\ 0.25 & 1\end{bmatrix}$
(lesson 1 table)
:::step (i) $A = 1\times1 + 2\times0.25$
$1.5$
:::step (i) $B = 1\times0 + 2\times1$
$2\ \Omega$
:::step (i) $C = 0\times1 + 1\times0.25$
$0.25$ S
:::step (i) $D = 0\times0 + 1\times1$
$1$
:::step (ii) shunt first: $A = 1\times1 + 0\times0 = 1$, $B = 1\times2 + 0\times1 = 2$
$A = 1,\ B = 2\ \Omega$
:::step (ii) $C = 0.25\times1 + 1\times0 = 0.25$, $D = 0.25\times2 + 1\times1 = 1.5$
$C = 0.25\ \text{S},\ D = 1.5$
:::answer
(i) $\ans{A = 1.5, B = 2, C = 0.25, D = 1}$; (ii) $\ans{A = 1, B = 2, C = 0.25, D = 1.5}$.
Sense check by the open test: in (i), with the output open, the 2 Ω and 4 Ω form a potential divider, $V_2 = V_1\times4/6$, so $A = 6/4 = 1.5$ ✓. In (ii), the series 2 Ω carries no current when the output is open, so $V_2 = V_1$ and $A = 1$ ✓. Both have $AD - BC = 1$ ✓.
:::more **Shoes and socks:** the order matters.

**Wrong turns**
- Matrices added.
- Multiplied in the wrong order: gives the other answer: both appear among the options.
- 0.25 as 4.

**Reading aid:** first the element nearest to the **source** (port 1), then on to the right ✓.

**Relation of the two:** A and D exchanged: turning a reciprocal box round = exchange A and D ✓ B and C stay.

**Check:** 1.5 · 1 − 2 · 0.25 = 1 ✓ both.

**Lines:** "nominal T and π" are three such matrices; two lines in series: product; a transformer in between: [1/n, 0; 0, n] ✓.

**Input with a 4 Ω load:** (i) (1.5 · 4 + 2)/(0.25 · 4 + 1) = 4 Ω: 2 + 4 ∥ 4 ✓: with 4 Ω at the end again 4 Ω at the front: such an L is a step of the R-2R ladder in DACs ✓ surprise link.

**Three equal sections:** the matrix three times.
:::remember **Order matters: series first ≠ shunt first.**
```

Multiply three matrices (series $Z_a$, shunt $1/Z_c$, series $Z_b$) and you get the T row of the lesson 1 ABCD table. A long chain of identical sections, such as a ladder filter or a line split into many small pieces, is just one matrix raised to a power.

## T and π equivalents

Any **reciprocal** two-port, however messy inside, behaves at its ports exactly like some T network (and some π network). Read lesson 1's T result backwards: $Z_{12} = Z_c$, $Z_{11} = Z_a + Z_c$, $Z_{22} = Z_b + Z_c$. Solve for the arms. Do the same with the π result in Y.

```formula
**Equivalent T from Z:** $\;Z_c = Z_{12},\quad Z_a = Z_{11} - Z_{12},\quad Z_b = Z_{22} - Z_{12}$
**Equivalent π from Y:** $\;Y_c = -Y_{12},\quad Y_a = Y_{11} + Y_{12},\quad Y_b = Y_{22} + Y_{12}$
```

Why reciprocal only? A T or π of plain elements has three arms, so it can match only three numbers. A non-reciprocal box has four different numbers ($Z_{12} \ne Z_{21}$), so it needs a dependent source as well.

```example π equivalent of the T
:::given
The T with $\given{Y_{11} = 55/800,\ Y_{12} = Y_{21} = -50/800,\ Y_{22} = 60/800\ \text{S}}$ (from the first example).
:::find
The equivalent π, as resistances.
:::idea Read the π backward from Y: the bridge is −Y₁₂, the shunts are what is left at each port.
:::step Series arm $Y_c = -Y_{12} = 50/800$ S
$R_c = 800/50 = 16\ \Omega$
:::step Port 1 shunt $Y_a = Y_{11} + Y_{12} = (55 - 50)/800 = 5/800$ S
$R_a = 800/5 = 160\ \Omega$
:::step Port 2 shunt $Y_b = Y_{22} + Y_{12} = (60 - 50)/800 = 10/800$ S
$R_b = 800/10 = 80\ \Omega$
:::answer
$\ans{\pi:\ 160\ \Omega\ \text{(port 1 shunt)},\ 16\ \Omega\ \text{(series)},\ 80\ \Omega\ \text{(port 2 shunt)}}$.
Sense check with star–delta (the T is a star, the π a delta): $\Sigma(\text{products}) = 10\times5 + 5\times50 + 50\times10 = 800$. Each delta arm = 800 ÷ the opposite star arm: $800/50 = 16$, $800/5 = 160$, $800/10 = 80$ ✓.
:::more **A star with new clothes:** outside nobody notices.

**Wrong turns**
- R_c = −16: sign of Y₁₂.
- R_a = 1/Y₁₁ = 14.5: the bridge not taken off.
- Shunts exchanged: the one near port 1 is **opposite** the arm of port 2: 800/5 = 160 ✓.

**Check at port 1, port 2 open:** 160 ∥ (16 + 80) = 160 · 96/256 = 60 ✓ = Z₁₁. With short: 160 ∥ 16 = 14.55 ✓.

**When do we want a π?** Lines: capacitance at both ends; parallel connection of boxes.

**When does no real π exist?** If some y comes out negative: with sources or mutual inductance.

**Rule for size:** delta arms are larger than star arms (three times if equal) ✓.

**At one frequency only** for L and C networks: a T of a coil and capacitors has a π only for this ω.
:::remember **T → π is just star → delta.**
```

## A two-port between a source and a load

In real use a box sits between a source (voltage $V_s$ with internal impedance $Z_s$) and a load $Z_L$. We want: the impedance the source sees, how much voltage reaches the load, and what the load sees looking back.

![A two-port fed by a source and loaded by ZL](fig:ec10-terminated)

The load adds one more equation. $I_2$ is counted into the box, so the current flowing down through the load is $-I_2$, and
$$V_2 = -I_2Z_L$$

**Input impedance (with Z).** Put $V_2 = -I_2Z_L$ into the second Z equation: $-I_2Z_L = Z_{21}I_1 + Z_{22}I_2$, so $I_2 = -\dfrac{Z_{21}}{Z_{22} + Z_L}I_1$. Put this into the first: $V_1 = Z_{11}I_1 - \dfrac{Z_{12}Z_{21}}{Z_{22} + Z_L}I_1$.

**Input impedance (with ABCD).** Here it is even quicker. $-I_2 = V_2/Z_L$, so $V_1 = AV_2 + B\dfrac{V_2}{Z_L}$ and $I_1 = CV_2 + D\dfrac{V_2}{Z_L}$. Divide, and multiply top and bottom by $Z_L$.

**Voltage gain.** From the same two lines, $V_2/V_1 = Z_L/(AZ_L + B)$.

**Output impedance.** Kill the source ($V_s = 0$), so port 1 sees only $Z_s$: $V_1 = -I_1Z_s$. Put this into the ABCD equations: $AV_2 - BI_2 = -Z_s(CV_2 - DI_2)$, so $V_2(A + CZ_s) = I_2(B + DZ_s)$.

```formula
$$Z_{in} = Z_{11} - \frac{Z_{12}Z_{21}}{Z_{22} + Z_L} = \frac{AZ_L + B}{CZ_L + D}$$
$$\frac{V_2}{V_1} = \frac{Z_L}{AZ_L + B},\qquad \frac{-I_2}{I_1} = \frac{1}{CZ_L + D}$$
$$Z_{out} = Z_{22} - \frac{Z_{12}Z_{21}}{Z_{11} + Z_s} = \frac{DZ_s + B}{CZ_s + A},\qquad V_{Th} = \frac{Z_{21}}{Z_{11} + Z_s}V_s$$
In h (transistor form): $Z_{in} = h_{11} - \dfrac{h_{12}h_{21}Z_L}{1 + h_{22}Z_L}$, current gain $\dfrac{I_2}{I_1} = \dfrac{h_{21}}{1 + h_{22}Z_L}$.
```

Two checks to trust the formula. Load removed ($Z_L \to \infty$): $Z_{in} \to A/C = Z_{11}$, the open-circuit input impedance ✓. Load shorted ($Z_L = 0$): $Z_{in} = B/D = h_{11}$, the short-circuit input impedance ✓. The $Z_{out}$ and $V_{Th}$ pair is simply Thevenin's theorem seen from the load: $V_{Th}$ is the open-circuit $V_2$, which is $Z_{21}I_1$ with $I_1 = V_s/(Z_s + Z_{11})$.

```example The T between a source and a load
:::given
The T (10 Ω, 50 Ω shunt, 5 Ω): $A = 1.2$, $B = 16\ \Omega$, $C = 0.02$ S, $D = 1.1$. Source $\given{V_s = 140\ \text{V}}$, $\given{Z_s = 10\ \Omega}$; load $\given{Z_L = 20\ \Omega}$.
:::find
$\find{Z_{in}}$, $\find{V_2}$, $\find{Z_{out}}$.
:::idea At the input the box with its load looks like one impedance. Then it is a simple loop. From the output side A and D change places.
:::step $AZ_L + B = 1.2\times20 + 16$
$24 + 16 = 40\ \Omega$
:::step $CZ_L + D = 0.02\times20 + 1.1$
$0.4 + 1.1 = 1.5$
:::step $Z_{in} = 40/1.5$
$26.67\ \Omega$
:::step $I_1 = V_s/(Z_s + Z_{in}) = 140/36.67$
$3.818$ A
:::step $V_1 = I_1Z_{in} = 3.818\times26.67$
$101.8$ V
:::step $V_2 = V_1\times Z_L/(AZ_L + B) = 101.8\times20/40$
$50.9$ V
:::step $Z_{out} = (DZ_s + B)/(CZ_s + A) = (1.1\times10 + 16)/(0.02\times10 + 1.2)$
$27/1.4 = 19.29\ \Omega$
:::answer
$\ans{Z_{in} = 26.67\ \Omega,\ V_2 = 50.9\ \text{V},\ Z_{out} = 19.29\ \Omega}$.
Check by plain circuit sense: looking in, $10 + 50\parallel(5 + 20) = 10 + 16.67 = 26.67$ ✓. Looking back from the load, $5 + 50\parallel(10 + 10) = 5 + 14.29 = 19.29$ ✓. Thevenin: $V_{Th} = 50\times140/70 = 100$ V, so $V_2 = 100\times20/39.29 = 50.9$ V ✓.
:::more **A traveller between two countries:** what he sees depends on who stands behind the door.

**Wrong turns**
- Z_in = A · 20 + B = 40: not divided.
- V₂ = 140/2 = 70: Z_s forgotten: V₁ is 101.8.
- Z_out with A, D not exchanged: (1.2 · 10 + 16)/(0.02 · 10 + 1.1) = 21.5.
- Source not shorted for Z_out.

**One matrix for all:** source impedance as first box: [1 10; 0 1][1.2 16; 0.02 1.1] = [1.4, 27; 0.02, 1.1]: V_s/V₂ = 1.4 + 27/20 = 2.75: 140/2.75 = 50.9 ✓ the most elegant way.

**Power:** in 101.8 · 3.818 = 388.7 W; load 129.6 W: the T eats two thirds: an attenuator.

**Best load:** Z_out = 19.29 Ω: 20 is nearly matched ✓: P = 100²/(4 · 19.29) = 129.6.

**Power systems use the same:** V_S = AV_R + BI_R ✓.
:::remember **Z_in = (AZ_L + B)/(CZ_L + D).**
```

## Standard two-ports to know

### A single series or shunt element

```formula
| Element | Z | Y | ABCD |
|---|---|---|---|
| Series $Z$ (in the top wire) | does not exist | $\begin{bmatrix}1/Z & -1/Z\\ -1/Z & 1/Z\end{bmatrix}$ | $\begin{bmatrix}1 & Z\\ 0 & 1\end{bmatrix}$ |
| Shunt $Z$ (across the line) | $\begin{bmatrix}Z & Z\\ Z & Z\end{bmatrix}$ | does not exist | $\begin{bmatrix}1 & 0\\ 1/Z & 1\end{bmatrix}$ |
```

These two are the building blocks of every ladder. Any T, π or ladder network is a chain of them, so its ABCD is just a product.

### The ideal transformer

![An ideal transformer as a two-port](fig:ec10-ideal-xfmr)

Take turns ratio $n = N_1/N_2$ (written $n : 1$), dots at the top terminals, and both currents into the dots, as the two-port rule says. From the coupled-circuits chapter:
- Voltage goes with turns: $V_1 = nV_2$.
- The ampere-turns of the two coils cancel (an ideal core needs no magnetising current): $N_1I_1 + N_2I_2 = 0$, so $I_1 = -I_2/n$. (The chapter on coupled circuits writes $I_1/I_2 = 1/n$ because there $I_2$ is taken as flowing **out** to the load; here it is counted in, which brings the minus sign.)

Read these as ABCD equations: $V_1 = n\,V_2 + 0\times(-I_2)$ and $I_1 = 0\times V_2 + \dfrac1n(-I_2)$.

```formula
**Ideal transformer** ($n : 1$): $\;A = n,\ B = 0,\ C = 0,\ D = \dfrac1n$. $\;AD - BC = 1$ (reciprocal); $A = D$ only if $n = 1$.
h form: $h_{11} = 0$, $h_{12} = n$, $h_{21} = -n$, $h_{22} = 0$ (and $h_{12} = -h_{21}$ ✓).
**Z and Y do not exist** ($C = 0$ and $B = 0$). Loaded by $Z_L$: $Z_{in} = \dfrac{AZ_L + B}{CZ_L + D} = n^2Z_L$.
```

Why no Z? Open port 2: then $I_2 = 0$, which forces $I_1 = 0$ too, whatever $V_1$ is. An ideal transformer with an open secondary draws no current at all (its magnetising inductance is infinite), so $Z_{11}$ is infinite. The input impedance $n^2Z_L$ is the same "impedance reflection" result as in the coupled-circuits chapter, now coming out of the ABCD formula.

### Transmission lines

A power line is the classic ABCD two-port: port 1 is the sending end (S), port 2 the receiving end (R), and $-I_2$ is the load current $I_R$. The power systems chapter derives the details; the two-port view gives the key facts at once.

```formula
- **Short line** (series impedance $Z$ only): $A = D = 1$, $B = Z$, $C = 0$, which is the series-element matrix.
- **Any line** is reciprocal ($AD - BC = 1$). A uniform line looks the same from both ends, so it is also symmetrical ($A = D$).
- **At no load** ($I_2 = 0$): $V_S = AV_R$, so the receiving voltage is $V_R = V_S/A$.
```

```example Receiving voltage at no load
:::given
A line has $\given{A = 0.96}$ (taken as a real number) and is fed at $\given{V_S = 220\ \text{kV}}$. The load is switched off.
:::find
$\find{V_R}$ at no load.
:::idea With no load V_S = A·V_R, and A is a little below 1. So the far end is higher than the start: the line's capacitance pushes it up.
:::step Port 2 open, so $V_S = A\,V_R$
$V_R = V_S/A$
:::step Divide
$220/0.96 = 229.2$ kV
:::answer
$\ans{V_R \approx 229\ \text{kV}}$: higher than the sending voltage, because $A < 1$. This rise at no load (from the line's own capacitance) is the Ferranti effect of the power systems chapter.
:::more **A long rope that swings higher at its free end.**

**Wrong turns**
- 220 · 0.96 = 211 kV.
- "Loss makes the end lower": without current no drop.
- B used.

**Where does A < 1 come from?** A = 1 + ZY/2: Z = jX, Y = jB: product −XB: 1 − 0.04 ✓: X · B = 0.08.

**With length:** rise ~ l²: A = cos(βl): 0.06° per km at 50 Hz: 0.96 → 16.3° → 270 km ✓: a line of 270 km.

**At 600 km:** cos 36° = 0.81: +24%: therefore shunt reactors are switched on at night.

**Charging current:** C · V_R: with C = 10⁻³ S: 127 kV · 10⁻³ = 132 A flows though nobody uses power ✓.

**In exams:** "maximum length for a rise below 5%": cos(βl) = 0.952: 17.8°: 296 km.

**For a T of resistors** A > 1 always: only L with C can lift a voltage ✓.
:::remember **No load: V_R = V_S/A (Ferranti).**
```

## How the exam asks it

```remember
- $Z = Y^{-1}$: swap the diagonal, negate the off-diagonal, divide by $\Delta$. $Y_{11} \ne 1/Z_{11}$.
- $A = Z_{11}/Z_{21}$, $B = \Delta_Z/Z_{21}$, $C = 1/Z_{21}$, $D = Z_{22}/Z_{21}$. $h_{11} = \Delta_Z/Z_{22}$, $h_{12} = Z_{12}/Z_{22}$, $h_{21} = -Z_{21}/Z_{22}$, $h_{22} = 1/Z_{22}$.
- Series–series: add Z. Parallel–parallel: add Y. Series–parallel: add h. Parallel–series: add g. Cascade: multiply ABCD, in order.
- Equivalent T: $Z_c = Z_{12}$, $Z_a = Z_{11} - Z_{12}$, $Z_b = Z_{22} - Z_{12}$. Equivalent π: $Y_c = -Y_{12}$, $Y_a = Y_{11} + Y_{12}$, $Y_b = Y_{22} + Y_{12}$.
- Loaded: $Z_{in} = \dfrac{AZ_L + B}{CZ_L + D} = Z_{11} - \dfrac{Z_{12}Z_{21}}{Z_{22} + Z_L}$; $V_2/V_1 = Z_L/(AZ_L + B)$.
- Ideal transformer $n : 1$: $A = n$, $D = 1/n$, $B = C = 0$; no Z, no Y; $Z_{in} = n^2Z_L$.
- Short line: $A = D = 1$, $B = Z$, $C = 0$. No-load receiving voltage $= V_S/A$.
```

```watchout
- In a cascade, the order of multiplication is the order of the boxes from the source. Swapping them changes the answer.
- When converting, carry the minus signs: $Y_{12}$ of a passive network is negative, so $Z_{12} = -Y_{12}/\Delta_Y$ comes out positive.
- The adding rules assume the port condition still holds after joining; exam questions assume it does.
- $Z_L$ hangs on port 2 with $V_2 = -I_2Z_L$, not $+I_2Z_L$, because $I_2$ is counted into the box.
```

**Typical GATE-style question:** Two identical two-ports, each with $A = 1$, $B = 2\ \Omega$, $C = 0$, $D = 1$, are connected in cascade. The overall $B$ is (A) 1 Ω (B) 2 Ω (C) 4 Ω (D) 8 Ω. Answer: (C), since $B = A_1B_2 + B_1D_2 = 2 + 2 = 4$ Ω, just two series impedances adding.
