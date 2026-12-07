## Why a single-phase motor does not self-start

One winding fed with single-phase AC produces a **pulsating** field (fixed in space, changing in size), not a rotating one.

```definition
**Double revolving field theory:** a pulsating field of maximum $\phi_m$ is the sum of **two** fields of $\phi_m/2$ each, rotating in **opposite** directions at synchronous speed (forward and backward).
```

- At standstill both make equal and opposite torques → **net starting torque is zero**.
- If the rotor is given a push in either direction, the field in that direction wins and the motor keeps running that way.

```formula
For rotor slip $s$ with respect to the forward field:
$$s_b = \frac{N_s + N}{N_s} = 2 - s$$
Rotor currents due to the backward field have frequency $(2 - s)f$; due to the forward field, $sf$.
```

```example Rotor frequency from the backward field
:::given
10-pole, 50 Hz, single-phase motor at 540 rpm.
:::find
Rotor current frequency due to the backward field.
:::step $N_s = 120\times50/10$
$600$ rpm
:::step $s = (600 - 540)/600$
$0.1$
:::step $f_b = (2 - s)f = 1.9\times50$
$95$ Hz
:::answer
**95 Hz** (and 5 Hz from the forward field).
```

```remember
Compared with a 3-phase motor of the same size, a single-phase induction motor has:
- **zero** inherent starting torque;
- **lower** efficiency and power factor (the backward field causes extra losses);
- larger size for the same output; pulsating torque (twice supply frequency), so it is noisier.
```

## Starting methods: make it a two-phase motor at start

An **auxiliary (starting) winding**, 90° in space from the main winding, carries a current **displaced in time** from the main current. Together they make a rotating field.

```formula
$$T_{start} \propto I_mI_a\sin\alpha$$
$\alpha$ = time phase angle between main and auxiliary currents.
```

| Type | How the phase difference is made | $\alpha$ | Starting torque | Notes |
|---|---|---|---|---|
| **Split-phase (resistance start)** | auxiliary winding has high R / low X | 25–30° | moderate | cut out by a **centrifugal switch** at ~75 % speed; fans, blowers |
| **Capacitor-start** | capacitor in series with auxiliary | ~80–90° | **high** | auxiliary cut out after start; compressors, pumps |
| **Capacitor-start capacitor-run** | start + run capacitors | ~90° | high | **best running power factor and efficiency**, quiet |
| **Permanent split capacitor (capacitor-run)** | one small capacitor always in | — | low | ceiling fans |
| **Shaded-pole** | copper ring (shading coil) on part of each pole delays the flux | small | **very low** | **cheapest**, lowest efficiency; small fans, toys |

```watchout
- If the **centrifugal switch fails to open**, the starting winding stays in circuit and overheats (and in a capacitor-start motor the torque–speed curve stays that of the start connection).
- A shaded-pole motor **cannot be reversed** by changing connections (its direction is fixed by the shading ring).
- To reverse a split-phase or capacitor motor, reverse **either** the main or the auxiliary winding (not both).
```

## Other single-phase motors

- **Universal motor:** a series DC motor that also runs on AC (laminated field). High speed, high starting torque: mixers, drills, vacuum cleaners.
- **Repulsion motor**, **hysteresis motor** (clocks), **reluctance motor** (synchronous speed without excitation).
