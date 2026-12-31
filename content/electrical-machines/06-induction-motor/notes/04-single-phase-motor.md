## The motor in every home

Your ceiling fan, the refrigerator compressor, the washing machine, the water pump on the roof: they all run on a single-phase supply, so they cannot use the rotating field of a 3-phase winding. With one winding and one current, there is no rotation at all. So how do they start? The whole topic is the answer to that one question.

The plan of this lesson: first see, with a picture and two lines of algebra, why one winding gives a field that only pulses; then why such a field gives **no starting torque** but does give running torque once the rotor turns; then the cure (a second winding with a phase-shifted current), and the family of motors built on that cure.

## Why one winding cannot start the motor

One winding fed with single-phase AC makes a **pulsating** field. It stays fixed in space, along the winding's axis, and only grows, shrinks and reverses, 50 times a second. It does not rotate. A rotor sitting in it is pushed one way along the axis and then the other way, but never round.

### A pulsating field is two rotating fields

There is a beautiful way to look at the pulsating field. Take two arrows of **equal** length, each half the peak of the pulsating field. Turn one anticlockwise and the other clockwise, both at the same speed. At every instant their sideways parts cancel (one points up as much as the other points down), and their parts along the axis add. So their sum always lies along one fixed line, and its length goes up and down: exactly a pulsating field.

![A pulsating field drawn as the sum of two half-size fields turning in opposite directions](fig:em6-two-arrows)

The same thing in algebra, using the identity from lesson 1. Let $F_m$ be the peak mmf of the winding, $\theta$ the position round the gap measured from the winding axis, and $\omega = 2\pi f$:

$$F = F_m\cos\omega t\,\cos\theta = \tfrac12F_m\cos(\theta - \omega t) + \tfrac12F_m\cos(\theta + \omega t)$$

From lesson 1, $\cos(\theta - \omega t)$ is a wave travelling **forward** (its peak is at $\theta = \omega t$, which grows with time). $\cos(\theta + \omega t)$ is a wave travelling **backward** (its peak is at $\theta = -\omega t$). Each has half the height, and each turns at synchronous speed.

```definition
**Double revolving field theory:** a pulsating field of maximum $\phi_m$ is the sum of **two** fields of $\phi_m/2$ each, rotating in **opposite** directions at synchronous speed: a **forward** field and a **backward** field.
```

### Each field makes its own torque

Each of the two fields acts on the rotor like the field of a normal 3-phase motor, and makes its own torque curve (lesson 3). The forward one pulls the rotor forward; the backward one pulls it backward. The motor's torque is the difference.

![Forward, backward and net torque of a single-phase motor](fig:em6-double-field)

- At **standstill** the rotor is in exactly the same position relative to both fields: each sweeps past it at $N_s$. The two torques are **equal and opposite**, so the **net starting torque is zero**. The motor just hums.
- Give the rotor a push either way, and the field in that direction wins. The motor speeds up and keeps running that way.

It is like a cart with two equal horses tied to it, one facing east and one facing west. Standing still, they cancel. But once the cart rolls east a little, the east horse pulls more strongly and the west horse less (we will see why in a moment), so the cart keeps going east.

### The slip seen by each field

Let the rotor turn forward at $N$ rpm, and let $s$ be the slip with respect to the **forward** field, as usual: $s = (N_s - N)/N_s$.

The **backward** field turns at $N_s$ the other way. The rotor moves forward at $N$, so the backward field sweeps past the rotor at $N_s + N$. Its slip is

$$s_b = \frac{N_s + N}{N_s} = 1 + \frac{N}{N_s}$$

and since $N/N_s = 1 - s$:

$$s_b = 1 + (1 - s) = 2 - s$$

So when the forward slip is small (say 0.05), the backward slip is nearly 2 (1.95). The rotor currents caused by each field have the frequency (slip × $f$), from lesson 2.

```formula
For rotor slip $s$ with respect to the forward field:
$$s_f = s, \qquad \fx{s_b = \frac{N_s + N}{N_s} = 2 - s}$$
Rotor currents due to the forward field have frequency $sf$; due to the backward field, $(2 - s)f$.
```

