## Parts of a DC machine

```definition
- **Field (stator) poles**, wound with field coils, make the main flux $\phi$ (weber per pole).
- **Armature (rotor)**: conductors in slots. They cut the flux and an emf is induced in them ($e = Blv$).
- **Commutator + brushes**: the emf in each conductor is **alternating**; the commutator, a mechanical switch, turns it into DC at the brushes.
- **Interpoles** (small poles between main poles) and **compensating winding** (in slots in the main pole faces): fight armature reaction.
```

```remember
- Only the **coil sides inside the slots** (under the poles) produce emf. The end connections (overhangs) only join them.
- A conductor's current **reverses** each time it passes from one pole to the next. So inside the armature the current is AC; at the terminals it is DC.
```

## Windings: lap and wave

```formula
| | Lap winding | Wave winding |
|---|---|---|
| Parallel paths $A$ | $A = P$ (number of poles) | $A = 2$ always |
| Suits | high current, low voltage | high voltage, low current |
| Current per conductor | $I_a/P$ | $I_a/2$ |
| Extra | needs equaliser rings | no equalisers |
```

```example Current in one conductor
:::given
4-pole lap winding, $I_a = 40$ A, speed 600 rpm.
:::find
Current in one conductor and how often it reverses.
:::step Parallel paths (lap)
$A = P = 4$
:::step Conductor current
$40/4 = 10$ A
:::step Revolutions per second
$600/60 = 10$ rps
:::step Pairs of poles passed per second
$10 \times 2 = 20$ Hz
:::step Period
$1/20 = 50$ ms, so each half (+10 A or −10 A) lasts 25 ms
:::answer
A trapezoidal ±10 A wave with 25 ms halves (the quick change happens during commutation).
```

## EMF equation

```formula
$$E = \frac{P\,\phi\,Z\,N}{60\,A}\ \text{volts}$$
$P$ = poles, $\phi$ = flux per pole (Wb), $Z$ = total armature conductors, $N$ = speed (rpm), $A$ = parallel paths.

Short form: $E = K\phi\omega$, with $\omega$ in rad/s and $K = PZ/(2\pi A)$.
```

```example Flux per pole
:::given
4-pole wave-wound dynamo; 51 slots × 20 conductors; $E = 357$ V at 8500 rpm.
:::find
$\phi$.
:::step Total conductors
$Z = 51\times20 = 1020$
:::step Parallel paths (wave)
$A = 2$
:::step Rearrange
$\phi = \dfrac{60\,A\,E}{P\,Z\,N}$
:::step Top
$60\times2\times357 = 42840$
:::step Bottom
$4\times1020\times8500 = 34{,}680{,}000$
:::step Divide
$42840/34{,}680{,}000 = 0.00124$ Wb
:::answer
$\phi \approx 1.2$ mWb.
```

## Armature reaction

When the armature carries current, it makes its own flux. This **armature reaction** (1) **distorts** the main field (shifts the magnetic neutral axis: forward for a generator, backward for a motor) and (2) **weakens** it a little.

```formula
With brushes shifted by $\theta_m$ mechanical degrees ($I_c$ = conductor current):
$$\text{Demagnetising AT/pole} = Z\,I_c\,\frac{\theta_m}{360}, \qquad \text{Cross-magnetising AT/pole} = Z\,I_c\left(\frac{1}{2P} - \frac{\theta_m}{360}\right)$$
```

```remember
- **Interpoles** (in series with the armature): cancel armature reaction **in the commutating zone** and give sparkless commutation. Polarity: generator → same as the **next** main pole ahead; motor → same as the main pole **behind**.
- **Compensating winding** (in pole-face slots, in series with the armature): cancels armature reaction **under the poles**, prevents **flashover** at the commutator. Used in large machines.
- Because interpoles and compensating winding carry armature current, they reverse by themselves if the machine changes from motor to generator.
```

## Generator basics

```remember
- **Self-excited** generators build up from **residual magnetism**. No residual flux → no build-up (cure: flash the field from a battery).
- Build-up also fails if the field resistance is **above the critical resistance**, or if the field connection opposes the residual flux, or if run backwards.
- **Polarity** depends on flux direction × rotation direction: reverse **one** of them to reverse polarity (both → no change).
- As a generator on fixed mains: $E = V + I_aR_a$ (it feeds current when $E > V$).
```

```watchout
- Wave winding: $A = 2$ no matter how many poles. Lap: $A = P$.
- In the emf equation, $N$ is in rpm with the 60; with $\omega$ use $E = K\phi\omega$.
- Interpoles → commutation; compensating winding → flashover and armature reaction under poles.
```
