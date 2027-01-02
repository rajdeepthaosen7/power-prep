## Why we need transistors as switches

The thyristor (lesson 3) is a switch you can turn **on** but not **off**. It is like a door latch: one push and it clicks shut, and after that the handle does nothing. Converters that switch thousands of times a second need a switch that also turns **off** when its control terminal says so.

A transistor is that switch. Think of a **tap** rather than a latch: water flows only while you hold the tap open, and it stops when you let go.

Three transistors are used in power electronics, and this lesson builds each one from its layers:

- the **power BJT** (bipolar junction transistor): controlled by a base **current**;
- the **power MOSFET**: controlled by a gate **voltage**, the fastest switch;
- the **IGBT**: a MOSFET at the input and a bipolar transistor at the output, the workhorse of motor drives.

For each one we ask the same four questions: what is it made of, what happens inside when it turns on, what happens when it turns off, and what follows from that.

## Power BJT

### Layers and terminals of a power BJT

A power BJT is an **n-p-n** sandwich, built **vertically** so that current flows from the top face of the chip to the bottom face. That way the whole area of the chip carries current.

![Cross-section of a power BJT: n+ emitter fingers and base contacts on top, a thin p base, a thick n- collector drift layer, an n+ substrate and the collector at the bottom](fig:pe1-bjt-layers)

Read the picture from top to bottom:

1. **Emitter (E):** many narrow **n⁺** fingers (heavily doped n), with base contacts between them. The fingers are narrow so that the base current reaches every part of the emitter quickly.
2. **Base (B):** a **thin p** layer.
3. **Collector drift layer:** a **thick, lightly doped n⁻** layer. Like the drift layer of the power diode (lesson 2), it is there to hold a high voltage when the transistor is off. The higher the voltage rating, the thicker it is.
4. **n⁺ substrate** and the **collector (C)** metal at the bottom.

### How base current turns it on

Put a positive voltage on the collector, and connect the emitter to the negative side.

- **No base current.** The base-collector junction is reverse biased. It blocks, just as a reverse-biased diode does. Only a tiny leakage flows: the switch is **OFF**.
- **Push a current into the base.** The base-emitter junction becomes forward biased. Electrons from the n⁺ emitter pour into the thin p base. The base is so thin that almost all of them cross it before they can meet a hole, and the electric field at the base-collector junction sweeps them down to the collector. So a **small base current** lets a **large collector current** flow (green arrows in the picture). The ratio is the current gain $\beta = I_C/I_B$.

So the BJT is a **current-controlled** switch. Take away the base current and the electrons stop coming: the switch opens again. (Lesson 3 showed why an SCR does not do this: its two inner transistors feed each other. A plain BJT has no such loop.)

### The three regions, and which one a switch uses

Look at the two junctions, each as a small diode, and draw the collector current against the collector voltage for several base currents.

![BJT output curves: collector current against V_CE for four base currents, with the load line. The ON point is in saturation (small V_CE), the OFF point is in cut-off (V_CE = V_CC), and the active region in the middle is for amplifiers](fig:pe1-bjt-curves)

- **Cut-off**: both junctions reverse biased (no base current). No collector current: the switch is **OFF**. On the graph this is the bottom line, $I_C \approx 0$, and the full supply voltage $V_{CC}$ is across the transistor.
- **Active region**: base-emitter forward, base-collector reverse. Here $I_C = \beta I_B$, set by the base current: the transistor works as an **amplifier**. On the graph these are the flat parts of the curves. Both the voltage and the current are large here, so the loss $v \times i$ would be huge. A switch passes through this region quickly and never stays in it.
- **Saturation**: give so much base current that the load, not the transistor, limits the current. The collector voltage falls so low that the base-collector junction also becomes forward biased: **both junctions forward biased**. The drop $V_{CE(sat)}$ is small (about 1 to 2 V for a power BJT). The switch is **ON**. On the graph it is the steep part near the vertical axis.

The **load line** joins the two ends a switch uses: at the OFF end the current is zero and $V_{CE} = V_{CC}$; at the ON end $V_{CE}$ is almost zero and the current is $V_{CC}/R$. A switch jumps from one end to the other.

```definition
- BJT: current controlled; a steady base current holds it on.
- **Saturation** = both junctions forward biased = switch ON (small $V_{CE(sat)}$).
- **Cut-off** = both junctions reverse biased = switch OFF.
- Active region (base-emitter forward, base-collector reverse) is for amplifiers, not switches.
```

### How much base current?

To keep the BJT saturated while it carries $I_C$, the base current must be at least $I_{BS} = I_C/\beta$. In practice the drive gives more than this, so that the transistor stays saturated even if $\beta$ is lower than expected ($\beta$ falls when the current is high and when the transistor is cold). The ratio of what is given to what is just needed is the **overdrive factor**.

```formula
- **Overdrive factor** ODF $= \dfrac{I_B}{I_{BS}}$ (actual base current ÷ the base current just needed for saturation, $I_{BS} = I_C/\beta$).
- Forced gain $\beta_f = I_C/I_B$ (smaller than $\beta$ when overdriven).
```

