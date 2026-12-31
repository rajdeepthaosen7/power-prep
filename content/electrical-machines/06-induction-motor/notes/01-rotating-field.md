## The workhorse of every power station

Walk through any thermal power station, like APGCL's Namrup or Lakwa plants. The boiler feed pumps, the induced-draft and forced-draft fans, the cooling water pumps, the coal mills and the conveyors are almost all driven by **three-phase induction motors**. A cage induction motor has no brushes, no commutator and no DC supply. You connect three wires and it runs for years. That is why it carries more industrial load than every other motor put together, and why the exam asks about it every year.

The whole machine rests on one beautiful idea: **three stationary coils fed with three-phase current make a magnetic field that spins**. Once you see that, everything else follows. This lesson builds that idea step by step: first the parts of the machine, then the spinning field and its speed, then why the rotor follows the field but can never catch it, and last the two faults (crawling and cogging) that a real winding can cause.

## Construction

An induction motor has only two main parts: a still part outside, the **stator**, and a turning part inside, the **rotor**. A thin ring of air, the **air gap**, separates them.

![Cross-section of an induction motor: stator core with a 3-phase winding in its slots, the air gap, and a cage rotor on the shaft](fig:em6-cross-section)

Look at the picture from the outside in.

1. **Stator core.** A hollow cylinder made of thin steel sheets (laminations), insulated from each other. Thin sheets stop large eddy currents, just as in a transformer core.
2. **Stator slots and winding.** Slots on the inner face of the core hold a **three-phase winding**. Each phase is spread over many slots (a "distributed" winding). The three phases, A, B and C, are placed **120° apart** around the bore. This winding is connected to the supply.
3. **Air gap.** As small as the makers can manage: about 0.4 to 1 mm.
4. **Rotor core and rotor conductors.** Another laminated cylinder, with slots near its surface. What goes into these slots decides the type of rotor.
5. **Shaft and bearings.** The shaft carries the rotor and delivers the mechanical output.

```definition
**Three-phase induction motor:** an AC motor in which the rotor gets its current by **induction** from the stator field. There is no electrical connection to the rotor.
- **Stator:** laminated core with a **3-phase distributed winding**, fed from the supply.
- **Rotor:** one of two kinds:
  - **Squirrel cage:** copper or aluminium bars in the slots, shorted by **end rings**. Simple, rugged, cheap, almost no maintenance.
  - **Wound (slip-ring):** a 3-phase winding (usually star) brought out to **three slip rings**, so external resistance can be added to the rotor.
```

![The two kinds of rotor](fig:em6-construction)

Why is it called a "squirrel cage"? Take the rotor iron away and the bars with their two end rings look like the round exercise wheel of a pet squirrel. The bars are short-circuited at both ends, permanently. You cannot get at the rotor circuit from outside.

In the **slip-ring** (wound) rotor, the slots carry a proper three-phase winding, like the stator's. Its three ends are joined to three brass rings on the shaft. Carbon brushes press on the rings, so we can connect a **resistance** into each rotor phase from outside. In lesson 3 we will see why that extra resistance gives a big starting torque with a small starting current.

About **90 %** of induction motors are cage motors. The slip-ring motor costs more, needs brush maintenance, and is used only where its extra resistance is really needed: cranes, hoists, lifts and mills that have to start under heavy load.

### Why the air gap is kept so small

Flux has to cross the air gap twice on its path (stator to rotor, and back). Iron lets flux through very easily; air does not. Almost all the **magnetising mmf** (ampere-turns) of the motor is spent pushing flux across the air gap.

For a gap of length $g$ (metres) with flux density $B$ (tesla), the field strength needed in the air is $H = B/\mu_0$, where $\mu_0 = 4\pi\times10^{-7}$ H/m is the permeability of air. The mmf for the gap is $H\times g$:

$$\text{gap mmf} = \frac{B}{\mu_0}\,g$$

So the magnetising mmf, and with it the **magnetising current**, rises in proportion to the gap. Now the key point: the magnetising current only builds the flux. It does no useful work, so it is **reactive** current, lagging the voltage by 90°. More reactive current means a **lower power factor**.

