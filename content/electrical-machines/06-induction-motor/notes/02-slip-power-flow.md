## Slip

```definition
**Slip** is the speed of the field relative to the rotor, as a fraction of synchronous speed:
$$s = \frac{N_s - N}{N_s}, \qquad N = N_s(1 - s)$$
Full-load slip of a normal motor: 2–5 %.
```

## Rotor frequency

The field cuts the rotor at $sN_s$, so the rotor emf and current have frequency

```formula
$$f_r = sf$$
At standstill ($s = 1$): $f_r = f$. Near synchronous speed: only 1–3 Hz.
Also: rotor emf $E_{2r} = sE_2$, rotor reactance $X_{2r} = sX_2$ ($E_2$, $X_2$ = standstill values).
```

```example Rotor frequency
:::given
8-pole, 50 Hz motor running at 727.5 rpm.
:::find
Rotor emf frequency.
:::step $N_s = 120\times50/8$
$750$ rpm
:::step $s = (750 - 727.5)/750$
$0.03$
:::step $f_r = sf = 0.03\times50$
$1.5$ Hz
:::answer
**1.5 Hz.**
```

```example Speed from stator and rotor frequencies
:::given
8-pole motor on a 40 Hz supply (from a drive); rotor current frequency 1 Hz.
:::find
Speed.
:::step $N_s = 120\times40/8$
$600$ rpm
:::step $s = f_r/f = 1/40$
$0.025$
:::step $N = 600(1 - 0.025)$
$585$ rpm
:::answer
**585 rpm.**
```

## Modes of operation by slip

```remember
| Slip | Speed | Mode |
|---|---|---|
| $0 < s < 1$ | $0 < N < N_s$ | **Motor** |
| $s < 0$ | $N > N_s$ | **Generator** (driven above $N_s$) |
| $1 < s < 2$ | $N < 0$ (against the field) | **Braking / plugging** |
| $s = 1$ | standstill | starting instant |
```

An **induction generator** must be driven above $N_s$ and needs reactive power from the grid (or from capacitors, in a **self-excited** induction generator). The frequency of a self-excited generator is set by the capacitors and load: it is always a little **below** the frequency matching its speed, and moves closer as the load falls.

```example Speed of an induction generator
:::given
4-pole machine as a generator on a 60 Hz grid; rotor current frequency 5 Hz.
:::find
Rotor speed.
:::step $N_s = 120\times60/4$
$1800$ rpm
:::step Generator: $s = -f_r/f = -5/60$
$-0.0833$
:::step $N = N_s(1 - s) = 1800\times1.0833$
$1950$ rpm
:::answer
**1950 rpm.**
```

## Power flow

```formula
Starting with input power $P_{in}$:
$$P_{in} \xrightarrow{-\text{stator Cu \& core loss}} P_g\ (\text{air-gap power})$$
$$P_g \xrightarrow{-\text{rotor Cu loss}} P_m\ (\text{gross mechanical power})$$
$$P_m \xrightarrow{-\text{friction \& windage}} P_{out}\ (\text{shaft})$$
The key ratio:
$$P_g : P_{cu2} : P_m = 1 : s : (1 - s)$$
Torque: $T = \dfrac{P_g}{\omega_s} = \dfrac{P_m}{\omega}$
```

```remember
- **Rotor copper loss $= s\times$ air-gap power.** So high slip means poor efficiency.
- If all other losses are ignored, $\eta = 1 - s$ (the "rotor efficiency").
- Gross output ÷ air-gap power $= 1 - s$.
```

```example Efficiency with only rotor loss
:::given
6-pole, 50 Hz motor at 960 rpm; stator loss, core loss and rotational loss neglected.
:::find
Efficiency.
:::step $N_s = 1000$ rpm; $s = 40/1000$
$0.04$
:::step $\eta = 1 - s$
$0.96$
:::answer
**96 %.**
```

```example Full power flow
:::given
500 V, 50 Hz, 6-pole motor at 975 rpm; input 40 kW; stator losses 1 kW; friction and windage 2.025 kW.
:::find
Efficiency.
:::step $s = (1000 - 975)/1000$
$0.025$
:::step $P_g = 40 - 1$
$39$ kW
:::step Rotor Cu loss $= sP_g = 0.025\times39$
$0.975$ kW
:::step $P_m = 39 - 0.975$
$38.025$ kW
:::step $P_{out} = 38.025 - 2.025$
$36$ kW
:::step $\eta = 36/40$
$0.90$
:::answer
**90 %.**
```

```example Shaft power from shaft torque
:::given
4-pole, 50 Hz cage motor; shaft torque 200 N m; rotor emf makes 150 cycles per minute.
:::find
Shaft output.
:::step $f_r = 150/60$
$2.5$ Hz
:::step $s = 2.5/50$
$0.05$
:::step $N = 1500\times0.95$
$1425$ rpm
:::step $\omega = 1425\times2\pi/60$
$149.2$ rad/s
:::step $P = T\omega = 200\times149.2$
$29\,845$ W
:::answer
**29.85 kW.** (Use rotor speed, not synchronous speed, with shaft torque.)
```

## Speed regulation

```formula
$$\text{Speed regulation} = \frac{N_{no\,load} - N_{full\,load}}{N_{full\,load}}\times100\%$$
```

```example Speed regulation
:::given
4-pole, 50 Hz motor: no-load slip 1 %, full-load slip 5 %.
:::find
Speed regulation.
:::step $N_{nl} = 1500\times0.99$
$1485$ rpm
:::step $N_{fl} = 1500\times0.95$
$1425$ rpm
:::step $(1485 - 1425)/1425\times100$
$4.21\%$
:::answer
**4.21 %.**
```
