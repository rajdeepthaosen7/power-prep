## Why a DC motor needs a starter

At the moment of switching on, the armature is at rest, so the back emf is zero:

$$I_{start} = \frac{V - 0}{R_a} = \frac{V}{R_a}$$

$R_a$ is very small (a fraction of an ohm), so this current is many times the rated current.

```example Starting current without a starter
:::given
220 V motor, $R_a = 0.5\ \Omega$, rated current 40 A.
:::find
Starting current, and the series resistance to limit it to 1.5 × rated.
:::step Direct start
$220/0.5 = 440$ A (11 times rated)
:::step Allowed current
$1.5\times40 = 60$ A
:::step Total resistance needed
$220/60 = 3.67\ \Omega$
:::step External resistance
$3.67 - 0.5 = 3.17\ \Omega$
:::answer
Without a starter 440 A would flow; about 3.2 Ω must be added at start.
```

Such a current would burn the armature, cause heavy sparking at the commutator, give a violent jerk to the load, and dip the supply voltage for others.

```definition
A **starter** is a variable resistance put **in series with the armature** at starting. It is cut out step by step as the motor speeds up and the back emf builds up. Its purpose: to **limit the starting current** to a safe value (about 1.5–2 times rated).
```

```remember
During starting the **field must be at full strength** (field rheostat fully cut out). Full flux gives the most torque per ampere ($T = K\phi I_a$), so the motor gets going quickly with the least current; and a weak field would let the motor race.
```

### Kinds of starters

```formula
| Starter | For | Special feature |
|---|---|---|
| **Two-point** | series motors | **no-load release**: trips if the load (and so the current) disappears, protecting against runaway |
| **Three-point** | shunt and compound motors | **hold-on (no-volt) coil in series with the shunt field**; it holds the handle in the RUN position; if supply fails or the field opens, the handle springs back to OFF |
| **Four-point** | shunt motors whose speed is controlled by **weakening the field** | hold-on coil connected **directly across the supply** (through its own resistance), so it does not depend on field current |
```

Why a four-point starter: in a three-point starter, if you weaken the field a lot (to raise speed), the hold-on coil, being in the field circuit, gets too little current and releases the handle. The four-point starter removes this problem. Both have an **overload release** too.

## Speed control

From topic 5:

$$N \propto \frac{V - I_a(R_a + R_{ext})}{\phi}$$

So there are three methods:

### 1. Field (flux) control — for speeds above base speed

Put a rheostat in series with the shunt field. More resistance → less field current → **less flux** → **higher speed**.

- Gives speeds **above** base speed (base speed = speed at rated voltage and full field).
- Cheap and efficient (field current is small, so little loss in the rheostat).
- Since $V$ and $I_a$ stay at rated, power $VI_a$ is constant: a **constant-power** drive. Torque falls as speed rises.
- Too weak a field → poor commutation and instability, so there is an upper limit (about 2–3 × base speed).

### 2. Armature voltage control — for speeds below base speed

Vary the voltage applied to the armature with the field kept full (Ward–Leonard set, or today a controlled rectifier or chopper).

- Gives smooth control from zero up to base speed.
- Flux and rated current fixed → torque $K\phi I_a$ constant: a **constant-torque** drive.
- Efficient, smooth, wide range.

### 3. Armature resistance (rheostatic) control — below base speed

Add resistance in series with the armature.

- Simple, but wasteful: the full armature current flows through the resistor and heats it.
- Speed changes a lot with load (poor regulation).

```formula
| Method | Speed range | Regime | Efficiency |
|---|---|---|---|
| Field control | **above** base | constant **power** | good |
| Armature voltage control | **below** base | constant **torque** | good |
| Armature resistance control | below base | constant torque | poor |
```

```example Field weakening
:::given
Shunt motor at 1000 rpm; flux reduced by 20 %; armature current and drop neglected.
:::find
New speed.
:::step $N \propto 1/\phi$
$N_2 = 1000\times\dfrac{1}{0.8}$
:::step Divide
$1250$ rpm
:::answer
1250 rpm: weakening the field **raises** speed.
```

## Reversing the direction of rotation

The torque direction depends on the direction of the flux **and** of the armature current. So:

```remember
- Reverse the current in **either** the field **or** the armature (not both) → the motor reverses.
- Simply swapping the two supply leads of a shunt or series motor reverses **both** → **no change** in direction.
- For a series motor: reverse the series field connections (or the armature) only.
- In practice the **armature** is reversed, because the field has high inductance (it reverses slowly and gives a high voltage when broken).
```

## What if the field opens while running?

In a shunt motor the flux would drop to the small residual value. Since $N \propto 1/\phi$, the speed would rise dangerously, and the armature current would also rise heavily. This is why starters have a **no-volt / field-failure release**.

## Electric braking

Braking means stopping (or slowing) the motor quickly by making it act as a **generator** that produces a torque opposing the rotation.

```formula
| Method | How it is done | Where the energy goes | Notes |
|---|---|---|---|
| **Regenerative braking** | the load drives the motor **faster** than its no-load speed (e.g. a train going downhill, a crane lowering a load), so $E_b > V$ | **returned to the supply** | most efficient; holds speed down but cannot bring it to zero |
| **Dynamic (rheostatic) braking** | armature **disconnected from the supply** and connected across a **resistance**; field kept excited | heat in the resistance | braking torque falls as speed falls |
| **Plugging (counter-current braking)** | the **armature supply connections are reversed** while running | supply energy **and** kinetic energy both end up as heat | fastest stop; very high current (needs extra resistance); supply must be cut at zero speed, or the motor runs in reverse |
```

```remember
- "Disconnect from source and short the armature through a resistance" = **dynamic** braking.
- "Reverse the supply connections of a running motor" = **plugging**.
- Plugging reverses the **armature** connections (the field is left alone).
- In plugging the applied voltage and the back emf **add**: about $2V$ acts on the armature, so current is huge unless resistance is added.
```

## Quick revision

```remember
- Starter limits starting current ($E_b = 0$ at start). Field kept full during starting.
- 2-point: series; 3-point: shunt (hold-on coil in field circuit); 4-point: shunt with field control (hold-on coil across supply).
- Field control → above base speed, constant power. Armature voltage → below base, constant torque. Armature resistance → wasteful.
- Weakening the field raises speed. Field open while running → dangerous overspeed.
- Reverse field **or** armature, not both.
- Regenerative (energy back to supply), dynamic (energy into resistor), plugging (reverse armature supply).
```

```watchout
- More resistance in the **field** → **faster**; more resistance in the **armature** → **slower**.
- Swapping the main supply leads does not reverse a DC shunt or series motor.
```