```example Worked example 1: base current and overdrive
A power BJT with $\beta = 20$ must carry 40 A in saturation. The drive gives 3 A of base current. Find the overdrive factor and the forced gain.
:::given $\given{\beta = 20}$, $\given{I_C = 40}$ A, $\given{I_B = 3}$ A
:::find ODF and $\beta_f$
:::idea Give more base current than just needed, so that it surely stays down.
:::step Base current just needed.
$I_{BS} = 40/20 = 2$ A
:::step Overdrive factor.
$3/2 = 1.5$
:::step Forced gain.
$40/3 \approx 13.3$
:::answer $\ans{\text{ODF} = 1.5,\ \beta_f \approx 13.3}$
:::more **Why more than needed?** β falls at high current and in the cold. With exactly 2 A it might leave saturation: then many volts remain across it, and 40 A × some volts burn it at once.

**Wrong turns**
- ODF = 2/3.
- Forced gain larger than β: it must be **smaller**: that is the sign of saturation.

**Why not ODF = 10?** The base gets flooded with charge; turning off takes longer (storage time), and the drive loses more heat. 1.5 to 3 is usual.

**Loss of the drive:** about 1.5 V × 3 A = 4.5 W: for a MOSFET nearly nothing: this is why BJTs have nearly died out in power electronics.

**Test for saturation in circuits:** calculate $I_C$ as if saturated and $I_B$; if $I_C < \beta I_B$: saturated ✓.
:::remember **ODF = I_B/(I_C/β).**
```

Notice the size of that base current: **3 A**, flowing all the time the switch is on. A power BJT has a low gain ($\beta$ of only 5 to 20 at full current), so its **drive circuit is itself a small power circuit**. That is its first drawback.

### Why a BJT turns off slowly

In saturation both junctions are forward biased, so carriers are injected from **both** sides into the base and into the n⁻ drift layer. These extra carriers are **stored charge**, like water soaked into a sponge. Overdrive pushes in even more.

When the base current is removed, the collector current does **not** stop at once. The stored charge must first be removed, by recombination or by pulling it out with a **negative base current**. Until then the transistor stays on. This delay is the **storage time**, and it is the main reason a BJT is slow (a few microseconds), and slower still when heavily overdriven.

So the designer gives just enough overdrive, and pulls a short negative current out of the base at turn-off to sweep the charge out faster.

### Second breakdown

A BJT carries current over its whole emitter area. Suppose one small spot gets a little hotter than the rest. In a bipolar device, hotter silicon conducts **more** easily, so that spot draws **more** current, which heats it **more**, which makes it draw still more current. This runaway is like a crowd all pushing towards one open door.

At low voltage the loss in the spot is small and nothing happens. But when the BJT has **high voltage and high current at the same time** (which happens for a moment in every switching, as the operating point crosses the active region), the runaway pulls the current into a tiny **hot spot**. The voltage across the transistor suddenly collapses and the spot melts. This is **second breakdown**. It destroys the device.

This is why a BJT has a limited **safe operating area** (SOA), and why it often needs a snubber to keep $v$ and $i$ from being large together.

### The Darlington pair

The low gain of a power BJT is a problem: 50 A at $\beta = 10$ needs 5 A of base current. The cure is to let a **small** transistor supply the base current of the big one. This is the **Darlington** connection.

![Darlington pair: the emitter of the driver Q1 feeds the base of the output transistor Q2; the two collectors are joined](fig:pe1-darlington)

Work out its gain step by step. A base current $I_{B1}$ goes into $Q_1$.

1. $Q_1$'s collector current is $\beta_1 I_{B1}$, so its emitter current is $(\beta_1 + 1)I_{B1}$.
2. That emitter current is the base current of $Q_2$: $I_{B2} = (\beta_1 + 1)I_{B1}$.
3. $Q_2$'s collector current is $\beta_2 I_{B2} = \beta_2(\beta_1 + 1)I_{B1}$.
4. The total collector current is the sum of the two collectors: $\beta_1 I_{B1} + \beta_2(\beta_1 + 1)I_{B1}$.

```formula
- Darlington gain: $\beta = \beta_1\beta_2 + \beta_1 + \beta_2 \approx \beta_1\beta_2$.
- Price paid: $Q_2$ cannot saturate fully (its collector-base voltage is held by $Q_1$), so $V_{CE(on)} = V_{CE(sat)1} + V_{BE2}$ is **higher** (about 1.5 to 2 V or more); and it turns off more **slowly** (two lots of stored charge).
```

