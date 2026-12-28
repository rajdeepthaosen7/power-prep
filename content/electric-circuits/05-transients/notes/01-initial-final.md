## The story of this chapter

Switch on a fan. It does not reach full speed at that instant. It speeds up over a second or two and then runs at a steady speed. Switch it off and it does not stop at once either; it slows down gradually.

Circuits do the same thing. When a switch opens or closes, the circuit has to move from one steady condition (the **old steady state**) to another (the **new steady state**). The short, changing stretch in between is called the **transient** (the word means "passing", "not lasting").

Why is there a changing stretch at all? Because two circuit elements **store energy**:
- a **capacitor** $C$ stores energy in its electric field, $\tfrac12Cv^2$ ($C$ in farad, F; $v$ the voltage across it, in volt),
- an **inductor** $L$ stores energy in its magnetic field, $\tfrac12Li^2$ ($L$ in henry, H; $i$ the current through it, in ampere).

Stored energy, like the speed of the fan, cannot change in zero time. It has to be filled up or drained out, and that takes time. A circuit of resistors only has no stored energy, so it jumps to its new state at once, with no transient.

This chapter has four topics:
1. **This topic:** the values of every voltage and current just before switching, just after switching, and long after. These are the starting point of every transient problem.
2. Circuits with one store (one $C$ or one $L$): the exponential curve and the time constant.
3. Circuits with both $L$ and $C$: oscillation and damping.
4. Switching an AC source onto an $R$–$L$ circuit: the DC offset.

## Three instants we must name

We always take the switch to move at $t = 0$. Three instants matter.

```definition
- $t = 0^-$ ("zero minus"): the instant **just before** the switch moves. The circuit is still in its old steady state.
- $t = 0^+$ ("zero plus"): the instant **just after** the switch moves. The switch is in its new position, but no time has passed for anything to change.
- $t = \infty$: a long time after switching, when the transient has died out and the circuit is in its **new steady state**.
```

$0^-$ and $0^+$ are the same moment on the clock; the only difference is **where the switch is**. The whole question of this topic is: what can change between $0^-$ and $0^+$, and what cannot?

## Why the capacitor voltage cannot jump

**The tank picture.** Think of a capacitor as a water tank, and its voltage as the water level. Water flowing in is the current. The flow can be changed in an instant (open a tap), but the level cannot: to raise the level by even a little in zero time you would need an infinite flow.

**The law says the same.** The current into a capacitor is

$$i_C = C\frac{dv_C}{dt}$$

where $dv_C/dt$ is how fast the voltage is changing (volt per second). Suppose $v_C$ jumped by, say, 5 V in zero time. Then $dv_C/dt$ would be $5/0$, which is infinite, so $i_C$ would be infinite. Real circuits always have some resistance, and a finite voltage pushing through a resistance gives a finite current. So the jump cannot happen.

**The energy says the same.** The stored energy is $\tfrac12Cv_C^2$. If $v_C$ jumped, the energy would change in zero time. Power is energy per unit time, so that would need infinite power. No real source gives infinite power.

![A jump in capacitor voltage would need an infinite current spike; in a real circuit the voltage bends smoothly while the current may jump](fig:ec5-no-jump)

Look at the right half of the picture: the **voltage** is continuous, but the **current** jumped from 0 to a finite value. That is allowed. The capacitor's current can jump; its voltage cannot.

## Why the inductor current cannot jump

**The flywheel picture.** An inductor behaves like a heavy flywheel, or like a heavy column of water moving in a long pipe. The current is the speed. Once it is moving, it wants to keep moving; you cannot stop it or start it in zero time. You can push hard on it at once (a sudden voltage), but its speed changes only gradually.

**The law.** The voltage across an inductor is

$$v_L = L\frac{di_L}{dt}$$

A jump in $i_L$ in zero time means $di_L/dt$ is infinite, so $v_L$ is infinite. Not possible in a real circuit.

**The energy.** $\tfrac12Li_L^2$ cannot change in zero time, for the same reason as before.

So the two elements are mirror images of each other: what is "voltage" for one is "current" for the other.

```formula
| Element | Stored energy | **Cannot jump** at switching | Can jump |
|---|---|---|---|
| Capacitor | $\tfrac12Cv_C^2$ | voltage $v_C$ | current $i_C$ |
| Inductor | $\tfrac12Li_L^2$ | current $i_L$ | voltage $v_L$ |
$$v_C(0^+) = v_C(0^-), \qquad i_L(0^+) = i_L(0^-)$$
Every other voltage and current in the circuit (resistor currents, $i_C$, $v_L$) **may** jump.
```

