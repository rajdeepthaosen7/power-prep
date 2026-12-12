## Slip: how far the rotor falls behind

The rotor chases the field but never catches it. The gap between them is the single most useful number in induction-motor theory. Almost every formula in this chapter has $s$ in it.

```definition
**Slip** is the speed of the field relative to the rotor, as a fraction of the synchronous speed:
$$\fx{s = \frac{N_s - N}{N_s}}, \qquad N = N_s(1 - s)$$
- At standstill: $N = 0$, so $s = 1$.
- At synchronous speed: $s = 0$ (never reached as a motor).
- Full-load slip of a normal motor: **2 to 5 %**. Large motors have smaller slip.
```

Think of it this way: at 4 % slip on a 4-pole, 50 Hz motor, the field passes the rotor at $0.04 \times 1500 = 60$ rpm. Only those 60 rpm of relative motion induce anything in the rotor. Everything about the rotor follows from that small relative speed.

## Rotor frequency, emf and reactance

At standstill the field cuts the rotor at the full $N_s$, so the rotor sees the full supply frequency, like the secondary of a transformer. As the rotor speeds up, the field cuts it more and more slowly.

```formula
$$\fx{f_r = sf}$$
- At standstill ($s = 1$): $f_r = f$ (50 Hz).
- At normal running: only **1 to 3 Hz**.

Everything in the rotor that depends on frequency scales with $s$:
$$E_{2r} = sE_2, \qquad X_{2r} = sX_2$$
$E_2$, $X_2$ = standstill values. The rotor **resistance** $R_2$ does **not** change.
```

```example Worked example 1: rotor frequency
An $\given{8\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at $\given{727.5\ \text{rpm}}$. Find the frequency of the rotor emf.
:::given $P = 8$, $f = 50$ Hz, $N = 727.5$ rpm
:::find $f_r$
:::step $\fx{N_s = 120f/P}$
$6000 \div 8 = 750$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$(750 - 727.5) \div 750 = 22.5 \div 750 = 0.03$
:::step $\fx{f_r = sf}$
$0.03 \times 50 = 1.5$ Hz
:::answer $\ans{1.5\ \text{Hz}}$
```

```example Worked example 2: speed from stator and rotor frequencies
An $\given{8\text{-pole}}$ motor is fed from a drive at $\given{40\ \text{Hz}}$. The rotor current frequency is $\given{1\ \text{Hz}}$. Find the speed.
:::given $P = 8$, $f = 40$ Hz, $f_r = 1$ Hz
:::find $N$
:::step $\fx{N_s = 120f/P}$, using the drive frequency, not 50 Hz.
$120 \times 40 \div 8 = 600$ rpm
:::step $\fx{s = f_r/f}$
$1 \div 40 = 0.025$
:::step $\fx{N = N_s(1 - s)}$
$600 \times 0.975 = 585$ rpm
:::answer $\ans{585\ \text{rpm}}$
```

```remember
A neat fact behind the rotor reactance: at standstill $X_2$ is large compared with $R_2$, so the rotor current **lags badly** and gives little torque per ampere. When running, $sX_2$ is tiny, so the rotor current is almost **in phase** with its emf. That is why an induction motor draws a huge, poor-power-factor current at start but works well once running.
```

## Motor, generator and brake: what slip tells you

Slip can be any number. Its sign and size tell you what the machine is doing.

![Torque over the full speed range: braking, motoring, generating](fig:em6-modes)

```remember
| Slip | Speed | Mode |
|---|---|---|
| $0 < s < 1$ | $0 < N < N_s$ | **Motor** |
| $s < 0$ | $N > N_s$ | **Generator** (driven above $N_s$) |
| $1 < s < 2$ | $N < 0$ (turning against the field) | **Braking / plugging** |
| $s = 1$ | standstill | starting instant |
```

**Induction generator.** Drive the rotor faster than $N_s$ and the slip becomes negative. The rotor currents reverse, the torque opposes the drive, and power flows **back to the supply**. Small hydro and wind turbines use this, because the machine is cheap and needs no synchronising.

```watchout
An induction generator **cannot make its own magnetising current**. It always takes **reactive power** from the grid, or from **capacitors** in a stand-alone (self-excited) set. It gives real power, but consumes reactive power. A self-excited generator's frequency is set by the capacitors and the load. It is always a little **below** the frequency that matches its speed, and moves closer as the load falls.
```

```example Worked example 3: speed of an induction generator
A $\given{4\text{-pole}}$ machine works as a generator on a $\given{60\ \text{Hz}}$ grid. The rotor current frequency is $\given{5\ \text{Hz}}$. Find the rotor speed.
:::given $P = 4$, $f = 60$ Hz, $f_r = 5$ Hz, generator
:::find $N$
:::step $\fx{N_s = 120f/P}$
$120 \times 60 \div 4 = 1800$ rpm
:::step Generator, so slip is negative: $\fx{s = -f_r/f}$
$-5 \div 60 = -0.0833$
:::step $\fx{N = N_s(1 - s)}$
$1800 \times 1.0833 = 1950$ rpm
:::answer $\ans{1950\ \text{rpm}}$ (above synchronous speed, as a generator must be)
```

## Power flow: where the input power goes

Follow one kilowatt from the supply to the shaft.

![Power flow in an induction motor](fig:em6-power-flow)

1. **Stator.** Some power is lost in the stator copper and in the stator iron. What is left crosses the air gap. This is the **air-gap power** $P_g$.
2. **Rotor.** Some of $P_g$ heats the rotor copper. The rest becomes **gross mechanical power** $P_m$.
3. **Shaft.** Friction and windage take a little more. What is left is the **shaft output**.

