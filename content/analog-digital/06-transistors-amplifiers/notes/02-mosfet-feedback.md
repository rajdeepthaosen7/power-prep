## The idea: a gate that is moved without touching

The BJT needs a base current, small but not zero. In a chip with a billion transistors a billion small currents would melt it. Can we command a current **without any current**?

Yes, with an electric field. A plate over the silicon, separated by a layer of glass, pulls electrons to the surface as a comb pulls bits of paper. No current goes through the glass. This is the **MOSFET**: Metal, Oxide, Semiconductor, Field Effect Transistor.

## MOSFET

### How it is built and what happens

A p-type block. In it two n-type islands: **source** and **drain**. Between them, on the surface, the oxide (glass), and on top the **gate**.

1. **Gate at 0:** between source and drain there are two junctions back to back. One always blocks. No current.
2. **Gate positive:** it first pushes the holes away. When it is above the **threshold $V_{TH}$**, it pulls so many electrons to the surface that a thin n-layer appears: the **channel**. Now source and drain are joined.
3. **More gate voltage:** a thicker channel, more current.

![An n-channel MOSFET: the gate pulls electrons to the surface and makes a channel](fig:ad6-mos)

```remember
The gate is one plate of a capacitor. **No current flows into it** (except for charging). So the current gain is infinite.
```

### The current: derive it once

Let $V(x)$ be the voltage in the channel at the place $x$: 0 at the source, $V_{DS}$ at the drain. The charge that the gate holds at $x$ depends on what is above the threshold **there**:

$$q(x) = C_{ox}W\,[V_{GS} - V_{TH} - V(x)] \quad\text{for each metre}$$

Current = charge for each metre × speed, and speed = mobility × field = $\mu\dfrac{dV}{dx}$. So $I_D\,dx = \mu C_{ox}W[V_{GS} - V_{TH} - V]\,dV$. The current is the same everywhere. Add up from source to drain (length $L$):

$$I_D = \mu C_{ox}\frac WL\left[(V_{GS} - V_{TH})V_{DS} - \frac{V_{DS}^2}2\right]$$

**What happens when $V_{DS}$ grows?** At the drain end the difference between gate and channel gets smaller. When $V_{DS} = V_{GS} - V_{TH}$, nothing is left there: the channel is **pinched off** at its end. From now on more drain voltage falls over the tiny gap, and the electrons that arrive are just swept across. The current stays constant. Put this border value into the formula:

```formula
With $k = \mu C_{ox}W/L$:

| Region | Condition | Drain current |
|---|---|---|
| Cut-off | $V_{GS} < V_{TH}$ | $0$ |
| **Triode** (linear) | $V_{DS} < V_{GS} - V_{TH}$ | $k\left[(V_{GS} - V_{TH})V_{DS} - \tfrac12V_{DS}^2\right]$ |
| **Saturation** | $V_{DS}\ge V_{GS} - V_{TH}$ | $\tfrac12k(V_{GS} - V_{TH})^2$ |
```

![The curves of a MOSFET: first a resistor, after pinch-off a current source](fig:ad6-moscurve)

```watchout
**The word "saturation" means opposite things.** In a BJT it is the fully closed switch. In a MOSFET it is the flat part, where the amplifier works. The closed switch of a MOSFET is the **triode** region. Some books also write $I_D = K(V_{GS} - V_{TH})^2$ with $K = k/2$. Look which constant is given.
```

```example Worked example 1: gate tied to drain (GATE 2019)
5 µA flow into an NMOS with its gate joined to the drain. $\mu_nC_{ox} = 100$ µA/V², $W/L = 10$, $V_{TH} = 0.5$ V. Find $V_{out}$ at the drain.
:::given $\given{I = 5\ \mu\text{A}},\ \given{k = 1000\ \mu\text{A/V}^2},\ \given{V_{TH} = 0.5\ \text{V}}$
:::find $V_{GS}$
:::idea Gate = drain means $V_{DS} = V_{GS}$, larger than $V_{GS} - V_{TH}$. So always saturated.
:::step Square law.
$5 = \tfrac12\times1000\,x^2$
:::step Solve.
$x = 0.1$ V above threshold
:::answer $\ans{V_{out} = 0.6\ \text{V}}$
:::remember **Gate tied to drain: always saturated.**
```

