## The method in one line

For a three-phase fault, draw the **positive-sequence (normal per-phase) reactance diagram** in per unit, take the prefault voltage at the fault point as **1 pu** (if no load data are given), reduce the network to one Thevenin reactance $X_{th}$ seen from the fault, and divide.

```formula
$$I_f = \frac{V_{pre}}{X_{th} + X_f} \ \text{(pu)}, \qquad I_f\text{ (A)} = I_f\text{ (pu)}\times I_{base}, \qquad I_{base} = \frac{\text{MVA}_{base}}{\sqrt3\,\text{kV}_{base}}\ \text{kA}$$
$X_f$ = fault impedance (0 for a bolted fault).
```

(Per-unit basics, such as base MVA, base kV and change of base, are in the Per-unit chapter. Here we use only: $X_{pu,new} = X_{pu,old}\times\dfrac{\text{MVA}_{new}}{\text{MVA}_{old}}\times\left(\dfrac{\text{kV}_{old}}{\text{kV}_{new}}\right)^2$.)

## Why this works

**Why Thevenin?** The whole network, seen from the two points where the fault touches (the faulted phase and the neutral), is just a voltage source behind one impedance. That is Thevenin's theorem. The source is whatever voltage was at that point before the fault ($V_{pre}$), and the impedance is what you see looking in with all sources shorted ($X_{th}$). Closing the fault is then closing a switch across these two: $I_f = V_{pre}/(X_{th} + X_f)$.

**Why may we take 1 pu and ignore the load?** Before the fault, bus voltages are within a few percent of 1 pu. The load current is about 1 pu, while the fault current is 5 to 20 pu, so leaving the load out changes the answer by only a few percent. Exam questions say "neglect prefault current" for exactly this reason.

**Why use per unit?** A fault path usually crosses transformers. In per unit the transformer's turns ratio disappears (Per-unit chapter), so a generator, a transformer and a line simply add in series, whatever their voltages.

![A radial chain reduced to one Thevenin reactance](fig:c-ps13-chain)

```example Fault at the end of a line
A $\given{100\ \text{MVA}}$, 11 kV generator ($X'' = 0.2$ pu) feeds an 11/132 kV transformer ($\given{0.1\ \text{pu}}$) and a 132 kV line ($\given{0.2\ \text{pu}}$), all on 100 MVA. A bolted 3-phase fault occurs at the far end of the line. Find the fault current in the line and in the generator.
:::given $X'' = 0.2$, $X_T = 0.1$, $X_L = 0.2$ pu on 100 MVA; 11 kV and 132 kV
:::find fault current in amperes on both sides
:::idea One chain of reactances, one pu current. In amperes it is different on each side.
:::step $X_{th} = 0.2 + 0.1 + 0.2$
$0.5$ pu
:::step $I_f = 1/0.5$
$2$ pu (the same pu number on both sides of the transformer)
:::step Line side: $I_{base} = \dfrac{100\times10^6}{\sqrt3\times132\times10^3}$
$437.4$ A, so $I_f = 875$ A
:::step Generator side: $I_{base} = \dfrac{100\times10^6}{\sqrt3\times11\times10^3}$
$5249$ A, so $I_f = 10.5$ kA
:::answer $\ans{875\ \text{A in the line},\ 10.5\ \text{kA in the generator}}$; fault MVA $= 100/0.5 = 200$ MVA
:::more **One river with three rapids in a row;** its flow is one number, but each country counts in its own coins.

**Wrong turns**
- The same amperes on both sides.
- Line reactance counted only for the line side.
- 100/0.5 = 200 A.

**Check with the ratio:** 875 · 132/11 = 10,500 ✓.

**Voltages in between:** generator terminals: 1 − 2 · 0.2 = 0.6 pu; after the transformer 0.4 pu; at the fault 0 ✓: stairs downward: relays see how far the fault is: distance protection.

**Fault nearer (at the transformer):** 1/0.3 = 3.33 pu: 333 MVA.

**With resistance?** Ignored: X/R large.

**Load current before the fault** ignored: 1 pu against 2: here not even small; but at right angles: total √(2² + 1²) at most.

**Two such generators in parallel:** 0.1 + 0.1 + 0.2 = 0.4: 2.5 pu: only 25% more: the line rules ✓.
:::remember **I_f = 1/X_th; base current per voltage level.**
```

The pu number is the same on both sides; only the base current changes, in the turns ratio 132/11 = 12.

## Fault level (short-circuit MVA)

```definition
**Fault level** or **short-circuit MVA** at a point $= \sqrt3\,V_{L,pre}\,I_f$. With 1 pu prefault voltage:
$$\text{SC MVA} = \frac{\text{MVA}_{base}}{X_{th,pu}}$$
```

**Where that comes from.** Put $V_{L,pre} = 1\times V_{base}$ and $I_f = I_{base}/X_{th}$:
$$\sqrt3\,V_{base}\,\frac{I_{base}}{X_{th}} = \frac{\sqrt3\,V_{base}I_{base}}{X_{th}} = \frac{\text{MVA}_{base}}{X_{th}}$$

