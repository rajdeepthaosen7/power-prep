## Power: the rate of using energy

A 100 W lamp and a 10 W lamp may both glow all evening. The 100 W lamp uses energy ten times faster. **Power** tells us how fast energy is given or taken.

```definition
**Power** is the rate at which energy is given or taken: $p = \dfrac{dw}{dt}$.
Unit: the **watt (W)**. $1\ \text{W} = 1\ \text{J/s}$. Large units: 1 kW $= 10^3$ W, 1 MW $= 10^6$ W.
```

### Why power = voltage × current

We already know two "per" quantities from lesson 1:

- **voltage** $v$ = joules **per coulomb** (energy each coulomb gives up when it goes from + to −);
- **current** $i$ = coulombs **per second** (how many coulombs go through each second).

Think of a hill. The + end of an element is the top of the hill, the − end is the bottom. Each coulomb that rolls down gives up $v$ joules. Every second, $i$ coulombs roll down. So every second the element receives $v\times i$ joules.

![Charges rolling down a 'hill' of v volts: each coulomb gives up v joules and i coulombs pass every second, so the energy per second is v times i](fig:c1-why-vi)

The same thing in symbols. Write the rate of energy as a chain of two rates:

$$p = \frac{dw}{dt} = \frac{dw}{dq}\cdot\frac{dq}{dt}$$

The first factor is the voltage, the second is the current. So:

```formula
$$p = v\,i$$
$p$ = instantaneous power (W), $v$ = voltage across the element (V), $i$ = current through it (A).
```

Here $p$ is the **instantaneous power**: the power at one instant. If $v$ and $i$ change with time, $p$ also changes with time, and $p(t) = v(t)\,i(t)$ at every instant.

Unit check: volts × amperes $=$ (J/C) × (C/s) $=$ J/s $=$ W ✓.

## The passive sign convention

The formula $p = vi$ gives a number. But is that power going **into** the element or **coming out** of it? A lamp takes power; a battery driving the lamp gives power. We need a rule that tells us which, from the way $v$ and $i$ are marked. That rule is the most used rule of this whole chapter.

An element has two terminals. We mark a voltage $v$ across it (with + and −) and a current $i$ through it (with an arrow). There are only two ways the arrow can sit relative to the + sign.

![Passive sign convention: the current arrow enters the terminal marked +](fig:c1-passive-sign)

**Case 1: the current enters the + end.** Positive charge goes in at the high end and comes out at the low end. It rolls **down** the hill inside the element. A charge rolling down gives up energy, and the element receives it. So $vi$ is the power **absorbed** (taken in) by the element.

**Case 2: the current leaves the + end** (it enters the − end). Now positive charge goes in at the low end and comes out at the high end. It is **lifted up** the hill inside the element. Something inside the element must do that lifting: the element is **giving** energy to the charge, and the charge carries it to the rest of the circuit. So $vi$ is the power **delivered** by the element.

![Two cases with the same v and i: current entering the + end means the element absorbs vi; current leaving the + end means it delivers vi](fig:c1-psc-cases)

```definition
**Passive sign convention:** mark the current arrow so that it **enters the + terminal**. Then
$$p = v\,i \quad\text{is the power ABSORBED by the element.}$$
- $p > 0$: the element **absorbs** power (a resistor; a battery being charged; a capacitor being charged).
- $p < 0$: the element **delivers** power (a battery driving a lamp).
```

```formula
**Two-line rule:**
- Current enters the + end ⇒ absorbed power $= +v\,i$.
- Current enters the − end ⇒ absorbed power $= -v\,i$.
And always: $p_{\text{absorbed}} = -\,p_{\text{delivered}}$.
```

Think of it like money. "Absorbed $= -100$ W" means exactly the same as "delivered $= +100$ W", in the same way that "spent ₹ −100" means "earned ₹ 100". It is one fact said in two ways.

The name "passive" comes from passive elements (resistors), which always absorb. With this convention a resistor always comes out with a positive number.