Here is the lovely part. The air-gap power is carried by the field turning at $N_s$; the mechanical power is delivered by the rotor turning at $N = (1 - s)N_s$. The same torque acts on both. So:

```formula
$$T = \frac{P_g}{\omega_s} = \frac{P_m}{\omega}$$
which gives $P_m = (1 - s)P_g$, and the difference is the rotor copper loss:
$$\fx{P_g : P_{cu2} : P_m = 1 : s : (1 - s)}$$
```

```remember
- **Rotor copper loss $= s \times$ air-gap power.** A motor running at high slip wastes a lot of power as heat in its rotor.
- If every other loss is ignored, $\eta = 1 - s$ (the "rotor efficiency"). Running at 4 % slip caps efficiency at 96 %.
- Gross mechanical power ÷ air-gap power $= 1 - s$.
- Torque from air-gap power uses $\omega_s$; torque from shaft or mechanical power uses the **rotor speed** $\omega$.
```

```example Worked example 4: efficiency with only rotor loss
A $\given{6\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at $\given{960\ \text{rpm}}$. Stator losses, core loss and rotational losses are neglected. Find the efficiency.
:::given $P = 6$, $f = 50$ Hz, $N = 960$ rpm
:::find $\eta$
:::step $\fx{N_s = 120f/P}$
$6000 \div 6 = 1000$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$40 \div 1000 = 0.04$
:::step Only rotor loss counts, so $\fx{\eta = 1 - s}$
$1 - 0.04 = 0.96$
:::answer $\ans{96\ \%}$
```

```example Worked example 5: full power flow
A $\given{500\ \text{V}}$, $\given{50\ \text{Hz}}$, $\given{6\text{-pole}}$ motor runs at $\given{975\ \text{rpm}}$. Input $\given{40\ \text{kW}}$, stator losses $\given{1\ \text{kW}}$, friction and windage $\given{2.025\ \text{kW}}$. Find the efficiency.
:::given $N_s = 1000$ rpm, $N = 975$ rpm, $P_{in} = 40$ kW
:::find $\eta$
:::step $\fx{s = (N_s - N)/N_s}$
$25 \div 1000 = 0.025$
:::step $\fx{P_g = P_{in} - \text{stator losses}}$
$40 - 1 = 39$ kW
:::step $\fx{P_{cu2} = sP_g}$
$0.025 \times 39 = 0.975$ kW
:::step $\fx{P_m = P_g - P_{cu2}}$
$39 - 0.975 = 38.025$ kW
:::step $\fx{P_{out} = P_m - \text{friction and windage}}$
$38.025 - 2.025 = 36$ kW
:::step $\fx{\eta = P_{out}/P_{in}}$
$36 \div 40 = 0.90$
:::answer $\ans{90\ \%}$
```

```example Worked example 6: shaft power from shaft torque
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ cage motor gives a shaft torque of $\given{200\ \text{N·m}}$. The rotor emf makes $\given{150}$ cycles per minute. Find the shaft output.
:::given $T = 200$ N·m, rotor emf 150 cycles/min
:::find $P_{out}$
:::step Rotor frequency in Hz: cycles per minute ÷ 60
$150 \div 60 = 2.5$ Hz
:::step $\fx{s = f_r/f}$
$2.5 \div 50 = 0.05$
:::step $\fx{N = N_s(1 - s)}$
$1500 \times 0.95 = 1425$ rpm
:::step Rotor speed in rad/s
$1425 \times 2\pi \div 60 = 149.2$ rad/s
:::step $\fx{P = T\omega}$
$200 \times 149.2 = 29\,845$ W
:::answer $\ans{29.85\ \text{kW}}$. With **shaft** torque, use the **rotor** speed, not $N_s$.
```

## Speed regulation

```formula
$$\text{Speed regulation} = \frac{N_{no\,load} - N_{full\,load}}{N_{full\,load}}\times100\ \%$$
```

```example Worked example 7: speed regulation
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ motor has no-load slip $\given{1\ \%}$ and full-load slip $\given{5\ \%}$. Find its speed regulation.
:::given $N_s = 1500$ rpm, $s_{nl} = 0.01$, $s_{fl} = 0.05$
:::find speed regulation
:::step No-load speed
$1500 \times 0.99 = 1485$ rpm
:::step Full-load speed
$1500 \times 0.95 = 1425$ rpm
:::step $\fx{(N_{nl} - N_{fl})/N_{fl} \times 100}$
$60 \div 1425 \times 100 = 4.21\ \%$
:::answer $\ans{4.21\ \%}$. Divide by the **full-load** speed, not the no-load speed.
```

The speed hardly changes from no load to full load, so an induction motor is a **nearly constant-speed** motor, much like a DC shunt motor.

## How the exam asks it

```remember
**One-liners that keep coming:**
- $s = (N_s - N)/N_s$; full-load slip 2 to 5 %.
- $f_r = sf$; rotor emf $sE_2$; rotor reactance $sX_2$; $R_2$ unchanged.
- $P_g : P_{cu2} : P_m = 1 : s : (1 - s)$. Rotor copper loss $= sP_g$.
- Ignore other losses: $\eta = 1 - s$.
- $T = P_g/\omega_s$ (synchronous speed) $= P_m/\omega$ (rotor speed).
- Generator: $s < 0$, driven above $N_s$, **takes reactive power**. Braking: $1 < s < 2$.
- Nearly constant speed, like a DC shunt motor.
```

**Typical GATE-style question:** *"A 6-pole, 50 Hz induction motor runs at 960 rpm. If the air-gap power is 10 kW, the rotor copper loss is…"* Here $s = 0.04$, so the answer is $0.04 \times 10 = 0.4$ kW.
