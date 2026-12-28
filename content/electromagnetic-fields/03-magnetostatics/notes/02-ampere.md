## Ampère's circuital law

Biot–Savart always works but needs integration. When the current has **symmetry** (a long wire, a cylinder, a coaxial cable, a solenoid, a toroid) there is a much quicker law, just as Gauss's law was quicker than Coulomb's law in electrostatics.

```definition
**Ampère's circuital law:** the line integral of $\mathbf H$ around any **closed path** equals the **current enclosed** by that path:
$$\oint\mathbf H\cdot d\mathbf l = I_{enc}$$
```

The closed path is called an **Amperian path**. We choose it so that $\mathbf H$ is **constant** in size and **along** the path everywhere on it. Then the integral is just $H\times(\text{length of path})$.

### Point form

Applying Stokes' theorem to Ampère's law gives its form at a single point:

```formula
$$\nabla\times\mathbf H = \mathbf J$$
The **curl** of $\mathbf H$ at a point equals the current density there. Where there is no current, $\nabla\times\mathbf H = 0$.
```

## Field of a long straight wire again

```example Ampère for a wire
:::given
Long straight wire, current $I$.
:::find
$H$ at distance $\rho$.
:::idea Walk once round the wire. Field times path is just the current you walked round.
:::step By symmetry $H$ circles the wire and is the same all round a circle of radius $\rho$
choose that circle as the path
:::step $\oint H\,dl = H\times2\pi\rho$
$H\cdot2\pi\rho$
:::step Enclosed current
$I$
:::answer
$H = \dfrac{I}{2\pi\rho}$, the same result as Biot–Savart in one line.
:::remember **∮H·dl = I enclosed.** Choose a path where H is equal.
```

## Inside a conductor

Now the path is inside the conductor, so it encloses **only part** of the current.

```example Uniform current inside a wire
:::given
Long wire of radius $a$, current $I$ spread uniformly.
:::find
$H$ at $\rho < a$.
:::idea Inside the wire your circle holds only part of the current, as much as its share of the area.
:::step Enclosed fraction = area ratio
$I_{enc} = I\dfrac{\pi\rho^2}{\pi a^2} = I\dfrac{\rho^2}{a^2}$
:::step $H\cdot2\pi\rho = I\rho^2/a^2$
$H = \dfrac{I\rho}{2\pi a^2}$
:::answer
$H$ grows **linearly** from 0 at the centre to $I/2\pi a$ at the surface, then falls as $1/\rho$ outside.
:::remember **Inside: grows with ρ. Outside: 1/ρ.**
```

```example Non-uniform current density
:::given
Long cylinder of radius $b$ along $z$; $\mathbf J = J_ar^3\,\hat z$ for $r < b$.
:::find
$H$ at $r < b$.
:::idea The current is not even, so add it up ring by ring. Then Ampère as always.
:::step Current in a thin ring of radius $r'$, width $dr'$: $J\times$ ring area
$J_ar'^3\times2\pi r'\,dr'$
:::step Add up from 0 to $r$
$I_{enc} = 2\pi J_a\int_0^r r'^4\,dr' = 2\pi J_a\dfrac{r^5}{5}$
:::step Ampère: $H\cdot2\pi r = I_{enc}$
$H = \dfrac{2\pi J_ar^5/5}{2\pi r}$
:::step Simplify
$H = \dfrac{J_ar^4}{5}$
:::answer
$\mathbf H = \dfrac{J_a}{5}r^4\,\hat\phi$. Check: 0 at the centre ✓; check by curl: $\dfrac1r\dfrac{d}{dr}(rH) = \dfrac1r\cdot\dfrac{5J_ar^4}{5} = J_ar^3$ ✓.
:::remember **I_enc = ∫J·2πr dr.**
```

![Magnetic field of a long round wire, inside and outside](fig:em3-wire)

## Coaxial cable, solenoid and toroid

```formula
| Shape | Path | $H$ |
|---|---|---|
| Coaxial cable, between conductors | circle of radius $\rho$ | $\dfrac{I}{2\pi\rho}$; outside the outer conductor: 0 (net current 0) |
| Long solenoid, $n$ turns/m | rectangle, one side inside | $nI$ inside, 0 outside |
| Toroid, $N$ turns, radius $\rho$ inside the core | circle inside the core | $\dfrac{NI}{2\pi\rho}$ inside, 0 outside |
```

## Parallel strips: inductance per metre

Two wide strips of width $w$, a distance $d$ apart, carrying $+I$ and $-I$ (a parallel-plate line). Each strip is a current sheet with $K = I/w$. Between them the two fields add ($H = K$); outside they cancel ($H \approx 0$).

```formula
$$H = \frac{I}{w}\ \text{(between)}, \qquad \text{flux per metre} = \mu_0\frac{I}{w}d, \qquad L = \frac{\mu_0d}{w}\ \text{H/m}$$
```

```remember
- Inductance per metre $\propto$ separation $d$: halve the separation → **$L/2$**.
- Capacitance per metre $= \varepsilon w/d$ goes the other way (doubles). Always $LC = \mu\varepsilon$.
```

## How the exam asks it

```remember
- $\oint\mathbf H\cdot d\mathbf l = I_{enc}$; point form $\nabla\times\mathbf H = \mathbf J$.
- Choose a path where $H$ is constant along it.
- Inside a uniform wire $H \propto \rho$; outside $\propto 1/\rho$.
- Non-uniform $J$: integrate over rings to get $I_{enc}$.
- Coax outside, solenoid outside, toroid outside: $H = 0$.
- Strip line $L = \mu_0d/w$.
```

```watchout
- With non-uniform $J$, do not multiply $J$ by the area; integrate.
- Only the **enclosed** current counts.
```

**Typical GATE-style question:** The magnetic field inside a long solenoid with n turns per metre carrying current I is (A) μ₀nI (B) μ₀I/n (C) μ₀nI/2 (D) zero. Answer: (A)
