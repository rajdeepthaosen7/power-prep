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

Let $V(x)$ be the voltage in the channel at the place $x$: 0 at the source, $V_{DS}$ at the drain. The charge for each metre that the gate holds at $x$ depends on what is above the threshold **there**:

$$q(x) = C_{ox}W\,[V_{GS} - V_{TH} - V(x)]$$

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
:::more **A self-adjusting tap:** water pressure opens it just enough for the flow that comes.

**Wrong turns**
- k = 100 µ · 10 without ½: x = 0.07: 0.57 V.
- 0.1 V alone: threshold forgotten.
- Units: mA and µA mixed.

**Check:** ½ · 1000 µ · 0.01 = 5 µA ✓.

**Small-signal resistance:** 1/g_m; g_m = 2I/x = 100 µS: 10 kΩ ✓: "diode-connected": acts as a resistor of 10 kΩ on a tiny area.

**20 µA (four times):** x = 0.2: 0.7 V: square law ✓.

**MOS mirror:** the second transistor with the same gate voltage copies 5 µA; with W/L = 20 gives 10.

**Smallest voltage for saturation:** 0.1 V: chips for 1 V supplies live from this.

**BJT cousin:** base tied to collector: 0.7 V and V_T/I.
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
:::more **A thicker straw, a thirstier child:** both adjust.

**Wrong turns**
- 1 mA: 4 mA/4.
- 2.84: the other root: gate at −1.4 V: below threshold: impossible ✓ always test roots.
- K with ½ and later without.

**By the quadratic:** I = 4(2 − I)²: 4I² − 17I + 16 = 0: I = (17 − 5.74)/8 = 1.41 ✓.

**Gate then:** 10 − 5.6 = 4.4 V.

**Try options first:** quicker than the formula ✓ exam skill.

**Load line view:** parabola and straight line meet: the flatter the line, the smaller the current, but the voltage falls only from 6 to 4.4.

**R_D → very large:** current → 8/R: gate → V_TH.

**Also possible:** x = V_G − V_TH as unknown: 0.25x² · 4 = 8 − x: x² + x − 8 = 0: x = 2.37: I = 1.41 ✓ numbers nicer.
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
:::more **A tree with roots at the top:** everything counts from the source downward.

**Wrong turns**
- R < 1 kΩ: saturation.
- V_SD < 4.
- −1 − 4 = −5.

**Picture:** drain voltage V_D = 1 mA · R. Linear if V_D > |V_T| above the gate: V_D > 0 + 1 ✓ quickest: "drain within one threshold of the gate".

**General rule for both types:** NMOS linear when V_D < V_G − V_T; PMOS linear when V_D > V_G + |V_T| ✓.

**But is 1 mA fixed?** The question says so; in reality beyond the border the current sinks a little.

**Use:** PMOS as the upper switch of CMOS logic: when on, it sits deep in the linear region: output almost 4 V ✓.

**Compare with BJT words:** MOSFET "linear" = BJT "saturation" (closed switch); MOSFET "saturation" = BJT "active" (current source): the most confusing pair of the subject ✓.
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
:::more **Money moved from the left pocket to the right:** you are no richer.

**Wrong turns**
- CV of the gate.
- −Q: only silicon looked at.
- "Depends on the doping."

**Gauss:** no field leaves the box: charge inside zero ✓.

**Inside:** +Q on the gate; −Q in the silicon: first holes are pushed away (fixed acceptor ions, depletion), then electrons gather (inversion) ✓: the sum is always −Q.

**If the box contained only the silicon:** minus the gate's charge.

**Number:** oxide 5 nm: C = 0.69 µF/cm²; 3 V: about 2 µC/cm².

**Why do MOSFETs need no gate current?** The oxide is an insulator: only charge at the moment of switching: C dv/dt ✓: heat of processors: C V² f.

**Static danger:** a finger's spark breaks the 5 nm: hence wrist straps.
:::remember **It is a capacitor. A capacitor as a whole is neutral.**
```

## MOSFET amplifiers

As with the BJT, look only at the wiggles. The slope of the square law:

$$g_m = \frac{dI_D}{dV_{GS}} = k(V_{GS} - V_{TH})$$
$$g_m = \sqrt{2kI_D} = \frac{2I_D}{V_{GS} - V_{TH}}$$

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
:::more **Read the ladder:** each volt one step of one mA.

**Wrong turns**
- g_m = 4/4 from the origin: here equal by chance.
- Gain +10.
- 1 mS · 10 = 10 V.

**Strange transistor:** normally the steps grow (square law: 1, 4, 9); equal steps mean short channel (velocity saturation) ✓.

**With square law instead:** g_m = 2√(K I): depends on the point.

**Supply needed:** I = 2 mA: 20 V over R_D.

**r_ds:** curves flat: endless; else 10 k ∥ r_ds.

**Largest output swing:** ends at V_DD and at V_GS − V_T.

**General method:** two neighbouring curves at the **same** V_DS: ΔI/ΔV_GS ✓; along one curve ΔV_DS/ΔI = r_ds.

**μ = g_m r_ds:** the greatest gain one transistor can give.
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
:::more **A calm worker:** does less than the BJT, but asks for nothing at the entrance.

**Wrong turns**
- 520 · 4.7 = 2444: µA and kΩ: gives mV/V: ÷ 1000 ✓.
- + sign.
- R_S or r_ds invented.

**In dB:** 7.7.

**BJT with the same current:** if I_D = 0.1 mA: g_m = 4 mS: gain 19: eight times more ✓.

**Why then MOSFETs?** Input resistance endless, small, cheap in millions.

**With r_ds = 50 kΩ:** 4.3 kΩ: −2.23.

**With an unbypassed R_S = 1 kΩ:** −2.44/(1 + 0.52) = −1.61 ✓ formula g_m R_D/(1 + g_m R_S).

**More gain:** a transistor as load (current mirror) instead of R_D: 20 to 50.

**Sensor amplifier:** 10 MΩ microphone: BJT would short it; MOSFET takes it as it is.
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
:::more **Two guards at one gate:** the upper one corrects at once what the lower one lets through.

**Wrong turns**
- 2r_ds: g_m forgotten.
- r_ds/2.
- g_m r_ds² only: good approximation ✓: look at the options.

**Number:** g_m = 1 mS, r = 100 kΩ: 0.2 MΩ + 10 MΩ: the first part is 2% ✓.

**General pattern:** resistance looking into a drain with R in the source: r + R + g_m r R ✓: put R = r: the answer. One formula for Widlar, cascode, source degeneration.

**Units:** S · Ω² = Ω ✓: throws out wrong options.

**What is it good for?** Gain of one stage: g_m · R_out = (g_m r)²: 10,000 instead of 100.

**Second gain:** the lower drain hardly moves: no Miller effect: fast: radio amplifiers ✓.

**Price:** some tenths of a volt more supply.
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
<!-- gate: skip -->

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
