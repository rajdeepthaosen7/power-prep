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
