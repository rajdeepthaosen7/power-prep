## What is an electric circuit?

Think of the water pipes in a house. A pump pushes the water. The pipes carry it. Somewhere on the way the water does useful work: it turns a small water wheel, or fills a bucket. Then it comes back to the pump and goes round again.

An electric circuit is the same idea, with electric charge in place of water:

- a **source** (battery, generator) pushes electric charge, like the pump;
- **wires** carry the charge, like the pipes;
- **elements** (lamp, heater, motor, resistor, capacitor, inductor) use or store the energy that the charge carries, like the water wheel.

![A water circuit and an electric circuit side by side: the pump is like the source, the pipe like the wire, the water wheel like the lamp; the flow of water is like the current, the push of the pump is like the voltage](fig:c1-water-circuit)

```definition
An **electric circuit** is a closed path in which charge can flow from a source, through the elements, and back to the source.
```

The path must be **closed**. If you cut the pipe, water stops everywhere in the loop, not only at the cut. In the same way, if a wire is cut, the current stops everywhere in that loop.

In this chapter we study the **building blocks**: the elements and the sources. Every later chapter (network reduction, nodal and mesh analysis, theorems, transients, AC circuits, three-phase) only joins these same blocks in bigger and bigger ways. If the blocks are clear, the rest becomes easy.

## Lumped elements: the key assumption

A real resistor has some size. A real wire has a little resistance. Its two ends are some distance apart. If we tried to keep every such detail, circuit problems would become impossible to solve by hand. So circuit theory makes one big simplifying assumption.

```definition
**Lumped element model:** each element is a **lump** that sits at one point. All its resistance (or capacitance, or inductance) is in that one lump. The wires joining the lumps are **perfect**: zero resistance, and so short that a change at one end reaches the other end at once.
```

When is this allowed? A voltage or current that changes with time travels along a wire as a wave, at nearly the speed of light, $c = 3\times10^8$ m/s. The **wavelength** $\lambda$ is the length of one complete wave. It is the distance the wave travels in one cycle:

$$\lambda = \frac{c}{f}$$

where $f$ is the frequency in hertz (cycles per second). At the power frequency of 50 Hz:

$$\lambda = \frac{3\times10^8}{50} = 6\times10^6\ \text{m} = 6000\ \text{km}$$

Now compare the size of the circuit with 6000 km. A whole substation is less than 1 km across. Over that tiny part of the wave, the voltage is practically the same everywhere at a given instant, just as the sea looks flat over the width of one small boat. So the substation can be treated as lumps joined by perfect wires.

A transmission line of a few hundred kilometres is different. It covers a real part of the wave, so the voltage at one end and at the other end are not the same at the same instant. Its resistance, inductance and capacitance must be taken as **spread along its length**. That is the **distributed** model, studied in Power Systems.

![On a 6000 km wave, a substation is only a dot (lumped), while a 400 km line covers a real part of the wave (distributed)](fig:c1-lumped)

```remember
- Lumped model is valid when the circuit is **much smaller than the wavelength** $\lambda = c/f$.
- At 50 Hz, $\lambda = 6000$ km, so everything except long lines is lumped.
- All of Electric Circuits (this subject) uses lumped elements. "Distributed" appears only for long lines.
```

