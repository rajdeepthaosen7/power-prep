## Power–angle relation

```formula
Cylindrical rotor ($R_a = 0$), per phase:
$$P = \frac{EV}{X_s}\sin\delta \quad\text{(3-phase: }\times3\text{, or use line values: } P = \frac{E_LV_L}{X_s}\sin\delta)$$
$$P_{max} = \frac{EV}{X_s}\ \text{at}\ \delta = 90^\circ$$
Salient pole:
$$P = \frac{EV}{X_d}\sin\delta + \frac{V^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin2\delta$$
The second (**reluctance**) term exists even with no field; it peaks at $\delta = 45^\circ$.
```

```definition
**Load (torque) angle $\delta$:** the angle between $E$ (rotor poles) and $V$ (stator field). In a motor the rotor **falls behind**; in a generator it **runs ahead**.
Electrical angle $= \dfrac P2\times$ mechanical angle.
```

```example Maximum output of an alternator
:::given
11 kV, 5 MVA alternator on an infinite bus, $X_s = 10$ Ω, $E = 14$ kV (line).
:::find
Maximum power at this excitation.
:::step $P_{max} = \dfrac{E_LV_L}{X_s} = \dfrac{14\times11}{10}$
$15.4$ MW
:::answer
**15.4 MW** (at δ = 90°).
```

```example Motor at unity power factor
:::given
Star motor on 6.6 kV, $X_s = 30$ Ω, unity pf, load angle 30°.
:::find
Power input.
:::step $V_{ph} = 6600/\sqrt3$
$3810.5$ V
:::step At upf, $IX_s$ is perpendicular to $V$: $IX_s = V\tan30^\circ$
$2200$ V → $I = 73.33$ A
:::step $P = 3VI$
$3\times3810.5\times73.33 = 838.3$ kW
:::answer
**838.3 kW.**
```

```example Load angle in mechanical degrees
:::given
3.3 kV, 4-pole star motor; at no load $E = V$ in phase; under load E swings back 2° **mechanical**; $X_s = 2$ Ω.
:::find
Armature current.
:::step Electrical angle $= 2\times2^\circ$
$4^\circ$
:::step $|V - E| = 2V\sin(\delta/2) = 2\times1905.3\times\sin2^\circ$
$132.98$ V
:::step $I = 132.98/2$
$66.49$ A
:::answer
**About 66.5 A.**
```

## Synchronous motor

```remember
- Runs **only at synchronous speed**; speed does not change with load (until pull-out).
- **Not self-starting** (average torque zero at standstill). Started by **damper (amortisseur) windings** as an induction motor, or by a pony motor, or by a VFD.
- **Hunting:** oscillation of the rotor about its new load angle after a sudden load change. Damped by **currents in the damper bars** (rotor copper loss).
- If load exceeds $P_{max}$ the motor **pulls out of step** and stops.
```
