## The question Routh answers

Topic 1 gave us the rule: a system is stable when every root of its characteristic equation is in the left half of the $s$-plane. For a quadratic we can just solve. But a GATE paper gives you something like $s^4 + 3s^3 + 3s^2 + s + k = 0$ and two minutes. Solving a quartic is out of the question.

Notice that we do not need **where** the roots are. We only need **how many are on the right**. A doctor taking your temperature does not need to know which germ you have to say "you have a fever". In 1877 Edward Routh found such a thermometer for polynomials: a small table built from the coefficients alone, whose first column tells how many roots are on the right. (Hurwitz found the same test in another form, with determinants; the answers always agree, so the whole idea is called the **Routh–Hurwitz criterion**.)

## Building the array, one row at a time

Write the characteristic polynomial with the highest power first:
$$a_0s^n + a_1s^{n-1} + a_2s^{n-2} + \cdots + a_n = 0, \qquad a_0 > 0$$
Here $a_0, a_1, \ldots, a_n$ are the coefficients (plain numbers, or expressions in a gain $K$). The array has one row for each power of $s$, from $s^n$ down to $s^0$.

1. **Row $s^n$:** $a_0, a_2, a_4, \ldots$ (every other coefficient, starting with the first).
2. **Row $s^{n-1}$:** $a_1, a_3, a_5, \ldots$ (the ones left over). Put 0 where a row runs out.
3. **Every later row** is made from the two rows just above it. Each new number is a "cross product" of two columns, divided by the **first number of the row just above**:
$$b_1 = \frac{a_1a_2 - a_0a_3}{a_1}, \qquad b_2 = \frac{a_1a_4 - a_0a_5}{a_1}, \ \ldots$$
then, from rows $s^{n-1}$ and $s^{n-2}$:
$$c_1 = \frac{b_1a_3 - a_1b_2}{b_1}, \ \ldots$$
4. Carry on until row $s^0$. Each row is shorter than the one two rows above it.

![How the Routh array is built: the first two rows are the coefficients taken alternately; each new number is a 2 × 2 cross product of the two rows above divided by the first number of the row just above](fig:ct3-array-build)

A memory trick for the cross product: always start with the **first column**. For $b_1$, take the 2 × 2 block of columns 1 and 2: (bottom-left × top-right) is $a_1a_2$, minus (top-left × bottom-right) $a_0a_3$, all over the bottom-left $a_1$. For $b_2$ use columns 1 and 3 in the same way.

Let us test the array on a polynomial whose roots we already know, so we can see if it tells the truth.

```example Building the array for known roots
Take $(s - 1)(s + 2)(s + 3)$: roots $+1$, $-2$, $-3$, so exactly **one** root on the right. Build the Routh array and see what its first column says.
:::given $\given{(s - 1)(s + 2)(s + 3)}$
:::find the array and its first column
:::idea The array counts for you, without solving anything.
:::step Multiply the last two factors.
$(s + 2)(s + 3) = s^2 + 5s + 6$
:::step Multiply by $(s - 1)$.
$s^3 + 5s^2 + 6s - s^2 - 5s - 6 = s^3 + 4s^2 + s - 6$
:::step Row $s^3$: first and third coefficients.
$1,\ 1$
:::step Row $s^2$: second and fourth coefficients.
$4,\ -6$
:::step Row $s^1$: $b_1 = \dfrac{4\times1 - 1\times(-6)}{4}$
$\dfrac{4 + 6}{4} = \dfrac{10}{4} = 2.5$
:::step Row $s^0$: $c_1 = \dfrac{2.5\times(-6) - 4\times0}{2.5}$
$\dfrac{-15}{2.5} = -6$
:::step Read the first column from top to bottom.
$1,\ 4,\ 2.5,\ -6$: signs $+,\ +,\ +,\ -$
:::answer $\ans{\text{one sign change}}$ (from $2.5$ to $-6$), and there is exactly **one** root on the right. The array told the truth. Sense check: the last row of the array always equals the last coefficient ($-6$).
:::more **A lie detector tested on someone whose answer we know.**

**Wrong turns**
- Determinant the wrong way round: (first × fourth − second × third) needs a minus: b₁ = (a₂a₁ − a₃a₀)/a₂: "lower left × upper right first".
- Changes counted in the whole table instead of the first column.
- Row s¹ from s³ and s¹.

**For a cubic** always: b₁ = (ab − c)/a: here (4 · 1 + 6)/4 = 2.5 ✓.

**Last row = last coefficient:** always: free check ✓ −6.

**Allowed:** multiply a whole row by a positive number: avoids fractions.

**Two on the right,** e.g. (s − 1)(s − 2)(s + 4) = s³ + s² − 10s + 8: 1, 1, −18, 8: two changes ✓.

**Table's size:** order n: n + 1 rows; first two filled from the coefficients in zigzag.

**It counts, but does not say where** they are: shift the axis (example 12) for more.
:::remember **Sign changes in the first column = roots on the right.**
```

Do the same with two more polynomials whose roots we know: all three cases agree.

![Three cubics with known roots: 0, 1 and 2 roots on the right give 0, 1 and 2 sign changes in the first column](fig:ct3-sign-count)