It is the "strength" of the system at that point. A high fault level means a **stiff** bus: its voltage hardly dips when load changes, because the source behind it has little impedance. But it also means big fault currents and costly breakers. So fault level is a trade-off, not something to make as large as possible.

When sources are in **parallel** their reactances combine in parallel, so $1/X_{th}$ adds. Since SC MVA $\propto 1/X_{th}$, **the fault MVAs of parallel sources simply add**.

```example Five alternators in parallel
Five alternators, each $\given{5\ \text{MVA}}$, 13.2 kV, reactance $\given{25\ \%}$ on its own base, are on one busbar. Find the short-circuit MVA at the busbar.
:::given 5 machines, 5 MVA each, $X = 0.25$ pu on own base
:::find SC MVA at the bus
:::idea Each machine brings its own fault MVA; side by side they add.
:::step SC MVA of one machine $= 5/0.25$
$20$ MVA
:::step In parallel, fault MVAs add
$5\times20 = 100$ MVA
:::step Check on a common 25 MVA base: each machine $0.25\times\dfrac{25}{5}$
$1.25$ pu; five in parallel $1.25/5 = 0.25$ pu; $25/0.25 = 100$ MVA
:::answer $\ans{100\ \text{MVA}}$
:::more **Five pumps on one tank:** the leak gets water from all.

**Wrong turns**
- 25/0.05.
- 5/(0.25/5) = 100: right by luck of the same base ✓ think it through.
- 20.

**In kA:** 100/(√3 · 13.2) = 4.37 kA.

**Per machine:** 4 times its rated current ✓: MVA of the fault: 4 × MVA of all machines: with 25% always 4 times: no base needed.

**Bus-section reactor:** if two sections are separated by a reactor, a fault gets less from the other side: next idea.

**One machine out:** 80 MVA.

**A grid feeder is added:** + its MVA: just add ✓: "fault levels add like powers": in series: 1/S adds: 100 and 100 in a row: 50.

**This MVA method** is the fastest for all radial questions: draw boxes with S/X, add in parallel, "product over sum" in series ✓.
:::remember **SC MVA = S/X_pu, parallel: add.**
```

```example Fault current in kA
A 33 kV bus has a Thevenin reactance of $\given{0.2\ \text{pu}}$ on a $\given{100\ \text{MVA}}$ base. Find the 3-phase fault current.
:::given $X_{th} = 0.2$ pu, 100 MVA, 33 kV
:::find $I_f$ in kA
:::idea Pu current times base current.
:::step $I_f = 1/0.2$
$5$ pu
:::step $I_{base} = 100/(\sqrt3\times33)$
$1.75$ kA
:::step Multiply
$5\times1.75 = 8.75$ kA
:::answer $\ans{8.75\ \text{kA}}$ (check: fault MVA $= 100/0.2 = 500$ MVA, and $\sqrt3\times33\times8.75 = 500$)
:::more **Percent times money.**

**Wrong turns**
- 100/33 = 3.03: √3 forgotten: 15 kA.
- 0.2 · 1.75.
- kA and MVA/kV confused: MVA/kV = kA ✓ directly.

**One line:** I = 500/(√3 · 33) = 8.75 ✓.

**In ohms:** Z_base 10.89: X = 2.18 Ω: 19.05 kV/2.18 = 8.75 kA ✓ third way.

**What does "fault level 500 MVA" tell?** Stiffness: a load of 50 MVAr drops the voltage by 50/500 = 10% ✓: S_load/S_fault: a rule for motor starting and wind farms.

**Typical levels:** 11 kV: 250 to 500 MVA; 33 kV: 1000; 132 kV: 5000; 400 kV: 40,000.

**Strong is good for voltage, bad for breakers** ✓: planners look for the middle.

**A second transformer in parallel** nearly doubles it: hence open bus couplers.
:::remember **I_base = S/(√3V). Fault MVA = S_B/X.**
```

## Current-limiting reactors
<!-- gate: skip -->

If the fault level of a bus is too high for the available breakers, a **reactor** (an air-cored inductor) is put in series to add reactance. More $X_{th}$ means less $I_f$.

![Feeder reactors keep a fault on one feeder from pulling the whole bus down](fig:c-ps13-reactor)

```remember
- **Generator reactors**: in series with each generator.
- **Feeder reactors**: in series with each outgoing feeder; a fault on one feeder hardly disturbs the bus.
- **Bus-bar reactors**: between bus sections (ring or tie-bar system); the best compromise: little loss in normal operation, good limiting in faults.
- Reactors are air-cored so that their reactance stays constant even at huge fault currents (iron would saturate).
```

**Why a feeder reactor protects the bus.** During a feeder fault the fault current flows through the reactor, and the reactor takes a large share of the voltage. Whatever voltage the reactor takes is voltage the bus keeps. In normal running the current is small, so the reactor's drop is small too.

