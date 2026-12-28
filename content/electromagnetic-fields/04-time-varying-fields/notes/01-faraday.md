## From static to time-varying fields

So far E came from charges and B from steady currents, and the two were separate. Faraday (1831) found that a **changing** magnetic field produces an electric field. Maxwell then showed that a changing electric field produces a magnetic field. Together these make **electromagnetic waves**.

## Faraday's law

```definition
**Faraday's law:** the emf induced in a closed loop equals the rate of decrease of the magnetic flux linking it:
$$e = -\frac{d\psi}{dt} = -N\frac{d\phi}{dt}, \qquad \phi = \int\mathbf B\cdot d\mathbf S$$
**Lenz's law** is the minus sign: the induced current flows in the direction that **opposes** the change of flux that caused it.
```

```formula
Integral form: $\oint\mathbf E\cdot d\mathbf l = -\dfrac{d}{dt}\int\mathbf B\cdot d\mathbf S$

Point form: $\nabla\times\mathbf E = -\dfrac{\partial\mathbf B}{\partial t}$
```

So a time-varying E field is **not** conservative ($\nabla\times\mathbf E \ne 0$): the work round a closed path is the emf.

## Two ways to change the flux

```formula
| Kind | Situation | emf |
|---|---|---|
| **Transformer (statically induced) emf** | loop fixed, B changes with time | $-\int\dfrac{\partial\mathbf B}{\partial t}\cdot d\mathbf S$ |
| **Motional (dynamically induced) emf** | conductor moves in a steady B | $\oint(\mathbf u\times\mathbf B)\cdot d\mathbf l$; straight rod: $e = Blu$ |
```

Transformers work on the first kind; generators and motors on the second.

```example Power absorbed by a loop
:::given
One-turn loop 10 cm × 5 cm, resistance 0.4 Ω, perpendicular to $B = 0.25\sin(2\pi\cdot50\,t)$ T.
:::find
Average power absorbed.
:::idea The changing flux makes a voltage in the loop, the voltage a current, the current heat.
:::step Area
$0.1\times0.05 = 0.005$ m²
:::step Peak flux $= 0.25\times0.005$
$1.25\times10^{-3}$ Wb
:::step Peak emf $= \omega\phi_m = 314.16\times1.25\times10^{-3}$
$0.393$ V
:::step RMS emf $= 0.393/1.414$
$0.278$ V
:::step $P = E_{rms}^2/R = 0.0772/0.4$
$0.19$ W
:::answer
About 0.19 W.
:::remember **E_m = ωBA; rms = ÷ √2; P = E²/R.**
```

```example Motional emf
:::given
A 0.5 m rod moves at 10 m/s at right angles to a 0.2 T field.
:::find
emf.
:::idea The moving rod sweeps over field.
:::step $Blu = 0.2\times0.5\times10$
$1$ V
:::answer
1 V.
:::remember **e = Blu, all at right angles.**
```

## How the exam asks it

```remember
- $e = -d\psi/dt$; Lenz = the minus sign (opposes the change).
- $\nabla\times\mathbf E = -\partial\mathbf B/\partial t$.
- Transformer emf (B changes) and motional emf ($\mathbf u\times\mathbf B$).
```

```watchout
- Use **rms** emf for average power: $P = E_{rms}^2/R$.
```

**Typical GATE-style question:** Faraday's law in point form is (A) ∇ × E = −∂B/∂t (B) ∇ · E = ρ/ε (C) ∇ × H = J (D) ∇ · B = 0. Answer: (A)
