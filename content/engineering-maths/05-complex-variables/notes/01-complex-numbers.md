A complex number is a point in a plane: one step along the real axis and one step up the imaginary axis. Electrical engineers already use them as phasors, so most of this lesson will feel familiar. GATE asks about them as quick 1-mark questions: roots, powers like $i^i$, and where a point moves under $1/z$.

## The idea: a number that can turn

Multiply a number by $-1$: it jumps to the other side of zero. That is half a turn, 180°. Now ask: which number do I multiply by to make a **quarter** turn? If I do it twice, I must have half a turn, that is $-1$. So the number we look for has the square $-1$. We call it $i$.

So $i$ is nothing mysterious: **multiplying by $i$ turns by 90°.** To have room for turning, the numbers need a plane, not only a line. That is all.

![Multiplying by i is a quarter turn; doing it twice gives minus 1](fig:cv-turn)

Now it is clear why engineers love them. An alternating voltage is an arrow that turns. A coil turns the phase by $+90°$ (times $j$), a capacitor by $-90°$ (divided by $j$).

## Forms of a complex number

```definition
- $z = x + iy$, where $i = \sqrt{-1}$ (engineers often write $j$). $x = \text{Re}(z)$ is the real part and $y = \text{Im}(z)$ is the imaginary part. Both are real numbers.
- **Conjugate:** $\bar z = z^* = x - iy$. It is the mirror image of $z$ in the real axis.
- **Modulus:** $|z| = r = \sqrt{x^2 + y^2}$, the distance of $z$ from the origin.
- **Argument:** $\arg z = \theta$, the angle from the positive real axis, with $\tan\theta = y/x$ (pick the quadrant by the signs of $x$ and $y$). The **principal** argument lies in $(-\pi, \pi]$.
- **Polar form:** $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$ (Euler's formula).
```

```formula
- $z\bar z = |z|^2$, $\quad z + \bar z = 2\,\text{Re}(z)$, $\quad z - \bar z = 2i\,\text{Im}(z)$.
- $|z_1 z_2| = |z_1||z_2|$ and $\arg(z_1 z_2) = \arg z_1 + \arg z_2$.
- $\dfrac1z = \dfrac{\bar z}{|z|^2} = \dfrac1r e^{-i\theta}$: the modulus becomes $1/r$ and the angle changes sign.
- **De Moivre:** $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$, that is $(re^{i\theta})^n = r^n e^{in\theta}$.
- $i = e^{i\pi/2}$, $\quad -1 = e^{i\pi}$, $\quad -i = e^{-i\pi/2}$, $\quad 1 = e^{i\cdot 0} = e^{i2k\pi}$.
- $|z - a| = r$ is a circle of radius $r$ with centre at the point $a$.
```

### Why $e^{i\theta} = \cos\theta + i\sin\theta$

Let a point move so that its place is $z = e^{i\theta}$, with $\theta$ as time. Its velocity is the derivative: $\dfrac{dz}{d\theta} = i\,e^{i\theta} = i\,z$. So the velocity is always the place vector, **turned by 90°**. Something that always moves at right angles to its own radius, with speed 1, goes round the unit circle. It begins at $e^0 = 1$. After the time $\theta$ it has gone the arc $\theta$, so it stands at the angle $\theta$, and there the coordinates are $\cos\theta$ and $\sin\theta$.

**From this comes the rule of multiplication:** $r_1e^{i\theta_1}\cdot r_2e^{i\theta_2} = r_1r_2\,e^{i(\theta_1 + \theta_2)}$. Multiply the lengths, **add the angles**. And $\dfrac1z$: one over the length, minus the angle.

```example Worked example 1: into polar form
Write $z = 1 + i\sqrt3$ in polar form.
:::given $x = 1$, $y = \sqrt3$
:::find $r$ and $\theta$
:::idea The same point, told by distance and direction.
:::step Modulus and angle.
$r = \sqrt{1 + 3} = 2$, $\quad \tan\theta = \sqrt3$ with $x, y > 0$, so $\theta = \pi/3$
:::answer $\ans{z = 2e^{i\pi/3} = 2\left(\cos\tfrac\pi3 + i\sin\tfrac\pi3\right)}$
:::more **A treasure map in two languages:** "1 east, √3 north" or "2 steps in the direction 60°".

**Wrong turns**
- θ = 30°: y/x turned over.
- r = 1 + √3.
- Degrees in the exponent: use π/3 ✓.

**Quadrants decide:** −1 − i√3 has the same tangent, but θ = −120° ✓: tan⁻¹ of the calculator says 60: the standard trap: draw the point first.

**What is the polar form good for?** Multiply: sizes times, angles plus; power: z⁶ = 64e^(i2π) = 64 ✓ in the head; in the first form five multiplications.

**The engineer's language:** 1 + j√3 = 2∠60° ✓: impedance of 1 Ω and 1.73 Ω.

**Friends:** 1 + i = √2∠45°; √3 + i = 2∠30°; 3 + 4i = 5∠53.1° ✓.

**Principal angle:** −π < θ ≤ π.

**Conjugate:** 2∠−60°.
:::remember **r = √(x² + y²), θ = tan⁻¹(y/x) (mind the quadrant).**
```

