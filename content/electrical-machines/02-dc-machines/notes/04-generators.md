## Where does the field current come from?

Every DC machine needs a **field current** to make its flux. The question "who supplies this current?" sorts DC machines into families. Remember it once and it works for generators and motors alike.

![The four ways to excite a DC machine](fig:em2-excitation)

**1. Separately excited.** The field is fed from a **separate** DC source (a battery or another supply). The field current does not depend on the machine at all. Neat and easy to control, but you need that extra supply.

**2. Self-excited.** The machine feeds **its own** field from its own armature. There are three ways to connect it.

- **Shunt:** the field is connected **across** (in parallel with) the armature. It gets the full terminal voltage $V$, so to keep its current small it has **many turns of thin wire** and a **high resistance**. Its current is only about 2 to 5 % of the rated current.
- **Series:** the field is in **series** with the armature, so the **whole armature current** flows through it. To avoid a big voltage drop it has **few turns of thick wire** and a **very low resistance**.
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

Inside the armature an emf $E$ is generated (topic 2: $E = P\phi ZN/60A$). But when current flows out to the load, some voltage is lost inside the machine before it reaches the terminals:

- the drop in the armature resistance, $I_aR_a$;
- the drop at the brush contacts, $V_{brush}$ (often about 1 V per brush, so 2 V in all; often neglected);
- in a series machine, the drop in the series field, $I_aR_{se}$.

So what reaches the terminals is **less** than what is generated.

```formula
$$V = E - I_aR_a - V_{brush}\qquad(\text{generator})$$
**Shunt generator:** $I_a = I_L + I_{sh}$, where $I_{sh} = V/R_{sh}$.
**Series generator:** $I_a = I_{se} = I_L$, and $V = E - I_a(R_a + R_{se})$.
**Long-shunt compound:** $I_a = I_{se} = I_L + I_{sh}$.
```

Why $I_a = I_L + I_{sh}$ in a shunt generator: the armature is the only source. Its current splits at the terminals: most goes to the load ($I_L$), a little goes into its own field ($I_{sh}$).

```example Worked example 1: emf of a shunt generator
A shunt generator supplies a load of $\given{50\ \text{A}}$ at $\given{230\ \text{V}}$. Shunt field resistance $\given{115\ \Omega}$, armature resistance $\given{0.1\ \Omega}$. Neglect brush drop. Find the generated emf.
:::given $I_L = 50$ A, $V = 230$ V, $R_{sh} = 115\ \Omega$, $R_a = 0.1\ \Omega$
:::find $E$
:::step Field current. $\fx{I_{sh} = V/R_{sh}}$
$230 \div 115 = 2$ A
:::step Armature current. $\fx{I_a = I_L + I_{sh}}$
$50 + 2 = 52$ A
:::step Drop in the armature.
$52 \times 0.1 = 5.2$ V
:::step Generated emf. $\fx{E = V + I_aR_a}$
$230 + 5.2 = 235.2$ V
:::answer $\ans{E = 235.2\ \text{V}}$
```

```example Worked example 2: series generator
A series generator delivers $\given{40\ \text{A}}$ at $\given{250\ \text{V}}$. Armature resistance $\given{0.15\ \Omega}$, series field resistance $\given{0.1\ \Omega}$, brush drop $\given{2\ \text{V}}$. Find the generated emf.
:::given $I = 40$ A, $V = 250$ V, $R_a = 0.15\ \Omega$, $R_{se} = 0.1\ \Omega$, $V_{brush} = 2$ V
:::find $E$
:::step In a series machine one current flows everywhere.
$I_a = I_{se} = I_L = 40$ A
:::step Total resistance in the path.
$0.15 + 0.1 = 0.25\ \Omega$
:::step Resistive drop.
$40 \times 0.25 = 10$ V
:::step Add all drops to $V$. $\fx{E = V + I_a(R_a + R_{se}) + V_{brush}}$
$250 + 10 + 2 = 262$ V
:::answer $\ans{E = 262\ \text{V}}$
```

## Generator or motor? Ask who is bigger

Connect a DC machine to mains of fixed voltage $V$. Whether it acts as a generator or a motor depends only on **its emf $E$ compared with $V$**, like two batteries connected face to face.

- If $E > V$: the machine pushes current **into** the mains. It is a **generator**: $E = V + I_aR_a$.
- If $E < V$: the mains push current **into** the machine. It is a **motor**: $E = V - I_aR_a$.

You can make the same machine switch from motor to generator just by driving it faster (raising $E$) or by strengthening its field.

```example Worked example 3: emf needed to feed the mains
A DC machine is connected to $\given{220\ \text{V}}$ mains. $R_a = \given{0.2\ \Omega}$. It must supply $\given{100\ \text{A}}$ to the mains. What emf must it generate? What would the emf be if it took 100 A from the mains as a motor?
:::given $V = 220$ V, $R_a = 0.2\ \Omega$, $I_a = 100$ A
:::find $E$ as generator and as motor
:::step Armature drop.
$100 \times 0.2 = 20$ V
:::step Generator: $E$ must be above $V$. $\fx{E = V + I_aR_a}$
$220 + 20 = 240$ V
:::step Motor: $E$ is below $V$. $\fx{E = V - I_aR_a}$
$220 - 20 = 200$ V
:::answer $\ans{240\ \text{V as generator; 200 V as motor}}$
```

## How a shunt generator builds up its own voltage

Here is a puzzle. A shunt generator feeds its own field. But before it starts, there is no voltage, so no field current, so no flux, so no voltage. How does it ever start?

