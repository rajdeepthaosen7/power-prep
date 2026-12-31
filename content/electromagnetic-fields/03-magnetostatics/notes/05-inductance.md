## The idea: flux for each ampere

A coil makes its own flux, and this flux passes through the coil itself. If the current changes, the flux changes, and the next chapter shows that this gives a voltage. How strong is this effect? It depends on **how much flux the coil gets for each ampere**. That number is the **inductance**.

It is the twin of the capacitance. $C$ is charge for each volt. $L$ is flux for each ampere.

## Self inductance

One turn catches the flux $\Phi$. If the same flux passes through $N$ turns, each of them feels it. So we count the **flux linkage** $\lambda = N\Phi$.

```definition
$$L = \frac{\lambda}{I} = \frac{N\Phi}{I}\qquad\text{unit: henry (H)}$$
It depends only on the shape, the number of turns and the material.
```

The method is always the same, just as with capacitors: **assume $I$, find $H$, then $B$, then $\Phi$, then $\lambda$, and divide by $I$.**

![The road from current to inductance](fig:em3-l-steps)

**Solenoid** ($N$ turns, length $l$, area $A$). $H = NI/l$. $\Phi = \mu HA = \mu NIA/l$. $\lambda = N\Phi$. So

$$L = \frac{\mu N^2A}{l}$$

**Why $N^2$?** $N$ comes in twice. More turns make more flux, and more turns catch it. Double the turns: four times the inductance.

**Coaxial cable, between the conductors.** $B = \dfrac{\mu_0I}{2\pi\rho}$. Take a strip of width $d\rho$ and 1 m length and add from $a$ to $b$: $\Phi = \dfrac{\mu_0I}{2\pi}\ln\dfrac ba$. So $L = \dfrac{\mu_0}{2\pi}\ln\dfrac ba$ for each metre.

