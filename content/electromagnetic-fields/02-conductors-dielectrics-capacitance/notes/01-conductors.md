## The idea: charges that are free to run

Take two bodies, a piece of copper and a piece of glass. In glass every electron is tied to its own atom. In copper each atom has let one electron go, and these free electrons wander through the metal like people in a crowded market.

Put both in an electric field. In glass the electrons only lean a little. In copper they **run**. What happens next depends on one question: is there a way round for them?

- **A closed path with a battery:** they keep running. This is **current**.
- **No path, only a lump of metal:** they run until they pile up on the skin, and then stop. This is the metal **at rest** (electrostatics).

Almost everything in this lesson comes from these two cases.

## Current and current density

### From one electron to the current in a wire

Without a battery the electrons rush about in all directions, so on average nothing moves. With a field $E$ along the wire, each electron gets a small push. It speeds up, hits an atom, loses its speed, and starts again. The result is a slow average walk along the wire, the **drift speed** $v_d$. A harder push gives a faster walk, so $v_d = \mu E$. The number $\mu$ is the **mobility**.

Now count. Let there be $n$ free electrons in each cubic metre, each with charge $e$. In one second every electron moves $v_d$ metres. So all the electrons in a length $v_d$ of the wire pass through the end face. That volume is $A v_d$, and it holds the charge $n e A v_d$. So

$$I = n e v_d A \quad\Rightarrow\quad J = \frac IA = n e v_d$$

$J$ is the **current density**, the current through each square metre. Put $v_d = \mu E$:

$$J = (n e\mu)E = \sigma E$$

The bracket belongs only to the material. It is the **conductivity** $\sigma$. So Ohm's law at a point is not a new law. It only says that the walk is as fast as the push.

![In one second, all the electrons in a length v_d of the wire cross the end face](fig:em2-drift)

```formula
$$I = \int_S\vec J\cdot d\vec S, \qquad \vec J = \sigma\vec E$$
$\vec J = \rho_v\vec v$ and $\sigma = ne\mu$.
$J$ in A/m², $\sigma$ in S/m. $\sigma$ of copper $= 5.8\times10^7$ S/m.
```

**From the point to the whole bar.** For a uniform bar of length $\ell$ and area $A$: $V = E\ell$ and $I = JA = \sigma EA$. Divide them, and $E$ cancels:

$$R = \frac VI = \frac{\ell}{\sigma A}$$

A long bar shares the voltage over more metres, so the push is weaker. A thick bar has more lanes. That is why $\ell$ is on top and $A$ is below.

```example Worked example 1: how fast do electrons walk?
A copper wire of 1 mm² carries 1 A. Copper has $8.5\times10^{28}$ free electrons per m³. Find the drift speed.
:::given $\given{I = 1\ \text{A}},\ \given{A = 10^{-6}\ \text{m}^2},\ \given{n = 8.5\times10^{28}\ \text{m}^{-3}},\ e = 1.6\times10^{-19}$ C
:::find $v_d$
:::idea The charge that passes in one second is the charge that stands in a length $v_d$ of the wire.
:::step Turn the formula round.
$v_d = I/(neA)$
:::step The free charge in 1 m³.
$ne = 8.5\times10^{28}\times1.6\times10^{-19} = 1.36\times10^{10}$ C/m³
:::step Divide.
$v_d = 1/(1.36\times10^{10}\times10^{-6}) = 7.4\times10^{-5}$ m/s
:::answer $\ans{v_d \approx 0.074\ \text{mm/s}}$
:::more **A full water hose:** open the tap and water comes out at the far end at once, though each drop has hardly moved.

**Wrong turns**
- mm² → m² with $10^{-3}$.
- "Speed of light": that is the signal.

**How long for 1 m?** 13 500 s: nearly four hours. With ac at 50 Hz they only shiver by less than a thousandth of a millimetre to and fro.

**Thinner wire, same current:** faster: v ∝ 1/A. In the thin filament of a lamp the electrons run 100 times faster: that is where they lose most energy.

**Mobility:** field here $E = \rho J = 1.7\times10^{-8}\times10^6 = 0.017$ V/m; $\mu = v/E = 0.0044$ m²/Vs. Check: $\sigma = ne\mu = 1.36\times10^{10}\times0.0044 = 6\times10^7$ S/m ✓.

**Chain to remember:** $J = nev = ne\mu E = \sigma E$: Ohm's law at a point.

**Random speed** of the electrons is over $10^6$ m/s: the drift is only a very faint wind in this storm.
:::remember **The electrons crawl. The lamp lights at once because the field, not the electron, travels fast, and every electron in the wire starts together.**
```

