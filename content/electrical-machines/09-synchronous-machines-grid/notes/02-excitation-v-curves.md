## Two knobs, two jobs

A generator on the grid has only two things you can change from the control room: the **turbine steam (or water) valve** and the **field current**. Many students think raising the field current makes the generator deliver more power. It does not. This lesson is about which knob does what, and it is asked in almost every paper.

**Why the field cannot change the real power.** Real power is energy per second. The only thing that brings energy into a generator is the turbine. The field current is DC in a winding that does not move relative to its own poles, so it brings almost no energy (only its own small $I^2R$ loss). Energy cannot come from nowhere, so with the steam valve fixed, the power going out to the grid stays fixed, whatever we do to the field.

From lesson 1, the power is $P = \dfrac{EV}{X_s}\sin\delta$, where $E$ is the excitation emf (set by the field current), $V$ the fixed bus voltage, $X_s$ the synchronous reactance and $\delta$ the load angle. If $P$ cannot change but $E$ rises, then $\sin\delta$ must fall by the same factor. The machine simply carries the same load at a smaller angle. Think of the rubber band from lesson 1: a stronger field is a stiffer band, so it stretches less for the same pull.

But the reactive power $Q = \dfrac{EV\cos\delta - V^2}{X_s}$ has no such rule holding it, so it **does** change. That is the field's real job.

```remember
On an infinite bus:
- **Real power (MW)** is set only by the **mechanical** side: the turbine input for a generator, the shaft load for a motor.
- **Field current** changes only the **reactive power (MVAr)**, and with it the current, the power factor and the load angle.
```

## What happens when you change the field current

Hold the turbine power constant and slowly raise the field current. Two things stay fixed, and each gives a straight line in the phasor diagram.

1. **$E\sin\delta$ is fixed.** $P = \dfrac{V}{X_s}(E\sin\delta)$ and $V$, $X_s$ are fixed, so $E\sin\delta$ must stay the same. $E\sin\delta$ is the **height** of $E$'s tip above the line of $V$. So the tip of $E$ slides along a **horizontal line**.
2. **$I\cos\phi$ is fixed.** $P = VI\cos\phi$ ($\phi$ = power-factor angle between $V$ and $I$) and $V$ is fixed, so the "working" part of the current, $I\cos\phi$, stays the same. That is the horizontal reach of $I$. So the tip of $I$ slides along a **vertical line**.

![Changing excitation at constant power](fig:em9-excitation-locus)

Follow the three colours:
- **Under-excited** (blue): small $E$, large $\delta$, current **leads** $V$. The generator **absorbs** reactive power from the grid.
- **Normal excitation** (green): the current is in phase with $V$, **unity pf**, and the current is the smallest it can be (only its fixed working part is left).
- **Over-excited** (red): large $E$, small $\delta$, current **lags** $V$. The generator **supplies** reactive power to the grid.

**Where exactly is the dividing line?** From $Q = \dfrac{V(E\cos\delta - V)}{X_s}$: $Q$ is zero when $E\cos\delta = V$, positive (sent out) when $E\cos\delta > V$, and negative (taken in) when $E\cos\delta < V$. So "normal excitation" means $E\cos\delta = V$. At light load $\delta$ is small and $\cos\delta \approx 1$, so the rough rule is "over-excited means $E > V$".

```definition
- **Normal excitation:** $E\cos\delta = V$. Unity power factor, least current.
- **Over-excited:** $E\cos\delta > V$. The machine **supplies** reactive power (VAr) to the grid.
- **Under-excited:** $E\cos\delta < V$. The machine **absorbs** reactive power from the grid.
```

