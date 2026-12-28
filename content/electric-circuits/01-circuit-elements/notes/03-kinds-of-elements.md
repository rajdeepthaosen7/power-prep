## An element is a rule between its voltage and current

What does a circuit "know" about a resistor? Not its colour, its size or its price. The only thing that matters for circuit analysis is **how its voltage and current are related**. A 10 Ω resistor is simply the rule "$v = 10\,i$". Give it a current, the rule tells you the voltage.

So every two-terminal element is fully described by **one rule that connects its voltage $v$ and its current $i$** (the **v–i relation**). Nothing else about it matters.

```formula
| Element | Its rule (v–i relation) |
|---|---|
| Resistor | $v = R\,i$ |
| Capacitor | $i = C\,\dfrac{dv}{dt}$ |
| Inductor | $v = L\,\dfrac{di}{dt}$ |
| Short circuit | $v = 0$ (any current) |
| Open circuit | $i = 0$ (any voltage) |
| Ideal voltage source | $v = V_s$ (any current) |
| Ideal current source | $i = I_s$ (any voltage) |
```

(The capacitor and inductor rules are derived in lessons 5 and 6; for now just read them as rules.)

On a graph with $i$ along the bottom and $v$ up the side, each simple rule is a line. A resistor is a sloping line through the origin. A short circuit is the $i$-axis itself ($v = 0$ whatever $i$ is). An open circuit is the $v$-axis ($i = 0$ whatever $v$ is). An ideal voltage source is a horizontal line; an ideal current source is a vertical line.

![The v-i plane: a resistor is a sloping line through the origin, a short is the i-axis, an open is the v-axis, an ideal voltage source is a horizontal line and an ideal current source a vertical line](fig:c1-vi-plane)

This "rule" view also explains two strange elements that appear in theory and in GATE:

```definition
- **Nullator:** both $v = 0$ **and** $i = 0$, at the same time. (Only one point of the v–i plane: the origin.)
- **Norator:** no rule at all: $v$ and $i$ can be anything. (The whole plane.)
They appear when op-amps are modelled: an ideal op-amp's input behaves like a nullator, its output like a norator.
```

When elements are joined, their rules combine. In **series**, every element carries the **same current** (there is nowhere else for the current to go). In **parallel**, every element has the **same voltage** (they are across the same two points). So if one element in a series string forces $i = 0$, the whole string carries $i = 0$, and you then check what that does to the total voltage.

```example A nullator in series with a resistor
:::given
A nullator ($v_N = 0$, $i_N = 0$) in series with a resistor $R$.
:::find
What the combination behaves like.
:::idea A nullator insists on **both** 0 V and 0 A. In series its zero current holds for the resistor as well, and then the resistor has no voltage.
:::step Series: same current; the nullator forces it
$i = i_N = 0$
:::step Resistor voltage
$v_R = R\times0 = 0$
:::step Total voltage of the combination
$v = v_N + v_R = 0 + 0 = 0$
:::answer
Both $v = 0$ and $i = 0$: the combination is $\ans{\text{a nullator}}$. Not an open circuit (an open allows any voltage) and not a short (a short allows any current).
:::remember **Open: only i = 0. Short: only v = 0. Nullator: both.**
```

## Linear and non-linear elements

Suppose doubling the cause always doubles the effect, and two causes together give the sum of their separate effects. Such a system is called **linear**. A spring that stretches 1 cm for 1 kg stretches 2 cm for 2 kg, and 3 cm for 1 kg + 2 kg: it is linear. An overloaded spring that starts to give way is not.

```definition
An element (or circuit) is **linear** if its v–i rule obeys the **superposition** principle, which has two parts:
1. **Additivity:** if input $x_1$ gives output $y_1$ and $x_2$ gives $y_2$, then $x_1 + x_2$ gives $y_1 + y_2$.
2. **Homogeneity (scaling):** if $x$ gives $y$, then $kx$ gives $ky$ for any constant $k$.
```

### What this means for a resistive element

For an element with a rule $v = f(i)$, homogeneity says $f(ki) = k\,f(i)$. Put $k = 0$: $f(0) = 0$, so the graph must **pass through the origin**. Additivity and homogeneity together then force the graph to be a **straight line**. So:

```formula
A resistive element is **linear** $\iff$ its v–i graph is a **straight line through the origin**: $v = R\,i$.
```

![Three tests: v = 5i doubles exactly (linear); v = 5i + 2 is straight but misses the origin (not linear); v = i squared is a curve (not linear)](fig:c1-linear-test)

```example Is v = 5i + 2 linear?
:::given
An element with $\given{v = 5i + 2}$ ($v$ in volts, $i$ in amperes).
:::find
Whether it is linear.
:::idea Linear means: double the push, double the answer. Just try 1 and then 2. The "+2" is there even without any current and does not double.
:::step Test homogeneity: at $i = 1$
$v = 5\times1 + 2 = 7$ V
:::step Double the current, $i = 2$
$v = 5\times2 + 2 = 12$ V
:::step Linear would need double the voltage
$2\times7 = 14 \ne 12$
:::answer
$\ans{\text{Not linear}}$. The graph is a straight line, but it does not pass through the origin ($v = 2$ V at $i = 0$).
:::remember **Linear: a straight line through the origin.**
```