```example Worked example 2: base current of a Darlington
A Darlington pair has $\beta_1 = 20$ (driver) and $\beta_2 = 10$ (output) and must carry 50 A. Find the base current needed, and compare it with the output transistor used alone.
:::given $\given{\beta_1 = 20}$, $\given{\beta_2 = 10}$, $\given{I_C = 50}$ A
:::find $I_B$ of the pair; $I_B$ of $Q_2$ alone
:::idea The first transistor feeds the second, so the gains nearly multiply.
:::step Overall gain.
$20 \times 10 + 20 + 10 = 230$
:::step Base current of the pair.
$50/230 \approx 0.22$ A
:::step $Q_2$ alone needs.
$50/10 = 5$ A
:::answer $\ans{\text{about } 0.22\ \text{A instead of } 5\ \text{A}}$
Quick check without a calculator: the gain is about $\beta_1\beta_2 = 200$, so the base current is about $50/200 = 0.25$ A.
:::more **A small key turns a large key:** 0.22 A moves 50 A.

**Where does the sum come from?** $I_{C1} = \beta_1I_B$; $I_{E1} = (\beta_1 + 1)I_B$ goes into the second base: $I_{C2} = \beta_2(\beta_1 + 1)I_B$. Sum: $\beta_1 + \beta_1\beta_2 + \beta_2$ ✓.

**Wrong turns**
- Adding: 30.
- Forgetting that both collectors carry the load current.

**What does one pay?** The on-drop is larger: the second transistor cannot saturate fully: $V_{BE2} + V_{CE1,sat}$: about 1.5 to 2 V instead of 0.5. And it turns off slowly, because the charge of the second base can only leave through a resistor.

**Today** the same thought lives in the IGBT: a MOSFET drives a BJT: no base current at all.
:::remember **β = β₁β₂ + β₁ + β₂.**
```

```remember
BJT drawbacks, each explained above:
- a large **continuous** base current (low $\beta$), so a power-hungry drive (a Darlington helps, at the cost of a higher drop);
- **slow** turn-off, because stored charge must be removed (storage time);
- **second breakdown**: a hot spot at high voltage and current together destroys it.

That is why the IGBT and the MOSFET have largely replaced the power BJT.
```

## Power MOSFET

A **MOSFET** (metal-oxide-semiconductor field-effect transistor) is controlled by a **voltage**, not a current. Before we see why, look at how a power MOSFET is built.

### How the vertical MOSFET is built

![Cross-section of a vertical power MOSFET: source pads on top, n+ source wells inside p body wells, a gate on thin oxide over the p-body surface, a thick n- drift layer, an n+ substrate and the drain at the bottom. The body diode runs from the p body to the drain](fig:pe1-mosfet-layers)

From bottom to top:

1. **Drain (D)** metal, on an **n⁺ substrate**.
2. A thick, lightly doped **n⁻ drift layer**: it holds the voltage when the switch is off (the same job as in the diode and the BJT).
3. Two **p body** wells at the top surface, and inside each one a small **n⁺ source** well.
4. The **gate (G)**: a conducting plate lying on a very thin layer of **oxide** (silicon dioxide, a kind of glass). It sits over the strip of p body between the n⁺ source and the n⁻ drift.
5. **Source (S)** metal touches both the n⁺ source and the p body.

The gate touches nothing: it is insulated by the oxide. So the gate, the oxide and the silicon below form a small **capacitor**.

### How the channel forms

Start with the gate at zero volts. Going down from the source, the path is n⁺ (source), p (body), n⁻ (drift), n⁺, drain. The p body and the n⁻ drift form a p-n junction. With the drain positive, this junction is **reverse biased** and blocks. The switch is **OFF**.

Now make the gate **positive** with respect to the source.

1. The positive gate pushes the holes of the p body away from the surface just under the oxide, and pulls electrons towards it.
2. When the gate voltage passes the **threshold voltage** $V_{GS(th)}$ (about 2 to 4 V), there are more electrons than holes in a thin layer at the surface. That thin layer now behaves like **n-type** silicon. This layer is the **channel** (green in the picture).
3. The channel joins the n⁺ source to the n⁻ drift. Now there is an all-n path: electrons flow from the source, sideways through the channel, then straight down through the drift layer to the drain. The switch is **ON**.

Take the gate voltage away and the channel disappears at once: the switch is **OFF** again.

So the gate only has to be **charged** to turn the MOSFET on, like filling a small capacitor once. After that, no gate current flows (only a few nanoamperes of leakage through the glass). The MOSFET has a **very high input resistance**, and its drive circuit is small and simple.

### Why the MOSFET is the fastest switch

In a diode, a BJT or a thyristor, both electrons and holes carry the current. Holes are pushed into n material (and electrons into p material) where they are **minority carriers**, and they are stored there. Before such a device can turn off, that stored charge must be removed, and that takes time.

In the MOSFET, the current is electrons flowing through n-type material all the way: channel (made n-type by the gate), drift layer, substrate. Only **majority carriers** carry the current. **Nothing is stored**. To switch, the driver only has to charge or discharge the gate capacitance, which takes tens of nanoseconds. So the MOSFET can switch at **hundreds of kHz**.

That is why it is used in **SMPS** (switched-mode power supplies, 20 kHz to hundreds of kHz) and laptop and phone chargers.

### Which regions a MOSFET switch uses

Draw the drain current against $V_{DS}$ for a few gate voltages.

