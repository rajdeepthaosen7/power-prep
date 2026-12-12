## Kinds of instruments

```definition
- **Absolute instruments** give the value from their own constants (dimensions, angle), with no calibration: the tangent galvanometer, Rayleigh current balance. Slow; used only in standards labs.
- **Secondary instruments** must be calibrated against a standard first; then they show the value directly. Almost all meters are secondary.
- Secondary instruments are of three kinds:
  - **Indicating**: show the value at that moment with a pointer on a scale (ammeter, voltmeter, wattmeter).
  - **Recording**: draw the value on paper over time (recorders).
  - **Integrating**: add up the quantity over time (energy meter in kWh, ampere-hour meter).
```

## The three torques of an indicating instrument

A pointer meter needs three torques acting on its moving part.

```definition
1. **Deflecting torque** $T_d$: produced by the quantity being measured (current, voltage). It moves the pointer away from zero. It comes from the magnetic, heating, electrostatic or induction effect of the current.
2. **Controlling torque** $T_c$: opposes the deflection and **grows with the deflection**, so the pointer stops at a definite position where $T_c = T_d$. It also brings the pointer back to zero when the current is removed.
3. **Damping torque**: acts **only while the pointer is moving** (it is proportional to the speed), so it stops the pointer swinging about the final position. It is zero when the pointer is at rest, so it does not change the final reading.
```

### Controlling torque: spring control and gravity control

```formula
- **Spring control**: two phosphor-bronze spiral **hair springs** (one at each end of the spindle, wound in opposite directions). $T_c = k\theta$, proportional to the deflection $\theta$.
- **Gravity control**: a small weight on the spindle. When the pointer turns by $\theta$, the weight's arm becomes $l\sin\theta$, so $T_c = mgl\sin\theta$, proportional to $\sin\theta$.
```

```remember
- With spring control and $T_d \propto I$, the scale is **uniform** (linear): $\theta \propto I$.
- With gravity control and $T_d \propto I$, $\sin\theta \propto I$: the scale is **cramped** at the top.
- Gravity control works only with the instrument **vertical**; spring control works in any position, so it is used in almost all portable meters.
- In a moving-coil meter the two spiral springs also **lead the current into and out of the coil**. So if a control spring breaks, the coil circuit opens: **the reading falls to zero** (no current, no deflecting torque).
```

```watchout
Students often say "a broken spring means no controlling torque, so the pointer flies to full scale". That is true only where the spring does not carry the current. In a PMMC meter the springs **are** the current leads, so a **snapped** spring means **zero** reading. A different fault, a pointer that goes to the end of the scale and stays there for a small current, means the meter has lost (most of) its controlling torque while current still flows: a **faulty control spring** (weak or damaged, but still connected).
```

### Damping torque

The pointer and coil have mass, so without damping they would overshoot and swing about the final position for a long time.

![Pointer position after switching on: under-damped (overshoots and swings), critically damped (fastest without overshoot) and over-damped (slow, creeps up)](fig:me1-damping)

```remember
- Best: slightly **under-damped** (a little less than critical), so the pointer reaches the reading quickly with only a small overshoot.
- **Air-friction damping**: a light vane moving in a closed air chamber. Used in **moving-iron** and **dynamometer** (electrodynamic) instruments, whose fields are weak (an eddy-current damper's magnet would disturb them).
- **Eddy-current damping**: a metal (aluminium) part moves in a magnetic field; induced eddy currents oppose the motion. Most efficient. Used in the **PMMC** meter (the coil's aluminium former moving in the permanent magnet's field) and in the **energy meter** (brake magnet).
- **Fluid-friction damping**: a vane in oil; used in some large instruments and vertical-mounted relays.
- "Pneumatic damping" is another name for air-friction damping.
```

## Torque, weight and friction

The deflecting torque at full scale should be large compared with the weight of the moving system, so that friction (which is set by the weight) causes little error. The **torque-to-weight ratio** is a figure of merit: the higher, the better.

## How the exam asks it

- Indicating meters need deflecting, controlling and damping torques.
- Spring control: $T_c = k\theta$ (uniform scale with $T_d \propto I$). Gravity control: $T_c \propto \sin\theta$.
- PMMC: springs carry the current; a broken spring gives zero reading.
- Damping only while moving; eddy current in PMMC, air friction in MI and dynamometer.
- Absolute vs secondary; indicating, recording, integrating.

**Typical GATE-style question:** Eddy current damping is used in (A) moving-iron meters (B) PMMC meters (C) electrostatic meters (D) hot-wire meters. Answer: (B)
