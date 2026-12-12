## The problem at the first instant

Switch a DC motor straight onto its supply. At that first instant the armature has not moved yet. A still armature cuts no flux, so the **back emf is zero**. Nothing opposes the supply except the armature resistance:

$$I_{start} = \frac{V - 0}{R_a} = \frac{V}{R_a}$$

$R_a$ is a fraction of an ohm. So this current is ten or twenty times the rated current.

```example Worked example 1: starting current, and the resistance to tame it
A $\given{220\ \text{V}}$ motor has $R_a = \given{0.5\ \Omega}$ and a rated current of $\given{40\ \text{A}}$. Find the current on direct switching. What resistance must be added in series to limit the starting current to $\given{1.5}$ times rated?
:::given $V = 220$ V, $R_a = 0.5\ \Omega$, $I_{rated} = 40$ A
:::find $I_{start}$ direct; $R_{ext}$
:::step Direct start ($E_b = 0$). $\fx{I = V/R_a}$
$220 \div 0.5 = 440$ A
:::step Allowed starting current.
$1.5 \times 40 = 60$ A
:::step Total resistance needed. $\fx{R_{total} = V/I}$
$220 \div 60 = 3.67\ \Omega$
:::step Subtract what is already there.
$3.67 - 0.5 = 3.17\ \Omega$
:::answer $\ans{440\ \text{A direct; add about } 3.17\ \Omega}$
```

What would 440 A do? It would overheat the armature, cause heavy **sparking** at the commutator (topic 3), give the load a violent **jerk**, and pull down the supply voltage for everyone else on the line.

```definition
**Starter:** a variable resistance put **in series with the armature** at starting. Its job is to **limit the starting current** to a safe value (about 1.5 to 2 times rated). As the motor speeds up and the back emf builds up, the resistance is cut out step by step, until at full speed it is fully out.
```

```remember
During starting, keep the **field at full strength** (field rheostat fully cut out). Two reasons:
1. Full flux gives the most torque per ampere ($T = K\phi I_a$), so the motor gets up to speed quickly with the least current.
2. Weak flux would let the motor race ($N \propto 1/\phi$).
```

## The three-point starter: a guided tour

![Three-point starter connected to a shunt motor](fig:em2-starter)

A three-point starter has three terminals: **L** (line), **F** (field) and **A** (armature). Follow the figure.

1. **The handle and studs.** The handle moves over a row of brass **studs**. Between the studs sit sections of the starting resistance. In the OFF position the handle touches nothing.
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

$$N \propto \frac{V - I_a(R_a + R_{ext})}{\phi}$$

Three things can be changed: the flux $\phi$, the armature voltage $V$, and the armature resistance. That gives three methods.

First, one definition.

```definition
**Base speed:** the speed at rated armature voltage, rated armature current and **full** field. It is the "normal" speed on the nameplate.
```

![Speed control regions of a DC motor](fig:em2-speed-regions)

### 1. Field (flux) control: speeds ABOVE base speed

Put a rheostat in series with the shunt field. More resistance → less field current → **less flux** → **higher speed**.

- It only weakens the field (you cannot raise it above full), so it gives speeds **above** base speed.
- It is **cheap and efficient**: the field current is small (a few amperes), so little power is lost in the rheostat.
- Armature voltage and current stay at their rated values, so the power $VI_a$ stays the same. This is a **constant-power** region: as speed rises, torque falls ($T = P/\omega$).
- Too weak a field gives poor commutation and instability (strong armature reaction), so the top speed is limited, usually to about 2 to 3 times base speed.

```example Worked example 2: field weakening
A shunt motor runs at $\given{1000\ \text{rpm}}$. Its flux is reduced by $\given{20\ \%}$. Neglect the change in armature drop. Find the new speed.
:::given $N_1 = 1000$ rpm, $\phi_2 = 0.8\,\phi_1$
:::find $N_2$
:::step Speed ∝ $1/\phi$ (same $E_b$). $\fx{N_2 = N_1 \times \phi_1/\phi_2}$
$1000 \div 0.8 = 1250$ rpm
:::answer $\ans{N_2 = 1250\ \text{rpm}}$. Weakening the field **raises** speed.
```

### 2. Armature voltage control: speeds BELOW base speed

