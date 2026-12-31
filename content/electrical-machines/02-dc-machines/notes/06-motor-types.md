## Three kinds of motor, three personalities

A shunt motor, a series motor and a compound motor are built almost the same way. Yet one runs at a steady speed like a clock, another pulls like an ox at start but races away when unloaded. Why?

The whole answer lies in **one question: what happens to the flux $\phi$ when the load increases?** Keep the two equations from topic 5 in front of you:

$$T = K\phi I_a\qquad\qquad N \text{ goes as } \frac{V - I_aR_a}{\phi}$$

More load always means more armature current $I_a$ (the motor draws what it needs, topic 5). Now just ask what $\phi$ does.

![How the flux per pole changes with load in each kind of motor](fig:em2-flux-load)

- **Shunt:** the field sits across the constant supply, so $\phi$ stays **constant**.
- **Series:** the field carries the armature current, so $\phi$ **grows** with $I_a$, until the iron saturates.
- **Cumulative compound:** constant shunt part plus a growing series part, so $\phi$ **rises** moderately.
- **Differential compound:** the series part subtracts, so $\phi$ **falls**.

Everything else in this topic follows from this one picture.

## Shunt motor (and separately excited motor)

The shunt field is connected **straight across the supply**. The supply voltage $V$ is constant, so the field current $V/R_{sh}$ is constant, and so the **flux is constant**, whatever the load. (A separately excited motor with a fixed field current behaves the same.)

**Torque.** With $\phi$ fixed, $T = K\phi I_a$ gives $T$ proportional to $I_a$. On the graph: a **straight line through the origin**. Double the current, double the torque.

**Speed.** With $\phi$ fixed, $N$ goes as $V - I_aR_a$. As load rises, only the small $I_aR_a$ drop increases. $R_a$ is tiny, so the speed falls only a little, about 5 to 10 % from no load to full load. (Armature reaction weakens the flux slightly, which pushes the speed up a little and partly cancels the drop.) On the graph: a **nearly flat, slightly drooping line**.

![Torque and speed against armature current: shunt motor on the left, series motor on the right](fig:em2-char-panels)

**Speed against torque.** Put the two together (topic 5): $\omega = V/K\phi - R_aT/(K\phi)^2$. A straight line, almost horizontal.

```remember
- Shunt motor: **flux constant** → $T$ proportional to $I_a$; speed **nearly constant**.
- Its speed–torque curve is a nearly horizontal, slightly drooping straight line.
- Called a **constant-speed** motor.
- Uses: **lathes and machine tools, fans, centrifugal pumps, conveyors**, i.e. loads that want a steady speed.
```

```definition
**Speed regulation** of a motor:
$$\%\ \text{speed regulation} = \frac{N_{NL} - N_{FL}}{N_{FL}}\times 100$$
$N_{NL}$ = no-load speed, $N_{FL}$ = full-load speed (rpm). Small value → steady speed.
```

```example Worked example 1: shunt motor speed on load
A $\given{240\ \text{V}}$ shunt motor has $R_a = \given{0.4\ \Omega}$. On no load it runs at $\given{1200\ \text{rpm}}$ with negligible armature current. At full load the armature current is $\given{30\ \text{A}}$. Flux is constant. Find the full-load speed and the speed regulation.
:::given $V = 240$ V, $R_a = 0.4\ \Omega$, $N_0 = 1200$ rpm, $I_{a,FL} = 30$ A
:::find $\find{N_{FL}}$ and % regulation
:::idea The flux stays, so the speed only falls by the armature drop: 5 %.
:::step No-load back emf ($I_a \approx 0$).
$E_{b0} \approx 240$ V
:::step Full-load drop.
$30 \times 0.4 = 12$ V
:::step Full-load back emf.
$240 - 12 = 228$ V
:::step Speed goes with $E_b$ (flux constant). $\fx{N_{FL} = N_0 \times E_{b,FL}/E_{b0}}$
$228 \div 240 = 0.95$
$1200 \times 0.95 = 1140$ rpm
:::step Speed regulation. $\fx{(N_0 - N_{FL})/N_{FL} \times 100}$
$1200 - 1140 = 60$
$60 \div 1140 = 0.0526$
:::answer $\ans{N_{FL} = 1140\ \text{rpm; regulation} \approx 5.3\ \%}$. A typical shunt motor: only a 5 % drop in speed from no load to full load.
:::more **A calm worker:** give him more, he hardly slows down.

**Wrong turns**
- Regulation /N₀: 5%: the definition divides by full-load speed.
- Line current instead of armature current: subtract I_sh first.
- N ∝ V.

**With armature reaction** (flux −2%): N = 1140/0.98 = 1163 rpm: the drop becomes smaller: sometimes the speed even rises with load: this leads to instability: a small series winding ("stabilising") cures it.

**The field opens by accident:** flux → remanence: the motor runs away at light load, or draws a giant current at full load: therefore no fuse in the field circuit and a "no-field release" in the starter.

**Where used?** Lathes, fans, pumps, conveyor belts: constant speed.

**Overload:** 60 A: E_b = 216: 1080 rpm: torque double, speed only −5% more. So power nearly doubles: the shunt motor "does not notice" an overload; a series motor would slow down and protect itself.
:::remember **Shunt: nearly constant speed.**
```