```example Worked example 2: another resistor (GATE 2003)
Gate and drain are joined and fed from 10 V through $R_D$. $V_{TH} = 2$ V. With 1 kΩ the current is 4 mA. What is it with 4 kΩ?
:::given $\given{4\ \text{mA at}\ 1\ \text{k}\Omega},\ \given{V_{TH} = 2\ \text{V}}$
:::find $I$ at 4 kΩ
:::idea The first case gives the constant of the transistor.
:::step First case: gate at $10 - 4 = 6$ V.
$4 = K\cdot4^2,\ K = 0.25$
:::step Second case: gate at $10 - 4I$.
$I = 0.25(8 - 4I)^2$
:::step Try the options: 1.4.
$0.25\times2.4^2 = 1.44$ ✓
:::answer $\ans{I\approx1.4\ \text{mA}}$
:::remember **Not simply a quarter: with less current the gate voltage rises.**
```

```example Worked example 3: PMOS in the linear region (GATE 2004)
A PMOS has its source at +4 V, its gate at 0 V, $V_T = -1$ V. The drain goes through $R$ to ground. The current is 1 mA. For which $R$ is it in the linear region?
:::given $\given{V_{SG} = 4\ \text{V}},\ \given{|V_T| = 1\ \text{V}},\ \given{1\ \text{mA}}$
:::find $R$
:::idea A PMOS is the same upside down. Linear: little voltage over the transistor.
:::step Border.
$V_{SD} < 4 - 1 = 3$ V
:::step So the resistor must take more than
$4 - 3 = 1$ V
:::answer $\ans{R > 1\ \text{k}\Omega}$
:::remember **Large resistor, little left for the transistor: linear.**
```

### Four kinds, two questions

1. **Is there a current at $V_{GS} = 0$?** No: **enhancement** (the channel must first be made). Yes: **depletion** (it is built in).
2. **Which sign at the gate closes it?** The gate pushes away carriers of its own sign. Closed by minus: electrons, **n-channel**. Closed by plus: holes, **p-channel**.

GATE 2003: current at 0, and it vanishes at a positive gate voltage. So: depletion, p-channel.

```example Worked example 4: how much charge? (GATE 2020)
+3 V are applied to the gate of a MOS structure against its body. A box is drawn round everything, gate, oxide, silicon and body contact. How much charge is in the box?
:::given both plates are inside the box
:::find total charge
:::idea A battery makes no charge. It moves it from one plate to the other.
:::step As much plus on the gate as minus in the silicon.
$+Q - Q$
:::answer $\ans{0}$
:::remember **It is a capacitor. A capacitor as a whole is neutral.**
```

## MOSFET amplifiers

As with the BJT, look only at the wiggles. The slope of the square law:

$$g_m = \frac{dI_D}{dV_{GS}} = k(V_{GS} - V_{TH}) = \sqrt{2kI_D} = \frac{2I_D}{V_{GS} - V_{TH}}$$

The model is even simpler than before: the gate is **open** ($r_\pi = \infty$), and a current source $g_mv_{gs}$ lies from drain to source. In reality the flat part rises a little, so a large resistance $r_{ds}$ lies parallel to the source.

```remember
| Stage | In, out | Gain | Like |
|---|---|---|---|
| **Common source** | gate, drain | $-g_mR_D$ (turns over) | CE |
| **Common gate** | source, drain | $+g_mR_D$ | CB, low $R_{in} = 1/g_m$ |
| **Common drain** (follower) | gate, source | $\dfrac{g_mR_S}{1 + g_mR_S}\approx1$ | CC, buffer |
```

