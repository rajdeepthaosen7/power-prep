## What a capacitor is

A capacitor is two conductors (called **plates**) separated by an insulator (called the **dielectric**). No charge can pass through the insulator. So what happens when we connect a battery across it?

The battery pulls some electrons off one plate and pushes the same number onto the other plate. One plate becomes positive ($+q$), the other negative ($-q$). The charges cannot cross the gap, so they **stay**, held by their pull on each other across the gap. This is how a capacitor **stores charge**. The battery keeps pushing until the voltage between the plates equals its own voltage; then it stops.

How much charge goes on? Double the voltage and the battery pushes twice as hard, so twice the charge collects. The charge is **proportional** to the voltage. The constant of proportion is the capacitance.

![Left: a battery puts +q on one plate and -q on the other; q = Cv. Right: like a tank, where the water is the charge, the level is the voltage and the floor area is C](fig:c1-cap-plates)

```definition
$$q = C\,v$$
- $q$ = charge on the positive plate (C); the other plate has $-q$.
- $v$ = voltage between the plates (V).
- $C$ = **capacitance**, unit **farad (F)** $=$ C/V: the charge stored per volt.
Practical values are small: µF ($10^{-6}$), nF ($10^{-9}$), pF ($10^{-12}$).
```

A water tank is a good picture. The **water** in the tank is like the charge $q$. The **water level** is like the voltage $v$. The **floor area** of the tank is like $C$: a wide tank holds a lot of water for a small rise in level. Water = area × level, just as $q = C\times v$.

**What decides $C$.** For two flat plates of area $A$ a distance $d$ apart, $C = \varepsilon A/d$, where $\varepsilon$ (permittivity, F/m) is a property of the insulator. The reasons, in words: bigger plates have more room for charge at the same voltage (a wider tank); a thinner gap puts the + and − charges closer, so they hold each other more strongly and more charge can sit there at the same voltage; a better dielectric does the same. In circuits we simply use the value $C$.

The symbol is two parallel lines, the two plates.

![Capacitor and inductor symbols with passive sign convention](fig:c1-lc-symbols)

## The current–voltage rule

Current is the rate of flow of charge (lesson 1): $i = dq/dt$. The charge on the capacitor is $q = Cv$. If $C$ is constant, the charge can change only when $v$ changes. So:

$$i = \frac{dq}{dt} = \frac{d(Cv)}{dt} = C\,\frac{dv}{dt}$$

```formula
$$i = C\,\frac{dv}{dt}$$
(passive sign convention: $i$ enters the + plate.)
```

Wait: no charge goes through the insulator, so how can there be a current "through" a capacitor? The current in the wire on one side brings charge **to** one plate, and the current in the wire on the other side takes the same charge **away** from the other plate. From outside it looks exactly like a current passing through. In the tank picture, water flows into the tank only while the level is rising.

Read the rule slowly; it says a lot:

1. **Current flows only while the voltage is changing.** If $v$ is constant (DC), $dv/dt = 0$ and $i = 0$.
2. So in **DC steady state, a capacitor behaves as an open circuit.** (A full tank takes no more water.)
3. The current is decided by the **slope** of the voltage graph, not by its height. A big but steady voltage gives zero current; a small but fast-changing voltage gives a large current.

```example Current from a voltage ramp
:::given
A $\given{5\ \mu\text{F}}$ capacitor's voltage rises in a straight line from 0 to $\given{20\ \text{V}}$ in $\given{4\ \text{ms}}$, then stays at 20 V.
:::find
The current during and after the rise.
:::idea A capacitor's current does not ask how high the voltage is, only how **fast** it changes: how fast the tank is being filled. Flat voltage, no current.
:::step Slope of $v$ during the rise
$\dfrac{dv}{dt} = \dfrac{20}{0.004} = 5000$ V/s
:::step $i = C\,dv/dt$
$i = 5\times10^{-6}\times5000$
:::step Multiply
$i = 0.025$ A $= 25$ mA
:::step After 4 ms the voltage is flat: slope 0
$i = 0$
:::answer
$\ans{25\ \text{mA (constant) during the rise, 0 after}}$. Unit trick: µF × (V/ms) = mA, and $5\times(20/4) = 25$ ✓.
:::more **Why no current at 20 V?** The tank is full to the level of the source: no reason for more water to flow. A capacitor on steady DC is like a cut wire.

**Wrong turns**
- $i = C\times v = 5\,\mu\times20$: that is the **charge** (100 µC), not the current.
- 4 ms put in as 4: 1000 times too small.

**Check by charge:** 25 mA for 4 ms: $25\times4 = 100\ \mu$C, and $q = Cv = 5\times20 = 100\ \mu$C ✓. The two views fit.

**Change one thing:** the voltage falls back to 0 in 2 ms: slope −10 V/ms: $i = -50$ mA: twice as large, and backwards. The faster, the more current: that is why a sudden jump of the voltage would need an endless current, and why a capacitor's voltage cannot jump.
:::remember **µF · V/ms = mA.**
```

