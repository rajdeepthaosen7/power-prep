## The problem at the first instant

Switch a DC motor straight onto its supply. At that first instant the armature has not moved yet. A still armature cuts no flux, so the **back emf is zero**. Nothing opposes the supply except the armature resistance:

$$I_{start} = \frac{V - 0}{R_a} = \frac{V}{R_a}$$

$R_a$ is a fraction of an ohm. So this current is ten or twenty times the rated current.

```example Worked example 1: starting current, and the resistance to tame it
A $\given{250\ \text{V}}$ motor has $R_a = \given{0.25\ \Omega}$ and a rated current of $\given{50\ \text{A}}$. Find the current on direct switching. What resistance must be added in series to limit the starting current to $\given{1.5}$ times rated?
:::given $V = 250$ V, $R_a = 0.25\ \Omega$, $I_{rated} = 50$ A
:::find $\find{I_{start}}$ direct; $\find{R_{ext}}$
:::idea At rest there is no back emf. An added resistance does its work until the motor turns.
:::step Direct start ($E_b = 0$). $\fx{I = V/R_a}$
$250 \div 0.25 = 1000$ A
:::step Allowed starting current.
$1.5 \times 50 = 75$ A
:::step Total resistance needed. $\fx{R_{total} = V/I}$
$250 \div 75 = 3.33\ \Omega$
:::step Subtract what is already there.
$3.33 - 0.25 = 3.08\ \Omega$
:::answer $\ans{1000\ \text{A direct; add about } 3.08\ \Omega}$. Direct switching would draw 20 times the rated current.
:::more **Holding the door while someone inside still pushes with full strength:** at start nobody pushes back.

**Wrong turns**
- 3.33 Ω as the answer: R_a is already there.
- 1.5 × 1000.
- Field also with a resistance: no: full field at start, so that there is much torque and quickly much back emf.

**As it speeds up:** at 50% speed (E_b ≈ 125): 37.5 A: torque only half of the start: so one cuts out resistance in steps: next example.

**Heat in the starter:** about as much as the kinetic energy that the rotor gets: ½Jω²: the starter is built for short time only: a stuck handle burns it.

**Without a starter?** A chopper or controlled rectifier raises the voltage slowly: V = I·R_a = 18.75 V is enough at the beginning: no heat: today's way (soft start).

**Three-point starter:** no-volt coil, overload release: know both names and what they do.
:::remember **R_total = V/I_allowed, then minus R_a.**
```

What would 1000 A do? It would overheat the armature, cause heavy **sparking** at the commutator (topic 3), give the load a violent **jerk**, and pull down the supply voltage for everyone else on the line.

```definition
**Starter:** a variable resistance put **in series with the armature** at starting. Its job is to **limit the starting current** to a safe value (about 1.5 to 2 times rated). As the motor speeds up and the back emf builds up, the resistance is cut out step by step, until at full speed it is fully out.
```

```remember
During starting, keep the **field at full strength** (field rheostat fully cut out). Two reasons:
1. Full flux gives the most torque per ampere ($T = K\phi I_a$), so the motor gets up to speed quickly with the least current.
2. Weak flux would let the motor race (speed goes as $1/\phi$).
```

Small motors (below about 1 kW) can be switched on directly: their armature resistance is relatively larger and their inertia small, so the current falls quickly.

## Designing the starter steps
<!-- gate: skip -->

How large should each section of the starter be? The idea: let the current swing between a **top limit** $I_1$ (the largest the motor can safely take) and a **bottom limit** $I_2$ (enough torque to keep accelerating).

![Starting current swinging between I1 and I2 as each section is cut out, while the speed climbs](fig:em2-starter-steps)

**Step 1. First stud.** The motor is still, $E_b = 0$. The total resistance $R_1$ (starter plus $R_a$) must hold the current to $I_1$:

$$R_1 = \frac{V}{I_1}$$

**Step 2. The motor speeds up on this stud.** $E_b$ rises, so the current falls. When it has fallen to $I_2$, the back emf is some value $E_1$:

$$I_2 = \frac{V - E_1}{R_1}$$

**Step 3. Cut out one section.** The resistance drops to $R_2$. The speed cannot change in an instant (the armature is heavy), so $E_b$ is still $E_1$. The current jumps back up to $I_1$:

$$I_1 = \frac{V - E_1}{R_2}$$

**Step 4. Divide the two equations.** The top lines are the same $(V - E_1)$, so they cancel:

$$\frac{I_2}{I_1} = \frac{R_2}{R_1}$$

The same happens on every stud. So each total resistance is the previous one times the same number $k = I_2/I_1$:

```formula
$$\frac{R_2}{R_1} = \frac{R_3}{R_2} = \dots = k = \frac{I_2}{I_1}$$
$R_1 = V/I_1$, and the last value is $R_a$ itself (all sections cut out). With $n$ sections: $R_a = R_1k^n$, so $k^n = \dfrac{I_1R_a}{V}$.
```

The totals form a **geometric series** (each one a fixed fraction of the last), so the sections get smaller and smaller.

```example Worked example 2: designing a 4-section starter
A $\given{240\ \text{V}}$ shunt motor has $R_a = \given{0.25\ \Omega}$. The starting current must not exceed $\given{60\ \text{A}}$. The starter has $\given{4}$ sections. Find the total resistance on each stud, the size of each section, and the lower current limit.
:::given $V = 240$ V, $R_a = 0.25\ \Omega$, $I_1 = 60$ A, $n = 4$
:::find the totals $R_1 \dots R_5$, the sections, and $\find{I_2}$
:::idea The current falls as the motor speeds up; then a section is cut out and it jumps back up. Equal jumps need resistances in equal ratio.
:::step First total. $\fx{R_1 = V/I_1}$
$240 \div 60 = 4\ \Omega$
:::step Find $k$. $\fx{k^n = I_1R_a/V}$
$60 \times 0.25 = 15$
$15 \div 240 = 1/16$
:::step Fourth root of 1/16.
$k = 1/2 = 0.5$
:::step Totals, each half the last.
$4,\ 2,\ 1,\ 0.5,\ 0.25\ \Omega$ (the last is $R_a$)
:::step Sections = differences.
$4 - 2 = 2$; $2 - 1 = 1$; $1 - 0.5 = 0.5$; $0.5 - 0.25 = 0.25\ \Omega$
:::step Lower current limit. $\fx{I_2 = kI_1}$
$0.5 \times 60 = 30$ A
:::answer Sections $\ans{2,\ 1,\ 0.5,\ 0.25\ \Omega}$ (starter total 3.75 Ω); current swings between $\ans{60\ \text{A and } 30\ \text{A}}$. Check: on the last step, $E_b$ when the current falls to 30 A on the 0.5 Ω total is $240 - 30 \times 0.5 = 225$ V; with only $R_a$ the current becomes $(240 - 225)/0.25 = 60$ A ✓.
:::more **Stairs with equal ratio, not equal height:** each step halves what is left.

**Wrong turns**
- Equal sections of 0.94 Ω: the current peaks would be different.
- n = 5: totals are one more than sections.
- k = I₂/I₁ > 1.
- $k^n = \dfrac{R_a}{R_1}$ with n = number of studs.

**Why a ratio?** At the moment of switching E_b is the same: I₂R₁ = I₁R₂ (same V − E_b): R₂/R₁ = I₂/I₁ = k ✓ for each step.

**Speeds at the switching:** E_b = 240 − 30 × 4 = 120 V (50%), then 75%, 87.5%, 93.75%, end 96.9% at 30 A: each step halves the rest ✓.

**If I₂ is given and n asked:** $n = \dfrac{\ln(I_1R_a/V)}{\ln(I_2/I_1)}$.

**Average current** 45 A must give more torque than the load, or it hangs on one stud.

**For series motors** the flux changes with the current too: another formula: rarely asked.
:::remember **kⁿ = I₁R_a/V. Each total = k × the last.**
```