$v_C$ and $i_L$ are called the **state variables** of the circuit: once you know them at some instant, you know all the stored energy, and together with the sources that fixes everything else.

## What C and L look like at $t = 0^+$

Just after switching, we know $v_C$ and $i_L$ (they kept their old values), but nothing else yet. So we ask: what simple element has a **fixed voltage** but lets **any current** flow? And what simple element has a **fixed current** but allows **any voltage**?

**A capacitor at $0^+$ holding voltage $V_0$.** Its voltage is fixed at $V_0$ for that instant, while its current is whatever the rest of the circuit demands. That is exactly what an ideal **voltage source** does. So: **a charged capacitor at $0^+$ = a voltage source of $V_0$**, with the same polarity as the charge.

**An uncharged capacitor at $0^+$.** This is the same rule with $V_0 = 0$. A "voltage source of 0 V" has zero voltage across it and lets any current through. That is just a **wire**, a **short circuit**.

**An inductor at $0^+$ carrying $I_0$.** Its current is fixed at $I_0$ for that instant, while its voltage can be anything. That is an ideal **current source**. So: **an inductor at $0^+$ = a current source of $I_0$**, in the same direction as the old current.

**An inductor at $0^+$ with no current.** A "current source of 0 A" lets no current through, whatever voltage is across it. That is a break, an **open circuit**.

## What C and L look like at $t = \infty$ (DC)

With DC sources, after a long time nothing in the circuit is changing any more. Every voltage and current is constant. Use the two laws again:

- Capacitor: $v_C$ is constant, so $dv_C/dt = 0$, so $i_C = C\times0 = 0$. A branch that carries zero current whatever voltage is across it is an **open circuit**. (The tank is full; no more water flows in.)
- Inductor: $i_L$ is constant, so $di_L/dt = 0$, so $v_L = L\times0 = 0$. An element with zero voltage whatever current flows is a **short circuit**. (The flywheel turns at a steady speed; no push is needed.)

The same is true at $t = 0^-$ if the circuit had been sitting with the switch in its old position for a long time: the old state is also a DC steady state.

![What a capacitor and an inductor look like just after switching and long after](fig:ec5-lc)

```formula
| Element | At $t = 0^+$ | In DC steady state ($t = 0^-$ after a long time, and $t = \infty$) |
|---|---|---|
| Capacitor, uncharged | **short circuit** | **open circuit** |
| Capacitor, charged to $V_0$ | **voltage source** $V_0$ | **open circuit** |
| Inductor, no current | **open circuit** | **short circuit** |
| Inductor, carrying $I_0$ | **current source** $I_0$ | **short circuit** |
```

```remember
"An uncharged capacitor **starts as a short and ends as an open**. An un-energised inductor **starts as an open and ends as a short**."
In DC steady state: C = open, L = short (always, charged or not).
```

## The three-picture method

Every initial-and-final-value problem is solved by drawing the circuit three times:

1. **Picture at $t = 0^-$** (old switch position, DC steady state): replace every C by an open and every L by a short. Find **only** $v_C(0^-)$ and $i_L(0^-)$.
2. **Picture at $t = 0^+$** (new switch position): replace every C by a voltage source $v_C(0^-)$ and every L by a current source $i_L(0^-)$. Now the circuit has only resistors and sources, so ordinary KVL and KCL give every other voltage and current at $0^+$.
3. **Picture at $t = \infty$** (new switch position, DC steady state): C open, L short again. Find the final values.

Only $v_C$ and $i_L$ are carried from picture 1 to picture 2. Everything else in picture 1 is thrown away, because everything else may jump.

![The three pictures for a capacitor circuit: before, just after and long after the switch opens](fig:ec5-steps-c)

