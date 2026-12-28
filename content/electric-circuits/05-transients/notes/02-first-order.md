## One store, one shape

In topic 1 we found the values just after switching ($t = 0^+$) and long after ($t = \infty$). Now we ask the question in between: **how** does the circuit travel from the first to the second, and how long does it take?

Start with the simplest case: a circuit with **one** energy store, either one capacitor or one inductor, together with any number of resistors and DC sources. When we write its equation we get a **first-order differential equation**: one that contains the first derivative ($dv/dt$ or $di/dt$) but no second derivative. That is why these are called **first-order circuits**.

We will find that every voltage and current in such a circuit follows the **same simple curve**: an exponential that runs from its starting value to its final value, quickly at first and then more and more slowly. Think of a hot cup of tea cooling down in a room. It cools fast while it is very hot, then slower and slower as it gets near room temperature. The rate of cooling is proportional to how far it still has to go. Exactly this law governs a first-order circuit.

## Charging a capacitor: writing the equation

![Series RC and series RL circuits switched onto a DC source, with the KVL equation of each](fig:ec5-first-order-circuits)

Take picture (a). A DC source $V$ (volt) is switched at $t = 0$ onto a resistor $R$ (ohm) in series with an uncharged capacitor $C$ (farad). Let $i$ be the loop current and $v_C$ the capacitor voltage.

**KVL** around the loop: the source voltage equals the drop on R plus the drop on C:

$$V = Ri + v_C$$

The same current $i$ flows into the capacitor, so $i = C\,\dfrac{dv_C}{dt}$. Put this in:

$$V = RC\frac{dv_C}{dt} + v_C$$

This is the equation of the circuit. It holds at every instant after $t = 0$. The starting condition comes from topic 1: the capacitor was uncharged, so $v_C(0^+) = v_C(0^-) = 0$.

## Solving it, step by step

1. **Read the equation as a rate.** Rearranged, it says
$$\frac{dv_C}{dt} = \frac{V - v_C}{RC}$$
The speed of charging is proportional to the **gap** $V - v_C$ that is still left. When the capacitor is empty, the gap is $V$ and the speed is greatest. As it fills, the gap shrinks and so does the speed. (Just like the tea.)

2. **Separate the variables.** Put everything with $v_C$ on the left and everything with $t$ on the right:
$$\frac{dv_C}{V - v_C} = \frac{dt}{RC}$$

3. **Integrate both sides.** The integral of $\dfrac{dx}{V - x}$ is $-\ln(V - x)$. So
$$-\ln(V - v_C) = \frac{t}{RC} + K$$
where $K$ is a constant of integration.

4. **Remove the logarithm.** Multiply by $-1$ and take $e$ to the power of both sides:
$$V - v_C = A\,e^{-t/RC}$$
where $A = e^{-K}$ is just another constant.

5. **Use the starting value.** At $t = 0$, $v_C = 0$ and $e^0 = 1$, so $V - 0 = A$, giving $A = V$.

6. **Result.** $V - v_C = Ve^{-t/RC}$, so $v_C = V - Ve^{-t/RC}$.

The current follows by differentiating: $i = C\dfrac{dv_C}{dt} = C\cdot V\cdot\dfrac{1}{RC}e^{-t/RC} = \dfrac VRe^{-t/RC}$. And the resistor voltage is $v_R = Ri = Ve^{-t/RC}$.

```formula
**RC charging** (uncharged C switched onto $V$ through $R$):
$$v_C(t) = V\left(1 - e^{-t/\tau}\right), \qquad i(t) = \frac VR\,e^{-t/\tau}, \qquad v_R(t) = V\,e^{-t/\tau}, \qquad \tau = RC$$
```

Check both ends: at $t = 0$, $v_C = V(1 - 1) = 0$ and $i = V/R$ (the capacitor acts as a short, as topic 1 said). At $t = \infty$, $e^{-\infty} = 0$, so $v_C = V$ and $i = 0$ (the capacitor acts as an open). Both agree with topic 1.