```example Worked example 2: current when J is not uniform (GATE type)
In a round wire of radius 1 mm the current density is $J = 4\times10^{12}\,r^2$ A/m² along the wire, with $r$ in metres. Find the total current.
:::given $\given{J = 4\times10^{12}r^2},\ \given{a = 10^{-3}\ \text{m}}$
:::find $I$
:::idea $J$ changes with $r$, so $J\times A$ is wrong. Cut the face into thin rings. On one ring $J$ is the same everywhere.
:::step Area of a ring of radius $r$ and width $dr$.
$dS = 2\pi r\,dr$
:::step Current through that ring.
$dI = 4\times10^{12}r^2\times2\pi r\,dr = 8\pi\times10^{12}r^3dr$
:::step Add the rings from 0 to $a$.
$I = 8\pi\times10^{12}\times a^4/4 = 2\pi\times10^{12}\times10^{-12}$
:::answer $\ans{I = 2\pi \approx 6.28\ \text{A}}$
:::more **Traffic on a round square:** little in the middle, dense at the edge: count ring by ring.

**Wrong turns**
- $J(a)\times\pi a^2 = 4\times10^6\times3.14\times10^{-6} = 12.6$ A: just twice.
- $\int4\times10^{12}r^2\,dr$: ring area forgotten.
- mm put in.

**Short check:** for $J = kr^n$: $I = J(a)\,\pi a^2\times\dfrac{2}{n + 2}$: n = 2: half ✓; n = 1: ⅔; n = 0: 1.

**Field inside at r:** the enclosed current ∝ r⁴: so $H = \dfrac{10^{12}r^4\cdot2\pi}{2\pi r} = 10^{12}r^3$: at the edge 1000 A/m = $\dfrac{I}{2\pi a}$ ✓: the usual second half of a GATE pair.

**When is J like this in reality?** Skin effect: more current outside.

**If J depended on φ too,** the element is $r\,dr\,d\phi$ and one integrates twice.

**Total charge from ρ(r)** in a long cylinder: the same rings.
:::remember **Uneven J: add rings of area $2\pi r\,dr$.**
```

### Continuity: charge is never lost

Put a closed bag round some charge. If current flows **out** of the bag, the charge inside must go **down** by the same amount each second. There is no other place it can come from.

$$\oint_S\vec J\cdot d\vec S = -\frac{dQ}{dt}$$

For a very small bag, the outflow per unit volume is the divergence. So at a point

$$\nabla\cdot\vec J = -\frac{\partial\rho_v}{\partial t}$$

If nothing is piling up (steady current), the right side is zero: what goes in comes out. For a bag round a joint of wires this is **Kirchhoff's current law**. So KCL is only the conservation of charge.

```formula
**Continuity equation:** $\nabla\cdot\vec J = -\dfrac{\partial\rho_v}{\partial t}$. Steady current: $\nabla\cdot\vec J = 0$ (this is KCL).
```

### How fast does charge reach the skin?
<!-- exam: gate -->

Drop some charge inside a conductor. The charges push each other apart, so they leave. How quickly? Put two facts together:

1. $\vec J = \sigma\vec E$, so $\nabla\cdot\vec J = \sigma\,\nabla\cdot\vec E = \dfrac{\sigma}{\varepsilon}\rho_v$ (Gauss).
2. Continuity: $\nabla\cdot\vec J = -\dfrac{\partial\rho_v}{\partial t}$.

So $\dfrac{\partial\rho_v}{\partial t} = -\dfrac{\sigma}{\varepsilon}\rho_v$. The charge falls at a rate that depends on how much is left. That is the same story as a capacitor emptying through a resistor, so the answer has the same shape:

$$\rho_v = \rho_0\,e^{-t/\tau}, \qquad \tau = \frac{\varepsilon}{\sigma}$$

$\tau$ is the **relaxation time**. For copper it is $8.85\times10^{-12}/5.8\times10^7 \approx 1.5\times10^{-19}$ s. The charge is at the skin before you can blink. For a good insulator it can be hours. **That is the real difference between a conductor and an insulator: how fast a charge can leave.**