```example A battery being charged
:::given
A $\given{12\ \text{V}}$ battery has $\given{3\ \text{A}}$ entering its + terminal (a charger is pushing current into it).
:::find
The power absorbed by the battery.
:::idea Ask only one thing: at which end does the current go in? Into + means the element **takes** energy, like a phone on its charger.
:::step Current enters the + end, so absorbed power $= +vi$
$p = +12\times3$
:::step Multiply
$p = +36$ W
:::answer
$\ans{p_{\text{abs}} = +36\ \text{W}}$: the battery **takes in** 36 W (stored as chemical energy).
:::more **The one question:** where does the current go in? At the + end: the element receives. This is called the **passive sign convention**: a plus sign means "takes".

**Wrong turns**
- "A battery is a source, so it delivers": the name of an element says nothing. A phone battery on the charger takes energy for two hours.
- Writing −36 W because it is a battery.

**Picture:** the charge comes in at the high side (+) and leaves at the low side (−). It has gone **downhill** inside, so it has left its energy there. The battery has kept it as chemical energy.

**How far does it go?** 36 W for 5 hours: 180 Wh: with 12 V this is 15 Ah ✓ ($3\ \text{A}\times5\ \text{h}$).

**Where you meet it:** in many GATE circuits with two batteries: the stronger one drives current backwards through the weaker one. Then exactly this case appears, and the question is: "power **absorbed** by the 6 V source?"
:::remember **In at +: takes.**
```

```example The same battery driving a load
:::given
The same $\given{12\ \text{V}}$ battery now has $\given{3\ \text{A}}$ leaving its + terminal.
:::find
The power absorbed and the power delivered.
:::idea Now the current comes **out** of +: the battery pushes and gives energy away. The number is the same, only the sign turns.
:::step Current leaves the + end, so it enters the − end: absorbed $= -vi$
$p_{\text{abs}} = -12\times3$
:::step Multiply
$p_{\text{abs}} = -36$ W
:::step Delivered $= -$ absorbed
$p_{\text{del}} = +36$ W
:::answer
$\ans{\text{absorbs } -36\ \text{W, i.e. delivers } 36\ \text{W}}$. Same battery, same 12 V and 3 A: only the direction of the current changed the answer.
:::more **Compare with the example before:** same 12 V, same 3 A. Only the arrow has turned, and with it the answer: +36 becomes −36.

| current at the + end | absorbs | delivers |
|---|---|---|
| goes in | +36 W | −36 W |
| comes out | −36 W | +36 W |

So "absorbs −36 W" and "delivers 36 W" are two ways of saying one thing, as "a loss of −5 rupees" is a gain of 5.

**Wrong turns**
- Answering 36 W when the question says *absorbed*: the examiner wants the sign. Underline the word **absorbed** or **delivered** in the question.
- Turning the sign twice.

**Quick rule without a formula:** arrow out of the + end: a source at work. Arrow into the + end: a load.
:::remember **Out at +: gives. Absorbs −36 W = gives 36 W.**
```

```example An unknown element
:::given
An element has $\given{v = 8\ \text{V}}$ with + at the top. A current of $\given{2\ \text{A}}$ flows **upward** through it (it enters at the bottom).
:::find
Is it a load or a source? How much power?
:::idea Do not look at the kind of element, look at the arrow. Inside, the current climbs from − to +: uphill. Only a source can push uphill.
:::step The bottom is the − end, so the current enters the − end: absorbed $= -vi$
$p_{\text{abs}} = -8\times2$
:::step Multiply
$p_{\text{abs}} = -16$ W
:::answer
$\ans{\text{It delivers } 16\ \text{W}}$: it is acting as a **source**. Sense check: inside it, the current is pushed from − (low) to + (high), i.e. uphill. Only a source can do that ✓.
:::more **Why uphill needs a source:** charge runs by itself only from high to low, like water. If the current inside runs from − to +, somebody must lift it: a pump. In a circuit the pump is a battery, a generator or a solar cell.

**Wrong turns**
- "2 A flows upward, + is on top, so it goes to +: plus sign." What counts is where it **enters**: at the bottom, the − end.
- Forgetting to answer both parts: what is it, **and** how much.

**Check by turning the arrow:** 2 A upward is the same as −2 A downward. Now the arrow enters the + end: $p = 8\times(-2) = -16$ W ✓ the same.

**Could it be a resistor?** Never: a resistor always takes. So if a resistor seems to deliver, you have made a sign mistake somewhere: a good alarm bell.
:::remember **Uphill inside: source.**
```

