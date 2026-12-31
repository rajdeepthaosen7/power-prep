## The power diode

A **power diode** is a p-n junction built to carry large currents and block large reverse voltages. Compare it with the small signal diode in a radio:

| | Signal diode | Power diode |
|---|---|---|
| Current | milliamperes | tens to thousands of amperes |
| Reverse voltage | tens of volts | hundreds to thousands of volts |
| Structure | p and n layers only | p⁺ layer, a thick **lightly doped n⁻ drift layer**, then an n⁺ layer |

![Layers of a power diode: anode on a thin p+ layer, a thick lightly doped n- drift layer, an n+ layer and the cathode. When off, the depletion layer spreads into the drift layer and holds the reverse voltage; when on, holes and electrons flood it (conductivity modulation)](fig:pe1-diode-layers)

### Why the thick, lightly doped layer?

A reverse voltage is held by the **depletion layer**, the region swept clear of carriers on both sides of the junction. The depletion layer can hold only a certain electric field (volts per metre) before the silicon breaks down. To hold a large voltage without too large a field, the depletion layer must be **wide**. A lightly doped layer has few fixed charges per unit length, so the depletion layer spreads wide into it. That is why every high-voltage device has a thick, lightly doped layer: the higher the voltage rating, the thicker it must be.

### Why the forward drop stays low anyway

A thick, lightly doped layer should have a high resistance, which would mean a large forward drop and a large loss at high current. But when the diode conducts, holes from the p⁺ side and electrons from the n⁺ side pour into the drift layer, far more of them than its own doping provides. The layer's resistance falls sharply. This is **conductivity modulation**. It keeps the forward drop at about 0.7 to 1.5 V even at hundreds of amperes.

The price is the stored charge: those extra carriers must be removed before the diode can block again. That causes the **reverse recovery** later in this lesson.

### Three kinds of power diode

The stored charge that keeps the drop low also makes the diode slow to turn off (the reverse recovery below). Makers trade one against the other, and that gives three kinds:

- **General-purpose (rectifier) diode.** The stored carriers are left to live long, so the drift layer is well flooded and the drop is lowest. But they take a long time to clear (reverse recovery time of about 25 μs or more). That does not matter at 50 Hz, where the diode turns off only 50 times a second. Used in mains rectifiers and battery chargers.
- **Fast-recovery diode.** The maker adds tiny amounts of gold or platinum, or bombards the silicon with electrons. These create "traps" where electrons and holes meet and cancel quickly, so the stored charge dies away in a few microseconds or less. The price is a slightly higher forward drop (fewer carriers are left to flood the drift layer). Used in choppers and inverters, which switch thousands of times a second.
- **Schottky diode.** Here the junction is not p-n at all but **metal to n-type silicon**. Only electrons (majority carriers) carry its current, so it stores no charge and has almost **no reverse recovery**. Its forward drop is also low (about 0.3 to 0.5 V). But with no conductivity modulation its drift layer must stay thin, so its voltage rating is low (up to about 100 to 200 V) and its reverse leakage is high. It suits low-voltage, high-frequency supplies.

```definition
- **Forward bias** (anode positive): the diode conducts after the knee voltage (about 0.7 V for silicon).
- **Reverse bias**: it blocks, with only a tiny leakage current, up to the **peak inverse voltage** (PIV) rating. Beyond it the diode breaks down.
- A diode is an **uncontrolled** switch: the circuit turns it on and off.
- Types: general purpose (rectifiers at 50 Hz, slow, lowest drop), fast recovery (choppers, inverters; carriers killed quickly), Schottky (metal–semiconductor, majority carriers, very fast, low drop, low voltage).
```

Main ratings on a data sheet:
- **Average forward current** $I_{F(avg)}$: what it can carry continuously without overheating.
- **Peak repetitive reverse voltage** $V_{RRM}$ (the PIV): the largest reverse voltage it may block every cycle.
- **Surge current** $I_{FSM}$: a large current it can survive once, for a cycle or so (for example at switch-on).

## Conduction loss: the straight-line model

The forward characteristic of a power diode (and of an IGBT or thyristor in the on state) is curved. For loss calculations we replace it by a **straight line**: no current until a threshold voltage $V_0$, and then a straight rise with slope $1/r$. So the on-state voltage is

$$v = V_0 + r\,i$$

where $V_0$ is the threshold (cut-in) voltage and $r$ is the **slope resistance**.

### Finding $V_0$ and $r$ from a graph