## The three-point starter: a guided tour
<!-- gate: skip -->

![Three-point starter connected to a shunt motor](fig:em2-starter)

A three-point starter has three terminals: **L** (line), **F** (field) and **A** (armature). Follow the figure.

1. **The handle and studs.** The handle moves over a row of brass **studs**. Between the studs sit sections of the starting resistance (sized as we just designed). In the OFF position the handle touches nothing.
2. **Starting.** Move the handle to the first stud. Now the current goes: supply → L → handle → the **whole** starting resistance → A → armature. At the same time the shunt field is fed (through a brass arc) at full voltage, so the field is at full strength.
3. **Speeding up.** As the motor speeds up, the back emf grows and the current falls. Move the handle stud by stud. Each step cuts out one section of resistance, and the current jumps up again to a safe value.
4. **Running.** On the last stud all the resistance is out. The handle is held there by an electromagnet, the **hold-on coil** (also called the **no-volt coil**, NVC).

The hold-on coil is **in series with the shunt field**. That is clever. If the supply fails, or the field circuit breaks, the coil loses its current, lets go of the handle, and a spring pulls it back to OFF. Why does this matter?

- **After a supply failure**, the handle is back at OFF. When power returns, the motor does not restart with no resistance in circuit (which would give the full $V/R_a$ current).
- **If the field breaks**, the motor is disconnected before it can race away.

There is also an **overload release**: a coil carrying the motor current. If the current gets too high, it pulls up an armature that short-circuits the hold-on coil, so the handle again drops to OFF.

### Two-point and four-point starters

```formula
| Starter | Used for | Special feature |
|---|---|---|
| **Two-point** | **series** motors | **no-load release**: the hold-on coil carries the load current, so if the load (current) falls away the motor is disconnected. This protects a series motor from running away on no load. |
| **Three-point** | **shunt** and compound motors | hold-on coil **in series with the shunt field** |
| **Four-point** | shunt motors with **wide field (speed) control** | hold-on coil connected **across the supply** through its own resistance, independent of the field current |
```

Why is a four-point starter needed? In a three-point starter the hold-on coil shares the field current. To raise speed we weaken the field (we will see this next) by adding resistance in the field. If we weaken it a lot, the hold-on coil gets too little current and drops the handle: the motor stops unexpectedly. The four-point starter feeds the hold-on coil separately, so field control no longer disturbs it. (The price: it no longer protects against an open field.)

## Speed control: three handles

Topic 5 gave us the speed equation. With an extra resistance $R_{ext}$ in the armature circuit:

$$N \text{ goes as } \frac{V - I_a(R_a + R_{ext})}{\phi}$$

Three things can be changed: the flux $\phi$, the armature voltage $V$, and the armature resistance. That gives three methods.

First, one definition.

```definition
**Base speed:** the speed at rated armature voltage, rated armature current and **full** field. It is the "normal" speed on the nameplate.
```

Each method changes the speed–torque line of topic 5, $\omega = V/K\phi - (R_a + R_{ext})T/(K\phi)^2$, in its own way:

![How each method moves the speed-torque line: (a) resistance tilts it, (b) voltage shifts it down in parallel, (c) weak field lifts it and makes it steeper](fig:em2-control-lines)

- **(a) Armature resistance:** the starting point $V/K\phi$ stays put; the slope grows. The line **swings down**.
- **(b) Armature voltage:** the slope stays the same; the starting point falls with $V$. The line **moves down in parallel**.
- **(c) Field weakening:** $K\phi$ is on the bottom of both terms. The starting point rises (higher speed), and the slope grows even faster (it has $(K\phi)^2$ underneath).

### 1. Field (flux) control: speeds ABOVE base speed

Put a rheostat in series with the shunt field. More resistance → less field current → **less flux** → **higher speed**.

- It only weakens the field (you cannot raise it above full), so it gives speeds **above** base speed.
- It is **cheap and efficient**: the field current is small (a few amperes), so little power is lost in the rheostat.
- Too weak a field gives poor commutation and instability (strong armature reaction), so the top speed is limited, usually to about 2 to 3 times base speed.

