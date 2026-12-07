## Construction in brief

```definition
**Three-phase induction motor:** an AC motor in which the rotor gets its current by **induction** from the stator field (no electrical connection to the rotor).
- **Stator:** laminated core with a 3-phase distributed winding.
- **Rotor:** either **squirrel cage** (copper or aluminium bars shorted by end rings; simple, rugged) or **wound (slip-ring)** rotor (3-phase winding, usually star-connected, brought out to slip rings so external resistance can be added).
```

The air gap is kept as **small as possible** (0.4–1 mm), because the magnetising current must drive flux through it.

## The rotating magnetic field

When a balanced 3-phase current flows in three windings placed 120° apart in space, the combined field has **constant magnitude** and **rotates** at a fixed speed.

```formula
Resultant field: $$B_{net} = \frac32B_m$$ (constant), rotating at the **synchronous speed**
$$N_s = \frac{120f}{P}\ \text{rpm}$$
$f$ = supply frequency, $P$ = number of poles.
```

```example Synchronous speeds at 50 Hz
:::given
$f = 50$ Hz.
:::find
$N_s$ for 2, 4, 6 and 8 poles.
:::step 2 poles: $120\times50/2$
$3000$ rpm
:::step 4 poles: $6000/4$
$1500$ rpm
:::step 6 poles: $6000/6$
$1000$ rpm
:::step 8 poles: $6000/8$
$750$ rpm
:::answer
**3000, 1500, 1000, 750 rpm.**
```

```remember
- **Reversing:** swap **any two** supply lines → the phase sequence becomes A-C-B → the field (and motor) reverses. B-C-A and C-A-B are the **same** sequence as A-B-C.
- The rotor flux, seen from a **stationary observer**, also turns at $N_s$. Relative to the rotor it turns at $sN_s$ and the rotor itself turns at $(1-s)N_s$; together $N_s$. So stator and rotor fields are always locked together — that is why a steady torque is produced.
```

```example Rotor flux speed for a stationary observer
:::given
4-pole, 50 Hz motor at slip 0.02.
:::find
Speed of the rotor flux in mechanical rad/s as seen from the stator.
:::step $N_s = 120\times50/4$
$1500$ rpm
:::step Rotor flux moves at $N_s$ in space; convert $1500\times2\pi/60$
$157.1$ rad/s
:::answer
**157 rad/s** (the rotor itself turns at $1470$ rpm $= 154$ rad/s).
```

## Why the rotor turns

1. The rotating field cuts the stationary rotor conductors and induces an emf (Faraday).
2. The rotor circuit is closed, so current flows.
3. Current in a magnetic field feels a force → torque.
4. By **Lenz's law**, the rotor tries to catch up with the field to reduce the relative speed.

The rotor can never reach $N_s$: at $N_s$ there would be no relative motion, no induced emf, no current and no torque.

## Space harmonics: crawling and cogging

A real winding does not produce a perfectly sinusoidal mmf. It also has **space harmonics** (5th, 7th, 11th, 13th…).

```formula
The $n$-th space harmonic acts like a field with $n$ times the poles, so it rotates at
$$N_{s,n} = \frac{N_s}{n}$$
- $n = 6k + 1$ (7, 13, …): rotates **forward** (same way as the fundamental).
- $n = 6k - 1$ (5, 11, …): rotates **backward**.
- Triplen harmonics (3, 9, …) cancel in a balanced 3-phase winding.
```

```example Seventh harmonic speed
:::given
8-pole, 50 Hz machine.
:::find
Synchronous speed of the 7th space harmonic.
:::step $N_s = 6000/8$
$750$ rpm
:::step $N_{s,7} = 750/7$
$107.14$ rpm
:::step 7 = 6(1) + 1
forward direction
:::answer
**107.14 rpm forward.**
```

```definition
- **Crawling:** the motor runs steadily at a very low speed (about $N_s/7$) because the **7th harmonic** torque creates a dip in the torque–speed curve where the load torque gets trapped. Cause: **space harmonics**.
- **Cogging (magnetic locking):** the motor **refuses to start** because the stator and rotor teeth lock magnetically. It happens when the number of stator slots equals (or is a multiple of) the number of rotor slots.
- **Cure for both:** **skew** the rotor slots (by about one slot pitch) and choose suitable stator/rotor slot numbers. Skewing reduces **slot harmonics** and makes running quieter.
```
