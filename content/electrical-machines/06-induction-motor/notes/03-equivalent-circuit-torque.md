## A transformer whose secondary spins

Look at an induction motor at standstill. The stator is a primary winding. The rotor is a secondary winding, **short-circuited**. Flux links both through the iron. That is a transformer with a shorted secondary, and that is exactly why a motor started direct on line draws 5 to 7 times its full-load current.

Now let the rotor spin. The only new thing is slip. The rotor emf becomes $sE_2$ and the rotor reactance becomes $sX_2$, so the rotor current is

$$I_2 = \frac{sE_2}{\sqrt{R_2^2 + (sX_2)^2}} = \frac{E_2}{\sqrt{(R_2/s)^2 + X_2^2}}$$

Divide top and bottom by $s$ and something magical happens: the rotor looks like a **stationary** circuit with emf $E_2$, reactance $X_2$, and a resistance $R_2/s$ that changes with speed. So we can draw the whole motor as a transformer circuit.

## The equivalent circuit (per phase, referred to the stator)

![Per-phase equivalent circuit of the induction motor](fig:em6-equiv-circuit)

```formula
Series stator impedance $R_1 + jX_1$, a shunt magnetising branch ($R_c \parallel jX_m$), then the rotor: $jX_2'$ and $R_2'/s$.

Split the rotor resistance into two parts:
$$\frac{R_2'}{s} = R_2' + R_2'\,\frac{1 - s}{s}$$
- $R_2'$ = the real rotor resistance → **rotor copper loss**.
- $R_2'\dfrac{1-s}{s}$ = a fake resistance that stands for the **mechanical load**.

$$P_g = 3I_2'^2\frac{R_2'}{s}, \qquad P_{cu2} = 3I_2'^2R_2', \qquad P_m = 3I_2'^2R_2'\frac{1-s}{s}$$
```

Check the ratio: $P_g : P_{cu2} : P_m = \frac1s : 1 : \frac{1-s}{s} = 1 : s : (1 - s)$, the same as the power-flow result. Good.

```remember
- At **no load** $s \to 0$, so $R_2'(1-s)/s \to \infty$: the rotor branch is open, and only the magnetising current flows.
- At **standstill** $s = 1$, so $R_2'(1-s)/s = 0$: the load resistance is a short circuit, like a transformer on short circuit.
- **Magnetising reactance $X_m$** depends on saturation, so it changes when the voltage (flux) changes. Resistances and leakage reactances do not.
- **Leakage flux** links only the stator **or** only the rotor, not both. It shows up as $X_1$ and $X_2$.
- Because of the air gap, the magnetising current is **30 to 50 %** of full-load current (a transformer needs only 2 to 5 %). So the **no-load power factor is very low, about 0.1 to 0.2**. A **larger air gap** means more magnetising current and a **poorer** power factor.
- **Slip** depends on rotor speed, synchronous speed and load torque. It does **not** depend on the core-loss branch.
```

## Finding the circuit values: two tests

Just as for a transformer, two tests give the circuit values.

```definition
- **No-load test** (rated voltage, shaft free): the input covers core loss, friction and windage, and a small stator copper loss. It gives the **magnetising branch** ($R_c$, $X_m$). Plot input power against voltage and extend the curve to **zero voltage**: what is left there is the **friction and windage loss**, because core loss vanishes when $V = 0$.
- **Blocked-rotor test** (rotor locked, reduced voltage, rated current): like the transformer short-circuit test. It gives $R_1 + R_2'$ and $X_1 + X_2'$.
```

## The torque equation

Put the rotor current into $T = P_g/\omega_s$. With the magnetising branch moved to the terminals (the approximate circuit) and $V$ the phase voltage:

```formula
$$T = \frac{3}{\omega_s}\cdot\frac{V^2\,(R_2'/s)}{(R_1 + R_2'/s)^2 + (X_1 + X_2')^2}$$
Neglecting the stator impedance, the simpler form with rotor values is
$$\fx{T = \frac{3}{\omega_s}\cdot\frac{sE_2^2R_2}{R_2^2 + (sX_2)^2}}$$
```

```remember
**$T \propto V^2$** at any given slip. If the supply voltage falls by 10 %, the torque at the same slip falls to $0.9^2 = 0.81$, a 19 % drop. This is why a sagging bus voltage can stall big motors.
```

## The torque–slip curve

![Torque against speed for an induction motor](fig:em6-torque-slip)

Look at the simple torque equation in two extremes:

- **Small slip** (normal running), $sX_2 \ll R_2$: $T \approx \dfrac{3}{\omega_s}\cdot\dfrac{sE_2^2}{R_2}$. Torque is almost **proportional to slip**. This is the straight, steep part near $N_s$. Load goes up, the motor slows a little, slip rises, torque rises to match. **Stable.**
- **Large slip** (near standstill), $sX_2 \gg R_2$: $T \approx \dfrac{3}{\omega_s}\cdot\dfrac{E_2^2R_2}{sX_2^2}$. Torque is about **proportional to $1/s$**. Here a slower motor gives *less* torque, so most loads would pull it down further. **Unstable.**

In between, the curve peaks at the **maximum (breakdown, pull-out) torque**.

## Maximum torque

```formula
Maximum torque comes at the slip where the rotor resistance equals the rotor reactance at that slip:
$$R_2 = s_mX_2 \quad\Rightarrow\quad \fx{s_m = \frac{R_2}{X_2}}$$
$$T_{max} = \frac{3}{\omega_s}\cdot\frac{E_2^2}{2X_2}$$
- $T_{max}$ **does not depend on $R_2$**. Only the slip at which it occurs does.
- $T_{max} \propto V^2$ and $T_{max} \propto 1/X_2$.
```

