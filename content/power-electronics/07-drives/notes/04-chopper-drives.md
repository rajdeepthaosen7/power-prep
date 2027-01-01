Battery cars, metro trains on a dc line, forklifts and electric rickshaws all have a fixed dc supply and a dc (or dc-like) motor. There is no ac to phase-control, so a controlled rectifier is no use. Instead a **chopper** (Chapter 4) switches the dc supply on and off thousands of times a second; the motor's own inductance smooths the pulses, and the motor sees an average voltage set by the fraction of time the switch is on. This note puts a chopper in front of a dc motor, follows the current through each interval, and works out speed, duty ratio, what happens when the current stops, and how the same chopper, turned round, brakes the motor and sends its energy back to the battery.

## The step-down chopper driving a motor

![Step-down chopper drive: the dc supply Vs, the switch S, the free-wheeling diode D across the motor, and the armature (La, Ra, E); while S is on the supply drives the current; while S is off the current free-wheels through D](fig:pe7-chop-ckt)

The circuit has three parts: the supply $V_s$, a switch S (a transistor, IGBT or a forced-commutated thyristor) in the positive line, and a **free-wheeling diode** D across the motor. The switch is turned on for $t_{on}$ and off for $t_{off}$ in every period $T = t_{on} + t_{off}$; the **duty ratio** is $D = t_{on}/T$ and the chopping frequency is $f = 1/T$.

Follow one period with a large enough armature inductance $L_a$ (continuous current):
- **S on ($0$ to $t_{on}$):** the motor terminals are connected to the supply: $v_a = V_s$. Since $V_s > E$, the voltage across $L_a$ is positive and the current **rises**. The diode is reverse biased.
- **S off ($t_{on}$ to $T$):** the supply is cut off. The inductance refuses to let the current stop suddenly, so the current pushes on through the diode D. The motor terminals are now shorted through D: $v_a = 0$. The voltage across $L_a$ is $-(E + i_aR_a)$, so the current **falls**.
- At $T$, S turns on again before the current reaches zero.

![Step-down chopper drive waveforms with continuous current: va is Vs during ton and zero during toff; ia rises during ton and falls during toff, never reaching zero; its average is Ia](fig:pe7-chop-wave)

**The average.** The armature voltage is a train of pulses of height $V_s$ and width $t_{on}$. Its average is $V_s t_{on}/T = DV_s$. The inductance drops nothing on average (its current returns to the same value each period). So:

```formula
**Step-down chopper drive** (continuous current):
$$V_a = DV_s \qquad DV_s = E + I_aR_a \qquad \omega = \frac{DV_s - I_aR_a}{K\phi}$$
$D$ from 0 to 1 sets any armature voltage from 0 to $V_s$. Motoring, one direction: quadrant I.
```

This is the same speed equation as for the converter drive, with $DV_s$ in place of $V_{d0}\cos\alpha$. The exam questions follow one pattern: from the rated data find $E$ and $K\phi$; at the new speed scale $E$; at the new torque scale $I_a$; then $D = (E + I_aR_a)/V_s$.