```example Worked example 1: one generator, three field settings
A generator sends $\given{P = 0.8\ \text{pu}}$ to an infinite bus ($\given{V = 1.0\ \text{pu}}$) through $\given{X_s = 1.0\ \text{pu}}$. Find $\delta$, $Q$, the current and the power factor for $\given{E = 1.0}$, $\given{E = 1.28}$ and $\given{E = 1.6\ \text{pu}}$.
:::given $P = 0.8$, $V = 1$, $X_s = 1$; three values of $E$
:::find $\delta$, $Q$, $I$, pf for each
:::idea The power is fixed by the turbine, so E·sin δ stays. More field only makes the arrow longer and changes Q.
:::step Fixed height: $\fx{E\sin\delta = PX_s/V}$
$0.8 \times 1 \div 1 = 0.8$
:::step **E = 1.0:** $\sin\delta = 0.8 \div 1.0 = 0.8$
$\delta = 53.1°$, $E\cos\delta = 1.0 \times 0.6 = 0.6$
:::step $\fx{Q = V(E\cos\delta - V)/X_s}$
$1 \times (0.6 - 1) \div 1 = -0.4$ pu (taken in)
:::step $\fx{I = \sqrt{P^2 + Q^2}/V}$
$\sqrt{0.64 + 0.16} = \sqrt{0.80} = 0.894$ pu
:::step pf $= P/(VI)$
$0.8 \div 0.894 = 0.894$ leading
:::step **E = 1.28:** $\sin\delta = 0.8 \div 1.28 = 0.625$
$\delta = 38.7°$, $E\cos\delta = 1.28 \times 0.781 = 1.0$
:::step $Q$
$1 \times (1.0 - 1) = 0$, so $I = 0.8$ pu at unity pf
:::step **E = 1.6:** $\sin\delta = 0.8 \div 1.6 = 0.5$
$\delta = 30°$, $E\cos\delta = 1.6 \times 0.866 = 1.386$
:::step $Q$
$1 \times (1.386 - 1) = +0.386$ pu (sent out)
:::step $I = \sqrt{0.64 + 0.149}$
$\sqrt{0.789} = 0.888$ pu, pf $= 0.8 \div 0.888 = 0.90$ lagging
:::answer $\ans{\delta: 53° \to 39° \to 30°;\ I: 0.89 \to 0.80 \to 0.89;\ \text{pf: leading} \to 1 \to \text{lagging}}$. The power stayed 0.8 pu all the time. Raising the field from the unity-pf point makes the current **rise**, the pf **lagging** and $\delta$ **smaller**.
:::more **The steam decides the height, the field decides the length of the pole.**

**Wrong turns**
- More field = more power: no: only Q and δ ✓: the most asked truth of the chapter.
- E = V means pf 1: no: here pf 0.894 leading.
- Current falls always with more field.

**Results side by side**

| E | δ | Q | I | pf |
|---|---|---|---|---|
| 1.0 | 53.1° | −0.4 | 0.894 | 0.894 leading |
| 1.28 | 38.7° | 0 | 0.8 | 1 |
| 1.6 | 30° | +0.39 | 0.89 | 0.90 lagging |

✓.

**Lowest E possible:** 0.8: δ = 90° ✓.

**Alone on an island** it is different: there the field sets the voltage and the load sets the pf ✓: always read "infinite bus" or "isolated".

**To move P:** open the steam valve.

**Generator over-excited:** gives VARs, looks lagging; under-excited: leading ✓; for a motor: the words reversed.
:::remember **Field → Q. Turbine → P.**
```

## The motor: same knob, opposite current

A synchronous motor works the same way, with one change: its equation is $V = E + jX_sI$ (lesson 1). Keep the shaft load fixed and change the field.

![A synchronous motor at the same load with three field currents](fig:em9-motor-excitation)

Again $E\sin\delta$ is fixed, so $E$'s tip slides on a horizontal line (now **below** $V$, since $E$ lags). The red arrow $jX_sI$ goes from $E$'s tip to $V$'s tip, and $I$ is always 90° **behind** that red arrow.
- **Under-excited** (a): $E$ is short, the red arrow leans **right**, so $I$ (90° behind it) points **below** $V$. The motor draws a **lagging** current, like an induction motor.
- **Normal** (b): the red arrow is straight up, so $I$ lies along $V$: unity pf.
- **Over-excited** (c): $E$ is long, the red arrow leans **left**, so $I$ points **above** $V$. The motor draws a **leading** current, like a capacitor.

So a motor drawing a leading current always has $E\cos\delta > V$: its excitation emf is **higher than** the terminal voltage.

```remember
| | Under-excited ($E\cos\delta < V$) | Normal | Over-excited ($E\cos\delta > V$) |
|---|---|---|---|
| **Generator** | absorbs VAr, **leading** pf | unity pf | supplies VAr, **lagging** pf |
| **Motor** | draws **lagging** current, absorbs VAr | unity pf | draws **leading** current, supplies VAr |
```

A neat way to remember it: **over-excitation always means the machine gives out VArs**, whether it is a generator or a motor. A generator giving out VArs shows a lagging current (like supplying an inductive load); a motor giving out VArs draws a leading current (it looks like a capacitor to the grid). Seen from the grid, an over-excited machine of either kind acts like a capacitor.

**The current rule.** At fixed load and voltage, $P = \sqrt3V_LI\cos\phi$ is fixed, so the working current $I\cos\phi$ is fixed. Compare any two field settings:

```formula
At constant load and voltage, $I_1\cos\phi_1 = I_2\cos\phi_2$, so
$$\fx{I_2 = I_1\,\frac{\cos\phi_1}{\cos\phi_2}}$$
```

