## What an inductor is

An inductor is a coil of wire. Any current makes a magnetic field around the wire. When the wire is wound into a coil, the fields of all the turns add up and make a strong **magnetic flux** $\phi$ through the middle of the coil. (Flux, unit weber (Wb), is "how much magnetic field passes through" an area.)

Each of the $N$ turns of the coil is threaded by this flux. So the total "linking" of flux with the coil is $N$ times $\phi$. This is called the **flux linkage**, $\lambda = N\phi$ (unit: weber-turn, Wb-t). Double the current and the field doubles, so $\phi$ doubles and $\lambda$ doubles. For a coil in air, the flux linkage is **proportional** to the current.

![Left: current in a coil makes flux through it, and lambda = N phi = L i. Right: a flywheel, whose speed (like current) cannot change suddenly](fig:c1-coil-flux)

```definition
$$\lambda = L\,i$$
- $\lambda = N\phi$ = flux linkage (Wb-turn); $i$ = current in the coil (A).
- $L$ = **inductance** (self-inductance), unit **henry (H)** $=$ Wb-turn per ampere.
An iron core gives a much larger $L$ than air (iron carries flux far more easily), but if the iron saturates $L$ is no longer constant and the inductor becomes non-linear.
```

Compare with the capacitor: a capacitor stores **charge** in proportion to **voltage** ($q = Cv$); an inductor stores **flux linkage** in proportion to **current** ($\lambda = Li$).

## The voltage–current rule

**Faraday's law** says: when the flux linking a coil **changes**, a voltage is induced in the coil equal to the rate of change of flux linkage, $v = d\lambda/dt$. Put $\lambda = Li$, with $L$ constant:

$$v = \frac{d\lambda}{dt} = \frac{d(Li)}{dt} = L\,\frac{di}{dt}$$

```formula
$$v = L\,\frac{di}{dt}$$
(passive sign convention: $i$ enters the + end.)
```

**Lenz's law** gives the direction: the induced voltage always **opposes the change** of current. Try to increase the current and the coil pushes back; try to reduce it and the coil pushes forward to keep it going. This is the inductor's "inertia". A heavy **flywheel** behaves the same way: its speed (like current) cannot change suddenly, and a push (like voltage) is needed only to **change** its speed, not to keep it turning.

Read the rule the same way as the capacitor rule, with $v$ and $i$ swapped:

1. **Voltage appears only while the current is changing.** If $i$ is constant (DC), $di/dt = 0$ and $v = 0$.
2. So in **DC steady state, an inductor behaves as a short circuit.**
3. The voltage depends on the **slope** of the current graph, not its height.

```example Voltage from a current ramp
:::given
A $\given{0.5\ \text{H}}$ inductor's current rises in a straight line from 0 to $\given{4\ \text{A}}$ in $\given{2\ \text{s}}$, then stays at 4 A.
:::find
The voltage during and after the rise.
:::idea A coil dislikes change, like a heavy cart. It needs a push (voltage) only while its speed (current) is changing.
:::step Slope of $i$
$\dfrac{di}{dt} = \dfrac{4}{2} = 2$ A/s
:::step $v = L\,di/dt$
$v = 0.5\times2 = 1$ V
:::step After 2 s the current is flat
$v = 0.5\times0 = 0$
:::answer
$\ans{1\ \text{V during the rise, 0 V after}}$.
:::remember **v = L · slope of i. Flat current: 0 V.**
```

## Current from voltage (the integral form)

Turn the rule round: $di/dt = v/L$. The change in current over a time is the area under the voltage graph, divided by $L$ (the same "area" idea as charge from current):

```formula
$$i(t) = i(t_0) + \frac{1}{L}\int_{t_0}^{t} v\,dt$$
**Change in inductor current = (area under the voltage graph) ÷ L**, added to the starting current.
```

The inductor has **memory**: once the voltage is removed, an ideal (lossless) inductor keeps carrying whatever current it had reached, just as a flywheel on perfect bearings keeps spinning. (A lossless coil short-circuited on itself would carry that current for ever; superconducting magnets do exactly this.)

```example A voltage that grows as t²
:::given
$\given{v = 6t^2}$ V is applied to a $\given{4\ \text{H}}$ inductor for $t \ge 0$, with $i(0) = 0$.
:::find
$i(t)$.
:::idea Going from voltage to current is adding up: the area under v, divided by L.
:::step $i = \dfrac1L\int_0^t v\,dt$
$i = \dfrac14\displaystyle\int_0^t 6t^2\,dt$
:::step Integrate: $\int 6t^2 dt = 2t^3$
$i = \dfrac14\times2t^3$
:::step Simplify
$i = 0.5\,t^3$ A
:::answer
$\ans{i = 0.5\,t^3\ \text{A}}$. Check by going back: $L\,di/dt = 4\times1.5t^2 = 6t^2$ ✓.
:::remember **i = i₀ + area/L.**
```

