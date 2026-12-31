## Coming back to time

After solving a problem in $s$, we need the answer as a time signal $f(t)$ again. This is the **inverse Laplace transform**, written $f(t) = \mathcal L^{-1}\{F(s)\}$.

There is a formula for it (an integral along a vertical line in the s-plane), but it needs complex-variable theory that is beyond GATE, and nobody uses it in practice. We use a far easier route, which works because **each right-sided signal has exactly one transform, and each transform (with its ROC) has exactly one signal**. So if we can write $F(s)$ as a sum of pieces that are already in our table, we can read the answer off the table, piece by piece.

The method has two steps:

1. Break $F(s)$ into simple fractions, one for each pole (**partial fractions**).
2. Read each fraction from the table of lesson 1.

![Partial fractions split 2/((s+1)(s+3)) into 1/(s+1) and -1/(s+3); in time these are e^(-t) and -e^(-3t), and their sum is the answer](fig:ss5-pf-split)

It is the prism idea again: one complicated fraction is split into "pure colours", one simple term per pole, and each pure colour is a signal we already know.

## Before splitting: is the fraction proper?

Almost every $F(s)$ in this chapter is a **ratio of two polynomials**, $F(s) = \dfrac{N(s)}{D(s)}$. $N$ is the numerator, $D$ the denominator. The **degree** of a polynomial is its highest power of $s$: $3s^2 + 5$ has degree 2.

```definition
- $F(s)$ is **proper** if degree of $N$ < degree of $D$. Partial fractions work only on proper fractions.
- If degree of $N$ ≥ degree of $D$, first **divide** (long division) to pull out a polynomial part. A constant $k$ left over is $k\,\delta(t)$, an impulse at $t = 0$.
- The **poles** are the roots of $D(s) = 0$; the **zeros** are the roots of $N(s) = 0$.
```

```example An improper fraction: divide first
:::given
$F(s) = \dfrac{s^2 + 4s + 5}{s^2 + 3s + 2}$.
:::find
$f(t)$.
:::idea If the top is as heavy as the bottom, first take out the whole part, as with 7/3 = 2 + 1/3.
:::step Degrees are equal (2 and 2), so divide. The top contains the bottom once
$s^2 + 4s + 5 = 1\cdot(s^2 + 3s + 2) + (s + 3)$
:::step So
$F(s) = 1 + \dfrac{s+3}{s^2+3s+2}$
:::step Factor the bottom: two numbers that multiply to 2 and add to 3 are 1 and 2
$s^2 + 3s + 2 = (s+1)(s+2)$
:::step Split the proper part (cover-up, explained just below): at $s = -1$, $\dfrac{-1+3}{-1+2}$
$2$
:::step At $s = -2$, $\dfrac{-2+3}{-2+1}$
$-1$
:::step Read from the table: $1 \to \delta(t)$, $\dfrac{2}{s+1} \to 2e^{-t}$, $\dfrac{-1}{s+2} \to -e^{-2t}$
$\delta(t) + 2e^{-t} - e^{-2t}$
:::answer
$f(t) = \delta(t) + (2e^{-t} - e^{-2t})u(t)$. Equal degrees always mean an impulse at $t = 0$.
:::more **Seven slices for three children:** two each, and one slice is left to be cut.

**Wrong turns**
- Cover-up at once: 2e^(−t) − e^(−2t) without δ.
- Division wrong: rest s + 3: 5 − 2 = 3, 4 − 3 = 1 ✓.
- δ taken as 1.

**Test at s = 0:** F(0) = 2.5; 1 + 2 − ½ = 2.5 ✓. This test at one easy value finds nearly every slip.

**In circuits:** equal degrees = at high frequency something passes directly: resistor path; δ in the current when a capacitor is hung on an ideal source.

**If the top is of higher degree:** a derivative of δ appears.

**Shortcut:** for equal degrees the cover-up values are right also with the **original** top: at −1: (1 − 4 + 5)/1 = 2 ✓: so only add the leading ratio as δ ✓ saves the division.
:::remember **Equal degrees → a δ(t).**
```