```example Worked example 2: motor current at three power factors
A synchronous motor draws $\given{150\ \text{A}}$ at $\given{0.8\ \text{pf lagging}}$. The field is raised, with the same load and voltage, first until the pf is $\given{unity}$ and then until it is $\given{0.6\ \text{leading}}$. Find the line current each time.
:::given $I_1 = 150$ A, $\cos\phi_1 = 0.8$; then $\cos\phi = 1$, then $0.6$
:::find the two new currents
:::idea The working part of the current stays, 120 A. The reactive part comes and goes.
:::step Working current, fixed: $\fx{I\cos\phi}$
$150 \times 0.8 = 120$ A
:::step At unity pf
$I = 120 \div 1 = 120$ A
:::step At 0.6 leading
$I = 120 \div 0.6 = 200$ A
:::answer $\ans{120\ \text{A, then}\ 200\ \text{A}}$. The current first falls (to its least value at unity pf) and then rises again: the shape of a **V**.
:::more **A man carries 120 kg of goods in any case;** the rest is the packaging.

**Wrong turns**
- 150 · 0.8/0.6 without the way via 120: = 200 ✓ the same: fine.
- Current always falling.
- 90 A at 0.6.

**Reactive parts:** 90 lagging → 0 → 160 leading ✓: change of 250 A.

**V-curve:** on the left branch 150, at the bottom 120, right 200 ✓.

**What does the network gain?** At 0.6 leading the motor gives 160/120 = 1.33 kVAr per kW: compensates its neighbours ✓.

**What does the motor pay?** Rotor heat (field) and stator heat: 200²/150² = 1.78 times.

**Limit:** designed for 0.8 leading usually.

**With more load** the V moves upward and right ✓: bottom points form the "unity pf compounding curve".

**In a GATE question** often: "field increased from lagging: how does the current change?" It first falls, then rises ✓.
:::remember **I cos φ constant. Least current at unity.**
```

## V-curves

Example 2 hints at a pattern. Let us build it properly, from the two straight lines.

For a motor, split the current into its two parts:
- **Working part** $I\cos\phi = P/V$: fixed, because the load is fixed.
- **Reactive part** $I\sin\phi$: from the horizontal leg of the phasor diagram, $X_sI\sin\phi = E\cos\delta - V$, so $I\sin\phi = \dfrac{E\cos\delta - V}{X_s}$ (taken as leading when positive).

The two parts are at right angles, so $I = \sqrt{(I\cos\phi)^2 + (I\sin\phi)^2}$. As $E$ grows, $E\cos\delta$ grows too (the tip slides right), so the reactive part goes from negative (lagging) through **zero** to positive (leading). Its size is a "V" with its point at $E\cos\delta = V$. Combine it with the fixed working part, and the total current is a rounded V, lowest where the reactive part is zero: at **unity power factor**.

```example Worked example 3: points of a V-curve
A motor has $\given{V = 1}$, $\given{X_s = 1}$ and carries $\given{P = 0.5\ \text{pu}}$. Find the current and pf for $\given{E = 0.7}$, $\given{E = 1.118}$ and $\given{E = 1.5\ \text{pu}}$.
:::given $V = 1$, $X_s = 1$, $P = 0.5$
:::find $I$ and pf at three values of $E$
:::idea Weak field: takes reactive current. Strong field: gives it. In between is the lowest point.
:::step Working current $P/V$ and fixed height $E\sin\delta = PX_s/V$
$0.5$ and $0.5$
:::step **E = 0.7:** $E\cos\delta = \sqrt{E^2 - 0.5^2}$
$\sqrt{0.49 - 0.25} = \sqrt{0.24} = 0.490$
:::step Reactive part $(E\cos\delta - V)/X_s$
$0.490 - 1 = -0.510$ (lagging)
:::step $I = \sqrt{0.5^2 + 0.510^2}$
$\sqrt{0.25 + 0.260} = 0.714$, pf $= 0.5 \div 0.714 = 0.70$ lagging
:::step **E = 1.118:** $E\cos\delta = \sqrt{1.25 - 0.25}$
$1.0$, reactive part $0$, $I = 0.5$, pf $= 1$
:::step **E = 1.5:** $E\cos\delta = \sqrt{2.25 - 0.25}$
$\sqrt{2.0} = 1.414$, reactive part $+0.414$ (leading)
:::step $I = \sqrt{0.25 + 0.171}$
$\sqrt{0.421} = 0.649$, pf $= 0.5 \div 0.649 = 0.77$ leading
:::answer $\ans{I = 0.71,\ 0.50,\ 0.65\ \text{pu}}$: down, then up. A V, with its lowest point at unity pf.
:::more **A valley between two slopes:** left thirsty, right generous.

**Wrong turns**
- E = 0.7: "E < 1, sin δ = 0.5": sin δ = 0.5/0.7 = 0.714 ✓.
- 1.118 seen as over-excited: it is just normal: E cos δ = 1.
- pf signs for generator taken.

**Finish:** 0.714 at 0.70 lagging; 0.5 at 1; 0.649 at 0.77 leading ✓.

**Angles:** 45.6°, 26.6°, 19.5°: more field, smaller angle, safer ✓.

**Left end of the curve:** E = 0.5: δ = 90°: falls out of step: V-curves end on the left with the stability limit ✓ picture question.

**The inverted V:** pf over field: top where the current is lowest ✓.

**No-load V:** touches zero current at E = V.

**Practical:** operator turns the field until the ammeter is lowest: pf = 1 ✓: no pf meter needed.

**Loss hint:** at 0.7: I²: double.
:::remember **V-curve: bottom at pf 1.**
```