```example Sizing a feeder reactor
The 33 kV bus above has a fault level of $\given{500\ \text{MVA}}$ ($X_{th} = 0.2$ pu on 100 MVA). The feeder breakers are rated $\given{250\ \text{MVA}}$. Find the feeder reactor needed, in pu and in ohms, and the bus voltage during a feeder fault just past the reactor.
:::given $X_{th} = 0.2$ pu on 100 MVA, 33 kV; breakers 250 MVA
:::find reactor $X$ and the bus voltage during the fault
:::idea A reactor puts more in the way, so the breaker is safe and the bus keeps some voltage.
:::step Total reactance for 250 MVA: $100/250$
$0.4$ pu
:::step Reactor $= 0.4 - 0.2$
$0.2$ pu
:::step $Z_{base} = 33^2/100$
$10.89\ \Omega$, so reactor $= 0.2\times10.89 = 2.18\ \Omega$
:::step Fault current $1/0.4$; bus voltage = drop across the reactor $= 0.2\times2.5$
$0.5$ pu
:::answer $\ans{0.2\ \text{pu} = 2.18\ \Omega}$; the bus holds 0.5 pu instead of falling to zero
:::more **A narrow pipe before the garden hose:** when the hose bursts, the house still has water.

**Wrong turns**
- 0.4 pu as the reactor.
- 100/500.
- Ohm on 11 kV.

**Second way by MVA:** 500 and S_R in series give 250: S_R = 500: X = 100/500 = 0.2 ✓.

**In mH:** 2.18/314 = 6.9 mH ✓.

**Normal running:** drop: at 20 MVA: 0.04 pu, almost at right angles to V at good pf: hardly felt; at 0.8 lagging 2.4% ✓: the price.

**Where to place reactors?** Feeder: protects bus voltage for the other feeders ✓; generator: loses always; busbar tie: cheapest in loss.

**Air core:** iron would saturate at the fault, and just then X is needed ✓ MCQ.

**Without it:** new breakers of 500 MVA for each feeder: dearer.

**Fault right at the bus** is not helped by a feeder reactor.
:::remember **X_needed = S_B/MVA_breaker.**
```

## Using the "fault current at another bus"

Because the network is linear, the voltage at any bus during a fault is $1 - (\text{drop})$, and the drop is proportional to the fault current. The constant of proportion is a **transfer impedance**, and it is the same whichever way round you measure it (reciprocity).

```example Voltage at A for a fault at B
The 3-phase fault current is $\given{10\ \text{pu}}$ for a fault at bus A and $\given{8\ \text{pu}}$ for a fault at bus B. When the fault is at A, the voltage at B is $\given{0.8\ \text{pu}}$. Find the voltage at A when the fault is at B.
:::given $I_{fA} = 10$, $I_{fB} = 8$ pu; $V_B = 0.8$ pu for a fault at A
:::find $V_A$ for a fault at B
:::idea A fault at A pulls B down just as an equal current at B pulls A down.
:::step Fault at A: drop at B $= 1 - 0.8 = 0.2 = Z_{BA}\times10$
$Z_{BA} = 0.02$ pu
:::step Reciprocity: $Z_{AB} = Z_{BA}$
$0.02$
:::step Fault at B: drop at A $= Z_{AB}\times8$
$0.16$
:::step $V_A = 1 - 0.16$
$0.84$ pu
:::answer $\ans{V_A = 0.84\ \text{pu}}$ (this is the bus-impedance idea of the next topic)
:::more **You step on my foot, I feel it as you would if I stepped on yours.**

**Wrong turns**
- 0.8 again.
- 1 − 0.02 · 10 = 0.8: current of A.
- Z_AB = 0.8/10.

**Own impedances:** Z_AA = 0.1, Z_BB = 0.125 ✓.

**What does Z_AB = 0.02 mean?** The buses have only a small common way (0.02) to the source ✓: a T: common 0.02, branches 0.08 and 0.105.

**With this T** all can be checked: fault at B: 1/0.125 = 8: V at the branching point 1 − 0.16 = 0.84 = V_A ✓.

**Both in one table**

| fault at | V_A | V_B |
|---|---|---|
| A | 0 | 0.8 |
| B | 0.84 | 0 |

**The stronger bus** (A) sinks less when B is hit ✓.

**Reciprocity** holds for R, L, C, transformers without phase shift.

**Matters for:** voltage dips in factories: a fault 50 km away makes 0.84: contactors hold (they fall at 0.6).
:::remember **Z_AB = Z_BA.**
```

## How the exam asks it

```remember
- $I_f = V_{pre}/X_{th}$; take $V_{pre} = 1$ pu if not given (load current is small next to fault current).
- $I_{base} = \text{MVA}/(\sqrt3\,\text{kV})$ kA; the pu fault current is the same on both sides of a transformer.
- SC MVA $= \text{MVA}_{base}/X_{th,pu}$; machines in parallel add fault MVA.
- Reactors (air-cored) limit fault current: generator, feeder, bus-bar types.
```

```watchout
- Put all reactances on one common base before combining.
- Fault MVA is $\sqrt3V_LI_f$, not $3V_LI_f$.
```

**Typical GATE-style question:** *"The fault level at a bus is 500 MVA on a 100 MVA base. The Thevenin reactance there is…"* $100/500 =$ **0.2 pu**.