## Case 1: distinct real poles, and the cover-up method

If the denominator splits into different factors $(s - p_1)(s - p_2)\cdots$, then

$$F(s) = \frac{N(s)}{(s - p_1)(s - p_2)\cdots} = \frac{A_1}{s - p_1} + \frac{A_2}{s - p_2} + \cdots$$

and each term $\dfrac{A_k}{s - p_k}$ is $A_k e^{p_k t}$ in time. We only need the numbers $A_k$ (called **residues**).

**Why the cover-up method works.** Take $F(s) = \dfrac{2}{(s+1)(s+3)} = \dfrac{A}{s+1} + \dfrac{B}{s+3}$. Multiply both sides by $(s + 1)$:

$$\frac{2}{s+3} = A + B\,\frac{s+1}{s+3}$$

Now put $s = -1$. The $B$ term has the factor $(s + 1) = 0$, so it **vanishes**, and only $A$ is left: $A = \dfrac{2}{-1 + 3} = 1$. Look at what we did to the left side: we just **removed (covered) the factor $(s + 1)$** from $F(s)$ and put $s = -1$ in what was left.

![The cover-up method: hide the factor of the pole you want, then put s equal to that pole in what remains](fig:ss5-coverup)

```definition
**Cover-up rule** (for a simple, non-repeated pole $p_k$):
$$A_k = \Big[(s - p_k)\,F(s)\Big]_{s = p_k}$$
In words: cover the factor $(s - p_k)$ in $F(s)$ and put $s = p_k$ in what is left. Every other term dies there.
```

```example Two real poles
:::given
$F(s) = \dfrac{2}{(s+1)(s+3)}$.
:::find
$f(t)$.
:::idea Break it into simple pieces that are in the table. Cover one factor and put in its root.
:::step Cover $(s+1)$, put $s = -1$
$A = \dfrac{2}{-1+3} = 1$
:::step Cover $(s+3)$, put $s = -3$
$B = \dfrac{2}{-3+1} = -1$
:::step Fractions
$\dfrac{1}{s+1} - \dfrac{1}{s+3}$
:::step Table
$e^{-t} - e^{-3t}$
:::answer
$f(t) = e^{-t} - e^{-3t}$ for $t \ge 0$. Check: $f(0) = 1 - 1 = 0$ ✓ (the denominator is 2 degrees above the numerator, and lesson 4 shows such signals start at 0).
:::more **Two instruments in one tone:** cover one ear, then the other.

**Wrong turns**
- Both +1.
- 2(e^(−t) − e^(−3t)).
- Put in s = +1.

**Rule for top = number:** the two values are ± k/(p₂ − p₁) = 2/2 ✓.

**Start slope:** s²F → 2 ✓ = −1 + 3.

**Peak:** ln 3/2 = 0.55 s: 0.385.

**Area:** F(0) = ⅔ = 1 − ⅓ ✓.

**Which pole rules later?** −1: the slower: after 1.5 s the other is only 2% ✓ "dominant".

**With s on top:** 2s/((s + 1)(s + 3)): −1, +3: −e^(−t) + 3e^(−3t): starts at 2 ✓.

**Overdamped RLC current** has just this form.
:::remember **Cover-up: hide (s + p), put s = −p in the rest.**
```

