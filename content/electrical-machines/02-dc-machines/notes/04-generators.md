## Where does the field current come from?

Every DC machine needs a **field current** to make its flux. The question "who supplies this current?" sorts DC machines into families. Remember it once and it works for generators and motors alike.

![The four ways to excite a DC machine](fig:em2-excitation)

**1. Separately excited.** The field is fed from a **separate** DC source (a battery or another supply). The field current does not depend on the machine at all. Neat and easy to control, but you need that extra supply.

**2. Self-excited.** The machine feeds **its own** field from its own armature. There are three ways to connect it.

- **Shunt:** the field is connected **across** (in parallel with) the armature. It gets the full terminal voltage $V$, so to keep its current small it has **many turns of thin wire** and a **high resistance**. Its current is only about 2 to 5 % of the rated current. Many turns × small current still gives plenty of ampere-turns.
- **Series:** the field is in **series** with the armature, so the **whole armature current** flows through it. To avoid a big voltage drop it has **few turns of thick wire** and a **very low resistance**. Few turns × large current again gives plenty of ampere-turns.
- **Compound:** it has **both** a shunt field and a series field on each pole.
  - **Cumulative compound:** the series field's flux **helps** (adds to) the shunt field's flux.
  - **Differential compound:** the series field's flux **opposes** the shunt field's flux.
  - **Short shunt:** the shunt field is connected directly across the armature only. **Long shunt:** it is connected across the armature plus the series field.

```definition
- **Separately excited:** field fed from an outside DC source.
- **Shunt:** field in parallel with armature; many turns, thin wire, high resistance.
- **Series:** field in series with armature; few turns, thick wire, low resistance.
- **Compound:** both fields. **Cumulative** = series field aids shunt field; **differential** = series field opposes.
```

A **permanent-magnet** DC machine has magnets instead of a field winding. It behaves like a separately excited machine whose flux is fixed.

## The generator's voltage equation

Inside the armature an emf $E$ is generated (topic 2: $E = P\phi ZN/60A$). But when current flows out to the load, some voltage is lost inside the machine before it reaches the terminals. It is like water pressure in a pipe: the pump makes a certain pressure, but some is lost pushing the water through the pipe itself.

- The drop in the armature resistance, $I_aR_a$ ($R_a$ is a fraction of an ohm, e.g. 0.1 Ω).
- The drop at the brush contacts, $V_{brush}$ (often about 1 V per brush, so 2 V in all; often neglected).
- In a series or compound machine, the drop in the series field, $I_{se}R_{se}$.

So what reaches the terminals is **less** than what is generated.

![Current paths in shunt, series and long-shunt compound generators](fig:em2-gen-currents)

```formula
$$V = E - I_aR_a - V_{brush}\qquad(\text{generator})$$
**Shunt generator:** $I_a = I_L + I_{sh}$, where $I_{sh} = V/R_{sh}$.
**Series generator:** $I_a = I_{se} = I_L$, and $V = E - I_a(R_a + R_{se})$.
**Long-shunt compound:** $I_a = I_{se} = I_L + I_{sh}$, and $V = E - I_a(R_a + R_{se})$.
**Short-shunt compound:** $I_{se} = I_L$, $I_a = I_L + I_{sh}$, and $V = E - I_aR_a - I_LR_{se}$.
```

Why $I_a = I_L + I_{sh}$ in a shunt generator: the armature is the only source. Its current splits at the terminals: most goes to the load ($I_L$), a little goes into its own field ($I_{sh}$). Use Kirchhoff's current law at the top node and it falls out.