```definition
**Routh's criterion:** the number of roots in the right half plane = the number of **sign changes** in the **first column** of the Routh array.
The system is stable **if and only if** the first column has **no sign change** (all its elements positive, with $a_0 > 0$) and no zero appears in it.
```

Now the polynomial from topic 1 that fooled the coefficient test, $s^3 + s^2 + 2s + 8$, cannot fool the array:

![Count the sign changes down the first column: each one is a right-half-plane root](fig:ct3-routh)

## Where does the rule come from?

A full proof uses complex-variable theory (the argument principle, which you will meet again in the Nyquist criterion) and is beyond GATE. But two honest pieces of reasoning explain what the array is doing.

### Piece 1: each new row is one step of long division

Split the polynomial into two halves: the terms with $s^n, s^{n-2}, \ldots$ (row 1) and the terms with $s^{n-1}, s^{n-3}, \ldots$ (row 2). For a cubic:
$$\text{row 1: } a_0s^3 + a_2s, \qquad \text{row 2: } a_1s^2 + a_3$$
To remove the leading term $a_0s^3$ of row 1, subtract $\dfrac{a_0}{a_1}s$ times row 2:
$$a_0s^3 + a_2s - \frac{a_0}{a_1}s\,(a_1s^2 + a_3) = a_0s^3 + a_2s - a_0s^3 - \frac{a_0a_3}{a_1}s = \left(a_2 - \frac{a_0a_3}{a_1}\right)s$$
The coefficient left over is
$$a_2 - \frac{a_0a_3}{a_1} = \frac{a_1a_2 - a_0a_3}{a_1} = b_1$$
which is exactly the Routh formula. So the array is nothing magic: it is **long division of one half of the polynomial by the other**, done again and again, each step removing the top term. That is why we always divide by the first number of the row above: it is the leading coefficient we are dividing by.

### Piece 2: the count changes only when a root crosses the $j\omega$ axis

Imagine slowly turning up a gain $K$ in the polynomial. The roots move smoothly, like beads sliding on wires. The number of roots on the right can change **only** when a root slides across the $j\omega$ axis. At the moment of crossing, $s = j\omega$ is a root.

Put $s = j\omega$ in the polynomial. The even-power half (row 1) gives a **real** number and the odd-power half (row 2) gives a purely **imaginary** number. For the total to be zero, **both halves must be zero at the same $\omega$**: they share a common factor. Long division of two polynomials with a common factor ends with a zero remainder, so the array produces a **row of zeros** exactly at the crossing (special case 2 below). Just before and after, that row is a small number that **passes through zero and changes sign**, adding or removing sign changes in the first column. So the sign count follows the roots as they cross: a pair crossing to the right adds two sign changes.

Let us watch it happen.

![Roots of s³ + 3s² + 2s + K = 0 as K rises: at K = 6 a pair crosses the jω axis at ± j1.41; the K axis shows the stable range 0 < K < 6](fig:ct3-k-range)

```example Watching a sign change appear
For $s^3 + 3s^2 + 2s + K = 0$, find the first column as a formula in $K$, and evaluate it at $K = 3$, $K = 6$ and $K = 9$.
:::given $\given{s^3 + 3s^2 + 2s + K = 0}$
:::find first column at three values of $K$
:::idea While K grows, one entry shrinks, becomes zero and then minus.
:::step Rows $s^3$ and $s^2$.
$1,\ 2$ and $3,\ K$
:::step Row $s^1$: $\dfrac{3\times2 - 1\times K}{3}$
$\dfrac{6 - K}{3}$
:::step Row $s^0$: $\dfrac{\frac{6 - K}{3}\times K - 3\times0}{\frac{6 - K}{3}}$
$K$
:::step $K = 3$: first column
$1,\ 3,\ 1,\ 3$: no change
:::step $K = 6$: first column
$1,\ 3,\ 0,\ 6$: a zero, the crossing moment
:::step $K = 9$: first column
$1,\ 3,\ -1,\ 9$: two changes
:::answer $\ans{(6 - K)/3 \text{ passes through zero at } K = 6}$. Below 6: no root on the right. At 6: a pair on the axis. Above 6: two roots on the right. The array and the moving roots in the picture tell the same story.
:::more **A glass filled drop by drop:** at K = 6 it is full, after that it runs over twice.

**Wrong turns**
- K = 9: −1 → "one root": **two** changes: + → − and − → +.
- 0 at K = 6 taken as unstable.

**Where are the roots?** K = 0: 0, −1, −2; K = 0.385: two meet at −0.42; K = 6: ±j1.41, −3; K = 9: 0.12 ± j1.66 and −3.24.

**From K_marginal to gain margin:** at K = 3: 6/3 = 2 = 6 dB: Routh gives the gain margin without Bode: asked often.

**Time constants instead of K:** the same trick works for any letter in the coefficients.

**Negative K:** −1: last entry negative: one change: one right root.

**The rule behind the pictures:** poles are continuous in K: they can pass to the right only across the axis: there the first column has a zero ✓.
:::remember **Zero = the limit.**
```