```example How small is "small"?
:::given
A circuit works at $\given{f = 1\ \text{MHz}}$ (a radio frequency). $c = 3\times10^8$ m/s.
:::find
The wavelength, and whether a 2 m long cable in this circuit can be treated as lumped.
:::idea A signal needs time to run along a cable. If the cable is tiny against one wavelength, both ends feel the same thing at the same moment, and KCL and KVL may be used. So find the wavelength and compare.
:::step Wavelength $\lambda = c/f$
$\lambda = \dfrac{3\times10^8}{1\times10^6}$
:::step Divide the powers of ten
$\lambda = 3\times10^{2} = 300$ m
:::step Compare the cable with the wavelength
$\dfrac{2}{300} \approx 0.007$, less than 1 % of a wavelength
:::answer
$\ans{\lambda = 300\ \text{m}}$, so a 2 m cable is still "small" and can be lumped.
Sense check: at 50 Hz the wavelength is 6000 km; 1 MHz is 20 000 times higher, so the wavelength is 20 000 times shorter: $6000\ \text{km}\div20\,000 = 0.3$ km $= 300$ m ✓.
:::more **Why does the size matter at all?** When you close a switch, the far end of a wire does not know it at once. The news travels at nearly the speed of light: about 1 m in 3 nanoseconds. If the voltage changes slowly, both ends have the same value long before anything new happens. If it changes very fast, one end may be at its top while the other is still at zero: then "the voltage of the wire" has no meaning.

**Wrong turns**
- $\lambda = f/c$: gives 0.0033. The larger the frequency, the **shorter** the wave.
- Comparing 2 m with 300 and forgetting the rule of thumb "below one tenth".

**Change one thing:** the same cable at 100 MHz (FM radio): $\lambda = 3$ m. Now 2 m is two thirds of a wave: no KCL and KVL any more, but line theory. And at 50 Hz? The wave is 6000 km long, so even a 100 km power line may be treated as lumped (a "short line"); a 500 km line may not. It is the same question as in Power Systems.
:::remember **Under a tenth of a wavelength: treat it as "small".**
```

## Charge

Rub a plastic comb on dry hair and it picks up small bits of paper. Something on the comb pulls the paper. That "something" is **electric charge**.

```definition
**Charge** is the basic property of matter that causes electric force. Symbol: $q$ (or $Q$ for a fixed amount). Unit: the **coulomb (C)**.
- One electron carries $-1.602\times10^{-19}$ C. A proton carries $+1.602\times10^{-19}$ C.
- Like charges push each other away; unlike charges pull each other.
```

One electron's charge is extremely small. How many electrons make one coulomb? Divide 1 C by the charge of one electron.

```example Electrons in one coulomb
:::given
Charge of one electron $= \given{1.602\times10^{-19}\ \text{C}}$ (size only).
:::find
The number of electrons in $1$ C.
:::idea How many ₹5 coins make ₹100? Total divided by one coin. Here the "coin" is the tiny charge of one electron.
:::step Number $=$ total charge $\div$ charge of one
$n = \dfrac{1}{1.602\times10^{-19}}$
:::step Split it: $\dfrac{1}{1.602}\times10^{19}$
$\dfrac{1}{1.602} = 0.624$
:::step Put the power of ten back
$n = 0.624\times10^{19} = 6.24\times10^{18}$
:::answer
$\ans{1\ \text{C} \approx 6.24\times10^{18}\ \text{electrons}}$: about six million million million electrons.
:::more **What does this number tell you?** An electron's charge is so small that we never count electrons. We count in coulombs, as one buys rice in kilograms and not in grains.

**Wrong turns**
- Multiplying instead of dividing: $1.6\times10^{-19}$: less than one electron in a coulomb: impossible. Many small things in a large one: the number must be huge.
- Losing the minus sign of the power: $\dfrac{1}{10^{-19}} = 10^{+19}$.

**Turn it round:** how many electrons pass each second in a wire with 1 A? One coulomb per second: again $6.24\times10^{18}$. In a lamp with 0.5 A: half of it.

**A surprise:** in spite of these numbers each electron moves only a fraction of a millimetre per second. The lamp still lights at once, because the wire is already full of electrons: push at one end, and they move at the other, like water in a full pipe.
:::remember **1 C = 6.24 · 10¹⁸ electrons.**
```

The most important fact about charge is this:

```remember
**Conservation of charge:** charge can neither be created nor destroyed. It only moves from one place to another.
This simple fact is the real reason behind **Kirchhoff's Current Law** (lesson 10 of this chapter).
```

## Current

Stand on a bridge over a canal and count how many litres of water pass under you every second. That is the **flow** of the canal. Current is the same thing for charge.