![MOSFET output curves: drain current against V_DS for V_GS = 5, 6, 7 and 8 V. Near the origin the curves are straight lines (ohmic region, switch ON); further right they are flat (saturation, amplifier); below threshold no current flows (cut-off, switch OFF)](fig:pe1-mosfet-curves)

- **Cut-off**: $V_{GS}$ below the threshold. No channel, no current. This is the **OFF** state.
- **Ohmic region** (also called the **linear** or triode region): small $V_{DS}$. The channel is a uniform strip of n-type silicon, so it behaves like a **resistor**, $R_{DS(on)}$: the current is proportional to the voltage. The curves are straight lines through the origin. This is the **ON** state of a switch.
- **Saturation region** (also called the active region): larger $V_{DS}$. The drain end of the channel becomes very thin ("pinched"), and the current hardly grows with $V_{DS}$ any more. The curves are flat. This is the region an **amplifier** uses.

So a MOSFET switch moves between **cut-off and the ohmic (linear) region**.

```watchout
The word "saturation" means opposite things in the two transistors. A **BJT** switch is ON in *saturation*. A **MOSFET** switch is ON in the *ohmic (linear)* region, and the MOSFET's own *saturation* region is the amplifier region. Many question banks copy the BJT answer for the MOSFET by mistake.
```

Because the ON MOSFET is a resistor, its conduction loss is $I^2R_{DS(on)}$, and for a varying current, $I_{rms}^2R_{DS(on)}$ (the mean of $i^2R$ over the cycle).

```example Worked example 3: MOSFET conduction loss
A MOSFET with $R_{DS(on)} = 0.15\ \Omega$ carries 10 A for half of each period and zero for the other half. Find the average on-state loss.
:::given $\given{R = 0.15\ \Omega}$; $\given{10}$ A for half the period
:::find average loss
:::idea A conducting MOSFET is a resistor.
:::step Mean square current (100 for half the time).
$I_{rms}^2 = 100 \times \tfrac12 = 50$
:::step Loss.
$50 \times 0.15 = 7.5$ W
:::answer $\ans{7.5\ \text{W}}$
Using the average current (5 A) would give $25 \times 0.15 = 3.75$ W: wrong, because loss in a resistor goes with $I_{rms}^2$.
:::more **Quick way:** while on: $10^2\times0.15 = 15$ W; half the time: 7.5 ✓.

**Wrong turns** are named above. And: $I_{rms} = 5$ or 7.07² forgotten.

**With duty D:** $P = DI^2R$. For a ramp from 0 to 10 A during the on-time: $\frac13$ of it: 2.5 W.

**When hot:** $R_{DS(on)}$ grows by about 0.7% per degree: at 100 °C nearly 1.6 times: 12 W. Good designers calculate with the hot value.

**Its bright side:** because the resistance **rises** with temperature, MOSFETs in parallel share by themselves: the hotter one takes less. Diodes and BJTs do the opposite.

**Compare with an IGBT** (1.5 V fixed) at 10 A: 15 W on, 7.5 W average: the same here. At 5 A the MOSFET wins, at 20 A the IGBT.
:::remember **P = I_rms²·R; never with the average.**
```

### The body diode

Look again at the cross-section. The source metal touches the p body as well as the n⁺ source. (This is done on purpose: it stops the hidden n⁺-p-n⁻ transistor inside from ever turning on.) So the p body is connected to the **source**, and the n⁻ drift to the **drain**. A p-n junction from source to drain is built in. This is the **body diode** (purple in the picture). Its anode is the source and its cathode is the drain.

Now follow what it does:

- Drain **positive**: the body diode is reverse biased. The MOSFET blocks, or conducts through its channel if the gate is on. Normal operation.
- Drain **negative**: the body diode is forward biased and **conducts**, whatever the gate says.

So:

- In the **ON** state, current can flow **both ways**: drain to source through the channel, and source to drain through the channel (or the body diode).
- In the **OFF** state, it blocks only **positive** $V_{DS}$. A negative $V_{DS}$ just turns the body diode on.

On a $V_{DS}$-$I$ plane (current on the vertical axis), the ON state is the **whole current axis** (up and down), and the OFF state is the **positive voltage axis** only. This is the same as a transistor with an anti-parallel diode (see *Power electronics and power switches → Switch quadrants*).

### Why a high-voltage MOSFET has a high on-resistance

The current in an ON MOSFET has to pass down through the n⁻ drift layer, which is only lightly doped. Lightly doped silicon has few free electrons, so it is a poor conductor. For a **higher voltage rating**, the drift layer must be **thicker** and even **more lightly doped**. Both raise its resistance. And there is no stored charge to flood it (no conductivity modulation, which is what saves the diode, the BJT and the IGBT).

The result is a steep rise: $R_{DS(on)}$ grows roughly as the **2.5th power** of the voltage rating (books give 2.4 to 2.7). Doubling the voltage rating multiplies $R_{DS(on)}$ by about $2^{2.5} \approx 5.7$.