```remember
- Only the **signs** in the first column matter, so you may multiply or divide a whole row by a **positive** number to make the arithmetic easier.
- A root exactly on the $j\omega$ axis is **not** counted by sign changes; it shows up as a zero in the first column or a whole zero row.
- A root at the origin shows up as a missing last coefficient ($a_n = 0$): take out the factor $s$ first and test the rest.
```

## The cubic shortcut: $ab > c$

Cubics are so common that we work out their array once and for all. Take
$$s^3 + as^2 + bs + c = 0$$
with $a$, $b$, $c$ plain numbers.

- Row $s^3$: $1,\ b$
- Row $s^2$: $a,\ c$
- Row $s^1$: $\dfrac{a\times b - 1\times c}{a} = \dfrac{ab - c}{a}$
- Row $s^0$: $c$

For no sign change, all four must be positive: $a > 0$, $c > 0$, and $\dfrac{ab - c}{a} > 0$, which (since $a > 0$) means $ab > c$. That also forces $b > 0$.

**The marginal case.** When $ab = c$, the $s^1$ row is zero. The crossing pair is found from the row above it, row $s^2$, read as a polynomial (the **auxiliary equation**, special case 2):
$$as^2 + c = 0 \ \Rightarrow\ s^2 = -\frac{c}{a}$$
But at this moment $c = ab$, so $\dfrac{c}{a} = b$ and $s^2 = -b$, giving $s = \pm j\sqrt b$. The system oscillates at $\omega = \sqrt b$.

```formula
For $s^3 + as^2 + bs + c = 0$ (all of $a, b, c > 0$):
$$\text{Stable} \iff ab > c, \qquad \text{marginal when } ab = c, \text{ oscillating at } \omega = \sqrt b$$
If the $s^3$ coefficient is not 1: for $a_0s^3 + a_1s^2 + a_2s + a_3$ the condition is $a_1a_2 > a_0a_3$ ("inner product > outer product").
```

```example Range of K
Find the range of $K$ for which all roots of $s^3 + 3s^2 + 2s + K = 0$ are in the left half.
:::given $\given{a = 3,\ b = 2,\ c = K}$
:::find range of $K$
:::idea For a cubic no table is needed.
:::step Cubic rule $\fx{ab > c}$
$3\times2 > K$, so $K < 6$
:::step And the last coefficient must be positive.
$K > 0$
:::answer $\ans{0 < K < 6}$. At $K = 6$ the roots are $\pm j\sqrt2 = \pm j1.41$ and $-3$ (as in the picture above).
:::more **The inner two must be stronger than the outer two.**

**Wrong turns**
- K > 6.
- K = 6 included: "stable" means strictly <.
- Only K < 6: K = −1 also fulfils this.

**If the first coefficient is not 1:** a₃s³ + a₂s² + a₁s + a₀: a₂a₁ > a₃a₀: product of the inner > product of the outer: safest form.

**In 10 seconds:** 3 · 2 = 6.

**At the border** roots: s² = −b ✓ and −a.

**In terms of the loop:** K/(s(s + 1)(s + 2)): general: K/(s(s + p)(s + q)): limit pq(p + q): 1 · 2 · 3 = 6 ✓: worth remembering.

**Shifted wish:** all roots left of −0.2? K < 6 becomes smaller: (z − 0.2): z³ + 2.4z² + 0.92z + K − 0.288: 2.208 > K − 0.288: K < 2.5.

**Cubic rule** covers 80% of GATE's Routh questions.
:::remember **ab > c, and all positive.**
```

```example From an open-loop transfer function
The loop gain is $GH = \dfrac{K}{s(s + 2)(s + 4)}$. Find the $K$ at which the system just becomes unstable, and the frequency of oscillation there.
:::given $\given{GH = \dfrac{K}{s(s + 2)(s + 4)}}$
:::find $K_{\text{marginal}}$ and $\omega$
:::idea First the characteristic equation, then ab = c.
:::step Characteristic equation $1 + GH = 0$: multiply out the denominator.
$s(s + 2)(s + 4) = s(s^2 + 6s + 8) = s^3 + 6s^2 + 8s$
:::step Add $K$.
$s^3 + 6s^2 + 8s + K = 0$
:::step Marginal: $ab = c$
$6\times8 = K$, so $K = 48$
:::step Frequency: $\fx{\omega = \sqrt b}$
$\omega = \sqrt8 = 2.83\ \text{rad/s}$
:::answer $\ans{K = 48,\ \omega = 2.83\ \text{rad/s}}$. Check: $(s + 6)(s^2 + 8) = s^3 + 6s^2 + 8s + 48$ ✓.
:::more **A singer turning up her own microphone:** at one gain it begins to howl, at a definite tone.

**Wrong turns**
- K = 6 or 8.
- ω = √48 or 8.
- Hz: 0.45.

**By the pq(p + q) rule:** 2 · 4 · 6 = 48 ✓; ω = √(pq) = √8 ✓.

**By phase:** at ω: −90 − tan⁻¹(ω/2) − tan⁻¹(ω/4) = −180: 54.7 + 35.3 = 90 ✓: the same point as in Bode/Nyquist: phase crossover.

**Ziegler-Nichols:** K_u = 48, T_u = 2π/2.83 = 2.22 s: PID: K_p = 0.6 · 48 = 28.8, T_i = 1.11, T_d = 0.28: this example is step one of controller tuning in industry.

**If H = 1/(0.1s + 1)** is added: fourth order: build the table.

**With K = 10:** gain margin 4.8 = 13.6 dB; K_v = 10/8 = 1.25: error 0.8: more accuracy costs margin.
:::remember **K = ab, ω = √b.**
```