```example Negative numbers in the data
:::given
An element is marked $v = \given{-5\ \text{V}}$ (+ at the top) and $i = \given{3\ \text{A}}$ with the arrow entering the top.
:::find
The power absorbed.
:::idea The marks on the drawing are only names. Use the rule with the marks as drawn and let the minus sign do its own work.
:::step Arrow enters the + end, so absorbed $= +vi$; put in the signed values
$p = (-5)\times3$
:::step Multiply
$p = -15$ W
:::answer
$\ans{p_{\text{abs}} = -15\ \text{W}}$: it delivers 15 W. The minus sign in $v$ means the bottom is really 5 V higher; the real current goes into the real − end. Use the rule with the **marked** signs and let the numbers carry their own signs.
:::more **Do not repair the drawing.** Many students first turn the marks round (because −5 V looks ugly), then turn the arrow too, and then lose count. Leave everything as drawn and put in the numbers **with** their signs. The formula does the thinking.

**Wrong turns**
- "Voltage negative, so take 5": gives +15 W: absorbs. Wrong.
- Turning mark **and** sign: that is turning twice: back at the start.

**Check with the real picture:** −5 V with + on top means: the bottom is 5 V higher. The current enters on top: at the real low end, and climbs to the high end: uphill: it delivers 15 W ✓.

**The four cases:** $v$ and $i$ both plus: takes. Both minus: $(-)(-) = +$: takes. One of them minus: gives. This is just the table of signs from school.
:::remember **Never turn a mark and a sign at once.**
```

```watchout
**"Supplied" or "absorbed"?** Some questions say "power supplied" but write the options as **absorbed** power (a source shown as a negative number), because books such as Sadiku list absorbed powers. Work out both sets: absorbed powers, and supplied powers (the same numbers with the opposite sign). If only one set appears among the options, that is the intended one. If both appear, go by the exact words of the question.
```

## Power balance (conservation of energy)

Energy cannot be created or destroyed. A circuit is a closed system: no energy comes in from outside except through its own sources, which are part of the circuit. So, at **every instant**, whatever power some elements give out must be taken in by the others. Nothing can pile up anywhere else.

```formula
**Power balance** (for a complete circuit, at every instant):
$$\sum p_{\text{absorbed}} = 0 \qquad\Longleftrightarrow\qquad \text{total power delivered} = \text{total power absorbed}$$
```

This is also called **Tellegen's balance**. It is a powerful check: after solving any circuit, add up the absorbed powers of all its elements. If the total is not zero, there is a mistake somewhere.

![A 10 V source driving 2 A through 5 ohm: the source absorbs -20 W, the resistor absorbs +20 W, and the sum is zero](fig:c1-power-balance)