```example Worked example 4: why high-voltage MOSFETs lose more
A 100 V MOSFET has $R_{DS(on)} = 0.02\ \Omega$. Estimate $R_{DS(on)}$ of a MOSFET of the same chip area rated 400 V, taking $R_{DS(on)} \propto V^{2.5}$, and compare the losses at 10 A.
:::given $\given{0.02\ \Omega}$ at $\given{100}$ V; rating $\given{400}$ V; $\given{10}$ A
:::find $R_{DS(on)}$ at 400 V; both losses
:::idea For a higher voltage the layer must be thicker and purer. The resistance grows much faster than the voltage.
:::step Ratio of ratings.
$400/100 = 4$
:::step $4^{2.5} = 4^2 \times \sqrt4$.
$16 \times 2 = 32$
:::step New resistance.
$0.02 \times 32 = 0.64\ \Omega$
:::step Losses at 10 A ($I^2R$).
$100 \times 0.02 = 2$ W; $\ 100 \times 0.64 = 64$ W
:::answer $\ans{0.64\ \Omega;\ 2\ \text{W against } 64\ \text{W}}$
So at high voltage the MOSFET's on-state loss is large, and its power handling is low. This is where the IGBT wins.
:::more **Why such a high power?** Twice the voltage needs a layer twice as **thick**, and it must be more weakly doped to stand the field: so it also conducts worse. Both together: $2^{2.5} = 5.7$.

**Wrong turns**
- $4\times0.02$: only in proportion.
- $4^{2.5}$ by calculator as $4\times2.5$.

**Powers of 4:** $4^{2.5} = 2^5 = 32$ ✓ quick.

**At 800 V:** once more × 5.7: 3.6 Ω: 360 W at 10 A: useless. An IGBT needs about 2 V: 20 W.

**So the border** between MOSFET and IGBT lies at about 300 to 600 V. In silicon carbide the layer can be ten times thinner: the border moves up to 1700 V: that is why electric cars like SiC.

**Super-junction MOSFETs** break this law with stripes of p and n: nearly in proportion to V.
:::remember **R ∝ V^2.5. High voltage → IGBT.**
```

### MOSFETs in parallel share current

$R_{DS(on)}$ **rises** with temperature. So if one MOSFET in a parallel group gets hotter, its resistance rises and it takes **less** current, and it cools down. The group balances itself. For the same reason a hot spot inside one MOSFET does not grab more current, so the MOSFET has **no second breakdown**. This is the opposite of the BJT.

```definition
Summary of the power MOSFET (every line is explained above):
- **Voltage controlled**: a gate-source voltage above the threshold $V_{GS(th)}$ forms the channel; the gate is insulated by oxide and draws almost no current (very high input resistance). Simple, low-power drive.
- **Majority-carrier** device: no stored charge, so it is the **fastest** power switch (tens of nanoseconds, hundreds of kHz). Used in **SMPS** and chargers.
- As a switch it moves between **cut-off** (OFF) and the **ohmic (linear)** region (ON).
- ON state = a **resistor** $R_{DS(on)}$: conduction loss $= I_{rms}^2R_{DS(on)}$.
- Built-in **body diode** from source to drain: it cannot block reverse voltage.
- **Limitation**: $R_{DS(on)}$ rises steeply with the voltage rating, so high-voltage MOSFETs have a **high on-state drop** and lower power handling.
- $R_{DS(on)}$ rises with temperature: **no second breakdown**, and parallel MOSFETs share current.
```

## IGBT

The MOSFET is easy to drive and fast, but at high voltage its drift layer makes the on-state drop large. The BJT has a low drop at high voltage (its stored charge floods the drift layer), but it needs a large base current. The **insulated gate bipolar transistor** (IGBT) takes the good half of each.

### How the IGBT is built: a MOSFET with an extra p+ layer

![Cross-section of an IGBT: the same top as a power MOSFET (emitter pads, n+ wells in p body wells, a gate on oxide), an n- drift layer, a thin n+ buffer and an extra p+ collector layer at the bottom. Electrons go down through the channel and the p+ layer injects holes up into the drift layer](fig:pe1-igbt-layers)

Compare this picture with the MOSFET's. The top is **exactly the same**: gate on oxide, p body, n⁺ wells. The terminal on top is now called the **emitter (E)**. The only change is at the bottom: the n⁺ substrate is replaced by a **p⁺ layer**, and the bottom terminal is called the **collector (C)**. (A thin n⁺ "buffer" layer usually sits just above it.)

That one extra layer makes a new p-n junction at the bottom: p⁺ collector to n⁻ drift.

### Conductivity modulation: why the drop stays low

Follow the turn-on step by step.

1. The gate is made positive (about 15 V). A channel forms, exactly as in a MOSFET.
2. Electrons flow from the emitter, through the channel, down into the n⁻ drift layer (green arrows).
3. They reach the bottom p⁺/n⁻ junction and forward bias it. A forward-biased p-n junction **injects holes**: the p⁺ layer pours holes up into the n⁻ drift layer (red arrows).
4. Now the drift layer holds far more electrons and holes than its own light doping gave it. Its resistance falls sharply. This is **conductivity modulation**, the same effect that keeps the power diode's drop low.