$V_0$ is where the line meets the voltage axis. $r$ is the change in voltage divided by the change in current along the line:

$$r = \frac{\Delta V}{\Delta I}$$

### The loss formula, built up
<!-- exam: gate -->

The instantaneous power in the diode is voltage times current:

$$p = v\,i = (V_0 + r\,i)\,i = V_0\,i + r\,i^2$$

We want the **average** power over a cycle. Take the average of each term:
- The average of $V_0\,i$ is $V_0$ times the average of $i$, because $V_0$ is a constant. That is $V_0 I_{avg}$.
- The average of $r\,i^2$ is $r$ times the average of $i^2$. The average of $i^2$ is, by definition, the square of the **rms** current. That is $r I_{rms}^2$.

```formula
- On-state voltage: $v = V_0 + r\,i$.
- Conduction power loss at a steady current $I$: $P = V_0I + I^2r$.
- For a varying current: $\fx{P = V_0I_{avg} + I_{rms}^2\,r}$.
- Slope $r = \dfrac{\Delta V}{\Delta I}$, read from the graph.
```

Remember which current goes where: the threshold part uses the **average** current, and the resistance part uses the **rms** current. Using the average current in the $i^2 r$ part is the most common mistake.

```example Worked example 1: diode loss from its graph
The straight-line forward characteristic of a power diode starts at 1.0 V and reaches 50 A at 1.8 V. Find the loss for a steady 15 A.
:::given $\given{V_0 = 1.0}$ V; 50 A at $\given{1.8}$ V; $\given{I = 15}$ A
:::find power loss
:::idea A diode is a small battery with a small resistor. Each makes its own heat.
:::step Slope resistance.
$r = \dfrac{1.8 - 1.0}{50} = \dfrac{0.8}{50} = 0.016\ \Omega$
:::step Threshold part.
$V_0I = 1.0 \times 15 = 15$ W
:::step Resistance part.
$I^2r = 225 \times 0.016 = 3.6$ W
:::step Total.
$15 + 3.6 = 18.6$ W
:::answer $\ans{18.6\ \text{W}}$
Check: the drop at 15 A is $1 + 15 \times 0.016 = 1.24$ V, and $1.24 \times 15 = 18.6$ W. ✓
:::more **Why two parts?** The battery part (1 V) takes its share of every ampere: loss ∝ I. The resistor part: loss ∝ I². At small current the first rules, at large current the second.

**Wrong turns**
- $r = \dfrac{1.8}{50} = 0.036$: this is V/I, not the slope.
- Loss = $1.8\times15 = 27$ W: 1.8 V belongs to 50 A.

**When are both equal?** $V_0I = I^2r$: I = 1/0.016 = 62.5 A.

**At 50 A:** 50 + 40 = 90 W ✓ ($1.8\times50$).

**How to read a graph in an exam:** lay a line along the steep part, find where it meets the voltage axis ($V_0$), take any second point for the slope. Not the curve's own start at 0.6 V.

**Reverse loss** at blocking is tiny (mA × V) and is left out, unless the question mentions it.
:::remember **P = V₀I_avg + I_rms²r.**
```

```example Worked example 2: a diode in a half-wave circuit
A diode with $\given{V_0 = 0.8}$ V and $\given{r = 0.02\ \Omega}$ carries a current that is $\given{20}$ A for half of each period and zero for the other half. Find its average loss.
:::given $V_0 = 0.8$ V, $r = 0.02\ \Omega$; 20 A for half the time
:::find $\find{P}$
:::idea The battery part asks for the average, the resistor for the rms.
:::step Average current: 20 A for half the time.
$I_{avg} = 20 \times \tfrac12 = 10$ A
:::step Mean square current: $20^2 = 400$ for half the time.
$I_{rms}^2 = 400 \times \tfrac12 = 200$
:::step Threshold part.
$0.8 \times 10 = 8$ W
:::step Resistance part.
$200 \times 0.02 = 4$ W
:::answer $\ans{P = 12\ \text{W}}$. (Using $I_{avg}^2 = 100$ in the second part would wrongly give 2 W.)
:::more **One device, two "ammeters":** the battery part behaves like charging a battery: average counts. The resistor like a heater: mean square counts.

**Wrong turns**
- As shown: 2 W.
- $I_{rms} = 10$: it is $20/\sqrt2 = 14.1$.

**Quick way for on-off currents:** loss while on: $20\times(0.8 + 0.4) = 24$ W; on for half the time: 12 W ✓. For square blocks this is the shortest way.

**For a half sine of 20 A peak:** average $20/\pi = 6.37$; mean square $400/4 = 100$: loss $5.1 + 2 = 7.1$ W.

**For a MOSFET** only the resistor part; for an IGBT or thyristor both parts, like the diode.

**So keep ready for each waveform:** average and mean square: from the signals chapter: the same table.
:::remember **Half the time: avg I/2, rms² I²/2.**
```

