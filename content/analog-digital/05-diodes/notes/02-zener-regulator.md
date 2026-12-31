## The idea: an overflow in a water tank

A tank in the bathroom has an overflow pipe near the top. However much water comes in, the level never rises above this pipe. The surplus runs away. A **Zener diode** is such an overflow for voltage. When the voltage reaches $V_Z$, it lets just as much current run away as is needed to hold the level.

And one thing follows at once: if too little water comes in, the overflow is dry and the level falls. The same holds for the Zener, and this is the core of every design question.

## Zener diode

An ordinary diode in reverse blocks. But at some high voltage it gives way. There are two ways in which this happens.

- **Zener breakdown (below about 5 V).** Both sides are doped very heavily, so the depletion layer is very thin. A few volts over a very thin layer make a huge field. It tears electrons straight out of their bonds. When it is warm, they sit looser, so it happens earlier: $V_Z$ **falls** with temperature.
- **Avalanche breakdown (above about 6 V).** Lighter doping, a thicker layer. An electron runs through it, gets fast, hits an atom and knocks out another electron. Now two run, then four. When it is warm, the atoms shake more and the electron is stopped sooner, before it is fast enough. So a higher voltage is needed: $V_Z$ **rises** with temperature.

Near 5 to 6 V both are at work and the two effects cancel. This is why good reference diodes have about 5.6 V.

![Zener V-I characteristic: the reverse voltage stays near Vz over a wide range of current](fig:ad5-zener)

```remember
- Breakdown does not harm the diode. **Heat** does: keep $V_ZI_Z$ below the rated power.
- Below a small knee current $I_{ZK}$ it stops regulating.
- Forward, it is an ordinary diode with 0.7 V.
```

```example Worked example 1: a real Zener (GATE 2004)
A Zener has $V_Z = 3.3$ V and an inner resistance of 0.1 kΩ. The voltage across it is 3.5 V. Find its current.
:::given $\given{V_Z = 3.3\ \text{V}},\ \given{R_Z = 0.1\ \text{k}\Omega},\ \given{3.5\ \text{V}}$
:::find $I_Z$
:::idea A real Zener is a battery of $V_Z$ with a small resistor.
:::step What is left for the resistor.
$3.5 - 3.3 = 0.2$ V
:::step Ohm.
$0.2/0.1$
:::answer $\ans{I_Z = 2\ \text{mA}}$
:::remember **Use the voltage across it. The rest of the circuit is not needed.**
```

## Zener shunt regulator

A resistor $R_s$ from the input, the Zener across the load.

![The shunt regulator: the resistor current is shared by Zener and load](fig:ad5-reg)

The voltage over $R_s$ is fixed as soon as the Zener works, so its current is fixed too. This current is **shared**. If the load takes more, the Zener gets less. The sum stays.

```formula
$$I_s = \frac{V_{in} - V_Z}{R_s} = I_Z + I_L$$
```

**The two worst cases.** There is a danger at each end.

1. **The overflow runs dry:** little comes in and much is taken. Lowest $V_{in}$, largest load. Here $I_Z$ must still be at least $I_{ZK}$.
2. **The overflow is flooded:** much comes in and nothing is taken. Highest $V_{in}$, no load. Here $V_ZI_Z$ must stay below the rated power.

```formula
$$R_s \le \frac{V_{in,min} - V_Z}{I_{ZK} + I_{L,max}}$$
$$R_s \ge \frac{V_{in,max} - V_Z}{I_{Z,max} + I_{L,min}}$$
```

**First test whether the Zener works at all.** Take it out in your mind. Would the voltage at its place be above $V_Z$? Only then does it break down.

```example Worked example 2: the series resistor
$V_{in}$ = 20 to 30 V, $I_L$ = 10 to 15 mA, $V_Z = 5$ V, $I_{ZK} = 0$. Find the largest $R_s$ and the Zener power then.
:::given $\given{20\text{ to }30\ \text{V}},\ \given{10\text{ to }15\ \text{mA}},\ \given{5\ \text{V}}$
:::find $R_s$, $P_Z$
:::idea Resistor from the dry end, power from the flooded end.
:::step Dry: 20 V and 15 mA.
$15/15\ \text{mA} = 1$ kΩ
:::step Flooded: 30 V and 10 mA. Resistor current.
$25/1 = 25$ mA
:::step Zener current and power.
$15$ mA, $5\times15$
:::answer $\ans{R_s = 1\ \text{k}\Omega,\ P_Z = 75\ \text{mW}}$
:::remember **Two ends, two questions.**
```

