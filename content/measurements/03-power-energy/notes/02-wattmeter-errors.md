## Two ways to connect a wattmeter

The current coil must be in series with the load and the pressure coil across it. But the PC can be joined on either side of the CC, and each way adds the power loss of one coil to the reading.

```formula
| Connection | The meter also reads | Use when |
|---|---|---|
| PC on the **supply side** of the CC (PC across CC + load) | the loss in the **current coil**, $I^2R_{CC}$ | load current is **small** (high-impedance load) |
| PC on the **load side** of the CC (PC across load only) | the loss in the **pressure coil**, $V^2/R_{PC}$ | load current is **large** (low-impedance load) |
```

Why: in the supply-side connection, the PC voltage includes the small drop across the CC, so the meter reads load power + CC loss. In the load-side connection, the CC current includes the PC current, so the meter reads load power + PC loss. Choose the connection whose extra loss is smaller.

```remember
- High load impedance (small current) → $I^2R_{CC}$ is tiny → PC on the **supply side**.
- Low load impedance (large current) → $V^2/R_{PC}$ is smaller → PC on the **load side**.
```

```example Size of the connection error
:::given
200 V, 20 A, unity-pf load; CC resistance 0.02 Ω; PC resistance 1000 Ω connected on the supply side.
:::find
Error in the reading.
:::step True power
$200\times20 = 4000$ W
:::step Extra: CC loss $I^2R_{CC} = 20^2\times0.02$
$400\times0.02 = 8$ W
:::step As a fraction
$8/4000 = 0.002$
:::answer
The meter reads **0.2 % more**. (Load side would add $200^2/1000 = 40$ W, i.e. 1 % more; so the supply-side connection is the better one here.)
```

### Compensated wattmeter

To remove the PC-current error of the load-side connection, a **compensating coil** is wound together with the current coil, carrying the **pressure-coil current** in the **opposite** direction. Its field cancels the field of the PC current that flows through the CC, so the meter reads the load power alone.

```remember
The compensating coil of a (low power factor) wattmeter compensates the effect of the **pressure-coil current**, not the impedance of the current coil.
```

## The pressure-coil inductance error

The PC circuit has resistance $R_p$ and a small inductance $L_p$, so its current lags the voltage by a small angle

$$\beta = \tan^{-1}\frac{\omega L_p}{R_p}$$

The meter then reads $VI\cos(\phi - \beta)\cos\beta$ instead of $VI\cos\phi$ (lagging load).

```formula
$$\text{Error fraction} \approx \tan\phi\,\tan\beta$$
```

```remember
- $\tan\phi$ is small at unity pf but **very large at low pf** ($\phi$ near 90°). So the error is serious at **low power factor**.
- The cause: the voltage across and current through the **pressure coil are not in phase**.
- Cure: a small **capacitor across part of the series resistance** makes the PC circuit purely resistive.
```

```example Why low pf is bad
:::given
$\beta = 0.5^\circ$ ($\tan\beta = 0.0087$).
:::find
Error at pf 1 and pf 0.1.
:::step pf 1: $\tan0^\circ = 0$
error $0$
:::step pf 0.1: $\phi = 84.3^\circ$, $\tan\phi = 10$
$10\times0.0087 = 0.087$
:::answer
No error at unity pf, but **8.7 %** at pf 0.1.
```

## Low power factor (LPF) wattmeter

In no-load tests of transformers and motors, the power factor is very low (0.1–0.3). An ordinary wattmeter would deflect only a little (current and voltage at rated value but power small) and with large errors. An **LPF wattmeter** is made for this:
- the PC has **low resistance**, so it takes more current and gives full-scale deflection at low pf;
- it is **compensated** for PC current and for PC inductance;
- it is marked with a **rated pf** (e.g. 0.2): full scale = $V\times I\times\text{rated pf}$.

```formula
$$\text{Multiplying factor} = \frac{V_{range}\times I_{range}\times\text{rated pf}}{\text{full-scale divisions}}$$
```

```example Multiplying factor
:::given
LPF wattmeter, rated pf 0.2; used on 150 V and 10 A; scale has 150 divisions.
:::find
Multiplying factor.
:::step Full-scale power
$150\times10\times0.2 = 300$ W
:::step Watts per division
$300/150 = 2$
:::answer
2: multiply each reading by 2.
```

## Calibration and phantom loading

A wattmeter is calibrated against a **DC potentiometer** (very accurate). Feeding a real load at rated current and voltage would waste a lot of power. **Phantom (fictitious) loading** avoids this:
- the **current coil** is fed from a separate **low-voltage, high-current** source;
- the **pressure coil** is fed from a separate **normal-voltage, low-current** source.

The meter "sees" rated $V$ and rated $I$, but the total power drawn from the sources is small (only the coil losses).

```remember
Phantom loading is used because **the power consumed during calibration is very small**.
```

## Accuracy

```remember
- "±1 % of **true value**" → the band scales with the reading. True 1250 W → ±12.5 W → **1237.5 W to 1262.5 W**.
- "±1 % of **full scale**" → a fixed number of watts at every reading, so the **percentage** error grows at low readings. Always use a meter near full scale.
```

## How the exam asks it

```remember
- PC on supply side → reads + CC loss; for small current (high-Z load).
- PC on load side → reads + PC loss; for large current (low-Z load).
- Compensating coil cancels the PC-current error.
- PC inductance error ≈ $\tan\phi\tan\beta$: large at low pf.
- LPF wattmeter: low-R PC, compensated; MF $= VI\cdot pf_{rated}/\text{divisions}$.
- Phantom loading: separate sources for CC and PC; very little power used.
```

```watchout
- High load impedance → supply side (not load side).
- "% of true value" vs "% of full scale" give different bands.
```

**Typical GATE-style question:** In a wattmeter, the error caused by pressure-coil inductance makes it read (A) low on lagging pf loads (B) high on lagging pf loads (C) correctly at all pf (D) zero at unity pf. Answer: (B)
