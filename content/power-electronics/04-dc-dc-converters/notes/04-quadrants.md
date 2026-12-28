A buck chopper can only push current **out** of a positive output: positive voltage, positive current. That is enough to run a dc motor forward, but not to **brake** it (send its energy back to the source) or to run it in **reverse**. Choppers are grouped into five classes, A to E, by which signs of output voltage and current they can give.

## Why one chopper is not enough

Draw the output voltage $V_o$ upward and the output current $I_o$ to the right. Each **quadrant** of this plane is one way of working. For a dc motor ($V_o$ = armature voltage, $I_o$ = armature current):

| Quadrant | $V_o$ | $I_o$ | Power $V_oI_o$ | Motor |
|---|---|---|---|---|
| I | + | + | to the load | motoring forward |
| II | + | − | back to the source | braking forward (regenerative) |
| III | − | − | to the load | motoring in reverse |
| IV | − | + | back to the source | braking in reverse |

A switch and a diode can each carry current one way only. So the circuit decides which quadrants are possible: to get negative current you need a device that conducts the other way, and to get negative voltage you need a path that connects the load the other way round.

## The five chopper classes

![The five chopper classes on the Vo-Io plane](fig:pe4-quadrants)

```definition
- **Class A** (first quadrant): the plain step-down chopper. $V_o \ge 0$, $I_o \ge 0$. Power flows only to the load.
- **Class B** (second quadrant): a step-up chopper working backwards. The switch shorts the load (whose emf $E$ drives the current), then the diode lets the stored energy flow back into the source. $V_o \ge 0$, $I_o \le 0$: **regenerative braking**.
- **Class C** (quadrants I and II): class A and class B together (two switches, two diodes in one leg). Current can reverse, voltage cannot: motoring and braking in one direction.
- **Class D** (quadrants I and IV): two switches and two diodes in a bridge, switched together. Voltage can reverse, current cannot.
- **Class E** (all four quadrants): a full bridge of four switches with four diodes. Voltage and current can each be either sign.
```

```formula
- Class B (regenerative): the motor emf $E$ is pushed into the source; while S is on the current builds up in L; $V_o = (1 - D)V_s$ on average.
- Class D: $V_o = (2D - 1)V_s$, positive for $D > 0.5$, negative for $D < 0.5$.
```

```remember
- Only **class E** can work with both voltage and current negative (quadrant III).
- Class C: current reverses. Class D: voltage reverses.
```

```example Worked example 1: both voltage and current negative
:::given
Choppers of type A, C, D and E.
:::find
Which can work with both output voltage and current negative.
:::idea Draw the cross of V and I and mark where each type can stand.
:::step Negative V and negative I
that is quadrant III
:::step Which classes reach it
A: I only; C: I and II; D: I and IV; E: all four
:::answer
**Type E.**
:::remember **A: I. B: II. C: I, II. D: I, IV. E: all four.**
```

## Reading a two-switch leg
<!-- exam: gate -->

A leg of two switches (each with an anti-parallel diode) across a dc source can make the middle point either $V_s$ or 0. GATE likes to gate both switches and ask what the load sees. The trick: **the direction of the load current decides which device conducts**. A gated switch conducts only if the current wants to flow its way. If not, the anti-parallel diode of the **other** switch carries the current.

For a load current flowing **out** of the middle point:
- the upper switch can carry it (middle point at $V_s$);
- the lower switch cannot (it conducts only downward into the − rail), so when the upper switch is off, the **lower diode** carries it (middle point at 0).

So the leg behaves exactly like a class A buck, and the gate signal of the lower switch makes no difference.

```example Worked example 2: a current source fed from a two-switch leg
:::given
A 20 V source feeds a leg of $S_1$ (with diode $D_1$, + rail to the middle point) and $S_2$ (with diode $D_2$, middle point to the − rail). A 5 A constant current source draws current from the middle point to the − rail. In each 10 µs period, $S_1$ is gated from 0 to 3 µs and $S_2$ from 5 to 8 µs.
:::find
The average voltage across the 5 A source.
:::idea First the current's direction; it says whether transistor or diode conducts.
:::step Which way does the current flow?
out of the middle point, so only $S_1$ or $D_2$ can carry it
:::step 0 to 3 µs
$S_1$ conducts: 20 V
:::step 3 to 10 µs
the current freewheels through $D_2$: 0 V ($S_2$'s gate pulse changes nothing)
:::step Average
$20 \times 3/10$
:::answer
**6 V.**
:::remember **The leg: top part → V, bottom part → 0.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks which chopper class works in which quadrant, for example which type gives negative voltage and negative current (Junior Manager APGCL 2023: type E).

```remember
- A: I. B: II. C: I + II. D: I + IV. E: all four.
- Quadrant II and IV = regenerative braking (power back to the source).
```

### What GATE asks
<!-- exam: gate -->

GATE gives a leg or bridge of switches with gate signals and asks for the average output. Decide first which devices **can** carry the load current; a gated switch that the current cannot use changes nothing.