```example A pole at the origin
:::given
$F(s) = \dfrac{1}{s(s+1)}$.
:::find
$f(t)$.
:::idea A pole at 0 is the steady part.
:::step Cover $s$, put $s = 0$
$A = \dfrac{1}{0+1} = 1$
:::step Cover $(s+1)$, put $s = -1$
$B = \dfrac{1}{-1} = -1$
:::step Fractions
$\dfrac1s - \dfrac{1}{s+1}$
:::answer
$f(t) = 1 - e^{-t}$: it starts at 0 and rises to 1. (The same pair we met as "the area under $e^{-t}$" in lesson 2.)
:::more **The seat at the origin is for the guest who stays.**

**Wrong turns**
- 1 + e^(−t).
- u(t) forgotten.
- Pole at 0 overlooked.

**Everyday name:** charging capacitor: 63% at 1 s ✓.

**General:** 1/(s(s + a)) → (1 − e^(−at))/a: with a = 5: 0.2(1 − e^(−5t)) ✓ the most used pair of all circuit problems: V/(s(sL + R)) → (V/R)(1 − e^(−Rt/L)).

**Ends:** f(0) = 0 (gap 2), f(∞) = 1 ✓.

**With initial value:** next lesson's charged system.

**With 1/(s(s + 1)²):** 1 − e^(−t) − te^(−t): critically damped step.

**Recognise backwards:** any curve that rises to a steady value has a pole at 0.
:::remember **1/s(s + 1) → 1 − e^(−t).**
```

```example Three poles
:::given
$F(s) = \dfrac{s+5}{s(s+1)(s+2)}$.
:::find
$f(t)$.
:::idea The same with three.
:::step Cover $s$, put $s = 0$: $\dfrac{0+5}{(0+1)(0+2)}$
$A = \dfrac52 = 2.5$
:::step Cover $(s+1)$, put $s = -1$: $\dfrac{-1+5}{(-1)(-1+2)} = \dfrac{4}{-1}$
$B = -4$
:::step Cover $(s+2)$, put $s = -2$: $\dfrac{-2+5}{(-2)(-2+1)} = \dfrac{3}{2}$
$C = 1.5$
:::step Table
$2.5 - 4e^{-t} + 1.5e^{-2t}$
:::answer
$f(t) = 2.5 - 4e^{-t} + 1.5e^{-2t}$. Check: $f(0) = 2.5 - 4 + 1.5 = 0$ ✓; as $t \to \infty$, $f \to 2.5$, which is $A$, the term from the pole at the origin.
:::more **Three witnesses,** each questioned alone.

**Wrong turns**
- B sign: (−1) · (1): −4 ✓ often +4.
- C: (−2)(−1) = 2: 3/2.
- s + 5 forgotten at the later poles.

**Third check, slope:** s²F → 1 ✓: 4 − 3 = 1.

**Sum of residues** = 0 when the gap is ≥ 2 ✓: 2.5 − 4 + 1.5: so C could be found without calculation: third = −(sum of the others). Saves time.

**Overshoot?** f′ = 4e^(−t) − 3e^(−2t) = 0 → e^(−t) = 4/3: never: rises steadily ✓.

**Time to near the end:** the slow term 4e^(−t): 5% of 2.5 at t = 3.5 s.

**As a system:** step answer of (s + 5)/((s + 1)(s + 2)): dc gain 2.5 ✓.
:::remember **Check with f(0) and f(∞).**
```

## Case 2: a repeated pole

If a factor appears twice, $(s - p)^2$, one fraction is not enough. To rebuild a denominator $(s - p)^2$ we need **two** fractions:

$$\frac{A}{s - p} + \frac{B}{(s - p)^2}$$

and the second one is $B\,t\,e^{pt}$ in time (lesson 1: $t\,e^{-at} \leftrightarrow 1/(s+a)^2$). A triple pole needs three fractions, up to $(s - p)^3$, and so on.

![A double pole at -1 gives two terms, e^(-t) and t·e^(-t); the t·e^(-t) term rises, peaks at t = 1/a, then falls](fig:ss5-repeated)

### Method A: rewrite the numerator in powers of $(s - p)$

When there is only the repeated factor, this trick is the fastest.