```example Worked example 3: a charge inside rubber
Rubber has $\sigma = 10^{-15}$ S/m and $\varepsilon_r = 3$. How long until a charge inside falls to 37%?
:::given $\given{\sigma = 10^{-15}\ \text{S/m}},\ \given{\varepsilon_r = 3}$
:::find $\tau$
:::idea 37% is $e^{-1}$. So the time asked is exactly one relaxation time.
:::step Permittivity.
$\varepsilon = 3\times8.85\times10^{-12} = 2.66\times10^{-11}$ F/m
:::step Divide.
$\tau = 2.66\times10^{-11}/10^{-15} = 2.66\times10^4$ s
:::answer $\ans{\tau \approx 26{,}600\ \text{s} \approx 7.4\ \text{hours}}$
:::more **A drop of ink in honey and in water:** in both it spreads, only the time differs.

**Wrong turns**
- Time constant $\dfrac\sigma\varepsilon$.
- 5τ: for "practically zero" ✓, but 37% is asked: 1τ.
- $\varepsilon_r$ forgotten: 8850 s.

**The same as RC:** $R = \dfrac{d}{\sigma A}$, $C = \dfrac{\varepsilon A}{d}$: product $\dfrac\varepsilon\sigma$: the shape cancels: so for **any** two electrodes in one material: $RC = \dfrac\varepsilon\sigma$. This gives leakage resistances for free: cable with C = 1 µF, paper σ = 10⁻¹³, ε_r = 3.5: R = 310/10⁻⁶ = 310 MΩ.

**Conductor or insulator?** Compare τ with the time of interest: earth ($\sigma = 10^{-2}$, ε_r = 10): 9 ns: for 50 Hz a conductor, for 1 GHz an insulator. The test is $\dfrac{\sigma}{\omega\varepsilon}$: larger than 1: conductor.

**Safety:** plastic pipes for petrol stay charged for hours: therefore conducting additives.
:::remember **τ = ε/σ. Copper: about $10^{-19}$ s. Rubber: hours. This is why a balloon stays charged.**
```

## Conductors in electrostatic equilibrium

Now the second case: a lump of metal, no path round. Put it in a field that points to the right. The free electrons run to the left, against the field. The left face becomes negative, and the right face is left positive.

These two layers of charge make **their own field inside**, pointing from right to left, against the outside one. As long as any field is left inside, more electrons run and the layers grow. When do they stop? Only when the two fields cancel exactly. So in the end

$$\vec E_{\text{inside}} = 0$$

The metal did not block the field like a wall. **It built an equal and opposite field.**

![The charges run to the two faces until their own field cancels the outside field](fig:em2-shield)

Now the other facts follow one by one.

1. **No charge inside.** $E = 0$ everywhere inside, so $\nabla\cdot\vec D = \rho_v = 0$. Any extra charge must sit on the surface.
2. **One potential.** Moving a charge inside takes no work, because there is no field to push against. So the whole body is an **equipotential**.
3. **The field outside is square to the surface.** If it leaned, it would have a part along the surface, and that part would drive the surface electrons sideways. They would move until it is gone.
4. **The field just outside is $\rho_s/\varepsilon$.** A flat pillbox half in the metal: no flux in the metal side, so all of $\rho_s$ comes out on the other side.

```remember
In a conductor at rest (electrostatics):
- $\vec E = 0$ **inside**, and the charge density inside is zero.
- Extra charge sits on the **surface**.
- The body is an **equipotential**.
- Just outside, $\vec E$ is **normal** to the surface: $E_n = \rho_s/\varepsilon$, $E_t = 0$.
- Charge put inside reaches the surface in about $\tau = \varepsilon/\sigma$.
```

