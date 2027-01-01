## One family, one idea

Lesson 3 built the SCR from four layers, p-n-p-n, and showed its secret: the stack is really **two transistors that feed each other**. Once the loop gets going ($\alpha_1 + \alpha_2 \to 1$), it holds itself on, like a door latch. That latch is what makes thyristors strong: they carry thousands of amperes with a drop of only 1 to 2 V. It is also their weakness: the gate cannot open the latch again.

Every member of the **thyristor family** is the same p-n-p-n latch with **one thing changed**. Keep asking "what did they change, and why?" and the whole family becomes easy:

| Device | What is changed from the SCR | What it gains |
|---|---|---|
| **GTO** | narrow cathode fingers, gate beside every one | the gate can also turn it **off** |
| **TRIAC** | two SCRs built side by side in one chip, one gate | conducts **both ways** (ac switch) |
| **DIAC** | no gate at all, symmetric layers | a trigger that fires at a fixed voltage, either way |
| **LASCR** | a window so that light reaches the gate region | fired by **light** through a fibre (isolation) |
| **RCT** | a diode built in anti-parallel on the same chip | conducts reverse current itself |
| **MCT** | two small MOSFETs built into the gate region | turned on and off by gate **voltage** |

The UJT and the SIT are not p-n-p-n devices, but they are met in the same exam questions, so they come at the end of this lesson.

## GTO: a thyristor the gate can turn off

### How the GTO is built

![Cross-section of a GTO: many narrow n+ cathode fingers on top with gate metal beside each one, a p base, a thick n- base, a p+ anode layer with small n+ anode shorts, and the anode at the bottom. Red arrows show holes being pulled sideways out of the p base to the gate during turn-off](fig:pe1-gto-layers)

A **gate turn-off thyristor** (GTO) has the same four layers as an SCR: p⁺ anode, thick n⁻ base, p base, n⁺ cathode. Two things are different.

1. **The cathode is cut into many narrow fingers** (n⁺ islands), and the gate metal runs right beside every finger. In an SCR the gate touches the p layer at one edge only, so most of the cathode is far from it. In a GTO, no part of the cathode is more than a fraction of a millimetre from the gate.
2. **Small n⁺ islands are set into the p⁺ anode** ("anode shorts"). They give the stored electrons in the n⁻ base a quick way out to the anode metal at turn-off, so the GTO switches off faster.

Turn-on is exactly as in the SCR: a positive gate current starts the two-transistor loop, and the device latches. A GTO's latching current is higher than an SCR's, so the driver usually keeps a small positive gate current flowing all the time it is on.

### How a negative gate current turns it off

Use the two-transistor picture of lesson 3: $Q_1$ (p-n-p) and $Q_2$ (n-p-n). The p base is **both** the collector of $Q_1$ and the base of $Q_2$. While the GTO conducts, $Q_1$ pours holes into the p base, and those holes are the base current that keeps $Q_2$ on.

Now drive the gate **negative**, so that current flows **out** of the gate.

1. The gate pulls holes out of the p base, sideways, to the gate metal (red arrows in the picture). Because the cathode fingers are narrow, every part of the p base is close to the gate, so it can reach them all.
2. Holes taken out through the gate are holes that no longer feed $Q_2$'s base. $Q_2$'s base current falls.
3. When $Q_2$'s base current falls below what $Q_2$ needs to stay on, $Q_2$ starts to turn off, so it feeds $Q_1$ less, so $Q_1$ feeds $Q_2$ less: the loop **runs backwards**. Now $\alpha_1 + \alpha_2$ falls below 1 and the device turns off.

The SCR's gate cannot do this. Its gate touches the p layer only at one edge; a negative gate current would pull holes only from the part near that edge, while the rest of the cathode (far away) stays latched.

### Why the turn-off gain is small

The **turn-off gain** is the anode current that can be switched off divided by the negative gate current needed:

$$\beta_{off} = \frac{I_A}{I_{G(off)}}$$

How large must $I_{G(off)}$ be? Count the currents of $Q_2$, the n-p-n part.

- $Q_2$'s emitter is the cathode. With current $I_G$ drawn out of the gate, the cathode current is $I_K = I_A - I_G$.
- To stay on, $Q_2$ needs a base current of at least $(1 - \alpha_2)I_K$ (its emitter current minus its collector current).
- The base current it actually gets is what $Q_1$ supplies, $\alpha_1 I_A$, **minus** what the gate pulls out, $I_G$.

Turn-off happens when what it gets is less than what it needs:

$$\alpha_1 I_A - I_G < (1 - \alpha_2)(I_A - I_G)$$

Open the bracket and collect the $I_G$ terms on one side:

$$\alpha_1 I_A - (1 - \alpha_2)I_A < I_G - (1 - \alpha_2)I_G = \alpha_2 I_G$$

$$I_G > \frac{(\alpha_1 + \alpha_2 - 1)}{\alpha_2}\,I_A$$