```example Worked example 2: where does 1/z go?
$z = 3 + 4i$. Find $1/z$ and say where it lies.
:::given $|z| = 5$, $z$ in the first quadrant
:::find $1/z$
:::idea One over: the length turns over, the angle turns its sign.
:::step Multiply top and bottom by $\bar z$.
$\dfrac{1}{3 + 4i} = \dfrac{3 - 4i}{25} = 0.12 - 0.16i$
:::answer $\ans{0.12 - 0.16i}$. Its modulus is $1/5$ and its angle is minus the angle of $z$, so it lies in the **fourth** quadrant, closer to the origin.
:::more **A mirror that also shrinks:** far points come near, upper ones go below.

**Wrong turns**
- 1/3 + 1/(4i).
- Second quadrant: −z̄.
- ÷ 5 instead of 25 ✓.

**Polar:** 5∠53.1° → 0.2∠−53.1° ✓ quickest.

**Y from Z:** 3 + j4 Ω → 0.12 − j0.16 S ✓: same calculation in circuits.

**What becomes of |z| < 1?** Goes outside; the unit circle onto itself, turned over ✓.

**Circles and lines** go to circles and lines ✓: why the current of an R-L circuit moves on a circle when X changes (locus diagram).

**Fixed points:** z = 1/z: ±1.

**1/z̄** stays in the same direction: 0.12 + 0.16i ✓: "mirror at the circle": MCQ: difference between 1/z and 1/z̄.

**Exam form:** "z in the first quadrant outside the circle: where is 1/z?" fourth, inside ✓.
:::remember **1/z = z̄/|z|².**
```

```remember
A point **inside** the unit circle ($r < 1$) goes **outside** under $1/z$ ($1/r > 1$), and the reverse. A point in the first quadrant goes to the fourth, because the angle changes sign.
```

```example Worked example 3: zz̄ on a circle
What does $f(z) = z\bar z$ do to the points of the circle $|z| = 2$?
:::given $z\bar z = |z|^2$
:::find $f(z)$ on the circle
:::idea z times its mirror picture is only the length squared.
:::step Every point has $|z| = 2$.
$f(z) = |z|^2 = 4$
:::answer $\ans{\text{the whole circle goes to the single point } 4 \text{ (that is, } (4, 0))}$
:::more **All places equally far from the tower** get the same number.

**Wrong turns**
- 2.
- z² taken: goes round a circle of radius 4 **twice** ✓: the difference is the point.
- 4i.

**In parts:** (x + iy)(x − iy) = x² + y² ✓.

**Not analytic:** a function that is always real and not constant can't be ✓ (next lesson).

**Use:** |z₁ + z₂|² = (z₁ + z₂)(z̄₁ + z̄₂) ✓ proofs; dividing complex numbers; power S = V I*: |I|²Z ✓.

**On |z| = 1:** z̄ = 1/z ✓: turns integrals with z̄ into ordinary ones: lesson 3.

**On |z| = 2:** z̄ = 4/z.

**Image of the ring 1 < |z| < 2:** the piece 1 to 4 of the real axis ✓.

**Which points give 9?** Circle of radius 3.
:::remember **z z̄ = |z|², always real.**
```

## Powers and roots

```formula
- **The $n$ roots of $w = Re^{i\phi}$:** $\quad z_k = R^{1/n}\,e^{i(\phi + 2k\pi)/n}$, $\quad k = 0, 1, \dots, n - 1$.
- The $n$ roots have the same modulus $R^{1/n}$ and are spaced $2\pi/n$ apart round a circle. Two square roots are always opposite each other: $z$ and $-z$.
- Cube roots of 1: $1$, $\omega = e^{i2\pi/3}$, $\omega^2$, with $1 + \omega + \omega^2 = 0$.
- **Logarithm:** $\ln z = \ln r + i(\theta + 2k\pi)$. It has many values; $k = 0$ with the principal argument gives the principal value.
- **General power:** $a^b = e^{b\ln a}$. It can have many values, one for each $k$.
```