```example A voltage pulse on a lossless inductor
:::given
A $\given{5\ \text{V}}$ pulse lasting $\given{3\ \text{s}}$ is applied to a lossless $\given{2\ \text{H}}$ inductor (initial current 0).
:::find
The current during and after the pulse.
:::idea Push a cart with no friction for 3 s, then let go: it rolls on for ever. So the current stays.
:::step During the pulse, $di/dt = v/L$
$5\div2 = 2.5$ A/s
:::step Current at 3 s (straight-line rise)
$2.5\times3 = 7.5$ A
:::step Same by area: area of the pulse $= 5\times3 = 15$ V·s, divided by $L$
$15\div2 = 7.5$ A
:::step After the pulse $v = 0$, so $di/dt = 0$
$i$ stays at $7.5$ A
:::answer
$\ans{i \text{ rises linearly to } 7.5\ \text{A and then STAYS at } 7.5\ \text{A}}$. It does **not** fall back to zero, and it is **not** a pulse.
:::remember **Lossless coil: current stays after the pulse.**
```

![A 5 V pulse for 3 s across 2 H: the current climbs 2.5 A per second to 7.5 A and then stays there](fig:c1-ind-pulse)

### Standard waveform pairs

Because $v = L\,di/dt$, the voltage graph is $L$ times the **slope graph** of the current graph:

```formula
| Current through L | Voltage across L |
|---|---|
| constant (DC) | zero |
| ramp | constant |
| triangular wave | square wave |
| step (sudden jump) | impulse |
| $I_m\sin\omega t$ | $\omega L I_m\cos\omega t$ (voltage **leads** by 90°, current lags) |
```

And the reverse (voltage given, find current): a constant voltage across an ideal inductor gives a current that **keeps rising in a straight line**, because the area under a flat line keeps growing.

```example Sine current
:::given
$\given{i = 2\sin50t}$ A in a $\given{0.1\ \text{H}}$ inductor.
:::find
$v(t)$.
:::idea The voltage is largest where the current changes fastest: at its zero. So here the voltage runs ahead.
:::step Slope of $i$
$\dfrac{di}{dt} = 2\times50\cos50t = 100\cos50t$ A/s
:::step Multiply by $L$
$v = 0.1\times100\cos50t$
:::step Simplify
$v = 10\cos50t$ V
:::answer
$\ans{v = 10\cos50t\ \text{V}}$: the voltage leads the current by 90° (the opposite of a capacitor). Peak $= \omega LI_m = 50\times0.1\times2 = 10$ V ✓.
:::remember **In L the voltage leads: ωLI_m.**
```

### Identifying an element from its waveforms

Given the $v$ and $i$ graphs of an unknown element, test each rule:

```remember
- Is $v/i$ constant at every instant? ⇒ resistor, $R = v/i$.
- Is $i$ proportional to the **slope** of $v$? ⇒ capacitor, $C = i \big/ \dfrac{dv}{dt}$.
- Is $v$ proportional to the **slope** of $i$? ⇒ inductor, $L = v \big/ \dfrac{di}{dt}$.
```

```example Which element? (graphs)
:::given
$v = 3$ V for $0 < t < 4$ s and 0 afterwards; $i$ rises linearly from 0 to 6 A over 0–4 s and then stays at 6 A.
:::find
The element and its value.
:::idea Ask what the voltage follows. Here: voltage only while the current changes, and none while it stays at 6 A. That is a coil.
:::step Slope of $i$ during 0–4 s
$6\div4 = 1.5$ A/s
:::step Is $v$ proportional to the slope of $i$? $v/(di/dt)$ during 0–4 s
$3\div1.5 = 2$
:::step After 4 s: slope of $i$ is 0 and $v$ is 0
consistent with $v = L\,di/dt$
:::step Capacitor test fails: after 4 s $i = 6$ A while $v$ is flat (slope 0)
a capacitor would need $i = 0$
:::answer
$\ans{\text{an inductor, } L = 2\ \text{H}}$.
:::remember **V steady while i climbs: L. i steady while V climbs: C.**
```