```example Worked example 1: rotor frequencies from the two fields
A $\given{6\text{-pole}}$, $\given{50\ \text{Hz}}$ single-phase induction motor runs at $\given{960\ \text{rpm}}$. Find the slip with respect to each field, and the frequency of the rotor currents due to each.
:::given $P = 6$, $f = 50$ Hz, $N = 960$ rpm
:::find $\find{s}$, $\find{s_b}$, $\find{f_f}$, $\find{f_b}$
:::idea One coil makes a field that beats, not turns. It is two fields, turning opposite ways. The rotor follows one and runs against the other.
:::step $\fx{N_s = 120f/P}$
$6000 \div 6 = 1000$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$40 \div 1000 = 0.04$
:::step Backward slip $\fx{s_b = 2 - s}$
$2 - 0.04 = 1.96$
:::step Forward-field rotor frequency $= sf$
$0.04\times50 = 2$ Hz
:::step Backward-field rotor frequency $= (2 - s)f$
$1.96 \times 50 = 98$ Hz
:::answer $\ans{s = 0.04,\ s_b = 1.96;\ 2\ \text{Hz and}\ 98\ \text{Hz}}$. Sense check: the two frequencies add up to $2f = 100$ Hz, always.
:::more **One man between two escalators, one up, one down.**

**Wrong turns**
- s_b = −0.04 or 1.04.
- 50 Hz for the backward.
- N_b = +1000.

**Slip from the backward field:** (−1000 − 960)/(−1000) = 1.96 ✓.

**Consequences:** the 98 Hz currents: extra heat, a hum with 100 Hz, torque that beats. Therefore a single-phase motor is about 1.5 times larger than the three-phase one of the same power, with efficiency 60 to 70%.

**At standstill:** both slips 1: both pulls equal: no start ✓. A push by hand in **either** direction decides which way it runs: try it with an old fan (with care).

**At synchronous speed:** forward 0, backward still brakes: so it can never reach even no-load near 1000: a bit lower than three-phase.

**Which theory?** "Double revolving field": beating = two halves turning opposite ✓ cos · cos.
:::remember **Forward s, backward 2 − s.**
```

### Why the forward torque wins once the rotor turns

The two fields act through the same rotor, so we can draw the motor's circuit as two half-size "motors" in **series**, one for each field. Each half has the rotor resistance $R_2'/2$ divided by its own slip:

- forward half: resistance $\dfrac{R_2'}{2s}$,
- backward half: resistance $\dfrac{R_2'}{2(2 - s)}$.

(Here $R_2'$ is the rotor resistance referred to the stator, as in lesson 3. The halving is because each field is half of the whole.) The same current $I$ flows through both halves, because they are in series. Each half's air-gap power is $I^2\times$(its resistance), and torque is power divided by $\omega_s$. So

$$T_{net} = \frac{I^2}{\omega_s}\left[\frac{R_2'}{2s} - \frac{R_2'}{2(2 - s)}\right]$$

- At standstill, $s = 1$: both brackets are $R_2'/2$, so $T_{net} = 0$. This is the zero starting torque again.
- Running, $s$ small: $R_2'/(2s)$ is large (at $s = 0.05$ it is $10R_2'$) while $R_2'/(2(2 - s))$ is small (about $0.26R_2'$). The forward torque is about **40 times** the backward torque. The backward field is still there, but most of the voltage (and so most of the flux) now belongs to the forward field.

```example Worked example 2: forward and backward torque
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ single-phase motor has $\given{R_2' = 4\ \Omega}$ and runs at slip $\given{0.05}$ with a rotor-branch current of $\given{3\ \text{A}}$. Find the forward, backward and net torque.
:::given $R_2' = 4\ \Omega$, $s = 0.05$, $I = 3$ A, $N_s = 1500$ rpm
:::find $\find{T_f}$, $\find{T_b}$, $\find{T_{net}}$
:::idea Each field has its own half of the rotor branch. The backward one has little resistance, so little torque.
:::step Forward resistance $R_2'/(2s) = 4 \div 0.1$
$40\ \Omega$
:::step Backward resistance $R_2'/(2(2 - s)) = 4 \div 3.9$
$1.026\ \Omega$
:::step $I^2$
$3^2 = 9$
:::step Forward air-gap power $= 9\times40$
$360$ W
:::step Backward air-gap power $= 9\times1.026$
$9.2$ W
:::step $\omega_s = 1500\times2\pi\div60$
$157.08$ rad/s
:::step $T_f = 360 \div 157.08$
$2.29$ N·m
:::step $T_b = 9.2 \div 157.08$
$0.06$ N·m
:::step $T_{net} = 2.29 - 0.06$
$2.23$ N·m
:::answer $\ans{T_f = 2.29,\ T_b = 0.06,\ T_{net} = 2.23\ \text{N·m}}$. The backward torque is small when running, but its rotor currents (at 98 Hz) still cause extra copper loss.
:::more **A strong rower and a lame one facing backward.**

**Wrong turns**
- R₂/s = 80 Ω without the 2: twice too much.
- s_b = 0.95.
- Torques added.
- ω with the rotor's speed.

**Output:** (P_f − P_b)(1 − s) = 350.8 · 0.95 = 333 W; T · ω = 2.23 · 149.2 = 333 ✓.

**Rotor copper:** sP_f + (2 − s)P_b = 18 + 18 = 36 W: the weak backward field makes as much heat as the forward one! ✓ (equal I and equal R/2.)

**The same current in both?** In the full circuit the magnetising branch splits it a bit: the forward impedance is much larger, so most of the voltage lies there: this is why the backward field is squeezed when running.

**At start:** both 2 Ω: 18 W each: net 0 ✓.

**GATE** gives sometimes only impedances Z_f and Z_b: then P_f = I² · Re Z_f.
:::remember **T_net = (P_f − P_b)/ω_s.**
```

```remember
Compared with a 3-phase motor of the same frame size, a single-phase induction motor has:
- **zero** inherent starting torque;
- **lower** efficiency and power factor, because the backward field causes extra rotor losses;
- **larger size** for the same output;
- a torque that **pulsates at twice supply frequency** (100 Hz), so it is noisier.
```

Why 100 Hz? The forward and backward fields turn in opposite directions, so they meet and pass each other twice in every cycle. Each time they line up, the torque between them swings, so the torque ripples at $2f$.

## The fix: turn it into a two-phase motor for starting

In lesson 1, three windings 120° apart with three currents 120° apart made a rotating field. Two windings can do the same job, if they are **90° apart in space** and their currents are **90° apart in time**.

Check it with algebra. Put the main winding along $\theta = 0$ and the second winding along $\theta = 90°$. Give the main winding current $\cos\omega t$ and the second winding current $\sin\omega t$ (90° behind), with the same peak mmf $F_m$:

$$F = F_m\cos\omega t\cos\theta + F_m\sin\omega t\,\sin\theta$$

The identity $\cos(a - b) = \cos a\cos b + \sin a\sin b$ turns this straight into

$$F = F_m\cos(\theta - \omega t)$$

a field of constant size turning at synchronous speed, with **no** backward part at all. So a single-phase motor gets a second winding, the **auxiliary (starting) winding**, placed 90° from the main winding, and something that shifts its current in time relative to the main winding current.

### When the time shift is less than 90°

In practice the two currents are rarely exactly 90° apart. Call the angle between them $\alpha$ (alpha), the time-phase angle between the main winding current $I_m$ and the auxiliary winding current $I_a$. Split the auxiliary current into two parts:
- $I_a\cos\alpha$, **in step** with $I_m$. Two in-step currents in two windings just make one bigger **pulsating** field, which (as we saw) gives no starting torque.
- $I_a\sin\alpha$, **90° away** from $I_m$. Together with $I_m$, this part makes a **rotating** field, which does give starting torque.

The starting torque depends on how strong that rotating part is, which grows with both $I_m$ and $I_a\sin\alpha$:

```formula
$$T_{start} \propto I_mI_a\sin\alpha$$
$\alpha$ = time-phase angle between the main and auxiliary winding currents. The closer $\alpha$ is to 90°, the better. With $\alpha = 0$ there is no starting torque at all.
```

### Split-phase (resistance start) motor

The cheapest way to get a phase shift: wind the auxiliary winding with **fewer turns of thin wire**. Thin wire means high resistance; fewer turns means low reactance. So the auxiliary current lags the voltage by a smaller angle than the main winding current (which has low resistance and high reactance, so it lags a lot).

![Split-phase motor: the high-resistance auxiliary current lags less than the main current, so they are about 25 to 30 degrees apart](fig:em6-split-phasor)

The angle between them is only about 25 to 30°, so $\sin\alpha$ is about 0.4 to 0.5: a moderate starting torque, fine for fans, blowers and washing machines.

### Capacitor-start motor

A capacitor in series with the auxiliary winding makes the auxiliary current **lead** the voltage. The main current still lags by a large angle. The angle between them comes close to **90°**, so the starting torque is high.

![Capacitor-start motor: circuit and phasors](fig:em6-cap-start)

![The capacitor makes the auxiliary current lead](fig:em6-cap-phasor)

Once the motor reaches about **70 to 80 % of synchronous speed** (75 % is the usual figure), a **centrifugal switch** on the shaft flies open and cuts out the auxiliary winding and capacitor. From then on the motor runs on its main winding alone, as a single-phase motor, which (as we saw) is happy to keep running.

```example Worked example 3: how much the capacitor helps
A split-phase motor has $\alpha = \given{25°}$. A capacitor-start motor of the same size has $\alpha = \given{85°}$. If the winding currents were the same in both, how many times larger would the capacitor motor's starting torque be?
:::given $\alpha_1 = 25°$, $\alpha_2 = 85°$, same $I_m$ and $I_a$
:::find $\find{T_{st2}/T_{st1}}$
:::idea Two currents far apart in time make a real turning push. 90° would be best.
:::step $\fx{T_{st} \propto I_mI_a\sin\alpha}$; with equal currents only $\sin\alpha$ matters
$T_{st2}/T_{st1} = \sin85° \div \sin25°$
:::step $\sin 85°$
$0.996$
:::step $\sin 25°$
$0.423$
:::step Divide
$0.996 \div 0.423 = 2.36$
:::answer $\ans{\text{about } 2.4 \text{ times}}$. (In real motors the capacitor also allows a larger auxiliary current, so the gain is even bigger: capacitor-start motors give 3 to 4.5 times full-load torque at start.)
:::more **Pushing a merry-go-round:** two helpers side by side at the same moment only shake it; one after the other they turn it.

**Wrong turns**
- 85/25 = 3.4.
- cos.
- 60° difference: sin 60 = 0.866.

**Table of types**

| type | α | T_st/T_fl | used in |
|---|---|---|---|
| shaded pole | small | 0.3 to 0.5 | small fans |
| split phase | 25° | 1.5 | grinders, blowers |
| capacitor start | 80 to 90° | 3 to 4.5 | pumps, compressors |
| permanent capacitor | about 90° running | 0.5 to 1 | ceiling fans |

**At exactly 90° and equal ampere-turns:** a true round field: quiet as a three-phase motor.

**The winding's space angle** is 90° electrical anyway; α is the **time** angle.

**Turning it round:** exchange the ends of **one** winding.

**If the centrifugal switch stays closed:** the start winding burns; if it stays open: the motor only hums.
:::remember **T_st ∝ sin α.**
```

```example Worked example 4: choosing the starting capacitor
The main winding current of a $\given{50\ \text{Hz}}$ motor lags the voltage by $\given{60°}$. The auxiliary winding has $\given{R = 10\ \Omega}$ and $\given{X_L = 15\ \Omega}$. Find the series capacitance that makes the two winding currents exactly 90° apart.
:::given $\phi_m = 60°$ lag, $R_a = 10\ \Omega$, $X_L = 15\ \Omega$, $f = 50$ Hz
:::find $\find{C}$
:::idea The main current is 60° late. So the other one must be 30° early, and only a capacitor can do that.
:::step For 90° between them, the auxiliary current must lead the voltage by $90° - 60°$
$30°$ lead
:::step A current leads when the branch is capacitive: $\tan30° = (X_C - X_L)/R_a$. So $X_C - X_L = R_a\tan30°$
$10\times0.577 = 5.77\ \Omega$
:::step $X_C = 15 + 5.77$
$20.77\ \Omega$
:::step $C = 1/(2\pi fX_C)$. Bottom: $2\pi\times50 = 314.16$
$314.16\times20.77 = 6525$
:::step $C = 1 \div 6525$
$153\times10^{-6}$ F
:::answer $\ans{C \approx 153\ \mu\text{F}}$. Starting capacitors are large (often 100 to 400 µF), so a cheap electrolytic type rated for short duty is used.
:::more **One comes an hour late, so the other must come early** to keep the distance.

**Wrong turns**
- Branch in resonance (X_C = 15): 0° to the voltage: only 60° apart: 212 µF.
- X_C = 5.77 alone: 552 µF.
- 90° lead aimed at: impossible with R.
- tan 60°.

**Check:** Z = 10 − j5.77: angle −30°: current +30° ✓; 30 + 60 = 90.

**With 230 V:** I_a = 230/11.55 = 19.9 A; capacitor voltage 19.9 · 20.77 = 413 V: above the supply: rating!

**Greatest torque per ampere of the line** is a different condition (a bit larger C): Nagrath and GATE have both: read what is wanted: "90° apart" or "maximum torque".

**With half of the C** (76 µF): X_C = 41.5: angle 69°: 129° apart: sin = 0.78, and less current: weak: the well-known sign of an old, dried-out capacitor: the fan must be pushed by hand.
:::remember **X_C = X_L + R tan 30°.**
```

## The family of single-phase motors

The capacitor idea has several versions, each a different balance of starting torque, running quality and cost.

- **Capacitor-start capacitor-run.** Two capacitors on the auxiliary winding: a large one for starting (cut out by the centrifugal switch) and a small one that **stays in** all the time. While running, the auxiliary winding with its small capacitor keeps the field closer to a pure rotating field, so the backward field is much weaker. Result: the **best running power factor and efficiency**, and quiet running.
- **Permanent split capacitor (PSC).** Only one small capacitor, always in circuit, and no centrifugal switch. The capacitor is chosen for running, not for starting, so the starting torque is low. Simple and reliable: the usual **ceiling fan** motor.
- **Shaded-pole.** No auxiliary winding at all. Each pole has a slot cut into its face, and a thick **copper ring** (the shading coil) round the smaller part.

![Shaded-pole motor: the shading ring makes the flux in the shaded part lag, so the field sweeps from the unshaded to the shaded part](fig:em6-shaded-pole)

How does the shaded pole work? The pole's AC flux induces a current in the short-circuited copper ring. By Lenz's law that current **opposes** any change of flux through the ring. So the flux in the shaded part rises later and falls later than the flux in the unshaded part. Two fluxes, a little apart in space and a little apart in time, make a weak field that sweeps across the pole face **from the unshaded part to the shaded part**. The space and time shifts are both small, so the starting torque is **very low** and the losses in the ring make the efficiency poor. But the motor is the **cheapest** of all: table fans, small exhaust fans, toys, hair dryers.

```remember
| Type | How the phase shift is made | $\alpha$ | Starting torque | Typical use |
|---|---|---|---|---|
| **Split-phase (resistance start)** | auxiliary winding of thin wire: high R, low X | 25 to 30° | moderate | fans, blowers, washing machines |
| **Capacitor-start** | capacitor in series with the auxiliary winding | about 80 to 90° | **high** | compressors, pumps, refrigerators |
| **Capacitor-start capacitor-run** | a large start capacitor plus a small run capacitor | about 90° | high | **best running pf and efficiency**, quiet |
| **Permanent split capacitor** | one small capacitor always in circuit | less | low | **ceiling fans**, blowers |
| **Shaded-pole** | a copper ring (shading coil) on part of each pole delays the flux there | small | **very low** | **cheapest**, lowest efficiency; table fans, toys |
```

### Reversing a single-phase motor

The field always turns **from the winding whose current leads towards the winding whose current lags**. Reverse the connections of one winding and its current flips by 180°, so "leading" and "lagging" swap and the field turns the other way. Reverse both and nothing changes, because both currents flip. A shaded-pole motor has no second winding to reverse: its direction is fixed by where the ring sits.

```watchout
- If the **centrifugal switch fails to open**, the auxiliary winding stays in circuit. It is made for short duty, so it **overheats and burns**.
- A **shaded-pole** motor **cannot be reversed** by changing connections. Its direction is fixed by where the shading ring sits: always from the unshaded part towards the shaded part.
- To reverse a split-phase or capacitor motor, reverse **either** the main **or** the auxiliary winding, not both.
- The capacitor in a capacitor-start motor is an **electrolytic** type rated for short duty; the run capacitor is an oil-filled (paper) type rated for continuous duty.
```

## Other single-phase motors

- **Universal motor:** a series DC motor with a laminated field that also runs on AC. In a series motor the field current and armature current are the same current, so they reverse together every half-cycle and the torque keeps the same direction. Very high speed and high starting torque: mixers, drills, vacuum cleaners.
- **Repulsion motor:** the rotor has a commutator with shorted brushes; high starting torque.
- **Hysteresis motor:** runs at synchronous speed, very smooth and quiet: **electric clocks**, tape drives.
- **Reluctance motor:** runs at synchronous speed with no DC excitation, using a rotor with salient teeth.

## How the exam asks it

```remember
**One-liners that keep coming:**
- One winding gives a **pulsating** field = two half-size fields rotating opposite ways.
- Net starting torque of a single-phase induction motor = **zero**.
- Backward slip $= 2 - s$; backward rotor frequency $= (2 - s)f$; forward rotor frequency $= sf$.
- Running: forward torque $\propto R_2'/(2s)$ is much larger than backward torque $\propto R_2'/(2(2 - s))$.
- Two windings 90° apart in space with currents 90° apart in time give a pure rotating field.
- $T_{st} \propto I_mI_a\sin\alpha$; capacitor gives $\alpha$ near 90° → high starting torque.
- Centrifugal switch opens at about 75 % speed.
- Best running pf and efficiency: **capacitor-start capacitor-run**. Ceiling fan: **permanent split capacitor**.
- Cheapest, lowest torque, cannot be reversed: **shaded-pole**.
- Universal motor: series motor on AC or DC, high speed.
```

**Typical GATE-style question:** *"A single-phase induction motor is running at slip 0.04. The slip of the rotor with respect to the backward field is…"* The answer is $2 - 0.04 = 1.96$.
