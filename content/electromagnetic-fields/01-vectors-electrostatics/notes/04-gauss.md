## The idea: count the lines

Adding up tiny pieces, as in the last lesson, works but is slow. Gauss found a way to get many of those answers in one line. His idea is so simple that you could have it yourself.

Suppose each coulomb sends out one coulomb of "lines". Now put any closed bag round the charge, a ball, a box or a crumpled sack. Every line that starts inside must come out through the bag somewhere. So **the number of lines coming out tells you the charge inside**. The shape of the bag does not matter. A charge outside sends its lines in at one side and out at the other, so in total it gives nothing.

That is Gauss's law. The rest of this lesson only puts it into numbers.

![A line from an inside charge leaves the bag once; a line from an outside charge goes in and out again](fig:em1-flux-bag)

## Electric flux and flux density

We need a quantity that counts lines for each square metre. $\vec E$ is not perfect for this, because $E$ depends on the material: put the same charge in water and $E$ falls to $1/80$, though the charge is still the same. So take the material out by multiplying with $\varepsilon$:

$$\vec D = \varepsilon\vec E = \varepsilon_0\varepsilon_r\vec E$$

For a point charge, $D = \varepsilon\times\dfrac{Q}{4\pi\varepsilon r^2} = \dfrac{Q}{4\pi r^2}$. The $\varepsilon$ is gone. What is left is simply the charge divided by the area of the ball: **coulombs of lines per square metre**. That is why it is called the electric flux **density**, with unit C/m².

The **flux** $\psi$ through a surface is (density) × (area), but only the part of $\vec D$ that goes **through** counts, not the part that slides along. A net held edge-on to the wind catches nothing. So

$$\psi = \int_S\vec D\cdot d\vec S$$

where $d\vec S$ is a small area with its arrow square to the surface, pointing outwards.

```definition
- **Electric flux density** $\vec D = \varepsilon_0\varepsilon_r\vec E$, unit C/m². It depends only on the free charges, not on the material.
- **Electric flux** $\psi = \int_S\vec D\cdot d\vec S$, unit C. Only the part normal to the surface counts.
```

```example Worked example 1: flux through one side of a box (GATE 2020 idea)
$\vec D = 15\,\vec a_r + 2r\,\vec a_\phi - 3rz\,\vec a_z$ C/m² in cylindrical coordinates. Find the flux going out through the curved wall of the cylinder $r = 2$ m, $0 \le z \le 5$ m.
:::given $\given{D_r = 15},\ \given{r = 2\ \text{m}},\ \given{h = 5\ \text{m}}$
:::find $\psi$ through the curved wall
:::idea The curved wall faces outwards, along $\vec a_r$. So only the $\vec a_r$ part goes through it. The two other parts slide along the wall.
:::step The part through the wall.
$\vec D\cdot\vec a_r = 15$ C/m², the same everywhere on it
:::step Area of the curved wall.
$2\pi rh = 2\pi\times2\times5 = 20\pi$ m²
:::step Multiply.
$15\times20\pi = 300\pi$
:::answer $\ans{\psi = 300\pi \approx 942\ \text{C}}$
:::more **Rain on a wall:** only the part that hits it wets it; what falls along the wall does not.

**Wrong turns**
- Adding all three parts.
- Area of the lids: $\pi r^2$.
- "Total flux of the closed cylinder": then top and bottom count too: $D_z = -3rz$: bottom (z = 0): 0. Top (z = 5): $\int_0^2(-15r)\,2\pi r\,dr = -80\pi$. Total: 220π = 691 C.

**Check with the divergence:** $\dfrac{1}{r}\dfrac{d(15r)}{dr} + 0 - 3r = \dfrac{15}{r} - 3r$; over the volume: $5\times2\pi\int_0^2(15 - 3r^2)\,dr = 10\pi(30 - 8) = 220\pi$ ✓.

**Which area for which direction?**

| face looks along | area piece |
|---|---|
| r | $r\,d\phi\,dz$ |
| φ | $dr\,dz$ |
| z | $r\,dr\,d\phi$ |

The letter of the direction never appears in its own piece as a "d".
:::remember **First ask which way the surface faces. Only that part of D counts.**
```

## Gauss's law

Now the check with numbers. Put $Q$ in the centre of a ball of radius $r$. The density on the ball is $Q/4\pi r^2$, the area is $4\pi r^2$. Multiply: the flux is exactly $Q$. The radius cancels, because the lines thin out as fast as the ball grows.

