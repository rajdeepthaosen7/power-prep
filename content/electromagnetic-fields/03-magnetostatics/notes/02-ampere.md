## The idea: walk round the current

Biot and Savart always works, but it needs an integral each time. With charges we had the same trouble, and Gauss saved us: count the lines through a closed **bag**. For magnetic fields a bag does not help, because the lines are closed loops and simply pass through.

But look at the endless wire again: $H = \dfrac{I}{2\pi\rho}$. Multiply by the length of the circle, $2\pi\rho$. The result is $I$, **for every circle, small or large**. Ampère saw what this means: *walk once round a current, add up the field along your way, and you always get the current itself.*

## Ampère's circuital law

```definition
$$\oint\vec H\cdot d\vec l = I_{\text{enclosed}}$$
Add up the part of $\vec H$ along a **closed path**. You get the current that passes **through** the path.
```

**Is it true for any path, not only a circle?** Take a crooked path round the wire. The field points along the circle, so only the part of each step along the circle counts. A step that covers the angle $d\phi$ at the distance $\rho$ has the part $\rho\,d\phi$. So it gives $\dfrac{I}{2\pi\rho}\times\rho\,d\phi = \dfrac{I}{2\pi}d\phi$. The distance is gone. Once round is $2\pi$, so you always get $I$. If the wire is **outside** the path, the angle goes forward and then back, in total 0, and you get nothing.

![A path round the wire turns by 360°, a path beside it turns forward and back](fig:em3-ampere)

**How to use it.** The law is always true, but it is only **useful** if you can take $H$ out of the integral. So choose a path on which $H$ has the same size everywhere and runs along the path (or stands square to it, and then gives 0). This needs symmetry: a long wire, a cylinder, a sheet, a solenoid, a ring.

### Point form

Take a very small loop. The circulation for each unit of area is the **curl**. The current for each unit of area is $\vec J$. So

```formula
$$\nabla\times\vec H = \vec J$$
Where current flows, the field has a curl. Where there is no current, $\nabla\times\vec H = 0$.
```

Compare: $\nabla\cdot\vec D = \rho_v$ says "lines begin where there is charge". $\nabla\times\vec H = \vec J$ says "lines circle where there is current".

```example Worked example 1: current density from H (GATE 2022 idea)
$\vec H = x^2\vec a_x + x^2y^2\vec a_y + x^2y^2z^2\vec a_z$ A/m. Find $|\vec J|$ at $(1, 2, 1)$.
:::given $\given{H_x = x^2,\ H_y = x^2y^2,\ H_z = x^2y^2z^2}$
:::find $|\vec J|$
:::idea $\vec J$ is the curl. Each part is a difference of two cross slopes.
:::step $J_x = \partial H_z/\partial y - \partial H_y/\partial z$.
$2x^2yz^2 - 0 = 4$
:::step $J_y = \partial H_x/\partial z - \partial H_z/\partial x$.
$0 - 2xy^2z^2 = -8$
:::step $J_z = \partial H_y/\partial x - \partial H_x/\partial y$.
$2xy^2 - 0 = 8$
:::step The length of the arrow.
$\sqrt{16 + 64 + 64} = \sqrt{144}$
:::answer $\ans{|\vec J| = 12\ \text{A/m}^2}$
:::remember **J = curl H. First differentiate, then put in the numbers.**
```

## Field of a long straight wire again

By symmetry $H$ runs in circles and has the same size all round a circle. So $H\times2\pi\rho = I$, and $H = \dfrac{I}{2\pi\rho}$. One line instead of an integral.

## Inside a conductor

What if we go **into** the wire? Then our circle holds only a part of the current.

**Uniform current.** The part is the share of the area: $\dfrac{\pi\rho^2}{\pi a^2}$. So $H\times2\pi\rho = I\dfrac{\rho^2}{a^2}$ and

$$H = \frac{I\rho}{2\pi a^2}$$

It grows in a straight line from 0 at the centre to $\dfrac{I}{2\pi a}$ at the skin, and then falls as $1/\rho$ outside. (Compare the charged insulating ball: also straight up inside, then down.)

![Inside the wire H grows with ρ, outside it falls as 1/ρ](fig:em3-wire)

```example Worked example 2: uneven current (GATE 2022)
A long cylinder of radius $b$ has $\vec J = J_ar^3\,\vec a_z$. Find $\vec H$ for $r < b$.
:::given $\given{J = J_ar^3}$
:::find $\vec H$ inside
:::idea The current is not even, so "share of the area" is wrong. Add it ring by ring. Then Ampère as always.
:::step Current in a ring of radius $r'$ and width $dr'$.
$J_ar'^3\times2\pi r'dr' = 2\pi J_ar'^4dr'$
:::step Add from 0 to $r$.
$I_{\text{enc}} = 2\pi J_ar^5/5$
:::step Ampère.
$H\times2\pi r = 2\pi J_ar^5/5$
:::answer $\ans{\vec H = \dfrac{J_ar^4}{5}\,\vec a_\phi}$
:::remember **Uneven J: $I = \int J\,2\pi r\,dr$.** Check with the curl: $\dfrac1r\dfrac{d(rH)}{dr} = J_ar^3$. Good.
```

