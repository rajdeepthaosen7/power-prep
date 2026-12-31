## Three ways to win the tug of war

Look at the equal area picture again. The rotor is safe when the energy it gains ($A_1$) is less than the room it has to give that energy back ($A_2$). So there are only three things an engineer can do:

1. **Make the curve taller** (raise $P_{max} = EV/X$), so there is more room for $A_2$.
2. **Make $A_1$ smaller**, by cutting the power that speeds the rotor up during the fault.
3. **Clear the fault sooner**, so $A_1$ has less time to grow.

Every practical method is one of these three. Once you know which one a method belongs to, you know why it works.

## Route 1: a taller power-angle curve

$P_{max} = EV/X$, so raise $E$ or $V$, or lower $X$. A taller curve helps twice. The same load now sits lower on the curve (smaller $\delta_0$), and there is far more space above $P_m$.

![A taller curve leaves more room: X = 0.6 against X = 0.4](fig:c-ps12-taller)

```example What a series capacitor buys
A $\given{50\ \text{Hz}}$ machine with $\given{H = 5\ \text{s}}$, $\given{E = 1.2,\ V = 1.0\ \text{pu}}$ sends $\given{1\ \text{pu}}$ through $\given{X = 0.6\ \text{pu}}$. A series capacitor cuts the reactance to $\given{0.4\ \text{pu}}$. For a three-phase terminal fault ($P_e = 0$), compare the critical clearing time before and after.
:::given $E = 1.2$, $V = 1$, $P_m = 1$ pu; $X$: 0.6 → 0.4; $H = 5$ s
:::find $t_{cr}$ in both cases
:::idea Less X gives a higher curve: the rotor starts at a smaller angle and has more room to brake.
:::step Before: $P_{max} = 1.2/0.6 = 2$, $\delta_0 = 30^\circ$; from the previous lesson
$\delta_{cr} = 79.56^\circ$, $t_{cr} = 0.235$ s
:::step After: $P_{max} = 1.2/0.4$
$3$ pu, $\sin\delta_0 = 1/3$, $\delta_0 = 19.47^\circ$ (0.3398 rad)
:::step $\fx{\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0} = (2.4619)(0.3333) - 0.9428$
$-0.1222$, so $\delta_{cr} = 97.02^\circ$
:::step $t_{cr} = \sqrt{4\times5\times(97.02^\circ - 19.47^\circ)/314.16}$ with the angle 1.3534 rad
$\sqrt{0.0862} = 0.294$ s
:::answer $\ans{0.235\ \text{s} \to 0.294\ \text{s}}$: the breaker gets about 3 more cycles
:::more **Raising the wall of the dam** and at the same time lowering the water.

**Wrong turns**
- t_cr ∝ 1/X: 0.35.
- Same δ₀ kept.
- Compensation "67%": it is 33%: 0.2/0.6.
- cos δ_cr negative feared: angle above 90° is fine ✓.

**What has improved?** Steady limit 2 → 3; angle 30 → 19.5°; spring stiffer: 1.73 → 2.83; time + 25%.

**Other ways:** parallel line (X halved), higher voltage (V²: 400 → 765 kV: factor 3.7), quick excitation, fast valving, braking resistor, single-pole switching, HVDC beside.

**Price:** series capacitors bring over-voltage at faults (MOV protection) and subsynchronous resonance with the shaft: Mohave 1970: two broken shafts. At most 70%.

**With thyristors (TCSC):** X controlled within ms: damps swings: in India at Raipur and Purnea.

**GATE likes:** "which does **not** improve": higher X, slow breakers.
:::remember **Smaller X, longer t_cr.**
```

Ways to raise the curve, and why each works:

- **Series capacitors:** their negative reactance cancels part of the line's $X$.
- **Parallel lines, bundled conductors:** both lower the total $X$.
- **Higher transmission voltage:** $P_{max}$ grows with $V^2$ for the same line.
- **Fast-acting excitation:** raises $E$ quickly during and just after the fault, lifting the curve exactly when it is needed. It must be fast (static exciters); a slow exciter acts after the swing is already decided.
- **Shunt compensation (SVC, STATCOM):** holds the bus voltages up, so $V$ does not sag during the swing.
- **Lower generator reactance:** part of $X$ is inside the machine itself.

## Route 2: a smaller accelerating area

During a terminal fault $A_1 = P_m(\delta_{cr} - \delta_0)$, so the energy gained is set by $P_m$, the push that the grid can no longer resist. Cut that push, or give the rotor something else to push against.

- **Fast valving:** the turbine's steam valves close quickly for a moment, so $P_m$ drops and the rotor gains less energy per degree.
- **Braking resistors:** resistors switched in at the generator terminals during the fault. They give the rotor an electrical load to work against when the grid cannot take power, like pressing a bicycle's brake while going downhill.
- **Generator tripping / load shedding** in special protection schemes, as a last resort.

```watchout
- **Increasing** turbine input (opening the valve) during a fault makes stability **worse**: it makes $A_1$ bigger.
- Excitation helps transient stability only if it is fast (static exciters).
```

## Route 3: clear the fault sooner

During a fault $\delta$ grows with $t^2$, so every cycle saved early is worth a lot.

