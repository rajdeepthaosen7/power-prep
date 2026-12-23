When the voltage on a long line sags or swells, someone has to supply or soak up reactive power fast. An SVC is a bank of capacitors and reactors whose share is set by thyristors many times a second, so the bus voltage stays steady without anyone switching anything by hand.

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

## How the exam asks it

```remember
- SVC = TCR (thyristor-controlled reactor) + TSC (thyristor-switched capacitor), connected in **shunt**.
- TCR: firing angle from 90° (full inductor) to 180° (no current).
- STATCOM: a voltage-source converter; gives more reactive current at low voltage than an SVC.
- TCSC is a **series** device; UPFC controls both series and shunt.
```

**Typical GATE-style question:** In a thyristor-controlled reactor, the reactor current is maximum when the firing angle is (A) 0° (B) 90° (C) 180° (D) 120°. Answer: (B)