**Two wires of a line.** Each wire gives $\dfrac{\mu_0I}{2\pi}\ln\dfrac da$ between them, and both add: $L = \dfrac{\mu_0}{\pi}\ln\dfrac da$ for each metre. (The flux inside the wires comes on top, see below. It is the reason for the factor $r' = 0.7788r$ in Power Systems.)

```formula
| Shape | Inductance |
|---|---|
| Solenoid | $\dfrac{\mu N^2A}{l}$ |
| Toroid, mean radius $\rho$ | $\dfrac{\mu N^2A}{2\pi\rho}$ |
| Coaxial cable, per metre | $\dfrac{\mu_0}{2\pi}\ln\dfrac ba$ |
| Two wires, per metre | $\dfrac{\mu_0}{\pi}\ln\dfrac da$ |
| Two strips, per metre | $\dfrac{\mu_0d}{w}$ |
| Inside a round wire, per metre | $\dfrac{\mu_0}{8\pi}$ |
```

```example Worked example 1: change the turns
A coil has 100 turns and 20 mH. It is rewound with 150 turns on the same core. Find the new inductance.
:::given $\given{N_1 = 100},\ \given{L_1 = 20\ \text{mH}},\ \given{N_2 = 150}$
:::find $L_2$
:::idea Same core, so only $N^2$ changes.
:::step Ratio of turns, squared.
$1.5^2 = 2.25$
:::step Multiply.
$20\times2.25 = 45$
:::answer $\ans{L_2 = 45\ \text{mH}}$
:::remember **L ∝ N². Never only N.**
```

## Mutual inductance

Two circuits stand close together. A part of the flux of the first passes through the second. The number that tells how much is the **mutual inductance**:

$$M = \frac{\text{flux linkage of circuit 2}}{\text{current in circuit 1}}$$

It is the same in both directions, $M_{12} = M_{21}$. So **choose the easy direction**: let the current run where the field is simple.

```example Worked example 2: a loop beside a long wire (GATE 2020)
A square loop with side 1 m lies in one plane with a long wire. Its near side is 1 m from the wire. Find $M$.
:::given $\given{a = 1\ \text{m}},\ \given{d = 1\ \text{m}}$
:::find $M$ in nH
:::idea The field of the wire is simple, that of the loop is not. So let the wire carry $I$ and count the flux in the loop. $B$ changes with the distance: use strips.
:::step Flux in a strip of width $dx$ at the distance $x$.
$d\Phi = \dfrac{\mu_0I}{2\pi x}\times a\,dx$
:::step Add from 1 m to 2 m.
$\Phi = \dfrac{\mu_0Ia}{2\pi}\ln2$
:::step Divide by $I$.
$M = 2\times10^{-7}\times1\times0.6931$
:::answer $\ans{M = 138.63\ \text{nH}}$
:::remember **$M = \dfrac{\mu_0a}{2\pi}\ln\dfrac{d + a}{d}$.** The 2 A in the question is not needed.
```

![Strips of the loop: near ones catch more flux](fig:em3-loop-wire)

## Energy in the magnetic field

Raise the current in a coil slowly from 0 to $I$. The coil fights with $v = L\dfrac{di}{dt}$, and you must push against it. The work is $\int vi\,dt = \int Li\,di = \frac12LI^2$. Where is it now? In the field. Put in the solenoid: $\frac12\cdot\dfrac{\mu N^2A}{l}\cdot I^2 = \frac12\mu\left(\dfrac{NI}{l}\right)^2\times Al = \frac12\mu H^2\times\text{volume}$.

```formula
$$W = \tfrac12LI^2, \qquad w = \tfrac12BH = \frac{B^2}{2\mu}\ \text{J/m}^3$$
```

**The energy gives a second way to find $L$.** Inside a round wire it is the easiest way: $H = \dfrac{I\rho}{2\pi a^2}$, so for each metre $W = \int_0^a\frac12\mu_0H^2\,2\pi\rho\,d\rho = \dfrac{\mu_0I^2}{16\pi}$. Compare with $\frac12LI^2$: $L = \dfrac{\mu_0}{8\pi}$. The radius has gone: thick or thin, the inner part is always $0.05$ µH for each metre.

```example Worked example 3: where is the energy?
A magnetic circuit has $B = 1$ T both in the iron ($\mu_r = 5000$) and in the air gap. Compare the energy in 1 m³ of each.
:::given $\given{B = 1\ \text{T}},\ \given{\mu_r = 5000}$
:::find $w$ in air and in iron
:::idea Same $B$, so use the form with $B$: $w = B^2/2\mu$. The larger μ, the less energy.
:::step Air.
$1/(2\times4\pi\times10^{-7}) = 398$ kJ/m³
:::step Iron: 5000 times less.
$80$ J/m³
:::answer $\ans{\text{air } 398\ \text{kJ/m}^3,\ \text{iron } 80\ \text{J/m}^3}$
:::remember **The energy of a machine sits in the air gap.** The iron only leads the flux.
```

## The vector potential
<!-- exam: gate -->

In electrostatics the potential $V$ made life easy: find one number instead of three parts of an arrow. Can we do this for $\vec B$? Not with a plain number, because $\vec B$ has a curl where current flows. But $\vec B$ has no divergence, and we know that the divergence of any curl is 0. So we may write

$$\vec B = \nabla\times\vec A$$

$\vec A$ is the **magnetic vector potential**, in Wb/m. For a piece of current $d\vec A = \dfrac{\mu I\,d\vec l}{4\pi R}$: it points along the current and falls with $1/R$, just as $V$ does for a charge. By Stokes, the flux through a loop is $\Phi = \oint\vec A\cdot d\vec l$.

```formula
$$\vec B = \nabla\times\vec A, \qquad \nabla^2\vec A = -\mu\vec J$$
$$\Phi = \oint\vec A\cdot d\vec l$$
```

```example Worked example 4: B from A
$\vec A = -\dfrac{\rho^2}{4}\,\vec a_z$ Wb/m in cylindrical coordinates. Find $\vec B$ and the flux through the surface $\phi = 90^\circ$, $1 \le \rho \le 2$ m, $0 \le z \le 5$ m.
:::given $\given{A_z = -\rho^2/4}$
:::find $\vec B$, $\Phi$
:::idea $A$ has only a $z$ part and depends only on $\rho$. Then the curl has only one part, along $\phi$.
:::step $B_\phi = -\partial A_z/\partial\rho$.
$B_\phi = \rho/2$
:::step Flux: the surface faces along $\phi$.
$\Phi = \displaystyle\int_0^5\int_1^2\dfrac\rho2\,d\rho\,dz = 5\times\dfrac{4 - 1}{4}$
:::answer $\ans{\vec B = \tfrac\rho2\vec a_\phi,\quad \Phi = 3.75\ \text{Wb}}$
:::remember **Quicker with $A$: the flux is $5\times[A(1) - A(2)] = 5\times0.75$.**
```

## The reason behind each result

```remember
- **$L \propto N^2$:** turns make the flux, and turns catch it.
- **ln in cables and lines:** $B$ falls as $1/\rho$.
- **$M_{12} = M_{21}$:** so use the easy direction.
- **$\frac12LI^2$:** the current grows from 0 to $I$.
- **Energy in the gap:** $B^2/2\mu$ is large where μ is small.
```

## How the exam asks it

### What APSC asks

```remember
- $L = \mu N^2A/l$, energy $\tfrac12LI^2$, energy density $B^2/2\mu$.
- $\mathbf B = \nabla\times\mathbf A$; unit of $\mathbf A$: Wb/m.
```

### What GATE asks

```remember
- $M$ of a loop beside a wire.
- $L$ per metre of strips, coaxial cables and two wires, and what changes with the distance.
- $\vec B$ from $\vec A$.
```

**Typical GATE-style question:** If the number of turns of a coil on a given core is doubled, its inductance becomes (A) half (B) double (C) four times (D) unchanged. Answer: (C)
