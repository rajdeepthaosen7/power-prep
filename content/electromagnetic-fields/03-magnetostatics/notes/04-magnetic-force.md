## The idea: a sideways push

An electric field pushes a charge **along** itself. A magnetic field does something odd. It leaves a resting charge alone. If the charge moves, it pushes it **sideways**, square to its motion and square to the field. It never speeds it up and never slows it down. It only steers.

This sideways push turns every motor, bends the beam in an old television, and makes the voltage in every generator.

## Force on a moving charge

```formula
$$\vec F_m = q\,\vec v\times\vec B, \qquad F_m = qvB\sin\theta$$
```

- $\theta$ is the angle between $\vec v$ and $\vec B$. Moving **along** the field: no force. Moving **across** it: the largest force.
- The direction is square to both. For a negative charge turn it round.

**Why does it do no work?** Work is force times the way **along** the force. The force is always square to the motion, so that way is 0. The speed, and so the energy, stays the same.

**Then what does it do?** A force that is always square to the motion and always of the same size: that is a stone on a string. The charge runs in a **circle**. The magnetic force must be the force that the circle needs:

$$qvB = \frac{mv^2}{r} \quad\Rightarrow\quad r = \frac{mv}{qB}$$

![A charge that enters across the field runs in a circle](fig:em3-circle)

One full turn takes $T = \dfrac{2\pi r}{v} = \dfrac{2\pi m}{qB}$. The speed has cancelled: a fast charge makes a larger circle, but needs the same time. If the charge also has a speed along the field, it keeps it, and the path is a **screw line**.

```remember
- A charge at rest or moving along $\vec B$ feels **no** magnetic force.
- The magnetic force does **no work**: it changes the direction, not the speed.
- Circle: $r = \dfrac{mv}{qB}$, $T = \dfrac{2\pi m}{qB}$.
```

## The Lorentz force

If there is also an electric field, just add its push:

```formula
$$\vec F = q(\vec E + \vec v\times\vec B)$$
For an electron $q = -e$.
```

### Cross products of unit vectors

```remember
Go round in the order $x \to y \to z \to x$:
$\vec a_x\times\vec a_y = \vec a_z$, $\vec a_y\times\vec a_z = \vec a_x$, $\vec a_z\times\vec a_x = \vec a_y$.
Against the order the sign turns: $\vec a_y\times\vec a_x = -\vec a_z$, $\vec a_x\times\vec a_z = -\vec a_y$, $\vec a_z\times\vec a_y = -\vec a_x$.
```

```example Worked example 1: both fields (GATE 2026)
A positive charge with $\vec v = 5\vec a_x$ enters a region with $\vec E = 4\vec a_y$ and $\vec B = -6\vec a_z$. In which direction is the force?
:::given $\given{\vec v = 5\vec a_x},\ \given{\vec E = 4\vec a_y},\ \given{\vec B = -6\vec a_z}$
:::find the direction of $\vec F$
:::idea Find the magnetic push first, then add the electric one.
:::step $\vec v\times\vec B$. The order $x$, $z$ is against the round, so it gives $-y$.
$5\times(-6)\times(-\vec a_y) = +30\vec a_y$
:::step Add $\vec E$.
$4\vec a_y + 30\vec a_y = 34\vec a_y$
:::answer $\ans{\vec F = 34q\,\vec a_y}$, in the direction of the electric field
:::more **Two pushes that happen to agree.**

**Wrong turns**
- 4 − 30 = −26: one minus lost: opposite direction!
- Force along v: a magnetic force never is.
- Negative charge: all turned round.

**Cross products by the round x → y → z → x:** with it plus, against it minus: x × z = −y ✓.

**When would the charge fly straight?** E = −v × B: with B = +0.8a_z: v × B = −4a_y ✓: "velocity filter": v = E/B: used in mass spectrometers and in a magnetic flow meter (voltage = B·l·v).

**Energy:** only E does work; B turns, never speeds up.

**Then the path:** circle with drift; without E a circle with radius mv/qB.

**Hall effect:** the same balance in a metal strip: sideways voltage: Hall sensor.

**For electrons** (−): force −34e a_y.
:::remember **Two minus signs: one from B, one from the order. Write both down.**
```

