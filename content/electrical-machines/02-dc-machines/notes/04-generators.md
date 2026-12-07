## How the field is fed: types of excitation

The field winding needs a DC current to make the flux. Where that current comes from gives the type of machine.

```formula
| Type | Field connection | Field winding |
|---|---|---|
| **Separately excited** | field fed from a separate DC source | many turns, thin wire |
| **Self-excited, shunt** | field across the armature (in parallel) | many turns of thin wire, high resistance; small current (2–5 % of rated) |
| **Self-excited, series** | field in series with the armature | few turns of thick wire, very low resistance; carries full load current |
| **Self-excited, compound** | both a shunt and a series field | **cumulative**: series field helps the shunt field; **differential**: it opposes |
```

(Permanent-magnet machines have magnets instead of a field winding; they behave like separately excited machines with fixed flux.)

## Voltage equations of a generator

In a generator the armature emf $E$ drives current out, so the terminal voltage $V$ is $E$ minus the internal drops:

```formula
$$V = E - I_aR_a - V_{brush}\qquad(\text{generator})$$
Shunt generator: $I_a = I_L + I_{sh}$, with $I_{sh} = V/R_{sh}$.
Series generator: $I_a = I_L = I_{se}$, and $V = E - I_a(R_a + R_{se})$.
```

```example Shunt generator
:::given
Shunt generator: load 50 A at 230 V; $R_{sh} = 115\ \Omega$; $R_a = 0.1\ \Omega$; brush drop neglected.
:::find
Generated emf.
:::step Field current
$I_{sh} = 230/115 = 2$ A
:::step Armature current
$I_a = 50 + 2 = 52$ A
:::step Armature drop
$52\times0.1 = 5.2$ V
:::step Emf
$E = 230 + 5.2 = 235.2$ V
:::answer
$E = 235.2$ V.
```

### A machine connected to fixed mains

When a DC machine is connected to mains of fixed voltage $V$:
- if its emf $E$ is **greater** than $V$, it pushes current **into** the mains: it is a **generator**, $E = V + I_aR_a$;
- if $E$ is **less** than $V$, the mains push current into it: it is a **motor**, $E = V - I_aR_a$.

```example Emf needed to feed the mains
:::given
Mains 220 V; $R_a = 0.2\ \Omega$; the machine must feed 100 A into the mains.
:::find
Required emf.
:::step Armature drop
$100\times0.2 = 20$ V
:::step Generator: add the drop
$E = 220 + 20 = 240$ V
:::answer
240 V. (As a motor taking 100 A, it would be 200 V.)
```

## How a self-excited generator builds up voltage

A shunt generator feeds its own field. But at start there is no voltage, so no field current. How does it ever start?

1. The poles keep a little **residual magnetism** from earlier use.
2. When the armature turns, this residual flux induces a small emf (a few volts).
3. This small emf drives a small current through the shunt field.
4. If that current's flux **adds to** the residual flux, the flux grows, the emf grows, the field current grows, … The voltage builds up.
5. It stops where the **field-resistance line** ($V = I_fR_f$) meets the **magnetisation (OCC) curve** ($E$ vs $I_f$), because the iron saturates.

```definition
**Critical field resistance:** the slope of the straight (initial) part of the OCC. If the field circuit resistance is **more** than this, the field-resistance line lies above the OCC and the voltage cannot build up.
**Critical speed:** for a given field resistance, the speed below which the generator fails to build up.
```

### Why a shunt generator fails to build up

```remember
1. **No residual magnetism** (e.g. a new machine or one demagnetised). Cure: "flash" the field from a battery for a moment.
2. **Field connections reversed**: the field current's flux **opposes** the residual flux and wipes it out. Cure: swap the field leads.
3. **Field resistance above critical** (e.g. an open field rheostat set too high).
4. **Speed below critical speed**, or rotation in the wrong direction (same effect as reversed field leads).
5. In a series generator: load circuit open (no current can flow in the field).
```

## Polarity of a generator

The direction of the emf depends on two things: the **direction of the flux** and the **direction of rotation** (right-hand rule).

```remember
- Reverse **either** the field (flux) **or** the rotation → polarity reverses.
- Reverse **both** → polarity stays the same.
- In a self-excited generator, simply running backwards does not give reversed polarity: the field current then opposes the residual flux and the voltage fails to build up.
```

## Load characteristics (how $V$ changes with load)

```formula
| Generator | Terminal voltage as load rises | Why |
|---|---|---|
| Separately excited | falls slightly | $I_aR_a$ drop + armature reaction |
| Shunt | falls more than separately excited | same drops, **plus** the field current falls as $V$ falls |
| Series | **rises** with load (until saturation) | field current = load current; used as a booster |
| Cumulative compound | can be level (flat-compound), rising (over-compound) or falling (under-compound) | series field makes up the drops |
| Differential compound | falls steeply | series field opposes; used for arc welding (current-limited) |
```

## Quick revision

```remember
- Generator: $V = E - I_aR_a$; motor: $V = E + I_aR_a$.
- On fixed mains: $E > V$ → generator; $E < V$ → motor.
- Build-up needs residual flux, correct field connection, field resistance below critical, speed above critical.
- Polarity: reverse flux or rotation (one of them).
- Series generator voltage rises with load; differential compound falls steeply (welding).
```

```watchout
- Shunt generator: $I_a = I_L + I_{sh}$, not $I_L$ alone.
- Critical resistance is a **maximum** allowed field resistance; critical speed is a **minimum** speed.
```