```example Power balance in the simplest circuit
:::given
A $\given{10\ \text{V}}$ source drives $\given{2\ \text{A}}$ through a $5\ \Omega$ resistor (see the figure above).
:::find
The absorbed power of each element, and the sum.
:::idea Energy cannot vanish. What the source gives must turn up in the resistor, so all absorbed powers add up to zero.
:::step Source: the current leaves its + end, so absorbed $= -vi$
$-10\times2 = -20$ W
:::step Resistor: the current enters its + end (the end joined to the source's +), so absorbed $= +vi$
$+10\times2 = +20$ W
:::step Add
$-20 + 20 = 0$
:::answer
$\ans{\sum p_{\text{abs}} = 0}$ ✓. The source delivers 20 W and the resistor turns 20 W into heat.
:::more **Where does the energy go?** The source lifts each coulomb by 10 J. In the resistor it falls down the same 10 J and turns them into heat. After one round it is back with nothing left, ready for the next lift.

**Use it as a free check:** after solving any circuit, add all powers. If the sum is not zero, there is a mistake. It costs half a minute and saves marks.

**Wrong turns**
- Adding sizes without signs: 40 W.
- Leaving out an element, for example a current source with a voltage across it.

**Change one thing:** put a second 5 Ω in series: the current falls to 1 A: source −10 W, resistors +5 and +5 ✓ zero again. In parallel instead: 4 A: −40, +20, +20 ✓.

**The name:** this is **Tellegen's theorem** in its simplest form. It holds for every circuit, even with diodes, because it needs only KCL and KVL.
:::remember **Sum of all powers = 0: the best check of any circuit.**
```

If you are given only **part** of a circuit (a few elements), the sum of their absorbed powers need **not** be zero. The rest of the circuit can give power to that part or take power from it.

```example Three elements that are only part of a circuit
:::given
A current of $\given{5\ \text{A}}$ flows left to right along a chain of three elements: (1) a 50 V element, the current entering its + end; (2) a 30 V element, the current entering its − end; (3) a 20 V element, the current entering its + end.
:::find
The total power absorbed by the three.
:::idea Take each element alone: in at + gives plus, in at − gives minus. Then add. As this is only a part of a circuit, the sum need not be zero.
:::step Element 1: enters + ⇒ $+vi$
$+50\times5 = +250$ W
:::step Element 2: enters − ⇒ $-vi$
$-30\times5 = -150$ W
:::step Element 3: enters + ⇒ $+vi$
$+20\times5 = +100$ W
:::step Add
$250 - 150 + 100 = 200$ W
:::answer
$\ans{200\ \text{W absorbed}}$ by these three together. The total is not zero, and that is fine: the rest of the circuit supplies these 200 W.
:::more **Why is the sum not zero here?** You look at only a part of a circuit, like at three rooms of a house. More may come in than goes out; the rest of the house makes up for it. Zero is guaranteed only for the **whole** circuit.

**Another way:** first add the voltages along the chain, with sign: $50 - 30 + 20 = 40$ V, then $40\times5 = 200$ W ✓. One multiplication instead of three. This works because the current is the same everywhere in a chain.

**Wrong turns**
- $50 + 30 + 20 = 100$ V: 500 W: the 30 V element is entered at its − end.
- Saying "one element is a source, so the total must be zero".

**Read it like a road:** driving with the current, you meet + first: you go down (energy is left). You meet − first: you go up (energy is given).
:::remember **Zero only for the whole circuit.**
```

## Energy

Power is a rate. To get the energy used over a time, we add up the power over that time. If the power is constant at $P$ for a time $t$, the energy is simply $w = P\times t$: the area of a rectangle of height $P$ and width $t$ on a power–time graph. If the power changes, cut the time into thin strips $dt$; each strip gives $p\,dt$; adding them is an integral. This is the same "area" idea we used for charge in lesson 1.

```formula
$$w = \int_{t_1}^{t_2} p\,dt \qquad (\text{constant power: } w = P\,t)$$
**Energy = area under the power–time graph.** Unit: joule (J).
$$1\ \text{kWh} = 1000\ \text{W}\times3600\ \text{s} = 3.6\times10^6\ \text{J} = 3.6\ \text{MJ}$$
(1 kWh is the "unit" on an electricity bill.)
```

![A power graph that rises from 0 to 60 W in 10 s and stays at 60 W till 30 s: the triangle gives 300 J and the rectangle 1200 J, 1500 J in all](fig:c1-energy-area)

