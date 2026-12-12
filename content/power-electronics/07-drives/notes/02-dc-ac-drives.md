Braking a motor means turning it into a generator for a while. Where that generated energy goes (back to the supply, into a resistor, or fighting a reversed supply) is the whole difference between regenerative, dynamic and plugging braking. The rest of the note is how converters change the speed of dc and induction motors.

## Braking of motors

```definition
- **Regenerative braking:** the motor runs as a generator and **returns energy to the supply** (back emf > supply voltage, e.g. a train going downhill). Most efficient.
- **Dynamic (rheostatic) braking:** the armature is disconnected from the supply and connected across a **resistor**; kinetic energy is burnt as heat.
- **Plugging (counter-current braking):** the supply connections are **reversed** while running; the motor produces reverse torque. Fast, but very wasteful; supply must be cut at zero speed or the motor reverses.
```

## Converter-fed DC drives

```formula
Separately excited motor: $V_a = E_b + I_aR_a$, $E_b = K\phi\omega$, $T = K\phi I_a$.
Single-phase full converter: $V_a = \dfrac{2V_m}{\pi}\cos\alpha$; three-phase full converter: $V_a = \dfrac{3V_{ml}}{\pi}\cos\alpha$.
Speed below base: control armature voltage (constant torque). Above base: weaken the field (constant power).
```

```remember
| Converter | Quadrants |
|---|---|
| Semi-converter | I only (no inversion) |
| Full converter | I and IV (voltage reverses, current one way) |
| **Dual converter** (two full converters back-to-back) | **all four** |
| Chopper: class A / B / C (two-quadrant) / E (four-quadrant) | I / II / I+II / all |
```

```example Speed with a full converter
:::given
Separately excited motor: $K\phi = 1.5$ V-s/rad, $R_a = 1$ Ω, load current 10 A; single-phase full converter on 230 V at α = 30°.
:::find
Speed.
:::step $V_a = 0.9\times230\cos30^\circ$
$179.3$ V
:::step $E_b = V_a - I_aR_a = 179.3 - 10$
$169.3$ V
:::step $\omega = E_b/K\phi = 169.3/1.5$
$112.9$ rad/s
:::answer
**112.9 rad/s ≈ 1078 rpm.**
```

```watchout
At light load the armature current of a single-phase (or semi-converter) drive can become **discontinuous** — it drops to zero for part of each cycle. The motor speed then rises sharply (poor regulation).
```

## Induction motor drives (summary)

- **Stator voltage control** (AC voltage controller): fans and pumps.
- **V/f control** (VSI inverter): constant flux, wide speed range — the standard industrial drive.
- **Rotor resistance control** (chopper in the rotor circuit) and **slip-power recovery** (static Kramer/Scherbius) for wound-rotor motors.
- **Vector (field-oriented) control:** controls flux and torque separately like a DC motor; fast response.

## How the exam asks it

```remember
- Regenerative braking returns energy to the supply; dynamic braking burns it in a resistor; plugging reverses the supply and takes the most current.
- DC drive: armature voltage control below base speed (constant torque), field weakening above it (constant power).
- Induction motor: keep V/f constant below base speed so the flux stays constant.
```

**Typical GATE-style question:** To keep the air-gap flux constant when an induction motor's speed is reduced by lowering the supply frequency, one should (A) keep V constant (B) keep V/f constant (C) keep f/V² constant (D) raise V. Answer: (B)