## Voltage from current (the integral form)

Now turn the rule around. If we know the current, how does the voltage change? From lesson 1, the charge collected between $t_0$ and $t$ is the area under the current graph. Each coulomb collected raises the voltage by $1/C$ volts (since $v = q/C$). So:

```formula
$$v(t) = v(t_0) + \frac{1}{C}\int_{t_0}^{t} i\,dt$$
**Change in capacitor voltage = (area under the current graph) ÷ C**, added to the starting voltage $v(t_0)$.
```

Because the present voltage depends on **all** the past current, the capacitor has **memory**: it remembers its history through the charge it holds.

```example Two charging currents one after the other
:::given
An uncharged $\given{0.02\ \text{F}}$ capacitor is charged by $\given{3\ \text{mA}}$ for $\given{20\ \text{s}}$ and then by $\given{1\ \text{mA}}$ for $\given{40\ \text{s}}$.
:::find
The final voltage.
:::idea Current for some time fills charge into the tank. Add both fillings, then the level is charge ÷ size.
:::step First area (charge)
$3\times10^{-3}\times20 = 0.06$ C
:::step Second area
$1\times10^{-3}\times40 = 0.04$ C
:::step Total charge
$0.06 + 0.04 = 0.1$ C
:::step $v = q/C$ (it started at 0 V)
$v = 0.1\div0.02 = 5$ V
:::answer
$\ans{v = 5\ \text{V}}$.
:::more **In small units:** 3 mA × 20 s = 60 mC; 1 mA × 40 s = 40 mC; together 100 mC = 0.1 C ✓.

**Wrong turns**
- Average current $(3 + 1)/2 = 2$ mA × 60 s = 120 mC: wrong, since the times are not equal. The true average is $100/60 = 1.67$ mA.
- $v = q\times C$: the larger the tank, the **lower** the level for the same water: so divide.

**Step by step:** after 20 s: $0.06/0.02 = 3$ V. In the next 40 s: $+2$ V: 5 V ✓. The graph of v: two straight lines, the first three times as steep.

**Change one thing:** if it had started with 1 V: 6 V. Always ask first: "was it empty?"
:::remember **v = q/C, plus what was there before.**
```

```example A triangular current pulse
:::given
An uncharged $\given{2\ \text{mF}}$ capacitor carries a current that rises in a straight line from 0 to $\given{50\ \text{mA}}$ in $\given{4\ \text{ms}}$.
:::find
The voltage at 4 ms.
:::idea The filling is the area under the current: a triangle. Then divide by the size of the tank.
:::step Area of the triangle: $\tfrac12\times\text{base}\times\text{height}$
$\tfrac12\times0.004\times0.05$
:::step Multiply: $0.004\times0.05 = 0.0002$, half of it
$1\times10^{-4}$ C
:::step Divide by $C$
$v = 10^{-4}\div(2\times10^{-3}) = 0.05$ V
:::answer
$\ans{v = 50\ \text{mV}}$. Unit trick: mA × ms = µC, so the area is $\tfrac12\times50\times4 = 100$ µC; µC ÷ mF = mV, so $100\div2 = 50$ mV ✓.
:::more **The shape of v:** the current rises evenly, so the voltage rises slowly at first and then faster and faster: a parabola, $v \propto t^2$. After half the time (2 ms) it has only a quarter: 12.5 mV.

**Wrong turns**
- Full rectangle: 100 mV: forgot the ½.
- 2 mF read as 2 µF: 50 V: a factor 1000. Small letters matter: **m** = $10^{-3}$, **µ** = $10^{-6}$.

**The unit trick again:**

| current × time | gives |
|---|---|
| A × s | C |
| mA × ms | µC |
| mA × s | mC |

**What happens after 4 ms** if the current stops? The voltage stays at 50 mV: nothing leaks out of an ideal capacitor. Many students let it fall back to zero: wrong.
:::remember **mA · ms = µC.**
```

### Standard waveform pairs