## What the time constant τ means

The product $RC$ appears everywhere, so we give it a name: the **time constant** $\tau$ (Greek "tau"). Its unit is the second: ohm × farad = (volt/ampere) × (coulomb/volt) = coulomb/ampere = second. For example, $R = 1$ kΩ and $C = 1$ µF give $\tau = 10^3\times10^{-6} = 10^{-3}$ s = 1 ms.

**Meaning 1: how far it has got after each τ.** Put $t = \tau$ in the formula: $v_C = V(1 - e^{-1}) = V(1 - 0.368) = 0.632V$. After one time constant the capacitor has covered **63.2 %** of the journey, and the current has fallen to **36.8 %** of its starting value. Each further τ covers 63.2 % of whatever gap is left:

| Time | $1 - e^{-t/\tau}$ (fraction of the journey done) | $e^{-t/\tau}$ (fraction left) |
|---|---|---|
| $\tau$ | 63.2 % | 36.8 % |
| $2\tau$ | 86.5 % | 13.5 % |
| $3\tau$ | 95.0 % | 5.0 % |
| $4\tau$ | 98.2 % | 1.8 % |
| $5\tau$ | 99.3 % | 0.7 % |

Mathematically the exponential never quite reaches the end. In practice, after **5τ** less than 1 % is left, so engineers say the transient is **over after 5τ**.

![Charging a capacitor: the voltage rises and the current falls with the same time constant](fig:ec5-rc)

**Meaning 2: the starting slope.** At $t = 0$ the voltage rises at the rate $dv_C/dt = i(0)/C = \dfrac{V/R}{C} = \dfrac{V}{RC}$. If it **kept** this starting speed, it would reach the final value $V$ in a time of $V \div \dfrac{V}{RC} = RC = \tau$. So τ is the time the transient would take if it never slowed down. (We will see this as the orange line in a later picture.)

**Meaning 3: why bigger R or bigger C means slower.** A bigger $R$ lets less current through, so the "tank" fills more slowly. A bigger $C$ is a bigger tank, so it needs more charge to reach the same level. Both stretch the time.

```example Charging numbers
A 10 V source charges an uncharged 5 µF capacitor through 2 kΩ.
:::given
$\given{V = 10\text{ V}}$, $\given{R = 2000\ \Omega}$, $\given{C = 5\ \mu\text{F}}$.
:::find
$\find{\tau}$, the starting current, $v_C$ at 10 ms and at 50 ms.
:::idea The fuller the tank, the slower it fills. In one τ it does 63% of the way that is left, after five it is as good as full.
:::step $\tau = RC = 2000\times5\times10^{-6}$
$10\,000\times10^{-6} = 0.01$ s $= 10$ ms
:::step Starting current $= V/R = 10/2000$
$5$ mA
:::step $v_C(10\text{ ms})$: this is $t = \tau$, so $10\times(1 - e^{-1}) = 10\times0.632$
$6.32$ V
:::step $v_C(50\text{ ms})$: this is $t = 5\tau$, so $10\times(1 - e^{-5}) = 10\times0.993$
$9.93$ V
:::answer
$\ans{\tau = 10\text{ ms}}$, $\ans{i(0) = 5\text{ mA}}$, $\ans{6.32\text{ V}}$ and $\ans{9.93\text{ V}}$. Sense check: after 5τ it is "practically full" ✓.
:::remember **τ = RC. 1τ: 63%, 3τ: 95%, 5τ: 99%.**
```

## Discharging a capacitor

Now a capacitor charged to $V_0$ is connected across a resistor $R$, with no source. KVL: $Ri + v_C = 0$, with $i = C\,dv_C/dt$:

$$RC\frac{dv_C}{dt} + v_C = 0$$