```watchout
"Straight line" is **not** enough. A linear element's graph must be a straight line **through the origin**. $v = ai + b$ with $b \ne 0$ is non-linear.
```

```example Is v = 3i² linear?
:::given
$\given{v = 3i^2}$.
:::find
Whether it is linear.
:::idea Again test 1 and 2. A square grows four times where a linear one would grow two times.
:::step At $i = 1$
$v = 3\times1 = 3$ V
:::step At $i = 2$
$v = 3\times4 = 12$ V
:::step Linear would need
$2\times3 = 6 \ne 12$
:::answer
$\ans{\text{Not linear}}$: doubling the current makes the voltage four times, not two times.
:::remember **Any square, root or product of i or v: non-linear.**
```

### Why R, L and C are linear

- **Resistor:** $v = Ri$ with a constant $R$. Doubling $i$ doubles $v$; adding currents adds voltages. Linear.
- **Capacitor:** $i = C\,dv/dt$. Differentiation is itself a linear operation: the slope of a sum is the sum of the slopes, $\dfrac{d}{dt}(v_1 + v_2) = \dfrac{dv_1}{dt} + \dfrac{dv_2}{dt}$, and the slope of $k$ times a graph is $k$ times its slope. So the capacitor rule obeys both tests. Linear.
- **Inductor:** $v = L\,di/dt$: same reason. Linear.

These are linear only while $R$, $L$, $C$ stay **constant**. An iron-cored coil whose core saturates has an $L$ that changes with current, and becomes non-linear.

**Non-linear examples:** diode, transistor, thermistor, lamp filament (its resistance rises a lot as it heats), electric arc, iron-cored coil when the core saturates.

### Where do independent sources fit?

An ideal DC source has the rule $v = V_s$ for every current. Its graph is a horizontal line that does **not** pass through the origin, so it fails homogeneity. Yet we call circuits with batteries "linear circuits". The two statements fit together like this: in circuit theory, independent sources are the **inputs** (the "causes", or excitations) of a circuit. They are not counted among its elements. A **linear circuit** means: linear elements (R, L, C, linear dependent sources) driven by independent sources.

```remember
When a question asks "which **elements** are linear", count **R, L and C**. Not the independent source, and not the diode.
```

### Why linearity matters

Superposition, Thevenin, Norton and almost every theorem of Chapter 4 need linearity. For a non-linear element you cannot write one fixed "resistance": its ratio $v/i$ is different at each point of its curve. So Ohm's law with one fixed $R$ cannot be used for it. To solve a circuit with one non-linear element you:

1. write the straight-line equation of the **rest of the circuit** (the **load line**, lesson 8), and
2. solve it together with the non-linear rule, either by algebra (often a quadratic) or graphically (where the two graphs cross).

The resistor lesson (lesson 4) works such examples step by step.

## Bilateral and unilateral elements

Turn a tap the other way and water flows the other way, just as easily. A one-way valve (like the valves in your heart) lets water pass in one direction only.

```definition
An element is **bilateral** if it behaves the same for current in either direction: reversing $v$ simply reverses $i$, with the same size. Otherwise it is **unilateral**.
- R, L, C are bilateral.
- A diode is **unilateral**: it conducts one way only, like a one-way valve.
```

In graph terms: a bilateral element's v–i curve looks the same after turning it half a turn about the origin. If the point $(i, v)$ is on it, so is $(-i, -v)$.

![v = i cubed is non-linear but bilateral (same shape both ways); a diode conducts one way only and is unilateral](fig:c1-bilateral)

```example Non-linear but bilateral
:::given
An element with $\given{v = i^3}$.
:::find
Is it linear? Is it bilateral?
:::idea Two different questions. Linear: does double give double? Bilateral: does it act the same when the current is turned round?
:::step Linearity: at $i = 1$, $v = 1$; at $i = 2$
$v = 8$, not $2$ ⇒ not linear
:::step Bilateral: reverse the current, $i = -2$
$v = (-2)^3 = -8$
:::step Compare with $i = +2$
$v = +8$: same size, opposite sign
:::answer
$\ans{\text{non-linear and bilateral}}$. A lamp filament is another example: its resistance changes with heat, but it glows the same for either direction of current.
:::remember **Bilateral: v(−i) = −v(i).**
```

```remember
Linearity and bilaterality are two **separate** properties. A non-linear element can still be bilateral. R, L, C: linear **and** bilateral. Diode: non-linear **and** unilateral.
```

## Active and passive elements

A water wheel can only use the water's energy; it cannot push water round the loop by itself. A pump can. Elements divide in the same way.