**And for a bag of any shape?** Take a narrow cone from the charge. It cuts out a small patch of the ball, and a patch of the bag further out. If the bag is $n$ times further, its patch is $n^2$ times larger, but $D$ is $n^2$ times weaker. If the patch is tilted, it is larger still, but only the part of $\vec D$ square to it counts, and that is smaller by the same factor. So each cone carries the same flux through both. The bag gets exactly what the ball gets: $Q$.

$$\oint_S\vec D\cdot d\vec S = Q_{\text{enclosed}}$$

### The same law at one point

Take a very small bag of volume $dv$. The charge in it is $\rho_vdv$, and the outflow for each unit of volume is the divergence. So

$$\nabla\cdot\vec D = \rho_v$$

In words: **where lines begin, there is charge**. This is the first of Maxwell's four equations. Its magnetic partner is $\nabla\cdot\vec B = 0$: magnetic lines never begin anywhere, because there is no single magnetic pole.

```formula
- **Integral form**: $\displaystyle\oint_S \vec D \cdot d\vec S = Q_{\text{enclosed}} = \int_V \rho_v\,dv$.
- **Point form**: $\nabla \cdot \vec D = \rho_v$. In a uniform material $\nabla \cdot \vec E = \dfrac{\rho_v}{\varepsilon}$.
- Flux of $\vec D$ = $Q$. Flux of $\vec E$ = $Q/\varepsilon_0$.
```

```example Worked example 2: charge density from a field (GATE 2020 idea)
Inside a dielectric with $\varepsilon_r = 2$, $\vec E = 3r\,\vec a_r + \dfrac{5}{r}\vec a_\phi + 6\,\vec a_z$ V/m (cylindrical). Find the volume charge density.
:::given $\given{\varepsilon_r = 2},\ \given{E_r = 3r},\ \given{E_\phi = 5/r},\ \given{E_z = 6}$
:::find $\rho_v$
:::idea Where field lines begin, there is charge. The divergence counts them. A part that does not change along its own direction gives nothing.
:::step Radial part: $\dfrac1r\dfrac{d}{dr}(r\times3r)$.
$\dfrac1r\dfrac{d(3r^2)}{dr} = \dfrac{6r}{r} = 6$
:::step $\phi$ part: $5/r$ does not change with $\phi$.
$0$
:::step $z$ part: 6 does not change with $z$.
$0$
:::step $\rho_v = \varepsilon_0\varepsilon_r\nabla\cdot\vec E$.
$2\varepsilon_0\times6 = 12\varepsilon_0$
:::answer $\ans{\rho_v = 12\varepsilon_0\ \text{C/m}^3}$
:::more **Why is the radial part 6 and not 3?** The wall of a cylinder also grows with r: more room to fill: so more charge is needed than the slope alone says.

**Wrong turns**
- $\dfrac{d(3r)}{dr} = 3$: 6ε₀ in the end: the plane formula.
- $\varepsilon_r$ forgotten: 6ε₀.
- $\dfrac5r$ differentiated by r: −5/r²: it belongs to φ.

**Total charge in 1 m of a cylinder of radius 2 m:** density × volume: $12\varepsilon_0\times4\pi = 48\pi\varepsilon_0$. By the wall: $D_r = 2\varepsilon_0\times6 = 12\varepsilon_0$; area $4\pi$: the same ✓.

**A hidden point:** the φ part $\dfrac5r$ goes in circles: curl? $\dfrac1r\dfrac{d(r\cdot5/r)}{dr} = 0$ ✓: so the field can be electrostatic except on the axis. With $5r$ it could not.
:::remember **ρ = div D. Don't forget ε_r.**
```

### Flux through a plane

Put a charge above an endless floor. Half of its lines go down and half go up. Every line that goes down, even one that is almost level, hits the floor somewhere. So the floor catches exactly **half** the charge, at whatever height the charge is.

```example Worked example 3: flux through a plane (GATE 2008)
Charges of 10 μC at (1, 1, 0) and 20 μC at (−1, −1, 0). Find the total electric flux through the plane $z = 20$.
:::given $\given{Q_1 = 10\ \mu\text{C}},\ \given{Q_2 = 20\ \mu\text{C}}$, both in $z = 0$
:::find flux through $z = 20$
:::idea An endless plane catches the upper half of the lines of every charge below it. Where they sit does not matter.
:::step Half of each.
$\psi = \tfrac12(10 + 20)$
:::answer $\ans{\psi = 15\ \mu\text{C}}$
:::more **A lamp under an endless ceiling:** half of its light goes up, half down, whether it hangs 1 m or 20 m below.

**Wrong turns**
- 30 µC: a closed surface.
- Using 20 or the coordinates in a formula.
- "Farther away, so less": the light is weaker at each place, but the plane is endless.

**If one charge were above the plane** (say at z = 25): its flux goes through **downwards**: subtract: $\frac12(10 - 20) = -5$.

**Other shares of a charge**

| charge sits | share through |
|---|---|
| middle of a cube | one face: 1/6 |
| corner of a cube | the whole cube: 1/8; each far face 1/24 |
| middle of a face | the cube: 1/2 |

**Flux of D or of E?** D: in coulomb, as here. E: divide by ε₀.
:::remember **Endless plane: half the charge. All the coordinates are decoration.**
```