```example Worked example 4: why a sharp point leaks
Two metal balls of radius 10 cm and 2 cm are far apart, joined by a thin wire. Together they hold 12 nC. Find the charge and the surface field of each.
:::given $\given{R_1 = 0.1\ \text{m}},\ \given{R_2 = 0.02\ \text{m}},\ \given{Q_1 + Q_2 = 12\ \text{nC}}$
:::find $Q_1, Q_2, E_1, E_2$
:::idea The wire makes them one conductor, so they have the same potential. $V = kQ/R$, so the charge is shared in the ratio of the radii.
:::step Share the charge.
$Q_1/Q_2 = R_1/R_2 = 5$, so $Q_1 = 10$ nC and $Q_2 = 2$ nC
:::step The common potential.
$V = 9\times10^9\times10\times10^{-9}/0.1 = 900$ V
:::step The surface field of a ball: $kQ/R^2 = V/R$.
$E_1 = 900/0.1 = 9$ kV/m; $E_2 = 900/0.02 = 45$ kV/m
:::answer $\ans{Q_1 = 10\ \text{nC},\ Q_2 = 2\ \text{nC};\ E_1 = 9,\ E_2 = 45\ \text{kV/m}}$
:::more **Two lakes joined by a canal have one level,** but the small one has steeper banks.

**Wrong turns**
- 6 and 6 nC.
- Charge ∝ area: 25 : 1: no: ∝ radius.
- Field larger on the ball with more charge.

**In one row:** Q ∝ R; σ ∝ 1/R; E ∝ 1/R: small ball: five times the surface density ✓: check: $\varepsilon_0\times45\,000 = 398$ nC/m².

**When does it spark?** At 3 MV/m: small ball: V = 60 kV; the large one could stand 300 kV. So the smallest radius decides for the whole apparatus.

**Before joining,** if each had 6 nC: 540 V and 2700 V: after joining 900 V: 4 nC move to the large one; the lost energy: 9.7 µJ − 5.4 µJ = 4.3 µJ in the spark.

**In practice:** corona rings, round shield electrodes, polished bus bars; and the other way: sharp points where one **wants** the discharge: lightning rod, dust filters in power stations.
:::remember **Same V, so $E = V/R$: the smaller the radius, the stronger the field.** This is why a lightning rod is pointed and why high-voltage fittings are round.
```

## Method of images

### The problem, and the trick

Hold a charge $+Q$ at height $h$ above a large metal plate joined to earth. It pulls electrons up from the earth, and they spread on the plate, thick under the charge and thin far away. To find the field we need this spread. But the spread depends on the field. We are going in a circle.

Here is the trick. Forget the plate. Put a second charge $-Q$ at the mirror point, a depth $h$ below. Look at any point on the middle plane. It is **equally far** from $+Q$ and from $-Q$, so the two potentials cancel: $V = 0$ on the whole plane. But $V = 0$ is exactly what the earthed plate gives.

Above the plane, both problems have the same charge and the same potential at the border. There can be only one field that fits (this is the uniqueness theorem, below). So the field **above** the plate is the field of the pair.

![A charge above an earthed plate has the same field above it as the pair +Q and −Q](fig:em2-images)

```formula
Charge $+Q$ at height $h$ above an earthed plane $z = 0$: image $-Q$ at $z = -h$.
- Use it only **above** the plane. Inside the metal $E = 0$.
- **Force** on the charge: towards the plate, $F = \dfrac{Q^2}{4\pi\varepsilon(2h)^2}$. The distance is $2h$, not $h$.
```

```example Worked example 5: field between a charge and the ground (GATE 2018)
A charge of 1 nC is at (0, 0, 0.2) m. The plane $z = 0$ is a conducting ground plane. Find $E_z$ at (0, 0, 0.1) m.
:::given $\given{Q = 1\ \text{nC}},\ \given{h = 0.2\ \text{m}}$, the point is halfway down
:::find $E_z$
:::idea Remove the plate and put $-1$ nC at $z = -0.2$. Then use Coulomb twice.
:::step Field of the real charge, 0.1 m above the point. It pushes down.
$9\times10^9\times10^{-9}/0.1^2 = 900$ V/m, downwards
:::step Field of the image, 0.3 m below. It is negative, so it pulls down.
$9/0.3^2 = 100$ V/m, downwards
:::step Add. Both point the same way.
$900 + 100 = 1000$ V/m
:::answer $\ans{E_z \approx -1000\ \text{V/m}}$ (with $\varepsilon_0 = 8.85\times10^{-12}$: $-999.1$)
:::more **A mirror for charges:** the metal answers with a charge of the opposite sign at the mirrored place.

**Wrong turns**
- 900: image forgotten.
- 800: signs: the image is negative: it pulls **in the same direction** as the real one pushes.
- Image at 0.1 m below: it is as deep as the charge is high: 0.2.

**On the plate** (z = 0): $2\times\dfrac{9}{0.04} = 450$ V/m. Near the charge the field is large, at the plate still 450.

**Potential at the point:** $\dfrac{9}{0.1} - \dfrac{9}{0.3} = 60$ V; at the plate 0 ✓.

**Below the plate:** no field: the image is only a help for the space **above**. Do not use it below.

**Where is it used?** Capacitance of an overhead line to earth, antennas over ground, electric field under a 400 kV line (about 10 kV/m is the limit for people).

**Force on the charge:** distance 0.4 m: 56 nN: next example.
:::remember **Between the charge and the plate, both fields point to the plate. They add.**
```