```example Worked example 1: duty ratio for a lower speed
:::given
A 220 V, 20 A, 1000 rpm separately excited motor has $R_a = 2.5$ Ω. It is controlled by a step-down chopper at 1 kHz from a 250 V dc supply.
:::find
The duty cycle for the motor to run at 600 rpm with rated torque.
:::idea As with the converters, only now D sets the voltage.
:::step Back emf at rated point
$E = 220 - 20 \times 2.5 = 170$ V
:::step At 600 rpm (same field), $E \propto$ speed
$170 \times 600/1000 = 102$ V
:::step Rated torque, so rated current
$I_a = 20$ A
:::step Armature voltage needed
$V_a = 102 + 20 \times 2.5 = 152$ V
:::step $D = V_a/V_s$
$152 \div 250 = 0.608$
:::answer
**$D = 0.608$.** The 1 kHz frequency does not enter the average: it only decides the ripple. Using 220 V as the supply would give 0.69 (not an option); forgetting $I_aR_a$ gives $102/250 = 0.408$.
:::more **A tap opened 61% of the time.**

**Wrong turns**
- 0.6 · 220/250 = 0.528: E and V mixed ✓.
- 0.69, 0.408.
- 2.5 Ω drop only once: 50 V: large here: 23%.

**Finish:** E = 102; V = 152; D = 0.608 ✓.

**Current at standstill with D = 0.608:** 61 A.

**At half torque and 600 rpm:** 127/250 = 0.508.

**Highest speed at rated torque:** D = 1: E = 200: 1176 rpm ✓.

**Smallest D for turning at all:** 50/250 = 0.2.

**Ripple:** needs L: D(1 − D)V/(fL): with 20 mH: 3 A ✓.

**Source current mean:** 0.608 · 20 = 12.2 A: 3.04 kW: motor gets 2.04, R_a burns 1 kW ✓: a poor motor: 67%.

**Compared with thyristor bridge:** quicker, better pf, no 100 Hz hum.
:::remember **D = (E + IR)/V_s.** Source voltage, not motor voltage.
```

```example Worked example 2: duty ratio for half torque
:::given
A separately excited motor has rated armature current 20 A and rated armature voltage 150 V. An ideal chopper switching at 5 kHz from a 200 V supply controls the armature voltage. $L_a = 0.1$ mH, $R_a = 1$ Ω, armature reaction neglected.
:::find
The duty ratio for 50 % of rated torque at rated speed and rated field current.
:::idea Same speed, same E. Half the torque, half the current.
:::step Back emf at rated speed
$E = 150 - 20 \times 1 = 130$ V
:::step Same speed and field, so $E$ stays
$130$ V
:::step Half torque means half current
$I_a = 10$ A
:::step Armature voltage
$V_a = 130 + 10 \times 1 = 140$ V
:::step $D = 140/200$
$0.7$
:::answer
**$D = 0.7$.** Sense check: at full torque $D$ would be $150/200 = 0.75$; less torque needs a little less voltage, because only the $I_aR_a$ drop falls.
:::more **Same speed, so the back emf does not move:** only the drop shrinks.

**Wrong turns**
- 0.375: half of 0.75 ✓: the trap: torque is not voltage.
- L used.
- E = 150.

**Finish:** E = 130; V = 140; D = 0.7 ✓.

**No torque:** 0.65; full: 0.75 ✓: the whole range of torque lies in 10% of D: so a small mistake in D means a big current: current loop needed ✓.

**Is the current continuous?** Ripple: 0.7 · 0.3 · 200/(5000 · 0.0001) = 84 A: far more than 10 A! ✓ In truth it would be discontinuous: L is too small; the question says "ideal": take averages.

**Lesson:** check, but follow the question's assumptions.

**With 50% speed and half torque:** E = 65: D = 0.375 ✓: here the trap number is right.
:::remember **Only the IR part changes.**
```

### Current ripple and the chopping frequency

While S is on, the current rises at the rate $(V_s - E)/L_a$ (neglecting $R_a$); while it is off, it falls at $E/L_a$. The rise over $t_{on} = DT$ is the peak-to-peak ripple. With $E \approx DV_s$:
$$\Delta I = \frac{(V_s - DV_s)\,DT}{L_a} = \frac{V_s\,D(1 - D)}{f\,L_a}$$
$D(1 - D)$ is largest at $D = 0.5$, where it is $\tfrac14$. So:

```formula
Peak-to-peak armature current ripple of a chopper drive ($R_a$ neglected):
$$\Delta I = \frac{V_s D(1 - D)}{fL_a} \qquad \Delta I_{max} = \frac{V_s}{4fL_a} \text{ at } D = 0.5$$
A higher chopping frequency or a larger inductance gives a smoother current, less torque ripple and less heating.
```