The answer is the small magnetism left in the iron from the last time it was used: the **residual magnetism** (Chapter 1, the B-H loop: when the current goes to zero, $B$ does not go to zero).

![Voltage build-up of a shunt generator](fig:em2-buildup)

Follow the figure. The curved line is the **open-circuit characteristic (OCC)**, also called the **magnetisation curve**: the emf $E$ the machine generates for each value of field current $I_f$, at a fixed speed. It starts a little above zero (residual flux), rises straight, then bends over as the iron saturates.

The straight line from the origin is the **field-resistance line**: $V = I_f R_f$. For a given field current, it tells you what voltage is needed to push that current through the field.

Now the build-up, step by step:

1. The armature turns. The residual flux gives a small emf, a few volts.
2. This emf drives a small current through the shunt field.
3. If the field is connected the right way, this current makes flux that **adds to** the residual flux.
4. More flux → more emf → more field current → more flux. The voltage climbs, like a staircase between the two lines.
5. It stops where the OCC meets the field-resistance line. Beyond that point the iron is saturated, so the extra field current gives almost no extra emf.

Now raise the field resistance. The line gets **steeper**. At one particular value it lies exactly along the straight part of the OCC. Then there is no crossing point and the voltage cannot build up. This value is the **critical field resistance**.

```definition
- **OCC (magnetisation curve):** emf $E$ against field current $I_f$, at constant speed, with no load.
- **Critical field resistance $R_c$:** the slope of the straight (initial) part of the OCC. If the field-circuit resistance is **more** than $R_c$, the voltage will not build up.
- **Critical speed $N_c$:** for a given field resistance, the speed below which the voltage will not build up. (Lower speed lowers the whole OCC, so its slope becomes less than $R_f$.)
```

```formula
At the critical speed, the OCC slope just equals $R_f$:
$$\frac{N_c}{N} = \frac{R_f}{R_c}$$
$R_c$ is read from the OCC at speed $N$.
```

```example Worked example 4: critical speed
From the OCC at $\given{1000\ \text{rpm}}$, the critical field resistance is $\given{200\ \Omega}$. The field circuit resistance is $\given{150\ \Omega}$. Find the critical speed.
:::given $N = 1000$ rpm, $R_c = 200\ \Omega$, $R_f = 150\ \Omega$
:::find $N_c$
:::step Use the ratio. $\fx{N_c = N \times R_f/R_c}$
$1000 \times 150 \div 200 = 750$ rpm
:::answer $\ans{N_c = 750\ \text{rpm}}$. Run it slower than this and it will not build up.
```

### Why a shunt generator fails to build up

```remember
1. **No residual magnetism** (a new machine, or one that has lost it). Cure: **flash the field**, i.e. connect it to a battery for a moment.
2. **Field connected the wrong way**: the field current's flux **opposes** the residual flux and kills it. Cure: swap the two field leads.
3. **Field resistance above critical** (e.g. the field rheostat set too high). Cure: reduce it.
4. **Speed below critical speed**, or the machine turning the **wrong way** (same effect as reversed field leads).
5. **Series generator:** the load circuit is open, so no current can flow through the field. Close the load. (A shunt generator builds up best on **no load**; a series generator needs a load.)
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

**Shunt.** $V$ falls **more** than in the separately excited case. The same two reasons apply, plus a third: when $V$ falls, the field current $V/R_{sh}$ also falls, so the flux falls, so $V$ falls further. If you keep reducing the load resistance, the current reaches a maximum (the breakdown point) and then the curve turns back, and on a dead short the current is small. A shunt generator is fairly steady, so it is used for battery charging and lighting.

**Series.** At no load there is no current, so no field: only the residual voltage. As load rises, the field current (= load current) rises, so $V$ **rises** with load, until saturation. Because of this rising voltage it is used as a **booster** on DC feeders, to make up the line drop.

**Cumulative compound.** The shunt field gives the basic voltage. The series field adds flux as load rises, making up the drops. Depending on how many series turns there are:

- **over-compound:** full-load voltage is **higher** than no-load (to make up a long feeder's drop);
- **flat (level) compound:** full-load voltage **equals** no-load voltage;
- **under-compound:** full-load voltage is a little **lower** than no-load.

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
Small regulation means a steady voltage. A flat-compound generator has **zero** regulation.
```

## Generators in parallel (a short note)

Two DC generators can share a load when connected in parallel. Shunt generators share load well, because their falling curves make them stable. Compound generators need an **equaliser bar**, a thick, low-resistance link joining the ends of their series fields, so that a rise in one machine's current is shared by both series fields. Without it, one machine would grab the load and could drive the other as a motor.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Shunt field: many turns, thin wire, high resistance. Series field: few turns, thick wire, low resistance.
- Generator $V = E - I_aR_a$; on mains, $E > V$ → generator, $E < V$ → motor.
- Shunt generator: $I_a = I_L + I_{sh}$.
- Build-up needs: residual flux, correct field connection, $R_f < R_c$, speed $> N_c$.
- Critical resistance = slope of the initial OCC; it is a **maximum** allowed resistance. Critical speed is a **minimum** speed.
- Series generator voltage **rises** with load → booster. Differential compound falls steeply → **welding**.
- Flat compound → zero regulation. Compound generators in parallel need an **equaliser**.
```

```watchout
- Don't forget the field current when finding $I_a$ in a shunt generator.
- Reversing both the field and the rotation leaves polarity unchanged.
- A series generator will not build up on open circuit; a shunt generator builds up best on no load.
```