```example Worked example 3: smallest load resistance (GATE 2013)
10 V feeds a 5 V Zener through 100 Ω. The knee current is 10 mA. Find the smallest $R_L$ and the power rating of the Zener.
:::given $\given{10\ \text{V}},\ \given{100\ \Omega},\ \given{I_{ZK} = 10\ \text{mA}}$
:::find $R_{L,min}$, $P_Z$
:::idea The resistor always brings the same current. Share it.
:::step Current through the resistor.
$5/100 = 50$ mA
:::step The Zener needs 10, so the load may take 40.
$R_L = 5/0.04 = 125\ \Omega$
:::step No load: all 50 mA go into the Zener.
$5\times50 = 250$ mW
:::answer $\ans{125\ \Omega,\ 250\ \text{mW}}$
:::remember **Full load for R, no load for the power.**
```

```example Worked example 4: input that changes (GATE 2021)
A 5 V, 2.5 W ideal Zener has $R_s = 6\ \Omega$ and an input of 6 to 8 V. Find the smallest $R_L$.
:::given $\given{6\text{ to }8\ \text{V}},\ \given{6\ \Omega},\ \given{2.5\ \text{W}}$
:::find $R_{L,min}$
:::idea Dry end: the lowest input.
:::step Current at 6 V.
$1/6 = 0.167$ A
:::step All of it to the load.
$5/0.167 = 30\ \Omega$
:::step Check the flooded end: 8 V, no load.
$3/6 = 0.5$ A, $2.5$ W: just allowed
:::answer $\ans{R_{L,min} = 30\ \Omega}$
:::remember **R = V_Z over the smallest current that comes in.**
```

```example Worked example 5: saving the Zener (GATE 2014)
A bridge with a capacitor gets $20/\sqrt2$ V rms. $R_s$ feeds a 5 V, 1/4 W Zener and a load that may be anything. Find the smallest $R_s$.
:::given $\given{V_m = 20\ \text{V}},\ \given{5\ \text{V}},\ \given{0.25\ \text{W}}$
:::find $R_{s,min}$
:::idea Flooded end: no load.
:::step Allowed current.
$0.25/5 = 50$ mA
:::step Voltage over $R_s$: from the peak that the capacitor holds.
$20 - 5 = 15$ V
:::step Ohm.
$15/0.05$
:::answer $\ans{R_s = 300\ \Omega}$
:::remember **"All values of R_L" means: think of no load.**
```

```formula
**Line regulation** $= \dfrac{\Delta V_o}{\Delta V_{in}}$

**Load regulation** $= \dfrac{V_{NL} - V_{FL}}{V_{FL}}\times100\ \%$
```

## Series regulator: let a transistor carry the load

The shunt regulator wastes current: at no load everything goes into the Zener. For amperes this is not possible. The new idea: let the Zener hold only the **base** of a transistor, which needs very little current. The emitter follows the base, 0.6 V lower, and delivers the large current.

![Series regulator: the Zener holds the base, the emitter follows](fig:ad5-series)

```formula
$$V_o = V_Z - V_{BE}$$
Power lost in the transistor $= (V_{in} - V_o)I_L$

$$\eta \approx \frac{V_o}{V_{in}}$$
```

The efficiency is just the ratio of the voltages, because the **same current** goes in and out. A linear regulator is like a tap that throttles: the rest becomes heat. This is why switching converters took over for higher power.

```example Worked example 6: heat in the transistor (GATE 2007)
$V_{in} = 10$ V, a 6.6 V Zener at the base, $V_{BE} = 0.6$ V, load 10 Ω. Find the power in the transistor.
:::given $\given{10\ \text{V}},\ \given{6.6\ \text{V}},\ \given{0.6\ \text{V}},\ \given{10\ \Omega}$
:::find $P_T$
:::idea Output, then current, then the voltage that is left over the transistor.
:::step Output and current.
$6$ V, $0.6$ A
:::step Over the transistor.
$10 - 6 = 4$ V
:::step Power.
$4\times0.6$
:::answer $\ans{P_T = 2.4\ \text{W}}$
:::remember **3.6 W is the load. The transistor gets the rest.**
```

