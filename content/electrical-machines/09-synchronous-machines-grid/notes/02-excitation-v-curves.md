## Effect of field current on an infinite bus

An **infinite bus** has fixed voltage and frequency. A machine connected to it:
- **Real power** is set only by the **mechanical** side (turbine input for a generator, shaft load for a motor).
- **Field current** changes only the **reactive power**, and so the current, power factor and load angle.

```remember
| | Under-excited ($E\cos\delta < V$) | Normal | Over-excited ($E\cos\delta > V$) |
|---|---|---|---|
| **Generator** | absorbs VARs, **leading** pf | unity pf | supplies VARs, **lagging** pf |
| **Motor** | draws lagging current, absorbs VARs | unity pf | draws **leading** current, supplies VARs |
For a motor at leading pf, $E > V$ (over-excited).
```

```example Raising excitation of a generator at upf
:::given
Generator on an infinite bus at 50 MW, unity pf. Field current is increased (turbine power unchanged).
:::find
Effect on current, power factor, load angle.
:::step P constant: $E\sin\delta$ constant; E rises
$\delta$ **decreases**
:::step Machine now over-excited
supplies VARs → pf becomes **lagging**
:::step Extra reactive current added to the same active current
stator current **increases**
:::answer
**Current increases, pf becomes lagging, load angle decreases.**
```

## V-curves

```definition
**V-curve:** armature current plotted against field current at constant load. It is V-shaped; the **minimum current** is at **unity power factor**. Joining the minima of curves for different loads gives the unity-pf line. Plotting pf against field current gives inverted-V curves.
```

```formula
At constant load and voltage, real power fixed → $I\cos\phi$ constant:
$$I_2 = I_1\frac{\cos\phi_1}{\cos\phi_2}$$
```

```example Current at 0.5 leading pf
:::given
Motor draws 200 A at upf at rated load. Excitation raised until pf = 0.5 leading (same load, same voltage).
:::find
New line current.
:::step $I\cos\phi$ constant: $200\times1 = I\times0.5$
$I = 400$ A
:::answer
**400 A.**
```

## Synchronous condenser and pf correction

An **over-excited synchronous motor running without load** draws a leading current and acts as a variable capacitor: a **synchronous condenser**. It gives smooth, continuously variable VAR control (can also absorb VARs when under-excited), and is used at receiving-end substations.

## Parallel operation and synchronizing

```remember
**Conditions to connect an alternator to the bus (synchronizing):**
1. Equal **voltage** (rms).
2. Equal **frequency**.
3. Same **phase sequence**.
4. Voltages **in phase** at the instant of closing.
Machine ratings need **not** be equal.
Instruments: voltmeters, frequency meter, **synchroscope** (or three-lamp dark/bright method).
```

```remember
**Load sharing between parallel alternators:**
- Change **real power** share → change the **prime mover** input (governor setting).
- Change **reactive power** share → change the **excitation**.
```
