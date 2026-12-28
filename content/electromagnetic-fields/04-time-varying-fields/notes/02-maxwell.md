## The problem Maxwell found

Ampère's law in magnetostatics: $\nabla\times\mathbf H = \mathbf J$. Take the divergence of both sides. The divergence of a curl is always zero, so it forces $\nabla\cdot\mathbf J = 0$.

But charge is conserved: the **continuity equation** says

```formula
$$\nabla\cdot\mathbf J = -\frac{\partial\rho_v}{\partial t}$$
(current flowing out of a small volume = rate at which the charge inside decreases)
```

When charge piles up somewhere (for example on the plates of a charging capacitor), $\partial\rho_v/\partial t \ne 0$ and Ampère's law gives a contradiction.

## Displacement current

Maxwell fixed **Ampère's circuital law** by adding a new term. Using Gauss's law $\rho_v = \nabla\cdot\mathbf D$:

$$\nabla\cdot\mathbf J + \frac{\partial\rho_v}{\partial t} = \nabla\cdot\left(\mathbf J + \frac{\partial\mathbf D}{\partial t}\right) = 0$$

```formula
$$\nabla\times\mathbf H = \mathbf J + \frac{\partial\mathbf D}{\partial t}$$
$\mathbf J_d = \dfrac{\partial\mathbf D}{\partial t}$ = **displacement current density** (A/m²).
```

```remember
- In the gap of a charging capacitor there is no conduction current, but the changing D gives a displacement current equal to the conduction current in the wires. So "current" is continuous round the circuit.
- In a good conductor, conduction current ≫ displacement current; in a good dielectric, the opposite. The ratio is $\sigma/\omega\varepsilon$ (**loss tangent**).
```

```example Displacement current density
:::given
$\mathbf E = 10\sin(10^6t)$ V/m in air.
:::find
Peak displacement current density.
:::idea A changing electric field acts like a current, though no charge moves. The faster it changes, the more.
:::step $D = \varepsilon_0E$; $\dfrac{\partial D}{\partial t} = \varepsilon_0\times10\times10^6\cos(10^6t)$
peak $= 8.854\times10^{-12}\times10^7$
:::step Multiply
$8.85\times10^{-5}$ A/m²
:::answer
About 88.5 µA/m².
:::remember **J_d = ε dE/dt, peak ωεE.**
```

## Maxwell's equations

```formula
| Name | Point (differential) form | Integral form | Meaning |
|---|---|---|---|
| Gauss's law | $\nabla\cdot\mathbf D = \rho_v$ | $\oint\mathbf D\cdot d\mathbf S = Q_{enc}$ | charges are sources of D |
| Gauss's law for magnetism | $\nabla\cdot\mathbf B = 0$ | $\oint\mathbf B\cdot d\mathbf S = 0$ | no magnetic monopoles |
| Faraday's law | $\nabla\times\mathbf E = -\dfrac{\partial\mathbf B}{\partial t}$ | $\oint\mathbf E\cdot d\mathbf l = -\dfrac{d}{dt}\int\mathbf B\cdot d\mathbf S$ | changing B makes E |
| Ampère–Maxwell law | $\nabla\times\mathbf H = \mathbf J + \dfrac{\partial\mathbf D}{\partial t}$ | $\oint\mathbf H\cdot d\mathbf l = I_{enc} + \dfrac{d}{dt}\int\mathbf D\cdot d\mathbf S$ | currents and changing D make H |
```

With $\mathbf D = \varepsilon\mathbf E$, $\mathbf B = \mu\mathbf H$, $\mathbf J = \sigma\mathbf E$.

```remember
- **Two divergence** equations (sources) and **two curl** equations (circulation).
- A "divergence of E equals $-\partial\mathbf B/\partial t$" is **not** a Maxwell equation: Faraday's law is about the **curl** of E (and a divergence is a scalar, while $\partial\mathbf B/\partial t$ is a vector).
- Static case ($\partial/\partial t = 0$): the equations split back into electrostatics and magnetostatics.
- Sinusoidal steady state (phasors): replace $\partial/\partial t$ by $j\omega$.
```

## How the exam asks it

```remember
- Continuity: $\nabla\cdot\mathbf J = -\partial\rho_v/\partial t$.
- Maxwell corrected **Ampère's law** with displacement current $\partial\mathbf D/\partial t$.
- Four equations: div D = ρ, div B = 0, curl E = −∂B/∂t, curl H = J + ∂D/∂t.
```

```watchout
- Faraday's law is unchanged by Maxwell; only Ampère's law got the new term.
```

**Typical GATE-style question:** Displacement current density is (A) σE (B) ∂D/∂t (C) ∂B/∂t (D) ρv. Answer: (B)