![Adding rotor resistance moves the peak towards standstill but does not change its height](fig:em6-r2-family)

This picture is the reason slip-ring motors exist. Add resistance to the rotor and the peak slides towards standstill without getting any lower. Make $R_2 + R_{ext} = X_2$ and the motor starts with its **maximum torque**.

```formula
Two ratios worth memorising ($s_m = R_2/X_2$):
$$\frac{T}{T_{max}} = \frac{2ss_m}{s^2 + s_m^2}, \qquad \frac{T_{start}}{T_{max}} = \frac{2s_m}{1 + s_m^2}$$
```

```example Worked example 1: starting torque from breakdown torque
A rotor has $\given{R_2 = 0.1\ \Omega}$ and $\given{X_2 = 0.5\ \Omega}$ per phase at standstill. Find the slip at maximum torque and the ratio $T_{start}/T_{max}$.
:::given $R_2 = 0.1\ \Omega$, $X_2 = 0.5\ \Omega$
:::find $s_m$ and $T_{st}/T_{max}$
:::step $\fx{s_m = R_2/X_2}$
$0.1 \div 0.5 = 0.2$
:::step $\fx{T_{st}/T_{max} = 2s_m/(1 + s_m^2)}$. Top: $2 \times 0.2$
$0.4$
:::step Bottom: $1 + 0.2^2$
$1.04$
:::step Divide
$0.4 \div 1.04 = 0.385$
:::answer $\ans{s_m = 0.2;\ T_{st} = 38.5\ \%\ \text{of}\ T_{max}}$. For maximum torque at start, make the rotor resistance equal $X_2 = 0.5\ \Omega$: add $0.4\ \Omega$ externally (slip-ring motor only).
```

```example Worked example 2: full-load torque as a fraction of maximum torque
The same motor ($\given{s_m = 0.2}$) runs at full load with slip $\given{0.05}$. What fraction of the maximum torque is the full-load torque?
:::given $s_m = 0.2$, $s = 0.05$
:::find $T_{fl}/T_{max}$
:::step $\fx{T/T_{max} = 2ss_m/(s^2 + s_m^2)}$. Top: $2 \times 0.05 \times 0.2$
$0.02$
:::step Bottom: $0.05^2 + 0.2^2$
$0.0025 + 0.04 = 0.0425$
:::step Divide
$0.02 \div 0.0425 = 0.47$
:::answer $\ans{T_{fl} = 0.47\,T_{max}}$, so the motor can take a sudden overload of about twice full-load torque before it stalls.
```

```example Worked example 3: effect of a voltage dip
A motor gives a maximum torque of $\given{250\ \text{N·m}}$ at rated voltage. The supply voltage falls by $\given{20\ \%}$. Find the new maximum torque and say what happens to the slip at maximum torque.
:::given $T_{max} = 250$ N·m, $V \to 0.8V$
:::find new $T_{max}$
:::step $\fx{T_{max} \propto V^2}$
$0.8^2 = 0.64$
:::step New maximum torque
$0.64 \times 250 = 160$ N·m
:::step $s_m = R_2/X_2$ has no $V$ in it
unchanged
:::answer $\ans{160\ \text{N·m}}$; the slip at maximum torque stays the same.
```

## Starting current

At start ($s = 1$), using the approximate circuit:

```formula
$$I_{start} = \frac{V}{\sqrt{(R_1 + R_2')^2 + (X_1 + X_2')^2}}$$
About **5 to 7 times** full-load current for a cage motor at full voltage, at a poor power factor.
```

## Double-cage and deep-bar rotors

A cage motor has a dilemma. It wants **high rotor resistance at start** (more starting torque, less starting current) but **low resistance when running** (small slip, little rotor loss, good efficiency). A cage rotor has no slip rings, so we cannot add and remove resistance. The double cage solves this with physics alone.

![A double-cage rotor slot and its torque curves](fig:em6-double-cage)

```definition
**Double-cage rotor:** two cages in the same slots.
- **Outer cage:** thin bars of high-resistivity material near the surface → **high R, low X**.
- **Inner cage:** thick copper bars deep in the iron, under a narrow slit → **low R, high X** (lots of leakage flux).

**At starting** ($f_r = 50$ Hz), the inner cage's reactance is large, so the current is pushed into the **outer** cage. High resistance → **high starting torque**.
**At running** ($f_r$ = 1 to 2 Hz), reactance hardly matters, so the current flows in the **inner** low-resistance cage → **good efficiency, small slip**.
```

A **deep-bar** rotor does the same job with one tall, narrow bar. At 50 Hz, **skin effect** crowds the current to the top of the bar (high resistance); at 1 to 2 Hz it spreads over the whole bar (low resistance).

## How the exam asks it

```remember
**One-liners that keep coming:**
- Load resistance in the equivalent circuit: $R_2'(1 - s)/s$.
- $s_m = R_2/X_2$; $T_{max} \propto V^2/X_2$, **independent of $R_2$**.
- $T \propto V^2$ at a given slip. Low slip: $T \propto s$ (stable). High slip: $T \propto 1/s$.
- Maximum torque at start when $R_2 = X_2$.
- $T_{st}/T_{max} = 2s_m/(1 + s_m^2)$; $T/T_{max} = 2ss_m/(s^2 + s_m^2)$.
- No-load pf very low (0.1 to 0.2) because of the air gap.
- No-load test → magnetising branch; extend P against V to zero → friction and windage.
- Blocked-rotor test → $R_1 + R_2'$ and $X_1 + X_2'$.
- Double cage: **outer = high R, low X (starting)**; **inner = low R, high X (running)**.
```

**Typical GATE-style question:** *"If the rotor resistance of a slip-ring induction motor is doubled, the maximum torque…"* The answer is that it **stays the same**, and only the slip at maximum torque doubles.