## Series motor

Now the field is in **series** with the armature, so the field current **is** the armature current. Before the iron saturates, flux is proportional to current: $\phi = k I_a$, where $k$ is a constant of the machine. This one fact changes everything.

**Torque, derived.** Put $\phi = kI_a$ into $T = K\phi I_a$:

$$T = K(kI_a)I_a = Kk\,I_a^2$$

So torque goes as $I_a^2$. Double the current → **four times** the torque. On the graph: a **parabola** at first. Once the iron saturates, $\phi$ stops rising and the curve straightens out (torque then goes as $I_a$).

**Speed, derived.** From the speed equation with $\phi = kI_a$ (here $R$ is $R_a + R_{se}$, since the current passes through both):

$$\omega = \frac{V - I_aR}{K\phi} = \frac{V - I_aR}{Kk\,I_a}$$

The drop $I_aR$ is small, so the top is nearly $V$, a constant. So speed goes roughly as $1/I_a$.

- Heavy load → big current → big flux → **low speed**.
- Light load → small current → tiny flux → **very high speed**.

On the graph: a curve falling steeply, like a **hyperbola**.

**Why the series motor must never run on no load.** Look at the speed formula again and let the load go. $I_a$ becomes very small (only enough to overcome friction). The bottom of the fraction, $Kk\,I_a$, goes nearly to zero, while the top stays near $V$. A number divided by almost zero is huge. The speed climbs and climbs, until the centrifugal force tears the windings out of the slots or bursts the commutator. Compare the shunt motor: its $\phi$ never goes to zero, so its no-load speed is a definite, safe value.

```watchout
**Never start or run a series motor on no load** (or with a belt drive that can slip off). With no load, the current is tiny, the flux is nearly zero, and with $\phi$ on the bottom of the speed formula the speed shoots up until the armature can burst. Series motors are always **directly coupled or geared** to their load.
```

**Torque and speed together.** From $T$ going as $I_a^2$ and $N$ going as $1/I_a$: the current is proportional to $1/N$, so $T$ goes as $1/N^2$. In other words **$T \times N^2$ is roughly constant**. Halve the speed and the motor gives four times the torque. A train climbing a hill slows down and automatically pulls harder; on the flat it speeds up and pulls less. Its power $T\omega$ changes much less than its torque does.

```remember
- Series motor: **flux proportional to $I_a$** → $T$ goes as $I_a^2$ (before saturation).
- **Very high starting torque.** Speed falls steeply with load: a **variable-speed** motor.
- $T \times N^2$ is roughly constant, so it naturally gives a big pull when slow and a high speed when lightly loaded.
- Uses: **electric traction** (trains, trams, metros), **cranes, hoists, lifts**, car **starter motors**: loads that need a huge pull at start.
```

```example Worked example 2: series motor torque
An unsaturated series motor gives $\given{50\ \text{N·m}}$ at $\given{20\ \text{A}}$. Find the torque at $\given{40\ \text{A}}$.
:::given $T_1 = 50$ N·m, $I_1 = 20$ A, $I_2 = 40$ A
:::find $\find{T_2}$
:::idea In a series motor the current makes the flux too. Double current: double flux and double push.
:::step Unsaturated, so $T$ goes as $I^2$. Current ratio.
$40 \div 20 = 2$
:::step Square the ratio.
$2^2 = 4$
:::step New torque.
$4 \times 50 = 200$ N·m
:::answer $\ans{T_2 = 200\ \text{N·m}}$. (A shunt motor would give only 100 N·m for the same rise in current.)
:::more **Current pushes twice:** once as current, once as magnet.

**Wrong turns**
- 100 N·m.
- Squared although saturated: from there T ∝ I: beyond the knee 40 A might give only 130.
- Speed left the same: it falls.

**Speed at the same time** (R neglected): half. So power T·ω: 4 × ½ = 2: only doubled ✓ as the input current doubled: a series motor asks little of the supply for much torque: that is why trains used it for 100 years.

**Start:** with 2 × rated current: 4 × torque; the shunt motor only 2 ×.

**Works on ac too:** field and current reverse together: torque stays forward: universal motor in mixers and drills.

**Trap:** "torque at 40 A is 4 times, so also efficiency"? No: heat I²R is 4 times as well.

**For mixed statement:** T ∝ φI is always right; φ ∝ I only before saturation: write this line first.
:::remember **T ∝ I² until the iron is full.** Good for trains and hoists.
```

