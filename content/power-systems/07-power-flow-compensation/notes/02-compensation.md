## Keeping the voltage in its lane

A line is like a long hose that leaks a little (capacitance makes reactive power) and resists flow (inductance uses reactive power). At night, with little load, the line makes more reactive power than it uses and the far-end voltage creeps **up**. In the evening peak it uses more than it makes and the voltage **sags**. Compensation means adding equipment that takes in or gives out reactive power, so the voltage stays near its rated value at every load, and the line can carry more.

## Why compensate?

A line both **produces** reactive power (its shunt capacitance) and **absorbs** it (series inductance, $I^2X$). At light load the capacitance wins and the voltage rises; at heavy load the inductance wins and the voltage sags. Compensation keeps voltages within limits and raises power transfer.

## Shunt compensation

```definition
- **Shunt reactor:** absorbs reactive power. Used at **light load** to stop the receiving-end voltage rising (Ferranti effect) on long EHV lines and cables.
- **Shunt capacitor:** supplies reactive power. Used at **heavy load** and at industrial loads to **improve power factor**, cut current and losses, and raise voltage.
- **Synchronous condenser:** an unloaded synchronous motor; over-excited it supplies VARs, under-excited it absorbs them — smooth control both ways.
- **SVC / STATCOM:** power-electronic, fast, continuously variable.
```

```formula
Reactive power of fixed shunt elements:
- Reactor: $Q = \dfrac{V^2}{\omega L} \propto \dfrac{V^2}{f}$
- Capacitor: $Q = V^2\omega C \propto V^2f$
```

```example Shunt reactor at low voltage
:::given
50 MVAR, 400 kV shunt reactor at a bus whose voltage is 360 kV.
:::find
Reactive power absorbed.
:::step $Q \propto V^2$: $(360/400)^2$
$0.81$
:::step $50\times0.81$
$40.5$ MVAR
:::answer
**40.5 MVAR.**
```

```example Reactor at off-nominal voltage and frequency
:::given
100 MVAR reactor at 98 % voltage and 96 % frequency.
:::find
Reactive power absorbed.
:::step $Q \propto V^2/f$: $0.98^2/0.96$
$0.9604/0.96 = 1.0004$
:::step $100\times1.0004$
$100.04$ MVAR
:::answer
**100.04 MVAR.**
```

![Series capacitor, shunt reactor and shunt capacitor on a line](fig:c-ps7-compensation)

## Power factor correction

```formula
Capacitor needed to raise pf from $\cos\phi_1$ to $\cos\phi_2$ at constant real power $P$:
$$Q_C = P(\tan\phi_1 - \tan\phi_2)$$
```

```example Capacitor for an induction motor
:::given
Motor draws 12 MW at 0.6 lagging; improve to 0.8 lagging.
:::find
Capacitor MVAR.
:::step $\tan\phi_1 = 0.8/0.6$
$1.333$ → $Q_1 = 16$ MVAR
:::step $\tan\phi_2 = 0.6/0.8$
$0.75$ → $Q_2 = 9$ MVAR
:::step $Q_C = 16 - 9$
$7$ MVAR
:::answer
**7 MVAR.**
```

```example Capacitor goes out of service
:::given
4 MW load held at 0.97 lagging by a 2 MVAR capacitor.
:::find
Power factor if the capacitor trips.
:::step Net Q at 0.97: $4\tan(\cos^{-1}0.97)$
$4\times0.2506 = 1.0$ MVAR
:::step Load's own Q $= 1.0 + 2$
$3$ MVAR
:::step $\cos\phi = 4/\sqrt{16 + 9}$
$0.80$
:::answer
**0.80 lagging.**
```

![Power factor correction: P stays the same, the capacitor supplies part of Q](fig:c-ps7-pf)

## Series compensation

```definition
**Series capacitor:** a capacitor in series with the line cancels part of its inductive reactance.
$$X_{eff} = X_L - X_C, \qquad \text{degree of compensation } k = \frac{X_C}{X_L}\ (\text{usually }25\text{–}70\%)$$
```

```remember
Benefits:
- **More power transfer** and better **steady-state and transient stability** ($P_{max} = V_SV_R/X_{eff}$). This is the preferred way to boost power on long EHV lines.
- Less voltage drop; in **distribution** lines, a series capacitor reduces voltage drop and **flicker** caused by fluctuating loads (it acts instantly, in proportion to current).
- Better load sharing between parallel lines.
Problems: **sub-synchronous resonance** (SSR) with turbine-generator shafts; high voltage across the capacitor during faults (protected by MOV/spark gap).
```

```watchout
- Shunt capacitors improve **power factor**; series capacitors mainly improve **power transfer and voltage drop**.
- A series capacitor does little for a load with near-unity power factor in a **distribution** line where R dominates.
```

## How the exam asks it

```remember
- Light load / Ferranti rise → **shunt reactor**. Heavy load / low pf → **shunt capacitor**.
- Capacitor needed: $Q_C = P(\tan\phi_1 - \tan\phi_2)$.
- Shunt capacitor $Q \propto V^2 f$; shunt reactor $Q \propto V^2/f$.
- **Series capacitor**: raises power transfer and stability, cuts voltage drop and flicker; risk of **sub-synchronous resonance**.
- Synchronous condenser: over-excited gives VAr, under-excited absorbs VAr.
```

**Typical GATE-style question:** *"Series capacitors on long EHV lines are used mainly to…"* **Increase power transfer capability (and improve stability).**
