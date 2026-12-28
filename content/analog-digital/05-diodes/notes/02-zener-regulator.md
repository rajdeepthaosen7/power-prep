Turn a Zener diode round so it is reverse biased and it behaves like a pressure-release valve: once the voltage reaches its breakdown value Vz, it lets just enough current through to hold the voltage there. Put a resistor in front of it and you have a simple voltage regulator, which is exactly what most questions ask you to design or check.

## Zener diode

```definition
**Zener diode:** a heavily doped diode designed to work in **reverse breakdown**. In breakdown, the voltage stays almost constant at $V_Z$ over a wide range of current → used as a **voltage regulator** and reference.
- Below about 5 V: **Zener breakdown** (field emission, negative temperature coefficient).
- Above about 6 V: **avalanche breakdown** (positive temperature coefficient).
```

![Zener V-I characteristic: the reverse voltage stays near Vz over a wide range of current](fig:ad5-zener)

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
:::idea Worst case: lowest input and largest load. Then the current must still be enough.
:::step Minimum input must still supply the maximum load
$R_s = \dfrac{20 - 5}{15\text{ mA}}$
:::step Evaluate
$1$ kΩ
:::step Check Zener current at 30 V, 10 mA: $I_s = 25/1000 = 25$ mA
$I_Z = 15$ mA (Zener must handle $5\times0.015 = 75$ mW)
:::answer
**$R_s = 1$ kΩ.**
:::remember **R_s = (V_min − V_Z)/I_L,max.** Then check the Zener at the other end.
```

```example Minimum load resistance
:::given
5 V, 2.5 W Zener; $R_s = 6$ Ω; input 6–8 V.
:::find
Minimum $R_L$.
:::idea At the lowest input only 167 mA come through. More the load cannot have.
:::step Zener current limit $= 2.5/5$
$0.5$ A
:::step At 8 V: $I_s = 3/6 = 0.5$ A — Zener can take all of it (open load is safe)
OK
:::step At 6 V: $I_s = 1/6 = 0.167$ A; the load can take at most this
$R_L \ge 5/0.167$
:::answer
**$R_{L,min} = 30$ Ω.**
:::remember **R_L,min = V_Z/I_s,min.**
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

## How the exam asks it

```remember
- Series resistor current $I_R = (V_{in} - V_Z)/R$; Zener current $I_Z = I_R - I_L$.
- Regulation holds while $I_{ZK} \le I_Z \le I_{Zmax}$.
- Worst case for a too-small Zener current: lowest input, largest load current.
- Below about 5 V breakdown is Zener (negative temperature coefficient); above about 6 V it is avalanche (positive).
```

**Typical GATE-style question:** A 10 V Zener is fed from 20 V through 500 Ω and the load draws 10 mA. The Zener current is (A) 20 mA (B) 10 mA (C) 30 mA (D) 0 mA. Answer: (B), because I_R = 10/500 = 20 mA and 20 − 10 = 10 mA.
