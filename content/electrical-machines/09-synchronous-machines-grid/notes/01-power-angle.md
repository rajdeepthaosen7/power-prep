## Connected to the grid: the infinite bus

A generator in a power station never works alone. It is tied to the grid, where hundreds of other generators hold the voltage and the frequency. Compared with one machine, the grid is so big that nothing the machine does can change the grid's voltage or frequency. Think of one person jumping on a large ship: the ship does not tilt. We call such a supply an **infinite bus**.

```definition
**Infinite bus:** a supply so large that its voltage $V$ (volts, per phase) and its frequency $f$ (hertz, 50 Hz in India) stay fixed, whatever one machine connected to it does.
```

This changes how you must think about the machine. On its own, an alternator's speed sets the frequency: turn it faster and $f$ goes up. On the grid, the **frequency is fixed** and the grid itself holds the rotor at synchronous speed. Synchronous speed is $N_s = 120f/P$ rpm, where $P$ is the number of poles (only in speed and angle rules like this one; everywhere else in this chapter $P$ means real power); for 50 Hz and 4 poles, $N_s = 120\times50/4 = 1500$ rpm.

So what happens when the turbine pushes harder? The machine cannot speed up, because the grid holds it. Instead, its rotor **moves a little ahead** of where it was, and more power flows out. That small shift is the **load angle**, and this whole lesson is built on it. (How a machine is joined to the grid safely in the first place, synchronising, is in the next lesson.)

## The load angle

Once on the grid, the machine has two sets of magnetic poles turning at the same speed. The **rotor poles** are made by the DC field current. The **stator poles** are made by the three-phase stator currents, which make a field that turns at synchronous speed, locked to the grid. The two sets of poles are like two magnets that pull on each other. Think of them as joined by a rubber band.

- **No load:** the band is slack. The rotor poles sit right in line with the stator poles.
- **The turbine pushes the rotor forward** (generator): the rotor moves a little **ahead**. The band stretches and pulls back on the rotor. That backward pull is the electrical load the generator carries; the energy goes out to the grid.
- **A shaft load holds the rotor back** (motor): the rotor falls a little **behind**. The band now pulls the rotor forward, and power flows in from the grid.

The stretch of the band is measured by an angle. In the phasor diagram the rotor poles are represented by the **excitation emf** $E$ (the voltage the field induces in one stator phase, volts), and the grid side by the terminal voltage $V$.

```definition
**Load (torque, power) angle $\delta$:** the angle between the excitation emf $E$ (which belongs to the rotor poles) and the terminal voltage $V$ (which belongs to the stator field, locked to the grid). It is the angle between the rotor poles and the stator poles.
- In a **generator**, the rotor runs **ahead**: $E$ **leads** $V$.
- In a **motor**, the rotor falls **behind**: $E$ **lags** $V$.
Electrical angle $= \dfrac{P}{2}\times$ mechanical angle.
```

**Why "electrical = (P/2) × mechanical"?** As the rotor turns past one N pole and one S pole, the voltage in a coil goes through one full cycle, which is 360° electrical. A machine with $P$ poles has $P/2$ such N-S pairs round its circle. So one mechanical turn (360° mechanical) gives $P/2$ full cycles ($P/2 \times 360°$ electrical). Every mechanical degree is worth $P/2$ electrical degrees. For a 2-pole machine the two angles are equal.

## The power–angle equation

Now we find how much power flows for a given $\delta$. We use one phase of a **cylindrical-rotor** machine (a smooth, round rotor), and we neglect the armature resistance $R_a$, which is tiny in big machines. $X_s$ is the **synchronous reactance** (ohms per phase): the reactance of the stator winding together with the effect of armature reaction.

**Step 1: the voltage equation.** Inside the generator, the field makes $E$. On the way to the terminals, the current $I$ (amperes) flows through $X_s$ and loses a drop $jX_sI$. So
$$\mathbf E = \mathbf V + jX_s\mathbf I$$
The "$j$" means the drop $X_sI$ is turned 90° **ahead** of $I$, as in any inductor.

**Step 2: draw it.** Put $V$ along the horizontal. Draw $I$ lagging $V$ by the power-factor angle $\phi$. From the tip of $V$, draw $jX_sI$ at 90° to $I$. The arrow from the origin to its end is $E$, at angle $\delta$ above $V$.

