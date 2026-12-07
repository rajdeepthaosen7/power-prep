## Equivalent circuit

An induction motor is like a transformer whose secondary (rotor) is short-circuited and rotating. Referred to the stator, per phase:

```formula
Series: $R_1 + jX_1$ (stator) → shunt magnetising branch ($R_c \parallel jX_m$) → $jX_2'$ and $\dfrac{R_2'}{s}$ (rotor, referred).
Split the rotor resistance:
$$\frac{R_2'}{s} = R_2' + R_2'\frac{1 - s}{s}$$
$R_2'$ = rotor copper loss; $R_2'\dfrac{1-s}{s}$ = the **load** (mechanical power).
$$P_g = 3I_2'^2\frac{R_2'}{s}, \qquad P_{cu2} = 3I_2'^2R_2', \qquad P_m = 3I_2'^2R_2'\frac{1-s}{s}$$
```

```remember
- **Magnetising reactance $X_m$** depends on saturation, so it changes when the supply voltage (flux) changes. Resistances and leakage reactances do not.
- **Leakage flux** links only the stator **or** only the rotor winding, not both. It appears as $X_1$ and $X_2$.
- Because of the air gap, an induction motor needs a much larger magnetising current (30–50 % of full-load current) than a transformer, so its **no-load power factor is low** (0.1–0.2). A **larger air gap** → more magnetising current → **poorer** power factor.
- **Slip** depends on rotor speed, synchronous speed and load torque, **not** on the core-loss branch.
```

## Torque equation

Using the approximate circuit (magnetising branch moved to the terminals, voltage $V$ per phase):

```formula
$$T = \frac{3}{\omega_s}\cdot\frac{V^2\,(R_2'/s)}{(R_1 + R_2'/s)^2 + (X_1 + X_2')^2}$$
Neglecting stator impedance (simple form with rotor values):
$$T = \frac{3}{\omega_s}\cdot\frac{sE_2^2R_2}{R_2^2 + (sX_2)^2}$$
```

## Torque–slip curve

```remember
- **Low slip** (normal running, $sX_2 \ll R_2$): $T \propto \dfrac{s}{R_2}$ → torque is almost **proportional to slip**. Straight line, stable region.
- **High slip** ($sX_2 \gg R_2$): $T \propto \dfrac{1}{s}$ → falls as slip rises (unstable region for most loads).
- $T \propto V^2$ at a given slip.
```

## Maximum (breakdown) torque

```formula
Maximum torque occurs at the slip where $R_2 = sX_2$:
$$s_{max\,T} = \frac{R_2}{X_2}$$
$$T_{max} = \frac{3}{\omega_s}\cdot\frac{E_2^2}{2X_2}$$
- $T_{max}$ **does not depend on $R_2$**; only the slip at which it occurs does.
- $T_{max} \propto V^2$ and $\propto 1/X_2$.
```

```formula
Useful ratios ($a = R_2/X_2 = s_m$):
$$\frac{T_{start}}{T_{max}} = \frac{2a}{1 + a^2}, \qquad \frac{T}{T_{max}} = \frac{2ss_m}{s^2 + s_m^2}$$
```

```example Starting torque from breakdown torque
:::given
Rotor $R_2 = 0.1$ Ω, $X_2 = 0.5$ Ω per phase (at standstill).
:::find
$T_{start}/T_{max}$ and the slip at maximum torque.
:::step $s_m = R_2/X_2 = 0.1/0.5$
$0.2$
:::step $T_{st}/T_{max} = 2\times0.2/(1 + 0.04)$
$0.385$
:::answer
**Maximum torque at slip 0.2; starting torque is 38.5 % of maximum.** To get maximum torque at starting, make $R_2 = X_2 = 0.5$ Ω (add 0.4 Ω external resistance in a slip-ring motor).
```

## Starting current and tests

At start ($s = 1$), with the approximate circuit:

```formula
$$I_{start} = \frac{V}{\sqrt{(R_1 + R_2')^2 + (X_1 + X_2')^2}}$$
(4–7 times full-load current for a cage motor at full voltage.)
```

**No-load test** (rated voltage, no load): input = core loss + friction & windage + small stator Cu loss. Plotting input power against voltage and extending the curve to **zero voltage** gives the **friction and windage loss** (core loss vanishes at $V = 0$).

**Blocked-rotor test** (rotor locked, reduced voltage, rated current): gives $R_1 + R_2'$ and $X_1 + X_2'$, like the short-circuit test of a transformer.

## Double-cage and deep-bar rotors

A cage motor needs **high rotor resistance at starting** (for high starting torque) and **low resistance when running** (for small slip and high efficiency).

```definition
**Double-cage rotor:**
- **Outer cage:** thin bars of high-resistivity material → **high R, low X**.
- **Inner cage:** thick copper bars deep in the iron → **low R, high X** (more leakage).
At **starting** ($f_r = 50$ Hz), the inner cage's reactance is large, so most current flows in the **outer** cage → high resistance → high starting torque.
At **running** ($f_r$ = 1–2 Hz), reactance hardly matters, so current flows mostly in the **inner** low-resistance cage → good efficiency.
```

A **deep-bar** rotor gives the same effect through **skin effect** in a single tall bar.