```example Which element? (formulas)
:::given
$\given{v = 10t}$ V and $\given{i = t^2}$ A.
:::find
The element and its value.
:::idea Try each of the three: v/i constant? v over slope of i constant? i over slope of v constant? Only one gives a plain number.
:::step Resistor test: $v/i = 10t/t^2 = 10/t$
not constant ⇒ not R
:::step Inductor test: $di/dt = 2t$, so $v/(di/dt) = 10t/2t$
$= 5$, constant ✓
:::step Capacitor test: $dv/dt = 10$, so $i/(dv/dt) = t^2/10$
not constant ⇒ not C
:::answer
$\ans{\text{an inductor of } 5\ \text{H}}$.
:::remember **The constant ratio names the element.**
```

## The inductor current cannot jump

To change $i$ by a finite amount in zero time, $di/dt$ would be infinite, and so would the voltage $v = L\,di/dt$. In a real circuit voltages are finite, so this cannot happen (a flywheel cannot be brought to a new speed in no time).

```remember
**Rule:** the current through an inductor cannot change instantly:
$$i_L(0^+) = i_L(0^-)$$
as long as the voltages are finite. (Compare: a capacitor's **voltage** cannot jump.)
```

**What voltage source keeps a constant DC current through an ideal inductor?** Once the current is flowing at a steady value, $v = L\,di/dt = 0$: no voltage is needed at all. But to *start* that current from zero instantly, the current must jump from 0 to $I$ at $t = 0$, which needs an infinite $di/dt$ for zero time. The voltage that does this is an **ideal impulse**, $v = L\,I\,\delta(t)$: an infinitely tall, infinitely thin spike whose area is $LI$ volt-seconds (area ÷ $L$ = the jump $I$). After $t = 0$ the voltage is zero.

![To keep a constant current I in an ideal inductor from t = 0, the source must give one voltage impulse of area L times I at t = 0, and zero voltage after that](fig:c1-impulse-start)

In real circuits there is always some resistance or some limit, so the current takes a little time to build up (Chapter 5). The flip side matters too: breaking the current of a coil suddenly (opening a switch) tries to make $di/dt$ huge, so a very large voltage appears across the switch. That is the spark you see when switching off a motor or a relay coil.

## A real coil: resistance plus inductance

A practical coil is made of a long wire, and the wire has resistance $R$. Every turn has both: a little resistance and a little inductance. In a lumped model we collect all the resistance into one $R$ and all the inductance into one ideal $L$, carrying the same current, so they are in **series**. The voltages add:

![A real coil drawn as R in series with an ideal L: v = R i + L di/dt](fig:c1-real-coil)

```formula
$$v = R\,i + L\,\frac{di}{dt}$$
```

```example Voltage across a real coil
:::given
A coil has $\given{R = 4\ \Omega}$ and $\given{L = 0.2\ \text{H}}$. At one instant $\given{i = 5\ \text{A}}$ and rising at $\given{30\ \text{A/s}}$.
:::find
The voltage across the coil at that instant.
:::idea A real coil is a wire (R) and a cart (L) in one. The wire asks for the current now, the cart for its change now.
:::step Resistive part $Ri$
$4\times5 = 20$ V
:::step Inductive part $L\,di/dt$
$0.2\times30 = 6$ V
:::step Add
$20 + 6 = 26$ V
:::answer
$\ans{v = 26\ \text{V}}$. If the current were **falling** at 30 A/s, the inductive part would be $-6$ V and $v = 14$ V.
:::remember **v = Ri + L di/dt.**
```

## Power and energy in an inductor

The power into the inductor is $p = vi$. Put $v = L\,di/dt$:

```formula
$$p = v\,i = L\,i\,\frac{di}{dt}$$
- $p > 0$ while $|i|$ is increasing (energy goes into the magnetic field).
- $p < 0$ while $|i|$ is decreasing (the field gives the energy back).
- $p = 0$ when $i$ is constant (nothing is being stored or returned).
```

```example Power in an inductor
:::given
In a $\given{5\ \text{mH}}$ inductor, $\given{i = 2000t}$ A for $0 < t < 1$ ms.
:::find
$v$ and $p$.
:::idea The current grows evenly, so the voltage is constant. Power = both together, growing like the current.
:::step Slope of $i$
$2000$ A/s
:::step $v = L\,di/dt$
$5\times10^{-3}\times2000 = 10$ V
:::step $p = vi$
$10\times2000t = 20\,000\,t$ W
:::answer
$\ans{v = 10\ \text{V (constant)},\ p = 20\,000\,t\ \text{W}}$: the power grows in a straight line, up to 20 W at 1 ms.
:::remember **p = L · i · di/dt.**
```