```example Double pole, by rewriting
:::given
$H(s) = \dfrac{s+3}{s^2+2s+1}$.
:::find
$h(t)$ for $t \ge 0$.
:::idea Write the top with the same bracket as below.
:::step Factor the denominator: $s^2 + 2s + 1$ is a perfect square
$(s+1)^2$
:::step Write $s + 3$ as $(s+1) + 2$
$\dfrac{(s+1) + 2}{(s+1)^2}$
:::step Split into two fractions
$\dfrac{s+1}{(s+1)^2} + \dfrac{2}{(s+1)^2}$
:::step Cancel one $(s+1)$ in the first
$\dfrac{1}{s+1} + \dfrac{2}{(s+1)^2}$
:::step Table: $\dfrac{1}{s+1} \to e^{-t}$, $\dfrac{1}{(s+1)^2} \to te^{-t}$
$e^{-t} + 2te^{-t}$
:::answer
$h(t) = (1 + 2t)e^{-t}$. Check: $h(0) = 1$ = ratio of the leading coefficients ✓ (lesson 4). (GATE 2019; taking the "3" straight from the numerator gives the wrong option $3te^{-t} + e^{-t}$.)
:::more **Two friends always arriving together:** one of them brings a t.

**Wrong turns**
- 3te^(−t): the "3".
- (1 + 3t)e^(−t).
- Cover-up for both: gives only the te^(−t) part: 2 ✓; the other is the derivative of the top: 1.

**General for a double pole:** F = N/(s + a)²: [N(−a) t + N′(−a)] e^(−at) ✓: N = s + 3: N(−1) = 2, N′ = 1 ✓ a neat formula.

**Peak:** f′ = (1 − 2t)e^(−t): t = ½: 2 · 0.607 = 1.21: rises first from 1.

**Area:** F(0) = 3 = 1 + 2 ✓.

**Critical damping:** no crossing of zero for t > 0 ✓.

**If the top were s − 1:** (s + 1) − 2: (1 − 2t)e^(−t): crosses at ½.

**In RLC:** R = 2√(L/C).
:::remember **1/(s + a)² → te^(−at).**
```

### Method B: cover-up for the top power, then a derivative

Write $F(s) = \dfrac{A}{s-p} + \dfrac{B}{(s-p)^2} + (\text{other terms})$. Multiply everything by $(s - p)^2$:

$$(s - p)^2F(s) = A\,(s - p) + B + (s - p)^2\cdot(\text{other terms})$$

- Put $s = p$: everything with a factor $(s - p)$ vanishes, leaving $B$. So **$B$ is found by covering $(s-p)^2$**, just like before.
- Differentiate both sides with respect to $s$ first: the right side becomes $A + (\text{terms that still have a factor } (s - p))$. Then put $s = p$: only $A$ is left.

```formula
For a double pole at $p$:
$$B = \Big[(s-p)^2F(s)\Big]_{s=p}, \qquad A = \left[\frac{d}{ds}\Big((s-p)^2F(s)\Big)\right]_{s=p}$$
The plain cover-up gives only $B$, the coefficient of the **highest** power.
```

```example Double pole at the origin plus one more pole
:::given
$F(s) = \dfrac{1}{s^2(s+1)} = \dfrac{A}{s} + \dfrac{B}{s^2} + \dfrac{C}{s+1}$.
:::find
$f(t)$.
:::idea The double pole needs one derivative for the lower part.
:::step $C$: cover $(s+1)$, put $s = -1$: $\dfrac{1}{(-1)^2}$
$C = 1$
:::step $B$: cover $s^2$, what is left is $\dfrac{1}{s+1}$; put $s = 0$
$B = 1$
:::step $A$: differentiate what was left, $\dfrac{d}{ds}(s+1)^{-1} = -(s+1)^{-2}$; put $s = 0$
$A = -1$
:::step Fractions
$-\dfrac1s + \dfrac{1}{s^2} + \dfrac{1}{s+1}$
:::step Table
$-1 + t + e^{-t}$
:::answer
$f(t) = t - 1 + e^{-t}$. Check: $f(0) = 0 - 1 + 1 = 0$ ✓. For large $t$ the $e^{-t}$ dies and $f$ runs parallel to the ramp $t$, one unit below it.
:::more **A stubborn guest who takes two seats:** one for the ramp, one for the step.

**Wrong turns**
- A = +1.
- A by cover-up of s only: ∞.
- Only two fractions.

**Without a derivative:** large s: sF → 0 = A + C → A = −1 ✓: sum of residues zero: much quicker.

**Picture:** a system 1/(s + 1) with a ramp: follows one second behind ✓: the steady lag is τ.

**Small t:** t²/2 ✓.

**General:** 1/(s²(s + a)): t/a − 1/a² + e^(−at)/a².

**Second way, integration:** ∫(1 − e^(−t)) = t + e^(−t) − 1 ✓ from the pole-at-origin example.

**A thermometer with τ = 10 s** in a bath that warms 0.1 °C per second shows always 1 °C too little ✓ practical.
:::remember **A, B, C: cover s² for B, derivative for A.**
```