```example Coefficients depending on K
For $s^3 + Ks^2 + (K + 2)s + 3 = 0$, find the condition for stability.
:::given $\given{a = K,\ b = K + 2,\ c = 3}$
:::find condition on $K$
:::idea The rule makes an inequality in K. Then remember that each coefficient must be plus.
:::step Cubic rule $ab > c$.
$K(K + 2) > 3$
:::step Multiply out and bring 3 across.
$K^2 + 2K - 3 > 0$
:::step Factor.
$(K + 3)(K - 1) > 0$
:::step This holds for $K > 1$ or $K < -3$; but $a = K$ must be positive.
$K > 1$
:::answer $\ans{K > 1}$. Check at $K = 2$: $s^3 + 2s^2 + 4s + 3$, and $2\times4 = 8 > 3$ ✓.
:::more **Two doors with different locks:** both keys are needed.

**Wrong turns**
- K < −3 also given.
- K > 1 or K > −2.
- (K + 3)(K − 1) > 0 → −3 < K < 1: inside instead of outside.

**All conditions:** K > 0, K + 2 > 0, 3 > 0, K(K + 2) > 3: the strongest wins: 1.

**At K = 1:** s³ + s² + 3s + 3 = (s² + 3)(s + 1): ω = √3 ✓ = √b.

**More gain is better here:** because K sits at s² and s: it brings damping: system with velocity and acceleration feedback.

**Plot in your mind:** parabola K² + 2K − 3: zero at 1 and −3.

**Two letters** (K and a): the border is a curve in the K-a plane: GATE asks "which region": same rule, then test one point of each region.

**Always test one value inside** (K = 2 ✓) and one outside (0.5: 1.25 < 3 ✗).
:::remember **Keep only the positive range.**
```

## A fourth-order example: the full array

For order 4 and above there is no one-line shortcut; build the array.

```example Full Routh array
Find the range of $k$ for which $s^4 + 3s^3 + 3s^2 + s + k = 0$ is stable, and the oscillation frequency at the limit.
:::given $\given{s^4 + 3s^3 + 3s^2 + s + k = 0}$
:::find range of $k$, and $\omega$ at the limit
:::idea From the fourth order on one must build the table.
:::step Row $s^4$: first, third, fifth coefficients.
$1,\ 3,\ k$
:::step Row $s^3$: second and fourth.
$3,\ 1$
:::step Row $s^2$, first entry: $\dfrac{3\times3 - 1\times1}{3}$
$\dfrac{9 - 1}{3} = \dfrac83$
:::step Row $s^2$, second entry: $\dfrac{3\times k - 1\times0}{3}$
$k$
:::step Row $s^1$: $\dfrac{\frac83\times1 - 3\times k}{\frac83}$
$1 - \dfrac{3k\times3}{8} = 1 - \dfrac{9k}{8}$
:::step Row $s^0$.
$k$
:::step First column positive.
$1 - \dfrac{9k}{8} > 0$ gives $k < \dfrac89$; and $k > 0$
:::step At $k = \dfrac89$ the $s^1$ row is zero: auxiliary equation from row $s^2$.
$\dfrac83s^2 + \dfrac89 = 0$
:::step Solve.
$s^2 = -\dfrac{8}{9}\times\dfrac{3}{8} = -\dfrac13$, so $\omega = \dfrac{1}{\sqrt3} = 0.577\ \text{rad/s}$
:::answer $\ans{0 < k < \tfrac89,\ \omega = 0.577\ \text{rad/s at the limit}}$. Check: at $s^2 = -\tfrac13$, $s^4 + 3s^2 + \tfrac89 = \tfrac19 - 1 + \tfrac89 = 0$ ✓.
:::more **A longer staircase:** one more step, the same rule.

**Wrong turns**
- k/8 in place of 9k/8.
- Range up to 9/8.
- Auxiliary equation from s¹ row.
- Cubic rule used on the first four numbers.

**Quartic formula:** s⁴ + as³ + bs² + cs + d: stable if abc > c² + a²d: 9 > 1 + 9k: k < 8/9 ✓: learn this line: replaces the table for quartics.

**ω² = c/a** = 1/3 ✓: also always true for the quartic at the limit.

**The other two roots at the limit:** (s² + ⅓)(s² + 3s + 8/3): −1.5 ± j0.65 ✓ sum −3.

**From these two formulas** a quartic question takes 30 seconds.

**Table way remains necessary** when the number of right-half roots is asked.

**Quintic:** table.

**Sense:** k small, since three poles are slow.
:::remember **Limit: s¹ row zero; ω from the s² row.**
```

## Range of K and the frequency of sustained oscillation

Most exam questions are of this kind: a gain $K$ sits in the characteristic equation, and we want the values of $K$ that keep the system stable. The picture of the moving roots tells us what to expect: at small $K$ the roots are near the open-loop poles (on the left); as $K$ grows, some branch may move to the right and cross the axis at one special value, $K_{\text{marginal}}$.