```example A capacitor discharging when the switch opens
The circuit in the figure: a 12 V source, a switch S, a 2 Ω resistor, then a capacitor $C = 50\ \mu$F in parallel with a 6 Ω resistor. S has been closed for a long time and opens at $t = 0$.
:::given
$\given{V = 12\text{ V}}$, series $\given{2\ \Omega}$, $\given{C = 50\ \mu\text{F}}$ in parallel with $\given{6\ \Omega}$; S opens at $t = 0$.
:::find
$\find{v_C(0^+)}$, the capacitor current $\find{i_C(0^+)}$, and the final values.
:::idea Draw three pictures: just before, just after, long after. The capacitor's voltage is the same in the first two, because a tank cannot empty in no time.
:::step Picture (a), $t = 0^-$: C is open, so the source sees $2 + 6$
$8\ \Omega$
:::step Current $= 12/8$
$1.5$ A
:::step $v_C(0^-)$ = voltage on the 6 Ω $= 6\times1.5$
$9$ V
:::step $i_C(0^-)$ (C is open in steady state)
$0$ A
:::step Picture (b), $t = 0^+$: C becomes a 9 V source across the 6 Ω; current in the 6 Ω $= 9/6$
$1.5$ A (the same as before, by chance)
:::step This 1.5 A comes **out** of the capacitor's + plate; taking $i_C$ as current **into** the + plate
$i_C(0^+) = -1.5$ A
:::step $\dfrac{dv_C}{dt}(0^+) = \dfrac{i_C}{C} = \dfrac{-1.5}{50\times10^{-6}}$
$-30\,000$ V/s (the voltage starts to fall)
:::step Picture (c), $t = \infty$: no source is left in the loop
$v_C(\infty) = 0$, all currents $= 0$
:::answer
$\ans{v_C(0^+) = 9\text{ V}}$, $\ans{i_C(0^+) = -1.5\text{ A}}$ (it jumped from 0), and everything ends at 0.
Sense check: the capacitor **voltage** stayed at 9 V across the switching instant; its **current** jumped from 0 to −1.5 A. That is exactly the rule.
:::remember **C: voltage carries over. Its current may jump.**
```

## An inductor when its supply is cut: the "kick"

Now the same idea with an inductor. This example shows something surprising and important.

![The three pictures for an inductor circuit: the inductor becomes a current source the moment the switch opens](fig:ec5-steps-l)

```example The inductor kick
A 12 V source, a switch S, a 3 Ω resistor, then an inductor $L = 2$ H in parallel with a 6 Ω resistor. S has been closed for a long time and opens at $t = 0$. Take $v_L$ as + at the top of the inductor.
:::given
$\given{V = 12\text{ V}}$, series $\given{3\ \Omega}$, $\given{L = 2\text{ H}}$ in parallel with $\given{6\ \Omega}$; S opens at $t = 0$.
:::find
$\find{i_L(0^+)}$, $\find{v_L(0^+)}$ and $\find{di_L/dt}$ at $0^+$.
:::idea The coil's current must go on in the same way, even when the switch cuts its path. It forces itself through the 6 Ω and makes whatever voltage that needs.
:::step Picture (a), $t = 0^-$: L is a short, so it shorts the 6 Ω; the source sees only
$3\ \Omega$
:::step $i_L(0^-) = 12/3$
$4$ A (downwards through L); the 6 Ω carries 0 A
:::step Continuity
$i_L(0^+) = 4$ A
:::step Picture (b): S is open, so the 4 A has only one path: down through L, then **up** through the 6 Ω
$4$ A through the 6 Ω, from bottom to top
:::step Voltage across the 6 Ω $= 4\times6$, with its **bottom** end positive
$24$ V
:::step So the top node is 24 V **below** the bottom wire
$v_L(0^+) = -24$ V
:::step $\dfrac{di_L}{dt}(0^+) = \dfrac{v_L(0^+)}{L} = \dfrac{-24}{2}$
$-12$ A/s
:::answer
$\ans{i_L(0^+) = 4\text{ A}}$, $\ans{v_L(0^+) = -24\text{ V}}$, $\ans{di_L/dt = -12\text{ A/s}}$ (the current starts to fall).
Look at what happened: $v_L$ jumped from 0 to −24 V, **twice the supply voltage**. The current in the 6 Ω jumped from 0 to 4 A.
:::remember **L: current carries over. Its voltage may jump: the spark.**
```

This is the **inductive kick**. The inductor insists on keeping its current, and it raises whatever voltage is needed to push that current through the only path left. A bigger resistor in that path means a bigger voltage. With **no** path at all (a switch simply opening an inductive circuit), the voltage rises until the air across the switch contacts breaks down: that is the spark you see when you pull the plug of a running motor. It is also why relay coils have a diode across them, and how a car's ignition coil makes a spark from a 12 V battery.

## More examples on initial and final values