```example Worked example 7: efficiency (GATE 2026)
$V_{in} = 10$ V, base held at 5.4 V, $V_{BE} = 0.6$ V. Ignore the small currents. Find the highest efficiency.
:::given $\given{10\ \text{V}},\ \given{5.4\ \text{V}},\ \given{0.6\ \text{V}}$
:::find $\eta$
:::idea Same current: ratio of voltages.
:::step Output.
$5.4 - 0.6 = 4.8$ V
:::answer $\ans{\eta = 48\ \%}$
:::remember **Out over in, in volts.**
```

```example Worked example 8: is the Zener on at all? (GATE 2023)
25 V feeds the collector, and the base through 7 kΩ. The emitter goes through 10 Ω to the output, with 20 Ω to ground. A 5 V Zener lies from the base to the output. $\beta = 99$, $V_{BE} = 0$. Find the current in the 20 Ω.
:::given $\given{25\ \text{V}},\ \given{7\ \text{k}\Omega},\ \given{10\ \Omega},\ \given{20\ \Omega},\ \given{\beta = 99}$
:::find $I$
:::idea This is a current limiter: the Zener would open when the 10 Ω drops 5 V, that is at 500 mA. Test whether we ever get there.
:::step Zener off: base current through 7 kΩ and 30 Ω, the latter seen 100 times larger.
$I_B = 25/(7000 + 3000) = 2.5$ mA
:::step Emitter current.
$100\times2.5 = 250$ mA
:::step Test: drop over 10 Ω.
$2.5$ V, below 5: Zener off, right
:::answer $\ans{250\ \text{mA}}$
:::remember **Never believe a Zener without a test.**
```

## Other special diodes

Each of them uses one small piece of what you already know about the junction.

- **LED:** when an electron falls into a hole, energy comes free. In silicon it becomes heat, in GaAs or GaN it becomes **light**. Works forward biased, 1.5 to 3.5 V. The larger the energy step, the bluer the light.
- **Photodiode:** the reverse. Light creates pairs in the depletion layer and the field sweeps them out. Works **reverse** biased. The current is proportional to the light.
- **Solar cell:** the same without a battery. It gives power itself.
- **Varactor:** a depletion layer between two conducting pieces is a **capacitor**. More reverse voltage makes the layer wider and the capacitance **smaller**. Used for tuning.
- **Schottky:** metal on n-silicon. Only electrons carry the current, no holes that must be cleared away. So it is **very fast**, and its drop is only about 0.3 V.
- **Tunnel diode:** doping so heavy that electrons slip straight through the thin wall. Between peak and valley the current **falls** while the voltage rises: **negative resistance**. Used in very fast oscillators.

```example Worked example 9: a varactor
A varactor has $C\propto1/\sqrt{V}$ (reverse voltage with the wall included). It has 40 pF at 4 V. What has it at 16 V?
:::given $\given{40\ \text{pF at}\ 4\ \text{V}}$
:::find $C$ at 16 V
:::idea Four times the voltage, twice the width.
:::step Ratio.
$\sqrt{4/16} = 1/2$
:::answer $\ans{C = 20\ \text{pF}}$
:::remember **Wider layer, smaller capacitor.**
```

## The reason behind each result

```remember
- **Zener below 5 V: field tears electrons out. Above 6 V: avalanche.** Heat helps the first and hinders the second.
- **$I_s$ is fixed and shared:** its two ends have fixed voltages.
- **Dry end sets $R_s$ or $R_L$, flooded end sets the power.**
- **Linear regulator $\eta = V_o/V_{in}$:** the same current in and out.
```

## How the exam asks it

### What APSC asks

```remember
- A Zener works in reverse breakdown, as a voltage regulator.
- Temperature sign of Zener and avalanche breakdown.
- Which special diode for what: LED forward, photodiode reverse, varactor as a capacitor, tunnel diode with negative resistance.
```

### What GATE asks

```remember
- Limits of $R_s$ and $R_L$, rating of the Zener.
- Loss and efficiency of a series regulator.
- Test whether the Zener is on.
```

**Typical GATE-style question:** A 10 V Zener is fed from 20 V through 500 Ω and the load draws 10 mA. The Zener current is (A) 20 mA (B) 10 mA (C) 30 mA (D) 0 mA. Answer: (B), because $I_s = 10/500 = 20$ mA and $20 - 10 = 10$ mA.