- **High-speed relays and circuit breakers** (2–3 cycles): $A_1$ is cut off before it grows.
- **Single-pole switching:** most faults are single line-to-ground. Opening only the faulted phase means the two healthy phases keep carrying power during the dead time. In equal-area terms the "during" curve is not zero but a good fraction of the full curve, so $A_1$ is much smaller than when all three phases are opened.
- **Auto-reclosing:** most line faults are temporary (a flashover, a bird, a branch). Reclosing after a short dead time brings the full curve back quickly instead of leaving the system on the lower one-line-out curve.

## Heavier rotors: why H helps

From $t_{cr} = \sqrt{4H(\delta_{cr} - \delta_0)/\omega_sP_m}$, the critical clearing **angle** does not depend on $H$ at all (it comes only from the curve), but the **time** to reach it grows with $\sqrt{H}$. A heavier rotor accelerates more slowly, so the breaker has longer.

```example Doubling the inertia
The machine above ($P_{max} = 2$, $P_m = 1$) has $t_{cr} = \given{0.235\ \text{s}}$ with $\given{H = 5\ \text{s}}$. What is $t_{cr}$ if $H$ were $\given{10\ \text{s}}$?
:::given $t_{cr} = 0.235$ s at $H = 5$ s
:::find $t_{cr}$ at $H = 10$ s
:::idea A heavy rotor gathers speed slowly. The angle stays the same, only the time grows.
:::step $t_{cr}$ is proportional to $\sqrt{H}$, so multiply by $\sqrt{10/5}$
$0.235\times1.414$
:::answer $\ans{t_{cr} \approx 0.332\ \text{s}}$ (same $\delta_{cr} = 79.6^\circ$)
:::more **A lorry and a bicycle at the same slope:** the lorry needs longer to get going.

**Wrong turns**
- Doubled: 0.47.
- δ_cr changed.
- 0.235/1.414.

**Why the root?** Angle ~ t²/H ✓.

**Other dependences:** at the same δ's t ∝ 1/√P_m; frequency: 1/√f.

**Is H a cure in practice?** Heavier rotors cost: 1980s machines H = 6; modern ones with better cooling are lighter: H = 3: worse; saved by quick breakers and excitation.

**Synchronous condensers with flywheels** are built again (Ireland, Australia, planned in Rajasthan): they bring inertia into grids full of solar power ✓ topical.

**Same question backwards:** needed t_cr = 0.3: H = 5 · (0.3/0.235)² = 8.1 s.

**For small-disturbance swings:** f_n ∝ 1/√H: 0.83 Hz.
:::remember **t_cr ∝ √H.**
```

Heavier rotors cost a lot, so this is a design choice, not something added later.

## Steady-state stability margin

For slow changes the limit is the top of the curve. The margin says how far below it we run.

```formula
$$\text{Margin} = \frac{P_{max} - P_0}{P_{max}}\times100\%$$
Operating at a smaller $\delta_0$ (well below 90°) leaves more room for disturbances; lines are usually run at $\delta$ of 30–45°.
```

Why 30–45° and not closer to 90°? Two reasons from this chapter. Near 90° the spring stiffness $P_s = P_{max}\cos\delta_0$ is almost zero, so small disturbances are barely pulled back. And a sudden step can overshoot by as much again as the step itself, so a machine running at 70° may swing past 90° on the very first swing.

```example Margin
A machine has $\given{E = 1.2\ \text{pu}}$, $\given{V = 1.0\ \text{pu}}$, $\given{X = 0.6\ \text{pu}}$ and carries $\given{1.0\ \text{pu}}$. Find the operating angle and the steady-state margin.
:::given $E = 1.2$, $V = 1.0$, $X = 0.6$, $P_0 = 1.0$ pu
:::find $\delta_0$ and the margin
:::idea How far are we below the top?
:::step $P_{max} = EV/X = 1.2/0.6$
$2.0$ pu
:::step $\sin\delta_0 = 1.0/2.0$
$\delta_0 = 30^\circ$
:::step Margin $= (2.0 - 1.0)/2.0$
$50\%$
:::answer $\ans{\delta_0 = 30^\circ;\ \text{margin } 50\%}$
:::more **How far from the cliff do you walk?**

**Wrong turns**
- (2 − 1)/1 = 100%.
- 30/90 = 33%: angles instead of power.
- X in ohm.

**At 80% load of the limit:** 53°: margin 20%: too little; usual ≥ 30%: δ below about 45°.

**What must be in X?** Generator + transformer + line, all on one base. With X_d (sync., 1.0 and more) for slow changes; X_d′ for the transient margin ✓ different numbers for the same machine.

**With automatic voltage regulator:** E rises with load: the limit goes beyond 90°: "dynamic stability".

**What lowers the margin suddenly?** One of two lines trips: X grows: P_max falls: N − 1 rule: the rest must still have a margin.

**Two-line check:** if P_max falls to 1.5: sin⁻¹(0.667) = 42°, margin 33% ✓ acceptable.
:::remember **Margin = (P_max − P₀)/P_max.**
```

## How the exam asks it

```remember
- Taller curve: higher voltage, lower reactance (parallel lines, series capacitors, bundled conductors), fast excitation.
- Smaller $A_1$: fast valving, braking resistors.
- Faster clearing: fast breakers and relays, single-pole switching, auto-reclosing.
- Higher inertia $H$ slows the swing: $t_{cr}$ grows with $\sqrt{H}$, while $\delta_{cr}$ does not change.
```

**Typical GATE-style question:** *"Which of these improves transient stability: series capacitor, shunt reactor, higher line reactance?"* **Series capacitor.**
