## The dynamometer (electrodynamic) wattmeter

```definition
It has two coils:
- **Current coil (CC)**: fixed, few turns of thick wire, **in series** with the load; carries load current $I$.
- **Pressure (voltage) coil (PC)**: moving, many turns of fine wire with a **large series resistance**, connected **across** the load; carries a current proportional to $V$.
```

The deflecting torque at each instant $\propto v\,i$. The moving system is too heavy to follow the 100 Hz pulsations, so it settles at the **average**:

```formula
$$\text{Reading} \propto \frac1T\int_0^T v\,i\,dt = VI\cos\phi = \text{average active power}$$
```

```remember
- Works on both **AC and DC**; spring control, **air-friction damping**; scale roughly uniform.
- The pressure coil is made **highly resistive** (big series resistance) so its current is nearly in phase with $V$. It cannot be purely resistive: the coil's small inductance remains.
- Only **same-frequency** voltage and current give average power. With $v = E_1\sin\omega t + E_3\sin3\omega t$ and current having 1st, 3rd and 5th: power $= \frac12E_1I_1\cos\phi_1 + \frac12E_3I_3\cos\phi_3$; the 5th harmonic current adds nothing.
- **Down-scale reading** in one wattmeter (e.g. two-wattmeter at low pf): reverse the **current coil** connections and take the reading as negative.
```

## What the meter reads: follow the coils

```remember
- The meter multiplies **the voltage across its PC** by **the current in its CC** (and the cos of the angle between them).
- If the CC carries the current of $Z_1$ and $Z_2$ in series but the PC is across $Z_2$ only, it reads the **power in $Z_2$**.
```

## Errors and the two connections

```formula
| Connection | Meter also reads | Use when |
|---|---|---|
| PC on **supply side** of CC | loss in CC: $I^2R_{CC}$ | load current **small** (high-impedance load) |
| PC on **load side** of CC | loss in PC: $V^2/R_{PC}$ | load current **large** (low-impedance load) |
```

```example Connection error
:::given
200 V, 20 A, unity-pf load; CC 0.02 Ω; PC 1000 Ω connected on the supply side.
:::find
Error of the reading.
:::step True load power
$200\times20 = 4000$ W
:::step Extra power the meter sees (CC loss)
$20^2\times0.02 = 400\times0.02 = 8$ W
:::step Fraction
$8/4000 = 0.002$
:::answer
Reads 0.2 % **more**. (On the load side it would read the PC loss $200^2/1000 = 40$ W, 1 % more.)
```

```remember
- **Compensated wattmeter:** a compensating coil carrying the PC current, wound with the CC but opposing it, cancels the PC-current error (the "voltage-coil circuit" effect).
- **PC inductance error:** PC current lags $V$ by a small angle $\beta$; reading $\propto \cos(\phi-\beta)$. Error $\approx \tan\phi\tan\beta$, **large at low power factor**. Cure: a capacitor across part of the series resistance.
- **LPF (low power factor) wattmeter:** for no-load tests; low-resistance PC, compensated, full scale at a low pf such as 0.2.
```

```example Multiplying factor of an LPF wattmeter
:::given
Rated pf 0.2; set on 150 V and 10 A; scale has 150 divisions.
:::find
Multiplying factor.
:::step Full-scale power
$150\times10\times0.2 = 300$ W
:::step Watts per division
$300/150 = 2$
:::answer
Multiply the reading by 2.
```

## Calibration and accuracy

```remember
- Wattmeters are calibrated against a **DC potentiometer** using **phantom (fictitious) loading**: a low-voltage high-current source feeds the CC and a separate normal-voltage source feeds the PC, so very little real power is used.
- "±1 % of true value" on 1250 W → 1237.5 W to 1262.5 W. "±1 % of full scale" is a fixed number of watts.
```

```watchout
- The PC is highly resistive, **not** highly inductive.
- PC-inductance error grows at **low** pf (not at unity pf).
```
