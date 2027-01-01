## The idea: a line without an end

Break a bar magnet in two. You hope to get one piece with only a north pole and one with only a south pole. You get two smaller magnets, each with both. Break again: four magnets. You can go down to a single atom and never find a pole alone.

Why? Because a magnet is not made of poles at all. It is made of **tiny current loops** in its atoms, and the field of a current loop goes in on one side and out on the other. There is nothing at which a line could begin.

![Cut a magnet: every piece has both poles, and every line is a closed loop](fig:em3-divb)

## Magnetic flux

```definition
**Magnetic flux** through a surface is the total $\vec B$ passing through it:
$$\Phi = \int\vec B\cdot d\vec S\quad\text{in weber (Wb)}$$
```

## No magnetic charges: $\nabla\cdot\mathbf B = 0$

Put a closed bag anywhere in a magnetic field. Every line that goes in must also come out, since it has no end inside. So the total is always 0:

```formula
$$\oint\vec B\cdot d\vec S = 0 \quad\Longleftrightarrow\quad \nabla\cdot\vec B = 0$$
$$\nabla\cdot\vec B = \frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y} + \frac{\partial B_z}{\partial z}$$
```

This is **Gauss's law for magnetism**, one of the four Maxwell equations. A field without divergence is called **solenoidal**.

```example Worked example 1: find the unknown (GATE 2013)
$\vec B = 4x\,\vec a_x + 2ky\,\vec a_y + 8\,\vec a_z$ Wb/m². Find $k$.
:::given $\given{\vec B = 4x\,\vec a_x + 2ky\,\vec a_y + 8\,\vec a_z}$
:::find $k$
:::idea Every real $\vec B$ has zero divergence. That gives one equation for one unknown.
:::step The three slopes, each with its own letter.
$4$, $2k$, $0$
:::step Their sum must be 0.
$4 + 2k = 0$
:::answer $\ans{k = -2}$
:::more **Water without springs:** what flows in on one side must flow out on another.

**Wrong turns**
- 2k·y differentiated by x: 0.
- 8 counted: 4 + 2k + 8 = 0: k = −6: the constant has slope 0.
- k = −4.

**Meaning:** spreads in x by 4 per metre, must shrink in y by 4 ✓.

**Same for** incompressible flow, for J in steady state, for D without charge.

**Two unknowns?** Then the curl too: in a current-free region curl B = 0.

**Here:** curl B = 0 ✓ (each part depends only on its own letter): B = 4x a_x − 4y a_y: the field in the middle of a four-pole magnet (quadrupole), which focuses electron beams: plus a constant field.

**In GATE** this is a 20-second mark: write the three slopes, set the sum to zero.

**Through a closed box:** total flux 0: the integral form of the same.
:::remember **div B = 0 gives the unknown.**
```

```example Worked example 2: which one can be a magnetic field? (GATE 2021)
A: $10x\vec a_x + 20y\vec a_y - 30z\vec a_z$. B: $10y\vec a_x + 20x\vec a_y - 10z\vec a_z$. C: $10z\vec a_x + 20y\vec a_y - 30x\vec a_z$. D: $10x\vec a_x - 30z\vec a_y + 20y\vec a_z$.
:::given four fields
:::find the possible $\vec B$
:::idea Test the divergence of each. Only the slope of a part **along its own letter** counts.
:::step A: $10 + 20 - 30$.
$0$, possible
:::step B, C and D.
$-10$, $20$ and $10$, not possible
:::answer $\ans{\text{only A}}$
:::more **Four passports, only one real:** check one stamp only.

**Wrong turns**
- Slopes crosswise: ∂B_x/∂y: that is curl.
- B: 10y has slope 0 by x ✓; only −10 stays.
- Trusting "looks symmetrical".

**Second test?** Only if the region is free of current must curl be 0: not asked: A happens to have curl 0 too.

**For E fields:** the test is the other way: curl = 0: A ✓ also possible as E: such a charge-free field.

**D checked:** 10 + 0 + 0 = 10: −30z in y-part, 20y in z-part: no contribution; its curl: 20 + 30 = 50.

**Physical reason:** no magnetic north pole alone: cut a magnet: again two poles.

**If monopoles were found,** Maxwell's equation would become div B = ρ_m: people have searched since 1931 (Dirac): none so far.
:::remember **Magnetic field: divergence 0. Static electric field: curl 0.**
```