## Using Gauss's law: sphere, line and sheet

Gauss's law gives the **total** flux. To get the field at one point we need to know that $D$ is the same all over the bag. So choose the bag to match the shape of the charge. Then (flux) = $D$ × (area), and one division gives the field.

![Choosing the Gaussian surface for a point, a line and a sheet of charge](fig:em1-gauss)

**The endless line.** By symmetry $\vec D$ points straight away from the wire. Bag: a tin can of radius $r$ and length $l$ round the wire. Nothing goes through its flat ends, since $\vec D$ slides along them. Through the curved wall: $D\times2\pi rl$. Charge inside: $\rho_Ll$. So $D = \dfrac{\rho_L}{2\pi r}$ and $E = \dfrac{\rho_L}{2\pi\varepsilon_0r}$. The whole integral of the last lesson in one line!

**The endless sheet.** Bag: a small flat tin (a pill-box) through the sheet, with lid area $A$. $\vec D$ leaves through **both** lids: $2DA$. Charge inside: $\rho_sA$. So $D = \rho_s/2$ and $E = \dfrac{\rho_s}{2\varepsilon_0}$. The 2 is there because the lines share themselves between two sides.

**The ball with charge spread evenly through it** (an insulator). Radius $a$, total charge $Q$. Bag: a ball of radius $r$.

- **Outside**, $r > a$: the bag holds all of $Q$. So $E = \dfrac{Q}{4\pi\varepsilon_0r^2}$, just as if all of it sat in the centre.
- **Inside**, $r < a$: the bag holds only the charge within $r$. Charge goes with volume, so it is $Q\dfrac{r^3}{a^3}$. The area is $4\pi r^2$. Divide:

$$E = \frac{Qr^3/a^3}{4\pi\varepsilon_0r^2} = \frac{Qr}{4\pi\varepsilon_0a^3}$$

So inside, the field **rises in a straight line** from zero at the centre. Volume grows as $r^3$, the wall only as $r^2$, so one $r$ is left.

![Field of a charged insulating ball: a straight rise inside, a 1/r² fall outside; a conducting ball has zero field inside](fig:em1-sphere-graph)

If the ball holds electrons, the same graph is turned upside down, since $E_R$ is negative (GATE 2025).

```formula
| Charge | Bag | $E$ |
|---|---|---|
| Point $Q$ | ball | $\dfrac{Q}{4\pi\varepsilon_0 r^2}$ |
| Even charge in a ball, outside | ball | $\dfrac{Q}{4\pi\varepsilon_0 r^2}$ |
| Same, inside | ball | $\dfrac{Qr}{4\pi\varepsilon_0a^3} = \dfrac{\rho_vr}{3\varepsilon_0}$ |
| Endless line $\rho_L$ | can | $\dfrac{\rho_L}{2\pi\varepsilon_0 r}$ |
| Endless sheet $\rho_s$ | pill-box | $\dfrac{\rho_s}{2\varepsilon_0}$ |
| Just outside a conductor | pill-box | $\dfrac{\rho_s}{\varepsilon_0}$ |
```

