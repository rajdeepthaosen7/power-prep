## The method in one line

For a three-phase fault, draw the **positive-sequence (normal per-phase) reactance diagram** in per unit, take the prefault voltage at the fault point as **1 pu** (if no load data are given), reduce the network to one Thevenin reactance $X_{th}$ seen from the fault, and:

```formula
$$I_f = \frac{V_{pre}}{X_{th} + X_f} \ \text{(pu)}, \qquad I_f\text{ (A)} = I_f\text{ (pu)}\times I_{base}, \qquad I_{base} = \frac{\text{MVA}_{base}}{\sqrt3\,\text{kV}_{base}}\ \text{kA}$$
$X_f$ = fault impedance (0 for a bolted fault).
```

(Per-unit basics — base MVA, base kV, change of base — are in the Per-unit chapter. Here we use only: $X_{pu,new} = X_{pu,old}\times\dfrac{\text{MVA}_{new}}{\text{MVA}_{old}}\times\left(\dfrac{\text{kV}_{old}}{\text{kV}_{new}}\right)^2$.)

## Fault level (short-circuit MVA)

```definition
**Fault level** or **short-circuit MVA** at a point $= \sqrt3\,V_{L,pre}\,I_f$. With 1 pu prefault voltage:
$$\text{SC MVA} = \frac{\text{MVA}_{base}}{X_{th,pu}}$$
```

It is the "strength" of the system at that point: high fault level = stiff bus (voltage hardly dips with load), but also big fault currents and costly breakers.

```example Five alternators in parallel
:::given
Five alternators, each 5 MVA, 13.2 kV, reactance 25 % on its own base, all on one busbar.
:::find
Short-circuit MVA at the busbar.
:::step SC MVA of one machine $= 5/0.25$
$20$ MVA
:::step In parallel, fault MVAs add
$5\times20 = 100$ MVA
:::answer
100 MVA. Check by per unit on a common 25 MVA base: each machine is $0.25\times\dfrac{25}{5} = 1.25$ pu; five in parallel give $1.25/5 = 0.25$ pu; $25/0.25 = 100$ MVA ✓.
```

```example Fault current in kA
:::given
A 33 kV bus has a Thevenin reactance of 0.2 pu on a 100 MVA base.
:::find
3-phase fault current.
:::step $I_f = 1/0.2$
$5$ pu
:::step $I_{base} = 100/(\sqrt3\times33)$
$1.75$ kA
:::step Multiply
$5\times1.75 = 8.75$ kA
:::answer
8.75 kA (fault MVA $= 100/0.2 = 500$ MVA ✓: $\sqrt3\times33\times8.75 = 500$).
```

## Current-limiting reactors

If the fault level of a bus is too high for the available breakers, a **reactor** (an air-cored inductor) is put in series to add reactance.

```remember
- **Generator reactors** — in series with each generator.
- **Feeder reactors** — in series with each outgoing feeder; a fault on one feeder hardly disturbs the bus.
- **Bus-bar reactors** — between bus sections (ring or tie-bar system); the best compromise: little loss in normal operation, good limiting in faults.
- Reactors are air-cored so that their reactance stays constant even at huge fault currents (iron would saturate).
```

## Using the "fault current at another bus"

Because the network is linear, the voltage at any bus during a fault is $1 - (\text{drop})$, and the drop is proportional to the fault current.

```example Voltage at A for a fault at B
:::given
3-phase fault current is 10 pu for a fault at bus A and 8 pu for a fault at bus B. When the fault is at A, the voltage at B is 0.8 pu.
:::find
Voltage at A when the fault is at B.
:::step Fault at A: drop at B $= 1 - 0.8 = 0.2 = Z_{BA}\times10$
$Z_{BA} = 0.02$ pu
:::step Reciprocity: $Z_{AB} = Z_{BA}$
$0.02$
:::step Fault at B: drop at A $= Z_{AB}\times8$
$0.16$
:::step $V_A = 1 - 0.16$
$0.84$ pu
:::answer
0.84 pu. (This is the bus-impedance idea of the next topic.)
```

## How the exam asks it

```remember
- $I_f = V_{pre}/X_{th}$; take $V_{pre} = 1$ pu if not given.
- $I_{base} = \text{MVA}/(\sqrt3\,\text{kV})$ kA.
- SC MVA $= \text{MVA}_{base}/X_{th,pu}$; machines in parallel add fault MVA.
- Reactors (air-cored) limit fault current: generator, feeder, bus-bar types.
```

```watchout
- Put all reactances on one common base before combining.
- Fault MVA is $\sqrt3V_LI_f$, not $3V_LI_f$.
```

**Typical GATE-style question:** *"The fault level at a bus is 500 MVA on a 100 MVA base. The Thevenin reactance there is…"* $100/500 =$ **0.2 pu**.