```formula
**Recipe for the range of $K$:**
1. Write the characteristic equation $1 + G(s)H(s) = 0$ as a polynomial.
2. Build the Routh array with $K$ in it.
3. Make every first-column entry $> 0$; each gives an inequality in $K$. The range is where **all** of them hold.
**Frequency of sustained oscillation:** put $K = K_{\text{marginal}}$ (the $K$ that makes a row zero), form the **auxiliary equation** $A(s) = 0$ from the row just above the zero row, and solve: its roots are $\pm j\omega$.
```

```example A quartic with K
Unity feedback, $G(s) = \dfrac{K}{s(s + 1)(s + 2)(s + 3)}$. Find the range of $K$ for stability and the frequency of oscillation at the limit.
:::given $\given{G(s) = \dfrac{K}{s(s + 1)(s + 2)(s + 3)}}$
:::find range of $K$, $\omega$
:::idea The same way. Multiply out carefully first.
:::step Denominator: $(s + 1)(s + 2) = s^2 + 3s + 2$; $s(s + 3) = s^2 + 3s$.
$(s^2 + 3s)(s^2 + 3s + 2) = s^4 + 3s^3 + 2s^2 + 3s^3 + 9s^2 + 6s$
:::step Collect, then add $K$.
$s^4 + 6s^3 + 11s^2 + 6s + K = 0$
:::step Rows $s^4$ and $s^3$.
$1,\ 11,\ K$ and $6,\ 6$
:::step Row $s^2$: $\dfrac{6\times11 - 1\times6}{6}$ and $\dfrac{6\times K - 1\times0}{6}$
$\dfrac{60}{6} = 10$ and $K$
:::step Row $s^1$: $\dfrac{10\times6 - 6\times K}{10}$
$\dfrac{60 - 6K}{10} = 6 - 0.6K$
:::step Row $s^0$.
$K$
:::step Conditions: $6 - 0.6K > 0$ and $K > 0$.
$0 < K < 10$
:::step At $K = 10$: auxiliary equation from row $s^2$.
$10s^2 + 10 = 0$, so $s = \pm j1$
:::answer $\ans{0 < K < 10,\ \omega = 1\ \text{rad/s}}$. Check: at $s = j$, $s^4 + 6s^3 + 11s^2 + 6s + 10 = 1 - 6j - 11 + 6j + 10 = 0$ ✓.
:::more **The more poles, the lower the ceiling for K.**

**Wrong turns**
- Multiplying: 11 is not guessed: it is the sum of pairs 2 + 3 + 6 = 11 ✓; 6 = 1·2·3 ✓.
- K < 6: from the last multiplication.
- ω from 11.

**Quartic formula:** abc = 6 · 11 · 6 = 396 > 36 + 36K: K < 10 ✓; ω² = c/a = 1 ✓: seconds.

**Compare:** without the pole at −3: K/(s(s + 1)(s + 2)) limit 6: as K/((s + 3)): at low frequency K/3: so 10/3 = 3.33 in comparable gain: the additional pole halves the allowed gain.

**Rest of the factoring:** (s² + 1)(s² + 6s + 10) ✓ roots −3 ± j1.

**Phase check at ω = 1:** 90 + 45 + 26.6 + 18.4 = 180 ✓ beautiful.

**K_v at the limit:** 10/6 = 1.67: ramp error at least 0.6: so this loop can never be accurate without a compensator.
:::remember **Auxiliary: a s² + K = 0.**
```

```example Oscillation frequency given, find the gain
A unity feedback system has $G(s) = \dfrac{K(s + 1)}{s^3 + as^2 + 2s + 1}$ and oscillates at 2 rad/s. Find $K$ and $a$.
:::given $\given{G(s) = \dfrac{K(s + 1)}{s^3 + as^2 + 2s + 1}}$, $\given{\omega = 2\ \text{rad/s}}$
:::find $K$ and $a$
:::idea At the limit a cubic is (s² + ω²)(s + a).
:::step Characteristic equation: $s^3 + as^2 + 2s + 1 + K(s + 1) = 0$; collect powers.
$s^3 + as^2 + (2 + K)s + (1 + K) = 0$
:::step It is a cubic with $b = 2 + K$. Oscillation frequency $\fx{\omega^2 = b}$.
$2 + K = 2^2 = 4$, so $K = 2$
:::step Marginal condition $ab = c$.
$a(2 + K) = 1 + K$, so $4a = 3$
:::step Solve.
$a = 0.75$
:::answer $\ans{K = 2,\ a = 0.75}$. Check: $s^3 + 0.75s^2 + 4s + 3 = (s^2 + 4)(s + 0.75)$ ✓, roots $\pm j2$.
:::more **From the tone of the howl back to the amplifier's setting.**

**Wrong turns**
- ω² = 2: K forgotten in b.
- a = 3/2.
- s = j2 put in, real and imaginary mixed: real: −4a + 1 + K = 0; imaginary: −8 + (2 + K)2 = 0: K = 2, a = ¾ ✓: second way: always works, for every order.

**A GATE classic** (asked in several years with other numbers): do it twice and it stays.

**Quick form:** (s² + ω²)(s + a): coefficients a, ω², aω²: compare: 2 + K = 4, 1 + K = 4a ✓.

**Third root:** −0.75.

**If K rises above 2:** a(2 + K) > 1 + K? 0.75 · 5 = 3.75 < 4: unstable ✓; K = 1: 2.25 > 2: stable.

**For which a is it stable for all K > 0?** a ≥ 1.

**In hertz:** 0.32.
:::remember **b = ω², c = ab.** Compare terms.
```