![Building the V-curve: a fixed working part and a reactive part that passes through zero; the power factor makes an inverted V](fig:em9-v-derive)

$E$ rises almost in proportion to the field current $I_f$ (before saturation), so plotting against $I_f$ gives the same shape. Do it for several loads and you get the famous family:

![V-curves of a synchronous motor](fig:em9-v-curves)

```definition
**V-curve:** armature current against field current at constant load. The **lowest point** of each V is at **unity power factor**. To the left the motor is under-excited (lagging pf); to the right, over-excited (leading pf).
- Joining the lowest points of curves for different loads gives the **unity-pf line**. It leans to the **right**: a bigger load needs a little more field current for unity pf.
- Plotting **power factor** against field current gives **inverted-V curves**, with the peak (pf = 1) at the same field current.
```

**Why the unity-pf line leans right.** At unity pf, $E\cos\delta = V$ and $E\sin\delta = PX_s/V$. These are the two legs of a right triangle with $E$ as its long side, so $E_{upf} = \sqrt{V^2 + (PX_s/V)^2}$. A bigger $P$ makes the second leg longer, so $E$, and the field current, must be larger. (In example 3: $\sqrt{1 + 0.25} = 1.118$.)

**Why each V stops on the left.** Lowering the field makes $\delta$ larger, since $E\sin\delta$ is fixed. When $\delta$ reaches 90°, $E = PX_s/V$ (0.5 in example 3) and the motor is at its stability limit; any less field and it pulls out of step. So every V-curve ends on the left at a **stability limit**, and a bigger load ends further right.

**Why each V is higher for more load.** The fixed working part $P/V$ is larger, so the whole curve sits higher, and the lowest point (the working current alone) is higher too.

```watchout
**A salient-pole motor at no load** (a GATE question): reduce its field current to zero and then increase it in the **reverse** direction. The motor keeps running on its **reluctance torque**, but it becomes more and more under-excited, so the armature current keeps **increasing**. When the reversed field grows too strong for the reluctance torque, the rotor **slips by one pole** (180° electrical). The reversed field now acts like normal excitation again, so the current **falls steeply**. Answer: **first increases, then decreases steeply**.
```

## The synchronous condenser

An **over-excited synchronous motor running with no mechanical load** draws a **leading current** and behaves like a large, adjustable capacitor. This is a **synchronous condenser** (synchronous compensator).

Why "nearly 90° leading"? With no shaft load, the only real power it takes is its own small losses, so the working part $I\cos\phi$ is tiny. Over-excited, the reactive part is large and leading. A large leading part with a tiny working part means a current almost 90° ahead of $V$: exactly what a capacitor draws.