The same steps (with "gap" $= v_C - 0$) give $v_C = V_0e^{-t/RC}$. The voltage simply decays from $V_0$ to 0 with the same τ = RC. This is the curve of the first example in topic 1, where the 9 V capacitor discharged into the 6 Ω.

```formula
**RC discharging** (C at $V_0$ across $R$): $\qquad v_C(t) = V_0\,e^{-t/RC}$
```

## The RL circuit

Take picture (b) of the same figure: $V$ switched onto $R$ in series with an inductor $L$ (henry) that carries no current at first.

**KVL:** $V = Ri + v_L$, and $v_L = L\,\dfrac{di}{dt}$, so

$$V = L\frac{di}{dt} + Ri \quad\Rightarrow\quad \frac{L}{R}\frac{di}{dt} + i = \frac VR$$

This has exactly the shape of the RC equation: (something) × (derivative) + (the unknown) = (its final value). In the RC equation the "something" was $RC$; here it is $L/R$. So the solution has the same shape, with $V/R$ as the final current and $\tau = L/R$. Starting from $i(0^+) = 0$:

```formula
**RL energising** (no initial current, switched onto $V$):
$$i(t) = \frac VR\left(1 - e^{-t/\tau}\right), \qquad v_L(t) = V\,e^{-t/\tau}, \qquad v_R(t) = V\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac LR$$
```

![RL circuit switched onto a DC source: the current rises while the inductor voltage falls](fig:ec5-rl-curves)

Unit check: henry/ohm = (volt·second/ampere) ÷ (volt/ampere) = second ✓.

**Why $L/R$ and not $LR$?** This puzzles many students, because in RC a bigger $R$ makes things slower, but in RL a bigger $R$ makes things **faster**. Use the starting slope. At $t = 0$ the current is zero, so there is no drop on R and the whole $V$ sits on L: the current starts rising at $di/dt = V/L$, whatever R is. The target is $V/R$. At the starting speed, the time to reach the target is
$$\frac{V/R}{V/L} = \frac LR$$
A bigger R gives a **smaller target**, reached sooner at the same starting speed. A bigger L gives a slower start (more inertia, like a heavier flywheel). So $\tau = L/R$.

```example Current build-up in an RL circuit
A 12 V source is switched onto $R = 4\ \Omega$ in series with $L = 2$ H.
:::given
$\given{V = 12\text{ V}}$, $\given{R = 4\ \Omega}$, $\given{L = 2\text{ H}}$, $i(0^-) = 0$.
:::find
$\find{\tau}$, the final current, and $i$ and $v_L$ at $t = 1$ s.
:::idea A heavy cart picks up speed: quickly at first, then towards its final speed. The final value is where the coil is just a wire.
:::step $\tau = L/R = 2/4$
$0.5$ s
:::step Final current $= V/R = 12/4$
$3$ A
:::step $t/\tau = 1/0.5$
$2$
:::step $e^{-2}$
$0.135$
:::step $i(1\text{ s}) = 3\times(1 - 0.135) = 3\times0.865$
$2.59$ A
:::step $v_L(1\text{ s}) = 12\times0.135$
$1.62$ V
:::answer
$\ans{\tau = 0.5\text{ s}}$, $\ans{i(1\text{ s}) = 2.59\text{ A}}$, $\ans{v_L = 1.62\text{ V}}$. KVL check: $4\times2.59 + 1.62 = 10.36 + 1.62 = 11.98 \approx 12$ V ✓.
:::remember **τ = L/R: large R is quicker.**
```

## One formula for every first-order circuit

Real circuits have more than one resistor, and sometimes several sources. Here is why the same simple curve still works, and what replaces $V$, $R$ and the starting value.

**Step 1: shrink the rest of the circuit.** Look at the circuit from the two terminals of the single capacitor. Everything else (resistors and DC sources) is a linear circuit, so by **Thevenin's theorem** it can be replaced by one source $V_{th}$ in series with one resistance $R_{th}$. Now the circuit is just a simple series RC, and its equation is

