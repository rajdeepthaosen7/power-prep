## Three knobs for speed

For decades the induction motor was called a "constant-speed motor", and the DC motor ruled wherever speed had to change. Power electronics changed that. Today a variable frequency drive on a boiler feed pump or an ID fan saves a big share of the auxiliary power of a plant, simply by running the motor at the speed the process needs instead of throttling.

Start from the speed equation:

$$N = N_s(1 - s) = \frac{120f}{P}(1 - s)$$

It has three knobs:
- change the **supply frequency** $f$ (variable frequency drives, the most important today);
- change the **number of poles** $P$ (pole changing);
- change the **slip** $s$ (stator voltage, rotor resistance, slip-power recovery).

## 1. Constant V/f control (variable frequency drive)

Changing $f$ changes $N_s$ directly. But there is a catch: the flux.

```definition
The air-gap flux is set by the ratio of voltage to frequency:
$$\phi \propto \frac{V}{f}$$
If $f$ is reduced but $V$ is kept the same, the flux rises, the core **saturates**, the magnetising current shoots up and the motor overheats. So $V$ is reduced **in proportion to** $f$, keeping $V/f$ and therefore the **flux constant**.
```

This is the same rule you met for transformers ($V/f$ sets the flux). With the flux held constant, the torque–speed curve keeps its shape and simply slides along the speed axis.

![With V/f constant, the torque curve shifts with frequency and keeps its peak](fig:em7-vf-family)

Above rated frequency, the drive cannot raise the voltage beyond the motor's rating. So the flux, and the torque available, start to fall.

![The two regions of a VFD-fed motor](fig:em7-vf-regions)

```remember
- **Below base speed** (V/f constant): flux constant, so the motor can give **constant (rated) torque** at rated current. This is the **constant torque region**.
- **Above base speed:** $V$ stays at rated while $f$ rises, so $V/f$ and the flux **fall**. This is **field weakening**, the **constant power region**. Torque available at rated current falls as $1/f$.
- **At very low frequency**, the stator resistance drop $I_1R_1$ is a large part of the small applied voltage, so the real flux falls below rated. Drives add a **voltage boost** at low speed to make up for it.
```

```example Worked example 1: a 50 Hz motor run at 75 Hz
A $\given{400\ \text{V}}$, $\given{50\ \text{Hz}}$ cage motor is supplied at $\given{400\ \text{V}}$, $\given{75\ \text{Hz}}$. What happens to the torque it can give at rated current?
:::given rated 400 V, 50 Hz; supplied 400 V, 75 Hz
:::find change in available torque
:::step New V/f compared with rated
$(400/75) \div (400/50) = 50 \div 75 = 2/3$
:::step Flux falls to 2/3. Torque at the same current $\fx{\propto \phi I}$
torque falls to about $2/3$
:::step Speed rises to 1.5 times. Power $\propto$ torque × speed
$\tfrac23 \times 1.5 = 1$
:::answer $\ans{\text{Torque falls to about 2/3}}$; the speed rises 1.5 times, so the power stays roughly the same. This is the constant power region.
```

```example Worked example 2: keeping the flux constant
A $\given{415\ \text{V}}$, $\given{50\ \text{Hz}}$ motor is to run from a drive at $\given{30\ \text{Hz}}$ with rated flux. What voltage should the drive apply?
:::given rated 415 V at 50 Hz, new $f = 30$ Hz
:::find $V$
:::step Keep $\fx{V/f}$ constant
$V = 415 \times 30 \div 50$
:::step Work it out
$249$ V
:::answer $\ans{249\ \text{V}}$ (in practice a little more, to make up for the stator resistance drop)
```

## 2. Stator voltage control

Lower the supply voltage (with back-to-back thyristors) and the torque at every slip falls as $V^2$. For the same load, the motor has to slip more, so it slows down.

![Lower voltage, lower speed on a fan load](fig:em7-voltage-control)