Because $i = C\,dv/dt$, the current graph is just $C$ times the **slope graph** of the voltage graph. A straight piece of $v$ gives a flat piece of $i$. A rising $v$ gives positive $i$; a **falling** $v$ gives **negative** $i$.

![Top: a voltage ramp then flat gives a constant current then zero. Bottom: a triangular voltage gives a square-wave current; falling voltage gives negative current](fig:c1-cap-slope)

```formula
| Voltage across C | Current through C |
|---|---|
| constant (DC) | zero |
| ramp (straight line rising) | constant |
| triangular wave | square wave |
| step (sudden jump) | impulse (infinite spike) |
| $V_m\sin\omega t$ | $\omega C V_m\cos\omega t$ (current **leads** by 90°) |
```

The last line: the slope of $\sin\omega t$ is $\omega\cos\omega t$, and $\cos$ reaches its peak a quarter-cycle (90°) before $\sin$ does. So in a capacitor the current peaks first: the current leads the voltage by 90°.

```example Triangular voltage across a capacitor
:::given
A triangular voltage swings between $+5$ V and $-5$ V, taking 2 s to go from top to bottom and 2 s to come back. It starts at +5 V at $t = 0$. It is applied to a $\given{0.2\ \text{F}}$ capacitor.
:::find
The current.
:::idea The slope is constant on each straight side, so the current is constant there. Up: plus. Down: minus.
:::step Falling part (0 to 2 s): slope $= \dfrac{-5 - 5}{2}$
$-10\div2 = -5$ V/s
:::step $i = C\times\text{slope}$
$0.2\times(-5) = -1$ A
:::step Rising part (2 to 4 s): slope $= \dfrac{5 - (-5)}{2}$
$+5$ V/s
:::step $i$
$0.2\times5 = +1$ A
:::answer
$\ans{\text{a square wave: } -1\ \text{A for 0–2 s, } +1\ \text{A for 2–4 s, and so on}}$. Notice the **sign**: falling voltage ⇒ negative current.
:::more **Draw it:** triangle above, square below. Where the triangle has a sharp corner, the current jumps. The **current** of a capacitor may jump, its voltage not.

**Wrong turns**
- Slope $5/2 = 2.5$: from +5 to −5 it is a way of **10** V.
- Current in phase with the voltage: at t = 1 s the voltage is 0, but the current is −1 A.

**Back again:** a square current into a capacitor gives a triangular voltage: integration. That is how a function generator makes triangles: a constant current into a capacitor, turned round again and again.

**The other element:** the same triangle as a **current** in a coil gives a square voltage. Capacitor and coil are mirror pictures: change v and i, C and L.
:::remember **Triangle voltage → square current.**
```

```example Sine voltage
:::given
$\given{v = 10\sin100t}$ V across a $\given{20\ \mu\text{F}}$ capacitor.
:::find
$i(t)$.
:::idea Where the sine is steepest (at zero) the current is largest; at its peak it stands still and the current is zero. So the current runs ahead by a quarter turn.
:::step Slope of $v$: $\dfrac{d}{dt}(10\sin100t)$
$10\times100\cos100t = 1000\cos100t$ V/s
:::step Multiply by $C$
$20\times10^{-6}\times1000\cos100t$
:::step Simplify
$i = 0.02\cos100t$ A
:::answer
$\ans{i = 20\cos100t\ \text{mA}}$: a cosine, so it leads the sine voltage by 90°. Its peak is $\omega CV_m = 100\times20\times10^{-6}\times10 = 0.02$ A ✓.
:::more **Read it as reactance:** $X_C = \dfrac{1}{\omega C} = \dfrac{1}{100\times20\times10^{-6}} = 500\ \Omega$. Peak current: $10/500 = 20$ mA ✓. This is the way you will use later, with phasors.

**Wrong turns**
- $i = 20\sin100t$ mA: size right, 90° forgotten.
- Forgetting the 100 from the derivative: 0.2 mA.

**Why does the current come first?** To raise the level, water must flow first. So in a capacitor current comes before voltage. (I before V in C: the word "**ICE**": in C: I then E.)

**Change one thing:** 1000 rad/s: ten times the current for the same voltage. For high frequency a capacitor is nearly a short; for DC an open gap.
:::remember **In C the current leads: ωCV_m.**
```

## The capacitor voltage cannot jump

Suppose the voltage of a capacitor tried to change by a finite amount, say 10 V, in **zero** time. The slope $dv/dt$ would be infinite, so the current $i = C\,dv/dt$ would be infinite. In any real circuit currents are finite (there is always some resistance to limit them). So this cannot happen. In the tank picture: you cannot raise the water level suddenly; filling takes time.

