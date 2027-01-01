## The starting problem

Switch on a big cage motor and watch the station lights dip. For a moment the motor pulls **5 to 7 times** its full-load current, at a poor power factor. On a weak supply that current drags the voltage down for everybody else on the bus. A boiler feed pump motor of several megawatts started carelessly could trip other drives in the same station.

Why does a motor that takes a modest current when running take such a huge one when starting? The answer is in the equivalent circuit you met in the last chapter, so let us look at it again, once while running and once at the instant of switching on.

Symbols, one phase, all referred to the stator:
- $V$ = supply phase voltage (volts), for example 230 V.
- $R_1, X_1$ = stator resistance and leakage reactance (ohms), each a fraction of an ohm in a medium motor.
- $R_2', X_2'$ = rotor resistance and rotor leakage reactance at standstill, referred to the stator (ohms).
- $s$ = slip $= (N_s - N)/N_s$, where $N_s$ is the synchronous speed and $N$ the rotor speed (rpm). At standstill $N = 0$, so $s = 1$. At full load $s$ is about 0.02 to 0.05.

The rotor shows up in the circuit as a resistance $R_2'/s$. This one term carries the whole story.

![Equivalent circuit while running (big R2'/s) and at the instant of start (R2'/s = R2', tiny)](fig:em7-blocked-rotor)

**While running**, say at $s = 0.04$: $R_2'/s = R_2'/0.04 = 25R_2'$. That big resistance stands for the mechanical load on the shaft. It limits the current to its normal value.

**At the instant of start**, $s = 1$: $R_2'/s = R_2'$, only the small real rotor resistance. The "load resistance" part has vanished. All that is left to stop the current is the small leakage impedance of the stator and the rotor.

That is exactly a **transformer with its secondary short-circuited**. The stator is the primary, the rotor bars are a secondary joined end to end, and nothing yet takes power out mechanically. It is like trying to start a bicycle in top gear: the pedals barely move, and you have to push with all your strength.

```formula
At standstill ($s = 1$), magnetising branch neglected:
$$I_{st} = \frac{V}{\sqrt{(R_1 + R_2')^2 + (X_1 + X_2')^2}}$$
This is usually **5 to 7 times** the full-load current. Since the reactances are much bigger than the resistances at standstill, the power factor at start is poor (roughly 0.2 to 0.4 lagging).
```

Why is the reactance so big at standstill? The rotor reactance depends on the rotor frequency, which is $sf$ ($f$ = supply frequency, 50 Hz). At $s = 1$ the rotor frequency is the full 50 Hz, so $X_2'$ has its full value. While running at $s = 0.04$ the rotor frequency is only 2 Hz, and the rotor reactance is tiny.

```example Worked example 1: starting current from the impedance
A motor's total standstill impedance per phase is $\given{0.16\ \text{pu}}$ (per unit means "as a fraction of the motor's own base", so rated voltage is 1 pu and full-load current is about 1 pu). Find the starting current at rated voltage.
:::given $Z_{st} = 0.16$ pu, $V = 1$ pu
:::find $I_{st}$
:::idea At standstill nothing but the small impedance holds the current back.
:::step Starting current $\fx{= V / Z_{st}}$
$1 \div 0.16$
:::step Work it out
$6.25$ pu
:::answer $\ans{I_{st} = 6.25\ \text{pu}}$, about six times full-load current. Sense check: this is inside the usual "5 to 7 times" band ✓.
:::more **A door that is hardest to open when nobody pushes back from inside:** at rest the motor has no back pressure, so the current rushes in.

**Wrong turns**
- 0.16 pu: current and impedance mixed.
- 6.25 times the no-load current.
- Full-load impedance used: at full load Z is about 1 pu, because R₂/s is large.

**In ampere:** 15 kW, 415 V, full load about 28 A: start 175 A for some seconds.

**Why is it bad?** For the motor itself 5 s are bearable (heat: 39 times the normal copper loss). For the network it is worse: with a line impedance of 0.02 pu the voltage falls to 0.16/0.18 = 89%: lamps go dim.

**At 90% voltage:** 5.6 pu; torque 81%.

**Typical exam link:** the blocked-rotor test gives just this Z: "at 25% voltage full-load current flows: starting current at full voltage?" 1/0.25 = 4 pu ✓ one line.

**Rule in India:** direct starting is usually allowed up to about 5 to 10 HP on the public network.
:::remember **I_st = 1/Z in pu: 5 to 7 times.**
```

So we have two goals that pull against each other:

1. **Keep the starting current low**, to protect the supply.
2. **Keep enough starting torque**, to get the load moving.

Every starter is a different trade-off between these two. To compare them fairly, we first need one clean link between current and torque.

## Torque from current: why torque goes as I²/s

From the power-flow lesson, the power that crosses the air gap into the rotor is

$$P_g = 3I_2'^2\,\frac{R_2'}{s}$$

where $P_g$ is the air-gap power (watts) and $I_2'$ the rotor current referred to the stator (amperes). The torque is this power divided by the speed of the rotating field, $\omega_s$ (rad/s, for example 157 rad/s for a 4-pole, 50 Hz motor):

$$T = \frac{P_g}{\omega_s} = \frac{3}{\omega_s}\cdot\frac{I_2'^2R_2'}{s}$$

Now look at what can change. $3$, $\omega_s$ and $R_2'$ are fixed for a given cage motor. Only $I_2'$ and $s$ change. And if we neglect the small magnetising current, the stator current $I$ equals the rotor current $I_2'$. So:

$$T \propto \frac{I^2}{s}$$

Apply this twice: once at start ($s = 1$, current $I_{st}$) and once at full load (slip $s_{fl}$, current $I_{fl}$). Divide one by the other, and the fixed parts cancel:

$$\frac{T_{st}}{T_{fl}} = \frac{I_{st}^2/1}{I_{fl}^2/s_{fl}} = \left(\frac{I_{st}}{I_{fl}}\right)^2 s_{fl}$$

```formula
$$T \propto \frac{I^2}{s} \qquad\Rightarrow\qquad \frac{T_{st}}{T_{fl}} = \left(\frac{I_{st}}{I_{fl}}\right)^2 s_{fl}$$
$T_{st}$ = starting torque, $T_{fl}$ = full-load torque, $s_{fl}$ = full-load slip. $I_{st}$ is the current the **motor winding** actually takes at start.
```

There is one more link we need. At standstill the motor is a fixed impedance $Z_{st}$ (the formula above). Current through a fixed impedance is proportional to the voltage across it. And torque goes as current squared (with $s = 1$ fixed). So:

```formula
At standstill, with reduced voltage on the motor:
$$I_{st} \propto V, \qquad T_{st} \propto V^2$$
If the motor voltage is cut to a fraction $x$ of rated, the motor current falls to $x$ and the starting torque to $x^2$ of their direct-on-line (DOL) values.
```

That $x^2$ is the price of every reduced-voltage starter: **halve the voltage and you keep only a quarter of the torque**.

```example Worked example 2: starting torque from the current ratio
A cage motor takes $\given{5}$ times full-load current when switched on directly. Its full-load slip is $\given{3\ \%}$. Find the starting torque as a fraction of full-load torque.
:::given $I_{st}/I_{fl} = 5$, $s_{fl} = 0.03$
:::find $T_{st}/T_{fl}$
:::idea Torque goes with I²·R₂/s. At start s is 1, not 0.03, so much current gives little torque.
:::step Square the current ratio
$5 \times 5 = 25$
:::step Multiply by $\fx{s_{fl}}$
$25 \times 0.03 = 0.75$
:::answer $\ans{T_{st} = 0.75\,T_{fl}}$. A huge current but only three quarters of full-load torque: at standstill most of the current is reactive and makes little torque. Sense check: DOL starting torque of 0.5 to 2 times full load is normal ✓.
:::more **A shouting crowd that moves little:** loud, but not in step.

**Wrong turns**
- 5 · 0.03 = 0.15: the square forgotten.
- 25.
- 5² · (1/0.03).

**Where from?** T ∝ I₂²R₂/s: ratio (I_st² R₂/1)/(I_fl² R₂/s_fl) ✓.

**At full load** one ampere is worth 33 times (1/s) more torque than at start: this is what "in step" means: pf 0.98 against 0.2.

**Table (I ratio 6)**

| s_fl | T_st/T_fl |
|---|---|
| 2% | 0.72 |
| 3% | 1.08 |
| 5% | 1.8 |

So a motor with high efficiency (small slip) starts weakly: the designer's dilemma ✓ solved by double cage and deep bars: they behave like 5% at start and 2% in running.

**The assumption:** the same R₂ at start and running; magnetising current ignored.

**Next step** in each such question: multiply with x² of the starter.
:::remember **T_st/T_fl = (I_st/I_fl)² · s_fl.**
```

```watchout
The current ratio is **squared**, and the slip in the formula is the **full-load** slip, not the starting slip (which is 1). Forgetting the square is the classic slip-up.
```

## 1. Direct-on-line (DOL) starter

Full voltage, straight away. The "starter" is really just a **contactor** (a switch closed by an electromagnet) with an **overload relay** (heater elements that trip it if the current stays high too long) and a **no-volt release** (it drops out if the supply fails, so the motor does not restart by itself when the power returns).

![DOL starter: fuses, main contactor and overload relay, and the line current during the start](fig:em7-dol)

Because the motor gets full voltage, DOL gives the **highest starting torque** a cage motor can have: $T_{st}/T_{fl} = (I_{sc}/I_{fl})^2 s_{fl}$, where $I_{sc}$ is the full-voltage standstill current (the "short-circuit" current of our transformer picture). Every other cage starter lowers the voltage and so lowers this torque.

Why is DOL fine for small motors? A small motor's 6 times current is still only a few tens of amperes, which the supply hardly notices, and its small inertia means the start is over in a second or two. It is used for motors up to about **5 kW**, and for bigger ones wherever the supply is stiff enough to take the current.

## 2. Star–delta starter

A motor built to **run in delta** is connected in **star** for starting, then switched to delta near full speed. Let us work out, one step at a time, what star does to the current and the torque. Call $V_L$ the line voltage and $Z$ the impedance of one winding at standstill.

![Star at start, delta at run: winding voltage, winding current and line current in each](fig:em7-star-delta)

**DOL in delta (the reference):**
1. Each winding sits across two lines, so it gets $V_L$.
2. Winding current $= V_L/Z$.
3. In delta, each line feeds two windings, and the line current is $\sqrt3$ times the winding current: $I_{L,\Delta} = \sqrt3\,V_L/Z$.

**Start in star:**
1. Each winding now sits between a line and the star point, so it gets only $V_L/\sqrt3$.
2. Winding current $= V_L/(\sqrt3 Z)$.
3. In star the line current **is** the winding current: $I_{L,Y} = V_L/(\sqrt3 Z)$.

**Compare the line currents:**
$$\frac{I_{L,Y}}{I_{L,\Delta}} = \frac{V_L/(\sqrt3Z)}{\sqrt3\,V_L/Z} = \frac{1}{\sqrt3\times\sqrt3} = \frac13$$

Notice why it is $1/3$ and not $1/\sqrt3$: we gain **two** factors of $\sqrt3$. One because each winding gets less voltage, and one because in star the line no longer feeds two windings.

**Compare the torques:** torque goes as (winding voltage)$^2$, and the winding voltage fell by $1/\sqrt3$:
$$\frac{T_Y}{T_\Delta} = \left(\frac{1}{\sqrt3}\right)^2 = \frac13$$

```formula
Compared with starting the same motor direct on line in delta:
- Starting **torque** $= \dfrac13$ of DOL torque.
- Starting **line current** $= \dfrac13$ of DOL line current.
- Each winding gets $1/\sqrt3 = 0.577$ of its voltage, so it behaves exactly like an autotransformer starter with tap $x = 0.577$ (58 %).
- $\dfrac{T_{st}}{T_{fl}} = \dfrac13\left(\dfrac{I_{sc}}{I_{fl}}\right)^2 s_{fl}$, with $I_{sc}$ and $I_{fl}$ both taken as delta values.
```

How is the switch-over done in practice? Each winding has **both** ends brought out to the terminal box (six terminals: A1, A2, B1, B2, C1, C2). Three contactors do the job.

![Star-delta starter circuit: main contactor, star contactor S and delta contactor D](fig:em7-star-delta-circuit)

```example Worked example 3: star–delta starting current and torque
A delta-connected motor, started direct on line, would take $\given{210\ \text{A}}$ from the line and give a starting torque of $\given{1.5}$ times full-load torque. Find the line current and the torque with a star–delta starter.
:::given $I_{L,DOL} = 210$ A, $T_{DOL} = 1.5\,T_{fl}$
:::find line current and torque in star
:::idea In star each winding gets less voltage and the line loses the delta's √3 too.
:::step Line current falls to $\fx{1/3}$
$210 \div 3 = 70$ A
:::step Torque falls to $\fx{1/3}$
$1.5 \div 3 = 0.5$
:::answer $\ans{70\ \text{A and}\ 0.5\,T_{fl}}$. Sense check: current and torque fall by the same factor, so the torque per line ampere is unchanged ✓. But half of full-load torque cannot start a fully loaded conveyor.
:::more **Two gears of a bicycle:** begin in the light one, change when it rolls.

**Wrong turns**
- 210/√3 = 121 A: √3 only once.
- 1.5/√3.
- 70 A as phase current of the delta (121 A in direct start).

**Two steps of √3:** winding voltage ÷ √3 → winding current ÷ √3 (121 → 70); and in star line = winding current, while in delta line = √3 × winding (210) ✓: together 3.

**Only for motors** whose windings are made for the full line voltage (400/690 V plate) and with six ends led out ✓ MCQ.

**The moment of change-over:** at about 80% speed; the current jumps for an instant, even above direct start: "open transition".

**Useful for:** fans, pumps, machine tools started empty.

**If the load needs 0.6 T_fl at start:** star-delta fails: autotransformer with 0.8 tap: 0.96 ✓.

**Voltage dip:** a third as well.
:::remember **Star start: line current ⅓, torque ⅓.**
```

```watchout
- Star–delta works only for a motor that **runs in delta** and has all **six** winding ends brought out. A motor that runs in star cannot use it.
- It gives only **one third** of DOL torque, so it suits loads that start light, like fans, pumps and compressors started unloaded, not a loaded conveyor.
- The star and delta contactors must be interlocked: if both closed together, the supply would be short-circuited.
- Trap: the factor is $1/3$ for both current and torque, **not** $1/\sqrt3$.
```

## 3. Autotransformer starter

A 3-phase autotransformer feeds the motor at a tap $x$ of the line voltage (taps of 50, 65 or 80 % are common) for starting. Near full speed the motor is switched to full voltage and the autotransformer is cut out.

![Autotransformer starter: tap x, motor current x I(DOL), line current x² I(DOL)](fig:em7-autotransformer)

Follow the current from the motor back to the supply:

1. **Motor voltage** $= xV$.
2. **Motor current.** The motor at standstill is a fixed impedance, so its current falls in step with its voltage: motor current $= x\,I_{DOL}$, where $I_{DOL}$ is the current it would take on full voltage.
3. **Line current.** An ideal autotransformer neither makes nor wastes power: power in on the supply side = power out on the motor side.
$$V\times I_{line} = (xV)\times(x\,I_{DOL})$$
Cancel $V$ on both sides: $I_{line} = x^2\,I_{DOL}$. (In plain words: a step-down transformer steps the current **up** on its low-voltage side, so the line side carries less current than the motor does, by the same ratio $x$.)
4. **Torque** goes as (motor voltage)$^2$: $T_{st} = x^2\,T_{DOL}$.

```formula
Autotransformer with tap $x$:
- Motor current $= x\,I_{DOL}$.
- **Line current** $= x^2\,I_{DOL}$.
- Starting torque $= x^2\,T_{DOL}$, so $\dfrac{T_{st}}{T_{fl}} = x^2\left(\dfrac{I_{sc}}{I_{fl}}\right)^2 s_{fl}$.
So the **torque per ampere of line current is the same as DOL**: you lose torque and line current in the same proportion.
```

Unlike star–delta, the tap can be chosen, so the designer can pick the torque the load needs. It is used for large motors, and for motors that run in star.

```example Worked example 4: choosing an autotransformer tap
A motor's DOL starting current is $\given{6\ \text{pu}}$ and its DOL starting torque $\given{1.8\ \text{pu}}$. The line current at start must not exceed $\given{2\ \text{pu}}$. Find the tap and the starting torque.
:::given $I_{DOL} = 6$ pu, $T_{DOL} = 1.8$ pu, line limit 2 pu
:::find tap $x$ and $T_{st}$
:::idea The tap lowers the motor voltage by x, and the transformer lowers the line current by x once more.
:::step Line current $\fx{= x^2 I_{DOL}}$, set equal to the limit
$x^2 \times 6 = 2$
:::step Divide by 6
$x^2 = 2 \div 6 = 0.333$
:::step Tap
$x = \sqrt{0.333} = 0.577$ (58 %)
:::step $\fx{T_{st} = x^2 T_{DOL}}$
$0.333 \times 1.8 = 0.6$ pu
:::answer $\ans{58\ \%\ \text{tap; starting torque 0.6 pu}}$ (60 % of full-load torque). Sense check: a 58 % tap is exactly what star–delta does, and here too current and torque both fell to one third ✓.
:::more **A transformer pays twice:** it lowers the voltage, and what the motor takes is taken from the line reduced once more.

**Wrong turns**
- x = 2/6 = 0.33: only one x: torque 0.2.
- T = x · 1.8.
- Motor current 2 pu: it is 0.577 · 6 = 3.46; the line sees 2 ✓.

**What would a reactor do with 2 pu?** x = 0.33: torque 0.2 pu: three times less: next example but one.

**Standard taps** 50, 65, 80%: with 65%: line 2.54 pu; 50%: 1.5 pu, torque 0.45.

**Magnetising current** of the transformer comes on top: 10 to 20%.

**Closed change-over (Korndorfer):** without a pause: part of the winding stays in as a reactor.

**Modern starters:** thyristor soft starter: like a reactor (current ∝ x), cheap; inverter: full torque with 1.5 pu line current: the true solution ✓.

**Check:** same torque per line ampere as direct: 1.8/6 = 0.6/2 = 0.3 ✓.
:::remember **Line current x², torque x².**
```

```example Worked example 5: autotransformer against star–delta
The same motor can be started either by star–delta or by an autotransformer with a $\given{70\ \%}$ tap. Compare the supply current at start.
:::given tap $x = 0.7$; star–delta gives $1/3$ of DOL line current
:::find (autotransformer line current) ÷ (star–delta line current)
:::idea Star–delta is like a fixed tap of 58 %. A 70 % tap gives more of both.
:::step Autotransformer line current $\fx{= x^2 I_{DOL}}$
$0.7 \times 0.7 = 0.49$ of DOL
:::step Divide by the star–delta value
$0.49 \div 0.333$
:::step Work it out
$1.47$
:::answer $\ans{1.47\ \text{times}}$ the star–delta line current. It also gives 1.47 times the torque (0.49 against 0.333 of DOL). Sense check: a 70 % tap is higher than star–delta's 58 %, so both current and torque must come out higher ✓.
:::more **Two staircases with different first steps.**

**Wrong turns**
- 0.7/0.577 = 1.21: only the voltages.
- 0.7/0.333 = 2.1: motor current instead of line current.
- 0.49.

**In direct numbers** (I_DOL = 6 pu): 2.94 and 2.0 pu.

**Which one is better?** Per ampere of the line equal ✓: the autotransformer only allows one to choose. Star-delta costs three contactors, the other also a transformer: 3 to 4 times the price.

**When is the tap equal to star-delta?** x = 1/√3 = 57.7% ✓.

**Tap for full-load torque** with T_DOL = 1.5 T_fl: x² = 0.667: 82%: line 4 pu.

**A common statement question:** "for the same line current an autotransformer gives more torque than a stator resistance" ✓ true; "than star-delta": equal if the tap is 58%.
:::remember **0.49 against 0.33.**
```

## 4. Stator resistance or reactance starter
<!-- gate: skip -->

Resistors or reactors (iron-cored coils) are put in series with each stator line. They drop part of the voltage at start, and are shorted out as the motor speeds up.

![Series reactor starter: one series path, so line current = motor current](fig:em7-stator-reactor)

Let $x$ be the fraction of the supply voltage that reaches the motor at standstill.

1. **Motor current** $= x\,I_{DOL}$, as before, since the standstill motor is a fixed impedance.
2. **Line current.** There is no transformer here, only one series path. So the line current **is** the motor current: $x\,I_{DOL}$.
3. **Torque** $= x^2\,T_{DOL}$, as before.

Now compare with the autotransformer. Both give torque $x^2\,T_{DOL}$, but the line current is $x\,I_{DOL}$ here against $x^2\,I_{DOL}$ there. Since $x$ is less than 1, $x$ is **bigger** than $x^2$ (for example 0.5 against 0.25). So for the same torque, the series starter takes more from the line.

Torque per ampere of line current, compared with DOL: $\dfrac{x^2}{x} = x$. A fraction of DOL, so poorer than every other method.

```example Worked example 6: same torque, two starters
A motor must start with $\given{25\ \%}$ of its DOL torque. Compare the line current taken by a series reactor starter and by an autotransformer starter.
:::given $T_{st} = 0.25\,T_{DOL}$
:::find line current in each case, as a fraction of $I_{DOL}$
:::idea A reactor only lowers the voltage, it does not transform. So for the same torque the line pays more.
:::step Both give torque $\fx{x^2 T_{DOL}}$, so $x^2 = 0.25$
$x = \sqrt{0.25} = 0.5$
:::step Reactor: line current $\fx{= x\,I_{DOL}}$
$0.5\,I_{DOL}$
:::step Autotransformer: line current $\fx{= x^2 I_{DOL}}$
$0.25\,I_{DOL}$
:::answer $\ans{\text{reactor } 0.5\,I_{DOL};\ \text{autotransformer } 0.25\,I_{DOL}}$. For the same torque the reactor starter loads the supply twice as much. Sense check: torque per line ampere for the reactor is $0.25 \div 0.5 = 0.5$ of DOL, which equals $x$ ✓.
:::more **One pays for the ticket, the other for ticket and guide.**

**Wrong turns**
- Both 0.25.
- x = 0.25.
- Reactor 0.707.

**General table (voltage at the motor = x)**

| starter | motor current | line current | torque |
|---|---|---|---|
| resistor, reactor, soft starter | x | x | x² |
| autotransformer | x | x² | x² |
| star-delta | 0.577 | ⅓ | ⅓ |

Learn this table: it solves the whole section ✓.

**Same line current allowed (0.25):** reactor gives torque 0.0625, autotransformer 0.25: four times ✓ the same truth from the other side.

**Why is a reactor still used?** Simple, cheap, and during run-up its voltage drop shrinks by itself as the current falls: smooth.

**Resistor:** as the reactor, but wastes heat; better pf.

**For very large motors** (MW): reactor + capacitor bank.
:::remember **Reactor: I × x, T × x². Auto: both x².**
```

```watchout
Here the **line current equals the motor current**, so it falls only as $x$, while the torque falls as $x^2$. The **torque per ampere of line current is the poorest** of all methods. Used only for small motors, or where a smooth, cheap start matters more than torque. (Strictly, the voltages across the reactor and the motor add as phasors, not as plain numbers, so $x$ is found from the impedances. The $x$ and $x^2$ rules stay the same.)
```

## 5. Rotor resistance starter (slip-ring motors)

All four starters so far work on the **stator**. They lower the voltage, and so they always lower the torque along with the current. A slip-ring (wound-rotor) motor gives us a different handle: its rotor winding ends are brought out through slip rings, so we can add resistance **inside the rotor circuit**.

![Rotor resistance starter: three resistors connected to the rotor through slip rings, with a ganged slider](fig:em7-slipring-starter)

Let us see what this does at standstill. Rotor values per phase, not referred: $E_2$ = rotor emf at standstill (volts), $X_2$ = rotor reactance at standstill (ohms), and $R$ = total rotor-circuit resistance $= R_2 + R_{ext}$ (ohms), where $R_{ext}$ is the added resistance.

**Starting current:**
$$I_{st} = \frac{E_2}{\sqrt{R^2 + X_2^2}}$$
More $R$ makes the bottom bigger, so the current **falls**. Nothing surprising.

**Starting torque:** torque $\propto I^2R/s$ with $s = 1$:
$$T_{st} \propto I_{st}^2R = \frac{E_2^2\,R}{R^2 + X_2^2}$$
Here $R$ is on top **and** on the bottom. Divide top and bottom by $R$:
$$T_{st} \propto \frac{E_2^2}{R + X_2^2/R}$$
The torque is largest when the bottom, $R + X_2^2/R$, is smallest. The two parts $R$ and $X_2^2/R$ multiply to a fixed number ($X_2^2$). Two numbers with a fixed product have their **smallest sum when they are equal** (4 + 4 = 8 is smaller than 2 + 8 = 10 or 1 + 16 = 17, and all three pairs have product 16). So the bottom is smallest when $R = X_2^2/R$, that is, when $R = X_2$.

**The physical reason.** At standstill the rotor frequency is the full 50 Hz, so $X_2$ is large and the rotor current lags its emf by a big angle. A lagging current is out of step with the flux that pushes on it, and most of it makes no torque (like pushing a swing at the wrong moment). Adding resistance brings the current more in step with the emf. The current gets a little smaller, but a much bigger share of it now makes torque. Up to $R = X_2$ the gain wins.

```example Worked example 7: what added rotor resistance buys
A slip-ring motor has, per phase at standstill, $\given{E_2 = 100\ \text{V}}$, $\given{R_2 = 0.05\ \Omega}$, $\given{X_2 = 0.4\ \Omega}$. Compare the starting current and torque with no external resistance and with $\given{R_{ext} = 0.35\ \Omega}$.
:::given $E_2 = 100$ V, $R_2 = 0.05\ \Omega$, $X_2 = 0.4\ \Omega$, $R_{ext} = 0.35\ \Omega$
:::find the change in $I_{st}$ and $T_{st}$
:::idea More rotor resistance: less current, but better in step. So the torque grows.
:::step No external resistance: $R^2 + X_2^2 = 0.05^2 + 0.4^2$
$0.0025 + 0.16 = 0.1625$
:::step Square root
$\sqrt{0.1625} = 0.403\ \Omega$
:::step Current
$100 \div 0.403 = 248$ A
:::step Torque measure $\fx{I^2R}$
$248 \times 248 \times 0.05 = 3075$
:::step With external resistance: $R = 0.05 + 0.35$
$0.4\ \Omega$ (now $R = X_2$)
:::step $R^2 + X_2^2 = 0.16 + 0.16$
$0.32$, square root $0.566\ \Omega$
:::step Current
$100 \div 0.566 = 177$ A
:::step Torque measure $\fx{I^2R}$
$177 \times 177 \times 0.4 = 12\,532$
:::step Ratios: current $177 \div 248$, torque $12\,532 \div 3075$
current $0.71$, torque $4.1$
:::answer $\ans{\text{current falls to 0.71; torque rises to 4.1 times}}$. Sense check: with $R = X_2$ this is the largest possible starting torque, equal to the motor's maximum torque ✓.
:::more **Fewer words, but to the point.**

**Wrong turns**
- "More resistance, less torque": true only beyond R = X.
- Current ratio squared alone: 0.51.
- 0.35 as the total.

**Finished:** second torque measure: 177² · 0.4 = 12,500: 4.07 times, with 71% of the current ✓.

**Per ampere:** 12.4 against 70.7: nearly 6 times better.

**Best possible:** R = X₂ = 0.4 ✓: just this case: maximum torque at start.

**More: R = 0.8:** I = 112 A, 10,000: 80%: less again ✓.

**During run-up** the resistance is taken out in steps, so that the torque stays between two limits: saw-tooth curve.

**Where still used?** Cranes, cement mills, ball mills: heavy start. Price: rings and brushes.

**For a cage motor** the same effect by skin effect: at 50 Hz the current runs in the upper part of deep bars: R₂ three times larger; at 2 Hz it spreads ✓.
:::remember **Best start: R₂ + R_ext = X₂.**
```

As the motor speeds up, the resistance is cut out **step by step**. Each step moves the motor onto a curve whose peak lies at a higher speed. At full speed the rings are shorted and the motor runs like a cage motor, with low slip and high efficiency.

![Cutting out rotor resistance step by step during starting: every curve has the same peak](fig:em7-rotor-start)

```remember
- It **reduces the starting current and increases the starting torque at the same time**: the only method that does both. Extra rotor resistance pushes the torque peak towards standstill without lowering it.
- Maximum torque at starting when $R_2 + R_{ext} = X_2$.
- Possible only with **wound-rotor (slip-ring)** motors. Used for cranes, hoists, crushers and mills that must start under heavy load.
- The cost: the slip-ring motor is dearer, needs brush upkeep, and the resistors waste power while they are in.
```

## 6. Soft starters (and starting with a drive)
<!-- gate: skip -->

A **soft starter** is a reduced-voltage starter built from power electronics. In each line sit **two thyristors back to back** (a thyristor is a switch that conducts in one direction from the moment it is "fired" until its current falls to zero). One handles the positive half-cycles, the other the negative ones.

![Soft starter: back-to-back thyristors, chopped voltage, and the voltage ramp](fig:em7-soft-starter)

By firing each thyristor late in its half-cycle, at an angle $\alpha$ (the **firing angle**, in degrees after the voltage crosses zero), only the tail of each half-wave reaches the motor. Later firing means a smaller rms voltage. The controller starts at a low voltage (say 30 %) and reduces $\alpha$ second by second, so the voltage **ramps** smoothly up to full. A bypass contactor then shorts the thyristors so they do not heat up while the motor runs.

It is still voltage reduction, so the same law holds: **torque goes as $V^2$**, and line current goes as $V$, as in the reactor starter. What it adds is smoothness:
- no sudden steps of current or torque (no jerk on belts, gears and couplings);
- the current can be held at a set limit (for example 3 times full load) during the whole start;
- **soft stop**: ramping the voltage down slowly stops a pump gently and avoids water hammer in the pipes.

A **variable frequency drive** (lesson 2) does even better. It starts the motor at a low frequency, so the synchronous speed is low and the rotor needs only a small slip speed to make torque. The motor works on the steep, efficient part of its curve from the very first moment, giving about **rated torque with about rated current**. Large modern drives are usually started this way.

## Comparing the starters

Put all the results side by side. $I_{sc}$ is the full-voltage standstill current, $I_{fl}$ the full-load current, $s_{fl}$ the full-load slip, $x$ the fraction of voltage reaching the motor.

```remember
| Method | Line current (× DOL) | Torque (× DOL) | $T_{st}/T_{fl}$ | Torque per line ampere |
|---|---|---|---|---|
| DOL | 1 | 1 | $(I_{sc}/I_{fl})^2 s_{fl}$ | reference |
| Star–delta | 1/3 | 1/3 | $\tfrac13(I_{sc}/I_{fl})^2 s_{fl}$ | same as DOL |
| Autotransformer (tap $x$) | $x^2$ | $x^2$ | $x^2(I_{sc}/I_{fl})^2 s_{fl}$ | same as DOL |
| Stator resistor or reactor | $x$ | $x^2$ | $x^2(I_{sc}/I_{fl})^2 s_{fl}$ | **poorest** ($x$ of DOL) |
| Rotor resistance | reduced | **increased** | up to $T_{max}/T_{fl}$ | best of all (slip-ring only) |
| Soft starter | $x$ (smooth ramp) | $x^2$ | as reactor, but stepless | as reactor |
```

![For the same one-third torque, the reactor starter draws the most line current](fig:em7-starter-compare)

```example Worked example 8: one motor, four starters
A cage motor takes $\given{7}$ times full-load current on DOL and has a full-load slip of $\given{3.5\ \%}$. Find $T_{st}/T_{fl}$ with (a) DOL, (b) star–delta, (c) an autotransformer at $\given{60\ \%}$ tap, (d) a stator reactor that limits the line current to $\given{3}$ times full-load current.
:::given $I_{sc}/I_{fl} = 7$, $s_{fl} = 0.035$
:::find $T_{st}/T_{fl}$ for each starter
:::idea One motor, four starters: find DOL once, then multiply.
:::step (a) DOL: $\fx{(I_{sc}/I_{fl})^2 s_{fl}}$, first square
$7 \times 7 = 49$
:::step Multiply by the slip
$49 \times 0.035 = 1.715$
:::step (b) Star–delta: one third of DOL
$1.715 \div 3 = 0.572$
:::step (c) Autotransformer: $x^2$
$0.6 \times 0.6 = 0.36$
:::step Times DOL value
$0.36 \times 1.715 = 0.617$
:::step (d) Reactor: line current = motor current, so $x = 3 \div 7$
$x = 0.4286$
:::step $x^2$
$0.4286 \times 0.4286 = 0.1837$
:::step Times DOL value
$0.1837 \times 1.715 = 0.315$
:::answer $\ans{(a)\ 1.72,\ (b)\ 0.57,\ (c)\ 0.62,\ (d)\ 0.32}$. Sense check: the reactor allows 3 times full-load line current (more than star–delta's $7 \div 3 = 2.33$) yet gives the least torque ✓.
:::more **One patient, four medicines:** find the base value once.

**Wrong turns**
- (d) with x² of the voltage only: 3²· 0.035 = 0.315 directly ✓ quicker: line current = motor current.
- (c) line current 0.6 · 7: it is 0.36 · 7 = 2.52.
- 0.35 for the slip.

**Finished (d):** 0.1837 · 1.715 = 0.315.

**Compare with currents**

| | line current | torque |
|---|---|---|
| DOL | 7 | 1.715 |
| star-delta | 2.33 | 0.572 |
| auto 60% | 2.52 | 0.617 |
| reactor | 3 | 0.315 |

The reactor takes most and gives least ✓.

**Which one can start a load of 0.5 T_fl?** All but the reactor.

**Time to run up** ~ 1/(T_motor − T_load): with 0.572 against 0.5: hardly any surplus: runs up endlessly: choose more.

**Exam speed:** torque from current directly: T/T_fl = (motor current ratio)² · s ✓ for all four.
:::remember **⅓, x², or (limit/I_sc)².**
```

## Reversing and plugging

Swap any **two** supply lines to reverse the rotation. Swapping two lines reverses the phase sequence (A-B-C becomes A-C-B), so the field rotates the other way and drags the rotor with it. Note that B-C-A and C-A-B are **not** reversals: they are the same sequence A-B-C, just started from a different letter.

**Plugging** means doing this swap **while the motor is running**. The field reverses at once, but the rotor, being heavy, is still turning the old way. Let us find the slip. Take the old direction as positive. The new field turns at $-N_s$; the rotor still turns at $+N$. Slip is (field speed − rotor speed) ÷ field speed:

$$s = \frac{-N_s - N}{-N_s} = \frac{N_s + N}{N_s}$$

Just after the swap $N \approx N_s$, so $s \approx 2$. As the rotor slows down, $s$ falls towards 1, which it reaches at standstill.

![Plugging: the operating point jumps from slip about 0 to slip about 2](fig:em7-plugging)

Between slip 2 and slip 1 the motor gives a torque **against** the rotation: a strong brake. The supply must be **cut at zero speed**, or the motor simply starts running backwards. (A zero-speed switch on the shaft is used for this.)

**Why plugging is so hard on the rotor.** The rotor copper loss is (slip) × (air-gap power), and air-gap power is torque × field speed, so

$$\text{rotor loss per second} = s\,T\,\omega_s = T\,(\omega_s + \omega)$$

where $\omega$ is the rotor speed (rad/s). All of the braking torque $T$ goes into pulling the rotor's speed down. Add up the loss over the whole stop, from $\omega = \omega_s$ down to $0$, for a load-free rotor of inertia $J$ (kg·m²). The $\omega_s$ part gives $J\omega_s\times\omega_s = J\omega_s^2$; the $\omega$ part gives $J\omega_s^2/2$ (just the kinetic energy given back). The total is $\tfrac32J\omega_s^2$, which is **three times** the stored kinetic energy $\tfrac12J\omega_s^2$. (The adding-up is a short integral; take the result if you prefer.) So plugging heats the rotor by three times the energy the rotor was storing.

## How the exam asks it

```remember
**One-liners that keep coming:**
- At start $s = 1$: the motor is a transformer with a shorted secondary; $I_{st}$ is 5 to 7 times full load, at poor pf.
- $T \propto I^2/s$, so $T_{st}/T_{fl} = (I_{st}/I_{fl})^2 s_{fl}$.
- $I_{st} \propto V$, $T_{st} \propto V^2$.
- Star–delta: torque and line current both **1/3** of DOL; equivalent to a 58 % autotransformer tap; only for delta-run motors with six terminals.
- Autotransformer tap $x$: motor current $x$, line current $x^2$, torque $x^2$.
- Stator reactor: line current $x$, torque $x^2$ → worst torque per ampere.
- Rotor resistance: **less current and more torque** at start; maximum when $R_2 + R_{ext} = X_2$; slip-ring motors only.
- Soft starter: back-to-back thyristors, smooth voltage ramp, torque still $\propto V^2$; soft stop for pumps.
- Reverse: swap any two lines (A-B-C → A-C-B). Plugging: slip about 2; rotor loss = 3 × stored kinetic energy.
```

**Typical GATE-style question:** *"An induction motor started with a star–delta starter has starting torque T. If started direct on line in delta, the starting torque would be…"* The answer is $3T$.