```example Worked example 1: what a bigger air gap costs
A motor needs a gap flux density of $\given{0.6\ \text{T}}$. Find the mmf needed to push the flux across a $\given{0.5\ \text{mm}}$ gap, and again across a $\given{1\ \text{mm}}$ gap.
:::given $B = 0.6$ T, $g = 0.5$ mm and $1$ mm, $\mu_0 = 4\pi\times10^{-7}$ H/m
:::find gap mmf in each case
:::idea Almost all ampere-turns go into the thin gap of air. Twice the gap, twice the magnetising current.
:::step $\mu_0 = 4\times3.1416\times10^{-7}$
$12.566\times10^{-7}$ H/m
:::step $H = B/\mu_0 = 0.6 \div (12.566\times10^{-7})$
$477\,500$ A/m (about)
:::step Gap mmf for 0.5 mm: $477\,500\times0.0005$
$239$ A-turns
:::step Gap mmf for 1 mm: $477\,500\times0.001$
$477$ A-turns
:::answer $\ans{239\ \text{and}\ 477\ \text{A-turns}}$. Doubling the gap doubles the magnetising current. The motor draws more lagging current for the same flux, so its power factor (mainly at light load) becomes worse.
:::more **A river with a short ferry in it:** kilometres of good road count little; the ferry costs the time. The iron is the road, the gap the ferry.

**Wrong turns**
- The gap counted once for a flux that crosses it twice (north and south): for a whole magnetic loop double: 478 for 0.5 mm. Read "across a gap".
- µ_r of iron put in.
- mm not turned into m.

**Compare with the iron:** 30 cm of path at 0.6 T in steel: about 100 A/m · 0.3 = 30 A-turns: a tenth.

**In the motor:** this is why it takes 30 to 50% of rated current at no load, a transformer only 2 to 5%: no gap there.

**Then why not a smaller gap?** The rotor must not touch the stator: 0.3 to 2 mm for bearing wear and bending. Also the losses in the tooth surfaces grow.

**Synchronous machine:** the opposite wish: a **large** gap makes X_s small and stability better; it can afford it because the rotor winding (dc) gives the ampere-turns.

**Pull on the surface:** B²/2µ₀ = 143 kN/m²: if the rotor sits off-centre it is drawn further to that side.
:::remember **mmf = B·g/μ₀. So small gaps.**
```

```remember
**The air gap is kept as small as possible** (about 0.4 to 1 mm). The magnetising current has to push flux across the air gap. A larger gap needs more magnetising current, and that current is **reactive**, so the motor's **power factor gets worse**. This is a favourite one-mark question. (The gap cannot be made zero: the rotor must turn freely, and the shaft bends and the bearings wear a little.)
```

## How three still coils make a spinning field

### One coil alone: a field that only pulses

Feed one coil (say phase A) with AC. Its mmf points along the coil's own axis. When the current is positive, the mmf points one way along the axis; when it is negative, it points the other way; in between it shrinks to zero. The field **pulses up and down in one fixed direction**. It does not move round. (We come back to this "pulsating field" in lesson 4, because a single-phase motor has exactly this problem.)

### Three coils together: add them as arrows

Put three identical coils on the stator, their axes **120° apart in space**. Feed them with three currents that are **120° apart in time**. Each coil's mmf pulses along its own axis. None of them moves. Now add the three arrows at a few instants (see the drawing):

- At $\omega t = 0°$, phase A is at its peak (1). B and C are each at minus one half. A's arrow is full length along axis A. B and C, being negative, point backwards along their axes; their two halves add up to another half along axis A. Total: $1 + 0.5 = 1.5$ times one phase's peak, along **axis A**.
- At $\omega t = 60°$, C is at its negative peak and A and B are each at plus one half. The total is again 1.5 times, but now pointing **60° further round**.
- At $\omega t = 120°$, B is at its peak, and the total points along **axis B**.

![Adding the three phase mmfs at three instants](fig:em6-rotating-field)

The resultant keeps the **same length** at every instant, and it turns through the **same angle as $\omega t$**. So it is a field of constant size, rotating smoothly.

A good picture is the "Mexican wave" in a cricket stadium. Every spectator only stands up and sits down in their own seat. Nobody walks anywhere. Yet the wave runs round the whole stadium. Each stator coil is one spectator: it only pulses in its own place, but because the three pulses come one after another, the peak of the field travels round the gap.

### The same result with a little algebra

Let $\theta$ be the position round the air gap, measured from axis A (in degrees, for a 2-pole machine). Let $F_m$ be the peak mmf of one phase (ampere-turns), and $\omega = 2\pi f$ the angular frequency of the supply ($f$ in Hz). Phase A's mmf at position $\theta$ is its current times how much it "faces" that position:

$$F_A = F_m\cos\omega t\,\cos\theta$$
$$F_B = F_m\cos(\omega t - 120°)\cos(\theta - 120°), \qquad F_C = F_m\cos(\omega t - 240°)\cos(\theta - 240°)$$

Use the school identity $\cos x\cos y = \tfrac12\cos(x - y) + \tfrac12\cos(x + y)$ on each:

$$F_A = \tfrac12F_m\cos(\theta - \omega t) + \tfrac12F_m\cos(\theta + \omega t)$$
$$F_B = \tfrac12F_m\cos(\theta - \omega t) + \tfrac12F_m\cos(\theta + \omega t - 240°)$$
$$F_C = \tfrac12F_m\cos(\theta - \omega t) + \tfrac12F_m\cos(\theta + \omega t - 480°)$$

Look at the second terms. They are three equal waves shifted by 0°, 240° and 480° (= 120°). Three equal arrows 120° apart add to **zero**, exactly as three balanced phase currents add to zero. The first terms are all the same, so they simply add:

$$F_{net} = \tfrac32F_m\cos(\theta - \omega t)$$

What does $\cos(\theta - \omega t)$ mean? Its peak is where $\theta - \omega t = 0$, that is at $\theta = \omega t$. As time goes on, the peak position $\theta$ grows steadily: the wave **travels round the gap at $\omega$ radians per second** (for 2 poles), keeping the constant height $\tfrac32F_m$. The pictures and the algebra agree.

In the smooth air gap the flux density follows the mmf, so the same holds for $B$.

```formula
Resultant field of a balanced 3-phase winding:
$$B_{net} = \frac{3}{2}B_m \quad\text{(constant)}$$
$B_m$ = peak flux density due to one phase alone. It rotates at the **synchronous speed**
$$\fx{N_s = \frac{120f}{P}}\ \text{rpm}$$
$f$ = supply frequency (Hz), $P$ = number of poles.
```

## Where $120f/P$ comes from

The algebra above was for **2 poles**: one north and one south pole of field. There the field makes **one full turn per cycle** of the supply. So it makes $f$ turns per second, which is $60f$ turns per minute. At 50 Hz that is 3000 rpm.

Now wind the stator for **4 poles**: N, S, N, S round the gap. During one cycle of current, the pattern only has to move on until each N pole reaches the place where the **next** N pole was. With two pole pairs round the circle, that is only **half a turn**.

![In one cycle a 2-pole field turns once; a 4-pole field moves on by one pole pair, which is half a turn](fig:em6-poles)

In general, with $P$ poles there are $P/2$ pole pairs, and in each cycle the field turns through $1/(P/2) = 2/P$ of a circle. Then:

$$\text{turns per second} = f\times\frac{2}{P} = \frac{2f}{P}, \qquad \text{turns per minute} = 60\times\frac{2f}{P} = \frac{120f}{P}$$

So twice the poles means half the speed. It is like a bicycle in a lower gear: the pedals (supply) turn at the same rate, but the wheel (field) goes round more slowly.

```example Worked example 2: synchronous speeds at 50 Hz
Find the synchronous speed of 2, 4, 6 and 8 pole motors on a $\given{50\ \text{Hz}}$ supply.
:::given $f = 50$ Hz
:::find $\find{N_s}$ for each pole number
:::idea The field moves one pole pair per cycle. More poles, slower field.
:::step $\fx{N_s = 120f/P}$. First work out $120f$.
$120 \times 50 = 6000$
:::step 2 poles
$6000 \div 2 = 3000$ rpm
:::step 4 poles
$6000 \div 4 = 1500$ rpm
:::step 6 poles
$6000 \div 6 = 1000$ rpm
:::step 8 poles
$6000 \div 8 = 750$ rpm
:::answer $\ans{3000,\ 1500,\ 1000,\ 750\ \text{rpm}}$. Learn these by heart; half the numericals start here. At 60 Hz they become 3600, 1800, 1200, 900 rpm.
:::more **One table that opens half the chapter.**

**Wrong turns**
- 60f/P: pole pairs and poles mixed: 1500 for 2 poles.
- "8 poles: 1500/8".

**Reading backwards:** a name plate says 1440 rpm: next higher in the table: 1500: 4 poles, slip 4% ✓. 960: 6 poles. 720: 8 poles. 2880: 2 poles. No calculation needed.

**Further:** 10 poles 600, 12 poles 500, 16 poles 375 rpm.

**Is there a motor for 2000 rpm at 50 Hz?** Not directly: poles are even. Only by a drive (e.g. 4 poles with 67 Hz) or gears.

**Power, torque and size:** the same kW at half speed needs double torque: a larger machine. An 8-pole motor is about three times as heavy as a 2-pole one: therefore fast motors with gears.

**Highest speed at 50 Hz:** 3000 rpm: turbo-generators run just at this.
:::remember **3000, 1500, 1000, 750 rpm at 50 Hz.**
```

