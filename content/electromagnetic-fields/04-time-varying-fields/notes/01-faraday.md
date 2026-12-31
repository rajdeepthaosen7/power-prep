## The idea: it is the change that counts

After Oersted everybody knew: electricity makes magnetism. Faraday asked the opposite: **can magnetism make electricity?** For ten years he put magnets beside wires and looked at his meter. Nothing. The meter stood still.

Then, in 1831, he noticed something small. At the moment when he **pushed the magnet in**, the needle jumped. While the magnet lay there, however strong, nothing. When he **pulled it out**, the needle jumped again, the other way. He had been looking for the wrong thing. A magnetic field does not make a voltage. **A changing one does.**

Every generator, every transformer and every induction stove works on this one line.

![Push: the needle jumps. Rest: nothing. Pull: it jumps the other way](fig:em4-magnet)

## From static to time-varying fields

Until now $\vec E$ came from charges and $\vec B$ from steady currents. They were two separate stories. From here on they are one: a changing $\vec B$ makes an $\vec E$, and in the next lesson a changing $\vec E$ makes a $\vec B$.

## Faraday's law

How large is the voltage? Faraday found that it does not matter **how** the flux through the loop changes. Only **how fast** it changes. If the coil has $N$ turns, each turn gives the same voltage, and they add.

```definition
$$e = -N\frac{d\phi}{dt} = -\frac{d\psi}{dt}, \qquad \phi = \int\vec B\cdot d\vec S$$
**Lenz's law** is the minus sign: the induced current **opposes the change** that makes it.
```

**Why must it oppose?** Suppose it helped. Then a small push of the magnet would make a current whose field pulls the magnet in further, which makes more current, which pulls more. You would get energy from nothing. Nature does not allow this. So the coil pushes back, and you must work against it. **That work is what becomes electrical energy.** This is why a loaded generator is hard to turn.

"Opposes the change", not "opposes the field": if the flux is falling, the current tries to **keep it up**.

```formula
Integral form: $\oint\vec E\cdot d\vec l = -\dfrac{d}{dt}\displaystyle\int\vec B\cdot d\vec S$

Point form: $\nabla\times\vec E = -\dfrac{\partial\vec B}{\partial t}$
```

The point form comes by Stokes: work round a very small loop for each unit of area is the curl. Now look what has happened. In electrostatics the curl of $\vec E$ was 0, and every point had a potential. With a changing $\vec B$ it is **not** 0. The lines of this new $\vec E$ are closed rings. If you walk once round, you gain a voltage. So such a field has no potential. **There are two kinds of electric field: one from charges, with a beginning and an end, and one from changing flux, in rings.**

## Two ways to change the flux

$\phi = BA\cos\theta$. So you can change $B$ (transformer), $A$ (moving rod) or $\theta$ (turning coil).

```formula
| Kind | What changes | Voltage |
|---|---|---|
| **Transformer emf** | $\vec B$ in time, loop at rest | $-\displaystyle\int\frac{\partial\vec B}{\partial t}\cdot d\vec S$ |
| **Motional emf** | the wire moves in a steady $\vec B$ | $\displaystyle\int(\vec u\times\vec B)\cdot d\vec l$, straight rod $Blu$ |
```

### Where $Blu$ comes from, in two ways

![A rod on two rails: the area grows by l·u each second](fig:em4-rod)

**By the flux.** A rod of length $l$ rolls on two rails with the speed $u$. In one second the area grows by $l\times u$. So the flux grows by $Blu$ each second. That is the voltage.

**By the force.** The electrons in the rod move with it. So the magnetic force $q\vec u\times\vec B$ pushes them along the rod. For each coulomb this is $uB$ newtons, over the length $l$: the work is $Blu$ joules for each coulomb, and that is volts.

Both give the same. The first is quicker, the second also works when there is no closed loop.

```example Worked example 1: power taken by a loop (GATE 2015)
A one-turn loop, 10 cm by 5 cm and 0.4 Ω, faces a field $B = 0.25\sin\omega t$ T at 50 Hz. Find the average power it takes.
:::given $\given{A = 0.1\times0.05\ \text{m}^2},\ \given{B_m = 0.25\ \text{T}},\ \given{R = 0.4\ \Omega},\ \given{f = 50\ \text{Hz}}$
:::find $P$
:::idea Changing flux gives a voltage, the voltage a current, the current heat. For heat we need the rms value.
:::step Peak flux.
$0.25\times0.005 = 1.25\times10^{-3}$ Wb
:::step Peak voltage: differentiating a sine brings down $\omega$.
$314.16\times1.25\times10^{-3} = 0.393$ V
:::step The rms value.
$0.393/\sqrt2 = 0.278$ V
:::step Power.
$0.278^2/0.4 = 0.193$ W
:::answer $\ans{P \approx 0.19\ \text{W}}$
:::remember **$e_m = \omega BA$, then divide by √2, then $E^2/R$.**
```

