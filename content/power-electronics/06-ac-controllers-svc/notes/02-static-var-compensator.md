## Static VAR compensator (SVC)

```definition
**SVC:** a shunt-connected device made of thyristor-switched or thyristor-controlled reactors and capacitors that supplies or absorbs reactive power quickly, to hold the bus voltage and improve power factor and stability.
```

## Building blocks

```remember
- **TCR (thyristor-controlled reactor):** a reactor with anti-parallel thyristors. Firing angle α from 90° (full conduction) to 180° (off) varies the current smoothly → **continuously variable inductive** VARs. Produces harmonics (3rd, 5th, 7th…); delta connection traps triplens; filters needed.
- **TSC (thyristor-switched capacitor):** capacitors switched in steps by thyristors, switched at the instant when the capacitor voltage equals the supply voltage (no transient). Gives **capacitive** VARs in steps, no harmonics.
- **FC–TCR:** fixed capacitor + TCR: smooth control from capacitive to inductive, but the reactor must cancel the capacitor at light output → higher losses.
- **TSC–TCR:** the **most versatile**: TSC gives coarse capacitive steps, TCR fine-tunes; low losses.
```

```formula
TCR effective susceptance (α from 90° to 180°, measured from voltage zero):
$$B_{TCR}(\alpha) = \frac{2(\pi - \alpha) + \sin2\alpha}{\pi\omega L}$$
At α = 90° full $1/\omega L$; at α = 180° zero.
```

## Other FACTS devices (brief)

| Device | Connection | Does |
|---|---|---|
| **STATCOM** | shunt, voltage-source converter | reactive power like a synchronous condenser; full current even at low voltage |
| **TCSC** | series | controllable series capacitance → power flow control, damping |
| **UPFC** | series + shunt | controls voltage, impedance and angle together |

```watchout
An SVC's capacitive output falls with $V^2$ (it is still made of passive elements); a STATCOM's falls only with $V$, so it supports voltage better during faults.
```
