## The whole chapter on one page

### The chain of ideas

1. $i$ is a quarter turn. Multiply: lengths times, angles plus.
2. The slope must be the same from every side: **CR equations**.
3. Green + CR: an analytic function gives **0** round a loop.
4. Only $1/(z - a)$ survives, because $dz/z$ counts the angle: $2\pi i$.
5. So: shrink the loop to the poles and add what is left: **residues**.

![The chapter as one map](fig:cv-map)

### Formulas

```formula
- $z = x + iy = re^{i\theta}$, $\;|z| = \sqrt{x^2 + y^2}$, $\;z\bar z = |z|^2$, $\;\dfrac1z = \dfrac{\bar z}{|z|^2}$ (modulus $1/r$, angle $-\theta$).
- $n$-th roots of $Re^{i\phi}$: $R^{1/n}e^{i(\phi + 2k\pi)/n}$, $k = 0, \dots, n - 1$.
- $\ln z = \ln r + i(\theta + 2k\pi)$; $\;a^b = e^{b\ln a}$; $\;i^i = e^{-\pi/2 - 2k\pi}$ and $1^i = e^{-2k\pi}$ are real and positive.
- CR equations: $u_x = v_y$, $u_y = -v_x$; then $f'(z) = u_x + iv_x$.
- Cauchy's theorem: $f$ analytic on and inside $C$ $\Rightarrow$ $\oint_C f\,dz = 0$.
- $\oint_C \dfrac{dz}{z - a} = 2\pi i$ if $a$ is inside, 0 if outside. $\oint (z - a)^n\,dz = 0$ for $n \ne -1$.
- Cauchy's integral formula: $\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i f(a)$; $\;\oint_C \dfrac{f(z)}{(z - a)^{n + 1}}\,dz = \dfrac{2\pi i}{n!}f^{(n)}(a)$.
- Residue at a simple pole: cover up $(z - a)$, or $p(a)/q'(a)$. Order $m$: $\dfrac{1}{(m - 1)!}\dfrac{d^{m - 1}}{dz^{m - 1}}\big[(z - a)^m f\big]_{z = a}$.
- Residue theorem: $\oint_C f\,dz = 2\pi i\,\sum$ (residues inside $C$). Clockwise: minus that.
```

### Facts that GATE asks again and again

```remember
- A closed contour integral of a rational function round a circle, often off-centre: find which poles are inside, then use cover-up (2007, 2012, 2013, 2014, 2016, 2017, 2018, 2019, 2020, 2021, 2026).
- A big circle that encloses every pole of $p/q$ with $\deg q \ge \deg p + 2$ gives 0 (2018).
- Which function is analytic: anything real-valued ($\text{Re}\,z$, $\text{Im}\,z$, $e^{|z|}$) or built on $\bar z$ is not; polynomials are; a quotient is analytic where its bottom is not zero.
- $z + \bar z$ is continuous but not analytic (2016).
- $i^i$ and $1^i$ are real and non-negative (2012, 2014).
- The square roots of $-i$ (2013); $z\bar z$ on the unit circle is the point 1 (2014); $1/z$ moves a point inside the unit circle to outside and flips the quadrant (2011).
- An entire function round a closed loop gives 0, whichever way it is taken (2025).
```

### Traps

```watchout
- $|z + a| = r$ has its centre at $-a$.
- Inside means distance from the centre less than the radius.
- Clockwise changes the sign.
- Double pole: differentiate; do not just cover up.
- "Magnitude of the integral" means the modulus of the final complex number.
- $\bar z$ is not analytic, so Cauchy's theorem does not apply to it; but on $|z| = 1$, $\bar z = 1/z$.
```

### How marks are spread
<!-- gate: skip -->

Complex variables carried about 2 marks a paper in GATE EE from 2012 to 2021 (3 marks in 2013, 2018 and 2019), then 1 or 2 marks a paper from 2024 to 2026, with no question in 2022 or 2023. Contour integrals by residues or Cauchy's formula make up more than half of all the questions.