```example Worked example 6: the force on the charge (APSC type)
A charge of 1 C is 1 m from an earthed metal plate. Find the force between them.
:::given $\given{Q = 1\ \text{C}},\ \given{h = 1\ \text{m}}$
:::find $F$
:::idea The plate pulls as if $-1$ C stood behind it. That image is 2 m away from the charge.
:::step Distance between charge and image.
$2h = 2$ m
:::step Coulomb.
$F = 9\times10^9\times1\times1/2^2$
:::answer $\ans{F = 2.25\times10^9\ \text{N, towards the plate}}$
:::more **You and your mirror image:** step one metre back, and he is two metres farther away.

**Wrong turns**
- $9\times10^9$: distance h.
- Repulsion: opposite signs always attract: also a negative charge is pulled to the plate.

**Energy to bring it to infinity:** $\dfrac{kQ^2}{4h} = 2.25\times10^9$ J: **half** of what two real charges at 2h would need (4.5): since only one of them is moved, the image goes by itself; the field fills only half of the space. A fine GATE trap.

**1 C is a fairy-tale number:** 2 million tonnes of force. Real: 1 µC at 1 cm: $\dfrac{9\times10^{-3}}{4\times10^{-4}} = 22.5$ N.

**Everyday:** a rubbed balloon sticks to the wall: in the wall charges shift: an "image" is created: dust on the TV, paint drops flying to an earthed car body (electrostatic painting).

**With a dielectric instead of metal:** the image is $\dfrac{\varepsilon_r - 1}{\varepsilon_r + 1}$ times weaker.
:::remember **Distance is 2h. The common mistake gives an answer 4 times too big.**
```

### The charge on the plate
<!-- exam: gate -->

The real charge on the plate is what makes the field, so let us find it. Take a point on the plate at distance $r$ from the foot of $Q$. The distance to $Q$ and to the image is $\sqrt{h^2 + r^2}$. Each gives a field $\dfrac{kQ}{h^2 + r^2}$. The parts along the plate cancel. The parts into the plate add, each with the factor $\dfrac{h}{\sqrt{h^2+r^2}}$:

$$E = \frac{2kQh}{(h^2 + r^2)^{3/2}} = \frac{Qh}{2\pi\varepsilon_0(h^2 + r^2)^{3/2}}\ \text{into the plate}$$

The skin of a conductor has $\rho_s = \varepsilon_0E_n$, so $\rho_s = -\dfrac{Qh}{2\pi(h^2 + r^2)^{3/2}}$. It is strongest at the foot. If you add it over the whole plate, you get exactly $-Q$: every line from $Q$ ends on the plate.

```example Worked example 7: field at a point on the plate (GATE 2014)
A charge of $32\pi\varepsilon_0\sqrt2$ C is at (0, 0, 2). The $x$-$y$ plane is a conducting plate. Find $\vec E$ at $(\sqrt2, \sqrt2, 0)$ just above the plate.
:::given $\given{Q = 32\pi\varepsilon_0\sqrt2},\ \given{h = 2}$, point at $r = \sqrt{2 + 2} = 2$ from the foot
:::find $\vec E$
:::idea On the plate only the part into the plate is left. Use the formula just derived.
:::step Constant part.
$Q/(4\pi\varepsilon_0) = 8\sqrt2$
:::step Distance to the charge, cubed.
$(h^2 + r^2)^{3/2} = 8^{3/2} = 16\sqrt2$
:::step Two equal parts, each with $h$ over the distance.
$E = 2\times8\sqrt2\times2/(16\sqrt2) = 2$
:::answer $\ans{\vec E = -2\,\vec a_z\ \text{V/m}}$
:::more **Two people pull at a post in slanted directions:** what is sideways cancels, what is downwards adds.

**Wrong turns**
- One charge only: 1.
- $(h^2 + r^2)^{3/2}$ with r = √2: the distance from the foot is $\sqrt{2 + 2} = 2$.
- A part along x, y: impossible on a conductor.

**Charge density there:** $\rho_s = \varepsilon_0E_n = -2\varepsilon_0$: negative: GATE's second question. Under the charge (r = 0): $E = \dfrac{2\times8\sqrt2}{4} = 5.66$: the largest.

**Sum over the whole plate:** exactly −Q ✓: all field lines of the charge end there.

**Formula:** $\rho_s = -\dfrac{Qh}{2\pi(h^2 + r^2)^{3/2}}$.

**How the numbers are made:** $32\pi\varepsilon_0\sqrt2$ looks terrible but is chosen so that all cancels: first divide by $4\pi\varepsilon_0$: 8√2: then it is simple arithmetic: the usual style of GATE field questions: do not be frightened.
:::remember **On an earthed plate the field is only normal, and it is twice the normal part of the single charge.**
```