Pick any cross-section of a wire. Count the charge $\Delta q$ that crosses it in a short time $\Delta t$. The charge passing per second is $\Delta q/\Delta t$. If the flow keeps changing, we make $\Delta t$ very small, and the ratio becomes a derivative.

![Charges crossing a cross-section of a wire: current is the charge crossing per second](fig:c1-current-count)

```definition
**Current** is the rate of flow of charge:
$$i = \frac{dq}{dt}$$
Unit: the **ampere (A)**. $1\ \text{A} = 1\ \text{C/s}$: one coulomb passing a point every second.
Small units: 1 mA $= 10^{-3}$ A, 1 µA $= 10^{-6}$ A.
```

We use a small $i$ for a current that may change with time ($i(t)$), and a capital $I$ for a constant (DC) current.

### Charge from current: area under the graph

Now turn the question around. Suppose we know the current $i(t)$. How much charge has passed?

If the current is a constant $I$ for a time $t$, then each second $I$ coulombs pass, so in $t$ seconds the charge is $q = I\times t$. On a graph of current against time, $I\times t$ is the **area of a rectangle** of height $I$ and width $t$.

If the current changes, cut the time into many thin strips of width $dt$. In each thin strip the current is almost constant, so the charge in that strip is $i\,dt$, the area of a thin rectangle. Add all the strips: that adding is exactly what an integral does.

```formula
$$q(t) = q(t_0) + \int_{t_0}^{t} i\,dt$$
**Charge passed = area under the current–time graph** (between $t_0$ and $t$). $q(t_0)$ is the charge already there at the start.
```

Area **below** the time axis (negative current) counts as **negative** charge. It means charge flowing the other way.

![(a) a constant 2 mA for 30 s gives a rectangle of 60 mC; (b) a ramp i = 2t up to 3 s gives a triangle of 9 C](fig:c1-charge-area)

This one idea solves many exam questions on capacitors, because a capacitor stores exactly this charge (lesson 5).

```example Constant current
:::given
A current of $\given{2\ \text{mA}}$ flows for $\given{30\ \text{s}}$.
:::find
The charge that passes.
:::idea Current is how much charge passes each second, like litres per second from a tap. Steady flow: just rate × time.
:::step The graph is a rectangle: charge $=$ height $\times$ width
$q = 2\times10^{-3}\times30$
:::step Multiply
$q = 60\times10^{-3} = 0.06$ C
:::answer
$\ans{q = 0.06\ \text{C} = 60\ \text{mC}}$. Unit trick: mA × s gives mC directly, so $2\times30 = 60$ mC ✓.
:::more **The bucket picture:** current is the flow of a tap, charge is the water in the bucket. A tap with 2 litres a minute, open for 30 minutes: 60 litres. Nobody would divide here.

**Wrong turns**
- $q = i/t$: the units show it: ampere ÷ second is nothing we know. Ampere × second = coulomb ✓.
- Forgetting that mA stays in the answer: 60 **m**C, not 60 C. A charge of 60 C would be a thunderstorm.

**Turn it round:** 60 mC passed in 30 s: what was the current? $60/30 = 2$ mA ✓.

**Where you meet it:** the battery. "5000 mAh" is just current × time: 5000 mA for one hour, or 500 mA for ten hours. In coulombs: $5\times3600 = 18\,000$ C. So a mAh is a unit of **charge**, not of energy.
:::remember **mA · s = mC. Area under the i graph = charge.**
```