```example Worked example 3: series motor speed
A $\given{230\ \text{V}}$ series motor has total resistance ($R_a + R_{se}$) of $\given{0.5\ \Omega}$. It runs at $\given{800\ \text{rpm}}$ taking $\given{40\ \text{A}}$. Find its speed when the load is reduced so that it takes $\given{20\ \text{A}}$. Assume flux proportional to current.
:::given $V = 230$ V, $R = 0.5\ \Omega$, $N_1 = 800$ rpm, $I_1 = 40$ A, $I_2 = 20$ A
:::find $\find{N_2}$
:::idea Half the current means half the flux. The motor must run twice as fast to make its back emf.
:::step Back emf at 40 A.
$40 \times 0.5 = 20$
$230 - 20 = 210$ V
:::step Back emf at 20 A.
$20 \times 0.5 = 10$
$230 - 10 = 220$ V
:::step Flux ratio $\phi_1/\phi_2 = I_1/I_2$.
$40 \div 20 = 2$
:::step Emf ratio.
$220 \div 210 = 1.0476$
:::step Combine. $\fx{N_2 = N_1 \times (E_{b2}/E_{b1}) \times (\phi_1/\phi_2)}$
$800 \times 1.0476 = 838.1$
$838.1 \times 2 = 1676$ rpm
:::answer $\ans{N_2 \approx 1676\ \text{rpm}}$. Half the current, more than double the speed.
:::more **Take the load from a sledge dog:** he runs off.

**Wrong turns**
- 838: flux forgotten.
- 1600: drop forgotten: near.
- 419: flux ratio upside down.

**Torque now:** a quarter. Power: 220 × 20 = 4.4 kW against 210 × 40 = 8.4.

**At 5 A:** E_b = 227.5: 800 × 1.083 × 8 = 6933 rpm: the rotor would burst: therefore never with a belt (it could slip off), always geared or directly coupled.

**Speed control of series motors:** field diverter (faster), armature resistance (slower), series-parallel connection of two motors: at trams: in series each gets half the voltage: half speed (R neglected) at the same current; torque for the same **total** current: series 4 times the parallel: a classical question.

**If the load torque changes instead of the current being given:** first I from T ∝ I²: torque a quarter → current half ✓ this is the same example backwards.
:::remember **Series: N ∝ E_b/I.** Never without load.
```

```example Worked example 4: using T × N² = constant
A series motor (unsaturated, resistance neglected) drives a hoist at $\given{900\ \text{rpm}}$ with a torque of $\given{60\ \text{N·m}}$. A heavier load slows it to $\given{600\ \text{rpm}}$. Find the torque it now gives.
:::given $N_1 = 900$ rpm, $T_1 = 60$ N·m, $N_2 = 600$ rpm
:::find $\find{T_2}$
:::idea Slower means more current, and the torque goes with its square.
:::step Speed ratio.
$900 \div 600 = 1.5$
:::step Square it. $\fx{T_2/T_1 = (N_1/N_2)^2}$
$1.5^2 = 2.25$
:::step New torque.
$60 \times 2.25 = 135$ N·m
:::answer $\ans{T_2 = 135\ \text{N·m}}$. The current rose by 1.5 times (current goes as $1/N$), and torque goes as current squared ✓.
:::more **A man pulling a rope:** heavy bucket: slowly; light bucket: quickly.

**Wrong turns**
- T·N constant: that would be constant power: 90.
- 60 × (600/900)².
- Used for shunt motors.

**Why?** R neglected: E_b = V constant: N ∝ 1/φ ∝ 1/I; T ∝ I² ✓.

**Power:** 60 × 900 against 135 × 600: 1.5 times: input current 1.5 times ✓.

**With another voltage:** N ∝ V/I: at half the voltage and the same torque: half the speed.

**With resistance** (say drop 10% at the first point): E_b falls from 0.9 to 0.85 V: N = 900 × (0.85/0.9)/1.5 = 567 rpm: so 600 is the ideal.

**Load line:** for hoists T is constant by the weight: then N is fixed; for a fan T ∝ N²: T·N² = const with T = cN²: N⁴: a series motor with a fan is very steady. Combining motor law and load law is the way in all such questions.
:::remember **Series, R neglected: T·N² constant.**
```