![A synchronous condenser cancels part of a factory's lagging reactive power](fig:em9-condenser)

**Power-factor correction.** A factory full of induction motors draws lagging reactive power $Q = P\tan\phi$ (VAr). The grid must carry the current for it even though it does no work. A machine that **supplies** VAr locally cancels part of it. The real power $P$ is untouched; only the vertical side of the power triangle shrinks, so the total kVA, and the current in the lines, falls.

```remember
- It gives **smooth, continuous** control of reactive power: raise the field to supply more VAr, lower it to absorb VAr (when under-excited it acts like a reactor).
- Used at **receiving-end substations** to hold the voltage and improve the power factor of long lines.
- Unlike a capacitor bank, its output does **not** fall with the square of the voltage, and it adds inertia and short-circuit strength to the system.
```

```example Worked example 4: sizing a synchronous condenser
A factory takes $\given{800\ \text{kW}}$ at $\given{0.8\ \text{pf lagging}}$. A synchronous condenser is to raise the pf to $\given{0.95\ \text{lagging}}$. Find the leading kVAr it must supply (ignore its losses).
:::given $P = 800$ kW, $\cos\phi_1 = 0.8$, $\cos\phi_2 = 0.95$
:::find condenser kVAr
:::idea How much reactive power now, how much is allowed, and the machine gives the difference.
:::step Present reactive power $\fx{Q_1 = P\tan\phi_1}$; $\tan\phi_1 = 0.6 \div 0.8 = 0.75$
$800 \times 0.75 = 600$ kVAr
:::step Target $\fx{Q_2 = P\tan\phi_2}$; $\sin\phi_2 = \sqrt{1 - 0.9025} = 0.312$, so $\tan\phi_2 = 0.312 \div 0.95 = 0.329$
$800 \times 0.329 = 263$ kVAr
:::step Condenser supplies the difference
$600 - 263 = 337$ kVAr
:::answer $\ans{\approx 337\ \text{kVAr}}$ leading. Sense check: the kVA drawn falls from $800 \div 0.8 = 1000$ to $800 \div 0.95 = 842$, so the line current falls by about 16 %.
:::more **A neighbour with a well:** the factory needs 600 buckets, may take only 263 from the town: 337 come from next door.

**Wrong turns**
- 800(0.95 − 0.8).
- kVA difference: 1000 − 842 = 158.
- sin φ₂ = 0.05.

**Line current** falls to 84% ✓; loss to 71%.

**To unity:** 600: the last 263 bring only 5% less current: not worth it ✓: economy: best pf about 0.95.

**Condenser against capacitor bank**

| | synchronous condenser | capacitors |
|---|---|---|
| control | smooth, both signs | steps |
| in a dip | holds up | falls with V² |
| loss | 3% | 0.3% |
| short-circuit help | yes | no |

✓.

**Its own loss** of 10 kW: real sums add it to P.

**Today** they come back: wind and solar parks need inertia ✓.

**Capacitor for 337 kVAr at 11 kV:** 8.9 µF per phase in star ✓.
:::remember **Q_c = P(tan φ₁ − tan φ₂).**
```

```example Worked example 5: a synchronous motor that also corrects the pf
A factory takes $\given{600\ \text{kW}}$ at $\given{0.75\ \text{pf lagging}}$. A new $\given{200\ \text{kW}}$ synchronous motor (losses ignored) is added, and its field is set so that the whole factory works at $\given{0.95\ \text{pf lagging}}$. Find the kVAr the motor must supply and its own power factor.
:::given old load 600 kW at 0.75 lag; motor 200 kW; target 0.95 lag
:::find motor kVAr and pf
:::idea The motor also adds real power. So work out the total kW first, then the allowed kVAr.
:::step Old reactive power; $\tan\phi = \sqrt{1 - 0.5625} \div 0.75 = 0.661 \div 0.75 = 0.882$
$600 \times 0.882 = 529$ kVAr
:::step New total real power
$600 + 200 = 800$ kW
:::step Allowed total reactive power at 0.95 ($\tan\phi = 0.329$)
$800 \times 0.329 = 263$ kVAr
:::step Motor must supply (leading)
$529 - 263 = 266$ kVAr
:::step Motor kVA $= \sqrt{200^2 + 266^2}$
$\sqrt{40000 + 70756} = \sqrt{110756} = 333$ kVA
:::step Motor pf
$200 \div 333 = 0.60$ leading
:::answer $\ans{266\ \text{kVAr},\ \text{pf} \approx 0.6\ \text{leading}}$. One machine does useful work and corrects the pf at the same time; it must be rated for 333 kVA, not 200.
:::more **A new worker who also cleans up after the others.**

**Wrong turns**
- 600 kW at 0.95 taken: 197.
- 529 − 263.
- pf of the motor lagging.

**Finish:** allowed 800 · 0.329 = 263; supplies 529 − 263 = 266 kVAr; pf = 200/333 = 0.6 leading ✓.

**What if an induction motor (0.85 lagging) were added?** Q = 529 + 124 = 653: pf 0.77: network pays ✓: the comparison sells the synchronous motor.

**Total S:** 842 kVA, before 800: 200 kW more load with only 5% more current! ✓ beautiful.

**Size of the motor:** 333 kVA: 1.67 times as for unity.

**Where?** Compressors, big fans, ball mills: run for days without starting.

**Quick test:** Q balance: +529 − 266 = 263 ✓; 263/800 = tan 18.2°.

**Same path** as example 4, but P changes: the only new thought.
:::remember **An overexcited motor works and corrects.**
```

## Connecting a generator to the grid: synchronising

Everything so far assumed the machine is already on the grid. How does it get there? Picture a moving train and a person who wants to jump on. The person must run at the same speed, in the same direction, and jump at the right moment. Any mismatch and there is a crash. Joining a generator to the grid is the same.

When the breaker closes, the incoming generator's voltage and the grid's voltage are joined together through only the small reactance of the machine. If the two voltages are not equal at that instant, their **difference** acts across that small reactance and drives a huge current. That current makes a violent jerk of torque that can bend the shaft and trip the protection. So we must make the difference zero before closing. Each condition below removes one way the difference can appear:

1. **Equal voltage (rms).** If the sizes differ, there is a difference even when they are in step. It drives a large reactive current at the instant of closing.
2. **Equal frequency.** If the frequencies differ, one voltage slowly turns past the other. Even if they are in step at one moment, they drift apart the next.
3. **Same phase sequence (R-Y-B on both sides).** If two phases are swapped, the R phases may match but the Y and B phases are 120° apart. Some difference is always there. This is a wiring check, done once.
4. **In phase at the instant of closing.** Equal size and equal frequency are not enough if one voltage is still, say, 20° behind the other.

**How big is the difference for a small angle?** Two voltages of equal size $V$, an angle $\theta$ apart, form an isosceles triangle with the difference as its third side. Split that triangle into two right triangles: each half of the third side is $V\sin(\theta/2)$. So the difference is $2V\sin(\theta/2)$. At $\theta = 0$ it is zero; at $\theta = 180°$ it is $2V$, twice the full voltage.

```example Worked example 6: closing the breaker 10° out of phase
An $\given{11\ \text{kV}}$ generator, with voltage and frequency already matched, is switched on while it is still $\given{10°}$ out of phase with the grid. The reactance in the path at that first instant is $\given{2\ \Omega}$ per phase. Find the current that rushes in.
:::given $V_L = 11$ kV, $\theta = 10°$, $X = 2\ \Omega$
:::find the inrush current
:::idea Equal voltages, but 10° apart: the small gap between the tips meets only the machine's small reactance.
:::step Phase voltage
$11000 \div 1.732 = 6351$ V
:::step Difference $\fx{= 2V\sin(\theta/2)}$, with $\sin5° = 0.0872$
$2 \times 6351 \times 0.0872 = 1107.6$ V
:::step Current $\fx{= \text{difference}/X}$
$1107.6 \div 2 = 553.8$ A
:::answer $\ans{\approx 554\ \text{A}}$ in each phase, at the instant of closing, from a mistake of only 10°. Sense check: 10° is small, so the difference is only about 17 % of $V$, yet across a small reactance it still drives hundreds of amperes.
:::more **Two gears brought together with the teeth not quite matching:** a crunch.

**Wrong turns**
- 6351 · 10/360.
- X_s in place of X″: too small current ✓: first instant: sub-transient.
- 11,000 V.

**Finish:** 1107.6/2 = 554 A ✓; for a 20 MVA machine (1050 A) half the rated current: bearable. At 60°: gap = full voltage: 3176 A; at 180°: double the short circuit: shaft breaks ✓.

**What kind of current?** Nearly along V: active: a torque shock that pulls into step ✓; with a voltage difference: reactive: harmless for the shaft.

**Allowed:** 5 to 10°, 0.1 Hz, 5% voltage ✓.

**Four conditions:** voltage, frequency, phase order, phase position ✓: only the order must never be wrong.

**Best moment:** slightly fast: machine takes load at once, no reverse power trip ✓.
:::remember **2V sin(θ/2)/X. Close at 0°.**
```

### The dark-lamp method

Before modern instruments, engineers watched three lamps. In the **dark-lamp method**, one lamp is connected across each pole of the open breaker: R of the machine to R of the bus, Y to Y, B to B.

![The dark-lamp method: one lamp across each pole of the open breaker; each lamp sees the difference between the machine voltage and the bus voltage](fig:em9-sync-lamps)

Each lamp sees exactly the **difference** voltage $2V\sin(\theta/2)$ found above. If the frequencies differ a little, the machine's voltage turns slowly past the bus voltage, so $\theta$ goes round from 0° to 360° again and again. The lamps then go dark (at $\theta = 0$), bright (at $\theta = 180°$), dark again, and so on. They flicker once for every turn of $\theta$, so the flicker rate equals the **frequency difference**.

- **All three lamps dark and bright together:** the phase sequence is right. Adjust the speed until they flicker very slowly, and close the breaker in the **middle of the dark period**.
- **The lamps go dark one after another** (like a rotating light): the **phase sequence is wrong**. Swap two leads of the machine before going further.

In the **bright-lamp** (two-bright-one-dark) method, one lamp is connected straight across and two are cross-connected. The moment to close is when the straight lamp is dark and the other two are equally bright. Many prefer it because a lamp looks dark over a range of small voltages, so "dark" is not an exact moment, while two equally bright lamps are easy to judge.

```example Worked example 7: how fast do the lamps flicker?
The grid is at $\given{50.0\ \text{Hz}}$ and the incoming machine is running at $\given{50.25\ \text{Hz}}$. How often do the lamps go dark?
:::given $f_{grid} = 50.0$ Hz, $f_{gen} = 50.25$ Hz
:::find the time from one dark moment to the next
:::idea The faster machine overtakes the grid. Each overtaking is one bright and dark round of the lamps.
:::step The machine voltage gains on the bus voltage by the frequency difference
$50.25 - 50.0 = 0.25$ turns per second
:::step One dark moment per turn, so time between dark moments
$1 \div 0.25 = 4$ s
:::answer $\ans{\text{once every 4 seconds}}$. Slow enough to close by hand. A difference of 2 Hz would give 2 dark moments every second: far too fast to catch.
:::more **Two runners on a round track:** the faster one passes at regular times.

**Wrong turns**
- 0.25 s.
- 2 s: "two dark per round".
- 4 per second.

**Rule:** lamp frequency = difference ✓.

**Two connections:** all dark: close in the dark; two bright, one dark: light runs around: tells who is faster ✓: MCQ.

**Lamp voltage:** up to 2V_ph: two lamps in series.

**Speed:** 4 poles: 1507.5 rpm: 7.5 rpm too fast.

**Synchroscope:** one turn in 4 s in the direction "fast": close just before 12 o'clock ✓, since the breaker needs 0.1 s: at 90° per second: 9° early.

**After closing:** the machine is locked to 50.0; its surplus steam gives a little power ✓.

**Beat** as in music: two almost equal tones: 0.25 Hz.
:::remember **1/Δf seconds.**
```

**The synchroscope.** Today a **synchroscope** does the lamps' job better. Its pointer turns at the frequency difference: one way ("fast") if the machine is fast, the other way ("slow") if it is slow, and it points straight up ("12 o'clock") when the two voltages are in phase. Voltmeters on both sides check that the voltages are equal.

```remember
**Conditions for synchronising:**
1. Equal **voltage** (rms).
2. Equal **frequency**.
3. Same **phase sequence**.
4. Voltages **in phase** at the instant the breaker closes.
The machine ratings do **not** need to be equal.

**Instruments:** voltmeters, frequency meters and a **synchroscope**, or the older **three-lamp method** (dark-lamp or bright-lamp). In the dark-lamp method, all three lamps go dark together when the voltages are in phase; if they flicker one after another, the **phase sequence is wrong**. The lamps flicker at the **difference** of the two frequencies.
```

In practice the incoming machine is run **very slightly faster** than the grid (synchroscope pointer turning slowly in the "fast" direction). Then, once connected, it picks up a little load at once, instead of being driven by the grid as a motor. After that, its share of the load is set by the two knobs, as the next section shows.

## Sharing load between parallel machines

When several generators feed the same grid, who carries how much? The answer follows from the two knobs.

- **Real power** comes from the turbines, so each machine's share is set by its **governor**. A governor opens the steam valve when the speed (frequency) falls. Its **droop** says how much the frequency must fall for it to go from no load to full load: 4 % droop means a 4 % fall (2 Hz at 50 Hz) moves it through its whole rating.
- When the grid frequency dips, every governor opens a little. All machines see the **same** frequency fall, so each picks up (its rating) × (frequency fall ÷ its droop). A machine with **less droop** reacts more strongly and takes a bigger share.
- **Reactive power** comes from the fields, so its share is set by the **excitation**, exactly as in this lesson.

```remember
- To change the **real power** a machine carries → change its **prime mover** input (the governor setting).
- To change its **reactive power** share → change its **excitation**.
- Machines share real power according to their **governor droop**: the less droop, the bigger the share of any load change.
```

```example Worked example 8: governor droop
A $\given{100\ \text{MW}}$ generator has a governor droop of $\given{4\ \%}$, and a $\given{200\ \text{MW}}$ generator has $\given{5\ \%}$. The grid frequency falls from $\given{50}$ to $\given{49.8\ \text{Hz}}$. How much extra power does each pick up?
:::given 100 MW at 4 %, 200 MW at 5 %, $\Delta f = 0.2$ Hz
:::find $\Delta P$ for each
:::idea Droop says at how much frequency drop the machine gives its full rating. So take the share of it.
:::step Frequency change as a fraction of rated
$0.2 \div 50 = 0.004$
:::step Machine 1: fraction of its rating picked up
$0.004 \div 0.04 = 0.1$
:::step Times its rating
$0.1 \times 100 = 10$ MW
:::step Machine 2: fraction of its rating
$0.004 \div 0.05 = 0.08$
:::step Times its rating
$0.08 \times 200 = 16$ MW
:::answer $\ans{10\ \text{MW and}\ 16\ \text{MW}}$, 26 MW in all. Per MW of rating, the 4 % machine responds more (10 % against 8 %).
:::more **Two porters with different muscles:** at the same call each lifts his share.

**Wrong turns**
- 0.2/4%.
- 5% machine more eager: the smaller droop is stiffer ✓.
- Rating forgotten: 0.1 and 0.08.

**As stiffness:** 100/(0.04 · 50) = 50 MW/Hz; 200/2.5 = 80 MW/Hz: together 130 MW/Hz: · 0.2 = 26 ✓: this way is quicker.

**Backward:** load rises by 39 MW: Δf = 39/130 = 0.3 Hz ✓: the more frequent question.

**Fair sharing** in proportion to rating: equal droops ✓.

**Zero droop** on two machines: they fight ✓: not allowed.

**Who brings 50 Hz back?** Secondary control: moves the lines up: some minutes later ✓: load frequency chapter.

**On an infinite bus:** frequency fixed: moving the line up = more MW.

**Generator already at full load** cannot help: spinning reserve.
:::remember **ΔP = (Δf/f)/droop × rating.**
```

## Hunting

![A sudden load change makes the rotor swing about its new angle](fig:em9-hunting)

When the load on a synchronous machine changes suddenly, the rotor must move to a new load angle. But the rotor is a heavy **flywheel**, and the magnetic pull between rotor and stator poles acts like a **spring** (its stiffness is the synchronising power coefficient $dP/d\delta$ from lesson 1). A mass on a spring, given a sudden push, does not just move to its new place: it **overshoots**, swings back, overshoots again, and oscillates about the new position. The rotor does the same about its new angle $\delta_2$. This is **hunting**. It also happens with a fluctuating load, such as a compressor or a rolling mill, and after faults.

Hunting is harmful: the swinging rotor makes the current and power swing too, stresses the shaft, and if a swing carries $\delta$ past the limit, the machine can fall out of step.

**Why damper bars stop it.** While the rotor runs steadily at synchronous speed, it turns exactly with the stator field, so the damper bars see no change of flux: no current flows in them and they do nothing. During a swing, the rotor runs a little faster or slower than the field. Now the bars **slip** relative to the field, just like the cage of an induction motor. Currents are induced in them, and by Lenz's law these currents make a torque that **opposes the slip**: they pull the rotor back towards synchronous speed. The energy of the swing is used up as $I^2R$ heat in the bars, that is, as **copper loss in the rotor**. That is what damps the oscillation.

```remember
- **Hunting** = oscillation of the rotor about its steady load angle after a disturbance (rotor inertia + magnetic "spring").
- It is damped mainly by the **damper (amortisseur) bars**. When the rotor swings, it moves relative to the stator field, so currents are induced in the damper bars. Those currents make an induction-motor-like torque that **opposes the swing**, and the swing energy is lost as **copper loss in the rotor bars**.
- At steady synchronous speed the damper bars carry no current.
- The same damper bars are used for **starting** a synchronous motor.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- On an infinite bus, the field current changes **reactive power, current, pf and $\delta$**, but **not real power**.
- Over-excited generator: lagging pf, supplies VAr. Over-excited motor: **leading** pf, $E > V$.
- Raising field at constant load: $\delta$ falls ($E\sin\delta$ fixed).
- $I\cos\phi$ constant at constant load: $I_2 = I_1\cos\phi_1/\cos\phi_2$.
- V-curve minimum = **unity pf**. Inverted V for pf. Unity-pf line leans right with load.
- Synchronous condenser = over-excited motor on no load (looks like a capacitor).
- Synchronising: equal **V**, equal **f**, same **phase sequence**, **in phase**. Rating need not match. Instruments: voltmeter + **synchroscope** (or dark lamps).
- Real power share ← governor; reactive share ← excitation.
- Hunting is damped by **damper bars** (copper loss in the rotor).
```

```watchout
- Do not mix motor and generator conventions: over-excited **generator** = lagging current; over-excited **motor** = leading current. Both are giving out VAr.
- Unity pf gives the **least** current for a given load, not zero current.
- A wattmeter or a stroboscope is not needed for synchronising; voltmeters and a synchroscope are.
```

**Typical GATE-style question:** *"If the excitation of an alternator on infinite bus-bars is changed, which quantity alters?"* The answer is the **reactive power (and the power factor and current)**, not the real power.