## Case 3: complex poles

A quadratic like $s^2 + 2s + 5$ has no real roots (the formula gives $-1 \pm j2$). We can keep it in one piece and match the damped sine and cosine pairs of lesson 1, which have $(s + a)^2 + \omega^2$ underneath.

### Method A: complete the square

To complete the square of $s^2 + bs + c$: half of $b$ gives $a = b/2$; then $s^2 + bs + c = (s + a)^2 + (c - a^2)$, and $\omega^2 = c - a^2$.

Then split the numerator into a part that is a multiple of $(s + a)$ (that becomes the **cosine**) and a constant (that becomes the **sine**, once it is written as a multiple of $\omega$).

```example Complex poles by completing the square
:::given
$F(s) = \dfrac{s + 3}{s^2 + 2s + 5}$.
:::find
$f(t)$.
:::idea Complex poles: make a square, then it is a damped sine and cosine.
:::step Half of 2 is 1, so $a = 1$; $c - a^2 = 5 - 1$
$s^2 + 2s + 5 = (s+1)^2 + 4$, so $\omega = 2$
:::step Numerator in terms of $(s+1)$
$s + 3 = (s + 1) + 2$
:::step Split
$\dfrac{s+1}{(s+1)^2 + 4} + \dfrac{2}{(s+1)^2 + 4}$
:::step First: the damped cosine with $a = 1$, $\omega = 2$
$e^{-t}\cos2t$
:::step Second: the damped sine needs $\omega = 2$ on top, and we have exactly 2
$e^{-t}\sin2t$
:::answer
$f(t) = e^{-t}(\cos2t + \sin2t)$. Check: $f(0) = 1$ ✓ (leading coefficients 1/1).
:::more **A bell in air:** swings and dies.

**Wrong turns**
- (s + 1)² + 5: subtract 1.
- e^(−t)(cos 2t + 2 sin 2t): the 2 on top is the ω itself.
- cos √5 t.

**Recipe:** (1) half of the middle: a; (2) rest: ω²; (3) top: write with s + a; (4) rest ÷ ω: factor of the sine ✓.

**With s + 7:** (s + 1) + 6: cos + 3 sin.

**One wave:** √2 cos(2t − 45°) ✓ next example.

**Slope at 0:** −1 + 2 = 1 ✓.

**Area:** F(0) = 0.6.

**Control names:** ω_n = √5 = 2.24, ζ = 0.447.

**When both poles are real** (c < a²): no square, but factors: s² + 2s + ¾.

**Always test the discriminant first** ✓: 4 − 20 < 0.
:::remember **(s + a)² + ω².**
```

![Poles at -1 ± j2: the real part -1 sets the decay, the imaginary part 2 sets the swing; the signal e^(-t)(cos 2t + sin 2t) swings inside a shrinking envelope](fig:ss5-complex)

If the constant is not a multiple of $\omega$, adjust it: $\dfrac{1}{(s+1)^2 + 4} = \dfrac12\cdot\dfrac{2}{(s+1)^2+4} \to \dfrac12 e^{-t}\sin2t$.

### Method B: cover-up with a complex number

