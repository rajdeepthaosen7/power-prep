## Induction-type energy meter

```definition
A single-phase energy meter has an aluminium **disc** turned by eddy currents from two magnets: the **shunt magnet** (pressure coil, across the supply) and the **series magnet** (current coil, in the line). A **brake magnet** (permanent magnet) gives a braking torque proportional to speed. The disc speed is proportional to **power**, so the number of revolutions is proportional to **energy**, counted by the **register**.
```

```formula
$$\text{Meter constant } K = \frac{\text{revolutions}}{\text{energy in kWh}}, \qquad \text{revolutions} = K \times P(\text{kW}) \times t(\text{h})$$
```

```example Meter constant
:::given
10 revolutions in 100 s with a 450 W load.
:::find
$K$ in rev/kWh.
:::step Power in kW
$450\ \text{W} = 0.45$ kW
:::step Time in hours
$100/3600 = 0.02778$ h
:::step Energy
$0.45\times0.02778 = 0.0125$ kWh
:::step Revs per kWh
$10/0.0125 = 800$
:::answer
$K = 800$ rev/kWh
```

```example Load power from disc speed
:::given
$K = 1200$ rev/kWh; 5 revolutions in 75 s.
:::find
Load power.
:::step Energy for 5 revs
$5/1200 = 0.004167$ kWh
:::step Time in hours
$75/3600 = 0.02083$ h
:::step Power
$0.004167/0.02083 = 0.2$ kW
:::answer
200 W.
```

```example Energy over an hour
:::given
$K = 600$ rev/kWh; 500 revolutions in 30 s.
:::find
Energy used in one hour at that rate.
:::step Revs in one hour
$500\times(3600/30) = 500\times120 = 60000$
:::step Divide by $K$
$60000/600 = 100$
:::answer
100 kWh (units).
```

## Errors and adjustments

```remember
- **Creeping**: the disc turns slowly with **no load** (pressure coil energised only), from over-compensation of friction or overvoltage. Cure: two small **holes** drilled on opposite sides of the disc (or a small iron piece on the spindle).
- **Lag adjustment** (shading band / copper loop on the shunt magnet): makes the shunt flux lag $V$ by exactly 90° so the meter reads correctly at all pf.
- **Friction (light-load) adjustment**: a small extra torque to overcome friction at light load.
- **Speed (full-load) adjustment**: move the **brake magnet**.
- Energy meters are tested with **phantom loading** too.
```

```watchout
- Change seconds to hours before working with kWh.
- Creeping happens only in **energy meters** (indicating instruments have control springs).
```
