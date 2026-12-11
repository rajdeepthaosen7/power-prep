A drive is everything that makes a motor do what the machine wants: start, run at the right speed, slow down, reverse. The whole subject rests on one balance: the motor's torque minus the load's torque is what speeds the shaft up. If that is positive the drive accelerates, if negative it slows down, and the point where they are equal is where it settles, if that point is stable.

## What is an electric drive?

```definition
**Electric drive:** a system that controls the motion of a machine using an electric motor, a power converter, a controller and sensors.
```

## Fundamental torque equation

```formula
$$T_m - T_L = J\frac{d\omega}{dt}$$
$T_m$ = motor torque, $T_L$ = load torque (including friction), $J$ = total moment of inertia (kg-m²).
- $T_m > T_L$ → accelerates; $T_m < T_L$ → decelerates; $T_m = T_L$ → steady speed.
Referring a load through gears of ratio $n$ ($\omega_L = \omega_m/n$): $J_{eq} = J_m + \dfrac{J_L}{n^2}$, $T_{L,eq} = \dfrac{T_L}{n\eta}$.
```

```example Inertia from acceleration
:::given
Motor starting torque 15 N m, load torque 7 N m, initial acceleration 2 rad/s².
:::find
Moment of inertia.
:::step $J = (T_m - T_L)/\alpha = (15 - 7)/2$
$4$ kg-m²
:::answer
**J = 4 kg-m².**
```

## Steady-state stability of an operating point

```remember
An equilibrium point (where $T_m = T_L$) is **stable** if, for a small increase in speed, the load torque becomes larger than the motor torque:
$$\frac{dT_L}{d\omega} > \frac{dT_m}{d\omega}$$
For an induction motor driving a constant-torque load, the operating point on the **low-slip (falling) part** of the torque–speed curve is stable; the one on the rising part (between start and breakdown torque) is unstable.
```

## Load types

| Load | Torque vs speed |
|---|---|
| Hoists, cranes (constant torque) | $T$ constant |
| Fans, pumps, blowers | $T \propto \omega^2$ (power $\propto\omega^3$) |
| Winders, machine tools (constant power) | $T \propto 1/\omega$ |
| Friction (viscous) | $T \propto \omega$ |

![The four quadrants of operation on the speed-torque plane](fig:pe7-quad)

## Four quadrants

```remember
| Quadrant | Speed | Torque | Mode |
|---|---|---|---|
| I | + | + | forward **motoring** |
| II | + | − | forward **braking** |
| III | − | − | reverse motoring |
| IV | − | + | reverse braking (e.g. hoist lowering a load) |
```

## How the exam asks it

```remember
- $T - T_L = J\,\dfrac{d\omega}{dt}$.
- Steady state is **stable** if $\dfrac{dT_L}{d\omega} > \dfrac{dT}{d\omega}$.
- Quadrant I forward motoring, II forward braking, III reverse motoring, IV reverse braking.
- Fan and pump load torque grows as speed squared.
```

**Typical GATE-style question:** An operating point of a drive is stable when (A) dT/dω > dT_L/dω (B) dT_L/dω > dT/dω (C) T = 0 (D) J is very small. Answer: (B)