## Special case 1: a zero in the first column

Sometimes a first-column entry comes out zero while the rest of its row is not zero. The next row would need a division by that zero, so the array cannot go on.

**Why it happens.** The coefficients are in a delicate balance; a tiny change in any of them would make that entry a small number instead of zero.

**What we do.** Replace the zero by a tiny positive number $\varepsilon$ (epsilon), finish the array, then look at the signs as $\varepsilon \to 0$.

**Why that is allowed.** Using $\varepsilon$ is like changing the polynomial by a hair. The roots move only a hair. A root that is clearly on the left or clearly on the right cannot jump across the axis for a hair's change, so the count of right-half roots is the same as for the original polynomial. The answer comes out the same if you take $\varepsilon$ slightly negative instead. (This reasoning needs no root exactly on the axis; roots on the axis normally show up as a whole zero row, special case 2.)

```example Epsilon in the first column
How many roots of $s^4 + s^3 + 2s^2 + 2s + 3 = 0$ are in the right half?
:::given $\given{s^4 + s^3 + 2s^2 + 2s + 3 = 0}$
:::find number of right-half roots
:::idea One zero in the first column: write a tiny number and go on.
:::step Rows $s^4$ and $s^3$.
$1,\ 2,\ 3$ and $1,\ 2$
:::step Row $s^2$: $\dfrac{1\times2 - 1\times2}{1}$ and $\dfrac{1\times3 - 1\times0}{1}$
$0$ and $3$: a zero in the first column, the rest not zero
:::step Replace the 0 by $\varepsilon$.
row $s^2$: $\varepsilon,\ 3$
:::step Row $s^1$: $\dfrac{\varepsilon\times2 - 1\times3}{\varepsilon}$
$2 - \dfrac{3}{\varepsilon}$
:::step For small $\varepsilon$ (try $\varepsilon = 0.01$): $2 - 300$
$-298$: a large negative number
:::step Row $s^0$.
$3$
:::step First column.
$1,\ 1,\ \varepsilon,\ -298,\ 3$: signs $+,\ +,\ +,\ -,\ +$
:::answer $\ans{2 \text{ sign changes: two roots on the right}}$ (they are $0.41 \pm j1.29$). With $\varepsilon = -0.01$ instead: $1, 1, -, +302, 3$, again two changes ✓.
:::more **A division by nothing avoided:** put a crumb in the empty place.

**Wrong turns**
- "0 in the first column = marginal": only if the **whole row** is zero.
- ε → 0 put in at once: −∞: fine, the sign is all we need.
- Number of changes 1: + → − → +.

**Other tricks:** replace s by 1/s: 3s⁴ + 2s³ + 2s² + s + 1: coefficients reversed: 3, 2, 0.5, −3, 1: two changes ✓ no ε: neat. Or multiply by (s + 1).

**By the quartic formula:** abc = 1 · 2 · 2 = 4 > c² + a²d = 4 + 3 = 7? No: unstable ✓; as d > 0 the number is even: 2 (or 4; sum of roots −1 → not 4) ✓.

**When does such a zero occur?** ab = c in the first three: 1 · 2 = 2: designed by the examiner.

**Never stable** if a zero in the first column appears with a non-zero rest ✓ rule.
:::remember **ε small and plus, then count the signs.**
```

A second way, useful as a check: multiply the polynomial by $(s + 1)$. This only adds a root at $-1$ (on the left), so the right-half count is unchanged, and usually the zero disappears. Here $(s^4 + s^3 + 2s^2 + 2s + 3)(s + 1) = s^5 + 2s^4 + 3s^3 + 4s^2 + 5s + 3$, whose first column is $1, 2, 1, -3, 4.5, 3$: two changes again.

## Special case 2: a whole row of zeros

Sometimes a **complete row** becomes zero. We saw why in "Piece 2": the long division ended early, because the two halves of the polynomial share a common factor. That common factor is the row just above the zero row, read as a polynomial. It is called the **auxiliary polynomial** $A(s)$, and it divides the characteristic polynomial exactly.

**What its roots look like.** The row above a zero row always holds alternate powers, for example $as^2 + c$ or $as^4 + bs^2 + c$: only even powers of $s$. Replacing $s$ by $-s$ does not change such a polynomial, so **if $s_0$ is a root, $-s_0$ is also a root**. The roots come in pairs that are mirror images **through the origin**:

![The roots of the auxiliary polynomial are symmetric about the origin: a ± jω pair, a ± σ real pair, or a quadruplet ± σ ± jω](fig:ct3-symmetric)

- a pair $\pm j\omega$ on the axis (the usual case: sustained oscillation at $\omega$),
- a real pair $\pm\sigma$ (one of them on the right),
- a quadruplet $\pm\sigma \pm j\omega$ (two of them on the right).

