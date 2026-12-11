## What power is in an AC circuit

In a DC circuit, power is simply $P = VI$. In an AC circuit the voltage and current change every instant, so the **instantaneous power** $p = v\,i$ also changes every instant. What we pay for, and what heats a resistor or turns a motor, is its **average** value.

For $v = V_m\sin\omega t$ and $i = I_m\sin(\omega t - \phi)$:

```formula
$$p = vi = \frac{V_mI_m}{2}\left[\cos\phi - \cos(2\omega t - \phi)\right]$$
$$P_{avg} = \frac{V_mI_m}{2}\cos\phi = VI\cos\phi \quad(V, I \text{ rms})$$
```

The second term pulses at **twice** the supply frequency (100 Hz on 50 Hz mains) and averages to zero. So a wattmeter must measure the **average of $v\times i$**, and ignore the 100 Hz pulsation.

## The dynamometer (electrodynamic) wattmeter

```definition
A **dynamometer wattmeter** has two coils:
- **Current coil (CC)** — two **fixed** coils, a few turns of thick wire, connected **in series with the load**. It carries the load current $i$ and makes a magnetic field $\propto i$.
- **Pressure coil (PC)** or voltage coil — a **moving** coil of many turns of fine wire, with a **large non-inductive resistance** in series, connected **across** the load (in parallel). Its current $i_p = v/R_p \propto v$.
```

The moving coil sits in the field of the fixed coils. The force between them gives a torque proportional to (fixed-coil current) × (moving-coil current):

```formula
$$T_{inst} \propto i \times i_p \propto v\,i = p$$
```

The moving system (coil, spindle, pointer) is heavy compared with a 100 Hz pulsation, so it cannot follow it. It settles where the control spring's torque balances the **average** deflecting torque:

```formula
$$\text{Deflection} \propto \frac1T\int_0^T v\,i\,dt = VI\cos\phi \quad\text{(average active power)}$$
```

```remember
- The dynamometer wattmeter reads the **average active (real) power**, not the peak and not reactive power.
- It works on **both AC and DC** (both coils reverse together on AC, like the universal motor).
- **Spring control**; **air-friction damping** (eddy-current damping is avoided because a permanent magnet would disturb the weak working field).
- Air-cored, so the working field is weak; stray fields can cause errors and the meter is shielded.
- The scale is nearly **uniform** (deflection ∝ power).
```

![Dynamometer wattmeter: current coil in series, pressure coil across the load](fig:me3-wattmeter)

## Why the pressure coil is highly resistive

For the reading to be $VI\cos\phi$, the PC current must be **exactly in phase** with $V$. So the PC circuit should be a pure resistance. A large non-inductive resistance (several kΩ) is put in series with the moving coil. Its small inductance cannot be removed fully, so the PC circuit is **highly resistive, but not purely resistive**. That leftover inductance causes an error at low power factor (topic 2).

## What exactly the wattmeter reads

A wattmeter does not "know" which load you mean. It multiplies:

```remember
**the voltage across its pressure coil** × **the current through its current coil** × cos (angle between them).
```

```example Follow the coils
:::given
Two loads $Z_1$ and $Z_2$ are in series. The current coil carries the series current $I$. The pressure coil is connected across $Z_2$ only.
:::find
What does the meter read?
:::step Current in CC
$I$ (same through $Z_1$ and $Z_2$)
:::step Voltage on PC
$V_2$, the voltage across $Z_2$
:::step Reading
$V_2I\cos(\text{angle of } Z_2)$
:::answer
The power consumed by $Z_2$.
```

## Power with harmonics

If voltage and current both contain harmonics, the meter still reads the average of $v\,i$. Products of **different** frequencies average to zero over a cycle; only **same-frequency** pairs give average power.

```formula
$$P = \sum_n V_nI_n\cos\phi_n \quad(\text{rms values, same harmonic order } n \text{ only})$$
With peak values: $P = \frac12\sum E_nI_n\cos\phi_n$.
```

```example Harmonics in v and i
:::given
$v = E_1\sin\omega t + E_3\sin3\omega t$; $i = I_1\sin(\omega t - \phi_1) + I_3\sin(3\omega t - \phi_3) + I_5\sin5\omega t$.
:::find
Average power.
:::step 1st harmonic pair
$\tfrac12E_1I_1\cos\phi_1$
:::step 3rd harmonic pair
$\tfrac12E_3I_3\cos\phi_3$
:::step 5th harmonic current has no 5th harmonic voltage
contributes 0
:::answer
$P = \tfrac12\left[E_1I_1\cos\phi_1 + E_3I_3\cos\phi_3\right]$.
```

## How the exam asks it

```remember
- AC power = average of $vi$ = $VI\cos\phi$; the 100 Hz part averages out.
- CC fixed, series, thick; PC moving, parallel, fine wire + big series resistance.
- Reads **average active power**; works on AC and DC; spring control, air damping.
- PC is highly resistive (not purely resistive).
- Reading = PC voltage × CC current × cos(angle).
- Harmonics: only same-order $V$ and $I$ give power.
```

```watchout
- "Highly inductive" pressure coil is wrong; it is highly **resistive**.
- Don't add a power term for a current harmonic that has no matching voltage harmonic.
```

**Typical GATE-style question:** A dynamometer wattmeter reads V I cos φ where φ is the angle between (A) V and the pressure-coil current (B) the voltage across the pressure coil and the current in the current coil (C) the two coil fluxes in space (D) supply and load voltage. Answer: (B)