```watchout
The speed range is small, and running at high slip means large **rotor copper loss** ($sP_g$). It suits **fan and pump loads** only, where the torque falls fast with speed ($T \propto N^2$). On a constant-torque load the rotor would overheat.
```

## 3. Rotor resistance control (slip-ring motors)

Add resistance to the rotor and the same torque needs a higher slip, so the speed falls (look back at the rotor-resistance torque curves). It is simple, but the slip power $sP_g$ is **burnt as heat** in the resistors. At half speed, about half the air-gap power is wasted.

## 4. Slip-power recovery

Instead of burning the slip power in resistors, take it out of the rotor through the slip rings and **send it back**:

- **Static Kramer drive:** the rotor power is rectified and fed back to the supply through an inverter. Speeds **below synchronous** only.
- **Static Scherbius drive:** a two-way converter, so the rotor can take in or give out power. Speeds **above and below** synchronous. The modern form is the **doubly-fed induction generator (DFIG)** used in most large wind turbines.

## 5. Pole changing

Reconnect the stator winding to give a different number of poles. This works only for **cage** motors, because a cage rotor has no fixed pole number: it takes whatever pole number the stator field has.

```remember
- **Consequent-pole** method: one winding, reconnected, gives speeds in the ratio **2 : 1** (for example 1500 and 750 rpm).
- **Two separate windings** give other ratios (for example 1500 and 1000 rpm).
- The speed changes in **steps**, not smoothly. Used in machine tools, lifts and two-speed fans.
```

## 6. Cascade (concatenation)

Two wound-rotor motors on one shaft. The rotor output of the first feeds the stator of the second.

```formula
Possible speeds:
$$\frac{120f}{P_1},\quad \frac{120f}{P_2},\quad \frac{120f}{P_1 + P_2}\ \text{(cumulative)},\quad \frac{120f}{P_1 - P_2}\ \text{(differential)}$$
```

```example Worked example 3: cascade speeds
Two motors with $\given{6}$ and $\given{4}$ poles are connected in cascade on a $\given{50\ \text{Hz}}$ supply. Find the possible synchronous speeds.
:::given $P_1 = 6$, $P_2 = 4$, $f = 50$ Hz
:::find the four speeds
:::step First motor alone: $6000 \div 6$
$1000$ rpm
:::step Second motor alone: $6000 \div 4$
$1500$ rpm
:::step Cumulative: $6000 \div (6 + 4)$
$600$ rpm
:::step Differential: $6000 \div (6 - 4)$
$3000$ rpm
:::answer $\ans{1000,\ 1500,\ 600,\ 3000\ \text{rpm}}$
```

## Summary

```remember
| Method | Smooth? | Efficiency | Motor |
|---|---|---|---|
| V/f (VFD) | yes | **high** | cage |
| Stator voltage | yes | low | cage (fans, pumps) |
| Rotor resistance | yes | low | slip-ring |
| Slip-power recovery | yes | high | slip-ring |
| Pole changing | steps | high | cage |
| Cascade | steps | fair | two slip-ring motors |
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $\phi \propto V/f$. Keep $V/f$ constant below base speed → **constant torque**.
- Above base speed, $V$ fixed → flux falls → **constant power** (field weakening).
- Voltage boost at low frequency, because of the $I_1R_1$ drop.
- Stator voltage control: only for fans and pumps; high rotor loss.
- Rotor resistance: wastes $sP_g$; slip-power recovery feeds it back (Kramer: below $N_s$; Scherbius: both sides).
- Pole changing: cage motors only; consequent pole gives 2 : 1.
- Cascade: $120f/(P_1 + P_2)$ and $120f/(P_1 - P_2)$.
```

**Typical GATE-style question:** *"For constant torque operation of an induction motor below base speed, the supply voltage should be varied…"* The answer is **in proportion to the frequency**, so that $V/f$ stays constant.