**How to continue.**
1. Form $A(s)$ from the row above the zero row.
2. Replace the zero row by the coefficients of $\dfrac{dA}{ds}$.
3. Finish the array and count sign changes as usual: they give the right-half roots of the **whole** polynomial.
4. Solve $A(s) = 0$ for the symmetric roots themselves.

**Why the derivative?** We need some non-zero row to go on, and it must belong to the same "family" as $A(s)$. $\dfrac{dA}{ds}$ has exactly the right shape (one power lower, alternate powers), and it can be shown that using it keeps the sign count correct. The proof is beyond GATE; take it as the rule, and see it work in the examples below.

```example Zero row with a ± jω pair
Analyse $s^3 + 3s^2 + 4s + 12 = 0$.
:::given $\given{s^3 + 3s^2 + 4s + 12 = 0}$
:::find right-half roots, axis roots
:::idea A whole row of zeros tells of mirror roots.
:::step Rows $s^3$ and $s^2$.
$1,\ 4$ and $3,\ 12$
:::step Row $s^1$: $\dfrac{3\times4 - 1\times12}{3}$
$\dfrac{12 - 12}{3} = 0$: the whole row is zero
:::step Auxiliary polynomial from row $s^2$.
$A(s) = 3s^2 + 12$
:::step Derivative.
$\dfrac{dA}{ds} = 6s$, so the new row $s^1$ is $6$
:::step Row $s^0$: $\dfrac{6\times12 - 3\times0}{6}$
$12$
:::step First column.
$1,\ 3,\ 6,\ 12$: no sign change
:::step Roots of $A(s) = 0$.
$3s^2 = -12$, so $s^2 = -4$, $s = \pm j2$
:::answer $\ans{\text{no root on the right; } \pm j2 \text{ on the axis; marginally stable}}$, oscillating at 2 rad/s. The third root: $(s^2 + 4)(s + 3)$ gives $-3$ ✓. Cubic check: $ab = 3\times4 = 12 = c$, marginal, $\omega = \sqrt4 = 2$ ✓.
:::more **A row of zeros is a message:** "there are mirror twins".

**Wrong turns**
- ε for the whole row.
- Derivative taken as 6s²: it is 6s.
- "Unstable".
- Auxiliary from the row **above** the zeros.

**Factoring by pairs:** s²(s + 3) + 4(s + 3) ✓: for a cubic quicker.

**What are mirror twins?** ±jω, ±σ, or four: ±σ ± jω: all symmetrical about the origin: A(s) contains only even powers: divides the polynomial.

**Marginal only** if (1) no sign change afterwards, (2) the roots on the axis are single. Double: s⁴ + 2s² + 1: rows of zeros twice: unstable!

**Use as a design tool:** at K_marginal: row zero → A(s) → frequency.

**Order of A(s)** = number of twins: 2 here.

**Rest polynomial:** divide: s + 3.
:::remember **Derivative of the row above; its roots lie on the axis.**
```

```example Zero row with a real pair ± σ
How many roots of $s^4 + 5s^3 + 5s^2 - 5s - 6 = 0$ are on the right?
:::given $\given{s^4 + 5s^3 + 5s^2 - 5s - 6 = 0}$
:::find number of right-half roots
:::idea Mirror roots can also be ±σ on the real axis. Then one is on the right.
:::step Rows $s^4$ and $s^3$.
$1,\ 5,\ -6$ and $5,\ -5$
:::step Row $s^2$: $\dfrac{5\times5 - 1\times(-5)}{5}$ and $\dfrac{5\times(-6) - 1\times0}{5}$
$\dfrac{30}{5} = 6$ and $-6$
:::step Row $s^1$: $\dfrac{6\times(-5) - 5\times(-6)}{6}$
$\dfrac{-30 + 30}{6} = 0$: a zero row
:::step Auxiliary polynomial and its derivative.
$A(s) = 6s^2 - 6$, $\dfrac{dA}{ds} = 12s$: new row $s^1$ is $12$
:::step Row $s^0$: $\dfrac{12\times(-6) - 6\times0}{12}$
$-6$
:::step First column.
$1,\ 5,\ 6,\ 12,\ -6$: one sign change
:::step Roots of $A(s) = 0$.
$s^2 = 1$, so $s = \pm1$
:::answer $\ans{\text{one root on the right}}$ (it is $+1$, from the pair $\pm1$). Indeed the polynomial is $(s^2 - 1)(s + 2)(s + 3)$.
:::more **Twins on the street, not on the axis:** one lives in the good part, one in the bad part.

**Wrong turns**
- "Zero row: marginal, ω = 1".
- −6 at the end not seen: constant negative → odd number of right roots → at least one ✓ at the first glance: unstable without table.
- 6s² − 6 → s² = −1.

**Test s = 1:** 1 + 5 + 5 − 5 − 6 = 0 ✓: always try ±1 first: sum of the coefficients zero → root 1.

**Difference to example 10:** sign inside A(s): 3s² + 12: axis; 6s² − 6: real.

**A(s) of fourth order,** e.g. s⁴ + 5s² + 4: two pairs on the axis; s⁴ − 3s² − 4: one pair on the axis, one real pair.

**After the zero row** the sign changes counted below belong to A(s) itself: one change: one right root of A ✓.

**The answer "how many on the axis?":** 0.
:::remember **Zero row: solve A(s) = 0, do not guess ±jω.**
```