### Two plates in a corner
<!-- exam: gate -->

Two earthed plates meet at 90°, and $+Q$ stands in the corner. One image is needed for each plate. But the image of plate 1 spoils the zero of plate 2, so it needs its own image too. This gives **three** images: $-Q$, $-Q$, and $+Q$ in the far corner. It is the same as the pictures you see of yourself in two mirrors in the corner of a lift. For an angle of $360^\circ/n$ with $n$ even there are $n - 1$ images.

![Charge in a 90° corner: two images of −Q and one of +Q](fig:em2-corner)

```example Worked example 8: force in a corner (GATE 2015)
$+Q$ is at distance $d$ from each of two earthed plates that meet at right angles. The force is $\dfrac{Q^2}{4\pi\varepsilon_0d^2}\vec K$. Find $\vec K$.
:::given Charge at $(d, d)$; images $-Q$ at $(-d, d)$, $-Q$ at $(d, -d)$, $+Q$ at $(-d, -d)$
:::find $\vec K$
:::idea Three simple Coulomb forces. Two pull towards the plates. The far $+Q$ pushes away along the diagonal, but it is weaker.
:::step Pull of the image across each plate, distance $2d$.
$1/4$ along $-x$, and $1/4$ along $-y$
:::step Push of the far image, distance $2\sqrt2\,d$.
$1/8$ along the diagonal, so $\dfrac{1}{8\sqrt2}$ along $+x$ and the same along $+y$
:::step Add in each direction.
$\dfrac{1}{8\sqrt2} - \dfrac14 = \dfrac{1 - 2\sqrt2}{8\sqrt2} = -0.162$
:::answer $\ans{\vec K = \dfrac{1 - 2\sqrt2}{8\sqrt2}(\vec a_x + \vec a_y)}$, towards the corner
:::more **Two mirrors in the corner of a room:** you see three images: two reversed ones and, in the corner, one that is not reversed.

**Wrong turns**
- Only two images: the plates would not both be at zero.
- Far image with −Q.
- 45° parts of the first two: they pull straight to the plates.

**How many images?** $\dfrac{360°}{\theta} - 1$: 90°: 3; 60°: 5; 45°: 7; 180° (one plate): 1 ✓. Signs alternate as you go round.

**Size of the force:** $0.162\sqrt2 = 0.229$ in units of $\dfrac{Q^2}{4\pi\varepsilon_0d^2}$: against 0.25 for a single plate, and 0.354 for two plates without the far image.

**Between two parallel plates:** endless many images.

**The same with currents:** a wire near iron (image with the **same** direction, attracted), a wire above a superconductor or for high frequency (opposite, repelled): magnetic levitation.
:::remember **90° corner: three images, and the far one has the same sign as the charge.**
```

**A long wire above the ground** works in the same way: a wire with $+\rho_L$ at height $h$ has an image $-\rho_L$ at depth $h$. Right under the wire each gives $\dfrac{\rho_L}{2\pi\varepsilon_0h}$ downwards, so the field at the ground is $\dfrac{\rho_L}{\pi\varepsilon_0h}$. This is why the earth raises the capacitance of a transmission line.

## Poisson's and Laplace's equations

Gauss and Coulomb need the charge. In practice we often know the **voltages** instead: this plate is at 0 V, that one at 100 V. So we want an equation with only $V$ in it. We already have the two parts:

1. $\nabla\cdot\vec D = \rho_v$, which is $\nabla\cdot(\varepsilon\vec E) = \rho_v$.
2. $\vec E = -\nabla V$.