```remember
**Rule:** the voltage across a capacitor cannot change instantly:
$$v_C(0^+) = v_C(0^-)$$
as long as the currents are finite. ($0^-$ = just before a switch moves, $0^+$ = just after.) This rule is the starting point of all transient problems (Chapter 5).
```

**What if the circuit is ideal, with no resistance anywhere?** For example, an ideal voltage source connected directly to an uncharged ideal capacitor by an ideal switch. Now KVL forces the capacitor voltage to equal the source voltage **at the very instant** the switch closes, and nothing limits the current. The voltage does jump, and the current is an **impulse**: a spike of zero width that carries a finite charge $q = C\,\Delta V$.

- An ideal voltage source charges an ideal capacitor **immediately** (instantly), with an impulse of current.
- Two ideal capacitors at different voltages, joined by an ideal switch, share charge **instantly**, again by an impulse of current.

In a real circuit there is always some resistance, so the charging takes a little time (an exponential curve, studied in Chapter 5).

## Energy stored in a capacitor

To charge a capacitor, the source must push each new bit of charge onto the plate **against** the voltage already there. Think of filling a tank from the bottom with a pump: the higher the water already is, the harder the pump must push.

Suppose the capacitor already has voltage $v$. Adding a small extra charge $dq$ costs energy $v\,dq$ (energy = voltage × charge, lesson 1). At the start $v = 0$, so the first bits cost nothing; the last bits cost almost $V$ each. On a graph of $v$ against $q$ this is a straight line $v = q/C$, and the total energy is the area of all the thin strips under it: a **triangle**.