```example Worked example 3: in spherical form (GATE 2024)
In free space $\vec H = \dfrac{1}{r^3}(P\cos\theta\,\vec a_r + \sin\theta\,\vec a_\theta)$. Find $P$.
:::given $\given{H_r = P\cos\theta/r^3},\ \given{H_\theta = \sin\theta/r^3}$
:::find $P$
:::idea In free space $\vec B = \mu_0\vec H$, so $\vec H$ also has zero divergence. Use the spherical form.
:::step The $r$ part: $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}(r^2H_r)$ with $r^2H_r = P\cos\theta/r$.
$-P\cos\theta/r^4$
:::step The $\theta$ part: $\dfrac{1}{r\sin\theta}\dfrac{\partial}{\partial\theta}(\sin\theta H_\theta)$ with $\sin^2\theta/r^3$.
$2\cos\theta/r^4$
:::step The sum must be 0.
$-P + 2 = 0$
:::answer $\ans{P = 2}$
:::more **The earth's magnetic field in one formula:** at the poles twice as strong as at the equator.

**Wrong turns**
- 1/r² and 1/(r sin θ) factors left out: from plain slopes one gets −3P cos θ/r⁴ + cos θ/r⁴, so P = ⅓.
- sin θ·sin θ differentiated: 2 sin θ cos θ ✓.

**Test of "twice":** pole θ = 0: 2/r³; equator 1/r³ ✓: India near the equator: about 40 µT, Antarctica 65.

**Fall with distance:** 1/r³: ten times farther: a thousandth: why a small magnet acts only nearby.

**Electric dipole:** E = p/(4πεr³)(2 cos θ, sin θ): the same; antenna's near field as well.

**Curl is zero too:** (1/r)[∂(rH_θ)/∂r − ∂H_r/∂θ] = (1/r)[−2 sin θ/r³ + P sin θ/r³] = 0 for P = 2 ✓: second way, simpler derivatives! In free space without current both must hold.

**Coordinates:** learn the two divergence formulas (cylinder, sphere) once.
:::remember **This is the field of a small current loop (a magnetic dipole): $2\cos\theta$ along $r$, $\sin\theta$ along θ.** The field of a small electric dipole has the same shape.
```

## Boundary conditions

A field line passes from air into iron. What happens to it? We ask the same two small tests as with dielectrics. Only the letters change.

1. **A very flat box across the border.** $\oint\vec B\cdot d\vec S = 0$. Only the two lids count, so the part of $\vec B$ **across** the border is the same: $B_{1n} = B_{2n}$. There is no magnetic charge, so this is always true.
2. **A very thin loop across the border.** $\oint\vec H\cdot d\vec l = I_{\text{enc}}$. Only the two long sides count. If no current runs in the border itself, the part of $\vec H$ **along** the border is the same: $H_{1t} = H_{2t}$. If a surface current $K$ runs there, the difference is $K$.

```formula
| Part | Rule | So |
|---|---|---|
| Across | $B_{1n} = B_{2n}$ | $\mu_1H_{1n} = \mu_2H_{2n}$ |
| Along | $H_{1t} = H_{2t}$ | $\dfrac{B_{1t}}{\mu_1} = \dfrac{B_{2t}}{\mu_2}$ |
| Bending | $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\mu_1}{\mu_2}$ | angles from the normal |
```

![Lines leave iron almost square to its surface](fig:em3-boundary)

**What this means for iron.** Let $\mu_r = 1000$ and let a line meet the surface inside the iron at 80° from the normal. Then in air $\tan\theta = \tan80^\circ/1000 = 0.0057$, that is 0.3°. So **lines leave iron practically square to its surface**, whatever they do inside. This is the magnetic twin of "$\vec E$ leaves a conductor square to its surface". Machine designers use it: shape the iron, and you have shaped the field in the air gap.

```example Worked example 4: toroid round a wire (GATE 2016)
A ring of soft iron ($\mu_r = 100$) lies round a long wire with current $I$. Compare $B$ just inside and just outside the surface of the ring.
:::given $\given{\mu_r = 100}$
:::find $B_{\text{in}}/B_{\text{out}}$
:::idea The field of the wire runs in circles, and so does the surface of the ring. So the field is **along** the border.
:::step Along the border $H$ is the same.
$H_{\text{in}} = H_{\text{out}}$
:::step $B = \mu H$.
$B_{\text{in}}/B_{\text{out}} = \mu_r$
:::answer $\ans{100}$
:::more **Walking along the border of two countries:** the road (H) is one and the same, only the money (B) differs.

**Wrong turns**
- 1: "B is continuous": that is for the part **across**.
- 1/100.
- Thought that iron weakens H: no: circles around the wire: H = I/2πr by Ampère, whatever material.

**Numbers:** I = 100 A, r = 5 cm: H = 318 A/m: air 0.4 mT, iron 40 mT.

**If the ring had a small gap:** then the lines go **across** the gap faces: B is the same in iron and gap, and much smaller than 40 mT: gap rules.

**Use:** clamp ammeter, current transformer, ferrite ring on a laptop cable.

**Surface currents** of the magnetised iron carry the jump of B: (µ_r − 1)H.

**In dielectrics:** along: E the same; D jumps by ε_r: twin statement.
:::remember **First ask: along or across? Along: H same. Across: B same.**
```

