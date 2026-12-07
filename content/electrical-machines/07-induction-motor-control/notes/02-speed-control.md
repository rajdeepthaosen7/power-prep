## Ways to change the speed

From $N = N_s(1 - s) = \dfrac{120f}{P}(1 - s)$, speed can be changed by:
- **changing the supply frequency** $f$ (most important today: VFDs);
- **changing the number of poles** $P$ (pole changing);
- **changing the slip** $s$ (stator voltage, rotor resistance, slip-power recovery).

## 1. Constant V/f control (variable frequency drive)

```definition
The air-gap flux is set by the ratio of voltage to frequency:
$$\phi \propto \frac{V}{f}$$
If $f$ is reduced but $V$ is kept the same, the flux rises and the core **saturates** (high magnetising current, heating). So $V$ is reduced in proportion to $f$ to keep **flux constant**.
```

```remember
- **Below base speed** (V/f constant): flux constant → the motor can give **constant (rated) torque** at rated current. "Constant torque region."
- **Above base speed:** voltage cannot rise above rated, so increasing $f$ makes $V/f$ (and flux) **fall**: "field-weakening" or **constant power region**. Torque available at rated current falls as $1/f$.
- **At very low frequency**, the stator resistance drop $I_1R_1$ is a large part of the small applied voltage, so the actual **flux falls** below rated. Drives add a **voltage boost** at low speed.
```

```example 400 V, 50 Hz motor run on 400 V, 75 Hz
:::given
A 400 V, 50 Hz cage motor is supplied at 400 V, 75 Hz.
:::find
What happens to the torque it can give at rated current?
:::step New $V/f$ compared with rated
$\dfrac{400/75}{400/50} = \dfrac{50}{75} = \dfrac23$
:::step Flux falls to 2/3; torque at the same current $\propto \phi I$
torque falls to about $\dfrac23$
:::answer
**Torque decreases** (speed rises 1.5 times, so power stays roughly the same).
```

## 2. Stator voltage control

Reducing the supply voltage (by an AC voltage controller using back-to-back thyristors) lowers the torque ($T \propto V^2$), so for a given load the slip rises and speed falls.

```watchout
Speed range is small, and the high slip means large **rotor copper loss** ($sP_g$). Good only for fan and pump loads (torque $\propto N^2$).
```

## 3. Rotor resistance control (slip-ring motors)

Adding rotor resistance increases the slip for the same torque → lower speed. Simple, but the extra power $sP_g$ is **wasted as heat** in the resistors, so efficiency is poor at low speed.

## 4. Slip-power recovery

Instead of wasting the slip power in resistors, it is taken from the rotor through slip rings and **fed back**:
- **Static Kramer drive:** rotor power rectified and fed back to the supply through an inverter (speeds below synchronous).
- **Static Scherbius drive:** bidirectional converter; speeds above and below synchronous (used in large pumps, wind generators: the **doubly-fed induction generator**).

## 5. Pole changing

The stator winding is reconnected to give a different number of poles (cage motors only, because a cage rotor adapts to any pole number).

```remember
- **Consequent-pole** method: one winding reconnected, gives speeds in the ratio **2 : 1** (e.g. 1500/750 rpm).
- Two separate windings give other ratios (e.g. 1500/1000).
- Speed changes in **steps**, not smoothly.
```

## 6. Cascade (concatenation)

Two wound-rotor motors on one shaft, the rotor of the first feeding the stator of the second.

```formula
Possible speeds: $\dfrac{120f}{P_1}$, $\dfrac{120f}{P_2}$, $\dfrac{120f}{P_1 + P_2}$ (cumulative), $\dfrac{120f}{P_1 - P_2}$ (differential).
```

## Summary

| Method | Smooth? | Efficiency | Motor |
|---|---|---|---|
| V/f (VFD) | yes | **high** | cage |
| Stator voltage | yes | low | cage (fans) |
| Rotor resistance | yes | low | slip-ring |
| Slip-power recovery | yes | high | slip-ring |
| Pole changing | steps | high | cage |