```example Energy from a power graph
:::given
The power into a device rises in a straight line from 0 to $\given{60\ \text{W}}$ in the first 10 s, then stays at 60 W until $t = 30$ s (figure above).
:::find
The energy taken in 30 s.
:::idea Energy is the area under the power graph. Cut it into shapes you know: a triangle, then a rectangle.
:::step Triangle from 0 to 10 s: $\tfrac12\times\text{base}\times\text{height}$
$\tfrac12\times10\times60 = 300$ J
:::step Width of the flat part
$30 - 10 = 20$ s
:::step Rectangle from 10 to 30 s
$60\times20 = 1200$ J
:::step Add
$300 + 1200 = 1500$ J
:::answer
$\ans{w = 1500\ \text{J} = 1.5\ \text{kJ}}$. Sense check: had it been 60 W for the full 30 s we would get 1800 J; the slow start saves half of the first $60\times10 = 600$ J, i.e. 300 J, and $1800 - 300 = 1500$ ✓.
:::more **Another way:** average power in the ramp is 30 W for 10 s: 300 J. Then 60 W for 20 s: 1200 J ✓.

**Wrong turns**
- Using 30 s for the flat part: $60\times30 = 1800$, plus 300 = 2100 J. The flat part begins only at 10 s.
- $\frac12\times30\times60 = 900$ J: treating the whole as one triangle.

**As a trapezium:** parallel sides 20 s (top) and 30 s (bottom), height 60: $\frac12(20 + 30)\times60 = 1500$ ✓: one line.

**In units of your bill:** 1500 J is only 0.0004 kWh: one unit is 3.6 million joules. So a joule is a very small amount: lifting an apple by one metre.

**Where you meet it:** daily load curves of a power station: energy = area under the MW curve, load factor = this area ÷ the full rectangle (here $1500/1800 = 0.83$).
:::remember **Area under p = energy.**
```

```example Finding the voltage from heat produced
:::given
A constant current of $\given{3\ \text{A}}$ flows for $\given{20\ \text{s}}$ through a heater, and $\given{1.8\ \text{kJ}}$ of heat is produced.
:::find
The voltage across the heater.
:::idea Heat ÷ time gives power, power ÷ current gives voltage. Walk back one step at a time.
:::step Constant power, so $P = w/t$
$P = 1800\div20 = 90$ W
:::step $P = v\,i$, so $v = P/i$
$v = 90\div3 = 30$ V
:::answer
$\ans{v = 30\ \text{V}}$. Check: $w = v\,i\,t = 30\times3\times20 = 1800$ J ✓.
:::more **One line instead of two:** $v = \dfrac{w}{i\,t} = \dfrac{1800}{3\times20} = 30$ V.

**Wrong turns**
- 1.8 instead of 1800: kilo-joule not changed: gives 0.03 V. Such a tiny voltage at a heater should wake you up.
- Using $v = iR$: R is not given.

**More from the same numbers:** the resistance: $30/3 = 10\ \Omega$; check $i^2Rt = 9\times10\times20 = 1800$ J ✓.

**Change one thing:** heat the same 1.8 kJ in half the time with the same voltage: then 6 A are needed.

**The chain to remember:** energy → (÷ time) → power → (÷ current) → voltage. Any question of this family is a walk along this chain, forwards or backwards. Write down the units at each step and you cannot get lost: J → W → V.
:::remember **w = v · i · t.**
```

```example Electricity bill
:::given
A $\given{100\ \text{W}}$ lamp is used $\given{5\ \text{hours}}$ a day for $\given{30\ \text{days}}$.
:::find
The energy used, in kWh and in joules.
:::idea The meter counts kilowatts × hours. First all hours of the month, then times the power.
:::step Total hours
$5\times30 = 150$ h
:::step Energy in watt-hours
$100\times150 = 15\,000$ Wh
:::step Convert to kWh (divide by 1000)
$15$ kWh
:::step Convert to joules ($1$ kWh $= 3.6\times10^6$ J)
$15\times3.6\times10^6 = 54\times10^6$ J
:::answer
$\ans{15\ \text{kWh} = 54\ \text{MJ}}$ (15 "units" on the bill).
:::more **What does it cost?** With, say, 7 rupees per unit: $15\times7 = 105$ rupees a month for one lamp. An LED lamp with the same light needs about 10 W: 1.5 units.

**Wrong turns**
- Leaving out the 30 days: 0.5 kWh is the use of **one** day.
- $100\times150 = 15\,000$ kWh: forgot to divide by 1000: this would be a small factory.
- Mixing kW and kWh: kW is the speed, kWh the distance.

**Quick rule:** 100 W for 10 hours = 1 unit. Here 150 hours = 15 times 10 hours: 15 units ✓: no calculation needed.

**Where you meet it:** energy meters: "600 revolutions per kWh": the 15 units would turn the disc 9000 times. And tariffs: so much per kW of demand, so much per kWh of energy.
:::remember **100 W for 10 hours = 1 unit.**
```

