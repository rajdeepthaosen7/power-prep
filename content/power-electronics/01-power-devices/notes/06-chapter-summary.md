## The whole chapter on one page

### Formulas

```formula
- Conduction loss: $P = V_0I_{avg} + I_{rms}^2r$; MOSFET: $I_{rms}^2R_{DS(on)}$.
- Reverse recovery: $I_{RR} = t_{rr}\,di/dt$; $Q_{RR} = \tfrac12I_{RR}t_{rr} = \tfrac12t_{rr}^2\,di/dt$.
- dv/dt turn-on: $i = C_j\,dv/dt$.
- Gate pulse width (L load): $t = LI_L/V$; RL load: $i = \frac{V}{R}(1 - e^{-tR/L})$.
- di/dt limit with series L: $V/L$.
- Gate power with $V_g = kI_g$: $P_g = V_g^2/k$.
- Series string: $n_s = V/(V_{device}(1 - \text{DRF}))$.
- Series LC turn-off: conducts for $\pi\sqrt{LC}$.
- ODF $= I_B/I_{BS}$.
- Switching energy: area of $v \times i$; switching loss $= E \times f$.
```

### One-line facts that are asked again and again

```remember
- Diode: uncontrolled. SCR, TRIAC: semi-controlled (ON by gate, not OFF). BJT, MOSFET, IGBT, GTO: fully controlled.
- SCR: can be turned ON but not OFF with a gate pulse (that is why it is semi-controlled).
- SCR is a voltage-bidirectional, two-quadrant switch (blocks both polarities, conducts one way).
- Conducting SCR: all three junctions forward biased. Forward blocking: middle junction reverse biased.
- Latching current > holding current; typical ratio about 2 (2 to 3).
- Natural commutation: when the anode current becomes zero.
- Circuit turn-off time: the time for which the SCR is reverse biased by the commutation circuit; it must exceed the device turn-off time.
- Latching is present in the thyristor but absent in BJT, MOSFET, IGBT.
- Pulse transformer in a firing circuit: electrical isolation.
- Larger gate current: shorter delay time; rise time hardly changes.
- MOSFET: fastest, majority carrier, voltage controlled, ON state = resistor, body diode. Best for a 200 kHz laptop charger.
- IGBT: MOSFET input + BJT output; free from second breakdown; high input impedance.
- GTO: turned off by a negative gate current; low turn-off gain; current controlled.
- Only the MOSFET is a majority-carrier device; IGBT, diode, thyristor are minority-carrier devices.
- Anti-parallel diode across an SCR: turn-off loss falls, turn-off time rises.
- Uncontrolled switch: diode.
```

### Traps

```watchout
- A TRIAC and a MOSFET (via its channel or body diode) can carry current "backwards"; a thyristor and a GTO cannot.
- Use $I_{rms}^2$, not $I_{avg}^2$, for resistive losses.
- For the gate resistor, use the **lowest** supply voltage (worst case) so the gate always gets enough current.
- The gate pulse must last until the anode current reaches the **latching** (not holding) current.
- In a module with an anti-parallel diode, first find **which device carries the current** (its direction decides), then use that device's $V_0$ and $r$.
```