![Phasor diagram of a generator: the height of E's tip gives P and the orange piece gives Q](fig:em9-pdelta-phasor)

**Step 3: read the height of E's tip in two ways.** Drop a line from the tip of $E$ straight down to the horizontal (green, dashed).
- Seen from the origin: the height of a line of length $E$ at angle $\delta$ is $E\sin\delta$.
- Seen from the tip of $V$: the height is the vertical part of $jX_sI$. Since $jX_sI$ is at 90° to $I$, and $I$ is at $\phi$ below the horizontal, $jX_sI$ is at $\phi$ from the **vertical**. So its vertical part is $X_sI\cos\phi$.

Both are the same height:
$$E\sin\delta = X_sI\cos\phi \quad\Rightarrow\quad I\cos\phi = \frac{E\sin\delta}{X_s}$$

**Step 4: power.** Real power per phase is $P = VI\cos\phi$. Put in $I\cos\phi$ from step 3:
$$P = V\cdot\frac{E\sin\delta}{X_s} = \frac{EV}{X_s}\sin\delta$$

**Step 5: reactive power, from the orange piece.** The horizontal distance from the tip of $V$ to the foot of the green line is $E\cos\delta - V$ (the horizontal reach of $E$, less the length of $V$). It is also the horizontal part of $jX_sI$, which is $X_sI\sin\phi$. So $I\sin\phi = (E\cos\delta - V)/X_s$, and the reactive power $Q = VI\sin\phi$ is
$$Q = V\cdot\frac{E\cos\delta - V}{X_s} = \frac{EV\cos\delta - V^2}{X_s}$$

```formula
Cylindrical rotor, per phase, $R_a$ neglected:
$$\fx{P = \frac{EV}{X_s}\sin\delta} \qquad \fx{Q = \frac{EV\cos\delta - V^2}{X_s}}$$
$Q$ is the reactive power the generator **sends out** (positive when $E\cos\delta > V$).
For the whole 3-phase machine: multiply by 3, or use line values directly: $P = \dfrac{E_LV_L}{X_s}\sin\delta$.
```

**Why line values need no 3.** $E_L = \sqrt3E$ and $V_L = \sqrt3V$, so $E_LV_L = 3EV$. The 3 is already inside the line values. Using line values **and** multiplying by 3 counts it twice.

```example Worked example 1: E and δ from a known load (checks both formulas)
A generator on an infinite bus ($\given{V = 1.0\ \text{pu}}$) delivers $\given{I = 1.0\ \text{pu}}$ at $\given{0.8\ \text{pf lagging}}$. Its $\given{X_s = 1.2\ \text{pu}}$. Find $E$ and $\delta$, then check $P$ and $Q$ with the new formulas. (pu = per unit: each quantity as a fraction of its base value.)
:::given $V = 1$, $I = 1$ at $\cos\phi = 0.8$ lag, $X_s = 1.2$
:::find $E$, $\delta$
:::idea Add the drop to V as arrows. The angle between E and V is what carries the power.
:::step $\sin\phi$ for pf 0.8 (3-4-5 triangle)
$0.6$
:::step Current as parts $I\cos\phi$ and $I\sin\phi$ (lagging, so below $V$)
$\mathbf I = 0.8 - j0.6$
:::step $jX_s\mathbf I = j1.2 \times (0.8 - j0.6)$
$j0.96 + 0.72$
:::step $\fx{\mathbf E = \mathbf V + jX_s\mathbf I}$
$1 + 0.72 + j0.96 = 1.72 + j0.96$
:::step $|E| = \sqrt{1.72^2 + 0.96^2}$
$\sqrt{2.958 + 0.922} = \sqrt{3.880} = 1.970$ pu
:::step $\delta = \tan^{-1}(0.96/1.72)$
$\tan^{-1}(0.558) = 29.2°$
:::step Check $P = EV\sin\delta/X_s$, with $\sin29.2° = 0.488$
$1.970 \times 1 \times 0.488 \div 1.2 = 0.80$ pu
:::step Check $Q = (EV\cos\delta - V^2)/X_s$, with $\cos29.2° = 0.873$
$(1.970 \times 0.873 - 1) \div 1.2 = 0.720 \div 1.2 = 0.60$ pu
:::answer $\ans{E = 1.97\ \text{pu},\ \delta = 29.2°}$. Both checks agree with the load: $P = VI\cos\phi = 0.8$ and $Q = VI\sin\phi = 0.6$.
:::more **Two boats tied by a rubber band:** the pull depends on how far one is ahead (δ), not on who is the bigger boat.

**Wrong turns**
- 1 + 1.2 = 2.2: sizes added.
- + j0.6 for lagging.
- δ = 36.9°: that is φ ✓: different angles.

**Finish:** 1.72 + j0.96: E = 1.97, δ = 29.2° ✓; P = 1.97 · 0.487/1.2 = 0.8; Q = (1.72 − 1)/1.2 = 0.6 ✓.

**Look at E's two parts:** height 0.96 = P · X; surplus 0.72 = Q · X ✓: so without any formula: P = 0.96/1.2, Q = 0.72/1.2.

**Stability reserve:** P_max = 1.64: twice the load.

**If the turbine gives more steam:** height grows, tip moves on a circle of radius 1.97: Q falls ✓; if the field is raised: height stays, tip moves to the right: Q grows. Two knobs, two directions: the whole chapter in one picture.
:::remember **P = EV sin δ/X.** Two ways, one answer.
```

## Maximum power and the steady-state stability limit

Plot $P = \dfrac{EV}{X_s}\sin\delta$ against $\delta$, with $E$ and $V$ fixed. It is a sine curve, highest at $\delta = 90°$, where $\sin\delta = 1$.

![Power against load angle: (a) cylindrical rotor, (b) salient pole](fig:em9-power-angle)

```formula
$$P_{max} = \frac{EV}{X_s}\quad\text{at}\ \delta = 90°\qquad(\text{the steady-state stability limit})$$
```

**Why is the left half stable and the right half not?** Suppose the machine is working at $\delta = 30°$ and the turbine gives a little more power. The rotor moves ahead, $\delta$ grows, and on the **rising** part of the curve the electrical output also grows. Soon the output matches the new turbine input and the rotor stops moving ahead. It is like a ball at the bottom of a bowl: pushed, it comes back. Now suppose the machine is past 90°. A small push ahead makes $\delta$ grow, but here the curve **falls**, so the output becomes *less*. The extra turbine power has nowhere to go, the rotor runs further ahead, and the machine **falls out of step** (loses synchronism). That is a ball on top of a hill.

So the dividing line is the top of the curve. The steepness of the curve, $dP/d\delta = \dfrac{EV}{X_s}\cos\delta$, is called the **synchronising power coefficient**. It is the stiffness of the rubber band: how hard the band pulls back for each extra degree. It is large at small $\delta$, falls as $\delta$ grows, and is **zero at 90°**, where the band can give no more pull. For example, with $P_{max} = 1$ pu the stiffness is $\cos30° = 0.87$ pu per radian at 30° but only $\cos60° = 0.5$ at 60°: a heavily loaded machine is held more loosely and swings further when disturbed. Real machines run at about $\delta$ = 20° to 35° to keep a safe margin.

```remember
To raise $P_{max}$ (more stability margin): raise $E$ (more field current), raise $V$, or reduce $X$. This is why a machine is less stable when **under-excited** (small $E$), and why high-SCR (low $X_s$) machines are more stable.
```

```example Worked example 2: maximum output of an alternator
A $\given{6.6\ \text{kV}}$, 3-phase alternator on an infinite bus has $\given{X_s = 8\ \Omega}$ per phase. Its excitation gives $\given{E = 8\ \text{kV}}$ (line). Find the maximum power it can deliver at this excitation, and the power at $\given{\delta = 30°}$.
:::given $V_L = 6.6$ kV, $E_L = 8$ kV, $X_s = 8\ \Omega$
:::find $P_{max}$; $P$ at 30°
:::idea The most it can give is at 90°. With line kV the three phases are already in.
:::step With line values: $\fx{P_{max} = E_LV_L/X_s}$
$8 \times 6.6 \div 8$
:::step Units: kV × kV ÷ Ω gives MW
$6.6$ MW
:::step At 30°: $\fx{P = P_{max}\sin\delta}$
$6.6 \times 0.5 = 3.3$ MW
:::answer $\ans{P_{max} = 6.6\ \text{MW}}$ at $\delta = 90°$, and 3.3 MW at 30°. Trap: line values multiplied by 3 again would give 19.8 MW, which is wrong.
:::more **The strongest pull the rubber band can stand.**

**Wrong turns**
- 3 · 6.6: line values already hold the 3 ✓: (E/√3)(V/√3)/X · 3.
- 8 · 6.6/8 in kW.
- At 30° half of the angle: 90/3: a third of the power: sine! ✓

**Compare the rating:** if I = 300 A: 3.4 MVA: P_max about twice.

**Reactive power at 30°:** (8 · 6.6 · 0.866 − 43.56)/8 = 0.27 MVAr ✓: just above zero: pf ≈ 1.

**At 90°:** Q = −V²/X = −5.4 MVAr: takes much: current high: nobody runs there ✓.

**To raise P_max:** more field (E), smaller X (parallel lines), higher V ✓.

**A line in between of 4 Ω:** 8 · 6.6/12 = 4.4 MW.

**After losing step:** poles slip: current pulses, breaker must open.

**Practical limit:** δ about 30 to 35°: factor 2 in hand.
:::remember **kV·kV/Ω = MW. Never × 3 again.**
```

```example Worked example 3: load angle and margin for a given output
A generator delivers $\given{0.5\ \text{pu}}$ power with $\given{E = 1.5\ \text{pu}}$, $\given{V = 1.0\ \text{pu}}$ and $\given{X_s = 1.5\ \text{pu}}$. Find $\delta$, the margin to the stability limit, and the reactive power.
:::given $P = 0.5$, $E = 1.5$, $V = 1$, $X_s = 1.5$
:::find $\delta$, $P_{max}$, $Q$
:::idea First the ceiling, then how high we are under it.
:::step $\fx{P_{max} = EV/X_s}$
$1.5 \times 1 \div 1.5 = 1.0$ pu
:::step $\fx{\sin\delta = P/P_{max}}$
$0.5 \div 1.0 = 0.5$
:::step $\delta$
$30°$
:::step $\fx{Q = (EV\cos\delta - V^2)/X_s}$, with $\cos30° = 0.866$
$(1.5 \times 0.866 - 1) \div 1.5 = 0.299 \div 1.5 = 0.20$ pu
:::answer $\ans{\delta = 30°}$; the machine can take twice its present load before it pulls out. $Q = +0.2$ pu: it also sends some reactive power out, because $E\cos\delta = 1.3 > V$.
:::more **How high under the ceiling do you stand?**

**Wrong turns**
- sin δ = 0.5/1.5.
- δ = 150°: the second solution: behind the peak: unstable ✓.
- Q with sin.

**Margin** 0.5 pu = 100% of the load.

**Stiffness:** P_max cos δ = 0.866 pu per radian ✓: = 0.015 per degree: "synchronising power": at 90° zero: no force that brings it back.

**Current:** √(0.5² + 0.2²) = 0.54, pf 0.93 lagging ✓.

**With E = 1.0:** sin δ = 0.75: 48.6°, Q = −0.23: less field, larger angle, less margin ✓: under-excited running is risky.

**A sudden load up to?** Equal-area: more than 0.5 but less than 1.0 ✓ next chapter.

**In mechanical degrees** for 4 poles: 15° ✓: visible with a stroboscope on the shaft.

**Units:** with pu no √3, no 3 ✓: turn to pu early.
:::remember **sin δ = P/P_max. 30° = half load.**
```

## Generator or motor: the sign of δ

The same equation covers both actions. Look at the two phasor diagrams below.

![Phasors of a generator and a motor on the grid](fig:em9-gen-motor)

- **Generator:** $E$ leads $V$, so $\delta$ is positive and $P = \dfrac{EV}{X_s}\sin\delta$ is positive: power flows **out** to the grid.
- **Motor:** $E$ lags $V$. Counting $\delta$ as negative, $\sin\delta$ is negative and $P$ comes out negative: power flows **in** from the grid. In practice we just say "$E$ lags $V$ by $\delta$" and treat $P$ as the power taken in.

The machine does not change. Only the direction of the shaft torque changes, and $\delta$ swings smoothly through zero from one side to the other. At $\delta = 0$ (no load, losses ignored) no power flows either way.

## Salient-pole machines: the reluctance power

Hydro generators and most synchronous motors have **salient poles**: poles that stick out from the rotor, with wide gaps between them. The air gap is short in line with a pole (the **d-axis**, or direct axis) and long between poles (the **q-axis**, or quadrature axis, 90° electrical away). Flux finds it easier to go along the d-axis, so the reactance on that axis is larger:

```definition
- $X_d$: **direct-axis synchronous reactance** (ohms), for flux along the pole centre. Short air gap, so it is the **larger** one.
- $X_q$: **quadrature-axis synchronous reactance** (ohms), for flux between the poles. Long air gap, so $X_q < X_d$. Typical: $X_d = 1.0$ pu, $X_q = 0.6$ pu.
- Cylindrical rotor: the gap is the same all round, so $X_d = X_q = X_s$.
```

**A new kind of pull.** Take away the field current completely. A piece of plain iron still lines up with a magnetic field, the way a nail turns towards a magnet. So the bare salient rotor is still pulled into line with the stator field. This pull, from the shape alone, is **reluctance torque**.

![Reluctance torque: the iron bar is pulled into line with the field, hardest at 45°, not at all at 0° and 90°](fig:em9-reluctance-idea)

Why is the pull a **$\sin2\delta$** shape? Iron has no N or S of its own, so it cannot tell one end of the field from the other. Turning the bar by 180° gives exactly the same situation. So the pull pattern must repeat every 180°, not every 360°. At 0° the bar is lined up (no pull). At 90° it is pulled equally both ways (no pull). Halfway, at 45°, the pull is the biggest. A curve that is zero at 0° and 90° and peaks at 45° is $\sin2\delta$.

**Deriving the power.** With two different reactances we cannot use one $X_s$. The trick (the **two-reaction** idea) is to split the current into two parts: $I_q$ in line with $E$ (on the q-axis) and $I_d$ at 90° to $E$ (on the d-axis). Each part sees its own reactance. In the phasor diagram we walk from $V$'s tip to $E$'s tip in two straight steps:

![Salient-pole phasor diagram: from V, step up by Xq Iq to E's line, then along it by Xd Id](fig:em9-salient-phasor)

Take $E$ along the horizontal and $V$ at angle $\delta$ below it. Then:
- **The upward step** (drop of $I_q$ in $X_q$) must cancel the height of $V$: $X_qI_q = V\sin\delta$, so $I_q = \dfrac{V\sin\delta}{X_q}$.
- **The step along $E$** (drop of $I_d$ in $X_d$) covers the rest of the length: $X_dI_d = E - V\cos\delta$, so $I_d = \dfrac{E - V\cos\delta}{X_d}$.

The power is the voltage times the part of the current in line with it, added for both axes. $V$'s part along the q-axis is $V\cos\delta$, and along the d-axis it is $V\sin\delta$, so
$$P = (V\cos\delta)\,I_q + (V\sin\delta)\,I_d = \frac{V^2\sin\delta\cos\delta}{X_q} + \frac{EV\sin\delta - V^2\sin\delta\cos\delta}{X_d}$$
Collect the $\sin\delta\cos\delta$ terms and use $\sin\delta\cos\delta = \tfrac12\sin2\delta$:

```formula
$$P = \frac{EV}{X_d}\sin\delta + \frac{V^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin2\delta$$
- First term: the **field (excitation)** power, as before.
- Second term: the **reluctance** power. It exists **even with no field current** ($E = 0$), because the salient poles like to line up with the stator field. It peaks at $\delta = 45°$.
- Total power peaks **below 90°**.
```

**Why the peak moves below 90°.** Find the slope of each part at $\delta = 90°$. The field term's slope is $\frac{EV}{X_d}\cos90° = 0$: it is flat at its top. The reluctance term's slope is $V^2\left(\frac1{X_q} - \frac1{X_d}\right)\cos180°$, which is **negative**: it is already falling, as panel (b) of the power-angle figure shows. Add them, and the total is already falling at 90°. So its top must have come earlier, somewhere between 45° and 90°.

```example Worked example 4: where is the peak of a salient-pole machine?
A salient-pole generator has $\given{E = 1.5}$, $\given{V = 1.0}$, $\given{X_d = 1.0}$, $\given{X_q = 0.6}$ (all pu). Find the load angle of maximum power and $P_{max}$.
:::given $E = 1.5$, $V = 1$, $X_d = 1$, $X_q = 0.6$
:::find $\delta$ at the peak, $P_{max}$
:::idea A salient rotor also pulls by its shape, with sin 2δ. That moves the peak below 90°.
:::step Field-term size $a = EV/X_d$
$1.5 \times 1 \div 1 = 1.5$
:::step Reluctance-term size $b = \frac{V^2}{2}(1/X_q - 1/X_d)$
$0.5 \times (1.667 - 1) = 0.333$
:::step So $P = 1.5\sin\delta + 0.333\sin2\delta$. Peak where the slope is zero
$1.5\cos\delta + 0.667\cos2\delta = 0$
:::step Use $\cos2\delta = 2\cos^2\delta - 1$; write $c = \cos\delta$
$1.333c^2 + 1.5c - 0.667 = 0$
:::step Quadratic formula, positive root: $c = \dfrac{-1.5 + \sqrt{1.5^2 + 4 \times 1.333 \times 0.667}}{2 \times 1.333}$
$\dfrac{-1.5 + \sqrt{2.25 + 3.556}}{2.667} = \dfrac{-1.5 + 2.410}{2.667} = 0.341$
:::step $\delta = \cos^{-1}(0.341)$
$70.1°$
:::step $P_{max} = 1.5\sin70.1° + 0.333\sin140.2°$
$1.5 \times 0.940 + 0.333 \times 0.640 = 1.410 + 0.213 = 1.62$ pu
:::answer $\ans{\delta \approx 70°,\ P_{max} \approx 1.62\ \text{pu}}$. Sense check: the peak is between 45° and 90°, and it is higher than the field term's 1.5 pu alone.
:::more **A rotor with ears is held twice:** by its magnet and by its shape.

**Wrong turns**
- 90°: smooth rotor.
- 45°: only reluctance.
- 1.5 + 0.333 = 1.83: the two peaks don't come at the same angle ✓.

**Finish:** 4 · 0.333 c² + 1.5 c − 0.667 = 0: c = 0.341: δ = 70.1°; P = 1.41 + 0.213 = 1.62 ✓.

**Without field (E = 0):** 0.333 pu at 45° ✓: runs on its shape: reluctance motor; keeps small loads if the field is lost.

**Stiffness at 0:** 1.5 + 0.667 = 2.17 against 1.5: salient machines sit firmer ✓.

**For low E** the peak moves further to 45°.

**Formula for the peak:** cos δ = [−a + √(a² + 32b²)]/(8b) with a = 1.5, b = 0.333: (−1.5 + 2.41)/2.67 = 0.341 ✓.

**MCQ:** "maximum power angle of a salient machine": less than 90° ✓.
:::remember **P = EV/X_d sin δ + V²/2(1/X_q − 1/X_d) sin 2δ.**
```

```watchout
The reluctance term needs $X_d \ne X_q$. In a **cylindrical** rotor, $X_d = X_q$, so the reluctance power is zero. A salient-pole motor can keep running at light load even if its field fails, using reluctance torque alone. This is the idea behind the **reluctance motor**.
```

## The synchronous motor

Feed the stator of the same machine from the grid, excite the rotor with DC, and it runs as a **synchronous motor**. The power equation is the same; only the direction of power flow changes.

For a motor the grid pushes the current **into** the machine, against $E$. So the grid voltage must cover $E$ plus the drop in $X_s$:

```formula
Per-phase equation of a **motor**:
$$\fx{\mathbf V = \mathbf E + jX_s\mathbf I}\quad\text{or}\quad \mathbf E = \mathbf V - jX_s\mathbf I$$
Power taken in: $P = \dfrac{EV}{X_s}\sin\delta$, with $E$ lagging $V$ by $\delta$.
```

### Why it is not self-starting

At standstill, switch on the stator. Its field starts turning at once at full synchronous speed (1500 rpm for 4 poles, 50 Hz). The heavy rotor is at rest.

![At standstill the rotor is pulled one way, then pushed the other way 10 ms later; damper bars in the pole faces are the cure](fig:em9-not-self-starting)

At one instant a stator S pole is just past the rotor's N pole and pulls it forward. But only half a cycle later (10 ms at 50 Hz), the stator field has turned 180°: now a stator N pole sits there and pushes the rotor's N pole **backwards**. The torque swings forward and back 50 times a second. The rotor is far too heavy to follow such fast pushes, so it only shivers. The **average torque is zero**, and the motor does not start.

### How it is started

The rotor needs some other way to get close to synchronous speed. Once it is close, the stator poles move past the rotor poles very slowly, the pull has time to act, and it locks the rotor into step.

- **Damper (amortisseur) winding.** Copper or brass bars are set in slots in the pole faces and joined at both ends by rings. This is a small **squirrel cage**, just as in an induction motor. At start the turning stator field cuts these bars and induces currents in them, and they drive the rotor up like an **induction motor**, to a little below synchronous speed. Then the DC field is switched on, and the rotor poles pull into step.
- During this start, the field winding is **shorted through a resistor**, not left open. The fast-turning stator field would otherwise induce a dangerously high voltage in its many turns.
- Other ways: a small **pony motor** on the same shaft brings it up to speed; or a **variable-frequency drive (VFD)** starts the stator frequency near zero and raises it slowly, so the rotor follows from standstill.

```watchout
**A cylindrical-rotor motor switched on with its field winding shorted on itself** (a GATE question): the shorted field winding acts like a cage and gives induction torque, so the motor **starts**. But it has no DC field and, being cylindrical, no reluctance torque, so nothing can pull it into step. It **runs below synchronous speed**, like an induction motor, and never synchronises.
```

### Effect of load on δ and current

Keep the field current fixed (so $E$ is fixed) and add shaft load. Since $V = E + jX_sI$ and the grid holds $V$, a bigger load can only be met by $E$ swinging further **behind** $V$.

![Motor at fixed excitation: more load swings E back along an arc; the current grows](fig:em9-motor-load)

The tip of $E$ moves along an arc (its length is fixed). As $\delta$ grows, the gap between the tips of $E$ and $V$ grows, and that gap is $X_sI$. So **the current rises with load**. The speed stays exactly synchronous all the time, right up to the pull-out point at $\delta = 90°$. If the load needs more than $P_{max}$, the motor pulls out of step and stops.

```example Worked example 5: the same motor at light and heavy load
A motor has $\given{V = 1.0}$, $\given{E = 1.2}$ (fixed field) and $\given{X_s = 0.8}$, all pu. Find $\delta$ and the current at a load of $\given{0.3\ \text{pu}}$ and at $\given{1.2\ \text{pu}}$.
:::given $V = 1$, $E = 1.2$, $X_s = 0.8$
:::find $\delta$ and $I$ at both loads
:::idea More load, larger angle, longer gap between the arrow tips, more current.
:::step $\fx{P_{max} = EV/X_s}$
$1.2 \times 1 \div 0.8 = 1.5$ pu
:::step Light load: $\sin\delta = 0.3 \div 1.5$
$0.2$, so $\delta = 11.5°$
:::step Gap between tips by the cosine rule, $\fx{|V - E| = \sqrt{V^2 + E^2 - 2VE\cos\delta}}$, with $\cos11.5° = 0.980$
$\sqrt{1 + 1.44 - 2.352} = \sqrt{0.088} = 0.297$
:::step $\fx{I = |V - E|/X_s}$
$0.297 \div 0.8 = 0.37$ pu
:::step Heavy load: $\sin\delta = 1.2 \div 1.5$
$0.8$, so $\delta = 53.1°$
:::step Gap, with $\cos53.1° = 0.6$
$\sqrt{1 + 1.44 - 1.44} = \sqrt{1.0} = 1.0$
:::step $I$
$1.0 \div 0.8 = 1.25$ pu
:::answer $\ans{\delta: 11.5° \to 53.1°;\ I: 0.37 \to 1.25\ \text{pu}}$. Notice in the figure: at light load the current **leads** ($E\cos\delta = 1.18 > V$), at heavy load it **lags** ($E\cos\delta = 0.72 < V$). At fixed field, adding load pulls the power factor towards lagging.
:::more **The heavier the cart, the more the rope stretches,** and the more the tug becomes sideways.

**Wrong turns**
- Current proportional to load: 4 times: it is 3.4 times ✓.
- Speed falls: never: only the angle ✓.
- 2.352 rounded too early: small differences: 0.088.

**By parts:** light: active 0.3; reactive (1 − 1.176)/0.8 = −0.22: leading; heavy: 1.2 and +0.35: lagging ✓: no cosine rule needed; pf 0.81 leading, 0.96 lagging.

**In between** a load with pf 1: E cos δ = 1: cos δ = 0.833: δ = 33.6°: P = 0.83 ✓.

**Pull-out** at 1.5: 25% above the heavy load: too little: raise the field.

**Compared with an induction motor:** speed falls a bit, pf gets better with load; here the pf moves from leading to lagging ✓ MCQ.

**A sudden step** makes the rotor swing around the new angle: damper bars calm it.
:::remember **I = |V − E|/X.** Under light load this motor even leads.
```

```example Worked example 6: motor at unity power factor
A star-connected cylindrical-rotor motor works from a $\given{3.3\ \text{kV}}$ grid with $\given{X_s = 5\ \Omega}$ per phase. It draws current at unity power factor with load angle $\given{20°}$. Find the power input.
:::given $V_L = 3.3$ kV, $X_s = 5\ \Omega$, upf, $\delta = 20°$
:::find $P$
:::idea At unity pf V, the drop and E make a right triangle. The angle δ gives the drop straight away.
:::step Phase voltage
$3300 \div 1.732 = 1905.3$ V
:::step At unity pf, $I$ is along $V$, so the drop $X_sI$ is at right angles to $V$. $V$, $X_sI$ and $E$ make a right triangle with $\delta$ opposite $X_sI$: $\fx{X_sI = V\tan\delta}$, with $\tan20° = 0.364$
$1905.3 \times 0.364 = 693.5$ V
:::step Current
$693.5 \div 5 = 138.7$ A
:::step $\fx{P = 3V_{ph}I\cos\phi}$ with $\cos\phi = 1$
$3 \times 1905.3 \times 138.7 = 792\,800$ W
:::answer $\ans{\approx 793\ \text{kW}}$. Check: $E = V/\cos20° = 2027.6$ V, and $3EV\sin\delta/X_s = 3 \times 2027.6 \times 1905.3 \times 0.342 \div 5 = 792.7$ kW ✓.
:::more **A right triangle:** V lies flat, the drop stands upright, E closes it.

**Wrong turns**
- V sin δ: 651.7: then the right angle would lie at E: that is minimum E ✓.
- 3.3 kV as phase.
- One phase: 0.264 MW.

**Finish:** I = 693.5/5 = 138.7 A; P = 3 · 1905.3 · 138.7 = 0.793 MW ✓.

**E** = V/cos 20° = 2027.6 V: larger than V, though pf = 1 ✓: "normal excitation" means E cos δ = V, not E = V: a fine MCQ.

**Direct formula:** P = V_L² tan δ/X = 10.89 · 0.364/5 = 0.793 ✓.

**Check with EV sin δ/X:** 3 · 2027.6 · 1905.3 · 0.342/5 = 0.793 ✓.

**At 45° and unity pf:** 2.18 MW.

**For a generator** at unity pf the same triangle, mirrored.

**R_a given?** Then the drop is tilted: complex numbers.
:::remember **IX = V tan δ.**
```

<!-- paper: 2025 -->
```example Worked example 7: load angle given in mechanical degrees
A $\given{6.6\ \text{kV}}$, $\given{6\text{-pole}}$, star-connected synchronous motor has $E = V$ and in phase at no load. Under load the $E$ phasor swings back by $\given{1.5°\ \text{mechanical}}$. With $\given{X_s = 4\ \Omega}$ per phase, find the armature current.
:::given $V_L = 6.6$ kV, $P = 6$, swing 1.5° mech, $X_s = 4\ \Omega$
:::find $I$
:::idea The angle on the shaft is not the electrical angle: each pole pair counts.
:::step Electrical angle $\fx{= (P/2) \times \text{mechanical}}$
$3 \times 1.5° = 4.5°$
:::step Phase voltage
$6600 \div 1.732 = 3810.5$ V
:::step $E$ and $V$ are equal, $4.5°$ apart. The gap between their tips (an isosceles triangle: split it into two right triangles, each half-gap is $V\sin(\delta/2)$): $\fx{|V - E| = 2V\sin(\delta/2)}$, with $\sin2.25° = 0.03926$
$2 \times 3810.5 \times 0.03926 = 299.2$ V
:::step $\fx{I = |V - E|/X_s}$
$299.2 \div 4 = 74.8$ A
:::answer $\ans{\approx 74.8\ \text{A}}$. The trap is forgetting to turn mechanical degrees into electrical: using 1.5° gives about one third of this.
:::more **A small step on the shaft is a large one for the poles:** three pole pairs, three times.

**Wrong turns**
- 1.5°: 24.9 A.
- 6 · 1.5 = 9°: poles instead of pairs ✓.
- 6600 V: line.

**Finish:** gap 2 · 3810.5 · sin 2.25° = 299.2 V; ÷ 4 = 74.8 A ✓.

**Small-angle way:** V · δ(rad) = 3810.5 · 0.0785 = 299.3 ✓ quicker.

**pf:** practically 1: with E = V, E cos δ is a hair below V: lagging by 2.25° ✓.

**Power:** √3 · 6600 · 74.8 = 855 kW.

**How is this angle seen?** Stroboscope lamp on the mains: marks on the shaft stand still and shift with the load ✓: a classic lab demonstration.

**For 2 poles:** 1.5° stays 1.5°.

**Hydro with 40 poles:** 1° mechanical = 20° electrical: shafts must be stiff.
:::remember **δ_e = P/2 · δ_m. Gap = 2V sin(δ/2).**
```

```remember
**Synchronous motor facts:**
- Runs **only at synchronous speed**. The speed does not change with load, right up to pull-out.
- **Not self-starting.** At standstill the stator field sweeps past the poles at full speed; the torque swings forward and back 50 times a second and averages zero.
- **Starting methods:** the **damper (amortisseur) winding** in the pole faces starts it as an **induction motor**, then the field is switched on near full speed to pull it into step. Or a small **pony motor**, or a **VFD** that raises the frequency from zero.
- More load at fixed field: $\delta$ grows, current grows, pf moves towards lagging.
- If the load exceeds $P_{max}$, the motor **pulls out of step** and stops.
- Its power factor can be **controlled by the field current**, which is its big advantage (next lesson). The same damper bars also damp **hunting** (next lesson).
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Infinite bus: $V$ and $f$ fixed.
- Generator: $E$ **leads** $V$. Motor: $E$ **lags** $V$. Angle between them = load (torque) angle = angle between rotor and stator poles.
- $P = (EV/X_s)\sin\delta$; $Q = (EV\cos\delta - V^2)/X_s$; $P_{max}$ at $\delta = 90°$ (cylindrical).
- With line values, $P = E_LV_L\sin\delta/X_s$: no extra 3.
- Electrical angle = $(P/2)$ × mechanical angle.
- Salient pole: reluctance power varies as $\sin2\delta$, peaks at **45°**; total peak below 90°; needs $X_d \ne X_q$.
- Synchronous motor: constant speed, **not self-starting**, started by **damper windings** as an induction motor.
```

```watchout
- Use **phase** voltages with per-phase $X_s$, or line voltages with no factor 3. Never both.
- Turn **mechanical** degrees into **electrical** before using $\sin\delta$.
- 45° is the peak of the **reluctance** term only; 90° is the peak of the **field** term.
```

**Typical GATE-style question:** *"In a salient pole synchronous motor, the reluctance torque is maximum when the load angle is…"* The answer is **45° electrical**, because the reluctance term goes as $\sin2\delta$.