The cover-up rule works for complex poles too. The two poles $p = -a + j\omega$ and $\bar p = -a - j\omega$ (the "conjugate", with the sign of $j$ flipped) give residues $K$ and $\bar K$, and the two terms add up to a real wave:

$$K e^{pt} + \bar K e^{\bar p t} = 2\,\text{Re}\{K e^{pt}\} = 2|K|\,e^{-at}\cos(\omega t + \angle K)$$

(A number plus its conjugate is twice its real part; and $K e^{pt} = |K|e^{-at}e^{j(\omega t + \angle K)}$, whose real part has the cosine.)

```example The same F by complex cover-up
:::given
$F(s) = \dfrac{s+3}{(s + 1 - j2)(s + 1 + j2)}$, the same as above.
:::find
$f(t)$ in the form $2|K|e^{-t}\cos(2t + \angle K)$.
:::idea The same result by cover-up with j.
:::step Cover $(s + 1 - j2)$, put $s = -1 + j2$: top $-1 + j2 + 3$
$2 + j2$
:::step Bottom: $-1 + j2 + 1 + j2$
$j4$
:::step $K = \dfrac{2 + j2}{j4}$; multiply top and bottom by $-j$ (because $j\cdot(-j) = 1$)
$K = \dfrac{(2 + j2)(-j)}{4} = \dfrac{-j2 + 2}{4}$
:::step So
$K = 0.5 - j0.5$
:::step Size: $|K| = \sqrt{0.5^2 + 0.5^2} = \sqrt{0.5}$
$0.707$
:::step Angle: real part $+0.5$, imaginary part $-0.5$
$\angle K = -45^\circ$
:::step $2|K| = 2\times0.707$
$1.414 = \sqrt2$
:::answer
$f(t) = \sqrt2\,e^{-t}\cos(2t - 45^\circ)$. Check: $\cos(2t - 45^\circ) = 0.707\cos2t + 0.707\sin2t$, and $\sqrt2\times0.707 = 1$, so this is $e^{-t}(\cos2t + \sin2t)$ ✓. This form also shows the envelope $\pm\sqrt2e^{-t}$ in the picture.
:::more **The same mountain by the other path:** steeper, but you arrive with size and angle in the hand.

**Wrong turns**
- K for the lower pole and +45°.
- Factor 2 forgotten.
- 1/j = j.

**Check:** √2 cos(−45°) = 1 ✓ = f(0).

**When which way?** cos and sin wanted: square; amplitude and angle wanted, or more poles besides: cover-up ✓.

**The conjugate pair** gives always 2|K|e^(−at) cos(ωt + ∠K): K at the **upper** pole.

**In the s-plane:** K = product of arrows from zeros / from poles: arrow from −3 to −1 + j2: 2.83∠45°; from the lower pole: 4∠90°: 0.707∠−45° ✓ graphical residue.

**First peak and so on** are easy in this form.

**For phasor friends:** K is half a phasor.
:::remember **2|K|e^(−at)cos(ωt + ∠K).**
```

### Real and complex poles together

```example A pole at 0 and a pair on the jω axis
:::given
$F(s) = \dfrac{1}{s(s^2+4)}$.
:::find
$f(t)$.
:::idea Take away the easy part, and the rest is in the table.
:::step The pole at 0: cover $s$, put $s = 0$
$A = \dfrac{1}{4}$
:::step Subtract that term to find the rest: $\dfrac{1}{s(s^2+4)} - \dfrac{1}{4s}$ over the common denominator $4s(s^2+4)$
$\dfrac{4 - (s^2 + 4)}{4s(s^2+4)}$
:::step Simplify the top: $4 - s^2 - 4 = -s^2$; cancel one $s$
$-\dfrac{s}{4(s^2+4)}$
:::step Table: $\dfrac{s}{s^2+4} \to \cos2t$
$-\dfrac14\cos2t$
:::answer
$f(t) = \dfrac14(1 - \cos2t)$: it swings between 0 and 0.5 for ever. (Lesson 4 uses this signal as a final-value trap.)
:::more **A tank filled by a pulsing pump that always pumps in:** level up and down, but never below zero.

**Wrong turns**
- ¼ + ¼cos 2t.
- ½ sin 2t.
- Final value ¼.

**Second way, integration:** ½ sin 2t → ∫ = ¼(1 − cos 2t) ✓ shortest.

**= ½ sin² t** ✓ another form of the same: options may use it.

**Physical:** L-C circuit switched to a dc source: capacitor voltage V(1 − cos ω₀t): goes to **double**: 2V: the base of flyback, voltage-doubling, and switching surges ✓.

**With a bit of damping:** settles at ¼: then the formula would be true.

**Check at t = π/2:** ½ ✓.
:::remember **¼(1 − cos 2t).**
```