So the IGBT is a MOSFET (input) driving a p-n-p bipolar transistor (output: p⁺ collector, n⁻ drift, p body). The gate is insulated, so it is **voltage controlled** with a **high input impedance**, like a MOSFET. The output is bipolar, so the **on-state drop is low even at high voltage**, like a BJT.

The on-state curve shows both parts. Nothing flows until the p⁺/n⁻ junction is forward biased (about **0.7 V**, like a diode's knee); after that the current rises steeply. This is why its on-state model is a threshold plus a slope resistance, $v = V_0 + r\,i$, just like a diode (see *Power diode and reverse recovery → Conduction loss: the straight-line model*).

![Left: on-state curves at high current. The IGBT has a 0.7 V knee then rises steeply; a high-voltage MOSFET is a straight line with a shallow slope 1/R_DS(on). Right: turn-off current. The MOSFET current falls to zero at once; the IGBT current falls quickly to part of its value and then dies away slowly as a tail current](fig:pe1-igbt-curves)

### The tail current: why the IGBT is slower than a MOSFET

Now turn it off. Remove the gate voltage.

1. The channel disappears at once, so the **electron** current through it stops at once. The current falls quickly to part of its value.
2. But the drift layer is still full of **holes** stored there during conduction. There is no channel to pull them out and no terminal can sweep them away quickly. They can only die away by **recombination**.
3. While they die away, a small current keeps flowing: the **tail current** (right half of the picture).

During the tail, the voltage across the IGBT is already high. So $v \times i$ is not zero: the tail adds a **turn-off loss** at every switching. That limits the IGBT to about **20 to 50 kHz**, where the MOSFET goes to hundreds of kHz.

### Latch-up
<!-- gate: skip -->

Count the layers from the bottom up: **p⁺** (collector), **n⁻** (drift), **p** (body), **n⁺** (emitter well). That is p-n-p-n: a hidden **thyristor**! Lesson 3 showed what a p-n-p-n stack can do: if its two inner transistors start feeding each other, it latches on.

In normal working, the holes from the p⁺ layer flow through the p body to the emitter metal, passing just under the n⁺ well. The p body has some resistance. If the current is very large, the drop across that resistance can forward bias the n⁺/p junction (about 0.7 V). Then the hidden n-p-n transistor turns on, it feeds the p-n-p, and the thyristor **latches**. Now the gate has lost control, just as an SCR's gate cannot turn it off. Unless the main circuit removes the current, the IGBT is destroyed. This is **latch-up**.

Makers prevent it by keeping the p-body resistance very low (the emitter metal shorts the p body to the n⁺ well) and by fixing a maximum current. Modern IGBTs do not latch up within their ratings.

### No second breakdown, and an anti-parallel diode

- The IGBT's current is set by the MOS channels of thousands of small cells spread over the whole chip, not by a base current that a hot spot can grab. Books state that it is **free from the second breakdown** of the BJT. Its safe operating area is wide.
- Unlike the MOSFET, the IGBT has **no body diode**: the p⁺ layer at the bottom stops current from flowing emitter to collector. And it blocks only a small reverse voltage (the n⁺ buffer weakens the bottom junction). So an IGBT conducts only from **collector to emitter**. Where reverse current is needed (inverters, choppers), an **anti-parallel diode** is placed across it, usually in the same module. Current flowing from emitter to collector then goes through the **diode**, so the diode's $V_0$ and $r$ decide the loss.

```example Worked example 5: which device in a module carries the current?
A steady 100 A flows into the **emitter** terminal of an IGBT module and out of its collector terminal. The IGBT's on-state line starts at 1 V with slope resistance 0.02 Ω; the anti-parallel diode's starts at 0.7 V with slope resistance 0.01 Ω. Find the conduction loss.
:::given $\given{100}$ A from emitter to collector; diode $\given{V_0 = 0.7}$ V, $\given{r = 0.01\ \Omega}$
:::find conduction loss
:::idea Which way does the current run? Backward it can only take the diode.
:::step Direction: an IGBT cannot conduct from emitter to collector; the anti-parallel diode can.
only the diode conducts
:::step Threshold part, $V_0I$.
$0.7 \times 100 = 70$ W
:::step Resistance part, $I^2r$.
$100^2 \times 0.01 = 100$ W
:::step Total.
$70 + 100 = 170$ W
:::answer $\ans{170\ \text{W}}$
Using the IGBT's line would give $1 \times 100 + 100^2 \times 0.02 = 300$ W: the wrong device.
:::more **One-way street:** the IGBT is one-way. Traffic in the other direction takes the diode road.

**Wrong turns**
- 300 W, as said.
- Splitting the current between both.

**With a MOSFET it would be different:** its channel conducts in both directions. If its gate is on, the reverse current flows through the channel with less loss than through its diode: "synchronous rectification": in every good low-voltage supply.

**When does an inverter current flow through the diodes?** When voltage and current have opposite signs: with power factor 0.8 about a fifth of the time, more when the motor brakes. In full regeneration the diodes carry most: so check their heating too.

**Drop:** $0.7 + 1.0 = 1.7$ V × 100 A = 170 ✓.
:::remember **Look at the direction first.**
```

```definition
Summary of the IGBT (every line is explained above):
- Structure: a power MOSFET with an extra **p⁺ layer** at the collector side.
- **MOS gate** (voltage controlled, high input impedance) + **bipolar output** (low on-state drop by conductivity modulation): the easy drive of the MOSFET with the low conduction loss of the BJT.
- On state: a 0.7 V knee plus a slope resistance, $P = V_0I + I^2r$.
- **Tail current** at turn-off (stored holes): slower than a MOSFET; used up to about 20 to 50 kHz.
- **Latch-up** of the hidden p-n-p-n thyristor is prevented by design.
- No second breakdown problem. Conducts collector to emitter only; reverse current goes through an anti-parallel diode.
- Preferred for medium to high voltage (600 V to a few kV) at moderate frequency: motor drives, UPS, inverters. The MOSFET wins at low voltage and high frequency.
```

## Switching loss

During turn-on and turn-off, the voltage and current overlap for a short time; both are large at once. The energy lost in each transition is the area under $v \times i$ against time.

![Turn-on of a switch with an inductive load: first the current rises while the voltage stays at V, then the voltage falls while the current stays at I. The power v times i is a triangle whose area is the energy lost](fig:pe1-switching-loss)

**Why the two formulas.** Take a turn-on of duration $t_s$ from voltage $V$ to current $I$.

- If the current rises from 0 to $I$ while the voltage stays at $V$, and then the voltage falls from $V$ to 0 while the current stays at $I$, each half is a triangle of $v\,i$: energy $\tfrac12VI$ times its own duration. This is what an **inductive load with a freewheeling diode** does (the diode holds the voltage until the switch has taken all the current). The picture shows this case.
- If the voltage falls and the current rises together in straight lines over $t_s$ (a **resistive load**), $v\,i = VI\,\tfrac{t}{t_s}(1 - \tfrac{t}{t_s})$, a parabola. Its area is $VIt_s/6$.

```formula
- Energy $E = \displaystyle\int v\,i\,dt$; for straight-line changes, use average $v$ × average $i$ × time **within each interval where one of them stays constant**.
- Resistive load, both changing together over $t_s$: $E = \dfrac{VIt_s}{6}$.
- One fixed while the other changes over $t_s$: $E = \dfrac{VIt_s}{2}$.
- Switching loss power $= (E_{on} + E_{off}) \times f_{sw}$: it grows with frequency.
```

The last line is why the slow devices (BJT, GTO, SCR) cannot work at high frequency: each switching wastes energy, and more switchings per second waste more power.

```example Worked example 6: energy in a turn-on transition
During turn-on of a switch, first the current rises linearly from 0 to 150 A in 1 μs while the voltage stays at 600 V (the extra 50 A above the 100 A load is the diode's reverse recovery). Then in the next 1 μs the voltage falls linearly from 600 V to 0 while the current is 100 A. Find the energy lost.
:::given interval 1: $\given{600}$ V, $i: 0 \to 150$ A, $\given{1\ \mu\text{s}}$; interval 2: $v: 600 \to 0$, $\given{100}$ A, $\given{1\ \mu\text{s}}$
:::find total energy
:::idea Current and voltage overlap for a moment. Each part is a triangle.
:::step Interval 1: constant $v$, average current 75 A.
$600 \times 75 \times 10^{-6} = 0.045$ J
:::step Interval 2: average voltage 300 V, constant current.
$300 \times 100 \times 10^{-6} = 0.030$ J
:::step Total.
$0.045 + 0.030 = 0.075$ J
:::answer $\ans{75\ \text{mJ}}$
:::more **Two triangles of power:** first rising to $600\times150 = 90$ kW, then from 60 kW down to 0. Area: $\frac12\times90 + \frac12\times60 = 75$ mJ ✓. For a microsecond the small chip stands 90 kilowatts!

**Wrong turns**
- Using 100 A in the first part: recovery forgotten: 30 mJ instead of 45.
- $\frac16$: this is for a purely resistive load, where both change at the same time.

**From energy to power:** at 10 kHz: $0.075\times10^4 = 750$ W: more than the conduction loss! At 2 kHz: 150 W.

**So the levers are:** lower frequency, faster switching (but more disturbance), a diode without recovery (SiC): the first part would be 30 mJ: 20% less in total.

**µs × kW = mJ:** a handy unit trick.
:::remember **E = V × average I × t.**
```

### Voltage overshoot at turn-off
<!-- exam: gate -->

A switch feeding an **inductive** load cannot simply stop the current: the inductor would force a huge voltage ($L\,di/dt$) across the switch. So the inductor is given another path, a **freewheeling** branch across the load (a diode, often with a resistor $R_f$ in series).

At turn-off, the load current $I$ moves into the freewheeling branch. The switch now sees the supply voltage **plus** the drop across that branch:

$$v_{ds} = V_{DC} + IR_f + V_D$$

The current in the branch then dies away with time constant $L/R_f$, and $v_{ds}$ settles back to $V_{DC}$.

- A **larger** $R_f$ gives a **taller** overshoot ($IR_f$ is larger) that dies **faster** ($L/R_f$ is shorter).
- With $R_f = 0$ (a plain freewheeling diode) the overshoot is only the diode drop.

```example Worked example 7: ranking freewheeling resistors
A MOSFET drives an inductor that freewheels through a resistor $R_f$ and a diode. Three tests give $v_{ds}$ peaks at turn-off of $V_{DC} + 60$ V with $R_1$, $V_{DC} + 40$ V with $R_3$ and $V_{DC} + 15$ V with $R_2$, at the same load current. Rank the resistors.
:::given overshoot peaks 60, 40, 15 V above $V_{DC}$
:::find order of $R_1, R_2, R_3$
:::idea The current of the coil must go on through R_f, and I·R_f comes on top.
:::step The overshoot is $IR_f$, and $I$ is the same in each test.
overshoot $\propto R_f$
:::step Order the peaks.
$60 > 40 > 15$
:::answer $\ans{R_1 > R_3 > R_2}$
The tallest peak also decays fastest, a second check.
:::more **The coil pushes on:** its current cannot stop. It flows through $R_f$ and the diode. So the drain stands at $V_{DC} + IR_f$.

**Wrong turns**
- Middle place wrong: read the numbers of the tests: $R_2$ has the **lowest** peak.
- Thinking a larger resistor protects better: for the switch it is worse.

**The trade:** time constant $L/R_f$: large R: quick end of the current, high peak. No resistor (only the diode): lowest peak (0.7 V), but the current dies slowly.

**Where does it matter?** Relays and injection valves should close quickly: one accepts a peak: resistor or Zener. For a motor chopper the current should **not** die: only a diode.

**Rating:** 100 V supply, 2 A, 30 Ω: 160 V: the MOSFET must stand this.
:::remember **Large R_f: high peak, quick decay.**
```

## BJT, MOSFET and IGBT side by side

Every entry below follows from the inside story told above. The thyristor family (GTO, TRIAC and others) is compared with these in the next lesson, *The thyristor family: GTO, TRIAC, DIAC and others → All the devices side by side*.

| | Power BJT | Power MOSFET | IGBT | Why |
|---|---|---|---|---|
| Control | base **current** | gate **voltage** | gate **voltage** | BJT needs carriers pushed into its base; MOSFET and IGBT gates sit on insulating oxide |
| Drive power | large (continuous $I_B$) | tiny | tiny | an oxide gate is a capacitor, charged once |
| Carriers | minority (bipolar) | **majority only** | minority (bipolar output) | MOSFET current stays in n material all the way |
| Speed | slow (μs, storage time) | **fastest** (tens of ns, 100s of kHz) | medium (tail current, 20 to 50 kHz) | stored charge must be removed; the MOSFET has none |
| On-state drop at high voltage | low | **high** ($R_{DS(on)} \propto V^{2.5}$) | low | conductivity modulation in BJT and IGBT; none in the MOSFET |
| Second breakdown | **yes** | no | no | in a BJT a hot spot grabs current; MOSFET resistance rises with heat |
| Reverse current | no | yes (body diode) | no (needs an anti-parallel diode) | the MOSFET's p body is tied to the source |
| Typical use | old designs | SMPS, chargers (low voltage, high frequency) | motor drives, UPS, inverters | |

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks which device does what, in one line. If you can tell the inside story above, each answer follows by itself.

- BJT: current controlled. ON = **saturation** = **both junctions forward biased**. Suffers second breakdown.
- MOSFET: **voltage controlled** (insulated gate), majority carrier, fastest; used in SMPS at 20 to 100 kHz. As a switch: cut-off and ohmic (linear) region. ON state = a resistor.
- IGBT: MOSFET input + BJT output; high input impedance; low on-state loss; no second breakdown.

**Typical APSC-style question:** The main switching device of an SMPS working at 20 to 100 kHz is the (A) thyristor (B) TRIAC (C) UJT (D) MOSFET. Answer: (D), the only one fast enough, because it stores no charge.

### What GATE asks
<!-- exam: gate -->

GATE asks for losses, regions on a graph, and waveforms.

- ODF $= I_B/I_{BS}$; MOSFET conduction loss $I_{rms}^2R_{DS(on)}$.
- MOSFET with body diode on the $V_{DS}$-$I$ plane: ON = current both ways, OFF = positive $V_{DS}$ only.
- IGBT module: first find which device carries the current, then $V_0I + I^2r$ for that device.
- Switching energy = area of $v \times i$; switching loss $= E \times f$.
- Turn-off overshoot with a freewheeling resistor: peak $= V_{DC} + IR_f$; larger $R_f$, taller and shorter.

**Typical GATE-style question:** The IGBT combines (A) the input of a BJT with the output of a MOSFET (B) the high input impedance of a MOSFET with the low on-state loss of a BJT (C) two SCRs back to back (D) a diode and a capacitor. Answer: (B).
