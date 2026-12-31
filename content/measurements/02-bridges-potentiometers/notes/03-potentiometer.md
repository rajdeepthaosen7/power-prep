Put a voltmeter across an old torch cell. It may show 1.3 V though the cell's true emf is 1.5 V. The voltmeter is not lying. To move its needle it took a current from the cell, and that current lost some volts inside the cell's own resistance. To see the true emf you must take **no current at all**. But how can a meter read anything without current? Use the bridge idea again: do not read, **balance**.

## The DC potentiometer

Imagine two tanks of water joined by a pipe. If the levels are equal, no water flows in the pipe. So you can find the unknown level by raising a **known** level until the flow stops. A potentiometer does this with voltage.

![The dc potentiometer](fig:me2-pot)

1. A **working battery** sends a steady current through a uniform wire. The voltage falls evenly along the wire, so many millivolts for each millimetre. The wire is now a "ruler" marked in volts.
2. The unknown emf is joined to one end of the wire and, through a galvanometer, to a **slider**.
3. Move the slider. If the wire's voltage at that point is lower than the emf, current flows one way; if higher, the other way. At one point G reads **zero**.
4. There, the drop over the length $l$ equals the unknown emf exactly.

At that moment no current leaves the unknown cell. So nothing is lost inside it, and we find its true **emf**. The potentiometer behaves like a voltmeter of **infinite resistance**.

```remember
- A potentiometer is a **null** instrument. Basically it **compares two voltages**.
- At balance it takes **no current** from the source, so it measures the true **emf**.
```

## Standardization

The ruler must first be given its marks. For that we use a **standard cell**, whose emf is known exactly (the Weston cadmium cell, 1.0186 V). Balance the standard cell first and note its length $l_1$. Then balance the unknown and note $l_2$. The volts per millimetre are the same both times:

```formula
$$\frac{E_1}{E_2} = \frac{l_1}{l_2}$$
```

```example Test cell emf
:::given
Standard cell 1.18 V balances at 600 mm; test cell balances at 680 mm.
:::find
Emf of the test cell.
:::idea The wire is like a ruler for volts. The known cell tells what one millimetre is worth.
:::step Volts per mm: $1.18/600$
$1.967$ mV/mm
:::step $E = 680\times1.967$ mV
$1.337$ V
:::answer
About 1.34 V. (The slide-wire length and 2 V range do not enter.)
:::more **Measuring a man against a door frame** that was marked with another man of known height.

**Wrong turns**
- $1.18\times\dfrac{600}{680} = 1.04$: the longer length belongs to the larger emf.
- 2 V/1000 mm used: the working battery is unknown: just for this reason one standardises with the standard cell.

**Why is it so exact?** At balance no current flows through the cell: one reads its true emf, without the inner drop. A voltmeter always takes some current and reads a little less.

**With the inner resistance:** put 5 Ω across the test cell: balance at 640 mm: $r = 5\left(\dfrac{680}{640} - 1\right) = 0.31$ Ω: the standard next question.

**No balance point found?** (1) The working battery is smaller than the cell; (2) polarity turned round: the needle always goes to one side.

**Measuring current:** let it flow through a standard resistor and measure the drop: 0.1 Ω, 425 mm: $0.836/0.1 = 8.4$ A.

**Longer wire:** fewer mV per mm: finer reading.
:::remember **E₂/E₁ = l₂/l₁.** At balance no current is drawn.
```

The working battery slowly runs down, so the check with the standard cell is repeated from time to time.

## Sources of error and their cures

When the balance is perfect, even a few microvolts matter. And there is a hidden source of microvolts. Wherever two different metals touch, for example at the copper leads and the slider, a small voltage appears if one joint is warmer. This is a **stray thermal emf**.

How do you remove something you cannot see? Reverse **both** the supply and the unknown, and balance again. The two wanted voltages have changed sign, but the thermal emf depends only on temperature, so it has **not** changed sign. In one reading it added and in the other it subtracted. Take the **average** and it is gone.

```remember
Take a second reading with the **polarities reversed** and average: this removes **stray thermal emfs**. (Not ripple, not stray magnetic fields.)
```

## Uses of the DC potentiometer

Once you can measure a voltage very exactly, you can measure almost everything else.

- **A voltmeter** is calibrated by comparing it directly. High voltages are first cut down in a known ratio by a **volt-ratio box**.
- **A current** is passed through a standard resistance, and the drop is measured.
- **A resistance** is found with great precision: put it in series with a standard resistance, so that both carry the **same** current, and compare the two drops. Then $R = S \times V_R/V_S$. No current goes into the potentiometer leads, so lead resistance does no harm, even for very low resistances.
- **A wattmeter** is calibrated with it, using phantom loading (chapter 3).

```remember
**Precision** measurement of resistance: the **potentiometer method**.
```

## AC potentiometers

On ac, two voltages can be equal in size and still not cancel, if they are out of step. So an ac potentiometer must balance **size and phase**, just like an ac bridge. There are two ways to describe an arrow on paper, and there are two instruments.

```remember
| Type | Gives | Like |
|---|---|---|
| **Polar** (Drysdale) | magnitude and angle | length and direction; uses a phase shifter |
| **Coordinate** (Gall) | in-phase and quadrature parts | $x$ and $y$; uses two slide wires |
```

And there is one more difficulty: there is no standard cell for ac. So the working current is set on dc with a standard cell, read on a **dynamometer** ammeter, and then the same reading is set on ac. A dynamometer reads the same on both, so it is the **transfer instrument** (chapter 1, lesson 6).

## How the exam asks it

- Potentiometer: null type; compares two voltages; takes no current at balance.
- $E_1/E_2 = l_1/l_2$. The wire's total length and the 2 V range do not matter.
- Reverse and average: thermal emfs. Precision resistance: potentiometer method.
- **Not** a null method: the megger. Null methods: dc and ac potentiometers, Kelvin and Wheatstone bridges.

**Typical GATE-style question:** A dc potentiometer is preferred for measuring emf because at balance (A) it draws maximum current (B) it draws no current from the source being measured (C) its wire has no resistance (D) it needs no standard cell. Answer: (B)