```example A current that rises as a straight line
:::given
A current rises in a straight line from $0$ to $\given{6\ \text{mA}}$ in $\given{3\ \mu\text{s}}$.
:::find
The charge that passes in these 3 µs.
:::idea The tap is opened slowly. On average it was half open, so take half of the end value times the time: the area of the triangle.
:::step The graph is a triangle: area $= \tfrac12\times\text{base}\times\text{height}$
$q = \tfrac12\times(3\times10^{-6})\times(6\times10^{-3})$
:::step Multiply the numbers: $\tfrac12\times3\times6$
$9$
:::step Multiply the powers of ten: $10^{-6}\times10^{-3}$
$10^{-9}$
:::answer
$\ans{q = 9\times10^{-9}\ \text{C} = 9\ \text{nC}}$. Unit trick: µs × mA gives nC, and $\tfrac12\times3\times6 = 9$ ✓.
:::more **Why half?** At the start 0, at the end 6 mA, evenly rising: so on average 3 mA. Three milliamperes for 3 µs: $3\times3 = 9$ nC ✓. "Area of a triangle" and "average × time" are the same thought.

**Wrong turns**
- $6\times3 = 18$ nC: this would be the full current from the first moment on.
- Taking µ × m = $10^{-3}$: the powers are added: $-6 - 3 = -9$: nano.

**Change one thing:** the current starts at 2 mA instead of 0 and ends at 6: average 4 mA: 12 nC (a trapezium: rectangle $2\times3 = 6$ plus triangle $\frac12\times3\times4 = 6$ ✓).

**Where you meet it:** the switching of a transistor: the charge that must be cleared out at turn-off (reverse recovery) is just such a small triangle under the current curve: $Q = \frac12 I_{RM}t_{rr}$. If you can do this example, you can do that GATE question.
:::remember **Straight rise from 0: half of base × height.**
```

```example A current that changes direction
:::given
$\given{i = +4\ \text{A}}$ for $0 < t < 2$ s, then $\given{i = -2\ \text{A}}$ for $2 < t < 5$ s.
:::find
The net charge that has passed at $t = 5$ s.
:::idea First water flows into the bucket, then some flows back out. What counts is what is left in it: areas below the axis are taken away.
:::step Area of the first part (above the axis)
$4\times2 = +8$ C
:::step Width of the second part
$5 - 2 = 3$ s
:::step Area of the second part (below the axis, so negative)
$-2\times3 = -6$ C
:::step Add the areas
$8 + (-6) = 2$ C
:::answer
$\ans{q = +2\ \text{C}}$. 8 C went one way, then 6 C came back, so 2 C is the net transfer.
:::more **Net or total?** The question asks for the *net* charge: what is left. If it had asked "how much charge moved in all", the answer would be $8 + 6 = 14$ C: here nothing is cancelled. Read this word carefully.

**Wrong turns**
- Width of the second part taken as 5 s instead of $5 - 2 = 3$ s: gives $8 - 10 = -2$ C.
- Forgetting the minus: 14 C.

**The bank account:** paid in 4 a day for 2 days: 8. Taken out 2 a day for 3 days: 6. Left: 2 ✓. A graph below the axis means "taken out".

**Change one thing:** when is the net charge just zero? 8 C must flow back at 2 A: 4 s: so at $t = 6$ s.

**Where you meet it:** a capacitor: its voltage is this net charge divided by C. In steady state the areas above and below must be equal, or the voltage would climb for ever: this is the "charge balance" of choppers.
:::remember **Below the axis: minus.**
```

### Direction of current

By agreement, the direction of current is the direction in which **positive** charge would move. In a metal wire the moving charges are really electrons, which drift the opposite way. A flow of negative charge to the left has the same effect as a flow of positive charge to the right. So in circuit work we never need to think about electrons; we use this agreed direction (called the **conventional** direction).

When you solve a circuit you often do not know the real direction of a current. Do not worry. **Choose any direction** and mark it with an arrow. Write all your equations using that arrow. If the answer comes out negative, say $i = -3$ A, it simply means that 3 A flows **opposite** to your arrow. A negative answer is not a mistake.

```watchout
A negative current is not "less than zero current". $i = -3$ A is a current of 3 A flowing against the arrow you drew. The arrow is only a reference.
```

### DC and AC

- **DC (direct current):** constant with time, $i = I$. A battery gives DC.
- **AC (alternating current):** changes direction again and again, for example $i = I_m\sin\omega t$. The mains supply is AC.
- Exam questions also use other shapes: ramps, triangles, steps, short pulses. The element laws in this chapter work for **any** shape of current or voltage, not only DC or sine waves.