$$R_{th}C\frac{dv_C}{dt} + v_C = V_{th}$$

**Step 2: solve it in general.** Write $x$ for the unknown, $x_\infty$ for its final value and $\tau = R_{th}C$. The equation says $\tau\dfrac{dx}{dt} = -(x - x_\infty)$: the speed is proportional to the gap $x - x_\infty$, with a minus sign because the gap shrinks. Call the gap $y = x - x_\infty$. Since $x_\infty$ is constant, $dy/dt = dx/dt$, so $\tau\dfrac{dy}{dt} = -y$. The same steps as before give $y = y(0^+)\,e^{-t/\tau}$. Putting back $y = x - x_\infty$:

$$x(t) - x_\infty = \left[x(0^+) - x_\infty\right]e^{-t/\tau}$$

In words: **the gap to the final value shrinks exponentially.** Compare with the charging formula: there $x(0^+) = 0$ and $x_\infty = V$, which gives $V - Ve^{-t/\tau}$ ✓.

For an inductor, use **Norton's theorem** instead (a current source $I_N$ in parallel with $R_{th}$). KCL gives $\dfrac{L}{R_{th}}\dfrac{di_L}{dt} + i_L = I_N$: the same form with $\tau = L/R_{th}$.

**Step 3: every other quantity follows the same curve.** At every instant, the capacitor acts like a voltage source of value $v_C(t)$ (topic 1). By superposition, any other current or voltage in the circuit is (a constant from the DC sources) + (a fixed number) × $v_C(t)$. So it is also "constant + exponential" with the **same τ**. It has its own starting and final values, but the same time constant.

```formula
**The universal first-order formula** (any current or voltage $x$ in a circuit with one C or one L and DC sources):
$$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right]e^{-t/\tau}$$
$$\tau = R_{th}C \quad\text{or}\quad \tau = \frac{L}{R_{th}}$$
$R_{th}$ = resistance seen from the terminals of the C or L, with all independent sources switched off.
```

![Any first-order quantity moves from x(0+) to x(∞); the tangent at the start reaches the final value in exactly one τ](fig:ec5-universal)

So every first-order problem comes down to finding **three numbers**:
1. $x(0^+)$ from the $0^+$ picture of topic 1,
2. $x(\infty)$ from the $\infty$ picture,
3. $\tau$ from $R_{th}$.

```watchout
For a quantity that is **not** $v_C$ or $i_L$ (a resistor current, $i_C$, $v_L$), use its value at $0^+$, not at $0^-$. Those quantities can jump at switching, and the exponential starts from the value **after** the jump.
```

```example Finishing the inductor kick from topic 1
In topic 1 (the inductor kick), $L = 2$ H carried 4 A and, after the switch opened, discharged through the 6 Ω alone. We found $v_L(0^+) = -24$ V.
:::given
$\given{i_L(0^+) = 4\text{ A}}$, $\given{v_L(0^+) = -24\text{ V}}$, $L = 2$ H, only the 6 Ω left in the loop.
:::find
$\find{i_L(t)}$ and $\find{v_L(t)}$.
:::idea With no source left everything dies out to 0, and all things in the circuit with the same τ.
:::step Final values: no source left
$i_L(\infty) = 0$, $v_L(\infty) = 0$
:::step $R_{th}$ seen by L (the switch is open, so the 3 Ω is cut off)
$6\ \Omega$
:::step $\tau = L/R_{th} = 2/6$
$1/3$ s
:::step $i_L(t) = 0 + (4 - 0)e^{-t/(1/3)}$
$4e^{-3t}$ A
:::step $v_L(t) = 0 + (-24 - 0)e^{-3t}$
$-24e^{-3t}$ V
:::answer
$\ans{i_L = 4e^{-3t}\text{ A}}$, $\ans{v_L = -24e^{-3t}\text{ V}}$. Check: $L\,di_L/dt = 2\times(-12e^{-3t}) = -24e^{-3t}$ ✓. And $v_L$ started from its $0^+$ value −24 V, **not** from its $0^-$ value 0.
:::remember **Only start, end and τ are needed.**
```