```example Worked example 4: inside and outside a charged insulating ball
A solid insulating ball of radius 10 cm carries 4 nC, spread evenly. Find $E$ at 5 cm and at 20 cm from the centre.
:::given $\given{Q = 4\ \text{nC}},\ \given{a = 0.1\ \text{m}}$
:::find $E$ at 0.05 m and at 0.2 m
:::idea Only the charge inside your bag counts. At half the radius the bag holds one eighth.
:::step $kQ$.
$9\times10^9\times4\times10^{-9} = 36$
:::step At 5 cm: charge in the bag.
$\left(\tfrac{5}{10}\right)^3 = \tfrac18$ of $Q$
:::step Field at 5 cm.
$\dfrac{36/8}{0.05^2} = \dfrac{4.5}{0.0025} = 1800$ V/m
:::step Field at 20 cm: all of $Q$.
$\dfrac{36}{0.2^2} = \dfrac{36}{0.04} = 900$ V/m
:::answer $\ans{1800\ \text{V/m inside},\ 900\ \text{V/m outside}}$
Check with the surface: $36/0.01 = 3600$. Half the radius gives half of it, 1800. Double the radius gives a fourth, 900.
:::more **Down a shaft into the ball:** with every step the shells above you no longer pull. In the centre: nothing left: field zero.

**Wrong turns**
- Inside with the full charge: $\dfrac{36}{0.0025} = 14\,400$.
- Half the radius = half the charge.
- "Inside E = 0": only for a **metal** ball: its charge sits on the skin.

**The curve:** straight line up to 3600 V/m at the skin, then falling with 1/r²: draw it once: GATE shows four pictures and asks which belongs to the insulating ball, which to the metal one.

**Same value inside and outside:** 900 V/m also at 2.5 cm.

**Potential of the centre:** 1.5 times that of the skin: $1.5\times\dfrac{36}{0.1} = 540$ V.

**For a long cylinder:** inside also ∝ r, outside ∝ 1/r.
:::remember **Find the surface value first. Then: ×r/a inside, ×(a/r)² outside.**
```

```example Worked example 5: charge that is not spread evenly
A ball of radius $a$ has $\rho_v = \rho_0\dfrac{r}{a}$. Find $E$ inside.
:::given $\given{\rho_v = \rho_0r/a}$
:::find $E(r)$ for $r < a$
:::idea The charge in the bag must now be added shell by shell. The rest is the same.
:::step Charge of a shell of radius $x$.
$\rho_0\dfrac xa\times4\pi x^2dx$
:::step Add from 0 to $r$.
$Q_{\text{in}} = \dfrac{4\pi\rho_0}{a}\times\dfrac{r^4}{4} = \dfrac{\pi\rho_0r^4}{a}$
:::step Gauss: divide by $\varepsilon_0\times4\pi r^2$.
$E = \dfrac{\pi\rho_0r^4/a}{4\pi\varepsilon_0r^2}$
:::answer $\ans{E = \dfrac{\rho_0r^2}{4\varepsilon_0a}}$
:::more **The fruit with a hard rind:** little charge in the middle, much at the skin: so the field in the middle starts slowly: ∝ r² instead of r.

**Wrong turns**
- $\rho_v\times\frac43\pi r^3$: density not constant: gives $\dfrac{\rho_0r^2}{3\varepsilon_0a}$: a popular wrong option (3 instead of 4).
- Integrating to a instead of r.

**Rule for $\rho = Cr^n$:** $E = \dfrac{C\,r^{n+1}}{(n + 3)\varepsilon_0}$: n = 0: $\dfrac{\rho r}{3\varepsilon_0}$; n = 1: the 4 of this example ✓.

**Test by going back:** $\dfrac{1}{r^2}\dfrac{d}{dr}\left(r^2\dfrac{\rho_0r^2}{4a}\right) = \dfrac{\rho_0r}{a}$ ✓.

**Outside:** the whole charge $\pi\rho_0a^3$: $E = \dfrac{\rho_0a^3}{4\varepsilon_0r^2}$. At r = a both give $\dfrac{\rho_0a}{4\varepsilon_0}$ ✓: they must meet at the skin.
:::remember **Uneven charge: integrate the charge, then use Gauss as usual.**
```

## Conductors in electrostatics

A metal is full of electrons that are free to walk. This one fact explains everything here.

**The field inside is zero.** Suppose there were a field inside. The free electrons would feel it and move. They keep moving until they have piled up in such places that their own field cancels it everywhere inside. That takes far less than a nanosecond. "At rest" means this has already happened. So at rest, $E = 0$ inside.

**Extra charge sits on the outer surface.** Draw a bag just under the skin of the metal. $E$ is zero all over it, so the flux is zero, so the charge inside is zero. The extra charge can only be outside this bag, on the skin. So a million electrons put on a solid metal ball spread evenly over its **outer surface** (GATE 2017).

**The field is square to the surface.** If it had a part along the surface, the surface charges would slide. They have stopped, so there is no such part.

**Its size just outside is $\rho_s/\varepsilon_0$.** Take a pill-box, half in the metal and half out. The inner lid gives nothing ($E = 0$ there). Only the outer lid counts: $DA = \rho_sA$. This is twice the field of a single sheet, because here all the lines go to one side.

**A charge inside a hollow.** Hang $+q$ in the hollow of a metal shell. Draw the bag **within the metal**. $E = 0$ on it, so the total charge inside must be zero. So the inner wall must have pulled up $-q$. The shell was neutral, so $+q$ is left over for the outer wall.

![A charge +q in the hollow of a metal shell draws −q to the inner wall and leaves +q on the outer wall](fig:em1-hollow)