This is a big advantage of a chopper over a phase-controlled rectifier: it can switch at kilohertz (a rectifier switches at only 100 or 300 Hz), so a small inductance is enough.

### When the armature current stops

At light load or with a small inductance, the current falls to zero **before** the switch turns on again. Then there are three intervals in each period:

| Interval | What conducts | Armature voltage $v_a$ | Current |
|---|---|---|---|
| $t_r$ (switch on) | S | $V_s$ | rises |
| $t_f$ (after S turns off) | the diode D | $0$ (shorted through D) | falls to zero |
| $t_0$ (current zero) | nothing | $E$ (the motor's own emf, seen at its terminals) | zero |

![Discontinuous current in a chopper drive: the current rises for tr, falls to zero over tf, and stays zero for t0; the armature voltage is Vs, then 0, then the back emf E](fig:pe7-chop-dcm)

So the average armature voltage (which equals the voltage across the free-wheeling diode, since the diode sits across the motor) is
$$V_a = \frac{V_st_r + 0 \times t_f + Et_0}{t_r + t_f + t_0}$$
It is **higher** than $DV_s$ because of the $Et_0$ piece: the motor runs faster than the continuous formula predicts, the same effect as in a converter drive at light load.

```example Worked example 3: average voltage with discontinuous current
:::given
A step-down chopper on a dc source $V_s$ feeds a dc motor armature with back emf $E_b$. On an oscilloscope, in every chopping cycle the current increases for time $t_r$, falls to zero over $t_f$, and stays zero for $t_0$.
:::find
The average dc voltage across the free-wheeling diode.
:::idea Three stretches: switch on, diode, nothing. In the last one the motor shows its own emf.
:::step During $t_r$ (switch on)
the diode sees $V_s$
:::step During $t_f$ (diode conducting)
$0$
:::step During $t_0$ (nothing conducts)
the armature shows only its emf, $E_b$
:::step Average over the period
$\dfrac{V_st_r + E_bt_0}{t_r + t_f + t_0}$
:::answer
**$\dfrac{V_st_r + E_bt_0}{t_r + t_f + t_0}$.** The common slip is to put $E_b$ in the free-wheeling interval: while the diode conducts, it shorts the motor terminals.
:::more **Three scenes of a play:** source on stage, floor (0 V), motor alone.

**Wrong turns**
- E_b during t_f: diode conducts: short: 0 ✓.
- 0 during t₀: nobody holds it down: E_b appears ✓.
- V_s t_r/T: only for continuous current.

**Picture:** blocks V_s, 0, E_b.

**Mean value rises** with t₀: speed up at light load ✓: same effect as with thyristors.

**Balance of the coil:** (V_s − E_b)t_r = E_b t_f ✓ (R = 0): put in: the mean becomes just E_b ✓: consistent: average over L is zero: a beautiful check.

**So with R = 0** the answer equals E_b in all cases.

**Oscilloscope tip:** in t₀ small ringing.

**If t₀ = 0:** D V_s.
:::remember **V = (V_st_r + E_bt_0)/T.**
```

## Braking with a chopper

### Regenerative braking: the step-up chopper

To brake, the motor must push current **back** into the supply. But the motor's emf $E$ is lower than the supply $V_s$, so on its own it cannot. The trick is the **step-up (boost) chopper** (Chapter 4, *Step-up (boost) chopper*): use the motor's own inductance to store energy, then release it at a higher voltage.

![Regenerative braking with a step-up chopper: the switch S is across the motor; while S is on, the motor emf drives a rising current through La and S; when S turns off, La forces the current through the diode D into the supply Vs, returning energy](fig:pe7-chop-regen)

- **S on ($DT$):** S shorts the motor terminals. The emf $E$ drives a current that **rises** through $L_a$ and S. Energy is stored in $L_a$ (from the motor's kinetic energy).
- **S off:** the current cannot stop, so $L_a$ raises the terminal voltage until the diode D conducts and the current flows **into the supply**. The terminals now sit at $V_s$; the current falls.

The motor terminals see $0$ for $DT$ and $V_s$ for $(1 - D)T$, so the average terminal voltage is $(1 - D)V_s$. The machine now generates, so its current flows out of its positive terminal, and $E = V_a + I_aR_a$:

```formula
**Regenerative braking with a step-up chopper:**
$$E = (1 - D)V_s + I_aR_a \qquad P_{returned} = (1 - D)V_sI_a$$
- Highest speed for this braking: $D = 0$, $E = V_s + I_aR_a$.
- Lowest speed at which full braking current can still be held: $D \to 1$, $E = I_aR_a$.
Below that speed the emf is too small and regenerative braking fades out.
```

```example Worked example 4: duty ratio for regenerative braking
:::given
A 220 V battery-fed drive has $K\phi = 2$ V s/rad and $R_a = 0.5$ Ω. While running at 600 rpm the motor is to be braked regeneratively with 20 A.
:::find
The duty ratio of the step-up chopper and the power returned to the battery.
:::idea The motor's voltage is lower than the battery's. The step-up chopper lifts it.
:::step Speed in rad/s
$600 \times 2\pi/60 = 62.83$ rad/s
:::step Back emf
$E = 2 \times 62.83 = 125.7$ V
:::step Terminal voltage, $E - I_aR_a$
$125.7 - 20 \times 0.5 = 115.7$ V
:::step $(1 - D)V_s = 115.7$
$1 - D = 115.7/220 = 0.526$, so $D = 0.474$
:::step Power returned $= 115.7 \times 20$
$2314$ W
:::answer
**$D \approx 0.47$; about 2.3 kW goes back to the battery.** (The armature burns $20^2 \times 0.5 = 200$ W.)
:::more **Pumping water uphill from a low lake into a high tank.**

**Wrong turns**
- 125.7/220 = 0.57: step-down formula ✓.
- + drop: 135.7: the motor is the source: 125.7 − 10 = 115.7 ✓.
- D for the diode part.

**Finish:** 1 − D = 115.7/220 = 0.526: D = 0.474; battery gets 220 · 20 · 0.526 = 2313 W ✓ = 115.7 · 20.

**Braking torque** 40 N m.

**Slower:** 300 rpm: V = 52.8: D = 0.76 ✓; at D = 1 (short): last braking current E/R.

**Lowest speed for 20 A:** E = 10: 48 rpm.

**Efficiency** of recovery: 92%.

**With which parts?** The lower switch of the leg chops, the upper diode returns ✓: two-quadrant chopper: the same leg drives and brakes.

**Battery full?** Then the braking resistor: next example.
:::remember **E − IR = (1 − D)V_s.**
```

### Dynamic braking with a chopper-controlled resistor
<!-- gate: skip -->

If the supply cannot accept power (for example a diode rectifier feeds the dc line), the braking energy must be burnt in a resistor. A chopper switch placed **across** the braking resistor $R$ lets us vary its effective value smoothly: when the switch is on, the resistor is shorted; when off, the current goes through $R$. The resistor is in circuit for $(1 - D)$ of the time, so on average

$$R_{eff} = (1 - D)R$$

As the motor slows and its emf falls, $D$ is raised to lower $R_{eff}$ and keep the braking current up, instead of switching resistor steps with contactors.

```example Worked example 5: effective braking resistance
:::given
A 10 Ω braking resistor is shunted by a chopper switch working at duty ratio 0.6.
:::find
The effective resistance seen by the armature.
:::idea For part of the time the switch goes round the resistor.
:::step Fraction of time the resistor carries the current
$1 - 0.6 = 0.4$
:::step $R_{eff} = 0.4 \times 10$
$4$ Ω
:::answer
**4 Ω.** At $D = 0$ the full 10 Ω is in circuit; at $D = 1$ the armature is shorted.
:::more **A detour that is closed 60% of the time:** most of the cars take the short road.

**Wrong turns**
- 6 Ω ✓: D belongs to the bypass.
- 10/0.6.
- rms and mean: with smooth current equal in heat: I²R(1 − D) ✓.

**Finish:** 4 Ω.

**Use:** as the motor slows, D rises from 0 to 1: R sinks: current and braking torque stay constant ✓.

**Example:** E = 200 → 40 V at 20 A: R_eff = 10 → 2 ✓: D = 0 → 0.8.

**Same trick in the rotor** of a slip-ring motor behind a rectifier: static rotor resistance control: R_eff per phase = 0.5R(1 − D) ✓ a formula asked too.

**Heat** 4 · I²: with 20 A 1600 W.

**If the switch is in series** instead: it is another formula ✓: read the drawing.
:::remember **R_eff = (1 − D)R.**
```

## Two-quadrant and four-quadrant chopper drives

Combine the two circuits and the drive can both motor and brake (Chapter 4, *Chopper classes (quadrants) → The five chopper classes*):

| Chopper class | Switches | Quadrants | Drive use |
|---|---|---|---|
| A (step-down) | one switch, one diode | I | motoring only (fans, simple drives) |
| B (step-up) | one switch across the motor, one diode to the supply | II | regenerative braking only |
| C (two-quadrant, current reversible) | A and B together: two switches and two diodes in one leg | I and II | battery vehicles and metro trains: drive forward and brake back into the line |
| D (two-quadrant, voltage reversible) | two switches and two diodes, crossed | I and IV | voltage reverses, current one way |
| E (four-quadrant, full bridge) | four switches and four diodes | all four | reversible drives (forklifts, servo drives) |

In the class C drive, the upper switch with the lower diode is the motoring (step-down) chopper; the lower switch with the upper diode is the braking (step-up) chopper. Switching from one pair to the other moves the drive from quadrant I to quadrant II smoothly, with no contactor.

## Chopper drive or rectifier drive?

| Point | Chopper drive | Phase-controlled rectifier drive |
|---|---|---|
| Supply | dc (battery, dc traction line, or a rectified dc link) | ac mains |
| Switching frequency | kilohertz | 100 Hz (1-phase) or 300 Hz (3-phase) |
| Current ripple | small, even with a small inductor | larger; discontinuous at light load |
| Response | fast | slower (one firing chance per pulse) |
| Supply power factor | no ac side, no phase-control power factor problem | poor at low speed ($0.9\cos\alpha$ or $0.955\cos\alpha$) |
| Regeneration | natural with a class C chopper | needs inversion with the emf reversed, or a dual converter |
| Turn-off | switches must be turned off by force (transistors, IGBTs, or commutation circuits) | thyristors turned off by the ac supply |

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the chopper side in Chapter 4 (average voltage $DV_s$, chopper classes) and the drive facts here: a class C chopper gives motoring and regenerative braking; regenerative braking returns energy to the supply.

```remember
- Motoring: $DV_s = E + I_aR_a$. Same field: $E \propto$ speed, $I_a \propto$ torque.
- Ripple $\propto \dfrac{D(1 - D)}{fL_a}$, worst at $D = 0.5$.
- Discontinuous current: $v_a$ = $V_s$, then 0, then $E$.
- Regenerative (step-up): $E = (1 - D)V_s + I_aR_a$. Chopper-controlled braking resistor: $R_{eff} = (1 - D)R$.
- Class A: I; B: II; C: I and II; D: I and IV; E: all four.
```

### What GATE asks
<!-- exam: gate -->

GATE asks the duty ratio for a new speed or a new torque (2008, 2013) and the voltage across the free-wheeling diode with discontinuous current (2000).

```watchout
- Scale $E$ with speed and $I_a$ with torque; keep $R_a$ in.
- The chopping frequency and $L_a$ do not change the average voltage.
- While the free-wheeling diode conducts, the motor terminals are at 0 V, not at $E$.
```