## Case 4: a delay factor

If $F(s)$ contains $e^{-sT}$, that is a delay tag (lesson 2). Put it aside, invert the rest, then slide the whole answer $T$ seconds to the right.

![1/(s+1) gives e^(-t)u(t); with the factor e^(-2s) the same curve is slid 2 seconds to the right](fig:ss5-delay-inverse)

```example Delayed exponential
:::given
$F(s) = \dfrac{e^{-2s}}{s+1}$.
:::find
$f(t)$.
:::idea First forget the e, then slide.
:::step Without the delay
$e^{-t}u(t)$
:::step Slide by 2: write $t - 2$ for every $t$, including inside $u$
$e^{-(t-2)}u(t-2)$
:::answer
$f(t) = e^{-(t-2)}u(t-2)$.
:::more **A letter posted two days later:** same text.

**Wrong turns**
- e^(−t)u(t − 2): chopped: × e²: bigger needed.
- e^(−t)e^(−2).
- e^(−(t+2)).

**Values:** at t = 2: 1; at 3: 0.368 ✓; before 2: 0.

**Relation of both:** e^(−t)u(t − 2) = e^(−2) · e^(−(t−2))u(t − 2) ↔ e^(−2)e^(−2s)/(s + 1) ✓: so a constant e^(−2) in front is the hint.

**Several delays:** (1 + 2e^(−s) + e^(−3s))/(s + 1): each piece alone, then add: three terms.

**Delay below** (1/(1 − e^(−2s))): repeats: periodic.

**Exam trap:** the option with u(t) in place of u(t − 2): looks nearly the same.
:::remember **t → t − 2 everywhere, also in u.**
```

```example Ramp that stops rising
:::given
$F(s) = \dfrac{1 - e^{-s}}{s^2}$.
:::find
$f(t)$.
:::idea A ramp, and a second ramp that stops it.
:::step Split by linearity
$\dfrac{1}{s^2} - \dfrac{e^{-s}}{s^2}$
:::step First: the ramp; second: the ramp delayed by 1
$t\,u(t) - (t - 1)\,u(t - 1)$
:::step For $0 \le t < 1$ only the first part is on
$f = t$
:::step For $t \ge 1$: $t - (t - 1)$
$f = 1$
:::answer
$f(t)$ rises as a ramp to 1 at $t = 1$ and then stays flat at 1. (It is the area under a pulse of width 1.)
:::more **A lift that goes up for one second and then stops.**

**Wrong turns**
- Falls again: that needs −2.
- Stays at 0 after 1.
- t − 1 taken for t > 1: only the second part.

**As an integral:** pulse/s ✓: height = area of the pulse 1.

**Real life:** a "soft start": drives raise the frequency by a ramp and then hold: just this.

**Slope 5 up to 10:** 5(1 − e^(−2s))/s².

**Corner at t = 1:** its second derivative is −δ(t − 1): s²F = 1 − e^(−s) ✓: count the kinks: each kink of slope change k at time T gives k e^(−sT)/s² ✓ the quickest method for all pictures of straight lines.

**Final value:** s · (s)/s² → 1 ✓ (1 − e^(−s) ≈ s).
:::remember **After the second: flat.**
```

## Which signal? The ROC decides