**Why constant power?** Keep the armature at rated voltage $V$ and rated current $I_a$ (the most it can carry without overheating). Then the power going in, $VI_a$, is the same at every field setting, and so is $E_bI_a = T\omega$. Look at the two halves: weakening $\phi$ makes $\omega$ go up as $1/\phi$, while $T = K\phi I_a$ goes down in proportion to $\phi$. Their product stays the same. This is a **constant-power** region: as speed rises, the torque available falls.

```example Worked example 3: field weakening
A shunt motor runs at $\given{1000\ \text{rpm}}$. Its flux is reduced by $\given{20\ \%}$. Neglect the change in armature drop. Find the new speed, and the torque available at rated current as a fraction of the old.
:::given $N_1 = 1000$ rpm, $\phi_2 = 0.8\,\phi_1$
:::find $\find{N_2}$, and $T_2/T_1$
:::idea With less flux the motor must run faster to make the same back emf. But each ampere pushes less.
:::step Speed goes as $1/\phi$ (same $E_b$). $\fx{N_2 = N_1 \times \phi_1/\phi_2}$
$1000 \div 0.8 = 1250$ rpm
:::step Torque goes as $\phi$ at the same current.
$T_2/T_1 = 0.8$
:::answer $\ans{N_2 = 1250\ \text{rpm}}$; torque at rated current $\ans{80\ \%}$ of before. Weakening the field **raises** speed; $1.25 \times 0.8 = 1$, so the power is unchanged ✓.
:::more **A thinner headwind: he runs faster, but his hands have less grip.**

**Wrong turns**
- 800 rpm: "less flux, less speed".
- 1200: +20%.
- Load torque constant: then the current must rise: 1/0.8 = 1.25 times: with R_a this lowers the speed a little: read which one is constant.

**With numbers and constant torque:** 220 V, R_a = 0.5, 40 A: E_b = 200; then 50 A: 195 V: N = 1000 × 0.975/0.8 = 1219 rpm.

**Range:** up to 2 times (with interpoles 3 to 6): limited by commutation, armature reaction and mechanical strength.

**Whole picture of speed control:** below base speed: by voltage: constant torque (full flux, full current); above: by field: constant power. The same picture returns in induction-motor drives (V/f and field weakening) and in electric cars.

**Is there a case where weakening lowers the speed?** Yes: if E_b < V/2 (very heavy load): rare, but asked.
:::remember **Weak field: speed up, torque down, power equal.**
```

### 2. Armature voltage control: speeds BELOW base speed

Keep the field full, and vary the voltage applied to the armature. Modern way: a controlled rectifier (thyristor converter) or a chopper. Old way: the **Ward-Leonard system**.

![Ward-Leonard system: a motor-generator set gives the DC motor an armature voltage that can be set anywhere from zero to full, in either direction](fig:em2-ward-leonard)

**How Ward-Leonard works.** An AC motor turns a DC generator G at constant speed. G's armature feeds the working motor M's armature directly. M's field is kept at full strength from a separate exciter. Now turn up G's field with a rheostat: G's voltage rises smoothly from zero to rated, and M runs from standstill up to base speed. Reverse G's field: its voltage reverses and M runs the other way. Weaken M's field to go above base speed. It is smooth and covers a huge range, but it needs three machines, so it is costly and bulky.

- Gives **smooth control from zero up to base speed**.
- Flux fixed and current rated → torque $K\phi I_a$ is the same at every speed. This is a **constant-torque** region.
- Efficient, smooth, wide range. Ward-Leonard is used for lifts, rolling mills, paper machines, mine winders.

### 3. Armature resistance (rheostatic) control: below base speed

Add a resistance in series with the armature. Bigger drop → lower $E_b$ → lower speed.

- **Simple and cheap** to install.
- **Wasteful:** the full armature current flows through the resistor and heats it.
- Speed changes a lot with load (poor speed regulation), because the steeper line droops more.
- Used where low speeds are needed only for short times (cranes, hoists, traction).