```example Worked example 1: emf of a shunt generator
A shunt generator supplies a load of $\given{50\ \text{A}}$ at $\given{230\ \text{V}}$. Shunt field resistance $\given{115\ \Omega}$, armature resistance $\given{0.1\ \Omega}$. Neglect brush drop. Find the generated emf.
:::given $I_L = 50$ A, $V = 230$ V, $R_{sh} = 115\ \Omega$, $R_a = 0.1\ \Omega$
:::find $\find{E}$
:::idea The armature feeds the load **and** its own field. And it must make a little more than 230 V, for its own drop.
:::step Field current. $\fx{I_{sh} = V/R_{sh}}$
$230 \div 115 = 2$ A
:::step Armature current. $\fx{I_a = I_L + I_{sh}}$
$50 + 2 = 52$ A
:::step Drop in the armature.
$52 \times 0.1 = 5.2$ V
:::step Generated emf. $\fx{E = V + I_aR_a}$
$230 + 5.2 = 235.2$ V
:::answer $\ans{E = 235.2\ \text{V}}$. Sense check: the emf is only about 2 % above the terminal voltage, as expected for a small $R_a$.
:::more **A baker who eats from his own bread:** he bakes 52, sells 50.

**Wrong turns**
- I_a = 50 − 2: that is the motor.
- I_sh = 235/115.
- E = V − I_aR_a.
- Brush drop per brush or in total? "1 V per brush": 2 V; "2 V total".

**Power list:** produced 235.2 × 52 = 12.23 kW; armature heat 270 W; field 460 W; load 11.5 kW ✓ sum 12.23.

**What if the load is removed?** I_a = 2 A: drop falls, V rises to about 235 V, thus the field gets stronger, V rises a little more: 240 to 245.

**The drooping curve has three causes:** armature drop, armature reaction, and lower field current because V fell. A separately excited generator has only the first two: a favourite comparison.

**At a short circuit** V = 0, field 0: only the remanence drives the current: the shunt generator protects itself.
:::remember **I_a = I_L + I_sh. E = V + I_aR_a.**
```

```example Worked example 2: series generator
A series generator delivers $\given{40\ \text{A}}$ at $\given{250\ \text{V}}$. Armature resistance $\given{0.15\ \Omega}$, series field resistance $\given{0.1\ \Omega}$, brush drop $\given{2\ \text{V}}$. Find the generated emf.
:::given $I = 40$ A, $V = 250$ V, $R_a = 0.15\ \Omega$, $R_{se} = 0.1\ \Omega$, $V_{brush} = 2$ V
:::find $\find{E}$
:::idea One road for the current: armature, field, load. Add all drops to the terminal voltage.
:::step In a series machine one current flows everywhere.
$I_a = I_{se} = I_L = 40$ A
:::step Total resistance in the path.
$0.15 + 0.1 = 0.25\ \Omega$
:::step Resistive drop.
$40 \times 0.25 = 10$ V
:::step Add all drops to $V$. $\fx{E = V + I_a(R_a + R_{se}) + V_{brush}}$
$250 + 10 + 2 = 262$ V
:::answer $\ans{E = 262\ \text{V}}$
:::more **One pipe, three narrow places:** all losses in a row.

**Wrong turns**
- I_sh looked for: there is none.
- 2 V × 40.
- R_se in parallel.

**At no load** E ≈ 0 (only remanence): no current, no field. So the voltage **rises** with the load at first: that is why it was used as a booster at the end of long dc lines, never for lamps.

**Power:** produced 262 × 40 = 10.48 kW; given 10 kW; heat 400 W; brushes 80 W ✓.

**Two series generators in parallel** are unstable: the one that takes more gets a stronger field and takes still more: repair: an **equaliser bar** between the series fields, or crossed fields. The same for compound machines: asked often.

**As a brake:** a series motor of a tram becomes such a generator; but only if the field is turned over first, otherwise it kills its own remanence.
:::remember **Series: one current. The brush drop is counted once.**
```