```example Power that changes with time
:::given
An element has a constant $\given{v = 10\ \text{V}}$ across it and a current $\given{i = 2t}$ A entering its + end, from $t = 0$.
:::find
The power at $t = 3$ s, and the energy absorbed from 0 to 3 s.
:::idea Voltage fixed, current rising: so the power rises too. For the energy take the area under the power line, a triangle.
:::step $p = v\,i$ at every instant
$p = 10\times2t = 20t$ W
:::step At $t = 3$ s
$p = 20\times3 = 60$ W
:::step The graph of $20t$ is a triangle from 0 to 3 s: area $= \tfrac12\times3\times60$
$w = 90$ J
:::answer
$\ans{p(3) = 60\ \text{W},\ w = 90\ \text{J}}$. By integration: $\int_0^3 20t\,dt = 10t^2\big|_0^3 = 90$ J ✓.
:::more **Another way:** average power from 0 to 3 s is half of 60: 30 W. Times 3 s: 90 J ✓.

**Wrong turns**
- $w = 60\times3 = 180$ J: the end value was not there all the time.
- $p = 10\times2 = 20$ W: forgot the t.
- Energy with $\frac12$ of the wrong thing: the triangle has base 3 and height 60.

**What kind of element is it?** The voltage is constant, the current grows: a coil on a battery: $L = v/(di/dt) = 10/2 = 5$ H. And its stored energy at 3 s: $\frac12\times5\times6^2 = 90$ J ✓ the same number. So the 90 J are not lost: they sit in the magnetic field.

**Change one thing:** for how long until 1000 J? $10t^2 = 1000$: 10 s. Energy grows with the **square** of time, power only in a straight line.
:::remember **At one moment: p = vi. Over time: area.**
```

## Summary of this lesson

```formula
| Idea | Formula / rule |
|---|---|
| Instantaneous power | $p = v\,i$ (because J/C × C/s = J/s) |
| Passive sign convention | current enters + ⇒ $vi$ = absorbed power |
| Absorbed vs delivered | $p_{\text{abs}} = -p_{\text{del}}$ |
| Power balance | $\sum p_{\text{abs}} = 0$ for a complete circuit |
| Energy | $w = \int p\,dt$ = area under $p$–$t$; $1\ \text{kWh} = 3.6\ \text{MJ}$ |
```

## How the exam asks it

```remember
- Find the + sign, then see where the arrow goes. Enters + ⇒ $+vi$ absorbed. Enters − ⇒ $-vi$ absorbed.
- A negative absorbed power means the element is a source at that moment.
- A battery can absorb (being charged) or deliver (driving a load): look at the current, not at the symbol.
- Complete circuit: absorbed powers add to zero. Part of a circuit: they need not.
- Energy is the area under the power graph; $w = vit$ for constant values.
```

```watchout
- Read "supplied" and "absorbed" carefully; work out both sets of numbers and match the options.
- When $v$ or $i$ is given as a negative number, keep its sign inside the formula; do not "fix" it by hand.
```

**Typical GATE-style question:** *An element has 10 V across it, and 2 A leaves its + terminal. The element (A) absorbs 20 W (B) delivers 20 W (C) absorbs 5 W (D) delivers 5 W.* The current leaves the + end, so absorbed $= -10\times2 = -20$ W, i.e. it delivers 20 W. **Answer: (B).**