**Energy stored.** Add up the power while the current rises from 0 to $I$. Since $p\,dt = L\,i\,\dfrac{di}{dt}\,dt = L\,i\,di$:

$$w = \int_0^I L\,i\,di = L\cdot\frac{I^2}{2} = \tfrac12LI^2$$

The same result as an area. The energy put in during a short time is $v\,i\,dt$, and $v\,dt = d\lambda$ (from $v = d\lambda/dt$). So each small piece of energy is $i\,d\lambda$: a thin horizontal strip on a graph of $\lambda$ against $i$. All the strips together fill the triangle between the line $\lambda = Li$ and the $\lambda$-axis, of area $\tfrac12\Lambda I$, where $\Lambda = LI$ is the final flux linkage.

![On a lambda-i graph, each strip i d-lambda is a small piece of energy; together they fill a triangle of area half Lambda I](fig:c1-ind-energy-area)

```formula
$$w_L = \tfrac12 L i^2 = \frac{\lambda^2}{2L} = \tfrac12\lambda i$$
The energy depends only on the **present current**. It sits in the magnetic field. An ideal inductor never dissipates it; over a full AC cycle the net energy is zero.
```

```example Energy stored
:::given
$\given{L = 3\ \text{H}}$ carrying $\given{4\ \text{A}}$.
:::find
The stored energy, two ways.
:::idea Like a moving cart: ½ · mass · speed². Flux linkage gives the same answer by another door.
:::step $\tfrac12Li^2$: $i^2$
$4^2 = 16$
:::step $\tfrac12\times3\times16$
$24$ J
:::step Flux linkage $\lambda = Li$
$3\times4 = 12$ Wb-turn
:::step $\lambda^2/2L$
$144\div6 = 24$ J
:::answer
$\ans{w = 24\ \text{J}}$ both ways ✓.
:::remember **½Li² = λ²/2L.**
```

### Energy taken by a real coil

For a coil with $R$ and $L$, the energy taken from the source over a time interval is the heat in $R$ plus the **change** in the energy stored in $L$:

```formula
$$w_{abs} = \int i^2R\,dt + \Delta\!\left(\tfrac12 L i^2\right)$$
For a current rising linearly from 0 to $I$ in time $T$: heat in $R$ $= \dfrac{I^2RT}{3}$.
```

Where does $I^2RT/3$ come from? With $i = (I/T)\,t$, $\int_0^T i^2R\,dt = \dfrac{I^2R}{T^2}\cdot\dfrac{T^3}{3} = \dfrac{I^2RT}{3}$: one third of what a steady $I$ would give, because the current spends most of the time below $I$.

```example Energy absorbed by a real coil
:::given
A coil with $\given{R = 3\ \Omega}$ and $\given{L = 1\ \text{H}}$. Its current rises linearly from 0 to $\given{2\ \text{A}}$ in 3 s and then stays at 2 A until 5 s.
:::find
The total energy absorbed from 0 to 5 s.
:::idea Two accounts: what is **stored** depends only on the last current; what is **burnt** depends on the whole story.
:::step Stored at 5 s: $\tfrac12\times1\times2^2$
$2$ J
:::step Heat during the rise, $I^2RT/3$
$\dfrac{4\times3\times3}{3} = 12$ J
:::step Heat during the flat part, $I^2R\times\text{time}$
$4\times3\times2 = 24$ J
:::step Add all
$2 + 12 + 24 = 38$ J
:::answer
$\ans{w = 38\ \text{J}}$: 36 J became heat and 2 J is still stored in the field.
:::remember **Ramp heat: a third of I²RT.**
```

## Inductors in series and in parallel

If the coils do **not** share flux (no magnetic coupling), they combine **exactly like resistors**. The reasons:

- **Series** (same current $i$, so the same $di/dt$): $v = L_1\dfrac{di}{dt} + L_2\dfrac{di}{dt} = (L_1 + L_2)\dfrac{di}{dt}$.
- **Parallel** (same voltage $v$): each current changes at its own rate, $\dfrac{di_k}{dt} = \dfrac{v}{L_k}$, and the total current is the sum, so $\dfrac{di}{dt} = v\left(\dfrac{1}{L_1} + \dfrac{1}{L_2}\right)$.

```formula
- Series: $L_{eq} = L_1 + L_2 + \dots$
- Parallel: $\dfrac{1}{L_{eq}} = \dfrac{1}{L_1} + \dfrac{1}{L_2} + \dots$; for two, $\dfrac{L_1L_2}{L_1+L_2}$
If the coils are magnetically coupled, a mutual term $\pm2M$ must be added (next lesson).
```