In the unilateral transform every answer is right-sided, so we multiply each term by $u(t)$. In the **two-sided** transform the ROC decides, term by term (lesson 1): a pole to the **left** of the ROC gives a right-sided term, a pole to the **right** of the ROC gives a left-sided term.

```example Same F, strip ROC
:::given
$X(s) = \dfrac{1}{(s+1)(s-2)}$ with ROC $-1 < \sigma < 2$.
:::find
$x(t)$.
:::idea Look on which side of the strip each pole lies.
:::step Cover-up at $s = -1$: $\dfrac{1}{-1-2}$
$-\dfrac13$
:::step Cover-up at $s = 2$: $\dfrac{1}{2+1}$
$\dfrac13$
:::step Pole $-1$ is left of the strip → right-sided: $-\dfrac13 e^{-t}u(t)$
right part
:::step Pole $2$ is right of the strip → left-sided: $\dfrac13\cdot\left(-e^{2t}u(-t)\right)$
left part
:::answer
$x(t) = -\dfrac13\left[e^{-t}u(t) + e^{2t}u(-t)\right]$. With ROC $\sigma > 2$ the same formula would instead give $\left(-\dfrac13e^{-t} + \dfrac13e^{2t}\right)u(t)$.
:::more **Two neighbours on both sides of a fence:** each looks to his own side.

**Wrong turns**
- Both right-sided.
- +⅓e^(2t)u(−t): sign of the left-sided one.
- Left and right exchanged.

**Three ROCs, three signals**

| ROC | signal | stable? | causal? |
|---|---|---|---|
| σ > 2 | both right | no | yes |
| −1 < σ < 2 | two-sided | yes | no |
| σ < −1 | both left | no | no |

✓ So with a pole on the right a system is never both causal and stable: the core of many GATE questions.

**Test at s = 0:** X(0) = −½; area: −⅓(1 + ½) = −½ ✓.

**The strip contains the jω axis:** Fourier exists ✓.

**Word for it:** "non-causal" is possible for pictures and recorded signals, not for live ones.
:::remember **Pole left → right-sided; pole right → left-sided with a minus.**
```

## Quick checks on any answer

Two checks take seconds and catch most mistakes (lesson 4 proves them):
- **Start:** $f(0^+) = \lim_{s\to\infty} sF(s)$. If the denominator is two or more degrees above the numerator, $f(0^+) = 0$; if one degree above, $f(0^+)$ = ratio of the leading coefficients.
- **End:** if all poles of $sF(s)$ are in the left half, $f(\infty) = \lim_{s\to0} sF(s)$.

## How the exam asks it

```remember
- Proper fraction first (divide if needed; a leftover constant is an impulse). Then partial fractions, then the table.
- Cover-up rule for simple poles: $A_k = [(s - p_k)F(s)]_{s = p_k}$.
- Double pole: two fractions $\dfrac{A}{s-p} + \dfrac{B}{(s-p)^2}$; $B$ by cover-up, $A$ by differentiating first (or rewrite the numerator in powers of $(s - p)$).
- Complex poles: complete the square; $(s+a)$ part → $\cos$, constant part → $\sin$ (after making it a multiple of $\omega$). Or: $2|K|e^{-at}\cos(\omega t + \angle K)$.
- Delay: invert without $e^{-sT}$, then shift.
- Check with $f(0^+)$ and $f(\infty)$ (lesson 4).
```

```watchout
- $\dfrac{1}{(s+a)^2}$ is $te^{-at}$, not $e^{-2at}$.
- The plain cover-up works only for **simple** poles; at a double pole it gives only the top coefficient.
- When shifting, change $t$ to $t - T$ **everywhere**, including inside $u(\cdot)$.
- For a sine term, the numerator must be $\omega$ itself; fix the constant first.
```

**Typical GATE-style question:** The inverse Laplace transform of 1/(s(s + 1)) is (A) e^{−t} (B) 1 − e^{−t} (C) 1 + e^{−t} (D) te^{−t}. Answer: (B)