## Coaxial cable, solenoid and toroid

**Coaxial cable.** Between the conductors a circle holds the inner current: $H = \dfrac{I}{2\pi\rho}$. Outside, it holds $+I$ and $-I$, together 0. So **outside there is no field**. This is why a coaxial cable does not disturb its neighbours.

**Sheet.** A wide flat sheet carries $K$ amperes for each metre of width. By symmetry $H$ runs along the sheet, one way above and the other way below. Walk round a rectangle of width $w$ through the sheet: $Hw + Hw = Kw$, so $H = K/2$. The distance does not matter, just as with a charged sheet.

![Rectangle round a current sheet: two sides count](fig:em3-sheet)

**Solenoid.** Wind a wire into a long coil with $n$ turns for each metre. Inside, all turns push the same way; outside, near and far sides cancel. Take a rectangle with one long side $l$ inside and the other outside. Only the inner side counts: $Hl = nl\,I$, so $H = nI$. It is the same everywhere inside.

![Solenoid: only the side inside counts, and it encloses n·l turns](fig:em3-solenoid)

**Toroid.** Bend the solenoid into a ring. A circle inside the core passes $N$ turns: $H\times2\pi\rho = NI$. Outside it holds nothing or $+NI - NI$, so $H = 0$.

```formula
| Shape | $H$ |
|---|---|
| Coaxial cable, between | $\dfrac{I}{2\pi\rho}$; outside 0 |
| Sheet with $K$ A/m | $\dfrac K2$ on each side |
| Solenoid, $n$ turns/m | $nI$ inside, 0 outside |
| Toroid, $N$ turns | $\dfrac{NI}{2\pi\rho}$ in the core, 0 outside |
```

```example Worked example 3: a sheet (GATE 2023)
A sheet on the $x$-$y$ plane carries $\vec K = 5\vec a_x$ A/m. Find $H$ at $(1, 1, 1)$.
:::given $\given{K = 5\ \text{A/m}}$
:::find $|H|$
:::idea An endless sheet gives the same field at every distance. So the point does not matter.
:::step Half on each side.
$H = 5/2$
:::step Direction above the sheet: $\vec a_{\text{current}}\times\vec a_{\text{to point}} = \vec a_x\times\vec a_z$.
$-\vec a_y$
:::answer $\ans{H = 2.5\ \text{A/m, along}\ -y}$
:::remember **Sheet: K/2, no distance in it.**
```

## Parallel strips: inductance per metre

Two wide strips of width $w$ lie at the distance $d$ and carry $+I$ and $-I$. Each is a sheet with $K = I/w$. Between them the two halves add: $H = K$. Outside they cancel.

The flux between them, for each metre of length, is $B\times d = \mu_0\dfrac{I}{w}d$. Inductance is flux for each ampere:

```formula
$$H = \frac Iw\ \text{(between)}, \qquad L = \frac{\mu_0d}{w}\ \text{H/m}$$
```

```example Worked example 4: strips moved closer (GATE 2003)
Two wide strips with go and return current have the inductance $L$ per metre. Their distance is halved. What is the new inductance?
:::given $\given{d \to d/2}$
:::find new $L$
:::idea The field between them does not change, but there is only half the room for flux.
:::step $L = \mu_0d/w$, so it goes with $d$.
half
:::answer $\ans{L/2}$
:::remember **Closer conductors: less inductance, more capacitance.** For any such line $LC = \mu\varepsilon$.
```

## The reason behind each result

```remember
- **Ampère:** the field falls as $1/\rho$ just as the way round grows as $\rho$.
- **Outside currents give 0:** the angle goes forward and back.
- **Inside a wire $H \propto \rho$:** current grows with $\rho^2$, the circle with $\rho$.
- **Outside a coaxial cable 0:** the two currents cancel.
- **Sheet $K/2$:** two sides of the rectangle share it.
- **Solenoid $nI$:** only one side of the rectangle is in the field.
```

## How the exam asks it

### What APSC asks

```remember
- $\oint\mathbf H\cdot d\mathbf l = I_{enc}$; point form $\nabla\times\mathbf H = \mathbf J$.
- Solenoid $B = \mu_0nI$; toroid $\dfrac{\mu_0NI}{2\pi\rho}$.
- Outside a coaxial cable, a solenoid and a toroid: zero.
```

### What GATE asks

```remember
- $H$ inside a cylinder with uneven $J$: integrate over rings.
- $\vec J$ from a given $\vec H$ by the curl.
- Current sheet $K/2$; two sheets $K$ between them.
- Strip line: $L = \mu_0d/w$.
```

```watchout
- With uneven $J$, do not multiply $J$ by the area.
- Only the **enclosed** current counts for the integral. (Currents outside do change $H$ at single points, but not the sum.)
```

**Typical GATE-style question:** The magnetic flux density inside a long air-cored solenoid with n turns per metre carrying current I is (A) μ₀nI (B) μ₀I/n (C) μ₀nI/2 (D) zero. Answer: (A)