```example Worked example 5: from the curves (GATE 2005)
In the flat region $I_D$ = 1, 2, 3, 4 mA for $V_{GS}$ = 1, 2, 3, 4 V. $R_D = 10$ kΩ. Find $g_m$ and the gain of the common source stage.
:::given the four points, $\given{R_D = 10\ \text{k}\Omega}$
:::find $g_m$, $A_v$
:::idea Slope: change of current over change of voltage.
:::step Slope.
$1\ \text{mA}/1\ \text{V} = 1$ mS
:::step Gain.
$-1\times10$
:::answer $\ans{g_m = 1\ \text{mS},\ A_v = -10}$
:::remember **mS × kΩ is a plain number.**
```

```example Worked example 6: common source (GATE 2020)
$R_D = 4.7$ kΩ, $g_m = 520$ µA/V. Find the gain.
:::given $\given{4.7\ \text{k}\Omega},\ \given{0.52\ \text{mS}}$
:::find $A_v$
:::idea mS times kΩ, with a minus.
:::step Multiply.
$0.52\times4.7 = 2.44$
:::answer $\ans{A_v = -2.44}$
:::remember **A MOSFET gives much less gain than a BJT at the same current.**
```

```example Worked example 7: cascode (GATE 2025)
$M_2$ (gate at a fixed voltage) stands on top of $M_1$. Both have $g_m$ and $r_{ds}$. Find the output impedance at the drain of $M_2$.
:::given equal $\given{g_m,\ r_{ds}}$, gates without signal
:::find $R_{out}$
:::idea Push a test current $i$ into the output and find the voltage.
:::step It goes down through $M_1$: the middle node rises by
$v_x = i\,r_{ds}$
:::step The gate of $M_2$ stands still, so its $v_{gs} = -v_x$. Its source gives $-g_mv_x$, and $r_{ds}$ of $M_2$ must carry
$i + g_m\,i\,r_{ds}$
:::step Voltage at the output.
$v = i\,r_{ds} + (i + g_mi\,r_{ds})r_{ds}$
:::answer $\ans{R_{out} = 2r_{ds} + g_mr_{ds}^2}$
:::remember **M₂ defends itself: the resistance is multiplied by its gain.**
```

### BJT or MOSFET?

| | BJT | MOSFET |
|---|---|---|
| Commanded by | base current | gate voltage |
| Input resistance | some kΩ | nearly infinite |
| $g_m$ at 1 mA | 38 mS, large | a few mS |
| Switch closed | $V_{CE,sat}\approx0.2$ V | a resistor $r_{DS,on} = \dfrac{1}{k(V_{GS} - V_{TH})}$ |
| Carriers | both kinds | one kind, so faster to switch off |

## Negative feedback

The full lesson is the next one, "Negative feedback". In short:

```formula
$$A_f = \frac{A}{1 + A\beta}$$
Series connection multiplies an impedance by $1 + A\beta$, shunt connection divides it.
```

## The reason behind each result

```remember
- **No gate current:** glass.
- **Threshold:** first the holes must go, then electrons come.
- **Square law:** half the gate voltage gives half the charge and half the field.
- **Flat after pinch-off:** the end of the channel is empty, more voltage falls only there.
- **Infinite current gain of a follower:** something divided by zero.
```

## How the exam asks it

### What APSC asks

```remember
- MOSFET: voltage controlled, very high input resistance.
- Enhancement and depletion type.
```

### What GATE asks

```remember
- Conditions of the three regions.
- Current or voltage with gate tied to drain.
- Gain and sign of CS, CG, CD. Cascode.
```

**Typical GATE-style question:** An NMOS has $V_{TH} = 1$ V, $V_{GS} = 3$ V and $V_{DS} = 1$ V. It works in (A) cut-off (B) the triode region (C) saturation (D) breakdown. Answer: (B), because 1 is less than 3 − 1 = 2.