![On a v-q graph the line v = q/C rises from 0 to V; each thin strip v dq is the energy to add dq, and the triangle's area is half Q V](fig:c1-cap-energy-area)

The same thing with the integral. Put $v = q/C$ and add the strips from $q = 0$ to $q = Q$:

$$w = \int_0^Q v\,dq = \int_0^Q \frac{q}{C}\,dq = \frac{1}{C}\cdot\frac{Q^2}{2} = \frac{Q^2}{2C}$$

Using $Q = CV$ this is also $\dfrac{(CV)^2}{2C} = \tfrac12CV^2$, or $\tfrac12QV$. (The triangle's area $\tfrac12\times Q\times V$ says the same: the voltage climbed from 0 to $V$, so on average each coulomb was pushed against $V/2$.)

```formula
$$w_C = \tfrac12 C v^2 = \frac{q^2}{2C} = \tfrac12 q v$$
```

```remember
- The energy depends only on the **present** voltage, not on how it got there.
- It is stored in the electric field between the plates; an ideal capacitor does not dissipate it.
- Over one full cycle of AC the capacitor takes energy and gives all of it back: **net energy over a cycle is zero**.
```

```example Energy in a capacitor
:::given
A $\given{100\ \mu\text{F}}$ capacitor at $\given{200\ \text{V}}$.
:::find
The stored energy.
:::idea The first charges come in easily, the last ones against the full voltage. On average half the voltage: so ½.
:::step $V^2$
$200^2 = 40\,000$
:::step $C\times V^2$
$100\times10^{-6}\times40\,000 = 4$
:::step Half of it
$w = 2$ J
:::answer
$\ans{w = 2\ \text{J}}$.
:::more **Where does the ½ come from?** The charge is $Q = CV = 0.02$ C. If all of it had moved through the full 200 V, the work would be 4 J. But the first charge moved through 0 V, the last through 200, on average 100: so 2 J.

**Wrong turns**
- 4 J: forgot the ½.
- Forgot the square: $\frac12\times10^{-4}\times200 = 0.01$ J.

**Three forms:** $\frac12CV^2 = \frac12QV = \dfrac{Q^2}{2C}$. Take the one whose letters you have.

**Change one thing:** double voltage: **four** times the energy: 8 J.

**Is 2 J dangerous?** Yes: at 200 V it gives a strong shock, although the energy would lift a kilogram only by 20 cm. So big capacitors get a discharge resistor.
:::remember **½CV².**
```

### Charging a capacitor from a DC source: half the energy is always lost

A DC source $V$ charges an uncharged capacitor $C$ through a resistor $R$ until it is full (until the current stops).

- Charge delivered by the source $= Q = CV$ (it all goes onto the capacitor).
- The source's voltage is $V$ the whole time. So it gives **every** coulomb the full $V$ joules: **energy given by the source** $= Q\times V = CV^2$. On the $v$–$q$ graph this is the whole **rectangle**.
- **Energy stored** in the capacitor $= \tfrac12CV^2$: only the **triangle**.
- The other triangle, $\tfrac12CV^2$, is turned into heat in the resistor: **exactly half, whatever the value of $R$**.

![On the v-q graph the source gives the whole rectangle Q times V; the capacitor keeps the lower triangle and the upper triangle is lost as heat in R](fig:c1-charging-loss)

Why does $R$ not matter? A small $R$ allows a big current for a short time; a big $R$ a small current for a long time. The heat $\int i^2R\,dt$ comes out the same, because the graph argument above never used $R$ at all.

```example Charging from a battery
:::given
A $\given{10\ \mu\text{F}}$ capacitor is charged to 100 V from a $\given{100\ \text{V}}$ battery through a resistor.
:::find
Energy from the battery, energy stored, energy lost.
:::idea The battery always pushes with 100 V, but the capacitor fills from 0. The difference is lost as heat in the resistor, and it is exactly half.
:::step Charge $Q = CV$
$10\times10^{-6}\times100 = 10^{-3}$ C
:::step Energy from the battery $= QV$
$10^{-3}\times100 = 0.1$ J
:::step Stored $= \tfrac12CV^2 = \tfrac12\times10^{-5}\times10^4$
$0.05$ J
:::step Lost $=$ given $-$ stored
$0.1 - 0.05 = 0.05$ J
:::answer
$\ans{0.1\ \text{J given, 0.05 J stored, 0.05 J lost as heat}}$.
:::more **Why is it always half?** The battery gives $QV$. The capacitor keeps $\frac12QV$. The rest must have become heat: with a small R much current for a short time, with a large R little current for a long time: the product is the same.

**Wrong turns**
- "With R = 0 nothing is lost": then the current would be endless; the energy goes away in the spark, the wires, as radiation.
- Taking $\frac12CV^2$ as the energy **from** the battery.

**Can one do better?** Charge in steps: first from 50 V, then from 100 V: the loss halves. Or through a coil: nearly no loss: that is what switch-mode chargers do.

**Efficiency:** 50%: so a capacitor on DC through a resistor is a poor way to store energy, but simple.
:::remember **Charging from DC: half is lost, whatever R is.**
```

```watchout
"Energy transferred from the source" while charging a capacitor to the source voltage $V$ is $QV = CV^2$, **not** $\tfrac12CV^2$.
```

### Charge sharing between two capacitors

A charged capacitor $C_1$ (at $V_1$) is connected across $C_2$ (at $V_2$). Charge flows from the higher-voltage one until both have the **same** voltage $V_f$ (two tanks joined at the bottom settle at one level).

Why can we find $V_f$ easily? The pair forms a closed island: no charge can come in or go out. So **the total charge is conserved**: $C_1V_1 + C_2V_2 = (C_1 + C_2)V_f$.

```formula
$$V_f = \frac{C_1V_1 + C_2V_2}{C_1 + C_2}, \qquad \text{energy lost} = \frac{C_1C_2}{2(C_1 + C_2)}(V_1 - V_2)^2$$
```

Where does the loss formula come from? Energy before $= \tfrac12C_1V_1^2 + \tfrac12C_2V_2^2$; after $= \tfrac12(C_1+C_2)V_f^2 = \dfrac{(C_1V_1+C_2V_2)^2}{2(C_1+C_2)}$. Put both over $2(C_1+C_2)$ and subtract. The top becomes $(C_1+C_2)(C_1V_1^2 + C_2V_2^2) - (C_1V_1 + C_2V_2)^2$. Open both brackets: the $C_1^2V_1^2$ and $C_2^2V_2^2$ terms cancel, leaving $C_1C_2V_1^2 + C_1C_2V_2^2 - 2C_1C_2V_1V_2 = C_1C_2(V_1 - V_2)^2$.

This is never negative, so energy is **always lost** unless the voltages were already equal. It is lost as heat in the connecting resistance (or as radiation), and the loss is the same even when the switch is ideal.

![Before: 4 uF at 50 V and 1 uF at 0 V. After closing the switch: both at 40 V; the charge 200 uC is kept but the energy falls from 5 mJ to 4 mJ](fig:c1-charge-sharing)

```example Charge sharing
:::given
A $\given{4\ \mu\text{F}}$ capacitor at $\given{50\ \text{V}}$ is connected to an uncharged $\given{1\ \mu\text{F}}$ capacitor.
:::find
The final voltage and the energy lost.
:::idea Two water tanks are joined: the water spreads until both levels are equal. No water is lost, but some energy is.
:::step Total charge before
$4\times50 + 1\times0 = 200\ \mu\text{C}$
:::step Total capacitance
$4 + 1 = 5\ \mu\text{F}$
:::step $V_f$
$200\div5 = 40$ V
:::step Energy before $= \tfrac12\times4\,\mu\times50^2$
$\tfrac12\times4\times2500 = 5000\ \mu\text{J} = 5$ mJ
:::step Energy after $= \tfrac12\times5\,\mu\times40^2$
$\tfrac12\times5\times1600 = 4000\ \mu\text{J} = 4$ mJ
:::step Lost
$5 - 4 = 1$ mJ
:::answer
$\ans{V_f = 40\ \text{V, 1 mJ lost}}$. Check with the formula: $\dfrac{4\times1}{2\times5}\times50^2 = 0.4\times2500 = 1000\ \mu\text{J} = 1$ mJ ✓.
:::more **Where did 1 mJ go?** When the two are joined, a large current rushes over: heat in the wire, a spark at the switch. With charge there is no loss: charge has nowhere to go; energy has.

**Wrong turns**
- Setting the energies equal: $\frac12\times4\times2500 = \frac12\times5V^2$: 44.7 V: the most common mistake in this chapter.
- Average voltage 25 V.

**In your head:** the charge of 4 µF spreads over 5 µF: the voltage falls to $\frac45$: 40 V. The energy also falls to $\frac45$: 4 of 5 mJ ✓.

**Change one thing:** opposite poles joined, the second one charged to 50 V too: $200 - 50 = 150\ \mu$C on 5 µF: 30 V: here much more is lost. Always ask: + to +, or + to −?
:::remember **Charge stays, energy falls.**
```

## Capacitors in parallel and in series

**Parallel:** all the capacitors are across the same two points, so they have the **same voltage** $V$. Each holds its own charge $C_kV$, and the source must supply all of them: $Q = C_1V + C_2V + \dots = (C_1 + C_2 + \dots)V$. Two tanks side by side, filled to the same level, act like one tank with the total floor area.

**Series:** look at the inner plates (the bottom plate of $C_1$ and the top plate of $C_2$, and the wire between them). This "island" is connected to nothing else, and it started neutral. When the source pulls charge $Q$ off the outer plates, the island can only **shift** charge inside itself: $-Q$ on one inner plate, $+Q$ on the other. So the **same charge $Q$** sits on every capacitor. The voltages add: $V = Q/C_1 + Q/C_2 + \dots$

![Parallel capacitors share one voltage and their charges add; series capacitors carry the same charge because the inner plates form a neutral island, and their voltages add](fig:c1-cap-series-parallel)

```formula
- **Parallel:** $C_{eq} = C_1 + C_2 + \dots$ (like resistors in **series**)
- **Series:** $\dfrac{1}{C_{eq}} = \dfrac{1}{C_1} + \dfrac{1}{C_2} + \dots$; for two, $C_{eq} = \dfrac{C_1C_2}{C_1+C_2}$ (like resistors in **parallel**)
So the rules for capacitors are the **opposite** of the rules for resistors.
In series, each capacitor's voltage is $Q/C$: the **smallest capacitor takes the largest voltage**.
```

Why opposite? For a resistor, $R$ measures how hard it is for current to pass; for a capacitor, $C$ measures how easily it takes charge. They are "upside-down" measures, so their combining rules swap.

```example Two capacitors in series
:::given
$\given{3\ \mu\text{F}}$ and $\given{6\ \mu\text{F}}$ in series across $\given{90\ \text{V}}$.
:::find
$C_{eq}$, the charge, and each voltage.
:::idea In series the same charge sits on each. For the same charge the small tank rises higher.
:::step Product over sum
$C_{eq} = \dfrac{3\times6}{3+6} = \dfrac{18}{9} = 2\ \mu\text{F}$
:::step Charge $Q = C_{eq}V$
$2\times90 = 180\ \mu\text{C}$
:::step Voltage on 3 µF $= Q/C$
$180\div3 = 60$ V
:::step Voltage on 6 µF
$180\div6 = 30$ V
:::answer
$\ans{C_{eq} = 2\ \mu\text{F},\ Q = 180\ \mu\text{C},\ 60\ \text{V and } 30\ \text{V}}$. Check: $60 + 30 = 90$ V ✓; the smaller capacitor has the larger voltage ✓.
:::more **Why does the small one get more?** The same charge flows into both. In a narrow glass the same water stands higher than in a wide bowl.

**The divider rule for capacitors** takes the **other** one: $V_{3} = 90\times\dfrac{6}{3 + 6} = 60$ V. For resistors one takes the own one.

**Wrong turns**
- Adding: 9 µF: that is parallel.
- Using the resistor rule: 30 V on 3 µF.

**Check of size:** in series the result is smaller than the smallest (2 < 3) ✓.

**Energy:** $\frac12\times2\times90^2 = 8.1$ mJ; single: $\frac12\times3\times60^2 = 5.4$ and $\frac12\times6\times30^2 = 2.7$ ✓ together 8.1.

**Where you meet it:** a string insulator: the unit with the largest voltage is the one through which most charge passes.
:::remember **Small C, large voltage.**
```

### Maximum safe voltage of a capacitor group

Each capacitor has a voltage rating: above it the dielectric breaks down. In a **series** string every capacitor carries the same charge, so the limit is set by charge, not by adding ratings. Each capacitor can safely hold at most $Q_{max} = C\times V_{rated}$. The string can carry only the **smallest** of these $Q_{max}$ values.

```example Safe voltage of a series pair
:::given
$\given{4\ \mu\text{F}}$ rated 20 V in series with $\given{2\ \mu\text{F}}$ rated 15 V.
:::find
The largest voltage the pair can take.
:::idea Fill the string slowly: which capacitor reaches its limit first? The one that can hold less charge. It decides for all.
:::step $Q_{max}$ of the 4 µF
$4\times20 = 80\ \mu\text{C}$
:::step $Q_{max}$ of the 2 µF
$2\times15 = 30\ \mu\text{C}$
:::step The string can carry only the smaller
$Q = 30\ \mu\text{C}$
:::step Voltage on 4 µF
$30\div4 = 7.5$ V
:::step Voltage on 2 µF (exactly its rating)
$30\div2 = 15$ V
:::step Add
$7.5 + 15 = 22.5$ V
:::answer
$\ans{22.5\ \text{V}}$, not $20 + 15 = 35$ V! At 35 V the 2 µF capacitor would get $35\times\tfrac{4}{6} = 23.3$ V and break down.
:::more **A chain breaks at its weakest link.** Here the "strength" is the charge it can hold: 80 and 30 µC. The string has the same charge everywhere: so stop at 30.

**Wrong turns**
- 35 V: adding the ratings. It would only be right if both reached their limit together, that is with equal $CV$.
- "The one with the smaller voltage rating is the weak one": not always: take 4 µF/20 V and 10 µF/15 V: 80 and 150: now the **20 V** one decides.

**How to repair it:** put 5.33 µF in the place of the 2 µF ($5.33\times15 = 80$): then 35 V is allowed. That is **grading**, as in cables: make all layers work equally hard.

**In parallel?** Both have the same voltage: the smaller rating rules: 15 V.
:::remember **Smallest Q = CV rules the string.**
```

If this series string is in parallel with another capacitor, that capacitor sees the same voltage: check that it is within its own rating, and add its charge to get the total charge.

## Two useful circuit cases

**Capacitor fed by an ideal current source $I$.** The current is constant, so the area under it grows in a straight line: after time $t$ it is $I\,t$. Divide by $C$:

```formula
$$v(t) = v(0) + \frac{I}{C}\,t \qquad\text{(a straight-line rise)}$$
```

```example Current source into a capacitor
:::given
A $\given{0.5\ \mu\text{F}}$ capacitor with initial voltage $\given{+3\ \text{V}}$ is fed by an ideal $\given{10\ \text{mA}}$ source (current entering its + terminal).
:::find
$v(t)$.
:::idea A steady flow into a tank: the level climbs evenly, starting from the level it already had.
:::step Slope $I/C$
$\dfrac{0.01}{0.5\times10^{-6}} = 20\,000$ V/s
:::step Add the starting voltage
$v = 3 + 20\,000\,t$ V
:::answer
$\ans{v(t) = 3 + 20\,000\,t\ \text{V}}$: for example 23 V after 1 ms. It keeps rising for as long as the ideal source pushes.
:::more **In handy units:** mA ÷ µF = V/ms: $10/0.5 = 20$ V per ms ✓. After 1 ms: $3 + 20 = 23$ V.

**Wrong turns**
- Forgetting the 3 V at the start.
- Thinking that the voltage settles at some value: this happens only with a **resistor** in the way. An ideal current source never stops.

**Where you meet it:** the ramp of a timer: charge a capacitor with constant current: the voltage is a clock hand. Dual-slope voltmeter, saw-tooth of an oscilloscope, the slew rate of an op-amp: $\dfrac{I}{C}$: always the same formula.

**When does it reach 12 V?** $9/20 = 0.45$ ms.

**Change one thing:** the source current leaves the + terminal: then $v = 3 - 20\,000t$: zero after 0.15 ms and negative afterwards.
:::remember **v = v₀ + (I/C)t.**
```

**Capacitor in parallel with a resistor, driven by a voltage $v(t)$.** Both see the same $v$. The source current is the sum of the two branch currents (KCL, lesson 10):

```formula
$$i = \frac{v}{R} + C\frac{dv}{dt}$$
For a triangular $v$: the first term is a triangle (same shape as $v$), the second is a square wave (the slope), so the total is a **square wave with sloping tops**.
```

```example R and C in parallel with a triangular voltage
:::given
$R = \given{2\ \Omega}$ and $C = \given{1\ \text{F}}$ in parallel. $v$ rises in a straight line from $-2$ V to $+2$ V in 2 s.
:::find
The source current at the start and the end of this rise.
:::idea The source feeds both. The capacitor takes current for the slope (constant), the resistor for the level (rising). Add them.
:::step Slope of $v$
$\dfrac{2 - (-2)}{2} = 2$ V/s
:::step Capacitor current (constant during the rise)
$1\times2 = 2$ A
:::step Resistor current at the start, $v = -2$
$-2\div2 = -1$ A
:::step Total at the start
$2 + (-1) = 1$ A
:::step Resistor current at the end, $v = +2$
$+1$ A; total $= 2 + 1 = 3$ A
:::answer
$\ans{i \text{ rises in a straight line from } 1\ \text{A to } 3\ \text{A}}$ during the rise: a square-wave level (2 A) with a sloping top added by the resistor.
:::more **See it as two workers:** the capacitor worker is paid for speed: always 2 A during the rise. The resistor worker is paid for height: from −1 to +1 A. The source pays both: from 1 A to 3 A.

**On the way down** the slope is −2 V/s: capacitor −2 A; resistor from +1 to −1: total from −1 to −3 A. So at the top corner the current jumps from +3 to −1: by 4 A, just the jump of the capacitor.

**Wrong turns**
- Joining both elements as if in series: adding voltages.
- Slope $2/2 = 1$: the way is from −2 to +2: 4 V.

**When is the source current zero?** On the way up never (1 to 3). In sine circuits the same sum is done with phasors: $I_R$ in phase, $I_C$ 90° ahead.
:::remember **Parallel: same v, add currents.**
```

## Summary of this lesson

```formula
| Idea | Formula / fact |
|---|---|
| Charge | $q = Cv$ |
| Current | $i = C\,dv/dt$ (slope of $v$) |
| Voltage | $v = v(0) + \frac1C\int i\,dt$ (area of $i$ over $C$) |
| DC steady state | open circuit |
| Continuity | $v_C$ cannot jump (finite current); ideal source ⇒ impulse current |
| Energy | $\tfrac12Cv^2 = q^2/2C$; net zero over an AC cycle |
| Charging from DC | source gives $CV^2$, C stores $\tfrac12CV^2$, half is lost |
| Charge sharing | $V_f = (C_1V_1 + C_2V_2)/(C_1 + C_2)$; energy always lost |
| Parallel / series | $C_1 + C_2$ / $\dfrac{C_1C_2}{C_1+C_2}$ (opposite of R) |
| Series string | same $Q$; smallest $C$ takes most voltage; limit by smallest $CV_{rated}$ |
```

## How the exam asks it

```remember
- Current = $C$ × slope of the voltage; voltage change = area of the current ÷ $C$.
- Triangle voltage ⇒ square current; falling voltage ⇒ negative current.
- Ideal source on ideal C: instant charging by an impulse of current.
- Source energy $CV^2$, stored $\tfrac12CV^2$, lost $\tfrac12CV^2$ (any $R$).
- In charge sharing, conserve **charge**, never energy.
```

```watchout
- Do not add voltage ratings of series capacitors; use the common charge.
- Do not forget $v(0)$ in the integral form.
- Series capacitors combine like parallel resistors, and parallel like series.
```

**Typical GATE-style question:** *A 2 µF capacitor is charged to 100 V from a DC source through a resistor. The energy lost in the resistor is (A) 0 (B) 5 mJ (C) 10 mJ (D) 20 mJ.* The source gives $CV^2 = 2\times10^{-6}\times10^4 = 20$ mJ; the capacitor keeps half, 10 mJ; the other half is lost. **Answer: (C).**