## Voltage

Water does not flow through a pipe unless something pushes it. A pump raises the water pressure at one end; the water flows towards the lower pressure. For charge, this "push" is the **voltage**.

A better picture is height. Lift a 1 kg stone up a hill and you give it energy. Let it roll down and it gives the energy back. The energy per kilogram depends only on the **difference in height**. Electric potential works the same way: each point of a circuit has an electric "height" called its **potential**. A positive charge going from a high-potential point to a low-potential point gives up energy. Taking it the other way needs energy.

```definition
The **voltage** (potential difference) between two points is the **energy needed to move a unit positive charge** (1 C) from one point to the other:
$$v = \frac{dw}{dq}$$
Unit: the **volt (V)**. $1\ \text{V} = 1\ \text{J/C}$. So a 12 V battery gives 12 joules to every coulomb it pushes through.
```

For a fixed voltage, this means: energy $w = v\times q$.

```example Energy given to charge
:::given
A $\given{6\ \text{V}}$ battery pushes $\given{0.5\ \text{C}}$ of charge through a lamp.
:::find
The energy given to the lamp.
:::idea A volt tells how much work each coulomb carries. So work = volts × coulombs.
:::step Each coulomb carries 6 J (that is what 6 V means), so $w = v\times q$
$w = 6\times0.5$
:::step Multiply
$w = 3$ J
:::answer
$\ans{w = 3\ \text{J}}$. Sense check: half a coulomb gets half of 6 J ✓.
:::more **Volt in plain words:** 6 V means: "every coulomb that passes brings 6 joules". It is like the price per kilogram. Price × weight = what you pay.

**Wrong turns**
- $w = q/v$ or $v/q$: check with units: volt × coulomb = joule. A volt **is** a joule per coulomb, so the coulomb must cancel.
- Adding a ½: this belongs to a capacitor ($\frac12QV$), where the voltage grows while it is filled. A battery keeps its 6 V from the first coulomb to the last: no ½.

**Another way:** if the 0.5 C pass in 1 s, the current is 0.5 A, the power 3 W, and in 1 s: 3 J ✓.

**Change one thing:** 0.5 C from a 230 V socket: 115 J. The same charge, but each coulomb carries much more. That is why high voltage lines need only little current for much power.
:::remember **1 V = 1 J for each C.**
```

### Voltage is always between two points

A height means nothing until you say "height above what?". In the same way, a voltage is always **between two points**. We mark it with a **+** sign at one point and a **−** sign at the other. The double-subscript notation makes it exact:

```formula
$$v_{ab} = v_a - v_b \qquad\qquad v_{ba} = -v_{ab}$$
$v_{ab}$ = potential of point $a$ minus potential of point $b$. If $v_{ab} = 5$ V, point $a$ is 5 V **higher** than point $b$.
```

The + sign marks the point we assume to be higher. If the answer comes out negative, the − point was really the higher one. It is the same idea as the current arrow.

