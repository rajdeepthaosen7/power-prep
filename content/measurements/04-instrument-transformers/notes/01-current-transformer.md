A 132 kV line carrying 800 A would melt any ordinary meter and kill anyone reading it. So we put a small transformer around the line that hands the meter a safe copy of the current: 800 A in the line becomes 5 A in the meter circuit, in the same shape and phase. Read the meter, multiply by the ratio, and you know the line current. That little transformer is the current transformer, and its one golden rule (never open its secondary) comes up again and again in exams.

## Why instrument transformers?

Ordinary meters and relays cannot be connected directly to a 132 kV line carrying 1000 A. **Instrument transformers** scale the current and voltage down to standard, safe values and **isolate** the meters from the high voltage.

```definition
- **Current transformer (CT):** steps a large current down to **5 A or 1 A**. Primary in **series** with the line.
- **Potential (voltage) transformer (PT/VT):** steps a high voltage down to **110 V** (line). Primary in **parallel** (across the line).
```

Advantages: one standard meter range serves all systems; meters and operators are isolated from HV; meters can be placed far away (low-current leads).

## Construction and working of a CT

The primary has very few turns (often a single bar or the line conductor itself passing through a ring core — a **bar-type** CT). The secondary has many turns and feeds a low-impedance **burden** (ammeter coils, relay coils, wattmeter current coils).

```formula
Ideal relation: $$N_1I_1 = N_2I_2 \ \Rightarrow\ \frac{I_1}{I_2} = \frac{N_2}{N_1}$$
**Nominal ratio** $K_n = \dfrac{\text{rated } I_1}{\text{rated } I_2}$ (e.g. 100/5 = 20).
Line current = meter reading × $K_n$.
```

```example Reading a CT-connected ammeter
:::given
100 : 5 A CT with a 5 A ammeter; ammeter reads 2.5 A.
:::find
Line current.
:::step $K_n = 100/5$
$20$
:::step $I_1 = 2.5\times20$
$50$ A
:::answer
**50 A.**
```

![A bar-primary CT: the line is the single primary turn; the secondary feeds the ammeter](fig:me4-ct)

## A CT is different from a power transformer

```remember
- In a power transformer, the **secondary load** decides the primary current.
- In a CT, the **primary current is fixed by the line load**, whatever is connected to the secondary. So the primary mmf is (almost) not affected by the secondary terminal conditions.
- The secondary mmf normally **opposes and cancels** almost all of the primary mmf, so the core flux is small.
```

## Never open the secondary of a CT

```watchout
If the secondary is opened while primary current flows, there is no secondary mmf to cancel the primary mmf. The whole primary ampere-turns now magnetise the core:
- the flux rises enormously and the core **saturates** → large core loss and overheating;
- a **dangerously high voltage** is induced in the many-turn secondary → shock hazard and insulation failure;
- the core may be left with residual magnetism, spoiling its accuracy.
So the secondary must always be **short-circuited** (shorting link) before removing a meter.
```

## Burden

```definition
**Burden:** the load on the secondary, given in **VA** at rated secondary current (or as an impedance in ohms).
$$\text{VA} = I_2^2Z_{burden}$$
```

```example CT output during a fault
:::given
5 A CT; total impedance of secondary winding, leads and burden $= 0.01$ Ω; fault current = 20 × rated.
:::find
VA output during the fault.
:::step Secondary current $= 20\times5$
$100$ A
:::step $VA = I^2Z = 100^2\times0.01$
$100$ VA
:::answer
**100 VA.**
```

## Errors of a CT

Part of the primary mmf is used to magnetise the core and supply core loss (the exciting current $I_0$). So the actual ratio differs from the turns ratio, and $I_2$ is not exactly 180° from $I_1$.

```formula
- **Ratio error** $= \dfrac{K_n - R}{R}\times100\%$, where $R$ = actual ratio $I_1/I_2$.
- **Phase angle error** $\theta$: angle between the primary current and the **reversed** secondary current.
Approximately (with $\delta$ = secondary power-factor angle, $\alpha$ = angle of $I_0$ components):
$$R \approx n + \frac{I_e\sin(\delta + \alpha)}{I_2}, \qquad \theta \approx \frac{180}{\pi}\cdot\frac{I_e\cos(\delta + \alpha)}{nI_2}$$
```

```remember
To reduce CT errors: high-permeability, low-loss core (to cut exciting current), small burden, short leads, and slight **turns compensation** (one or two turns fewer on the secondary).
```

Measuring CTs must be accurate at normal currents; **protection CTs** must not saturate at many times rated current (they have a high accuracy-limit factor).

## How the exam asks it

```remember
- CT: primary in **series**, secondary rated **5 A or 1 A**, works nearly **short-circuited**.
- **Never open** a CT secondary on load: core saturates, very high voltage appears.
- Line current = reading × nominal ratio; ratio error and phase angle error come from the exciting current.
- Errors go down with a low burden and a good core; **turns compensation** removes a turn or two from the secondary.
```

**Typical GATE-style question:** The secondary of a current transformer is open-circuited while primary current flows. The result is (A) zero secondary voltage (B) very high voltage across the secondary and core saturation (C) no effect (D) the primary current falls to zero. Answer: (B)