### Why there are exactly $n$ roots, spread evenly

We look for $z$ with $z^n = w$. Raising to the power $n$ multiplies the angle by $n$. So the angle of $z$ must be $\phi/n$. But the angle $\phi$ of $w$ may just as well be called $\phi + 360°$: it is the same point. Then the root has the angle $\dfrac{\phi + 360°}n$, and that is a **different** point. Go on: each full turn of $w$ moves the root on by $\dfrac{360°}n$. After $n$ steps you are back at the first one.

![The three cube roots of −8: same length, 120° apart](fig:cv-roots)

The same idea explains why $\ln z$ and $i^i$ have many values: the angle has many names.

```example Worked example 4: square roots of i
Find both square roots of $i$.
:::given $i = e^{i\pi/2}$, so $R = 1$, $\phi = \pi/2$
:::find $z_0$ and $z_1$
:::idea A root takes the root of the length and half of the angle.
:::step Halve the angle, then add $\pi$ for the second root.
$z_0 = e^{i\pi/4}$, $\quad z_1 = e^{i(\pi/4 + \pi)} = e^{i5\pi/4}$
:::answer $\ans{\pm\tfrac{1}{\sqrt2}(1 + i)}$. Check: $\left(\tfrac{1 + i}{\sqrt2}\right)^2 = \tfrac{1 + 2i - 1}{2} = i$.
:::more **Half way round:** whoever turns twice by 45° has turned 90°.

**Wrong turns**
- Only one root.
- i/2.
- ±(1 + i): the √2 forgotten: square is 2i ✓.

**Without angles:** (a + ib)² = i: a² = b², 2ab = 1: a = b = ±0.707 ✓.

**√(−i)** = ±(1 − i)/√2.

**Always opposite:** two square roots differ by 180° ✓.

**√(3 + 4i)** = ±(2 + i) ✓: |z| = 5: a² = (5 + 3)/2 = 4, b² = (5 − 3)/2 = 1: useful formula.

**Where is it met?** Characteristic impedance of a lossy line, skin effect: √(jωμσ) = (1 + j)/δ ✓: that is why there wave and damping are equal: 45°.

**i to other powers:** i^(1/3): 30°, 150°, 270° ✓.

**Test by squaring:** always 5 seconds.
:::remember **√i = ±(1 + i)/√2.**
```

```example Worked example 5: cube roots of −8
Find the cube roots of $-8$.
:::given $-8 = 8e^{i\pi}$
:::find $z_k = 2e^{i(\pi + 2k\pi)/3}$, $k = 0, 1, 2$
:::idea Three roots stand evenly on a circle, 120° apart.
:::step The three angles.
$\pi/3$, $\pi$, $5\pi/3$
:::answer $\ans{1 + i\sqrt3, \;\; -2, \;\; 1 - i\sqrt3}$
:::more **A pizza cut into three equal pieces:** one cut goes through −2.

**Wrong turns**
- Only −2.
- Angles 0, 120, 240: these are the roots of +8 ✓.
- Radius 8/3.

**Second way:** z³ + 8 = (z + 2)(z² − 2z + 4) = 0: 1 ± i√3 ✓.

**Sum of the roots:** 0 ✓; product: −8 ✓: checks.

**General:** roots of real numbers come in conjugate pairs ✓.

**Butterworth filter:** poles stand just so on a circle ✓: third order: −1, −½ ± j0.866.

**Three-phase system:** roots of 1: 1, a, a² ✓.

**n-th roots:** regular n-corner; neighbours 360°/n apart.

**Area of the triangle:** (3√3/4) · 4 = 5.2: a small extra asked once in a while.

**First root:** always φ/n: then add.
:::remember **R^(1/3), angles (φ + 2kπ)/3.**
```