### A series motor on AC: the universal motor

Connect a series motor to AC. The current reverses every half-cycle. But the field is in series, so it reverses **at the very same moment**. $\phi$ and $I_a$ change sign together, and their product (which the torque follows) stays **positive**: minus times minus is plus.

![On AC, current and flux reverse together, so the torque pulsates at twice the supply frequency but never reverses](fig:em2-series-ac)

So the torque **pulsates** (at twice the supply frequency) but always acts in **one direction**. With a laminated field (to cut eddy currents), such a motor runs on both AC and DC. It is the **universal motor**, found in mixers, drills, hair dryers and vacuum cleaners, where its high speed is useful.

A **shunt** motor on AC does not work well. Its field has many turns, so it is highly inductive, and its current lags far behind the armature current. The two are out of step, and the torque is poor.

## Compound motors

A compound motor has both fields, so its personality lies **in between**.

**Cumulative compound.** As load rises, the series field adds flux. So the torque rises faster than in a shunt motor (good starting torque), and the speed falls more than a shunt motor's. But thanks to the shunt field, there is always some flux, so it has a **definite, safe no-load speed**. Uses: **presses, shears, punches, rolling mills, elevators**: loads with sudden heavy peaks, often with a flywheel. The speed dips during the peak, so the flywheel gives up some of its stored energy and helps the motor through.

**Differential compound.** As load rises, the series field **removes** flux. Less flux pushes the speed **up**, which can exactly make up for the $I_aR_a$ drop. So the speed can stay **flat** from no load to full load: **zero speed regulation**. But it is **unstable**: on overload the flux can collapse and the speed race, and at starting the heavy current in the series field may overpower the shunt field and start the motor the **wrong way**. So it is seldom used. (To start one safely, the series field is shorted out during starting.)

```remember
The **differential compound motor** is the answer to "which DC motor can give zero (or nearly zero) speed regulation?" Its falling flux makes up for the $I_aR_a$ drop.
```

## All in one table

![Torque and speed against armature current for the three motors](fig:em2-motor-curves)

```formula
| | Shunt | Series | Cumulative compound | Differential compound |
|---|---|---|---|---|
| Flux with load | constant | grows with $I_a$ | rises | falls |
| $T$ vs $I_a$ | straight line | as $I_a^2$, then straight | in between | less than shunt |
| Speed vs load | nearly constant | falls steeply | falls moderately | nearly constant (can rise) |
| Starting torque | medium | **very high** | high | low |
| No load | safe | **dangerous** | safe | — |
| Uses | lathe, fan, pump | traction, crane, hoist | press, shear, rolling mill | rarely used |
```

## Why use a DC motor at all?

AC induction motors are cheaper, tougher and need less upkeep. DC motors are chosen when the load needs:

- **wide and smooth speed control**, above and below base speed (the main reason);
- **high starting torque** (series motor in traction);
- quick starting, reversing and braking.

So DC motors are found in steel and paper mills, traction, cranes and variable-speed drives, though power-electronic AC drives are now replacing many of them.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Shunt: flux constant, $T$ proportional to $I_a$, **constant speed**; lathes, fans, pumps.
- Series: $T$ as $I_a^2$, **highest starting torque**, speed as $1/I_a$, $TN^2$ about constant; **never on no load**; traction, cranes, hoists.
- Series motor on AC: **unidirectional pulsating** torque at $2f$ → universal motor.
- Cumulative compound: presses, shears, rolling mills.
- Differential compound: **zero speed regulation**, but unstable.
- DC motor preferred for **wide speed control**.
```

```watchout
- Shunt motor speed–torque: nearly **horizontal** drooping line. Series: steep falling curve (hyperbola-like). Don't swap them.
- A series motor on AC gives pulsating but **one-way** torque, not alternating torque.
- Torque as $I^2$ holds only **before saturation**.
- In a series motor the speed formula uses $R_a + R_{se}$, not $R_a$ alone.
```

**Typical GATE-style question:** *"An unsaturated DC series motor takes 25 A when running at 1200 rpm. Neglecting resistance drops, at what current will it run at 800 rpm?"* Speed goes as $1/I$, so $I_2 = 25 \times 1200/800 =$ **37.5 A**.