```example Worked example 2: only the part across counts (GATE 2021)
A charge of 1 C moves with $10\vec a_x$ m/s and enters at the origin a region with $\vec B = 10y\,\vec a_x + 10x\,\vec a_y + 10\,\vec a_z$. Find the force at $x = 0^+$.
:::given $\given{q = 1},\ \given{\vec v = 10\vec a_x}$, at the origin $x = y = 0$
:::find $|\vec F|$
:::idea First put the place into $\vec B$. Then the cross product is short.
:::step At $x = 0$, $y = 0$.
$\vec B = 10\,\vec a_z$
:::step Cross product.
$10\vec a_x\times10\vec a_z = -100\,\vec a_y$
:::answer $\ans{|\vec F| = 100\ \text{N}}$
:::more **Rain from the side only wets you as far as it comes across your way.**

**Wrong turns**
- |B| calculated in general: only its value at the point counts.
- v × B = +100a_y.
- 1000: units.

**A bit later** the charge has moved: at (x, y) the field has other parts: B_x does nothing while v is along x; B_y = 10x gives 10 × 10x a_z: so it begins to leave the plane.

**div B here:** 0 + 0 + 0 = 0 ✓ a possible field.

**General rule:** F = q(v × B): size qvB sin(angle): only the part of B at right angles to v.

**"x = 0⁺"** only says: just inside the region.

**Realistic numbers:** an electron with 10⁷ m/s in 0.1 T: 1.6 × 10⁻¹³ N: tiny, but the acceleration is 1.8 × 10¹⁷ m/s².
:::remember **Put in the point first.**
```

### Crossed fields: the charge that drifts

Now something surprising. Let $\vec E$ and $\vec B$ be square to each other, and let a positive charge go from rest.

1. $\vec E$ pushes it, and it speeds up.
2. As it gets faster, $\vec B$ bends its path more and more.
3. It is turned round, runs against $\vec E$, slows down, and stops.
4. There it is at rest again, only a little to the side. All begins anew.

![Released from rest in crossed fields, a charge hops along sideways](fig:em3-cycloid)

The path is a row of arches, the same curve as a point on a rolling wheel draws. On average the charge moves neither along $\vec E$ nor along $\vec B$, but **across both**, in the direction $\vec E\times\vec B$, with the average speed $E/B$. It never leaves the plane that is square to $\vec B$, since no force acts along $\vec B$.

There is also one special speed. If a charge moves with exactly $v = E/B$ in this direction, the two pushes cancel, and it goes straight on. Faster and slower ones are bent away. This is a **velocity selector**.

## Force on a current-carrying wire

A current is many charges walking together. In a length $l$ of the wire there is the charge $Q$, and it moves with $v_d$. $Qv_d = \dfrac{Q}{t}\,l = Il$. So put $I\vec l$ in the place of $q\vec v$:

```formula
$$\vec F = I\,\vec l\times\vec B, \qquad F = BIl\sin\theta$$
```

**Torque on a coil.** Hang a flat coil with $N$ turns and area $A$ in a field. The two sides carry the current in opposite directions, so one is pushed up and the other down. That turns the coil. With the sides of length $l$ and width $w$: $T = 2\times NBIl\times\dfrac w2\sin\theta = NBIA\sin\theta$, where $\theta$ is the angle between the field and the normal of the coil. It is largest when the coil lies **along** the field, and 0 when it faces the field. This is the PMMC instrument and the DC motor.