```formula
$$\beta_{off} = \frac{I_A}{I_{G(off)}} = \frac{\alpha_2}{\alpha_1 + \alpha_2 - 1}$$
- When the GTO conducts, $\alpha_1 + \alpha_2$ is **above** 1 (that is why it latched). The further above 1, the stronger the latch and the larger the gate current needed.
- Makers keep $\alpha_1$ small (the anode shorts help) and $\alpha_2$ close to 1, so that $\alpha_1 + \alpha_2$ is only a little above 1. Even so, real GTOs have $\beta_{off}$ of only about **3 to 5**.
- So the gate must pull out about **a fifth to a third** of the anode current: a 1000 A GTO needs a negative gate pulse of a few hundred amperes for a few microseconds.
```

```example Worked example 1: turn-off gain from the two transistors
In a conducting GTO, $\alpha_1 = 0.35$ and $\alpha_2 = 0.9$. Find the turn-off gain and the negative gate current needed to turn off 900 A.
:::given $\given{\alpha_1 = 0.35}$, $\given{\alpha_2 = 0.9}$, $\given{I_A = 900}$ A
:::find $\beta_{off}$ and $I_{G(off)}$
:::idea In a GTO the two transistors only just hold each other. So pulling at the gate can part them.
:::step Loop gain above 1.
$\alpha_1 + \alpha_2 - 1 = 0.35 + 0.9 - 1 = 0.25$
:::step Turn-off gain.
$\beta_{off} = 0.9/0.25 = 3.6$
:::step Gate current.
$I_{G(off)} = 900/3.6 = 250$ A
:::answer $\ans{\beta_{off} = 3.6;\ I_{G(off)} = 250\ \text{A}}$
A quarter of the anode current must be pulled out of the gate: that is what "small turn-off gain" means.
:::more **Two men who hold each other up:** in an ordinary SCR they hold so tightly that nobody can part them. In a GTO they hold only just: $\alpha_1 + \alpha_2 = 1.25$, a little above 1. Pull away a quarter, and both fall.

**Wrong turns**
- Minus 1 forgotten: $\dfrac{0.9}{1.25}$.
- $\alpha_1$ on top.

**What makes the gain large?** $\alpha_1 + \alpha_2$ near to 1 and $\alpha_2$ near to 1. But then the on-drop is higher, since the device is less flooded: again a trade.

**250 A out of the gate** in some µs: the driver of a GTO is a small power supply of its own. The IGCT goes further: it takes the **whole** anode current out through the gate at once (gain 1), and is therefore fast and even.
:::remember **β_off = α₂/(α₁ + α₂ − 1).**
```

```example Worked example 2: gate current from the turn-off gain
A GTO carries 800 A and has a turn-off gain of 4. Find the negative gate current needed to turn it off.
:::given $\given{I_A = 800}$ A, $\given{\beta_{off} = 4}$
:::find $I_{G(off)}$
:::idea To switch off, a part of the whole anode current must be pulled out.
:::step $I_{G(off)} = I_A/\beta_{off}$.
$800/4 = 200$ A
:::answer $\ans{200\ \text{A (negative)}}$
:::more **Compare the devices for turning off 800 A**

| device | what the gate must do |
|---|---|
| SCR | cannot: the circuit has to |
| GTO | pull out 200 A for a short time |
| IGCT | pull out 800 A for 1 µs |
| IGBT | −10 V, nearly no current |

**Wrong turns**
- 3200 A.
- Taking it for a steady current: it is a pulse; its charge counts.

**Turn-on gain** is quite different: some hundreds: one ampere or two are enough.

**After turn-off** a small "tail" current flows for some µs: at high voltage: this makes most of the loss, and limits GTOs to some hundred hertz.

**Snubber:** a GTO always needs one: the voltage must not rise faster than some 100 V/µs.
:::remember **I_G = I_A/β_off.**
```

### Turn-off waveform and the snubber
<!-- gate: skip -->

![GTO turn-off: anode current, anode voltage and gate current against time. After the negative gate current starts, the anode current stays up for the storage time t_s, then falls fast in t_f, then a small tail dies away in t_t. The anode voltage rises with a spike as the current falls](fig:pe1-gto-turnoff)

Read the picture from left to right.