Put 2 into 1: $\nabla\cdot(\varepsilon\nabla V) = -\rho_v$. If the material is the same everywhere, $\varepsilon$ comes out:

```formula
$$\nabla^2V = -\frac{\rho_v}{\varepsilon}\qquad\text{(Poisson)}$$
$$\nabla^2V = 0\qquad\text{(Laplace, no charge)}$$
- If $\varepsilon$ changes from place to place: $\nabla\cdot(\varepsilon\nabla V) = -\rho_v$. $\varepsilon$ must stay **inside**.
- $\nabla^2V$: $\dfrac{d^2V}{dx^2}$ (flat), $\dfrac1r\dfrac{d}{dr}\!\left(r\dfrac{dV}{dr}\right)$ (cylinder), $\dfrac{1}{R^2}\dfrac{d}{dR}\!\left(R^2\dfrac{dV}{dR}\right)$ (sphere).
```

**What does it mean?** $\nabla^2V$ measures how much the potential curve bends. No charge, no bend. So with no charge the value at each point is just the average of its neighbours. For this reason $V$ can have no peak and no pit in a charge-free region.

```remember
**Uniqueness theorem:** if a $V$ satisfies Laplace's (or Poisson's) equation and has the right values at the borders, it is **the only** answer.
**Why:** suppose there were two. Their difference also obeys Laplace, and it is zero on all borders. With no peak and no pit allowed inside, it must be zero everywhere. So the two are the same.
**Use:** you may guess the answer in any way, even with an image charge. If it fits, it is right.
```

```example Worked example 9: parallel plates by Laplace
Plates at $x = 0$ (0 V) and $x = d$ ($V_0$), no charge between them. Find $V(x)$ and $E$.
:::given $\given{V(0) = 0},\ \given{V(d) = V_0},\ \rho_v = 0$
:::find $V(x)$, $E$
:::idea No charge means no bend. A curve without a bend is a straight line.
:::step $d^2V/dx^2 = 0$. Integrate twice.
$V = Ax + B$
:::step Use the two borders.
$B = 0$ and $A = V_0/d$
:::step The field is minus the slope.
$E_x = -V_0/d$
:::answer $\ans{V = V_0x/d,\quad E = V_0/d}$ from the high plate to the low plate
:::more **A road without bend between two heights is a straight ramp.**

**Wrong turns**
- $E = +\dfrac{V_0}{d}$ along x: it points from high to low: here to −x.
- $V = \dfrac{V_0}{x}$.

**With numbers:** 100 V, 2 mm: 50 kV/m; at 0.5 mm from the zero plate 25 V.

**Other shapes with the same equation:**

| shape | V goes like | E goes like |
|---|---|---|
| plates | x | constant |
| coaxial | ln r | 1/r |
| balls | 1/r | 1/r² |
| wedge | φ | 1/r |

These four solve nearly every Laplace question in GATE.

**From E to C:** $\rho_s = \varepsilon\dfrac{V_0}{d}$; Q = ρ_s·A; C = $\dfrac{\varepsilon A}{d}$ ✓: the way to find any capacitance.

**With two layers:** two ramps of different steepness: the lower ε has the steeper one.

**Uniqueness:** if a guess fulfils the equation and both borders, it is **the** solution.
:::remember **Flat plates: V is a straight line, E is the same everywhere.**
```

![Without charge V is a straight line; with a cloud of positive charge it bulges up](fig:em2-laplace)