```example Worked example 5: an iron cylinder along the field (GATE 2017)
A solid iron cylinder stands with its axis along a uniform field in air. What do the lines do?
:::given axis parallel to the field, $\mu_r$ large
:::find the shape of the lines inside
:::idea Iron offers an easy road for flux. Lines from the air around like to go through it.
:::step At the long side the field runs along the surface, so $H$ is the same and $B$ is $\mu_r$ times larger. Many more lines must be inside than would fit in the same air.
extra lines come in
:::step They can only come in through the ends. So near the ends the lines of the surrounding air bend in towards the iron.
they bend towards the axis
:::answer $\ans{\text{the lines bend closer to the cylinder axis}}$ (the answer GATE took)
:::more **A motorway beside country roads:** traffic from around bends toward it.

**Wrong turns**
- "Lines stay straight, as the axis is parallel": only for an endless one.
- "Lines bend away": that would be a superconductor or copper with ac (diamagnetic).

**How much stronger inside?** A long rod: up to µ_r times; a short one much less: ends have poles which weaken H inside: demagnetising factor: a ball of iron: only 3 times, whatever µ_r is.

**Everyday:** a nail near a magnet; magnetic shielding: a hollow iron ball leads the lines round its inside.

**Relay cores, transformer legs:** rods in coils: open rod: poor use; closed core: full µ_r.

**A hint for such picture questions:** (1) div B = 0: lines do not end, (2) lines prefer iron, (3) they leave iron nearly at right angles ✓ (next example: 79° → 45°, for large µ nearly 0°).
:::remember **Iron gathers flux.** For an endless cylinder the lines inside would be straight.
```

```example Worked example 6: numbers across a border
The plane $z = 0$ separates iron ($\mu_r = 5$, $z < 0$) from air ($z > 0$). In the iron $\vec B_1 = 10\vec a_x + 2\vec a_z$ mT. No current runs on the border. Find $\vec B_2$ in the air.
:::given $\given{\mu_{r1} = 5},\ \given{\vec B_1 = 10\vec a_x + 2\vec a_z}$
:::find $\vec B_2$
:::idea Across is $z$: $B$ stays. Along is $x$: $H$ stays, so $B/\mu$ stays.
:::step Across.
$B_{2z} = 2$ mT
:::step Along.
$B_{2x} = 10/5 = 2$ mT
:::answer $\ans{\vec B_2 = 2\vec a_x + 2\vec a_z\ \text{mT}}$. In the iron the line leaned 79° from the normal, in the air 45°.
:::more **Light entering water bends:** field lines do too, by a different rule.

**Wrong turns**
- B_2x = 50: multiplied.
- B_2z = 0.4.
- H and B mixed: "z: H stays".

**Law:** tan θ₁/tan θ₂ = µ₁/µ₂: 5/1 = 5 ✓ (tan 78.7° = 5, tan 45° = 1).

**With µ_r = 1000:** B₂x = 0.01: the line stands nearly at right angles on the iron: so an iron surface is almost an "equipotential": the basis for all drawings of air gaps.

**With a surface current** K along y: H₁x − H₂x = ±K: then B₂x changes: read the sentence "no current".

**Energy density:** iron (100 + 4)/(2 · 5µ₀), air 8/2µ₀: 10.4 against 4 (in units of 1/µ₀ × 10⁻⁶).

**H in air:** B₂/µ₀ = (1592, 0, 1592) A/m.

**Order of work:** split, treat each part by its rule, put together.
:::remember **In dielectrics E stays along and D across. Here H stays along and B across.**
```

## The reason behind each result

```remember
- **$\nabla\cdot\vec B = 0$:** magnets are made of current loops, so lines have no ends.
- **$B_n$ same:** a flat box, nothing begins inside.
- **$H_t$ same:** a thin loop, no current inside.
- **Lines leave iron square to its surface:** $\mu_r$ is very large.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $\oint\mathbf B\cdot d\mathbf S = 0$, $\nabla\cdot\mathbf B = 0$: no single poles, solenoidal field.
- Normal $B$ is continuous, tangential $H$ is continuous.
```

### What GATE asks

```remember
- An unknown constant from $\nabla\cdot\vec B = 0$, also in cylindrical or spherical form.
- Which field can be a magnetic field.
- $B$ on both sides of an iron surface.
```

```watchout
- Normal **B** is continuous, not normal **H**.
- $\nabla\cdot\vec H = 0$ only where $\mu$ is the same everywhere.
```

**Typical GATE-style question:** ∇ · B = 0 means (A) B is conservative (B) magnetic monopoles do not exist (C) B is zero everywhere (D) current is zero. Answer: (B)