```example Worked example 3: force on a wire
A wire of 0.5 m carries 4 A at right angles to a field of 0.2 T. Find the force.
:::given $\given{B = 0.2\ \text{T}},\ \given{I = 4\ \text{A}},\ \given{l = 0.5\ \text{m}}$
:::find $F$
:::idea At right angles the sine is 1.
:::step Multiply.
$0.2\times4\times0.5 = 0.4$
:::answer $\ans{F = 0.4\ \text{N}}$
:::more **The basic push of every motor.**

**Wrong turns**
- cm for m.
- Wire along the field: 0.
- Force along the field.

**With 30°:** 0.2 N.

**With a bent wire** in an even field: only the straight distance between its ends counts: a half circle of diameter 0.5 m: also 0.4 N: a favourite; a closed loop: 0 in total, but a torque: BIAN.

**Compare weight:** 0.4 N = 40 g: with 400 A: 4 kg: maglev and rail guns need big currents.

**Loudspeaker:** wire of 5 m in a ring gap of 1 T: 5 N per ampere.

**And as a generator:** moved at 10 m/s: e = 0.2 × 0.5 × 10 = 1 V; power 4 W = F·v = 0.4 × 10 ✓.

**Direction:** left hand (Fleming), or a_l × a_B.
:::remember **F = BIl. With an angle, times sin θ.**
```

```example Worked example 4: busbars in a short circuit
Two long busbars 20 cm apart carry a fault current of 30 kA in opposite directions. Find the force on each metre.
:::given $\given{I = 30\ \text{kA}},\ \given{d = 0.2\ \text{m}}$
:::find $F$ per metre, and its direction
:::idea Each bar lies in the field of the other.
:::step Use the short form.
$F/l = 2\times10^{-7}\times(3\times10^4)^2/0.2$
:::step Work it out.
$2\times10^{-7}\times9\times10^8/0.2 = 900$
:::answer $\ans{900\ \text{N on each metre, pushing them apart}}$
:::more **Two trains passing each other very fast:** the thrust between them grows with the square.

**Wrong turns**
- Attract: only for the same direction.
- rms or peak? 30 kA rms: first peak with full offset: 2.55 × 30 = 76.5 kA: force 5850 N/m: this is what the supports must stand: 6.5 times 900!
- 0.2 m squared.

**In kg:** 92 kg on each metre; at the peak about 600 kg.

**Pulses:** the force of ac swings with 100 Hz between 0 and the maximum: natural frequency of the bars must not be 100 Hz.

**Three bars in one plane:** the middle one gets the most: 0.866 against 0.808 of 2 × 10⁻⁷Î²/d.

**Inside a transformer:** windings are pushed apart sideways, the outer one is stretched, the inner one crushed: reason for circular coils.

**Definition of the ampere** (until 2019): two wires at 1 m: 2 × 10⁻⁷ N/m.
:::remember **The force goes with $I^2$. Ten times the current, a hundred times the force.** This is why busbars and windings need strong supports.
```

## The reason behind each result

```remember
- **No work:** the push is always square to the motion.
- **Circle:** a push of constant size, always square to the motion.
- **$T$ does not depend on $v$:** faster charge, larger circle.
- **Drift with $E/B$:** there the two pushes would cancel.
- **$BIl$:** $Il$ is charge times speed.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $\mathbf F = q(\mathbf E + \mathbf v\times\mathbf B)$; for an electron $-e(\ldots)$.
- Magnetic force: square to the velocity, no work.
- Wire: $F = BIl\sin\theta$. Parallel wires with the same direction attract.
```

### What GATE asks

```remember
- Direction and size of $q(\vec E + \vec v\times\vec B)$ with unit vectors.
- Path of a charge in crossed fields: stays in the plane square to $\vec B$, drifts along $\vec E\times\vec B$.
- $\vec B$ that depends on the place: put in the point first.
```

```watchout
- Keep the order $\vec v\times\vec B$.
- Don't forget the minus sign for an electron.
```

**Typical GATE-style question:** Two long parallel wires carry currents in the same direction. They (A) repel (B) attract (C) feel no force (D) twist. Answer: (B)