```remember
**Reading a nameplate backwards:** an induction motor always runs a little **below** $N_s$ (we will see why in a moment). So a motor marked 1440 rpm on 50 Hz must be a **4-pole** motor ($N_s = 1500$). A motor marked 2880 rpm is **2-pole** ($N_s = 3000$), and one marked 720 rpm is **8-pole** ($N_s = 750$). Pick the synchronous speed just above the running speed.
```

## Reversing the direction

The field turns in the order in which the phases reach their peaks: A, then B, then C. In the algebra this order came from the "$-120°$" in B and the "$-240°$" in C. Swap **any two** supply lines, say B and C, and the order becomes A, C, B. The field (and the motor) now turns the other way.

```watchout
B-C-A and C-A-B are the **same** sequence as A-B-C (just started at a different point). Only swapping two lines reverses the motor. Shifting all three round by one place changes nothing.
```

## Why the rotor turns

Now put the rotor inside the spinning field. The picture shows a "flattened" view: imagine cutting the motor along its length and unrolling it, so the stator is a strip on top and the rotor a strip below. The N pole of the field slides to the right at synchronous speed.

![Why the rotor turns: the moving pole induces a current in the bar, and the force on that current pushes the bar the same way as the field](fig:em6-rotor-force)

Follow the four steps.