```example Worked example 3: long-shunt compound generator
A long-shunt compound generator supplies $\given{60\ \text{A}}$ at $\given{250\ \text{V}}$. $R_{sh} = \given{125\ \Omega}$, $R_a = \given{0.1\ \Omega}$, $R_{se} = \given{0.05\ \Omega}$. Neglect brush drop. Find the generated emf.
:::given $I_L = 60$ A, $V = 250$ V, $R_{sh} = 125\ \Omega$, $R_a = 0.1\ \Omega$, $R_{se} = 0.05\ \Omega$
:::find $\find{E}$
:::idea Long shunt: the shunt field lies across the terminals, so it sees 250 V. The series field carries the whole armature current.
:::step Shunt field current (long shunt: it sits across the terminals). $\fx{I_{sh} = V/R_{sh}}$
$250 \div 125 = 2$ A
:::step Armature current, which also flows in the series field.
$60 + 2 = 62$ A
:::step Resistance of armature plus series field.
$0.1 + 0.05 = 0.15\ \Omega$
:::step Drop.
$62 \times 0.15 = 9.3$ V
:::step Emf. $\fx{E = V + I_a(R_a + R_{se})}$
$250 + 9.3 = 259.3$ V
:::answer $\ans{E = 259.3\ \text{V}}$
:::more **The question behind it:** before or behind the series field: where is the shunt field tapped?

**Wrong turns**
- Shunt field with 259.3 V.
- Series field with 60 A: this would be short shunt.

**As short shunt with the same numbers:** voltage across the shunt field: 250 + 60 × 0.05 = 253 V; I_sh = 2.02 A; I_a = 62.02; E = 253 + 6.2 = 259.2 V: only 0.1 V difference: in practice unimportant, in exams it counts.

**What is the series field for?** It adds flux with load: lifts the voltage: flat-compound: full-load = no-load voltage; over-compound for long lines; under-compound; **differential**: the series field works against: strongly drooping: welding generator.

**If the field is too strong,** a low resistance (diverter) is put in parallel to the series field.

**Turned into a motor** a cumulative compound generator becomes differential, as only the series current changes its direction: a well-known trap.
:::remember **Long: I_se = I_a. Short: I_se = I_L.**
```

## Generator or motor? Ask who is bigger

Connect a DC machine to mains of fixed voltage $V$. Whether it acts as a generator or a motor depends only on **its emf $E$ compared with $V$**, like two batteries connected face to face. The bigger one pushes current into the smaller one.

![The same machine on the mains: E above V makes it a generator, E below V a motor](fig:em2-e-vs-v)

- If $E > V$: the machine pushes current **into** the mains. It is a **generator**: $E = V + I_aR_a$.
- If $E < V$: the mains push current **into** the machine. It is a **motor**: $E = V - I_aR_a$.

The current is set by the gap between them: $I_a = (E - V)/R_a$ as a generator, $(V - E)/R_a$ as a motor. Because $R_a$ is tiny, a gap of only a few volts gives a large current.

You can make the same machine switch from motor to generator just by driving it faster (raising $E$) or by strengthening its field.

```example Worked example 4: emf needed to feed the mains
A DC machine is connected to $\given{240\ \text{V}}$ mains. $R_a = \given{0.25\ \Omega}$. It must supply $\given{80\ \text{A}}$ to the mains. What emf must it generate? What would the emf be if it took 80 A from the mains as a motor?
:::given $V = 240$ V, $R_a = 0.25\ \Omega$, $I_a = 80$ A
:::find $\find{E}$ as generator and as motor
:::idea Current flows out only if the machine pushes harder than the mains; it flows in when the mains push harder.
:::step Armature drop.
$80 \times 0.25 = 20$ V
:::step Generator: $E$ must be above $V$. $\fx{E = V + I_aR_a}$
$240 + 20 = 260$ V
:::step Motor: $E$ is below $V$. $\fx{E = V - I_aR_a}$
$240 - 20 = 220$ V
:::answer $\ans{260\ \text{V as generator; 220 V as motor}}$. Since $E$ is proportional to speed, the generator must run $260/220 = 1.18$ times faster than the motor, with the same field.
:::more **Two people at a door:** the stronger decides where it moves.

**Wrong turns**
- Drop always added.
- 260/240.
- 220 V and 260 V exchanged.

**What if E = 240 V exactly?** No current: "floating".

**By which handle does it change over?** Field up → E up → it delivers. Field down → it takes: so in a battery system one hand wheel decides. And the shaft: the generator needs a driver; without one it slows, E falls below V, and it goes on as a motor in the **same** direction: a separately excited or shunt machine changes over gently.

**Power flow:** generator: mains get 240 × 80 = 19.2 kW, shaft gives 20.8 kW + losses. Motor: takes 19.2 kW, develops 17.6 kW.

**Regenerative braking** is this: a lowering crane drives the motor above its no-load speed: E > V: energy back into the mains.

**The 18% speed difference** is asked as "ratio of speeds": E ratio (over flux ratio).
:::remember **Generator: E above V. Motor: E below V.** The same drop, other sign.
```