```example A unit step on series R–L
A unit step voltage (0 before $t = 0$, 1 V after) is applied to a series R–L circuit with zero initial current.
:::given
$\given{v = 1\text{ V}}$ for $t > 0$; $\given{i_L(0^-) = 0}$.
:::find
The voltage across R at $0^+$, and the steady state.
:::idea At the first moment the coil lets nothing through, so the resistor has no voltage and the coil has all of it. Later it is just a wire.
:::step Continuity of the inductor current
$i(0^+) = i(0^-) = 0$
:::step $v_R(0^+) = R\times i(0^+) = R\times0$
$0$ V
:::step KVL at $0^+$: $v_L = 1 - v_R$
$1$ V: the whole step appears across L
:::step Steady state: L is a short, so the current is
$i(\infty) = 1/R$
:::step Then $v_R(\infty)$ and $v_L(\infty)$
$1$ V and $0$ V
:::answer
$\ans{v_R(0^+) = 0}$. Three more facts: the current **cannot oscillate** (oscillation needs both L and C, topic 3); it does **not** fall back to zero (it settles at $1/R$); and the inductor ends up storing $\tfrac12L(1/R)^2$, which is not zero.
:::remember **L: first a gap, at last a wire.**
```

```example Final voltage of a capacitor (a divider)
A 20 V source is connected through a switch and a 10 Ω series resistor to a 10 Ω resistor in parallel with a 20 µF capacitor. The capacitor is uncharged; the switch closes at $t = 0$.
:::given
$\given{V = 20\text{ V}}$, series $\given{10\ \Omega}$, parallel $\given{10\ \Omega}$ and $\given{C = 20\ \mu\text{F}}$; $v_C(0^-) = 0$.
:::find
The source current at $0^+$ and $\find{v_C(\infty)}$.
:::idea At the first moment the empty capacitor is a wire and even shorts the resistor beside it. At the end it is full, a gap, and the two resistors just share the voltage.
:::step $t = 0^+$: the uncharged C is a short; it also shorts the parallel 10 Ω, so the source sees only
$10\ \Omega$
:::step Source current at $0^+$ $= 20/10$
$2$ A (all of it through the capacitor; the parallel 10 Ω has 0 V across it)
:::step $t = \infty$: C is open; the two 10 Ω form a divider
$v_C = 20\times\dfrac{10}{10 + 10}$
:::step Work it out
$20\times0.5 = 10$ V
:::answer
$\ans{i(0^+) = 2\text{ A}}$, $\ans{v_C(\infty) = 10\text{ V}}$. Trap: 20 V forgets the parallel resistor; 0 V is the value at $0^+$, not at $\infty$. (Topic 2 finds how fast it gets there: the time constant is 100 µs.)
:::remember **Empty C: first a wire, at last a gap.**
```

```example Both stores at once (harder)
A 12 A DC current source feeds a top node, and three branches go from that node down to the bottom wire: (1) $R_1 = 3\ \Omega$ in series with an inductor $L$; (2) $R_2 = 1\ \Omega$ in series with a capacitor $C$; (3) a switch K in series with $R_3 = 6\ \Omega$. K has been closed for a long time and opens at $t = 0$. $v_L$ is + on the $R_1$ side.
:::given
$\given{I = 12\text{ A}}$; $\given{R_1 = 3\ \Omega}$ with L; $\given{R_2 = 1\ \Omega}$ with C; K with $\given{R_3 = 6\ \Omega}$.
:::find
$\find{v_L(0^+)}$.
:::idea Each store keeps one thing over the switching: the coil its current, the capacitor its voltage. Find these two before, then draw the picture just after and use KCL and KVL.
:::step $t = 0^-$: C open (branch 2 carries nothing), L short; 12 A splits between 3 Ω and 6 Ω. $i_L = 12\times\dfrac{6}{3 + 6}$
$12\times\dfrac{6}{9} = 8$ A
:::step Node voltage $= 8\times3$
$24$ V
:::step Branch 2 carries no current, so the capacitor has the full node voltage
$v_C(0^-) = 24$ V
:::step $t = 0^+$: K opens. L keeps 8 A; KCL at the node gives the capacitor branch $12 - 8$
$4$ A
:::step Node voltage now $= v_C + 4\times R_2 = 24 + 4\times1$
$28$ V
:::step KVL in branch 1: $v_L = 28 - 8\times R_1 = 28 - 8\times3$
$28 - 24 = 4$ V
:::answer
$\ans{v_L(0^+) = 4\text{ V}}$. Trap: "an inductor is a short in DC, so $v_L = 0$". That was true only **before** switching. At $0^+$ the inductor is a current source, and its voltage can be anything.
:::remember **Before: i_L and v_C. After: everything else.**
```