**How wasteful? Derived.** The power taken by the armature circuit is $VI_a$. The power converted to mechanical form is $E_bI_a$. So the efficiency of the armature circuit is

$$\eta_{arm} = \frac{E_bI_a}{VI_a} = \frac{E_b}{V}$$

At no load, $E_b$ is almost $V$ and the speed is $N_0$. Speed goes with $E_b$ (field constant), so $E_b/V \approx N/N_0$:

```formula
$$\eta_{arm} \approx \frac{N}{N_0}\qquad(\text{armature resistance control})$$
Half speed → about half the input burnt in the resistors.
```

```example Worked example 4: armature resistance control
A $\given{240\ \text{V}}$ shunt motor has $R_a = \given{0.4\ \Omega}$. It takes $\given{30\ \text{A}}$ at $\given{1200\ \text{rpm}}$. A resistance of $\given{3.6\ \Omega}$ is put in series with the armature; the load torque stays the same. Find the new speed and the power wasted in the added resistance.
:::given $V = 240$ V, $R_a = 0.4\ \Omega$, $I_a = 30$ A, $N_1 = 1200$ rpm, $R_{ext} = 3.6\ \Omega$
:::find $\find{N_2}$ and the loss in $R_{ext}$
:::idea A resistance eats part of the voltage, so less is left for back emf and speed. The eaten part is heat.
:::step Same torque, same flux → same current.
$I_a = 30$ A
:::step Old back emf.
$30 \times 0.4 = 12$
$240 - 12 = 228$ V
:::step New back emf.
$0.4 + 3.6 = 4\ \Omega$
$30 \times 4 = 120$
$240 - 120 = 120$ V
:::step New speed. $\fx{N_2 = N_1 \times E_{b2}/E_{b1}}$
$120 \div 228 = 0.526$
$1200 \times 0.526 = 632$ rpm
:::step Loss in the added resistance. $\fx{I_a^2R_{ext}}$
$30^2 = 900$
$900 \times 3.6 = 3240$ W
:::answer $\ans{N_2 \approx 632\ \text{rpm}}$; $\ans{3.24\ \text{kW}}$ wasted. The armature input is $240 \times 30 = 7.2$ kW and $E_b/V = 120/240 = 50\ \%$: half the power is burnt, at about half the no-load speed ✓.
:::more **Driving with the foot on the brake and on the gas:** it is slow, and it burns.

**Wrong turns**
- Speed ∝ R_a/(R_a + R_ext).
- 600: E_b ratio with 240.
- Current falls: load torque is the same, so not.

**Speed depends on the load:** at 10 A: E_b = 200: 1053 rpm: with a light load hardly slower: bad regulation: second weakness besides heat.

**Compare: the same speed with lower voltage** (Ward-Leonard or chopper): needed V = 120 + 12 = 132 V: heat only 360 W: input 3.96 kW instead of 7.2.

**Cost:** 3.24 kW × 4000 h × 7 rupees = 90,000 rupees a year: one chopper pays itself in months.

**Rule of thumb:** efficiency of the armature circuit = E_b/V ≈ speed/no-load speed.

**Where still used?** Cranes for short times, starting.

**The no-load speed stays the same** with resistance: lines through one point: with voltage control they are parallel.
:::remember **Below base speed, but wasteful.**
```

![Speed control regions of a DC motor](fig:em2-speed-regions)

```formula
| Method | Speed range | Region | Efficiency |
|---|---|---|---|
| Field control | **above** base | constant **power** | good |
| Armature voltage control | **below** base | constant **torque** | good |
| Armature resistance control | below base | constant torque | **poor** (about $N/N_0$) |
```

```remember
More resistance in the **field** → **faster**. More resistance in the **armature** → **slower**. This pair is asked again and again.
```

## Reversing the direction of rotation

