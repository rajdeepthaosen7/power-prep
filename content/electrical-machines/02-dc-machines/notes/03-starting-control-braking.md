## Why a starter

At the moment of starting, the armature is still, so $E_b = 0$ and $I_a = V/R_a$, which is huge ($R_a$ is a fraction of an ohm). A **starter** puts resistance in series with the armature and cuts it out step by step as the speed (and $E_b$) builds up. Its job: **limit the starting current**.

```formula
| Starter | Used for | Key feature |
|---|---|---|
| 2-point | series motors | no-load release (trips if load is lost) |
| 3-point | shunt motors | hold-on (no-volt) coil **in series with the field** |
| 4-point | shunt motors with **field-weakening** speed control | hold-on coil connected **directly across the supply**, so changing field current does not release it |
```

```remember
- During starting, the shunt field is kept at **full** strength (field rheostat cut out): full flux gives the most torque per ampere, so the motor accelerates fast with the least current.
- Overload release trips on too much current; no-volt release trips if supply fails.
```

## Speed control

From $N \propto \dfrac{V - I_aR_a}{\phi}$ there are three handles:

```formula
| Method | What changes | Speed range | Notes |
|---|---|---|---|
| **Field (flux) control** | $\phi$ (rheostat in field) | **above** base speed | constant power region; more field resistance → less flux → **higher** speed |
| **Armature voltage control** | $V$ (Ward-Leonard, converter) | **below** base speed | constant torque region; smooth, efficient |
| **Armature resistance control** | $R$ in series with armature | below base speed | wasteful (heat), poor regulation |
```

```remember
- Base speed = speed at rated voltage and rated field.
- **Direction of rotation:** reverse the current in **either** the field **or** the armature. Reversing **both** (e.g. swapping the supply leads of a series or shunt motor) leaves the direction unchanged.
```

## Electric braking

```formula
| Method | How | Energy goes to | Remark |
|---|---|---|---|
| **Regenerative** | motor runs faster than no-load speed (e.g. going downhill), $E_b > V$ | back to the supply | most efficient; cannot stop the motor |
| **Dynamic (rheostatic)** | disconnect from supply, connect armature across a resistor, keep field excited | heat in the resistor | braking weakens as speed falls |
| **Plugging (counter-current)** | reverse the **armature** supply connections | supply + resistor | fastest stop; very high current; switch off at zero speed or it reverses |
```

```watchout
- "Disconnect and short through a resistance" = **dynamic** braking, not regenerative.
- Plugging reverses the **armature** (the field has high inductance and reverses slowly).
- Field control can only raise speed above base; to go below base use armature voltage.
```