```example Worked example 6: i to the power i
Find all values of $i^i$.
:::given $i^i = e^{i\ln i}$ and $\ln i = i\left(\tfrac\pi2 + 2k\pi\right)$ (because $|i| = 1$, so $\ln 1 = 0$)
:::find $e^{i\ln i}$
:::idea Write i as an exponential, then the two i's make −1.
:::step Multiply: $i \times i\left(\tfrac\pi2 + 2k\pi\right) = -\left(\tfrac\pi2 + 2k\pi\right)$.
$i^i = e^{-\pi/2 - 2k\pi}$
:::answer $\ans{\text{principal value } e^{-\pi/2} \approx 0.208}$. Every value is a **real, positive** number. In the same way $1^i = e^{i \cdot i2k\pi} = e^{-2k\pi}$: also all real and positive.
:::more **A strange journey that ends on solid ground:** imaginary to the imaginary is real.

**Wrong turns**
- −1: like i².
- 1.
- "Imaginary, of course."

**Principal value** e^(−1.571) = 0.2079 ✓.

**Others:** k = −1: 111.3; k = 1: 0.000388 ✓: all real, all positive.

**The rule behind:** a^b = e^(b ln a), and ln z = ln|z| + i(θ + 2kπ) ✓: many-valued.

**ln(−1)** = iπ ✓; ln(i) = iπ/2; ln(1 + i) = 0.347 + iπ/4.

**i^(2i)** = e^(−π) = 0.0432; (−1)^i = e^(−π) ✓ the same.

**(1 + i)^i:** e^(−π/4)(cos 0.347 + i sin 0.347) ✓: complex in general.

**Branch cut:** the negative axis: there ln jumps by 2πi.

**e^z itself** never is 0 and repeats every 2πi ✓: MCQ pair.
:::remember **iⁱ = e^(−π/2), a real number.**
```

```example Worked example 7: a limit that looks like 0/0
Find $\displaystyle\lim_{z \to 2i} \frac{z^2 + 4}{z^2 - 2iz}$.
:::given at $z = 2i$: top $= -4 + 4 = 0$, bottom $= -4 + 4 = 0$
:::find the limit
:::idea 0/0 means: a common factor is hiding.
:::step Factor and cancel $(z - 2i)$.
$\dfrac{(z - 2i)(z + 2i)}{z(z - 2i)} = \dfrac{z + 2i}{z}$
:::answer $\ans{\dfrac{4i}{2i} = 2}$
:::more **Two locks with the same key stuck in both:** take it out, then look.

**Wrong turns**
- 0/0 = 1 or "does not exist".
- Bottom factored as z(z + 2i).
- 2i + 2i = 4i, ÷ 2: 2i ✓ careful.

**L'Hôpital works also here:** 2z/(2z − 2i) = 4i/2i = 2 ✓ (both analytic).

**Direction does not matter:** for analytic quotients; test for those that are not: z̄/z at 0: along x: 1, along y: −1: no limit ✓: the favourite counter-example.

**Name:** z = 2i is a **removable** singular point ✓.

**What is left:** (z + 2i)/z: pole at 0.

**Residue at 2i:** 0.

**Similar:** (z³ − 8)/(z − 2) at 2: 12; sin z/z at 0: 1 ✓.

**In real life:** pole-zero cancelling in control ✓: same algebra.
:::remember **Factor, cancel, put in.**
```

```remember
- To find a limit of the form $0/0$, factor out $(z - a)$ from the top and the bottom, as with real numbers.
- $|z_1 - z_2|$ is the distance between two points. This is how you check whether a point lies inside a circle $|z - a| = r$: compare $|z - a|$ with $r$.
```

```watchout
- $\tan^{-1}(y/x)$ alone gives the wrong quadrant when $x < 0$. Always place the point first.
- $i^i$ is real, not imaginary. Options like "purely imaginary" are the usual trap.
- The two square roots of a number are negatives of each other; check your pair against that.
```

## Exercise 5A

1. Find the modulus and principal argument of $-1 - i$.
2. Write $\dfrac{1 + i}{1 - i}$ in the form $x + iy$.
3. Find $|z|$ for $z = (3 + 4i)(1 - i)$.
4. Find $(1 + i)^8$.
5. Find both square roots of $-i$ in polar form.
6. Find the cube roots of $i$.
7. Find the principal value of $\ln(-1)$.
8. $z = 0.5 + 0.5i$. In which quadrant does $1/z$ lie, and is it inside or outside the unit circle?
9. What does $z + \bar z$ give for $z = 2 - 5i$?
10. Find $\displaystyle\lim_{z \to i} \frac{z^2 + 1}{z - i}$.

**Answers:** 1. $\sqrt2$, $-3\pi/4$ 2. $i$ 3. $5\sqrt2$ 4. 16 5. $e^{-i\pi/4}$ and $e^{i3\pi/4}$ 6. $e^{i\pi/6}$, $e^{i5\pi/6}$, $e^{i3\pi/2} = -i$ 7. $i\pi$ 8. fourth quadrant, outside (modulus $\sqrt2$) 9. 4 10. $2i$