```example Worked example 10: with a cloud of charge between the plates
The same plates are both at 0 V, and the gap is filled with a uniform positive charge $\rho_v$. Find the highest potential.
:::given $\given{V(0) = V(d) = 0},\ \rho_v$ uniform
:::find $V_{\max}$
:::idea Now the curve bends by the same amount everywhere. That is a parabola. By symmetry the top is in the middle.
:::step $d^2V/dx^2 = -\rho_v/\varepsilon$. Integrate twice.
$V = -\dfrac{\rho_vx^2}{2\varepsilon} + Ax + B$
:::step Use the borders.
$B = 0$, $A = \dfrac{\rho_vd}{2\varepsilon}$, so $V = \dfrac{\rho_v}{2\varepsilon}x(d - x)$
:::step Put $x = d/2$.
$V_{\max} = \dfrac{\rho_vd^2}{8\varepsilon}$
:::answer $\ans{V_{\max} = \rho_vd^2/8\varepsilon}$, in the middle
:::more **A trampoline with sand spread evenly on it, turned upside down:** a parabola.

**Wrong turns**
- $\dfrac{\rho d^2}{2\varepsilon}$: that is with the field zero at **one** plate.
- V = 0 everywhere, as both plates are at zero.
- Minus sign lost: for positive charge the hill opens downwards.

**Field:** $E = \dfrac{\rho}{\varepsilon}\left(x - \dfrac d2\right)$: zero in the middle, largest at the plates: $\dfrac{\rho d}{2\varepsilon}$, pointing to the plates ✓. By Gauss the same: half of the charge goes to each side.

**With $V_0$ at the right plate:** add the straight line: $V = \dfrac{\rho}{2\varepsilon}x(d - x) + \dfrac{V_0x}{d}$: superposition.

**Depletion layer:** on one side the field ends at zero: $V = \dfrac{\rho d^2}{2\varepsilon}$: width ∝ √V: that is why a diode's capacitance falls with reverse voltage.

**Same mathematics:** beam under even load, temperature in a coil with heat made inside: the hot spot is in the middle.
:::remember **Uniform charge gives a parabola, no charge gives a straight line.** The depletion layer of a diode is solved in the same way.
```

```example Worked example 11: charge from a given potential (GATE type)
In air $V = 5x^2$ volts, with $x$ in metres. Find the charge density.
:::given $\given{V = 5x^2}$
:::find $\rho_v$
:::idea We have $V$ and want the charge. Poisson does it in one step.
:::step Bend of the curve.
$d^2V/dx^2 = 10$
:::step Multiply with $-\varepsilon_0$.
$\rho_v = -10\times8.85\times10^{-12}$
:::answer $\ans{\rho_v = -88.5\ \text{pC/m}^3}$
:::more **Read the shape of the valley:** a bowl means negative charge, a dome positive.

**Wrong turns**
- +88.5: minus lost.
- $5\times8.85$: only one derivative.
- $\varepsilon_0\times5x^2$.

**E:** −10x V/m: at x = 1: 10 V/m to the left; divergence −10 ✓ × ε₀.

**In three dimensions:** $V = 5(x^2 + y^2 + z^2)$: 30: −265 pC/m³. $V = x^2 - y^2$: 0: no charge.

**In cylinder or ball coordinates** the second derivative is **not** enough: $V = 5r^2$ (cylinder): $\dfrac1r\dfrac{d}{dr}(10r^2) = 20$; ball: $\dfrac{1}{r^2}\dfrac{d}{dr}(10r^3) = 30$ ✓ equal to the sum above. The most frequent error in these questions.

**In a dielectric:** × ε_r.

**Which potentials are possible in empty space?** Those with $\nabla^2V = 0$: x, xy, x² − y², ln r, 1/r. A one-mark question.
:::remember **ρ = −ε∇²V. A curve that opens upwards sits on negative charge.**
```

## The reason behind each result

```remember
- **$\vec J = \sigma\vec E$:** the drift speed grows with the push.
- **Continuity and KCL:** charge is never made or lost.
- **$E = 0$ inside a metal:** any field would move the free charges until they cancel it.
- **Field outside is normal:** a part along the skin would drive the skin charges.
- **Strong field at points:** same $V$ on the whole body, and $E = V/R$.
- **Images:** the pair gives $V = 0$ on the plane, and only one field fits the borders.
- **Laplace:** no charge, no bend.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Inside a conductor at rest $E = 0$; the whole body is at one potential; charge is only on the surface.
- Charge near an earthed plate: force with distance $2h$.
- Poisson: $\nabla^2V = -\rho_v/\varepsilon$. Laplace: $\nabla^2V = 0$. For an **inhomogeneous** medium: $\nabla\cdot(\varepsilon\nabla V) = -\rho_v$.
- Unit of $J$ is A/m², of $\sigma$ is S/m.
```

### What GATE asks

```remember
- Total current from an uneven $J$ (rings), and charge from the continuity equation.
- One charge and an earthed plate: field at a point, force, charge density on the plate.
- Two plates in a corner: three images.
- Charge density from a given $V$, or $V$ between electrodes from Laplace.
```

**Typical GATE-style question:** Inside a conductor in electrostatic equilibrium, the electric field is (A) maximum (B) zero (C) equal to the surface field (D) infinite. Answer: (B)