The direction of torque depends on **two** things: the direction of the flux and the direction of the armature current (Fleming's left-hand rule).

```remember
- Reverse **either** the field current **or** the armature current (not both) → the motor reverses.
- Swapping the two **supply leads** of a shunt or series motor reverses **both** → **no change** in direction.
- In practice the **armature** is reversed, because the field has high inductance: it reverses slowly and gives a high voltage when broken.
```

## Electric braking: make the motor a generator

To stop a motor quickly, we make it act as a **generator**. A generator's current flows against the motor's current, so its torque **opposes** the rotation, and the machine slows down. The three methods differ only in **where the energy goes**.

![The three braking connections: (a) dynamic, (b) plugging, (c) regenerative](fig:em2-braking)

**1. Regenerative braking.** The load drives the motor **faster** than its no-load speed. Examples: a train going downhill, a crane lowering a heavy load. Now $E_b > V$, so the machine becomes a generator and pushes current **back into the supply** (topic 4). The energy is not wasted: it is **returned to the mains**. It can hold the speed down, but it cannot bring the motor to a stop (it needs $E_b > V$, and $E_b$ falls with speed).

**2. Dynamic (rheostatic) braking.** **Disconnect the armature from the supply** and connect it across a **resistance** $R_b$, keeping the field excited. The spinning armature generates an emf and drives a current through the resistance. The kinetic energy becomes **heat in the resistance**. As the speed falls, the emf and the current fall, so the braking torque falls too: the last part of the stop is slow.

**3. Plugging (counter-current braking).** **Reverse the armature supply connections** while the motor is running. Now the supply voltage and the back emf **add**: nearly $2V$ acts on the armature. A huge current flows (so extra resistance is put in), giving a very strong braking torque. This is the **fastest** stop, because even at zero speed the supply still drives a current. But that is also its danger: the supply must be **switched off at zero speed**, or the motor will start running in reverse.

```example Worked example 5: resistance for dynamic braking
A $\given{240\ \text{V}}$ motor with $R_a = \given{0.25\ \Omega}$ is running with a back emf of $\given{230\ \text{V}}$. For dynamic braking its armature is switched across a resistor. What resistor keeps the first braking current to $\given{100\ \text{A}}$?
:::given $E_b = 230$ V, $R_a = 0.25\ \Omega$, $I_{max} = 100$ A
:::find $\find{R_b}$
:::idea Cut off from the supply the motor becomes a generator, and its energy goes into the resistor.
:::step Only the armature's own emf drives the current now.
$230$ V
:::step Total resistance needed. $\fx{R = E_b/I}$
$230 \div 100 = 2.3\ \Omega$
:::step Subtract $R_a$.
$2.3 - 0.25 = 2.05\ \Omega$
:::answer $\ans{R_b \approx 2.05\ \Omega}$
:::more **A bicycle dynamo as a brake:** the lamp gets the energy of the ride.

**Wrong turns**
- 240 V in the sum.
- 2.3 as the answer.
- "Holds the load at standstill": no emf, no torque: it cannot hold.

**Braking torque** ∝ I ∝ speed: dies out e-shaped: speed $\omega_0e^{-t/\tau}$ with $\tau = \dfrac{JR}{(K\phi)^2}$.

**Energy:** ½Jω² goes into the resistor (and R_a in the ratio 2.05 : 0.25).

**In stages:** at half speed the current is 50 A: cut out part of the resistor: 0.9 Ω: again 100 A: quicker stop.

**A field is needed:** separately excited: stays; series motor: reverse the field, or it will not build up; shunt: field stays at the supply.

**Three electrical brakes compared:** regenerative: energy back, only above no-load speed; dynamic: energy as heat, down to near zero; plugging: strongest, energy even taken from the mains.

**In lifts and cranes** plus a mechanical brake: always.
:::remember **R = E_b/I − R_a.** The brake fades with speed.
```

```example Worked example 6: current at the instant of plugging
The same motor ($\given{240\ \text{V}}$, $R_a = \given{0.25\ \Omega}$, $E_b = \given{230\ \text{V}}$) is plugged instead. What resistance must be added so that the braking current does not exceed $\given{100\ \text{A}}$? What current flows just as the motor reaches zero speed?
:::given $V = 240$ V, $E_b = 230$ V, $R_a = 0.25\ \Omega$, $I_{max} = 100$ A
:::find $\find{R_{ext}}$, and the current at zero speed
:::idea With the supply reversed both voltages push the same way: nearly twice the voltage.
:::step In plugging, supply and back emf add.
$240 + 230 = 470$ V
:::step Total resistance needed. $\fx{R = (V + E_b)/I}$
$470 \div 100 = 4.7\ \Omega$
:::step Subtract $R_a$.
$4.7 - 0.25 = 4.45\ \Omega$
:::step At zero speed $E_b = 0$; only the supply drives the current.
$240 \div 4.7 = 51$ A
:::answer $\ans{R_{ext} \approx 4.45\ \Omega}$. Without it the current would be $470 \div 0.25 = 1880$ A. At zero speed about 51 A still flows, so the motor would start turning backwards unless it is switched off.
:::more **Throwing the engine into reverse while the ship still runs forward.**

**Wrong turns**
- 240 − 230 = 10 V.
- Resistance of example 5 kept.
- "Current zero at zero speed": this is dynamic braking.

**Energy:** at the start the mains give 240 × 100 = 24 kW **and** the rotor gives 23 kW: 47 kW go into the resistor: from full speed to zero about three times the kinetic energy is burnt (for small load).

**Torque hardly falls:** from 100 to 51 A: strong until the end: shortest braking time. That is why it is used in rolling mills and presses in spite of the loss.

**Zero-speed switch** opens the contactor.

**Going on in reverse** without switching off is the usual reversing drive.

**Induction motor:** two phases exchanged: slip = 2 − s: the same idea and the same words: next chapter.

**A fourth type:** a crane load pulls the motor backward against its own torque: "plugging by overhauling load".
:::remember **Plugging: (V + E_b)/I.** Switch off at zero, or it runs backward.
```

```formula
| Method | How | Energy goes to | Notes |
|---|---|---|---|
| **Regenerative** | load drives the motor above no-load speed, $E_b > V$ | **back to the supply** | most efficient; cannot stop the motor |
| **Dynamic (rheostatic)** | armature cut off from supply and connected across a **resistor** | heat in the resistor | braking torque falls with speed |
| **Plugging** | **armature supply reversed** while running | heat (both kinetic energy and supply energy) | fastest; about $2V$ on armature; cut supply at zero speed |
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Starter limits starting current because $E_b = 0$ at start. Field at full strength during starting.
- Starter steps: $R_{n+1}/R_n = I_2/I_1$, a geometric series; $R_1 = V/I_1$.
- **2-point**: series motor (no-load release). **3-point**: shunt motor (hold-on coil in series with field). **4-point**: shunt motor with field control (hold-on coil across supply).
- Field control → **above** base speed, **constant power**. Armature voltage control (Ward-Leonard) → **below** base speed, **constant torque**. Armature resistance → wasteful, efficiency about $N/N_0$.
- Weaken the field → speed rises. Field opens while running → dangerous overspeed.
- Reverse field **or** armature, not both. Swapping supply leads does not reverse.
- Regenerative: energy back to supply. Dynamic: armature disconnected and connected across a resistance. Plugging: reverse armature connections; fastest.
```

```watchout
- More resistance in the **field** → **faster**; in the **armature** → **slower**.
- Plugging reverses the **armature** connections, not the field.
- In plugging, $V$ and $E_b$ **add** ($V + E_b$); in dynamic braking only $E_b$ drives the current.
- Regenerative braking cannot bring the motor to rest.
```

**Typical GATE-style question:** *"A shunt motor's starter must keep the armature current between 50 A and 25 A on a 200 V supply. The total resistance in circuit on the first stud is…, and on the second stud…"* $R_1 = 200/50 =$ **4 Ω**; $k = 25/50 = 0.5$, so $R_2 =$ **2 Ω**.
