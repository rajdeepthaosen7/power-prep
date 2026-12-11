## The motor in every home

Your ceiling fan, the refrigerator compressor, the washing machine, the water pump on the roof: they all run on a single-phase supply, so they cannot use the rotating field of a 3-phase winding. With one winding and one current, there is no rotation at all. So how do they start? The whole topic is the answer to that one question.

## Why one winding cannot start the motor

One winding fed with single-phase AC makes a **pulsating** field. It stays fixed in space and only grows, shrinks and reverses. It does not rotate.

```definition
**Double revolving field theory:** a pulsating field of maximum $\phi_m$ is the sum of **two** fields of $\phi_m/2$ each, rotating in **opposite** directions at synchronous speed: a **forward** field and a **backward** field.
```

You can check this with two arrows of equal length turning opposite ways. Their sum always lies along one fixed line, and its length goes up and down: exactly a pulsating field.

Each of the two fields acts on the rotor like the field of a normal 3-phase motor, and makes its own torque curve. The forward one pulls the rotor forward; the backward one pulls it backward.

![Forward, backward and net torque of a single-phase motor](fig:em6-double-field)

- At **standstill** the two torques are **equal and opposite**, so the **net starting torque is zero**. The motor just hums.
- Give the rotor a push either way, and the field in that direction wins. The motor speeds up and keeps running that way.

```formula
For rotor slip $s$ with respect to the forward field:
$$s_f = s, \qquad \fx{s_b = \frac{N_s + N}{N_s} = 2 - s}$$
Rotor currents due to the forward field have frequency $sf$; due to the backward field, $(2 - s)f$.
```

```example Worked example 1: rotor frequency from the backward field
A $\given{10\text{-pole}}$, $\given{50\ \text{Hz}}$ single-phase induction motor runs at $\given{540\ \text{rpm}}$. Find the frequency of the rotor currents due to the backward field.
:::given $P = 10$, $f = 50$ Hz, $N = 540$ rpm
:::find $f_b$
:::step $\fx{N_s = 120f/P}$
$6000 \div 10 = 600$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$60 \div 600 = 0.1$
:::step Backward slip $\fx{s_b = 2 - s}$
$1.9$
:::step $\fx{f_b = (2 - s)f}$
$1.9 \times 50 = 95$ Hz
:::answer $\ans{95\ \text{Hz}}$ (and $0.1 \times 50 = 5$ Hz from the forward field)
```

```remember
Compared with a 3-phase motor of the same frame size, a single-phase induction motor has:
- **zero** inherent starting torque;
- **lower** efficiency and power factor, because the backward field causes extra rotor losses;
- **larger size** for the same output;
- a torque that **pulsates at twice supply frequency** (100 Hz), so it is noisier.
```

## The fix: turn it into a two-phase motor for starting

Two windings **90° apart in space**, carrying currents **displaced in time**, make a rotating field (a two-phase version of the 3-phase trick). So a single-phase motor gets a second winding, the **auxiliary (starting) winding**, and something that shifts its current in time relative to the main winding.

```formula
$$T_{start} \propto I_mI_a\sin\alpha$$
$\alpha$ = time-phase angle between the main and auxiliary winding currents. The closer $\alpha$ is to 90°, the better.
```

![Capacitor-start motor: circuit and phasors](fig:em6-cap-start)

![The capacitor makes the auxiliary current lead](fig:em6-cap-phasor)

The main winding is inductive, so its current lags the voltage by a large angle. A capacitor in series with the auxiliary winding makes its current **lead** the voltage. The angle between them comes close to **90°**, so the starting torque is high. Once the motor reaches about **75 % of speed**, a **centrifugal switch** cuts out the auxiliary winding and capacitor.

## The family of single-phase motors

```remember
| Type | How the phase shift is made | $\alpha$ | Starting torque | Typical use |
|---|---|---|---|---|
| **Split-phase (resistance start)** | auxiliary winding of thin wire: high R, low X | 25 to 30° | moderate | fans, blowers, washing machines |
| **Capacitor-start** | capacitor in series with the auxiliary winding | about 80 to 90° | **high** | compressors, pumps, refrigerators |
| **Capacitor-start capacitor-run** | a large start capacitor plus a small run capacitor | about 90° | high | **best running pf and efficiency**, quiet |
| **Permanent split capacitor** | one small capacitor always in circuit | less | low | **ceiling fans**, blowers |
| **Shaded-pole** | a copper ring (shading coil) on part of each pole delays the flux there | small | **very low** | **cheapest**, lowest efficiency; table fans, toys |
```

```watchout
- If the **centrifugal switch fails to open**, the auxiliary winding stays in circuit. It is made for short duty, so it **overheats and burns**.
- A **shaded-pole** motor **cannot be reversed** by changing connections. Its direction is fixed by where the shading ring sits: always from the unshaded part towards the shaded part.
- To reverse a split-phase or capacitor motor, reverse **either** the main **or** the auxiliary winding, not both.
- The capacitor in a capacitor-start motor is an **electrolytic** type rated for short duty; the run capacitor is an oil-filled (paper) type rated for continuous duty.
```

## Other single-phase motors

- **Universal motor:** a series DC motor with a laminated field that also runs on AC. Very high speed and high starting torque: mixers, drills, vacuum cleaners.
- **Repulsion motor:** the rotor has a commutator with shorted brushes; high starting torque.
- **Hysteresis motor:** runs at synchronous speed, very smooth and quiet: **electric clocks**, tape drives.
- **Reluctance motor:** runs at synchronous speed with no DC excitation, using a rotor with salient teeth.

## How the exam asks it

```remember
**One-liners that keep coming:**
- One winding gives a **pulsating** field = two half-size fields rotating opposite ways.
- Net starting torque of a single-phase induction motor = **zero**.
- Backward slip $= 2 - s$; backward rotor frequency $= (2 - s)f$.
- $T_{st} \propto I_mI_a\sin\alpha$; capacitor gives $\alpha$ near 90° → high starting torque.
- Centrifugal switch opens at about 75 % speed.
- Best running pf and efficiency: **capacitor-start capacitor-run**. Ceiling fan: **permanent split capacitor**.
- Cheapest, lowest torque, cannot be reversed: **shaded-pole**.
- Universal motor: series motor on AC or DC, high speed.
```

**Typical GATE-style question:** *"A single-phase induction motor is running at slip 0.05. The slip of the rotor with respect to the backward field is…"* The answer is $2 - 0.05 = 1.95$.