1. **Storage time** $t_s$: the negative gate current builds up and sweeps stored charge out of the p base. The anode current has not yet changed.
2. **Fall time** $t_f$: the loop runs backwards and the anode current falls fast. The current squeezes towards the middle of each cathode finger (the part farthest from the gate) before it stops.
3. **Tail time** $t_t$: holes stored deep in the thick n⁻ base have no terminal to pull them out quickly. A small tail current flows while they recombine (just like the IGBT's tail).

During the fall and the tail, the anode voltage is rising. If it rose too fast, the current squeezed into the middle of the fingers would make hot spots, and the GTO could fail. So a GTO **always** needs a **turn-off snubber**: a capacitor across it (with a diode and a resistor) that soaks up the current and makes the voltage rise slowly. Big snubbers and big gate drivers are the GTO's price for being turned off by its gate.

### Asymmetric and symmetric GTOs

The anode shorts (n⁺ islands in the p⁺ anode) make turn-off faster, but they spoil the junction that would block a reverse voltage. So there are two kinds:

- **Asymmetric GTO** (with anode shorts): blocks only about 20 V in reverse. Faster. Used where a diode is placed in anti-parallel anyway, as in voltage source inverters, so reverse voltage never appears.
- **Symmetric GTO** (no anode shorts): blocks the same voltage both ways, but turns off more slowly. Used in current source inverters, which need reverse blocking.

```remember
GTO, each point explained above:
- Same p-n-p-n layers as an SCR; narrow cathode fingers with gate metal beside each one.
- ON: positive gate pulse (like an SCR). OFF: a **large negative gate current** that pulls holes out of the p base and breaks the two-transistor loop. So it is **current controlled** and needs **no commutation circuit**.
- Turn-off gain $\beta_{off} = I_A/I_{G(off)} = \alpha_2/(\alpha_1 + \alpha_2 - 1)$, only about **3 to 5** (small).
- Turn-off: storage time, fall time, tail. Needs a **turn-off snubber** to keep dv/dt low.
- **Asymmetric** GTOs (anode shorts) have **little reverse blocking**; symmetric GTOs block both ways.
- High power (kV, kA), low frequency (up to about 1 to 2 kHz). Largely replaced by the IGCT and the high-voltage IGBT today.
```

## TRIAC: two thyristors in one

### How the TRIAC is built

An ac switch must carry current in both directions. One way is to use **two SCRs in anti-parallel** (one for each half cycle), each with its own gate circuit. The **TRIAC** (triode for alternating current) puts both SCRs into **one chip with one gate**.

![TRIAC cross-section: MT2 on top over a p1 layer with an n4 island, an n1 layer, a p2 layer with an n2 island under MT1 and a small n3 island under the gate. The red path p1 n1 p2 n2 conducts when MT2 is positive; the blue path p2 n1 p1 n4 conducts when MT1 is positive](fig:pe1-triac-layers)

Since current flows both ways, the terminals are not called anode and cathode but **main terminal 1** (MT1, next to the gate) and **main terminal 2** (MT2). Follow the two paths in the picture:

- **MT2 positive** (red path): the layers p₁ n₁ p₂ n₂ form one SCR, from MT2 down to MT1.
- **MT1 positive** (blue path): the layers p₂ n₁ p₁ n₄ form the other SCR, from MT1 up to MT2.

The two SCRs share the middle layers n₁ and p₂. The single gate sits on p₂ (and on a small n₃ island) next to MT1, so it can start either path.

### V-I characteristic of the TRIAC

![TRIAC V-I characteristic: the same SCR curve in quadrant I (MT2 positive) and, turned upside down, in quadrant III (MT2 negative). Each breaks over at a high voltage without a gate pulse, or at a low voltage with one](fig:pe1-triac-vi)

The curve is simply the SCR's forward curve drawn twice:

- **Quadrant I** (MT2 positive): it blocks until it breaks over or gets a gate pulse, then latches with a drop of 1 to 2 V, and stays on until the current falls below the holding current.
- **Quadrant III** (MT2 negative): the same curve, upside down.

So a TRIAC behaves like **two SCRs in anti-parallel**. Like an SCR, its gate turns it **on** but not off: it turns off only when the current passes through zero, which an ac supply does every half cycle. That is why it suits **ac** circuits and cannot be used in dc circuits such as choppers and inverters.

### The four triggering modes

A TRIAC can be fired by a **positive or a negative** gate current, whatever the polarity of MT2. That gives four combinations, named by the quadrant (I for MT2 positive, III for MT2 negative) and the sign of the gate current.

![The four TRIAC triggering modes: I+ (MT2 positive, gate positive) is the most sensitive; I- (MT2 positive, gate negative) and III- (MT2 negative, gate negative) are less sensitive; III+ (MT2 negative, gate positive) is the least sensitive](fig:pe1-triac-modes)

Why do they differ? Look at where the gate is: on p₂ and n₃, next to MT1.

- **I+** (MT2 +, gate +): the gate current flows straight across the p₂-n₂ junction, exactly like an SCR's gate. This is the direct way, so a small gate current is enough: **most sensitive**.
- **I−** and **III−** (gate −): the gate current goes through the small n₃ island instead. It first fires a small helper section, or acts on a layer some distance away, and that in turn fires the main path. A roundabout way needs more gate current: **less sensitive**.
- **III+** (MT2 −, gate +): the gate is on the wrong side for the path that must conduct, so its effect is the most indirect of all: **least sensitive**. Designers avoid this mode.

In practice the gate is fired in **I+ and III−** (gate polarity following MT2, or a negative gate in both halves).

```example Worked example 3: which gate polarity fires a TRIAC?
A TRIAC is to be fired in both half cycles of an ac supply. Can it be fired by a gate pulse of positive polarity only, negative only, or either?
:::given a TRIAC, both half cycles
:::find possible gate polarity
:::idea A TRIAC is two SCRs back to back with one gate. Both polarities fire, but not equally well.
:::step Quadrant I (MT2 positive): it fires with a positive gate (I+) or a negative gate (I−).
both polarities work
:::step Quadrant III (MT2 negative): it fires with a negative gate (III−) or a positive gate (III+, least sensitive).
both polarities work
:::answer $\ans{\text{either positive or negative}}$
The sensitivity differs: I+ is best and III+ is worst.
:::more **Two doors, one key:** the key fits in both directions, but in one of the four combinations it sticks (III+).

**Wrong turns**
- "Only positive, as with an SCR."
- "Gate must have the same sign as MT2": best, but not necessary.

**In practice** one uses either I+ and III− (gate from the same ac through a DIAC: both change sign together: every light dimmer), or I− and III− (negative gate all the time from a microprocessor supply). One avoids III+.

**TRIAC or two SCRs?** TRIAC: cheap, one gate, up to about 40 A, resistive loads. Two SCRs: large current, inductive loads: each has a whole half cycle to rest; the TRIAC must block at once after zero current: at an inductive load it may fire again by itself.
:::remember **I+ and III− are the good ones, III+ the worst.**
```

### Why the TRIAC has a low dv/dt rating

In two separate SCRs, each one has a whole half cycle to recover before it sees forward voltage again. In a TRIAC both "SCRs" live in the **same piece of silicon** and share layers.

When the current of one half cycle falls to zero, carriers stored by that half are still in the shared layers. With an **inductive** load the voltage jumps to the other polarity at the moment the current passes zero. Those leftover carriers then act as gate current for the other path, and the TRIAC turns straight on again in the other direction: it **fails to turn off**. A TRIAC therefore tolerates only a small rate of rise of the reversing voltage (its **commutating dv/dt** rating is low), and needs an RC snubber with inductive loads. For the same reason TRIACs are made only in **low to medium ratings** and are used at mains frequency (50 Hz), not at high frequency.

### Where TRIACs are used

- **Fan regulators** and **light dimmers**: phase control of ac power (fire later in each half cycle and the load gets less power).
- Room heaters, small ac motor speed control, solid-state relays (an ac on/off switch with no moving contacts).
- AC voltage controllers and the switches of a cycloconverter: ac in, ac out, natural commutation every half cycle.

```remember
TRIAC, each point explained above:
- Two SCRs in anti-parallel on one chip with **one gate**; terminals MT1 (gate side), MT2 and G.
- V-I: the SCR curve in quadrants I and III. Conducts **both ways**; gate turns it on, not off; turns off at current zero.
- Fired by a **positive or negative** gate current in either half cycle: four modes. **I+ most sensitive, III+ least**; I+ and III− are used.
- Low dv/dt (commutating dv/dt) rating, because both halves share one chip: needs a snubber with inductive loads; low and medium power, 50 Hz.
- Uses: fan regulators, light dimmers, heaters, ac switches (ac circuits only; never in inverters or choppers).
```

## DIAC: the trigger for a TRIAC
<!-- gate: skip -->

A **DIAC** (diode for alternating current) is a TRIAC with no gate: a symmetric stack of layers with only **two terminals**, T1 and T2. It is a **trigger** device, not a power switch.

![Left: DIAC structure, a p-n-p stack with two terminals and no gate, the same both ways. Right: DIAC V-I characteristic: almost no current until the voltage reaches the breakover voltage (about 30 V) in either direction, then the voltage drops back while the current rises](fig:pe1-diac)

Follow the V-I curve:

1. Raise the voltage either way. One junction is reverse biased, so only a tiny leakage flows.
2. At the **breakover voltage** $V_{BO}$ (about **30 V**, the same in both directions), that junction breaks down and current starts to flow. The current itself switches on transistor action inside the stack, so the device conducts more easily, and **the voltage across it drops back** (by about 5 to 10 V) while the current rises. A region where more current comes with less voltage is called **negative resistance**.

That sudden drop is what makes the DIAC useful: when it breaks over, it releases the charge on a capacitor all at once, as a **sharp pulse**. And because it is symmetric, it does exactly the same in the positive and the negative half cycle.

### DIAC firing a TRIAC: the light dimmer

![Light dimmer: an ac supply feeds a lamp in series with a TRIAC; across the TRIAC is a variable resistor R in series with a capacitor C; a DIAC connects the R-C junction to the TRIAC's gate](fig:pe1-dimmer)

Follow one half cycle:

1. At the start of the half cycle the TRIAC is off, so the supply voltage is across it, and also across the R-C branch. The capacitor charges through R.
2. When the capacitor voltage reaches the DIAC's $V_{BO}$ (about 30 V), the DIAC breaks over and dumps the capacitor's charge into the TRIAC's gate: a sharp gate pulse.
3. The TRIAC fires, and the lamp gets the rest of the half cycle. At the next current zero the TRIAC turns off, and the same thing happens in the opposite direction.

Turn the knob to make R **larger**: the capacitor charges more slowly, reaches 30 V later, the TRIAC fires **later**, and the lamp gets **less** power. Because the DIAC fires at the same voltage both ways, both half cycles are cut at the same point, and the lamp gets no dc.

```remember
DIAC: two terminals, no gate, symmetric; breaks over at about 30 V in either direction, then its voltage drops back (negative resistance) and it gives a sharp pulse. Used to **fire a TRIAC** (dimmers, fan regulators).
```

## Thyristors with special jobs: LASCR and RCT
<!-- gate: skip -->

### Light-activated SCR (LASCR)

An HVDC converter valve has dozens of SCRs in series, each sitting at a different voltage, up to hundreds of kilovolts above earth. Sending a gate pulse to each one through wires and pulse transformers is hard. The **light-activated SCR** (LASCR, or light-triggered thyristor) solves this.

Its package has a small **window** over the gate region, near the middle junction $J_2$. An optical fibre brings a short pulse of light to it. The light makes **electron-hole pairs** in the silicon (the same effect as in a solar cell). These carriers act exactly like a gate current: they push $\alpha_1 + \alpha_2$ towards 1 and the SCR latches. The fibre is glass, so the firing circuit on the ground is **perfectly isolated** from the high voltage, and electrical noise cannot fire it falsely.

Uses: **HVDC** valves and static VAR compensators.

### Reverse conducting thyristor (RCT)

In many inverters and choppers, every SCR needs a diode in anti-parallel to carry the reverse (feedback) current. The **reverse conducting thyristor** builds that diode into the **same chip** as the SCR.

- It conducts forward when fired (the SCR part), and conducts reverse current freely (the diode part).
- It **cannot block reverse voltage** (the diode conducts), which is fine where an anti-parallel diode was needed anyway.
- One device in place of two, and no wiring inductance between the SCR and its diode.
- Because the built-in diode clamps the reverse voltage on the SCR part to about 1 V during commutation, the SCR part recovers more slowly (its turn-off time rises), so RCTs are made as fast thyristors to make up for it.

## Voltage-controlled newcomers: MCT and SIT
<!-- gate: skip -->

### MOS-controlled thyristor (MCT)

The SCR and GTO need gate **currents**, and the GTO's turn-off current is huge. The **MCT** gives a thyristor an insulated, MOSFET-style gate.

It is a p-n-p-n thyristor with **two small MOSFETs built into its gate region**:

- the **ON-FET**: a gate voltage of one polarity switches it on, and it feeds the starting current into one of the inner transistors, so the thyristor latches;
- the **OFF-FET**: a gate voltage of the opposite polarity switches it on, and it **short-circuits** the emitter junction of one inner transistor. That transistor's gain collapses, $\alpha_1 + \alpha_2$ falls below 1, and the latch opens.

So the MCT is turned **on and off by gate voltage** (voltage controlled, tiny drive power), yet carries current with the low drop of a thyristor. It never became common, but exams list it among the voltage-controlled devices.

### Static induction transistor (SIT)

The **SIT** works like a tap with a rubber hose that you squeeze shut. It is a vertical n-type channel with **p⁺ gate regions** set into it on both sides.

- With **zero gate voltage**, the channel between the p⁺ gates is open and current flows: the SIT is **normally ON**.
- Make the gate **negative**. The depletion layers around the p⁺ gates widen into the channel, and at a large enough negative voltage they meet and **pinch the channel shut**: the SIT is **OFF**.

Its current is carried by **majority carriers** only, like a MOSFET's, so it is **very fast** (up to MHz) at fairly high power, but its on-state drop is high. It is **voltage controlled**. Uses: high-frequency, high-power work such as induction heating, radio transmitters and audio amplifiers. (The **SITH**, static induction thyristor, adds a p⁺ anode to get a lower drop.)

```remember
- **MCT**: a thyristor with an ON-FET and an OFF-FET in its gate: turned on and off by gate **voltage**, low drop.
- **SIT**: normally ON; a negative gate voltage pinches the channel off. Majority carrier, very fast, high drop, **voltage** controlled.
- **LASCR**: fired by light through a fibre: isolation in HVDC valves.
- **RCT**: SCR + built-in anti-parallel diode; conducts reverse, cannot block reverse.
```

## UJT: the firing device for SCRs
<!-- gate: skip -->

The **unijunction transistor** (UJT) is not a power switch at all. It is a small device used to make the **firing pulses** for SCRs, in a circuit called a relaxation oscillator.

### How the UJT is built

![Left: UJT structure, a lightly doped n-type bar with base contacts B1 at the bottom and B2 at the top, and a p emitter E on its side, nearer B2. Right: equivalent circuit: r_B2 from B2 to an inner node, r_B1 (variable) from that node to B1, and a diode from E to the node](fig:pe1-ujt)

- A bar of **lightly doped n-type** silicon, with a contact at each end: **base 1** (B1) at the bottom and **base 2** (B2) at the top. Between them the bar is just a resistor, the **interbase resistance** $R_{BB} = r_{B1} + r_{B2}$ (about 5 to 10 kΩ).
- A small **p-type emitter** (E) on its side, nearer B2. It makes **one** p-n junction with the bar: hence "unijunction".

Connect a voltage $V_{BB}$ from B2 (positive) to B1. The bar is a **voltage divider**, so the bar next to the emitter sits at

$$\eta V_{BB},\qquad \eta = \frac{r_{B1}}{r_{B1} + r_{B2}}$$

$\eta$ is the **intrinsic stand-off ratio** (about 0.5 to 0.8).

### V-I characteristic of the UJT

![UJT V-I characteristic: emitter voltage against emitter current. It rises to the peak point (I_P, V_P), where the UJT fires; then the voltage falls while the current rises (negative resistance) down to the valley point (I_V, V_V); after that it rises slowly (saturation)](fig:pe1-ujt-vi)

Raise the emitter voltage $V_E$ from zero.

1. **Cut-off.** While $V_E$ is below $\eta V_{BB}$ plus a diode drop, the emitter junction is reverse biased. Only a tiny leakage flows.
2. **Peak point.** At $V_E = V_P = \eta V_{BB} + V_D$ (with $V_D \approx 0.7$ V), the junction becomes forward biased and holes are injected from the emitter into the lower part of the bar (towards B1).
3. **Negative resistance.** Those holes flood the lower bar, so $r_{B1}$ **falls** (conductivity modulation again). A smaller $r_{B1}$ lowers the voltage at the junction, which forward biases it even more, which injects even more holes. So the current rises while the voltage **falls**, down to the **valley point** $(I_V, V_V)$.
4. **Saturation.** Beyond the valley, the bar is fully flooded and the curve rises slowly, like an ordinary diode.

```formula
- Peak point voltage: $V_P = \eta V_{BB} + V_D$ (with $V_D \approx 0.7$ V).
- $\eta = \dfrac{r_{B1}}{r_{B1} + r_{B2}} = \dfrac{r_{B1}}{R_{BB}}$
```

```example Worked example 4: peak point voltage
A UJT has $\eta = 0.6$ and is supplied with $V_{BB} = 20$ V. Take the emitter diode drop as 0.7 V. At what emitter voltage does it fire?
:::given $\given{\eta = 0.6}$, $\given{V_{BB} = 20}$ V, $\given{V_D = 0.7}$ V
:::find $V_P$
:::idea The bar is a divider. The emitter must climb over the voltage at its place, plus a diode.
:::step Voltage of the bar next to the emitter.
$\eta V_{BB} = 0.6 \times 20 = 12$ V
:::step Add the diode drop.
$V_P = 12 + 0.7 = 12.7$ V
:::answer $\ans{V_P = 12.7\ \text{V}}$
:::more **A tap on a resistor:** the bar is one long resistor; the emitter sits at 60% of its height. As long as the emitter is lower than this point, its diode is blocked. When it gets 0.7 V higher, it opens and the lower part suddenly conducts well: the capacitor empties into the gate of the SCR.

**Wrong turns**
- $0.6\times20.7$ or $12 - 0.7$.
- η as 60%: fine, but not 60 V.

**What is η?** $\dfrac{R_{B1}}{R_{B1} + R_{B2}}$: with $R_{BB}$ = 7 kΩ: 4.2 and 2.8 kΩ.

**Why is it so liked for timing?** The time depends on η, R and C, but hardly on the supply voltage: if this falls, peak and charging both fall together.

**After firing** the voltage falls until the valley (about 2 V): negative resistance in between.
:::remember **V_P = ηV_BB + V_D.**
```

### The UJT relaxation oscillator

![UJT relaxation oscillator: V_BB charges a capacitor C through a resistor R; the capacitor feeds the UJT's emitter; B2 goes to V_BB through R2 and B1 to ground through R1, whose voltage drives the SCR gate. The capacitor voltage is a sawtooth between V_V and V_P, and the voltage across R1 is a train of sharp pulses](fig:pe1-ujt-osc)

1. The capacitor C charges from $V_{BB}$ through R. Its voltage rises along the usual exponential curve.
2. When it reaches the peak point voltage $V_P$, the UJT fires. The emitter-B1 path becomes a low resistance, and C **dumps its charge** through the small resistor R1. A **sharp pulse** appears across R1: this pulse goes to the SCR's gate.
3. When C has emptied down to the valley voltage, the current falls below the valley current, the UJT turns off, and C starts charging again.

**The period.** Neglect the valley voltage and the diode drop, so that C charges from about 0 to $V_P \approx \eta V_{BB}$. The capacitor voltage is $v_C = V_{BB}(1 - e^{-t/RC})$. It fires when $v_C = \eta V_{BB}$:

$$1 - e^{-T/RC} = \eta \quad\Rightarrow\quad e^{-T/RC} = 1 - \eta \quad\Rightarrow\quad T = RC\,\ln\frac{1}{1 - \eta}$$

**The limits on R.** R must pass enough current to reach the peak point: at $V_E = V_P$ the current $(V_{BB} - V_P)/R$ must be at least $I_P$. But R must not pass so much that the UJT stays on at the valley: $(V_{BB} - V_V)/R$ must be less than $I_V$, or the UJT never turns off and the oscillation stops.

```formula
- Period: $T = RC\,\ln\dfrac{1}{1 - \eta}$; frequency $f = 1/T$.
- Limits on the charging resistor: $\dfrac{V_{BB} - V_V}{I_V} < R < \dfrac{V_{BB} - V_P}{I_P}$
```

```example Worked example 5: period of a UJT oscillator
A UJT oscillator has $R = 10$ kΩ, $C = 0.1\ \mu$F and $\eta = 0.632$. Find the frequency of the firing pulses.
:::given $\given{R = 10^4\ \Omega}$, $\given{C = 10^{-7}}$ F, $\given{\eta = 0.632}$
:::find $f$
:::idea The capacitor fills up to ηV_BB, fires, and starts again.
:::step $RC$.
$10^4 \times 10^{-7} = 10^{-3}$ s
:::step $1/(1 - \eta) = 1/0.368$, which is $e$ (2.718), so the logarithm is 1.
$\ln(1/0.368) = 1$
:::step Period.
$T = 1 \times 10^{-3}$ s $= 1$ ms
:::answer $\ans{f = 1\ \text{kHz}}$
Remember: with $\eta = 0.632$, $T = RC$ exactly; with $\eta = 0.5$, $T = 0.693RC$.
:::more **Choosing 0.632 on purpose:** in one time constant a capacitor reaches 63.2%: so it fires after exactly RC.

**Wrong turns**
- $f = \dfrac{1}{2\pi RC} = 159$ Hz: this belongs to sine circuits.
- $\ln(1 - \eta)$ without the minus.

**Compare:** η = 0.5: 0.69 RC; η = 0.75: 1.39 RC.

**In a 50 Hz converter** the UJT must begin anew in each half cycle: it is fed from the clipped, rectified mains: so it starts at each zero: synchronised. The first pulse fires the SCR: angle $\alpha = \omega RC\ln\dfrac{1}{1 - \eta}$: with 1 ms: 18°. With R from 10 to 90 kΩ: 18° to 162°.

**The 555 timer** works in the same way, between ⅓ and ⅔ of the supply.
:::remember **T = RC ln(1/(1 − η)).**
```

```example Worked example 6: range of the charging resistor
A UJT works from $V_{BB} = 20$ V with $V_P = 14$ V, $I_P = 10\ \mu$A, $V_V = 2$ V and $I_V = 6$ mA. Find the range of R that keeps it oscillating.
:::given $\given{V_{BB} = 20}$ V, $\given{V_P = 14}$ V, $\given{I_P = 10\ \mu\text{A}}$, $\given{V_V = 2}$ V, $\given{I_V = 6}$ mA
:::find $R_{min}$, $R_{max}$
:::idea Too large an R never brings enough current to fire; too small a one never lets it go off.
:::step Largest R (must still supply $I_P$ at $V_P$).
$(20 - 14)/(10 \times 10^{-6}) = 6/10^{-5} = 600$ kΩ
:::step Smallest R (must not hold $I_V$ at $V_V$).
$(20 - 2)/(6 \times 10^{-3}) = 18/0.006 = 3$ kΩ
:::answer $\ans{3\ \text{k}\Omega < R < 600\ \text{k}\Omega}$
:::more **A tap that is neither too tight nor too open:** too tight (600 kΩ and more): what drips in just leaks away at the peak: it never fires. Too open (below 3 kΩ): after firing so much flows in that it can never fall back: it stays on.

**Wrong turns**
- Both with the same voltage: look at which moment: largest R at the **peak** (14 V), smallest at the **valley** (2 V).
- µA and mA mixed.

**In practice** 10 kΩ to 200 kΩ: a fixed resistor of 4.7 kΩ in series with the potentiometer protects the lower limit.

**Range of time with 0.1 µF** (η ≈ 0.67): $T = 1.1RC$: from 0.33 ms to 66 ms: enough for a whole half cycle of 10 ms.

**The same thinking** holds for every relaxation oscillator: the resistor must cut the falling part of the curve.
:::remember **(V_BB − V_V)/I_V < R < (V_BB − V_P)/I_P.**
```

```remember
UJT: an n-type bar (B1, B2) with one p emitter; $\eta = r_{B1}/R_{BB}$; fires at $V_P = \eta V_{BB} + 0.7$ V; negative resistance from the peak to the valley point. Used in a **relaxation oscillator** to make **firing pulses for SCRs**; period $T = RC\ln\frac{1}{1-\eta}$. Not a power switch.
```

## All the devices side by side

Every row of this table has been explained in this lesson or the ones before it (the diode in lesson 2, the SCR in lesson 3, the BJT, MOSFET and IGBT in lesson 5). Read the "why" column first: if you can say the why, you never need to learn the row by heart.

| Device | Control signal | Gate turns it off? | Speed | Power level | Typical use | Why |
|---|---|---|---|---|---|---|
| Power diode | none | no control | slow to fast | up to kV, kA | rectifiers, freewheeling | a p-n junction: the circuit decides |
| SCR | gate current pulse | **no** | slow (50 Hz) | **highest** (several kV, kA) | rectifiers, HVDC, soft starters | p-n-p-n latch: the loop holds itself on |
| LASCR | light pulse | no | slow | highest | HVDC valves | light makes the gate current; fibre isolates |
| GTO | gate current (+ on, large − off) | **yes** | slow (up to 1 to 2 kHz) | very high | old traction and large drives | narrow fingers let the gate pull holes out; gain only 3 to 5 |
| TRIAC | gate current, + or − | no | 50 Hz | low to medium | fan regulators, dimmers | two SCRs on one chip; turns off at current zero |
| DIAC | none (breaks over at about 30 V) | no gate | - | trigger only | fires TRIACs | symmetric breakover with negative resistance |
| Power BJT | base current (continuous) | yes (base current removed) | medium (μs) | medium | old designs | stored charge; second breakdown |
| Power MOSFET | gate voltage | yes | **fastest** (100s of kHz) | low voltage | SMPS, chargers | majority carriers only, nothing stored |
| IGBT | gate voltage | yes | medium (20 to 50 kHz) | medium to high | motor drives, UPS, inverters | MOS gate + bipolar output; tail current |
| MCT | gate voltage (both ways) | yes | medium | high | rare | ON-FET and OFF-FET built into a thyristor |
| SIT | gate voltage (− turns off) | yes (normally ON) | very fast (MHz) | medium | induction heating, RF | majority carriers; channel pinched by gate |
| UJT | emitter voltage reaches $V_P$ | - | - | trigger only | firing pulses for SCRs | negative resistance gives a sharp discharge |

Two orders worth knowing, both explained by this table:

- **Speed**, fastest first: MOSFET > IGBT > BJT > GTO > SCR (less stored charge means faster).
- **Power rating**, highest first: SCR > GTO > IGBT > BJT > MOSFET (the latch and conductivity modulation give a low drop at huge ratings).

**Current controlled:** BJT, SCR, GTO, TRIAC (they need carriers pushed into a p layer). **Voltage controlled:** MOSFET, IGBT, MCT, SIT (insulated or junction gates that only need a voltage).

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks one-line facts about the family, often as "which device ...":

- GTO: turned **off by a negative gate current**; current controlled; small turn-off gain.
- TRIAC: **behaves like two SCRs** in anti-parallel; conducts both ways; fan regulators and dimmers; fired by either gate polarity.
- DIAC: fires a TRIAC. UJT: fires an SCR (relaxation oscillator). Neither is a power switch.
- Voltage controlled: MOSFET, IGBT, MCT, SIT. Current controlled: BJT, SCR, GTO, TRIAC.

**Typical APSC-style question:** Which semiconductor device behaves like two SCRs? (A) TRIAC (B) MOSFET (C) JFET (D) UJT. Answer: (A), two SCRs in anti-parallel on one chip.

### What GATE asks
<!-- exam: gate -->

GATE and ESE ask about the GTO's turn-off and the TRIAC's triggering, and sometimes a short number.

- Turn-off gain $= I_A/I_{G(off)}$, small (3 to 5); a GTO needs a large negative gate current. Asymmetric GTOs have little reverse blocking.
- A TRIAC can be triggered by a positive or a negative gate pulse; I+ is the most sensitive mode, III+ the least.
- A TRIAC suits only ac circuits (natural commutation): ac voltage controllers and cycloconverters.
- UJT oscillator: $T = RC\ln\frac{1}{1-\eta}$; $V_P = \eta V_{BB} + V_D$.

**Typical GATE-style question:** A GTO carries 300 A and has a turn-off gain of 5. The negative gate current needed to turn it off is (A) 1500 A (B) 300 A (C) 60 A (D) 5 A. Answer: (C), $300/5$.