1. **Emf.** The field sweeps past the rotor bars. A bar that is cut by moving flux gets an emf induced in it (Faraday's law). Relative to the field, the bar moves to the left, and Fleming's right-hand rule gives an emf out of the page.
2. **Current.** The bars are joined by the end rings (or by the external resistance in a slip-ring rotor), so the circuit is closed and a **current flows**.
3. **Force.** A current-carrying conductor in a magnetic field feels a force (Fleming's left-hand rule). For this current the force is to the **right**: the same direction in which the field is moving. Many bars, each pushed the same way, give a **torque** on the rotor.
4. **Lenz's law check.** The induced current always acts to reduce its cause. The cause here is the **relative motion** between field and rotor. The rotor reduces it the only way it can: by **chasing the field** in the same direction.

### Why it can never catch the field

Suppose the rotor did reach synchronous speed (panel (b)). The field and the bars would move together, like two trains running side by side at the same speed. No flux would cut the bars, so there would be no emf, no current and no torque. With no torque, friction and the load would slow the rotor at once. So the rotor always settles a little **behind** the field, just far enough behind to induce the current it needs for the torque the load asks for.

Think of a boat moved only by a river's current. If the boat ever floated exactly as fast as the water, the water would stop pushing it. The push exists only because the boat is slower than the water. The rotor of an induction motor is that boat.

That small speed difference is called **slip**. Lesson 2 is all about it. One symbol is useful already: if the rotor turns at $N$ rpm, the **slip** is the shortfall as a fraction of $N_s$:

$$s = \frac{N_s - N}{N_s}$$

At standstill $s = 1$; a normal motor at full load runs at $s$ of about 0.02 to 0.05.

```remember
**Stator and rotor fields always turn together.** The rotor currents make their own field. Relative to the rotor it turns at $sN_s$ (the rotor currents have the low frequency $sf$, lesson 2), and the rotor itself turns at $(1-s)N_s$. Add them: $sN_s + (1-s)N_s = N_s$. So, seen from the stator, the **rotor field also turns at $N_s$**, locked to the stator field. That is why the torque is steady and not pulsating.
```

Think of a person walking forward inside a moving train. Their speed relative to the platform is the train's speed plus their walking speed. The rotor is the train ($N = (1-s)N_s$), the rotor field is the walker ($sN_s$), and the platform is the stator.

```example Worked example 3: rotor flux speed for a stationary observer
A $\given{6\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at slip $\given{0.04}$. Find the speed of the rotor flux in mechanical rad/s, as seen by someone standing on the stator.
:::given $P = 6$, $f = 50$ Hz, $s = 0.04$
:::find rotor flux speed in space
:::idea The rotor lags, but its own field runs ahead of it by just that lag. Seen from outside both fields turn together.
:::step $\fx{N_s = 120f/P}$
$6000 \div 6 = 1000$ rpm
:::step Rotor speed $N = N_s(1 - s)$
$1000\times0.96 = 960$ rpm
:::step Rotor flux speed relative to the rotor $= sN_s$
$0.04\times1000 = 40$ rpm
:::step Add the two for the speed in space
$960 + 40 = 1000$ rpm
:::step Convert rpm to rad/s by multiplying by $2\pi/60$
$1000 \times 2\pi \div 60 = 104.7$ rad/s
:::answer $\ans{104.7\ \text{rad/s}}$, which is $N_s$. The trap answer is the rotor's own speed, 960 rpm $= 100.5$ rad/s.
:::more **Walking backward or forward in a train:** what counts for the man on the platform is the sum.

**Wrong turns**
- 100.5 rad/s: rotor's body.
- 4.19 rad/s: only the 40 rpm.
- 314 rad/s: electrical: divide by 3.

**All views in one table**

| who looks at | from the stator | from the rotor |
|---|---|---|
| stator field | 1000 | 40 |
| rotor field | 1000 | 40 |
| rotor | 960 | 0 |

So the two fields stand still to each other: only then they make a steady torque ✓. This is true for **every** machine that gives an average torque.

**Relative speed of rotor field to stator field:** 0: the MCQ's favourite.

**At standstill:** 1000 and 1000. In generator action (1040 rpm): rotor field runs backward on the rotor with 40: again 1000.

**Rotor currents:** 2 Hz in 6 poles: 120 · 2/6 = 40 rpm ✓ second way.
:::remember **N + sN_s = N_s, always.**
```

## Space harmonics: crawling and cogging

So far we assumed the stator mmf is a perfect sine wave round the gap. A real winding sits in a limited number of slots, so its mmf is a **stepped** wave, not a smooth sine. Like any repeating shape, the stepped wave can be split into a main sine wave (the fundamental) plus smaller sine waves with 3, 5, 7, 11, 13, ... times as many peaks round the gap. These are the **space harmonics**. The $n$-th harmonic behaves like a small extra field with $n$ times as many poles.

### How fast, and which way?

**Speed.** A field with $n$ times as many poles turns $n$ times slower (from $N_s = 120f/P$, with $nP$ in place of $P$). So the $n$-th harmonic turns at $N_s/n$.

**Direction.** For the main wave, phase B sits 120° away from phase A. The $n$-th harmonic has $n$ times as many poles, so to it the same shift looks like $n\times120°$. Remove whole turns of 360° and see what is left:

- $n = 7$: $7\times120° = 840° = 720° + 120°$. It looks like +120°: the same order A, B, C. So the 7th harmonic turns **forward**, with the main field.
- $n = 5$: $5\times120° = 600° = 360° + 240°$. It looks like 240°, that is −120°: the order A, C, B. So the 5th harmonic turns **backward**.
- $n = 3$: $3\times120° = 360°$. All three phases' 3rd harmonics sit at the **same** place. There they add three currents 120° apart in time, which always sum to zero. So the triplen harmonics **cancel**.

Every odd number that is not a multiple of 3 is one more or one less than a multiple of 6. One more ($6k + 1$) leaves +120° (forward); one less ($6k - 1$) leaves −120° (backward). ($k$ here is just a counting number 1, 2, 3, ...)

```formula
The $n$-th space harmonic rotates at
$$N_{s,n} = \frac{N_s}{n}$$
- $n = 6k + 1$ (7, 13, 19…): **forward**, the same way as the main field.
- $n = 6k - 1$ (5, 11, 17…): **backward**.
- Triplen harmonics (3, 9, 15…) **cancel** in a balanced 3-phase winding.
```

```example Worked example 4: fifth and seventh harmonic speeds
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ induction motor. Find the speed and direction of the 5th and the 7th space harmonic fields.
:::given $P = 4$, $f = 50$ Hz, $n = 5$ and $7$
:::find $\find{N_{s,5}}$, $\find{N_{s,7}}$ and their directions
:::idea A harmonic field has n times as many poles, so it crawls n times slower. 5th against the turning, 7th with it.
:::step $\fx{N_s = 120f/P}$
$6000 \div 4 = 1500$ rpm
:::step 5th: $\fx{N_{s,n} = N_s/n}$
$1500 \div 5 = 300$ rpm
:::step Direction: $5 = 6(1) - 1$
backward
:::step 7th: $\fx{N_{s,n} = N_s/n}$
$1500 \div 7 = 214.3$ rpm
:::step Direction: $7 = 6(1) + 1$
forward
:::answer $\ans{5\text{th}: 300\ \text{rpm backward};\ 7\text{th}: 214.3\ \text{rpm forward}}$
:::more **Smaller wheels in the clock:** the finer the pattern, the slower it creeps.

**Wrong turns**
- 5 × 1500 = 7500: time harmonic and space harmonic mixed: a **time** 5th (250 Hz in the supply) turns at 7500 rpm backward.
- Both forward.
- 3rd asked: triplen: the three phases cancel: no field.

**Crawling:** below 214 rpm the 7th pulls like a little motor of its own: a loaded motor can hang at about 214 rpm (slip 0.857) and never reach full speed. The 5th brakes, then crosses at −300.

**Slip with respect to the harmonics at 1440 rpm:** 5th: (−300 − 1440)/(−300) = 5.8; 7th: (214 − 1440)/214 = −5.7: works as generator = brake.

**Cures:** 5/6 pitch, distribution, skewed rotor bars, good slot numbers.

**Memory line:** 5, 11, 17 against; 7, 13, 19 with; 3, 9, 15 none.
:::remember **N_s/n; 6k − 1 back, 6k + 1 forward.**
```

### Crawling

Each harmonic field acts on the rotor like a tiny extra motor with its own synchronous speed, and adds its own small torque curve. The forward **7th harmonic** is the troublemaker. Below $N_s/7$ it helps the rotor along. Just above $N_s/7$ the rotor is running **faster** than the 7th harmonic field, so that small field now **brakes** the rotor (like an induction generator, lesson 2). The total torque curve gets a **dip** just above $N_s/7$.

![The 7th harmonic puts a dip in the torque-speed curve near Ns/7, and a loaded motor can get stuck there](fig:em6-crawling)

If the load torque is higher than the bottom of the dip, the motor speeds up only until it reaches the dip and then stays there: a stable but useless low speed. This is **crawling**.

### Cogging

Cogging is a different problem. If the stator and the rotor have the **same number of slots** (or one is a whole multiple of the other), then at standstill every stator tooth can sit exactly opposite a rotor tooth. In that position the flux path has the least reluctance, so the rotor is pulled into it and **locks** there, like two magnets snapping together. The motor then refuses to start, even at full voltage.

```definition
- **Crawling:** the motor settles at a **very low speed, about $N_s/7$**, and will not speed up. The forward 7th harmonic makes its own small torque curve, which puts a **dip** in the main torque–speed curve near $N_s/7$. The load torque gets trapped there. **Cause: space harmonics** (mainly the 7th).
- **Cogging (magnetic locking):** the motor **refuses to start at all**, even at full voltage. The stator and rotor teeth line up and lock magnetically. **Cause: the number of stator slots equal to (or a multiple of) the number of rotor slots.**
- **Cure for both:** **skew the rotor slots** (twist them by about one slot pitch) and choose suitable stator and rotor slot numbers. Skewing also makes the motor **quieter**, because it reduces slot harmonics.
```

Why does skewing help? A skewed bar does not lie under one stator tooth along its whole length: one end is under a tooth while the other end is under a slot. So no position is strongly "preferred" and the locking pull averages out. For the same reason, the harmonic emfs induced along a skewed bar partly cancel from one end to the other, so the harmonic torques shrink.

```watchout
Do not mix the two up. **Crawling = runs, but too slowly** (harmonics). **Cogging = does not start** (slot numbers). Both are cured by **skewing**.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $N_s = 120f/P$. At 50 Hz: 3000, 1500, 1000, 750 rpm for 2, 4, 6, 8 poles.
- Resultant field of a 3-phase winding = $1.5 B_m$, constant, rotating at $N_s$.
- Reverse the motor: swap **any two** lines.
- The rotor can never reach $N_s$: no relative motion means no emf, no current, no torque.
- Rotor field, seen from the stator, turns at $N_s$ (not at rotor speed).
- Air gap kept small → less magnetising current → **better power factor**.
- $n$-th harmonic speed $= N_s/n$; 7th forward, 5th backward, triplens cancel.
- Crawling: 7th harmonic, runs at about $N_s/7$. Cogging: equal slot numbers, will not start. Cure: **skewing**.
- Cage rotor: simple and robust. Slip-ring rotor: external resistance for **high starting torque and low starting current**.
```

**Typical GATE-style question:** *"A 3-phase induction motor runs stably at about one-seventh of its synchronous speed. This is due to…"* The answer is **crawling, caused by the 7th space harmonic.**
