The dc motor is the easiest motor to control: its speed follows the voltage on its armature, and its torque follows the current in it. So if we can set the armature voltage smoothly, we can set the speed smoothly. A controlled rectifier (Chapter 3) does exactly that: by changing its firing angle it turns the fixed ac mains into any dc voltage we want. This note joins the two. It first recalls, in one page, how a separately excited motor behaves; then it puts a single-phase and a three-phase converter in front of it, follows what each thyristor does, and works out speed, torque, supply power factor, regenerative braking and four-quadrant operation from those intervals.

## The separately excited dc motor in one page

(The full story is in Electrical Machines → *DC motor: back emf, torque and speed equations*. Here is what a drive needs.)

A separately excited motor has two circuits. The **field winding** is fed from its own supply and makes the flux $\phi$. The **armature** carries the load current $I_a$ through the brushes. When the armature turns in the flux, its conductors cut the flux and a **back emf** $E$ is induced, opposing the applied voltage.

![Separately excited dc motor: the converter's voltage Va drives the armature current Ia through the armature resistance Ra and inductance La against the back emf E = Kφω; the field winding has its own supply](fig:pe7-sep-motor)

Three equations describe it (steady state, so the inductance drops nothing on average):

```formula
$$V_a = E + I_aR_a \qquad E = K\phi\,\omega \qquad T = K\phi\,I_a$$
$K$ is a machine constant; with the field current fixed, $K\phi$ is one number (in V s/rad, which is the same as N m/A).
Put them together and the **speed** is
$$\omega = \frac{V_a - I_aR_a}{K\phi} = \frac{V_a}{K\phi} - \frac{R_a}{(K\phi)^2}\,T$$
```

Read the speed equation as a picture: a straight line on the torque-speed plane. It starts at the **no-load speed** $V_a/K\phi$ and droops a little as the torque rises (because of the $I_aR_a$ drop). Changing $V_a$ moves the whole line up or down **without changing its slope**. That is why armature voltage control is so good: every speed has the same stiff line.

Why does the speed follow $V_a$? At steady speed the back emf must nearly balance the applied voltage (only a small $I_aR_a$ is left over to drive the current). Raise $V_a$: for a moment more current flows, the torque rises, the motor speeds up, and $E$ rises until the balance returns at a higher speed.

```example Worked example 1: motor constants from the nameplate
:::given
A separately excited motor is rated 220 V, 50 A, 1000 rpm, with $R_a = 0.2$ Ω.
:::find
$K\phi$, the rated torque, and the speed at 180 V armature voltage with 100 A (double torque).
:::idea The plate gives the back emf, the back emf gives Kφ, and Kφ gives all the rest.
:::step Back emf at rated point
$E = 220 - 50 \times 0.2 = 210$ V
:::step Rated speed in rad/s
$1000 \times 2\pi/60 = 104.7$ rad/s
:::step $K\phi = E/\omega$
$210 \div 104.7 = 2.005$ V s/rad
:::step Rated torque $T = K\phi I_a$
$2.005 \times 50 = 100$ N m
:::step New back emf
$E = 180 - 100 \times 0.2 = 160$ V
:::step New speed, speed $\propto E$ (same field)
$1000 \times 160/210 = 762$ rpm
:::answer
**$K\phi \approx 2$ V s/rad, rated torque about 100 N m, new speed about 762 rpm.** The shortcut used in most exam questions: with the same field, **speed is proportional to the back emf**, and **torque is proportional to the armature current**.
:::more **A birth certificate of the motor:** from three printed numbers follow all others.

**Wrong turns**
- Kφ = 220/104.7: drop forgotten.
- Kφ in V/rpm and N m mixed: 0.21 V/rpm = 2.005 V s/rad ✓.
- 762: E = 180 − 20 = 160 ✓.

**Shortcut:** N₂ = 1000 · 160/210 = 762 ✓ no Kφ.

**Rated torque** 2.005 · 50 = 100 N m; power 210 · 50 = 10.5 kW ✓.

**No-load speed at 220 V:** 1048 rpm.

**Standstill current:** 1100 A: hence the need for current limits ✓.

**Slope of the line:** R/(Kφ)² = 0.05 rad/s per N m: 5 rad/s at rated torque ✓: 4.6%: stiff.

**Two proportions carry the whole chapter:** N ~ E, T ~ I ✓ (field constant).

**With field at 80%:** N ~ E/φ.
:::remember **E = V − IR, Kφ = E/ω, N ∝ E.**
```

### Below and above base speed

**Base speed** is the speed at rated armature voltage, rated current and full field.
- **Below base speed:** keep the field full and lower $V_a$. The current (and so the heat) can stay at its rated value at every speed, and $T = K\phi I_a$ stays at rated torque. So this is the **constant-torque region**; the power $T\omega$ rises with speed.
- **Above base speed:** $V_a$ cannot go above its rating, so we **weaken the field**. A smaller $\phi$ means the back emf $K\phi\omega$ reaches $V_a$ only at a higher speed. With rated current, $E I_a$ (the power) stays at its rated value, so this is the **constant-power region**; the torque available falls as $1/\omega$.

![Capability of a dc drive: below base speed, armature voltage control at constant torque (power rising); above base speed, field weakening at constant power (torque falling as 1/ω)](fig:pe7-base-speed)

```example Worked example 2: torque above base speed
:::given
The motor of Worked example 1 (rated 100 N m at 1000 rpm base speed) is run at 1250 rpm by field weakening, with rated armature voltage and rated current.
:::find
The field flux needed (as a fraction of full field) and the torque available.
:::idea Above base speed the voltage is used up, so one thins out the flux.
:::step $E$ is the same as at rated point (same $V_a$, same $I_a$)
$210$ V
:::step $E = K\phi\omega$ with $\omega$ 1.25 times larger
$\phi$ must be $1/1.25 = 0.8$ of full field
:::step Torque $T = K\phi I_a$ with 0.8 of the flux
$0.8 \times 100 = 80$ N m
:::answer
**0.8 of full field; 80 N m.** Power check: $100 \times 1000 = 80 \times 1250$ (in N m × rpm): constant power ✓.
:::more **A thinner handle: it turns quicker, but gives less grip.**

**Wrong turns**
- Flux 1.25.
- Torque 100 at higher speed: power would exceed.
- E higher.

**Finish:** φ = 1000/1250 = 0.8 ✓; T = 0.8 · 100.

**At the same torque of 100:** current would be 62.5 A: overload, E = 207.5 ✓.

**How is the field thinned?** Lower field voltage: small converter ✓; due to saturation field current must fall more than 20%.

**Limit:** 2 to 3 times base speed: sparking at the commutator, weak field is distorted ✓.

**Two regions**

| | below base | above base |
|---|---|---|
| set by | armature voltage | field |
| constant | torque | power |

✓.

**Field lost completely:** runs away: field failure relay ✓ classic.

**Induction motor above 50 Hz:** the same picture.
:::remember **φ ∝ 1/N, T ∝ 1/N: constant power.**
```

## Why a controlled rectifier

Old dc drives used the **Ward-Leonard** system: an induction motor turned a dc generator, and the generator's field was varied to give the motor a variable voltage. Three machines for one job: costly, bulky, noisy and with losses in each machine. A thyristor converter gives the same variable dc voltage straight from the mains, with no moving parts, fast response and high efficiency. Its two drawbacks, which this note explains, are a poor supply power factor at low speed and a current that only flows one way.

## The single-phase full converter drive

![Single-phase full converter drive: four thyristors T1 to T4 in a bridge feed the armature (Ra, La, E); T1 and T2 are fired at α, T3 and T4 at π + α; the field has its own supply](fig:pe7-1ph-drive)

Follow one cycle with the supply $v_s = V_m\sin\omega t$ and a large armature inductance (so the current is **continuous**: it never falls to zero).
- At $\omega t = \alpha$, T1 and T2 are fired. They connect the motor to the supply the normal way round: $v_a = v_s$.
- After $\pi$ the supply goes negative, but T1 and T2 **keep conducting**: the armature inductance keeps the current flowing, so the motor sees a negative voltage for a while.
- At $\pi + \alpha$, T3 and T4 are fired. They connect the motor the other way round, so $v_a = -v_s$, positive again. T1 and T2 are reverse biased and turn off.

So $v_a$ is a sine wave cut into pieces that start at $\alpha$ and last half a cycle each. Its average (Chapter 3, *Single-phase full converter → Average output voltage*):
$$V_a = \frac{1}{\pi}\int_\alpha^{\pi + \alpha} V_m\sin\theta\,d\theta = \frac{2V_m}{\pi}\cos\alpha = 0.9\,V_s\cos\alpha$$
($V_s$ = rms supply voltage.) The armature **current** is nearly flat because $L_a$ smooths it; its average $I_a$ is set by the load torque.

![Single-phase full converter drive waveforms at α = 60°: the armature voltage va (pieces of the sine from α to π + α, dipping below zero) and the nearly flat armature current ia; the back emf E sits at the average of va minus IaRa](fig:pe7-1ph-wave)

```formula
**Single-phase full converter drive** (continuous current):
$$V_a = \frac{2V_m}{\pi}\cos\alpha = 0.9V_s\cos\alpha \qquad \omega = \frac{0.9V_s\cos\alpha - I_aR_a}{K\phi}$$
**Three-phase full converter drive:** $V_a = \dfrac{3V_{ml}}{\pi}\cos\alpha = 1.35\,V_L\cos\alpha$ ($V_L$ = rms line voltage).
```

Each firing angle gives one straight torque-speed line. Smaller $\alpha$, higher line.

![Speed-torque lines of a converter-fed dc drive for several firing angles; with continuous current they are straight and parallel; at light load (discontinuous current, dashed) the speed rises above the line](fig:pe7-ts-lines)

```example Worked example 3: speed with a full converter
:::given
A separately excited motor with $K\phi = 1.5$ V s/rad and $R_a = 1$ Ω is fed from a single-phase full converter on 230 V. Firing angle 30°, armature current 10 A (continuous).
:::find
The speed.
:::idea α gives the voltage, minus the drop gives the back emf, and that the speed.
:::step Converter output $0.9 \times 230 \times \cos30°$
$207 \times 0.866 = 179.3$ V
:::step Back emf $E = V_a - I_aR_a$
$179.3 - 10 = 169.3$ V
:::step $\omega = E/K\phi$
$169.3 \div 1.5 = 112.9$ rad/s
:::step In rpm, $\times 60/2\pi$
$112.9 \times 9.55 = 1078$ rpm
:::answer
**About 113 rad/s (1078 rpm).**
:::more **A chain with three links:** angle → voltage → back emf → speed.

**Wrong turns**
- 230 cos 30 = 199.
- + 10 Ω drop.
- rad/s given as rpm.

**Finish:** 169.3/1.5 = 112.9 rad/s = 1078 rpm ✓.

**α for 500 rpm:** E = 78.5; V = 88.5: cos α = 0.4275: 64.7° ✓.

**If the load falls to 2 A:** current becomes discontinuous: speed jumps up toward the peak voltage/Kφ ✓: 325/1.5 = 217 rad/s at very light load: MCQ: "why is regulation poor at light load?".

**Half-controlled bridge:** 0.45 · 230(1 + 0.866) = 193 V: 122 rad/s ✓.

**pf:** 0.9 · 0.866 = 0.78.

**Speed zero with current 10 A:** V = 10: 87.2°.
:::remember **α → V_a → E → ω.**
```

```example Worked example 4: firing angle for a wanted speed
:::given
A three-phase full converter on 415 V feeds a motor with $K\phi = 2$ V s/rad and $R_a = 0.5$ Ω. The load needs 40 A, and the speed must be 1000 rpm.
:::find
The firing angle.
:::idea The same chain the other way.
:::step Speed in rad/s
$104.7$ rad/s
:::step Back emf
$E = 2 \times 104.7 = 209.4$ V
:::step Armature voltage needed
$V_a = 209.4 + 40 \times 0.5 = 229.4$ V
:::step Converter maximum, $1.35V_L$
$1.35 \times 415 = 560.3$ V
:::step $\cos\alpha = 229.4/560.3$
$0.409$, so $\alpha = 65.8°$
:::answer
**About 66°.**
:::more **The same chain pulled from the other end.**

**Wrong turns**
- E alone: 209.4/560: 68°.
- 0.9 · 415: single-phase.
- 415 as phase: 2.34 · 415.

**Finish:** 1.35 · 415 = 560 V; cos α = 229.4/560 = 0.41: 65.8° ✓.

**Why so far back?** The converter is too large for this motor: rated 440 V would fit: bad pf 0.39 ✓: a transformer would help.

**At standstill with 40 A:** 20 V: 88°.

**Braking with 40 A forward direction of current:** E reversed: −209.4 + 20 = −189.4: 109.8° ✓ compare example 7.

**Speed control range:** α from 66° to 88° for 1000 to 0 rpm.

**Torque** 80 N m; power 8.4 kW.

**Loss in R_a** 800 W: 9%.
:::remember **ω → E → V_a → cos α.**
```

### The semi-converter drive

Replace two of the thyristors by diodes and you get a **semi-converter** (Chapter 3, *Single-phase semi-converter*). When the supply reverses, the armature current free-wheels through a diode pair (or a free-wheeling diode), so $v_a$ is clamped at zero instead of going negative. The average is higher than a full converter's at the same $\alpha$:
$$V_a = \frac{V_m}{\pi}(1 + \cos\alpha)$$
It can **never** be negative. So a semi-converter drive works only in quadrant I (motoring, one direction). It cannot regenerate, but its supply power factor is better, because the free-wheeling intervals draw no supply current.

```example Worked example 5: speed with a half-controlled rectifier
:::given
A single-phase half-controlled rectifier drives a separately excited motor with a back emf constant of 0.5 V/rpm. The armature current is 5 A without ripple; $R_a = 2$ Ω. Supply 230 V, firing angle 30°.
:::find
The motor speed.
:::idea The constant is given in V per rpm, so no 2π is needed.
:::step $V_m/\pi$
$230\sqrt2 \div \pi = 325.3 \div 3.1416 = 103.5$ V
:::step $V_a = 103.5(1 + \cos30°)$
$103.5 \times 1.866 = 193.2$ V
:::step Back emf
$193.2 - 5 \times 2 = 183.2$ V
:::step Speed $= E \div 0.5$
$366$ rpm
:::answer
**About 366 rpm.** Forgetting the $I_aR_a$ drop gives 386 rpm; using the full-converter formula gives a lower, wrong value.
:::more **Volts per rpm:** a unit that saves work: divide and be done.

**Wrong turns**
- 2√2 · 230 cos 30/π.
- 386.
- 0.5 taken as V s/rad: 366 rad/s.

**Finish:** V_a = 103.5 · 1.866 = 193.2; E = 183.2; N = 366 ✓.

**Torque constant:** 0.5 · 60/2π = 4.77 N m/A: 23.9 N m at 5 A ✓: likely part (b).

**Why half-controlled?** pf better, less ripple, cheaper; but no braking: one quadrant ✓.

**α = 0:** 207 V: 394 rpm: top speed at this load.

**α for 200 rpm:** V = 110: 1 + cos α = 1.063: 86.4° ✓.

**Freewheeling** each half cycle from 180° to 210° ✓.

**Highest α before stop:** V_a = 10: 154.6°.
:::remember **Semi: (V_m/π)(1 + cos α).**
```

### Supply power factor of a converter drive

With a ripple-free armature current $I_a$, the current drawn from the supply is a **square wave** (single-phase) or a **120° block wave** (three-phase), shifted by $\alpha$ from the voltage (Chapter 3, *Input current, harmonics and power factor*). Neglect losses: the ac power equals the dc power $V_aI_a$.

- **Single-phase:** the supply current is $\pm I_a$, so its rms is $I_a$. Apparent power $S = V_sI_a$. Real power $P = 0.9V_s\cos\alpha \cdot I_a$. So $\text{pf} = 0.9\cos\alpha$.
- **Three-phase:** each line carries $+I_a$ for 120°, $-I_a$ for 120°, zero for 120°. Its rms is $I_a\sqrt{2/3}$. $S = \sqrt3 V_L \cdot I_a\sqrt{2/3} = \sqrt2 V_LI_a$. $P = 1.35V_L\cos\alpha \cdot I_a = \dfrac{3\sqrt2}{\pi}V_L\cos\alpha \cdot I_a$. So $\text{pf} = \dfrac{3}{\pi}\cos\alpha = 0.955\cos\alpha$.

```formula
Supply power factor with ripple-free armature current:
$$\text{single-phase full converter: } 0.9\cos\alpha \qquad \text{three-phase full converter: } \frac{3}{\pi}\cos\alpha = 0.955\cos\alpha$$
Since $\cos\alpha = V_a/V_{a,max}$, the power factor falls in proportion to the motor voltage, that is, roughly to the **speed**. A converter drive running slowly takes a large reactive current from the mains.
```

```example Worked example 6: power factor at half speed
:::given
A three-phase, 440 V, 50 Hz mains-fed thyristor bridge feeds a 440 V dc, 15 kW, 1500 rpm separately excited motor, with ripple-free continuous current in the dc link under all conditions. Losses are neglected.
:::find
The power factor of the ac mains at half the rated speed.
:::idea At half speed the bridge must fire late, and so the pf is bad.
:::step Losses neglected, so $E = V_a$; at half speed (same field)
$V_a = 440 \div 2 = 220$ V
:::step Bridge maximum $1.35 \times 440$
$594.2$ V
:::step $\cos\alpha = 220/594.2$
$0.370$
:::step pf $= (3/\pi)\cos\alpha$
$0.955 \times 0.370 = 0.354$
:::answer
**0.354.** The 15 kW rating is not needed: the power factor depends only on $\cos\alpha$. (0.955 would be the power factor at $\alpha = 0$.)
:::more **A big truck driven at walking pace in the wrong gear:** burns much, moves little.

**Wrong turns**
- 0.955.
- 0.5 · 0.955 = 0.478: "half voltage = half pf of full" ✓: only if at full speed α were 0: here full 440 V dc needs cos α = 440/594 = 0.74.
- 15 kW used.

**Finish:** cos α = 220/594 = 0.370; pf = 0.955 · 0.370 = 0.354 ✓.

**At full speed:** 0.707.

**Q at half speed with rated torque:** current the same: S constant: Q larger ✓: MCQ: "reactive power is greatest at low speed".

**Better:** diode bridge + chopper: pf 0.95 at each speed ✓.

**12-pulse, series converters with sequence control:** improve.

**With I = 34 A:** line current 27.8 A at every speed ✓.
:::remember **pf = 0.955 cos α ∝ speed.**
```

### When the current is not continuous

At light load the armature current is small. Its ripple can then be larger than its average, so the current falls to **zero** for part of each cycle: **discontinuous conduction**. During the zero-current gap no thyristor conducts, and the motor terminals show only the back emf $E$ (instead of the negative part of the supply). The average armature voltage therefore **rises** above $0.9V_s\cos\alpha$, and the speed rises above the straight line (the dashed part of the torque-speed picture). The result is poor speed regulation at light load.

Remedies: a bigger smoothing inductor in series with the armature, or a three-phase converter (six pulses per cycle instead of two, so much less ripple).

## Braking a converter-fed dc motor

To brake, the motor must work as a **generator**: its torque must oppose its rotation. Since $T = K\phi I_a$, that means the armature current must reverse relative to the back emf. The three methods (Electrical Machines → *Starting, speed control, reversal and braking*) differ in where the energy goes:

| Method | What is done | Energy goes to | With a converter drive |
|---|---|---|---|
| **Regenerative** | the machine generates into the supply | back to the mains | full converter in **inversion** ($\alpha > 90°$), with the emf reversed (below) |
| **Dynamic (rheostatic)** | armature disconnected from the supply and connected across a resistor | heat in the resistor | a contactor (or a chopper) switches a resistor across the armature |
| **Plugging** | the supply polarity is reversed while running | heat (kinetic energy and supply energy) | rarely used: very large current |

### Regenerative braking with a full converter

**The difficulty.** Thyristors pass current one way only. So the converter's current $I_a$ cannot reverse. Yet braking needs the current to reverse relative to the emf.

**The answer.** Reverse the **emf** instead of the current: reverse the armature connections (or the field current) with a contactor. Now, seen from the converter, the motor emf has the opposite polarity: it tries to push current **through** the converter in its own forward direction. Fire the thyristors late, at $\alpha > 90°$, so that the converter's average voltage is **negative**. The converter now works as an **inverter** (Chapter 3, *Single-phase full converter → Rectifier and inverter mode*): current flows the same way as before, but the voltage has reversed, so the power $V_aI_a$ is negative. Power flows from the motor, through the converter, into the ac mains.

![Regenerative braking with a full converter: the armature connections are reversed, so the back emf E drives the current Ia in the thyristors' forward direction; the converter is fired at α > 90° and its average voltage is negative, so power flows from the motor back to the ac supply](fig:pe7-regen)

With the converter's voltage $V_a$ measured in its own positive direction and the reversed emf $E$ opposing it, Kirchhoff's voltage law round the loop gives $V_a = I_aR_a - E$:

```formula
**Regenerative braking through a full converter** (emf reversed, $\alpha > 90°$):
$$V_{d0}\cos\alpha = -(E - I_aR_a) \qquad V_{d0} = 0.9V_s \text{ (single-phase) or } 1.35V_L \text{ (three-phase)}$$
- $E - I_aR_a$ is the part of the generated voltage that reaches the converter; $I_aR_a$ is burnt in the armature.
- Power returned to the mains $= (E - I_aR_a)I_a$.
```

```example Worked example 7: firing angle for braking current
:::given
A single-phase fully controlled bridge on 230 V, 50 Hz is used for electrical braking of a separately excited motor. The motor is represented by an inductance (large enough for continuous, ripple-free current), 2 Ω and a 150 V emf, connected so that the emf pushes current through the bridge in its forward direction. The load current must be 10 A.
:::find
The firing angle.
:::idea The motor now works as a generator, and the bridge must give a counter voltage.
:::step The bridge must absorb the emf less the resistor drop
$V_a = -(150 - 10 \times 2) = -130$ V
:::step $0.9 \times 230 \cos\alpha = -130$
$207\cos\alpha = -130$, so $\cos\alpha = -0.628$
:::step $\alpha = \cos^{-1}(-0.628)$
$180° - 51.1° = 128.9°$
:::answer
**About 129°.** The two small options (44° and 51°) are motoring angles: there the bridge would push current into the emf, not take power from it.
:::more **A stream turning the mill backward:** the emf pushes, the bridge must take.

**Wrong turns**
- 44° / 51°.
- −150 − 20 = −170: 145°: drop sign: emf gives 150, R eats 20: 130 are left ✓.
- 0.45 V.

**Finish:** V = −(150 − 20) = −130; 207 cos α = −130: 128.9° ✓.

**Power:** emf gives 1500 W, R takes 200 W, mains get 1300 W ✓.

**What must not happen?** α above 180° − margin: commutation failure ✓: here 51° reserve.

**If the speed sinks:** E = 75: V = −55: 105° ✓.

**Lowest E for 10 A of braking:** 20 V at 90°: below it the bridge must push again.

**How does the emf get reversed?** Field turned or armature swapped ✓: 1 to 2 s dead time: or a dual converter.

**Same as** HVDC inverter operation.
:::remember **V_a = −(E − IR), α > 90°.**
```

<!-- paper: 2024 -->
```example Worked example 8: braking at half speed
:::given
A single-phase full-controlled bridge on 240 V, 50 Hz is used for regenerative braking of a separately excited motor rated 210 V, 10 A, 1200 rpm, $R_a = 1$ Ω, with constant field. The motor runs at 600 rpm and its armature terminals are reversed for regenerative braking. The armature current is to stay at its rated value.
:::find
The triggering angle, to two decimal places.
:::idea Slower means less emf, so α comes back toward 90°.
:::step Back emf at rated speed
$E = 210 - 10 \times 1 = 200$ V
:::step At 600 rpm (half speed, same field)
$E = 100$ V
:::step Voltage the bridge must take
$V_a = -(100 - 10 \times 1) = -90$ V
:::step $0.9 \times 240 \cos\alpha = -90$
$216\cos\alpha = -90$, so $\cos\alpha = -0.41667$
:::step $\cos^{-1}(0.41667)$
$65.38°$, so $\alpha = 180° - 65.38°$
:::answer
**$\alpha \approx 114.62°$.** As the motor slows, $E$ falls and $\alpha$ must come back towards 90° to keep the braking current.
:::more **Half the speed, half the push of the emf:** the bridge has to give way more.

**Wrong turns**
- E = 210/2 = 105: drop forgotten: 200 → 100 ✓.
- V = −110.
- 0.9 · 240 = 216.09 rounding: two decimals asked: use 2√2/π exactly ✓.

**Finish:** V = −(100 − 10) = −90; cos α = −90/216.08 = −0.4165: 114.61° ✓ (accept 114.6).

**At 1200 rpm:** −190: 151.6°.

**Torque** stays rated: braking equally strong; braking power falls with the speed ✓.

**Mains get** 900 W, R 100 W.

**At 60 rpm:** E = 10: V = 0: 90° ✓: last moment of regeneration.

**Below it** plugging: takes from the mains.

**Time to stop** with constant current: straight line.
:::remember **E ∝ N first, then α.**
```

## Four quadrants: the dual converter

Put the possibilities on the plane of armature voltage $V_a$ (roughly the speed) against armature current $I_a$ (the torque):

| Converter | $V_a$ | $I_a$ | Quadrants | Why |
|---|---|---|---|---|
| Semi-converter | + only | + only | I | free-wheeling clamps $v_a$ at zero, never negative |
| Full converter | + or − | + only | I and IV | $\alpha > 90°$ gives negative $V_a$; thyristors pass current one way |
| **Dual converter** (two full converters back to back) | + or − | + or − | **all four** | the second bridge carries the reverse current |

![Dual converter drive: converter 1 and converter 2 connected in anti-parallel across the armature; converter 1 carries positive current (quadrants I and IV), converter 2 negative current (quadrants II and III)](fig:pe7-dual)

A **dual converter** (Chapter 3, *Dual converter*) is two full converters connected **back to back** (anti-parallel) across the armature. Converter 1 passes positive current; converter 2 passes negative current. Each can rectify or invert. So:
- forward motoring (I): converter 1 rectifies;
- forward braking (II): converter 2 inverts, current reversed, voltage still positive;
- reverse motoring (III): converter 2 rectifies;
- reverse braking (IV): converter 1 inverts.

No contactor is needed to reverse anything, so the drive can go from motoring to braking at once. Both converters must give the same average voltage, which gives $\alpha_1 + \alpha_2 = 180°$; in the circulating-current mode both are fired all the time with a reactor between them (Chapter 3 works the firing angles of GATE 2008 Q58).

```example Worked example 9: what gives four-quadrant operation
:::given
A dc drive fed from ac must work in all four quadrants. Choices: two fully controlled converters in series, back to back, in parallel, or two half-controlled converters back to back.
:::find
The right arrangement.
:::idea One bridge can turn the voltage, not the current. A second one, the other way round, does that.
:::step One full converter
two voltage polarities but one current direction: I and IV only
:::step Add a second full converter the other way round (back to back)
it carries the reverse current: II and III as well
:::step Half-controlled converters
cannot give negative voltage at all
:::answer
**Two fully controlled converters connected back to back** (a dual converter). In series or in parallel the same current direction is kept, so nothing is gained.
:::more **Two one-way streets, side by side in opposite directions:** now traffic can go both ways.

**Wrong turns**
- Series: higher voltage, same direction ✓.
- Parallel: more current, same direction ✓.
- Half-controlled back to back: voltage cannot turn negative: only quadrants I and III ✓ nice.

**One full converter:** I and IV.

**Two modes:** without circulating current: one bridge at rest, a pause of some ms; with: α₁ + α₂ = 180°, reactor between ✓.

**For small drives:** H-bridge with transistors from a dc link ✓.

**Alternative with one converter:** turn the field or a contactor: slow.

**Where?** Rolling mills, lifts, printing: many reversals.

**Circulating voltage** exists though averages are equal: instantaneous values differ ✓.
:::remember **Dual converter: four quadrants.**
```

## Closed-loop speed control

A real drive does not set $\alpha$ by hand. It measures the speed and the current and adjusts $\alpha$ by itself.

![Closed-loop dc drive with two loops: the speed controller compares the speed reference with the measured speed and gives a current reference, clamped at the safe limit; the inner current controller compares it with the measured armature current and sets the firing angle of the converter](fig:pe7-loops)

- The **outer speed loop** compares the wanted speed with the measured speed (from a tachogenerator or an encoder). Its output is not a firing angle but a **current (torque) reference**: "the motor needs this much torque to correct the speed".
- The **inner current loop** compares that reference with the measured armature current and adjusts the firing angle so the actual current follows it.

Why two loops? The speed reference may jump (a start, a reversal) and the motor's inertia makes the speed slow to follow. A single speed loop would then call for a huge voltage and a huge current. With the inner loop, the current reference is simply **clamped** at the safe value: the motor accelerates at its maximum allowed current, and never more. The inner loop also responds quickly to supply changes before they disturb the speed.

```example Worked example 10: why the inner current loop
:::given
An armature controlled separately excited dc motor drive with closed-loop speed control has an inner current loop.
:::find
Its main use: limit the speed, improve efficiency, limit the peak current, or reduce the steady state speed error.
:::idea The current is quick and dangerous, so its own loop watches it.
:::step What the outer loop gives
a current (torque) reference
:::step What the inner loop does
makes the actual current follow that reference, which can be clamped
:::answer
**It limits the peak current of the motor to the permissible value** (during starting, braking and sudden load changes). It does not set the speed limit or the steady error; those belong to the speed loop.
:::more **A guard at the door who never asks the boss:** he reacts within milliseconds.

**Wrong turns**
- "Reduces the steady error": job of the I part in the speed loop ✓.
- "Limits speed".

**Why inside?** Electrical time constant 10 ms against mechanical 1 s ✓: inner loop ten times quicker.

**How does it limit?** The speed controller's output is clipped: e.g. at 150% current: it can order no more ✓.

**What would happen without it?** Standstill: 220/0.2 = 1100 A against 50: fuses, commutator gone.

**During start:** current stays at the limit: constant torque: straight speed line ✓: shortest time (dynamics example 5).

**The same nest** in all drives: position → speed → current ✓ (cascade control).

**Tuning order:** innermost first.
:::remember **Inner loop: limits the current. Outer: speed.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks which converter gives four quadrants (a dual converter: two full converters back to back) and the maximum dc voltage of a converter feeding a motor (Chapter 3). It may also ask the three braking methods (energy to supply, to a resistor, or plugging).

```remember
- $V_a = E + I_aR_a$, $E = K\phi\omega$, $T = K\phi I_a$. Same field: speed $\propto E$, torque $\propto I_a$.
- Below base speed: armature voltage control, constant torque. Above: field weakening, constant power.
- 1-ph full converter $0.9V_s\cos\alpha$; semi $0.45V_s(1 + \cos\alpha)$; 3-ph full $1.35V_L\cos\alpha$.
- Semi: quadrant I only. Full: I and IV. Dual converter: all four.
- Regenerative braking: reverse the emf, fire at $\alpha > 90°$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks the speed and firing-angle numericals:
- speed from a half-controlled rectifier (2004);
- the supply power factor at reduced speed (2007): $0.955\cos\alpha$ with $\cos\alpha = V_a/1.35V_L$;
- the firing angle for regenerative braking at a given current (2008, 2024): $V_{d0}\cos\alpha = -(E - I_aR_a)$;
- the inner current loop (2001); the dual converter's firing angles (2008 Q58, in Chapter 3).

```watchout
- Use $E$ at the **new** speed: $E \propto$ speed with a fixed field.
- In braking, $I_aR_a$ is **subtracted** from $E$ (the armature burns part of what it generates).
- A braking firing angle is always more than 90°; a motoring one less than 90°.
- The supply power factor does not depend on the load current, only on $\alpha$.
```