```example Reading double subscripts
:::given
$\given{v_a = 5\ \text{V}}$, $\given{v_b = 0}$, $\given{v_c = 3\ \text{V}}$ (all measured from the same reference).
:::find
$v_{ab}$, $v_{ac}$, $v_{cb}$ and $v_{ba}$.
:::idea A voltage is always a **difference** between two points, like the height between two floors. $v_{ab}$ asks: how much higher is a than b?
:::step $v_{ab} = v_a - v_b$
$5 - 0 = 5$ V
:::step $v_{ac} = v_a - v_c$
$5 - 3 = 2$ V
:::step $v_{cb} = v_c - v_b$
$3 - 0 = 3$ V
:::step $v_{ba} = -v_{ab}$
$-5$ V
:::answer
$\ans{v_{ab} = 5,\ v_{ac} = 2,\ v_{cb} = 3,\ v_{ba} = -5}$ (all in volts). Check: going from $a$ to $c$ and then from $c$ to $b$ adds up: $v_{ac} + v_{cb} = 2 + 3 = 5 = v_{ab}$ ✓.
:::more **Floors of a house:** a is on floor 5, c on floor 3, b on the ground. $v_{ac}$ asks: how many floors is a above c? Two. $v_{ca}$: minus two: c lies below a.

**Wrong turns**
- $v_{cb} = v_b - v_c = -3$: letters turned round. The **first** letter comes first in the subtraction.
- Thinking that $v_{ba} = -5$ V is "less than nothing". It only says that b is 5 V lower than a.

**What if the ground is chosen elsewhere?** Take c as zero: then a = 2, b = −3. All differences stay the same: $v_{ab} = 2 - (-3) = 5$ ✓. So only differences are real; the zero is our free choice, like sea level for mountains.

**The chain rule for letters:** $v_{ab} = v_{ac} + v_{cb}$: the inner letters cancel. In three-phase circuits exactly this gives the line voltage: $V_{RY} = V_{RN} + V_{NY} = V_{RN} - V_{YN}$.
:::remember **First letter minus second. Swap letters, swap sign.**
```

That last check is worth noticing: the voltage from $a$ to $b$ is the same whichever way you go, because each point has only one "height". This is the seed of **Kirchhoff's Voltage Law** (lesson 10).

### Through and across

```remember
Current flows **through** an element (it is measured in the wire, by an ammeter in series).
Voltage appears **across** an element (between its two ends, measured by a voltmeter in parallel).
Never mix the two words: "the voltage through a resistor" is wrong.
```

### Ground (reference)

Heights of hills are measured from sea level, but sea level is only a chosen zero. In a circuit we also choose one point and call it **ground** or the **reference node**. Its potential is taken as 0 V. Every other point's potential (its **node voltage**) is then measured from it.

![The same three points with the ground at b and with the ground at c: every number changes, but the difference between any two points stays the same](fig:c1-voltage-height)

Choosing a different ground changes all the node voltages by the same amount. Moving the zero of a ruler changes every reading, but not the length of anything. So a different ground never changes any voltage **between** two points, and never changes any current.

```remember
- Ground = the point we call 0 V. You may choose it anywhere.
- Changing the ground changes node voltages, but **not** voltages between two points, and **not** currents.
```

## Summary of this lesson

```formula
| Quantity | Symbol | Unit | Key relation |
|---|---|---|---|
| Charge | $q$ | coulomb (C) | $q = q(t_0) + \int i\,dt$ (area under the $i$–$t$ graph) |
| Current | $i$ | ampere (A) $=$ C/s | $i = dq/dt$ (flows **through**) |
| Voltage | $v$ | volt (V) $=$ J/C | $v = dw/dq$; $v_{ab} = v_a - v_b$ (appears **across**) |
| Wavelength | $\lambda$ | metre | $\lambda = c/f$; 6000 km at 50 Hz |
```

## How the exam asks it

```remember
- $1\ \text{A} = 1\ \text{C/s}$; $1\ \text{V} = 1\ \text{J/C}$; $1$ C $\approx 6.24\times10^{18}$ electrons.
- Charge = area under the current graph; area below the axis is negative.
- A negative current or voltage only means "opposite to the arrow or the + sign you chose".
- Lumped model: circuit much smaller than $\lambda = c/f$.
```

```watchout
- Do not forget the starting charge $q(t_0)$ when it is given.
- Unit pairs that save time: mA × s = mC; mA × µs = nC; µA × s = µC.
- "Distributed" belongs to long lines only; everything in this subject is lumped.
```

**Typical GATE-style question:** *A current $i(t) = 2t$ A flows into a capacitor from $t = 0$. The charge delivered in the first 3 s is (A) 6 C (B) 9 C (C) 18 C (D) 3 C.* The graph of $2t$ is a triangle of base 3 s and height 6 A, so the area is $\tfrac12\times3\times6 = 9$ C (the integral $\int_0^3 2t\,dt = t^2\big|_0^3 = 9$ gives the same). **Answer: (B).**
