## The whole chapter on one page

### Formulas
<!-- exam: gate -->

Every formula below is derived in its own lesson; this is the list to revise from.

```formula
- Conduction loss: $P = V_0I_{avg} + I_{rms}^2r$; MOSFET: $I_{rms}^2R_{DS(on)}$.
- Reverse recovery: $I_{RR} = t_{rr}\,di/dt$; $Q_{RR} = \tfrac12I_{RR}t_{rr} = \tfrac12t_{rr}^2\,di/dt$.
- dv/dt turn-on: $i = C_j\,dv/dt$.
- Gate pulse width (L load): $t = LI_L/V$; RL load: $i = \frac{V}{R}(1 - e^{-tR/L})$.
- di/dt limit with series L: $V/L$.
- Gate power with $V_g = kI_g$: $P_g = V_g^2/k$.
- Series string: $n_s = V/(V_{device}(1 - \text{DRF}))$.
- Series LC turn-off: conducts for $\pi\sqrt{LC}$; peak $V\sqrt{C/L}$.
- LC across a conducting SCR: $i_T = I \mp I_p\sin\omega_0t$, find its first zero.
- Impulse commutation: $t_c = CV/I$. Complementary: $t_c = RC\ln2$.
- ODF $= I_B/I_{BS}$; Darlington gain $\approx \beta_1\beta_2$; MOSFET $R_{DS(on)} \propto V^{2.5}$.
- GTO turn-off gain $= I_A/I_{G(off)} = \alpha_2/(\alpha_1 + \alpha_2 - 1)$, about 3 to 5.
- UJT: $V_P = \eta V_{BB} + V_D$; oscillator period $T = RC\ln\frac{1}{1-\eta}$.
- Switching energy: area of $v \times i$; $VIt_s/6$ (both change), $VIt_s/2$ (one fixed); switching loss $= E \times f$.
- Thermal resistance $= \Delta T/P$.
- Turn-off overshoot with a freewheeling resistor: $V_{DC} + IR_f$.
```

### One-line facts that are asked again and again

Each line below is a summary of something explained, with its reason, in its own lesson. If a line does not make sense to you, do not learn it by heart: go back to that lesson and read the inside story again.

```remember
- Diode: uncontrolled. SCR, TRIAC: semi-controlled (ON by gate, not OFF). BJT, MOSFET, IGBT, GTO: fully controlled.
- SCR: can be turned ON but not OFF with a gate pulse (that is why it is semi-controlled).
- SCR is a voltage-bidirectional, two-quadrant switch (blocks both polarities, conducts one way).
- Conducting SCR: all three junctions forward biased. Forward blocking: middle junction reverse biased.
- Latching current > holding current; typical ratio about 2 (2 to 3).
- Natural commutation: when the anode current becomes zero.
- Circuit turn-off time: the time for which the SCR is reverse biased by the commutation circuit; it must exceed the device turn-off time.
- Latching is present in the thyristor but absent in BJT, MOSFET, IGBT.
- Pulse transformer in a firing circuit: electrical isolation.
- Larger gate current: shorter delay time; rise time hardly changes.
- MOSFET: fastest, majority carrier, voltage controlled, ON state = resistor, body diode. Best for a 200 kHz laptop charger.
- IGBT: MOSFET input + BJT output; free from second breakdown; high input impedance.
- GTO: turned off by a negative gate current (it pulls holes out of the p base and breaks the latch); low turn-off gain (3 to 5); current controlled; needs a turn-off snubber; asymmetric GTOs have little reverse blocking.
- TRIAC: two SCRs in anti-parallel on one chip; fired by a positive or negative gate pulse (I+ most sensitive, III+ least); ac only (fans, dimmers); low dv/dt rating.
- DIAC: two terminals, breaks over at about 30 V either way; fires a TRIAC. UJT: fires an SCR (relaxation oscillator).
- LASCR: fired by light (HVDC, isolation). RCT: SCR + built-in anti-parallel diode. MCT and SIT: voltage controlled.
- IGBT: tail current at turn-off; latch-up of its hidden thyristor is prevented by design. BJT: second breakdown, storage time.
- Only the MOSFET is a majority-carrier device; IGBT, diode, thyristor are minority-carrier devices.
- Anti-parallel diode across an SCR: turn-off loss falls, turn-off time rises.
- Uncontrolled switch: diode. A p-n junction is a unidirectional switch; a thyristor is a controlled switch.
- BJT switch ON = saturation = both junctions forward biased. MOSFET switch = cut-off and ohmic (linear) region.
- SMPS (20 to 100 kHz) uses a MOSFET.
- Forward voltage triggering (breakover) turns the SCR from OFF to ON.
- Holding current: minimum anode current to keep conducting with zero gate current. Holding ÷ latching is about 0.5.
```

### Traps

```watchout
- A TRIAC and a MOSFET (via its channel or body diode) can carry current "backwards"; a thyristor and a GTO cannot.
- Use $I_{rms}^2$, not $I_{avg}^2$, for resistive losses.
- For the gate resistor, use the **lowest** supply voltage (worst case) so the gate always gets enough current.
- The gate pulse must last until the anode current reaches the **latching** (not holding) current.
- MOSFET saturation is the amplifier region; a BJT switch is ON in saturation. Do not mix them up.
- In a module with an anti-parallel diode, first find **which device carries the current** (its direction decides), then use that device's $V_0$ and $r$.
```