## Current from voltage, voltage from current: the integral forms

The two element laws can be turned around. If you know the voltage across an inductor, integrate to get its current; if you know the current into a capacitor, integrate to get its voltage. The integral adds up all the change since $t = 0$, so we must add the starting value.

```formula
$$v_L = L\frac{di_L}{dt}\ \Leftrightarrow\ i_L(t) = i_L(0) + \frac1L\int_0^tv_L\,dt$$
$$i_C = C\frac{dv_C}{dt}\ \Leftrightarrow\ v_C(t) = v_C(0) + \frac1C\int_0^ti_C\,dt$$
```

The starting value $i_L(0)$ or $v_C(0)$ is the element's **memory**: it carries the past into the present. This is the continuity rule seen from another side: an integral (an area that keeps adding up) cannot jump unless what is being integrated is infinite.

```example Inductor current from a given voltage
A voltage $v(t) = 12t^2$ V ($t$ in seconds) is applied across a 1 H inductor that carries no current at $t = 0$.
:::given
$\given{v_L = 12t^2\text{ V}}$, $\given{L = 1\text{ H}}$, $\given{i(0) = 0}$.
:::find
$\find{i(t)}$.
:::idea The coil's current is the area under its voltage. For t² the area is t³/3.
:::step Integrate: $\int_0^t12t^2\,dt = 12\times\dfrac{t^3}{3}$
$4t^3$
:::step Divide by $L = 1$ and add $i(0) = 0$
$4t^3$
:::answer
$\ans{i(t) = 4t^3\text{ A}}$. Check by differentiating back: $L\,di/dt = 1\times12t^2$ ✓.
:::remember **i = i₀ + area/L.**
```

## The slopes at $t = 0^+$

Some questions ask not for a value at $0^+$ but for how fast it is changing: $di_L/dt$ or $dv_C/dt$ at $0^+$. The element laws give these directly:

$$\frac{di_L}{dt} = \frac{v_L}{L}, \qquad \frac{dv_C}{dt} = \frac{i_C}{C}$$

So: find $v_L(0^+)$ or $i_C(0^+)$ from the $0^+$ picture (these may have jumped), then divide. We already did this in the two examples above (−30 000 V/s and −12 A/s).

```formula
$$\frac{di_L}{dt}\Big|_{0^+} = \frac{v_L(0^+)}{L}, \qquad \frac{dv_C}{dt}\Big|_{0^+} = \frac{i_C(0^+)}{C}$$
```

```example di/dt at switching
A 10 V DC source is switched onto a series circuit of $R = 2\ \Omega$ and $L = 0.5$ H; there is no current before.
:::given
$\given{V = 10\text{ V}}$, $\given{R = 2\ \Omega}$, $\given{L = 0.5\text{ H}}$, $i(0^-) = 0$.
:::find
$\find{di/dt}$ at $0^+$.
:::idea At the first instant no current flows yet, so the resistor takes nothing and the coil feels the whole 10 V.
:::step $i(0^+) = 0$, so the drop on R
$v_R(0^+) = 2\times0 = 0$
:::step KVL: $v_L(0^+) = 10 - 0$
$10$ V
:::step $\dfrac{di}{dt} = \dfrac{v_L}{L} = \dfrac{10}{0.5}$
$20$ A/s
:::answer
$\ans{20\text{ A/s}}$. In symbols this is $V/L$: at the first instant R plays no part, because no current flows through it yet.
:::remember **Starting slope: V/L.**
```

```example dv/dt of a capacitor at switching
An uncharged 10 µF capacitor in series with 1 kΩ is switched onto 5 V.
:::given
$\given{V = 5\text{ V}}$, $\given{R = 1000\ \Omega}$, $\given{C = 10\ \mu\text{F}}$, $v_C(0^-) = 0$.
:::find
$\find{dv_C/dt}$ at $0^+$.
:::idea The same story turned round: the empty capacitor takes no voltage, so the resistor alone fixes the current, and the current fixes the slope.
:::step $0^+$: C is a short, so $i(0^+) = 5/1000$
$5\times10^{-3}$ A
:::step $\dfrac{dv_C}{dt} = \dfrac{i_C}{C} = \dfrac{5\times10^{-3}}{10\times10^{-6}}$
$500$ V/s
:::answer
$\ans{500\text{ V/s}}$, which is $V/(RC)$ in symbols.
:::remember **Starting slope: V/RC.**
```

