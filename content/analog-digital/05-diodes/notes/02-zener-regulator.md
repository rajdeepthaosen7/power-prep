## Zener diode

```definition
**Zener diode:** a heavily doped diode designed to work in **reverse breakdown**. In breakdown, the voltage stays almost constant at $V_Z$ over a wide range of current → used as a **voltage regulator** and reference.
- Below about 5 V: **Zener breakdown** (field emission, negative temperature coefficient).
- Above about 6 V: **avalanche breakdown** (positive temperature coefficient).
```

## Zener shunt regulator

A series resistor $R_s$ from the input, Zener in parallel with the load.

```formula
$$I_s = \frac{V_{in} - V_Z}{R_s} = I_Z + I_L$$
Design rules:
- **Worst case for staying in regulation:** minimum $V_{in}$ and maximum $I_L$ → $I_Z \ge I_{Z,min}$.
- **Worst case for Zener power:** maximum $V_{in}$ and minimum $I_L$ → $P_Z = V_ZI_Z \le P_{Z,max}$.
```

```example Series resistor
:::given
$V_{in}$ = 20–30 V, $I_L$ = 10–15 mA, $V_Z = 5$ V, $I_{Z,min} = 0$.
:::find
$R_s$.
:::step Minimum input must still supply the maximum load
$R_s = \dfrac{20 - 5}{15\text{ mA}}$
:::step Evaluate
$1$ kΩ
:::step Check Zener current at 30 V, 10 mA: $I_s = 25/1000 = 25$ mA
$I_Z = 15$ mA (Zener must handle $5\times0.015 = 75$ mW)
:::answer
**$R_s = 1$ kΩ.**
```

```example Minimum load resistance
:::given
5 V, 2.5 W Zener; $R_s = 6$ Ω; input 6–8 V.
:::find
Minimum $R_L$.
:::step Zener current limit $= 2.5/5$
$0.5$ A
:::step At 8 V: $I_s = 3/6 = 0.5$ A — Zener can take all of it (open load is safe)
OK
:::step At 6 V: $I_s = 1/6 = 0.167$ A; the load can take at most this
$R_L \ge 5/0.167$
:::answer
**$R_{L,min} = 30$ Ω.**
```

```formula
**Line regulation** $= \dfrac{\Delta V_o}{\Delta V_{in}}$; **load regulation** $= \dfrac{V_{NL} - V_{FL}}{V_{FL}}\times100\%$.
A **series pass transistor** (emitter follower) with the Zener at its base handles larger currents: $V_o = V_Z - V_{BE}$.
```

## Other special diodes

- **LED:** emits light when forward biased (GaAs, GaP); forward drop 1.5–3 V.
- **Photodiode:** reverse biased; current proportional to light.
- **Varactor:** reverse-biased junction used as a voltage-controlled capacitor.
- **Schottky:** metal–semiconductor, low drop (0.3 V), very fast (no stored charge).
- **Tunnel diode:** negative resistance region (very heavy doping).
