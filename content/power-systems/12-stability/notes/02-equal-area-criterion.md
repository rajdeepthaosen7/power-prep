## Reading stability from a graph

Solving the swing equation step by step is slow. For one machine on an infinite bus there is a shortcut that needs only the power-angle curve. While $P_m > P_e$ the rotor gains energy (area $A_1$); once $\delta$ passes the point where $P_e > P_m$ it gives energy back (area $A_2$). If the curve has enough room to give back everything it gained, the rotor stops and returns: stable. That is the **equal area criterion**.

## The idea

For **one machine connected to an infinite bus** (or two machines), we can tell if the system is transiently stable without solving the swing equation in time. Multiply the swing equation by $d\delta/dt$ and integrate:

```definition
**Equal area criterion:** the system is stable if the **accelerating area** $A_1$ (where $P_m > P_e$) can be matched by an equal **decelerating area** $A_2$ (where $P_e > P_m$) before $\delta$ passes the maximum angle $\delta_{max} = 180^\circ - \delta_0$ on the post-fault curve.
$$A_1 = A_2 \quad\Longleftrightarrow\quad \int_{\delta_0}^{\delta_{max}}(P_m - P_e)\,d\delta = 0$$
```

It tells us **whether** the system is stable (and the maximum swing), not the time behaviour. It applies to **synchronous** machines (generators and synchronous motors).

## Sudden increase in load (no fault)

```example Maximum sudden load
:::given
Machine on infinite bus at no load ($\delta_0 = 0$), $P_e = P_{max}\sin\delta$.
:::find
Largest sudden step of $P_m$ that keeps stability.
:::step Condition: the swing reaches $\delta_{max} = \pi - \delta_1$ exactly with equal areas, where $P_m = P_{max}\sin\delta_1$; equal areas give
$P_m(\delta_{max} - 0) = \int_0^{\delta_{max}}P_{max}\sin\delta\,d\delta$
:::step Solve numerically
$\delta_1 \approx 46.4^\circ$
:::step $P_m = P_{max}\sin46.4^\circ$
$0.724P_{max}$
:::answer
**About 72 % of $P_{max}$** — less than the steady-state limit.
```

![Equal area criterion for a sudden increase in mechanical input](fig:c-ps12-eac)

## Fault cleared on the same line

Three curves: pre-fault $P_{max1}$, during fault $P_{max2}$ (smaller, zero for a 3-phase fault at the generator bus), post-fault $P_{max3}$.

```formula
Critical clearing angle for a 3-phase fault at the sending end ($P_e = 0$ during fault), same pre- and post-fault curve:
$$\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0$$
Critical clearing time (only when $P_e = 0$ during the fault):
$$t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_sP_m}}$$
($\delta$ in radians, $\omega_s = 2\pi f$.)
```

```remember
- **Critical clearing angle/time:** the fault must be cleared before this, or the machine loses synchronism.
- Faster clearing → smaller $A_1$ → more stable.
- If one of two parallel lines trips (no fault), the post-fault $P_{max}$ falls; the rotor swings past the new equilibrium and oscillates about it if stable.
```

```watchout
The equal area criterion directly applies to **one machine – infinite bus** or two-machine systems. Multi-machine systems need numerical (step-by-step) solution of the swing equations.
```

## How the exam asks it

```remember
- Stable if the decelerating area $A_2$ can equal the accelerating area $A_1$ before $\delta$ reaches $\delta_{max} = 180° - \delta_1$.
- Critical clearing angle: the largest angle at which the fault can be cleared and still keep $A_1 = A_2$.
- Fault with zero transfer during the fault: $\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0$.
- Critical clearing **time** comes from the angle using the swing equation; faster breakers give more margin.
```

**Typical GATE-style question:** *"The equal area criterion is used to judge the… of a single machine connected to an infinite bus."* **Transient stability.**
