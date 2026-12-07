## Electromechanical energy conversion

Every rotating machine converts energy through a **magnetic field** that couples an electrical circuit and a mechanical system.

```formula
Energy balance: $$\text{Electrical input} = \text{mechanical output} + \Delta\text{stored field energy} + \text{losses}$$
Force on a moving part (from field energy $W_f$ or co-energy $W_f'$):
$$F = -\frac{\partial W_f}{\partial x}\Big|_{\lambda\ \text{const}} = \frac{\partial W_f'}{\partial x}\Big|_{i\ \text{const}}$$
For a linear system with inductance $L(x)$: $$F = \frac12i^2\frac{dL}{dx}, \qquad T = \frac12i^2\frac{dL}{d\theta}$$
```

```remember
- Torque always tries to **increase the inductance** (reduce reluctance): a piece of iron is pulled into the gap. This is **reluctance torque**.
- With two windings: $T = \frac12i_1^2\dfrac{dL_1}{d\theta} + \frac12i_2^2\dfrac{dL_2}{d\theta} + i_1i_2\dfrac{dM}{d\theta}$. The last term is the main (alignment) torque in most machines.
```

```example Reluctance torque
:::given
A coil carries 2 A; its inductance changes as $L(\theta) = 0.1 + 0.05\cos2\theta$ H.
:::find
Torque at $\theta = 45^\circ$.
:::step $\dfrac{dL}{d\theta} = -0.1\sin2\theta$; at $45^\circ$
$-0.1$ H/rad
:::step $T = \frac12i^2\dfrac{dL}{d\theta} = \frac12\times4\times(-0.1)$
$-0.2$ N m
:::answer
**−0.2 N m** (it pulls $\theta$ back towards 0°, where L is largest).
```

## The rotating field and torque production

```remember
- Torque is produced by two magnetic fields trying to align; steady torque needs the stator and rotor fields to be **stationary relative to each other**.
- DC machine: commutator keeps the armature field fixed at 90° to the main field.
- Synchronous machine: rotor field turns at synchronous speed with the stator field.
- Induction machine: rotor currents at slip frequency make a rotor field that also turns at synchronous speed in space.
$$T = k\,\phi_s\phi_r\sin\delta$$ ($\delta$ = angle between the two fields)
```

## Singly and doubly excited systems

- **Singly excited** (one winding, e.g. relay, reluctance motor): only reluctance torque, needs varying reluctance (saliency).
- **Doubly excited** (two windings, e.g. synchronous and DC machines): alignment torque plus any reluctance torque.

## Generated emf in a rotating coil

```formula
A coil of $N$ turns rotating at $\omega$ in a field gives $e = N\phi_m\omega\sin\omega t$, rms $E = 4.44fN\phi_m$.
In a DC machine the commutator rectifies it: $E = \dfrac{\phi ZNP}{60A}$.
```
