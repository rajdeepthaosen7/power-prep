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
:::more **A car on a road:** forward driving, forward braking, reverse driving, reverse braking: four squares.

**Wrong turns**
- C: two quadrants, but I and II: current turns round, voltage stays.
- D: I and IV: voltage turns round, current stays.
- B alone: II.

**With a motor in mind**

| quadrant | V | I | car |
|---|---|---|---|
| I | + | + | drives forward |
| II | + | − | brakes forward |
| III | − | − | drives backward |
| IV | − | + | brakes backward |

**Which for what?** A: pump or fan; C: metro train or e-rickshaw with recovery of energy; D: a lifting magnet (quick switching off); E: lift, robot, CNC axis.

**E is an H bridge:** four transistors, four diodes; half of it is C.

**Memory:** "C for current changes".

**Controlled rectifiers:** full converter: I and IV like D; dual converter: all four like E.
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
:::more **The current is the boss, the gate only a request.**

**Wrong turns**
- (20 · 3)/10 with S₂ "pulls to 0 only from 5 to 8 µs": and between 3 and 5 "half voltage" 10 V: 8 V: wrong: the 5 A must flow somewhere: through D₂.
- 20 · 0.8.

**Which part carries what?** S₁: 1.5 A mean; D₂: 3.5 A; S₂ and D₁: nothing at all, although S₂ gets its gate pulse.

**If the source pushed 5 A into the point instead:** S₂ or D₁ carry: S₂ on 5 to 8: 0 V; the rest D₁: 20 V: mean 14 V ✓. With the same gate signals another voltage: this is the "dead time" error of inverters: in the gaps the direction of the current decides.

**Power taken from the 20 V:** 1.5 · 20 = 30 W = 6 · 5 ✓.

**Why dead time at all?** Both switches on for even 1 µs short the source.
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
