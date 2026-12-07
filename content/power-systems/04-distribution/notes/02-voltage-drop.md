## Voltage drop in a DC distributor fed at one end

Loads $I_1, I_2, \ldots$ tapped at distances from the feeding end. The current in each section is the sum of all loads **beyond** it.

```formula
Drop $= \sum(\text{section current}\times\text{section resistance})$
For a **uniformly loaded** distributor ($i$ A per metre, length $\ell$, resistance $r$ Ω per metre of loop):
$$V_{drop,max} = \frac{ir\ell^2}{2} = \frac{IR}{2}$$
(half of what it would be if the total load $I = i\ell$ were at the far end).
```

```example Concentrated loads
:::given
DC distributor fed at A; loads 50 A at 100 m and 30 A at 200 m; loop resistance 0.1 Ω per 100 m.
:::find
Voltage drop at the far end.
:::step Section A–1 carries both loads
$50 + 30 = 80$ A, drop $80\times0.1 = 8$ V
:::step Section 1–2 carries the far load
$30$ A, drop $30\times0.1 = 3$ V
:::step Total
$8 + 3 = 11$ V
:::answer
**11 V drop at the far end.**
```

## Distributor fed at both ends

Feeding from both ends (equal voltages) cuts the drop and improves reliability. The point of **minimum voltage** is where the current from both ends meets.

```formula
Uniform loading, fed at both ends at equal voltage: $V_{drop,max} = \dfrac{ir\ell^2}{8}$ at the middle — a quarter of the one-end value.
```

## Loss minimisation by reconfiguration

In a meshed (ring) network run radially, the open point (tie switch) is chosen to **minimise losses**: open the branch that would naturally carry the **least** current, so the radial currents stay close to the natural (minimum-loss) current split of the closed ring.

```example Which branch to open
:::given
A ring fed at one bus with load currents equal at every bus; branch impedances differ.
:::find
How to choose the branch to open.
:::step Solve the closed ring: currents split inversely as the impedances of the two paths
find the branch with the smallest current
:::step Open that branch
its natural current is near zero, so little changes
:::answer
**Open the branch that carries the least current in the closed ring** — the losses then stay close to the ring's minimum.
```

## Kelvin's law (economic size of conductor)

```formula
The most economical conductor size is the one for which the **annual cost of energy lost** equals the **annual interest and depreciation** on the capital cost of the conductor (the part proportional to its cross-section).
```
It gives the minimum total cost but ignores voltage drop and current rating, so the answer is then checked against both.