```definition
- A **passive** element can never give out more energy than it has taken in. The total energy it has absorbed since the beginning,
$$w(t) = \int_{-\infty}^{t} p\,dt,$$
is **never negative**, at any time $t$.
- An **active** element can deliver net energy to the circuit for an unlimited time: batteries, generators, and the dependent sources used to model transistors and op-amps.
```

```example A negative resistance is active
:::given
Two elements: A has $v = 4i$; B has $v = -2i$ (both with the passive sign convention).
:::find
Which is passive and which is active?
:::idea Passive elements only take energy (or give back what they took). So look at the sign of p = vi, whichever way the current runs.
:::step A: absorbed power $p = vi$
$p = 4i\times i = 4i^2$
:::step $i^2$ is never negative, so
$p_A \ge 0$ at every instant ⇒ total absorbed energy never negative
:::step B: absorbed power
$p = -2i\times i = -2i^2$
:::step So
$p_B \le 0$: B delivers power whenever any current flows
:::answer
A is $\ans{\text{passive}}$ (a 4 Ω resistor). B is $\ans{\text{active}}$: a "negative resistance" keeps pushing out energy, which only an electronic circuit with its own power supply can do.
:::remember **Slope of the v-i line positive: takes. Negative: gives.**
```

R, L and C are all passive. But they are passive in **different ways**:

```formula
| Element | What it does with energy |
|---|---|
| Resistor | **dissipates** it (turns it into heat). It never gives anything back. |
| Capacitor | **stores** it in the electric field. It can give it back, but only what it stored. |
| Inductor | **stores** it in the magnetic field. It can give it back, but only what it stored. |
```

![Resistor: energy goes in and comes out as heat, never back. Capacitor and inductor: energy goes in and can come out again](fig:c1-energy-ways)

### Why an ideal L or C takes nothing over a full AC cycle

The stored energy of a capacitor depends only on its present voltage ($\tfrac12Cv^2$, derived in lesson 5), and that of an inductor only on its present current ($\tfrac12Li^2$, lesson 6). After one full AC cycle the voltage and current are back to exactly where they started. So the stored energy is back to its starting value, and the **net** energy taken over the cycle is zero.

You can see the same thing in the power. During one quarter-cycle the capacitor (or inductor) charges up: $p > 0$. In the next quarter-cycle it gives the energy back: $p < 0$. The positive and negative areas under the $p$ curve are equal. A resistor is different: $p = i^2R$ is never negative, so its area only grows.

![On AC, the power of a capacitor or inductor swings positive and negative with equal areas (net zero per cycle), while a resistor's power i squared R is never negative](fig:c1-store-cycle)

```remember
- A pure (ideal) inductor or capacitor **never dissipates** energy: it only stores and returns it. Net energy over a full AC cycle $= 0$.
- A conductor or a real resistor always dissipates.
- An ideal diode neither dissipates nor stores: when ON its $v = 0$, when OFF its $i = 0$, so $p = vi = 0$.
```

## Other ways to classify elements

```formula
| Property | Meaning | Examples |
|---|---|---|
| **Lumped vs distributed** | Lumped: the element sits at one point. Distributed: spread over a length. | R, L, C are lumped; a long transmission line is distributed. |
| **Time-invariant vs time-varying** | Does the element's value change with time? | A fixed 10 Ω resistor is time-invariant; $R(t) = 2 + \sin t$ is time-varying. |
| **With memory vs memoryless** | Does today's $v$ depend on past $i$? | R is memoryless; L and C have memory (they "remember" the stored energy). |
```

Why do L and C have memory? A capacitor's voltage is the total charge it has collected, divided by $C$, and that charge is the area under **all** the past current. So its voltage now depends on the whole history of its current. The inductor is the same with current and voltage swapped. A resistor's voltage depends only on its current at this very instant.

## Summary of this lesson

```remember
- An element = one v–i rule. Series ⇒ same current; parallel ⇒ same voltage.
- Linear ⇔ superposition (additivity + homogeneity) ⇔ a straight line **through the origin**.
- R, L, C (constant values) are linear, because differentiation is linear.
- Non-linear elements can be bilateral. Linearity and bilaterality are separate.
- Passive: total absorbed energy never negative. R dissipates; L and C only store (net zero energy per AC cycle).
- In "which elements are linear" questions, count R, L, C (not sources, not diodes).
- Nullator: $v = 0$ and $i = 0$. Norator: anything.
```

## How the exam asks it

```watchout
- $v = ai + b$ with $b \ne 0$ is **not** linear, although its graph is straight.
- A non-linear network still can be bilateral; it can never obey superposition or homogeneity.
- "Never dissipates, only stores" means a **pure** capacitor or inductor, not a resistor, conductor or diode.
```

**Typical GATE-style question:** *A device has $v = 3i + 2$. It is (A) linear (B) non-linear, since the line does not pass through the origin (C) time-varying (D) active and linear.* At $i = 1$, $v = 5$; at $i = 2$, $v = 8$, not 10. **Answer: (B).**