## How a shunt generator builds up its own voltage

Here is a puzzle. A shunt generator feeds its own field. But before it starts, there is no voltage, so no field current, so no flux, so no voltage. How does it ever start?

The answer is the small magnetism left in the iron from the last time it was used: the **residual magnetism** (Chapter 1, the B-H loop: when the current goes to zero, $B$ does not go to zero).

![Voltage build-up of a shunt generator](fig:em2-buildup)

Follow the figure. The curved line is the **open-circuit characteristic (OCC)**, also called the **magnetisation curve**: the emf $E$ the machine generates for each value of field current $I_f$, at a fixed speed. It starts a little above zero (residual flux), rises straight, then bends over as the iron saturates.

The straight line from the origin is the **field-resistance line**: $V = I_f R_f$, where $R_f$ is the total field-circuit resistance (winding plus rheostat). For a given field current, it tells you what voltage is needed to push that current through the field.

Now the build-up, step by step:

1. The armature turns. The residual flux gives a small emf, a few volts.
2. This emf drives a small current through the shunt field.
3. If the field is connected the right way, this current makes flux that **adds to** the residual flux.
4. More flux → more emf → more field current → more flux. The voltage climbs, like a staircase between the two lines.
5. It stops where the OCC meets the field-resistance line. Beyond that point the iron is saturated, so the extra field current gives almost no extra emf.

![Build-up as a staircase, and the gap that drives it](fig:em2-buildup-steps)

### Why it climbs, and why it stops: the field circuit equation

The field winding has resistance $R_f$ and a large inductance $L_f$ (many turns on iron). At no load, the generated emf $E$ is applied straight across it. Kirchhoff's voltage law round the field circuit says: emf = resistance drop + inductance drop.

$$E = I_fR_f + L_f\frac{dI_f}{dt}$$

Rearrange:

$$L_f\frac{dI_f}{dt} = E - I_fR_f$$

Read this slowly. $E$ is the height of the OCC; $I_fR_f$ is the height of the field line. Their **gap** is the voltage "left over" to make the field current grow.

- While the OCC is **above** the field line, the gap is positive, so $dI_f/dt > 0$: the field current, and with it the voltage, keeps growing.
- Where the two lines **meet**, the gap is zero, so $dI_f/dt = 0$: the current stops changing. That is the final voltage.
- If the field line is **above** the OCC everywhere, the gap is negative from the start and the current can never grow: no build-up.

The bigger the gap, the faster the build-up; a large $L_f$ makes it slower. It takes a few seconds in a real machine.

### Critical field resistance

Now raise the field resistance. The line gets **steeper**. At one particular value it lies exactly along the straight part of the OCC. Then there is no gap to drive the growth, and the voltage cannot build up. This value is the **critical field resistance**.

```definition
- **OCC (magnetisation curve):** emf $E$ against field current $I_f$, at constant speed, with no load.
- **Critical field resistance $R_c$ (ohms):** the slope of the straight (initial) part of the OCC. If the field-circuit resistance is **more** than $R_c$, the voltage will not build up.
- **Critical speed $N_c$ (rpm):** for a given field resistance, the speed below which the voltage will not build up. (Lower speed lowers the whole OCC, so its slope becomes less than $R_f$.)
```

### Critical speed, derived
<!-- gate: skip -->

At a fixed field current, $E$ is proportional to speed (topic 2, $E$ goes with $\phi N$). So if we run the machine slower, every point of the OCC shrinks in the same ratio, and so does its starting slope.

![Lowering the speed shrinks the OCC; at the critical speed its starting slope just equals the field line](fig:em2-critical-speed)

- At speed $N$ the starting slope is $R_c$.
- At speed $N_c$ the starting slope is $R_c \times N_c/N$.
- Build-up just fails when this slope equals the field resistance: $R_c \times N_c/N = R_f$.

```formula
At the critical speed, the OCC slope just equals $R_f$:
$$\frac{N_c}{N} = \frac{R_f}{R_c}\qquad\Longrightarrow\qquad N_c = N\,\frac{R_f}{R_c}$$
$R_c$ is read from the OCC at speed $N$.
```