### The second derivative

For a second derivative, do not try to read it off a picture. Write the circuit's equation, which holds at **every** instant after switching, and differentiate it.

For series R–L on a DC source $V$: KVL gives $L\dfrac{di}{dt} + Ri = V$ for all $t > 0$. Differentiate both sides ($V$ is constant, so its derivative is 0):

$$L\frac{d^2i}{dt^2} + R\frac{di}{dt} = 0 \quad\Rightarrow\quad \frac{d^2i}{dt^2} = -\frac RL\,\frac{di}{dt}$$

At $0^+$ we already know $di/dt = V/L$, so $d^2i/dt^2 = -\dfrac RL\cdot\dfrac VL = -\dfrac{RV}{L^2}$. The minus sign makes sense: the current starts rising fast, but its rise is already slowing down.

```example Second derivative at 0+
Same circuit as the di/dt example: $V = 10$ V, $R = 2\ \Omega$, $L = 0.5$ H.
:::given
$\given{\dfrac{di}{dt}(0^+) = 20\text{ A/s}}$ (from before).
:::find
$\find{\dfrac{d^2i}{dt^2}}$ at $0^+$.
:::idea As the current grows, the resistor takes more and the coil gets less, so the climb slows down. That slowing is the second derivative, and it is negative.
:::step $R/L = 2/0.5$
$4$ per second
:::step $\dfrac{d^2i}{dt^2} = -\dfrac RL\times\dfrac{di}{dt} = -4\times20$
$-80$ A/s²
:::step Check with $-RV/L^2 = -2\times10/0.25$
$-20/0.25 = -80$ A/s² ✓
:::answer
$\ans{-80\text{ A/s}^2}$.
:::remember **i″ = −(R/L)·i′.**
```

## When the continuity rules break (ideal circuits only)

The rules rest on one assumption: **currents and voltages stay finite**. In an ideal circuit with no resistance in the right place, that can fail:
- An ideal voltage source switched **directly** onto an uncharged capacitor (no resistor). KVL forces $v_C$ to equal the source at once, so $v_C$ **does** jump, and the current is an **impulse** (an infinitely tall, infinitely thin spike carrying a finite charge $C\Delta V$).
- Two ideal capacitors at different voltages joined by an ideal switch. They share charge at once, again by an impulse of current.
- An ideal current source switched so that it must flow through an inductor that had a different current. The inductor current jumps, and its voltage is an impulse.

Real circuits always have some resistance, so these are textbook cases. But exams do ask them, so recognise the pattern: **a loop made only of capacitors and voltage sources**, or **a node fed only by inductors and current sources**.

## How the exam asks it

```remember
- $v_C$ and $i_L$ are continuous: $v_C(0^+) = v_C(0^-)$, $i_L(0^+) = i_L(0^-)$. Everything else may jump.
- At $0^+$: charged C = voltage source; uncharged C = short. L carrying current = current source; L with no current = open.
- DC steady state (at $0^-$ and at $\infty$): C = open, L = short.
- Three-picture method: $0^-$ (find only $v_C$, $i_L$), $0^+$ (sources in place of C and L), $\infty$.
- $di_L/dt(0^+) = v_L(0^+)/L$; $dv_C/dt(0^+) = i_C(0^+)/C$. Second derivative: differentiate the circuit equation.
- Series R–L onto $V$: $di/dt(0^+) = V/L$, $d^2i/dt^2(0^+) = -RV/L^2$.
- Opening an inductive circuit gives a voltage kick that can be many times the supply.
```

```watchout
- Capacitor **current** and inductor **voltage** can jump. Do not carry them from the $0^-$ picture to the $0^+$ picture.
- "L is a short" is true only in DC **steady state**. At $0^+$ an inductor carrying current is a current source, and its voltage can be large.
- In DC steady state, a resistor in series with a capacitor carries no current, so it drops no voltage.
- Keep the direction of the inductor current and the polarity of the capacitor voltage when you replace them by sources.
```

**Typical GATE-style question:** An uncharged capacitor in series with 10 Ω is switched onto 20 V at $t = 0$. The current at $t = 0^+$ is (A) 0 (B) 2 A (C) 20 A (D) infinite. Answer: (B). The uncharged capacitor acts as a short at $0^+$, so $i = 20/10 = 2$ A.