```watchout
- A zero row means **symmetric roots**, usually $\pm j\omega$ (the standard answer "imaginary roots"). It does **not** mean a single root at the origin; that shows up as a missing last coefficient.
- With a zero row and **no** sign change, the system is **marginally stable** (if the axis roots are not repeated), not stable.
- Special case 1 ($\varepsilon$): only the first entry is zero. Special case 2 (auxiliary): the **whole** row is zero. Do not mix up the two remedies.
```

## Relative stability: is every root left of $s = -\sigma$?

Topic 1 said that a system is "more strongly" stable when all its poles are well to the left, say left of the line $s = -\sigma$. Routh only checks the $j\omega$ axis. So we **move the axis**: put
$$s = z - \sigma$$
In the new variable $z$, the line $s = -\sigma$ becomes $z = 0$, the new imaginary axis. Write the polynomial in $z$ and run Routh on it. No sign change means every root is to the left of $s = -\sigma$.

![Shifting the axis: with s = z − 0.5 the line s = −0.5 becomes the new jω axis, and Routh in z checks whether every root lies to its left](fig:ct3-shift)

```example Are all roots left of s = −0.5?
Check whether all roots of $s^3 + 6s^2 + 11s + 6 = 0$ lie to the left of $s = -0.5$.
:::given $\given{s^3 + 6s^2 + 11s + 6 = 0}$, $\given{\sigma = 0.5}$
:::find yes or no
:::idea Move the axis to the line and test again.
:::step Put $s = z - 0.5$. First term: $(z - 0.5)^3$
$z^3 - 1.5z^2 + 0.75z - 0.125$
:::step $6(z - 0.5)^2 = 6(z^2 - z + 0.25)$
$6z^2 - 6z + 1.5$
:::step $11(z - 0.5)$
$11z - 5.5$
:::step Add everything and the constant 6: the $z^2$ terms.
$-1.5 + 6 = 4.5$
:::step The $z$ terms.
$0.75 - 6 + 11 = 5.75$
:::step The constants.
$-0.125 + 1.5 - 5.5 + 6 = 1.875$
:::step New polynomial; use the cubic rule $\fx{ab > c}$.
$z^3 + 4.5z^2 + 5.75z + 1.875$: $4.5\times5.75 = 25.9 > 1.875$
:::answer $\ans{\text{yes, all roots are left of } s = -0.5}$ (all coefficients positive and $ab > c$). Check: the roots are $-1, -2, -3$, that is $z = -0.5, -1.5, -2.5$ ✓.
:::more **A stricter exam:** not only "left of the axis" but "at least half a metre left".

**Wrong turns**
- s = z + 0.5: wrong direction.
- Constant term: put s = −0.5 in: −0.125 + 1.5 − 5.5 + 6 = 1.875 ✓ quick check.

**Quicker shift by Horner** (synthetic division by −0.5 three times): 1, 6, 11, 6 → 1, 5.5, 8.25, 1.875; → 1, 5, 5.75; → 1, 4.5 ✓: all coefficients in half a minute.

**What does it guarantee?** Settling time under 4/0.5 = 8 s.

**How far can one go?** Up to σ = 1: at σ = 1 constant term 0: root on the new axis.

**For the design:** range of K with settling < 4 s (σ = 1): shift by 1, then cubic rule: a typical 2-mark question: K/(s(s + 3)(s + 6)) say.

**If coefficients of z become negative:** at least one root lies right of the line.
:::remember **s = z − σ, then Routh in z.**
```

## How the exam asks it

```remember
- First two rows: coefficients taken alternately. Each new entry: 2 × 2 cross product of the two rows above, divided by the first entry of the row just above.
- Sign changes in the first column = number of right-half roots. Stable iff no sign change.
- Why it works: each row is a step of long division; the count changes only when roots cross the $j\omega$ axis.
- Cubic $s^3 + as^2 + bs + c$: stable iff all positive and $ab > c$; marginal at $ab = c$ with $\omega = \sqrt b$.
- Range of $K$: every first-column entry $> 0$. $K_{\text{marginal}}$ makes a row zero; the auxiliary equation from the row above gives $\pm j\omega$.
- Zero in first column only → replace by $\varepsilon$. Whole zero row → auxiliary polynomial $A(s)$ (symmetric roots, usually $\pm j\omega$), replace the row by $dA/ds$.
- Relative stability: put $s = z - \sigma$ and run Routh in $z$.
```

```watchout
- Use the cubic shortcut only for cubics; quartics need the full array.
- Divide by the first element of the **row just above**, not by the element you are computing.
- Do not forget the condition on the last entry (usually $K > 0$).
- Sign changes count right-half roots only; roots on the axis are found from the auxiliary equation.
```

**Typical GATE-style question:** For $s^3 + 3s^2 + 2s + K = 0$, the range of $K$ for stability is (A) $K > 0$ (B) $0 < K < 6$ (C) $0 < K < 2$ (D) $K > 6$. Answer: (B), from $3\times2 > K$ and $K > 0$.