```example Worked example 5: critical resistance and critical speed
On the OCC at $\given{1000\ \text{rpm}}$, the straight part passes through $\given{100\ \text{V}}$ at $\given{0.5\ \text{A}}$. The field circuit resistance is $\given{150\ \Omega}$. Find the critical field resistance and the critical speed.
:::given $N = 1000$ rpm, straight part: 100 V at 0.5 A, $R_f = 150\ \Omega$
:::find $\find{R_c}$ and $\find{N_c}$
:::idea The field must make enough voltage to feed itself. The steepest line that still touches the curve is the critical resistance; at lower speed the curve sinks.
:::step Slope of the straight part. $\fx{R_c = E/I_f}$
$100 \div 0.5 = 200\ \Omega$
:::step Ratio of resistances.
$150 \div 200 = 0.75$
:::step Critical speed. $\fx{N_c = N \times R_f/R_c}$
$1000 \times 0.75 = 750$ rpm
:::answer $R_c = \ans{200\ \Omega}$, $N_c = \ans{750\ \text{rpm}}$. Run it slower than 750 rpm, or raise the field resistance above 200 Ω at 1000 rpm, and it will not build up.
:::more **A rumour that grows only if each listener tells it to more than one other:** below that it dies out.

**Wrong turns**
- $N_c = 1000\times\dfrac{200}{150}$: 1333: upside down. Ask: does it build up at 1000? Yes (150 < 200). So the critical speed must be lower ✓.
- Critical resistance at another speed the same: no: R_c ∝ N: at 750 rpm: 150 Ω.
- R_f only the winding: the field rheostat counts too.

**Five conditions for build-up:** remanence; right polarity of the field to the rotation; R_f < R_c; N > N_c; (for shunt) load not too heavy: a short circuit at the terminals prevents it; for **series** just the opposite: the load must be connected.

**Repairs:** no remanence: "flash" the field with a battery. Wrong polarity: exchange the field leads, or turn the other way.

**Picture:** field line = slope R_f; the curve scaled down with the speed until it just lies on the line.
:::remember **R_c = slope of the straight part. N_c = N·R_f/R_c.**
```

```example Worked example 6: how high will it build up?
The same machine at $\given{1000\ \text{rpm}}$ has these OCC points: $(I_f, E) = (0.5, 100), (1.0, 190), (1.5, 240), (2.0, 260)$. With $R_f = \given{150\ \Omega}$, find the no-load voltage it settles at.
:::given the OCC table, $R_f = 150\ \Omega$
:::find the crossing of the OCC and the field line
:::idea The voltage climbs as long as the machine makes more than the field needs. It stops where the curve and the field line cross.
:::step Field line at each point. $\fx{V = I_f R_f}$
$75, 150, 225, 300$ V
:::step Gap OCC minus line at 1.5 A and 2.0 A.
$240 - 225 = +15$; $260 - 300 = -40$
:::step The gap changes sign between 1.5 A and 2.0 A. Fraction of the way across (straight-line guess):
$15 \div (15 + 40) = 0.273$
:::step Field current at the crossing.
$0.5 \times 0.273 = 0.136$
$1.5 + 0.136 = 1.64$ A
:::step Voltage there.
$1.64 \times 150 = 245.5$ V
:::answer About $\ans{245\ \text{V}}$. Sense check: it lies between 240 V and 260 V on the bent (saturated) part of the curve, as it should.
:::more **A ball rolls up the hill between two walls until there is no room:** the gap between the curves drives the growth.

**Wrong turns**
- Last point of the table taken: 260 V.
- E/I = 150 looked up without the interpolation.

**Exactly with a straight line between the two points:** E = 240 + 40(I − 1.5); 150I = 180 + 40I: I = 1.636 A, V = 245.5 ✓ the same.

**Change R_f:** 130 Ω: at 2 A: 260 V: just there: V = 260 V. With 190 Ω: line meets at 1 A: 190 V. With 200 Ω or more: collapse. So small changes near R_c change V a lot: no good regulation there: the working point must lie on the bend.

**At another speed** first scale all E values: 900 rpm: 90, 171, 216, 234: crossing at 150 Ω: at 1.5 A: 216 < 225: below: about 1.35 A, 203 V. Speed −10%, voltage −17%: the self-excited machine exaggerates.

**GATE:** often a straight-line OCC such as E = 40 + 60I with a given R_f: just solve.
:::remember **Build-up ends at OCC = I_f R_f.** Saturation sets the point.
```