## Finding τ: the resistance seen by C or L

$R_{th}$ is found exactly as in Thevenin's theorem (Chapter 4):
1. Take the C (or L) out, leaving two open terminals.
2. Switch off every **independent** source: a voltage source becomes a **wire** (0 V), a current source becomes a **break** (0 A).
3. Use the circuit in its **new** switch position (after $t = 0$).
4. Find the resistance between the two terminals.

![Finding the resistance seen by the capacitor: take C out, switch the source off, look in from C's terminals](fig:ec5-rth)

```example The time constant of the divider circuit
The circuit of the figure (the "final voltage of a capacitor" example of topic 1): 20 V, a series 10 Ω, then 10 Ω in parallel with 20 µF; C uncharged; the switch closes at $t = 0$.
:::given
$\given{v_C(0^+) = 0}$ and $\given{v_C(\infty) = 10\text{ V}}$ (from topic 1); $\given{C = 20\ \mu\text{F}}$.
:::find
$\find{\tau}$ and $\find{v_C(t)}$.
:::idea τ belongs to what the **capacitor** sees, not the source. With the source shorted, both resistors lie across it, side by side.
:::step Source off (a wire): the two 10 Ω are both across C's terminals, so they are in parallel. $R_{th} = \dfrac{10\times10}{10 + 10}$
$100/20 = 5\ \Omega$
:::step $\tau = R_{th}C = 5\times20\times10^{-6}$
$100\times10^{-6}$ s $= 100\ \mu$s
:::step Universal formula: $v_C = 10 + (0 - 10)e^{-t/\tau}$
$10\left(1 - e^{-t/100\,\mu\text{s}}\right)$ V
:::answer
$\ans{\tau = 100\ \mu\text{s}}$, $\ans{v_C(t) = 10(1 - e^{-t/100\,\mu s})\text{ V}}$. Trap: taking only the series 10 Ω gives 200 µs. The parallel 10 Ω also drains the capacitor, so it counts.
:::remember **R in τ: seen from C, sources off.**
```

```example Resistance seen by an inductor
A 1 H inductor; looking into the circuit from its terminals (sources switched off), you see a 1 Ω resistor in series with two 1 Ω resistors in parallel.
:::given
$\given{L = 1\text{ H}}$; $R_{th} = 1 + (1 \parallel 1)$.
:::find
$\find{\tau}$.
:::idea Stand at the coil and look in: one resistor, then two side by side.
:::step $1 \parallel 1 = \dfrac{1\times1}{1 + 1}$
$0.5\ \Omega$
:::step Add the series 1 Ω
$R_{th} = 1.5\ \Omega$
:::step $\tau = L/R_{th} = 1/1.5$
$0.67$ s
:::answer
$\ans{\tau = 2/3\text{ s}}$.
:::remember **τ = L/R_Th.**
```

**Several inductors or several capacitors.** If after switching there are several inductors that can be combined into one (series or parallel), combine them first. Inductors combine **like resistors** (series add; parallel: product over sum). Capacitors combine the **opposite** way (parallel add; series: product over sum). Then it is still one store, and still first order.

```example Combining inductors
A DC current source feeds a network of inductors and resistors. After the switch closes, and with the current source switched off (a break), what is left is one loop: 1 Ω, 1 H, 2 Ω, 1 H, and then two 2 H inductors in parallel. Find τ.
:::given
Resistors $\given{1\ \Omega}$ and $\given{2\ \Omega}$; inductors $\given{1\text{ H}}$, $\given{1\text{ H}}$ and $\given{2\text{ H} \parallel 2\text{ H}}$, all in one loop.
:::find
$\find{\tau}$.
:::idea In one loop there is one τ. First join the coils to one L, the resistors to one R.
:::step Two parallel 2 H: $\dfrac{2\times2}{2 + 2}$
$1$ H
:::step Total inductance in series $= 1 + 1 + 1$
$3$ H
:::step Total resistance in series $= 1 + 2$
$3\ \Omega$
:::step $\tau = L/R = 3/3$
$1$ s
:::answer
$\ans{\tau = 1\text{ s}}$. Trap: adding the two parallel inductors as $2 + 2 = 4$ H gives 6/3 = 2 s.
:::remember **Coils join like resistors.**
```

## Switching between two sources

```example A switch moves a capacitor from one source to another
A capacitor C, with a resistor R in series, is connected to a source $V_1$ for a long time. At $t = 0$ a switch moves this R–C branch to a second source $V_2$, which has its own series resistor R.
:::given
$\given{v_C(0^-) = V_1}$ (fully charged by the first source); new circuit: $V_2$, R, R, C in one loop.
:::find
$\find{v_C(t)}$.
:::idea The capacitor starts from the old voltage and goes to the new one, the gap shrinking with τ.
:::step Before: steady state, C charged to
$v_C(0^-) = V_1$
:::step Continuity
$v_C(0^+) = V_1$
:::step Final: C charges to the new source
$v_C(\infty) = V_2$
:::step Resistance seen by C (V₂ off): two R in series
$R_{th} = 2R$, so $\tau = 2RC$
:::step Universal formula
$v_C = V_2 + (V_1 - V_2)e^{-t/2RC}$
:::step Rearranged
$v_C = (V_2 - V_1)\left(1 - e^{-t/2RC}\right) + V_1$
:::answer
$\ans{v_C(t) = (V_2 - V_1)(1 - e^{-t/2RC}) + V_1}$. Check both ends: $t = 0$ gives $V_1$ ✓, $t = \infty$ gives $V_2$ ✓. If only one R were in the path, τ would be $RC$.
:::remember **v = end + (start − end)e^(−t/τ).**
```

## How long to reach a given value?

Sometimes the question is turned around: how long until $x$ reaches some value? Take the universal formula and solve for $t$:

$$\frac{x(t) - x(\infty)}{x(0^+) - x(\infty)} = e^{-t/\tau} \quad\Rightarrow\quad t = \tau\ln\frac{x(0^+) - x(\infty)}{x(t) - x(\infty)}$$

In words: $t = \tau\times\ln(\text{starting gap} \div \text{gap at that moment})$.

```formula
$$t = \tau\ln\frac{x(0^+) - x(\infty)}{x(t) - x(\infty)}$$
To reach 50 %: $t = 0.69\tau$. To reach 90 %: $t = 2.3\tau$. To reach 99 %: $t = 4.6\tau$.
```

```example Time to 90 %
How long does the capacitor of the "charging numbers" example ($\tau = 10$ ms, $V = 10$ V) take to reach 9 V?
:::given
$\given{\tau = 10\text{ ms}}$, $\given{v_C(0^+) = 0}$, $\given{v_C(\infty) = 10\text{ V}}$.
:::find
$\find{t}$ when $v_C = 9$ V.
:::idea Ask how much of the gap is still open: from 10 V down to 1 V, that is a tenth. The time for this is τ · ln 10.
:::step Starting gap $= 0 - 10$
$-10$ V
:::step Gap at that moment $= 9 - 10$
$-1$ V
:::step Ratio of the gaps
$10$
:::step $t = \tau\ln10 = 10\times2.303$
$23$ ms
:::answer
$\ans{t \approx 23\text{ ms}}$ (about 2.3τ). Sense check: between τ (63 %) and 3τ (95 %) ✓.
:::remember **t = τ ln(gap at start ÷ gap now). To 90%: 2.3τ.**
```

## Energy: charging a capacitor always wastes half

Charge an uncharged capacitor from a DC source $V$ through a resistor $R$ until it is full.

**Way 1: count the charge.** The capacitor ends with charge $Q = CV$ (coulomb). All of it came out of the source, and the source pushed every coulomb through the same voltage $V$. So the source gave energy $Q\times V = CV^2$. The capacitor stores only $\tfrac12CV^2$. The other $\tfrac12CV^2$ was turned into heat in the resistor.

**Way 2: add up the heat.** Heat in $R$ $= \int_0^\infty i^2R\,dt$, with $i = \dfrac VRe^{-t/\tau}$:
$$\int_0^\infty \frac{V^2}{R^2}e^{-2t/\tau}R\,dt = \frac{V^2}{R}\cdot\frac{\tau}{2} = \frac{V^2}{R}\cdot\frac{RC}{2} = \frac12CV^2$$
The $R$ cancels. A small resistor gives a big current for a short time; a big resistor gives a small current for a long time; the heat is the same.

```remember
Charging a capacitor from a DC source through **any** resistance: source gives $CV^2$, capacitor stores $\tfrac12CV^2$, resistor wastes $\tfrac12CV^2$. The charging efficiency is always **50 %**, whatever $R$ is.
```

```example Energy bookkeeping
A 10 µF capacitor is charged from a 100 V battery through a resistor.
:::given
$\given{C = 10\ \mu\text{F}}$, $\given{V = 100\text{ V}}$.
:::find
Energy from the source, stored, and lost.
:::idea The battery pays the full 100 V for each coulomb, the capacitor keeps on average half of it.
:::step $Q = CV = 10\times10^{-6}\times100$
$10^{-3}$ C
:::step Source energy $= QV = 10^{-3}\times100$
$0.1$ J
:::step Stored $= \tfrac12CV^2 = 0.5\times10^{-5}\times10^4$
$0.05$ J
:::step Lost $= 0.1 - 0.05$
$0.05$ J
:::answer
$\ans{0.1\text{ J}}$ given, $\ans{0.05\text{ J}}$ stored, $\ans{0.05\text{ J}}$ lost as heat.
:::remember **Half stored, half lost, for any R.**
```

## How the exam asks it

```remember
- First order = one C or one L (after combining). Every quantity: $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$.
- $\tau = R_{th}C$ or $L/R_{th}$; $R_{th}$ seen from the element's terminals with sources off (V source → wire, I source → break), switch in its new position.
- RC charging: $v_C = V(1 - e^{-t/RC})$, $i = (V/R)e^{-t/RC}$. RL: $i = (V/R)(1 - e^{-Rt/L})$, $v_L = Ve^{-Rt/L}$.
- 63.2 % at τ; 86.5 % at 2τ; 95 % at 3τ; practically done at 5τ (99.3 %).
- The tangent at $t = 0$ reaches the final value in one τ.
- Time to a value: $t = \tau\ln(\text{starting gap}/\text{present gap})$; 90 % at 2.3τ.
- RC charging from DC: 50 % efficiency, independent of R.
- Inductors combine like resistors; capacitors the opposite way.
```

```watchout
- τ uses the resistance **seen by the element**, not just the resistor in series with the source. A resistor in parallel with C also counts.
- $\tau = L/R$, not $R/L$ and not $LR$. In RL a bigger R makes the transient **faster**.
- Use $x(0^+)$ in the formula. For $i_C$, $v_L$ and resistor quantities, $x(0^+)$ can differ from $x(0^-)$.
- After the switch moves, use the **new** circuit for $R_{th}$; resistors cut off by an open switch do not count.
```

**Typical GATE-style question:** For $R = 2$ kΩ and $C = 5$ µF, the time constant is (A) 10 ms (B) 2.5 ms (C) 0.4 ms (D) 10 s. Answer: (A), since $\tau = RC = 2000\times5\times10^{-6} = 0.01$ s.