Keep the field full, and vary the voltage applied to the armature. Old way: the **Ward-Leonard system** (a motor-generator set supplying a variable voltage). Modern way: a controlled rectifier (thyristor converter) or a chopper.

- Gives **smooth control from zero up to base speed**.
- Flux fixed and current rated → torque $K\phi I_a$ is the same at every speed. This is a **constant-torque** region.
- Efficient, smooth, wide range. Ward-Leonard is used for lifts, rolling mills, paper machines.

### 3. Armature resistance (rheostatic) control: below base speed

Add a resistance in series with the armature. Bigger drop → lower $E_b$ → lower speed.

- **Simple and cheap** to install.
- **Wasteful:** the full armature current flows through the resistor and heats it. At half speed, about half the input is burnt in the resistor.
- Speed changes a lot with load (poor speed regulation).
- Used where low speeds are needed only for short times (cranes, hoists, traction).

```formula
| Method | Speed range | Region | Efficiency |
|---|---|---|---|
| Field control | **above** base | constant **power** | good |
| Armature voltage control | **below** base | constant **torque** | good |
| Armature resistance control | below base | constant torque | **poor** |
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

**1. Regenerative braking.** The load drives the motor **faster** than its no-load speed. Examples: a train going downhill, a crane lowering a heavy load. Now $E_b > V$, so the machine becomes a generator and pushes current **back into the supply** (topic 4). The energy is not wasted: it is **returned to the mains**. It can hold the speed down, but it cannot bring the motor to a stop (it needs $E_b > V$).

**2. Dynamic (rheostatic) braking.** **Disconnect the armature from the supply** and connect it across a **resistance**, keeping the field excited. The spinning armature generates an emf and drives a current through the resistance. The kinetic energy becomes **heat in the resistance**. As the speed falls, the emf and the braking torque fall too.

**3. Plugging (counter-current braking).** **Reverse the armature supply connections** while the motor is running. Now the supply voltage and the back emf **add**: nearly $2V$ acts on the armature. A huge current flows (so extra resistance is put in), giving a very strong braking torque. This is the **fastest** stop. But the supply must be **switched off at zero speed**, or the motor will start running in reverse.

```formula
| Method | How | Energy goes to | Notes |
|---|---|---|---|
| **Regenerative** | load drives the motor above no-load speed, $E_b > V$ | **back to the supply** | most efficient; cannot stop the motor |
| **Dynamic (rheostatic)** | armature cut off from supply and connected across a **resistor** | heat in the resistor | braking torque falls with speed |
| **Plugging** | **armature supply reversed** while running | heat (both kinetic energy and supply energy) | fastest; about $2V$ on armature; cut supply at zero speed |
```

```example Worked example 3: current at the instant of plugging
A $\given{220\ \text{V}}$ motor with $R_a = \given{0.5\ \Omega}$ is running with a back emf of $\given{210\ \text{V}}$. It is plugged. What resistance must be added so that the braking current does not exceed $\given{80\ \text{A}}$?
:::given $V = 220$ V, $E_b = 210$ V, $R_a = 0.5\ \Omega$, $I_{max} = 80$ A
:::find $R_{ext}$
:::step In plugging, supply and back emf add.
$220 + 210 = 430$ V
:::step Total resistance needed. $\fx{R = 430/I}$
$430 \div 80 = 5.375\ \Omega$
:::step Subtract $R_a$.
$5.375 - 0.5 = 4.875\ \Omega$
:::answer $\ans{R_{ext} \approx 4.9\ \Omega}$. Without it, the current would be $430 \div 0.5 = 860$ A.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Starter limits starting current because $E_b = 0$ at start. Field at full strength during starting.
- **2-point**: series motor (no-load release). **3-point**: shunt motor (hold-on coil in series with field). **4-point**: shunt motor with field control (hold-on coil across supply).
- Field control → **above** base speed, **constant power**. Armature voltage control → **below** base speed, **constant torque**. Armature resistance → wasteful.
- Weaken the field → speed rises. Field opens while running → dangerous overspeed.
- Reverse field **or** armature, not both. Swapping supply leads does not reverse.
- Regenerative: energy back to supply. Dynamic: armature disconnected and connected across a resistance. Plugging: reverse armature connections; fastest.
```

```watchout
- More resistance in the **field** → **faster**; in the **armature** → **slower**.
- Plugging reverses the **armature** connections, not the field.
- Regenerative braking cannot bring the motor to rest.
```