**An empty hollow** has no field at all, whatever stands outside. That is a Faraday cage, and why you are safe in a car when lightning strikes.

**Sharp points.** Take a big ball (radius $a$) and a small ball (radius $b$), joined by a long wire. They have the same potential $V$. In lesson 5 you will see that the field at a ball's surface is $V/\text{radius}$. So the **small** ball has the stronger field. A sharp tip is like a very small ball: there the field is strongest, and there the air breaks down first. Corona and the tip of a lightning rod come from this. In a picture of two electrodes at one potential, look for the most sharply bent point that faces outwards. A point between two electrodes of the **same** potential is shielded, so the field is weak there (GATE 2016).

```remember
- In a conductor at rest: $E = 0$ inside, one potential everywhere, extra charge only on the outer surface.
- Just outside: $\vec E$ is normal to the surface, $E = \rho_s/\varepsilon_0$.
- $+q$ in a hollow: $-q$ on the inner wall, $+q$ on the outer wall.
- The field is strongest at sharp points.
```

```example Worked example 6: flux out of a charged metal ball (GATE 2014)
A hollow metal ball of radius $r$ is at 1 V. Find the total electric flux out of a concentric ball of radius $R > r$.
:::given $\given{V = 1\ \text{V}},\ \given{\text{radius } r}$
:::find $\psi$
:::idea The flux is the charge inside, whatever $R$ is. So find the charge that gives 1 V.
:::step Potential of a charged ball (lesson 5).
$V = \dfrac{Q}{4\pi\varepsilon_0r}$
:::step Solve for $Q$ with $V = 1$.
$Q = 4\pi\varepsilon_0r$
:::answer $\ans{\psi = 4\pi\varepsilon_0r}$ coulomb. $R$ does not appear.
:::more **Two things in the question look alike:** r (the metal ball) and R (your imagined bag). Only the first makes the charge.

**Wrong turns**
- $4\pi\varepsilon_0R$: the bag's size.
- Flux of E instead of D: $4\pi r$ (without ε₀): read which one is asked.
- Charge zero, "since it is hollow": the charge sits on the outer skin; hollow or solid does not matter.

**Number:** r = 9 cm: $\dfrac{0.09}{9\times10^9} = 10$ pC: a very small charge for one volt.

**The word for $4\pi\varepsilon_0r$:** capacitance of a ball: Q = CV: 9 cm ↔ 10 pF, 1 cm ↔ 1.1 pF, the whole earth ↔ 0.7 mF: astonishingly little.

**With a dielectric around:** times $\varepsilon_r$.
:::remember **Flux = charge inside. The size of the outer bag never matters.**
```

```watchout
- Outside charges do change the field at a point of the bag. It is only the **total** flux that they do not change.
- Zero total flux does not mean zero field.
- Inside a charged **insulator** $E$ grows as $r$. Inside a **conductor** it is zero.
- $\oint\vec D\cdot d\vec S = Q$, but $\oint\vec E\cdot d\vec S = Q/\varepsilon_0$.
- Sheet of charge: $\rho_s/2\varepsilon_0$. Skin of a conductor: $\rho_s/\varepsilon_0$.
```

## The reason behind each result

- **Total flux = charge inside:** lines thin out as $1/r^2$ while the wall grows as $r^2$.
- **Outside charges give nothing:** their lines go in and come out.
- **$\nabla\cdot\vec D = \rho_v$:** Gauss's law for a very small bag.
- **Inside a ball $E \propto r$:** charge grows as $r^3$, area as $r^2$.
- **Everything about conductors:** free electrons move until no field is left inside.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- $\oint\vec D\cdot d\vec S = Q$; $\nabla\cdot\vec D = \rho_v$. Unit of $D$: C/m².
- Field inside a hollow charged conductor: zero. Charge sits on the outer surface.
- $+q$ in a hollow conductor: inner wall negative, outer wall positive.
- Line charge: $E \propto 1/r$.

### What GATE asks
<!-- exam: gate -->

- Field inside a uniformly charged ball, as a formula (2007) or as a graph (2025).
- $\rho_v$ from a given field in cylindrical form (2020). Watch $\varepsilon_r$ and the $r$ inside the bracket.
- Flux through a plane or a curved wall (2008, 2020).
- Where the field on an electrode is strongest (2016). Where the charge goes (2017).
- Divergence of $\vec D$ is $\rho_v$, divergence of $\vec B$ is 0 (2006).

**Typical GATE-style question:** The electric field at a distance r from an infinite line charge varies as (A) 1/r² (B) 1/r (C) r (D) independent of r. Answer: (B)