## Reverse recovery

Think of a conducting diode as a pipe full of water (the stored carriers). The moment you reverse the pressure, the water in the pipe first flows **backwards** out of the pipe before the pipe is empty and can hold back the new pressure.

The same happens in a diode. When the circuit tries to reverse the current of a conducting diode, the stored carriers in the drift layer flow back out. For a short time the diode **conducts in the reverse direction**, almost like a short circuit, before it can block.

### The current during turn-off, step by step

Suppose the diode carries a forward current $I_F$, and the circuit makes the current fall at a steady rate $di/dt$ (fixed by the circuit's inductance: $di/dt = V/L$).

1. The current falls in a straight line, through zero, and keeps going **negative**. The diode still behaves like a closed switch, so its voltage stays near zero.
2. Time $t_a$ after the zero crossing, the stored charge near the junction is used up. The reverse current is now at its **peak**, $I_{RR}$.
3. From then on the junction starts blocking. The reverse current falls back towards zero over a time $t_b$, and the reverse voltage across the diode grows to the full reverse voltage.

![Reverse recovery of a diode: the current falls at a steady di/dt, passes through zero and goes negative for time t_a to the peak I_RR while the diode voltage stays near 1 V; then in t_b the reverse current dies away while the diode voltage swings to the full reverse voltage. The shaded area is the recovered charge Q_RR](fig:pe1-diode-rr)

```definition
- **Reverse recovery time** $t_{rr} = t_a + t_b$: from the instant the current passes zero until the reverse current has died away (to about a quarter of its peak, by the usual definition).
- $t_a$: storage time (reverse current rising to its peak).
- $t_b$: the time in which the reverse current **falls** and the reverse voltage across the diode **grows**. It is part of the reverse recovery time.
- **Softness factor** $S = t_b/t_a$. A "snappy" diode (small $S$) stops its current suddenly, which causes voltage spikes; a "soft" diode (large $S$) is gentler.
- **Reverse recovery charge** $Q_{RR}$: the charge that flows backwards, which is the area under the reverse-current curve.
```

### Formulas from the triangle
<!-- exam: gate -->

Draw the reverse current as a triangle, with base $t_{rr}$ and height $I_{RR}$. Its area is the charge:

$$Q_{RR} = \tfrac12\,I_{RR}\,t_{rr}$$

The rising part has slope $di/dt$ and lasts $t_a$, so $I_{RR} = t_a\,(di/dt)$. Textbook problems often take $t_b$ as very small, so $t_a \approx t_{rr}$ and

$$I_{RR} \approx t_{rr}\,\frac{di}{dt}$$

Put this into the charge formula:

$$Q_{RR} = \tfrac12\left(t_{rr}\frac{di}{dt}\right)t_{rr} = \tfrac12\,t_{rr}^2\,\frac{di}{dt}$$

Turn it round to find $t_{rr}$ from $Q_{RR}$: $t_{rr}^2 = 2Q_{RR}/(di/dt)$. Then $I_{RR} = t_{rr}(di/dt)$ gives $I_{RR} = \sqrt{2Q_{RR}\,di/dt}$.

```formula
With the current falling at a constant rate $\dfrac{di}{dt}$ and the reverse current drawn as a triangle:
- Peak reverse current: $\fx{I_{RR} = t_{rr}\dfrac{di}{dt}}$ (taking $t_a \approx t_{rr}$, the textbook simplification).
- Stored (recovered) charge = area of the triangle: $\fx{Q_{RR} = \tfrac12 I_{RR}\,t_{rr} = \tfrac12\,t_{rr}^2\,\dfrac{di}{dt}}$.
- So $t_{rr} = \sqrt{\dfrac{2Q_{RR}}{di/dt}}$ and $I_{RR} = \sqrt{2Q_{RR}\dfrac{di}{dt}}$.
```

```example Worked example 3: stored charge
A diode has $t_{rr} = 3\ \mu\text{s}$, and the current falls at $30\ \text{A}/\mu\text{s}$. Find $I_{RR}$ and $Q_{RR}$.
:::given $\given{t_{rr} = 3\ \mu\text{s}}$, $\given{di/dt = 30\ \text{A}/\mu\text{s}}$
:::find $I_{RR}$, $Q_{RR}$
:::idea The stored charge comes out backward as a triangle.
:::step Peak reverse current.
$I_{RR} = 3 \times 30 = 90$ A
:::step Charge (A × μs = μC).
$Q_{RR} = \tfrac12 \times 90 \times 3 = 135\ \mu\text{C}$
:::answer $\ans{I_{RR} = 90\ \text{A},\ Q_{RR} = 135\ \mu\text{C}}$
:::more **What are these 135 µC?** While a power diode conducts, its middle layer is full of charge, like a sponge full of water. To block, the sponge must first be emptied: for 3 µs the diode conducts **backwards**.

**Wrong turns**
- $Q = I\,t = 270$: triangle: ½.
- Adding the forward current.

**Why bad?** In a chopper these 90 A run through the switch that is just turning on, on top of the load current: more heat, more disturbance. With faster turn-on (larger di/dt) $I_{RR}$ grows.

**Cures:** fast-recovery diode ($t_{rr}$ < 1 µs), Schottky (no stored charge, but only up to about 100 V), SiC Schottky (up to 1200 V).

**Soft or snappy?** If the second part of the triangle is steep, the current breaks off and stray inductance makes a voltage peak.
:::remember **I_RR = t_rr·di/dt, Q = ½I_RR t_rr.**
```

```example Worked example 4: recovery time from the stored charge
A diode's data sheet gives $\given{Q_{RR} = 50\ \mu\text{C}}$. The circuit makes its current fall at $\given{25\ \text{A}/\mu\text{s}}$. Find $t_{rr}$ and $I_{RR}$.
:::given $Q_{RR} = 50\ \mu$C, $di/dt = 25$ A/μs
:::find $\find{t_{rr}}$ and $\find{I_{RR}}$
:::idea The same triangle, turned round.
:::step $t_{rr}^2 = 2Q_{RR}/(di/dt)$ (μC ÷ A/μs gives μs²).
$2 \times 50 \div 25 = 4$
:::step Square root.
$t_{rr} = 2\ \mu\text{s}$
:::step $I_{RR} = t_{rr}\,di/dt$.
$2 \times 25 = 50$ A
:::answer $\ans{t_{rr} = 2\ \mu\text{s},\ I_{RR} = 50\ \text{A}}$. Check: $\tfrac12 \times 50 \times 2 = 50\ \mu$C. ✓
:::more **One triangle, two sides:** height = slope × base; area = ½ × base × height. So area = ½ × slope × base²: two of the four things given, the other two follow.

**Wrong turns**
- Root forgotten: 4 µs.
- µC and A/µs: C ÷ (A/µs): keep µ with µ: result in µs².

**With twice the di/dt** (and the same Q): $t_{rr} = 1.41$ µs, $I_{RR} = 71$ A: time shorter by √2, peak higher by √2. This is the favourite exam form: "how do they change?" In reality Q also grows a little.

**The other formula:** $I_{RR} = \sqrt{2Q\,\dfrac{di}{dt}} = \sqrt{100\times25} = 50$ ✓.

**Assumption:** the whole triangle is counted as falling with di/dt, i.e. snappy recovery (tail part short): most questions do so.
:::remember **t_rr = √(2Q/(di/dt)).**
```

### What reverse recovery does to the rest of the circuit
<!-- exam: gate -->

In a chopper or inverter leg, a diode carries the load current while the transistor is off. When the transistor turns on again, it takes the load current away from the diode. But the diode passes through its reverse recovery first, so for a short time:
- the diode conducts **backwards**, and that reverse current flows through the transistor too;
- so the transistor carries the **load current plus the diode's reverse recovery current**.

The transistor's current is therefore highest at the instant the diode's reverse current reaches its peak, $I_{RR}$. This is the instant a **double-pulse test** looks for: the first pulse builds up the load current in an inductor, the diode free-wheels it, and the second pulse turns the switch on against the diode. The current peak at that turn-on shows the diode's $I_{RR}$.

```remember
- Reverse recovery causes extra loss in the diode, and a current spike in the switch that turns on against it: the switch carries the load current **plus** $I_{RR}$.
- The switch current is highest at the instant the diode's reverse current is at its peak.
- Fast-recovery and Schottky diodes have a small $t_{rr}$; Schottky diodes have almost none (majority carriers only).
- The time during which the reverse current falls and the reverse voltage grows ($t_b$) is part of the **reverse recovery time**.
- A device whose current goes negative for a short time after the voltage reverses, and only then blocks, is a diode with reverse recovery.
```

## Diodes in series and parallel

One diode may not have a high enough voltage or current rating. Then several are joined.

**In series, for high voltage.** The diodes should share the reverse voltage equally, but they do not: their leakage currents differ. In series, the same leakage current must flow through all of them, so the diode with the **lowest** leakage would take most of the voltage and could break down. The cure is to put an equal **resistor across each diode**, carrying a current much larger than the leakage. Now the resistors set the voltage sharing (**static sharing**). A **capacitor** across each diode shares the voltage during the fast changes of switching (**dynamic sharing**), when different recovery times would upset it.

**In parallel, for high current.** The diode with the lowest forward drop would take most of the current. It heats up, its drop falls further (a diode's drop falls as it gets hotter), and it takes even more. The cure is a small **series resistor** (or inductor) in each branch, so that the branch currents are set mainly by the resistors.

```example Worked example 5: current sharing with series resistors
Two diodes in parallel share 100 A. Diode 1 has a drop of 1.0 V and diode 2 a drop of 1.2 V at this current. Each has a $\given{0.05\ \Omega}$ resistor in series. Find each current.
:::given drops $\given{1.0}$ V and $\given{1.2}$ V; $\given{0.05\ \Omega}$ each; total $\given{100}$ A
:::find $\find{I_1, I_2}$
:::idea The better diode would grab everything. A small resistor punishes the one that takes more.
:::step Both branches have the same voltage across them.
$1.0 + 0.05I_1 = 1.2 + 0.05I_2$
:::step Simplify.
$I_1 - I_2 = 0.2/0.05 = 4$ A
:::step With $I_1 + I_2 = 100$:
$I_1 = 52$ A, $I_2 = 48$ A
:::answer $\ans{52\ \text{A and } 48\ \text{A}}$. Without the resistors, nearly all the current would go to diode 1.
:::more **Why do equal-looking diodes not share?** Their curves are steep: 0.2 V difference in the drop means a large difference in current. The one that takes more gets hotter, its drop falls, and it takes still more: thermal runaway.

**Wrong turns**
- 50 A each.
- $I_1 - I_2$ with the wrong sign: the diode with the **smaller** drop takes more.

**The price:** 52² × 0.05 + 48² × 0.05 = 250 W in the resistors, more than in the diodes! So with large currents one uses coupled coils (current balancing reactors) on ac, or picks diodes with matched curves and mounts them on one sink.

**With 0.01 Ω:** difference 20 A: 60 and 40.

**In series** the problem is the voltage: there **parallel** resistors help. (Parallel devices: series resistors. Series devices: parallel resistors: easy to remember crosswise.)
:::remember **V₁ + I₁R = V₂ + I₂R.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks short facts about the diode as a switch.

- A diode is an **uncontrolled** switch: the circuit, not a control signal, turns it on and off.
- Power diode: a thick, lightly doped drift layer to block high voltage; conductivity modulation keeps the drop low.
- Reverse recovery: after forward current, the diode conducts **backwards** for a short time $t_{rr}$ before it blocks.
- Fast-recovery and Schottky diodes are used where switching is fast; the Schottky diode is fastest.
- Series: resistors and capacitors share the voltage. Parallel: series resistors or inductors share the current.

**Typical APSC-style question:** Diodes connected in series share the reverse voltage equally when (A) a resistor is connected across each (B) an inductor is put in series (C) they have no leakage (D) they are cooled. Answer: (A).

### What GATE asks
<!-- exam: gate -->

GATE turns the diode into numbers and waveforms.

- Conduction loss $P = V_0I_{avg} + I_{rms}^2r$; find $V_0$ and $r$ from the straight-line graph.
- $Q_{RR} = \frac12 I_{RR}t_{rr}$; $I_{RR} = t_{rr}\,di/dt$ (when the current falls through zero at a steady rate).
- During $t_b$ the reverse current falls and the reverse voltage grows.
- A switch that turns on against a recovering diode carries the load current **plus** $I_{RR}$: its highest current is at the peak of the diode's reverse current.
- A waveform with a short negative current spike after the voltage reverses means a diode (reverse recovery); a capacitor would show spikes at both edges.

**Typical GATE-style question:** Reverse recovery charge of a power diode is reduced by (A) using a fast-recovery or Schottky diode (B) increasing forward current (C) increasing di/dt at turn-off (D) heating it. Answer: (A).