### Why a shunt generator fails to build up
<!-- gate: skip -->

```remember
1. **No residual magnetism** (a new machine, or one that has lost it). Cure: **flash the field**, i.e. connect it to a battery for a moment.
2. **Field connected the wrong way**: the field current's flux **opposes** the residual flux and kills it. Cure: swap the two field leads.
3. **Field resistance above critical** (e.g. the field rheostat set too high). Cure: reduce it.
4. **Speed below critical speed**, or the machine turning the **wrong way** (same effect as reversed field leads).
5. **Too heavy a load** at start: the load pulls the terminal voltage down so the field never gets going. A shunt generator builds up best on **no load**.
6. **Series generator:** the load circuit is open, so no current can flow through the field. Close the load. (A series generator **needs** a load, and its load resistance must be below its own critical value.)
```

## Polarity of a generator

The direction of the generated emf depends on two things (right-hand rule): the **direction of the flux** and the **direction of rotation**.

```remember
- Reverse **either** the field **or** the rotation → polarity reverses.
- Reverse **both** → polarity stays the same.
- A self-excited generator simply run backwards does **not** give reversed polarity. The field current then opposes the residual flux and the voltage fails to build up.
```

## External characteristics: what happens to $V$ as load rises

The **external characteristic** (or load characteristic) is the curve of terminal voltage $V$ against load current $I_L$, at constant speed. It tells you how steady the voltage is.

![External characteristics of DC generators](fig:em2-gen-external)

**Separately excited.** As load rises, $V$ falls slightly. Two reasons: the $I_aR_a$ drop rises, and armature reaction weakens the flux a little.

**Shunt.** $V$ falls **more** than in the separately excited case. The same two reasons apply, plus a third: when $V$ falls, the field current $V/R_{sh}$ also falls, so the flux falls, so $V$ falls further.

**Why the shunt curve turns back.** Keep reducing the load resistance. At first the current rises. But each rise pulls $V$ down, and that weakens the field. Near the knee of the OCC a small fall in field current causes a big fall in emf. There comes a point (the **breakdown point**) where reducing the load resistance makes $V$ fall so fast that $I_L = V/R_L$ actually **falls**. The curve bends back towards the origin. On a dead short, $V = 0$, so the shunt field gets nothing; only the residual flux is left, so the short-circuit current is **small**. A shunt generator protects itself against a short in this way.

![The full shunt external characteristic, showing the breakdown point and the small short-circuit current](fig:em2-shunt-ext)

A shunt generator is fairly steady in its normal working range, so it is used for battery charging and lighting.

**Series.** At no load there is no current, so no field: only the residual voltage. As load rises, the field current (= load current) rises, so $V$ **rises** with load, until saturation. Because of this rising voltage it is used as a **booster** on DC feeders, to make up the line drop. (Past saturation, armature reaction and the $I(R_a+R_{se})$ drop win and the voltage falls again.)

**Cumulative compound.** The shunt field gives the basic voltage. The series field adds flux as load rises, making up the drops. Depending on how many series turns there are:

- **over-compound:** full-load voltage is **higher** than no-load (to make up a long feeder's drop);
- **flat (level) compound:** full-load voltage **equals** no-load voltage;
- **under-compound:** full-load voltage is a little **lower** than no-load.

A **diverter** (a low resistance across the series field) takes part of the current away from the series field and so sets the level of compounding.

**Differential compound.** The series field **opposes** the shunt field, so $V$ falls **steeply** as load rises. The current stays nearly constant over a range: just what **arc welding** wants.

```formula
| Generator | $V$ as load rises | Use |
|---|---|---|
| Separately excited | falls slightly | wide voltage control, Ward-Leonard, lab tests |
| Shunt | falls more than separately excited | battery charging, lighting |
| Series | **rises** (till saturation) | **booster** on DC feeders |
| Cumulative compound | level / rising / slightly falling | general supply, over-compound for long feeders |
| Differential compound | falls **steeply** | **arc welding** |
```

```definition
**Voltage regulation** of a generator:
$$\%\ \text{regulation} = \frac{V_{NL} - V_{FL}}{V_{FL}}\times 100$$
$V_{NL}$ = terminal voltage at no load, $V_{FL}$ = at full load, same speed and field setting. Small regulation means a steady voltage. A flat-compound generator has **zero** regulation; an over-compound one has **negative** regulation.
```

```example Worked example 7: regulation
A shunt generator gives $\given{240\ \text{V}}$ at no load and $\given{220\ \text{V}}$ at full load. Find its regulation.
:::given $V_{NL} = 240$ V, $V_{FL} = 220$ V
:::find % regulation
:::idea How much does the voltage rise when the load is taken off, compared with full load?
:::step Fall in voltage.
$240 - 220 = 20$ V
:::step Divide by the full-load voltage. $\fx{(V_{NL} - V_{FL})/V_{FL}}$
$20 \div 220 = 0.0909$
:::answer $\ans{9.1\ \%}$. Watch the bottom line: it is the **full-load** voltage, not the no-load one ($20/240$ would give 8.3 %).
:::more **How much does the shop price jump when the customers leave?** Always compared with the working price.

**Wrong turns**
- 8.3%: no-load value below the line.
- Negative: for a drooping generator it is positive.

**Better or worse?** Small is good: ideal 0. Shunt 5 to 15%; separately excited 3 to 8%; flat-compound 0; over-compound **negative**.

**Motor side:** speed regulation = (N₀ − N_FL)/N_FL: the same form, with full-load value below.

**Transformer:** in the Indian books often (V_NL − V_FL)/V_NL ("down") or /V_FL ("up"): there the definitions differ; for generators and alternators it is full load below: E − V over V.

**Backwards:** "regulation 9%, full-load 220 V": no load 239.8 V.

**Only from R_a?** 220 V machine with a drop of 10 V would give 4.5%; here 9.1%: the rest is armature reaction and the weaker field: a hint that the machine is shunt.
:::remember **Regulation = (V_NL − V_FL)/V_FL.**
```

## Generators in parallel (a short note)
<!-- gate: skip -->

Two DC generators can share a load when connected in parallel. Shunt generators share load well, because their falling curves make them stable: if one takes more load, its voltage drops, so it hands load back to the other.

Compound generators need an **equaliser bar**, a thick, low-resistance link joining the ends of their series fields. Why? In a cumulative compound machine, more current means more series flux and so **more** voltage. If one machine takes a little extra load, its voltage rises and it takes even more. Without help, one machine would grab the whole load and could drive the other as a motor. The equaliser puts the two series fields in parallel, so a rise in one machine's current is shared by both series fields, and both voltages rise together.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Shunt field: many turns, thin wire, high resistance. Series field: few turns, thick wire, low resistance.
- Generator $V = E - I_aR_a$; on mains, $E > V$ → generator, $E < V$ → motor.
- Shunt generator: $I_a = I_L + I_{sh}$.
- Build-up: $L_f\,dI_f/dt = E - I_fR_f$; needs residual flux, correct field connection, $R_f < R_c$, speed $> N_c$.
- Critical resistance = slope of the initial OCC; it is a **maximum** allowed resistance. Critical speed is a **minimum** speed: $N_c = N R_f/R_c$.
- Shunt external characteristic turns back at the breakdown point; short-circuit current is small.
- Series generator voltage **rises** with load → booster. Differential compound falls steeply → **welding**.
- Flat compound → zero regulation. Compound generators in parallel need an **equaliser**.
```

```watchout
- Don't forget the field current when finding $I_a$ in a shunt generator.
- Reversing both the field and the rotation leaves polarity unchanged.
- A series generator will not build up on open circuit; a shunt generator builds up best on no load.
- Regulation is divided by the **full-load** voltage.
```

**Typical GATE-style question:** *"A shunt generator has a critical field resistance of 240 Ω at 1200 rpm. If its field circuit resistance is 180 Ω, the speed below which it will fail to build up is…"* $N_c = 1200 \times 180/240 =$ **900 rpm**.