```example Series and parallel inductors
:::given
$\given{2\ \text{H}}$ and $\given{3\ \text{H}}$, not coupled.
:::find
$L_{eq}$ in series and in parallel.
:::idea Coils join like resistors: series add, parallel product over sum.
:::step Series
$2 + 3 = 5$ H
:::step Parallel: product over sum
$\dfrac{2\times3}{2+3} = \dfrac{6}{5} = 1.2$ H
:::answer
$\ans{5\ \text{H in series, } 1.2\ \text{H in parallel}}$.
:::remember **L like R. Only C is the other way round.**
```

## DC steady state: C open, L short

Switch on a DC source and wait. In the end nothing in the circuit changes any more: every voltage and current is constant. Then every $dv/dt$ and every $di/dt$ is zero. So every capacitor carries $i = C\times0 = 0$ (**open circuit**), and every inductor has $v = L\times0 = 0$ (**short circuit**). To find the final values, simply remove the capacitors and replace the inductors by wires.

![A 12 V source, 2 ohm, an L in series with 4 ohm, and a C. In DC steady state the C is an open circuit and the L a short: i = 2 A and v_C = 8 V](fig:c1-dc-steady)

```example Final values in a DC circuit
:::given
A $\given{12\ \text{V}}$ source feeds $2\ \Omega$, then a node with two branches to the bottom wire: (1) $L = \given{0.5\ \text{H}}$ in series with $4\ \Omega$; (2) $C = \given{100\ \mu\text{F}}$. (Figure above.)
:::find
The final current, $v_C$, and the energies stored.
:::idea Wait long enough with DC and nothing changes any more: the coil is just a wire, the capacitor just a gap. Redraw and use Ohm's law.
:::step C is open, L is a short: one loop, $12$ V across $2 + 4$
$i = 12\div6 = 2$ A
:::step The capacitor is across the L–4 Ω branch; L has 0 V, so $v_C = $ voltage on 4 Ω
$v_C = 2\times4 = 8$ V
:::step Energy in L: $\tfrac12\times0.5\times2^2$
$1$ J
:::step Energy in C: $\tfrac12\times10^{-4}\times8^2$
$\tfrac12\times10^{-4}\times64 = 3.2\times10^{-3}$ J
:::answer
$\ans{i = 2\ \text{A},\ v_C = 8\ \text{V},\ w_L = 1\ \text{J},\ w_C = 3.2\ \text{mJ}}$.
:::remember **DC at the end: L short, C open.**
```

## Capacitor and inductor side by side (duality)

```formula
| | Capacitor | Inductor |
|---|---|---|
| Stores | charge $q = Cv$ | flux linkage $\lambda = Li$ |
| Rule | $i = C\,dv/dt$ | $v = L\,di/dt$ |
| Integral form | $v = v(0) + \frac1C\int i\,dt$ | $i = i(0) + \frac1L\int v\,dt$ |
| Cannot jump | voltage | current |
| DC steady state | open circuit | short circuit |
| Energy | $\tfrac12Cv^2$ | $\tfrac12Li^2$ |
| On a sine | current leads by 90° | current lags by 90° |
| Series rule | like R in parallel | like R in series |
```

Swap $v \leftrightarrow i$ and $C \leftrightarrow L$ and every capacitor result becomes an inductor result. This is called **duality**, and it halves what you need to remember. (Series and parallel also swap: capacitors in series behave like inductors in parallel.)

## How the exam asks it

```remember
- $v = L\,di/dt$: voltage = $L$ × slope of the current. Current change = area of $v$ ÷ $L$.
- After a voltage pulse, a lossless inductor's current **stays** at its last value.
- DC steady state: L is a short; C is an open.
- A constant current from $t = 0$ in an ideal L needs one voltage impulse $LI\delta(t)$ at the start.
- Energy $\tfrac12Li^2 = \lambda^2/2L$; real coil: heat $\int i^2R\,dt$ + change in $\tfrac12Li^2$.
```

```watchout
- Do not forget $i(0)$ in the integral form.
- A real coil's energy includes the heat in $R$, not only $\tfrac12Li^2$.
- Use the sign of $di/dt$: a falling current gives a negative $L\,di/dt$.
```

**Typical GATE-style question:** *The current in a 2 H inductor rises from 0 to 3 A. The energy stored is (A) 3 J (B) 6 J (C) 9 J (D) 18 J.* $\tfrac12\times2\times3^2 = 9$ J. **Answer: (C).**