```example Worked example 2: two fields in one loop (GATE 2026)
A flat loop in the $x$-$y$ plane has two separate regions. In $a_1$: $\vec B_1 = \dfrac{m}{\sqrt2}\sin\omega t\,(\vec a_x + \vec a_z)$. In $a_2$: $\vec B_2 = -\dfrac{n}{\sqrt2}\cos(2\omega t + \tfrac\pi4)(\vec a_y + \vec a_z)$. Find the rms value of the voltage.
:::given $\given{\vec B_1\ \text{in}\ a_1},\ \given{\vec B_2\ \text{in}\ a_2}$, loop flat in the $x$-$y$ plane
:::find $E_{rms}$
:::idea A flat loop catches only the $z$ part. The two voltages have different frequencies, so their squares add.
:::step Region 1: peak $\omega\times\dfrac{m}{\sqrt2}a_1$. Divide by $\sqrt2$.
rms $= \dfrac{\omega ma_1}{2}$
:::step Region 2: the frequency is $2\omega$, so peak $2\omega\times\dfrac{n}{\sqrt2}a_2$. Divide by $\sqrt2$.
rms $= \omega na_2$
:::step Different frequencies: add the squares.
$E^2 = \dfrac{\omega^2m^2a_1^2}{4} + \omega^2n^2a_2^2$
:::answer $\ans{E_{rms} = \dfrac{\omega}{2}\sqrt{m^2a_1^2 + 4n^2a_2^2}}$
:::remember **Twice the frequency, twice the voltage.**
```

```example Worked example 3: a rod
A rod of 0.5 m moves with 10 m/s at right angles to a field of 0.2 T. Find the voltage.
:::given $\given{l = 0.5\ \text{m}},\ \given{u = 10\ \text{m/s}},\ \given{B = 0.2\ \text{T}}$
:::find $e$
:::idea Area swept in one second, times $B$.
:::step Multiply.
$0.2\times0.5\times10 = 1$
:::answer $\ans{e = 1\ \text{V}}$
:::remember **Only the part of the motion across the field counts.**
```

```example Worked example 4: a turning rod
A rod of length 1 m turns about one end with 1500 rpm in a field of 0.1 T that is square to its plane. Find the voltage between its ends.
:::given $\given{l = 1\ \text{m}},\ \given{N = 1500\ \text{rpm}},\ \given{B = 0.1\ \text{T}}$
:::find $e$
:::idea The outer end is fast, the inner end stands still. The average speed is half of the outer speed.
:::step Angular speed.
$\omega = 2\pi\times1500/60 = 157.1$ rad/s
:::step Average speed.
$\omega l/2 = 78.5$ m/s
:::step $Blu$.
$0.1\times1\times78.5$
:::answer $\ans{e = 7.85\ \text{V}}$
:::remember **Turning rod or disc: $e = \tfrac12B\omega l^2$.**
```

```example Worked example 5: a loop pulled away from a wire
A square loop of side $a$ lies beside a long wire with steady current $I$. Its near side is at $x$, and it moves away with the speed $u$. Find the voltage.
:::given $\given{I\ \text{steady}},\ \given{\text{side } a},\ \given{\text{speed } u}$
:::find $e$
:::idea Only the two sides that are parallel to the wire cut lines. Both give $Bau$, but in opposite directions round the loop. The near one is in the stronger field.
:::step Near side and far side.
$\dfrac{\mu_0I}{2\pi x}au$ and $\dfrac{\mu_0I}{2\pi(x + a)}au$
:::step Subtract.
$\dfrac{\mu_0Iau}{2\pi}\left(\dfrac1x - \dfrac{1}{x + a}\right)$
:::answer $\ans{e = \dfrac{\mu_0Ia^2u}{2\pi x(x + a)}}$. The current runs so that it holds up the falling flux.
:::remember **In a uniform field the two sides would cancel: no voltage. It needs a field that changes from place to place.**
```

### Eddy currents

It need not be a wire. Put a solid piece of iron into a changing field, and the voltage drives currents in rings inside the metal: **eddy currents**. They heat the core. The cure is to cut the ring: build the core from thin sheets with varnish between them. The loss goes with the square of the thickness. Sometimes one wants them: in the induction stove, in the brake of an energy meter.

## The reason behind each result

```remember
- **Change, not size:** flux at rest gives nothing.
- **Minus sign:** otherwise energy would come from nothing.
- **$\nabla\times\vec E \ne 0$:** the induced field runs in rings.
- **$Blu$:** area swept in a second, times $B$.
- **$\tfrac12B\omega l^2$:** the average speed is half of the outer one.
```

## How the exam asks it

### What APSC asks

```remember
- $e = -N\,d\phi/dt$. Lenz: opposes the change.
- $\nabla\times\mathbf E = -\partial\mathbf B/\partial t$.
- Transformer: statically induced. Generator: dynamically induced.
```

### What GATE asks

```remember
- Voltage or power in a loop in $B_m\sin\omega t$.
- Flat loop: only the part of $\vec B$ square to it.
- Loop beside a wire: flux with ln.
```

```watchout
- Average power needs the **rms** voltage.
- Different frequencies: add squares of the rms values, never the values.
```

**Typical GATE-style question:** Faraday's law in point form is (A) ∇ × E = −∂B/∂t (B) ∇ · E = ρ/ε (C) ∇ × H = J (D) ∇ · B = 0. Answer: (A)
