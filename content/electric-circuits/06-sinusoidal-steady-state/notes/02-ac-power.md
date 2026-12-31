## Why AC power needs a new idea

With DC, power is simple: $P = VI$. A 230 V DC heater taking 5 A uses 1150 W, every second the same.

With AC, voltage times current does **not** give the real power. The voltage and the current both rise and fall, and in most loads they are **not in step**. Part of the current just flows into an inductor or a capacitor and back again each cycle, like water sloshing in and out of a tank, doing no useful work. To understand this we first look at the power at each instant, then average it. **Power factor** will tell us how much of the current is really working.

Chapter 8 goes deeper into complex power; this lesson builds every idea you need for the exam from the ground up.

## Instantaneous power: multiply the two waves

Let a load have voltage and current (lesson 1)

$$v = V_m\cos(\omega t + \theta_v), \qquad i = I_m\cos(\omega t + \theta_i)$$

where $\theta_v$ and $\theta_i$ are their phase angles. The power at any instant is $p = v\,i$ (watts), exactly as in DC. So

$$p = V_mI_m\cos(\omega t + \theta_v)\cos(\omega t + \theta_i)$$

**The product-to-sum identity.** Write down two well-known expansions:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B, \qquad \cos(A - B) = \cos A\cos B + \sin A\sin B$$

Add them: the $\sin A\sin B$ terms cancel, leaving $\cos(A + B) + \cos(A - B) = 2\cos A\cos B$. So

$$\cos A\cos B = \tfrac12\big[\cos(A - B) + \cos(A + B)\big]$$

Put $A = \omega t + \theta_v$ and $B = \omega t + \theta_i$. Then $A - B = \theta_v - \theta_i$ (the $\omega t$ cancels!) and $A + B = 2\omega t + \theta_v + \theta_i$:

$$p = \frac{V_mI_m}{2}\cos(\theta_v - \theta_i) + \frac{V_mI_m}{2}\cos(2\omega t + \theta_v + \theta_i)$$

Look at the two terms:
1. The first term has **no $t$ in it**. It is a constant.
2. The second term is a wave at **twice** the supply frequency ($2\omega$). Over one cycle it is above zero as long as it is below, so its **average is zero**.

So the average power is just the first term. Call $\phi = \theta_v - \theta_i$, the angle by which the voltage leads the current. With rms values $V = V_m/\sqrt2$ and $I = I_m/\sqrt2$, we have $\dfrac{V_mI_m}{2} = \dfrac{V_m}{\sqrt2}\cdot\dfrac{I_m}{\sqrt2} = VI$.

```formula
$$p(t) = \frac{V_mI_m}{2}\cos(\theta_v - \theta_i) + \frac{V_mI_m}{2}\cos(2\omega t + \theta_v + \theta_i)$$
The second term averages to zero, so
$$P = \frac{V_mI_m}{2}\cos\phi = V_{rms}I_{rms}\cos\phi, \qquad \phi = \theta_v - \theta_i$$
```

![v, i and p = v·i for a lagging load: p swings at twice the frequency around its average P, and dips below zero for part of each cycle](fig:ec6-power-wave)

**What a negative $p$ means.** For a short time in each half cycle, $v$ and $i$ have opposite signs, so $p < 0$: the load is **sending energy back** to the source. That energy was stored in the load's magnetic field (or electric field) a moment earlier. It is like a child on a swing: you push, the swing stores energy, and part of it comes back to your hands on the return.

```example Power from the time functions
$v = 200\cos(\omega t + 30^\circ)$ V and $i = 10\cos(\omega t - 30^\circ)$ A.
:::given $\given{V_m = 200\ \text{V}},\ \given{\theta_v = 30^\circ}$; $\given{I_m = 10\ \text{A}},\ \given{\theta_i = -30^\circ}$
:::find Average power $\find{P}$, and the largest and smallest $p$
:::idea Power swings up and down twice in each cycle around its mean. The angle between voltage and current decides how large this mean is.
:::step $\phi = \theta_v - \theta_i$
$30^\circ - (-30^\circ) = 60^\circ$
:::step $\dfrac{V_mI_m}{2}$
$\dfrac{200\times10}{2} = 1000$
:::step $P = 1000\cos60^\circ$
$1000\times0.5 = 500\ \text{W}$
:::step $p = 500 + 1000\cos(2\omega t + 0^\circ)$; largest when the cosine is $+1$
$500 + 1000 = 1500\ \text{W}$
:::step Smallest when the cosine is $-1$
$500 - 1000 = -500\ \text{W}$
:::answer $\ans{P = 500\ \text{W}}$; $p$ swings between 1500 W and −500 W. For part of each cycle the load returns energy to the source. Trap: $V_mI_m/2 = 1000$ is the apparent power, not the real power.
:::more **A sea with waves on a high tide:** the mean level is P, the waves swing 1000 up and down.

**Wrong turns**
- 1000 W.
- 2000 × 0.5: ½ forgotten.
- cos 30°: one of the angles only.
- 0° difference: 30 − 30.

**When is p negative?** One third of the time (120° of each 360° of the double frequency).

**Numbers:** S = 1000 VA, Q = 866 VAr.

**For a pure R:** 0 to 2P, never negative; pure L: ±Q, mean 0.

**Why does a three-phase motor run smoothly?** The three waves of p add up to a constant: 3P: no pulsing: a single-phase motor hums with 100 Hz: this is the best argument for three phases.

**Product formula:** cos A cos B = ½[cos(A − B) + cos(A + B)]: first part P, second part the wave ✓.

**Lamps flicker** at 100 Hz for the same reason.
:::remember **P = ½V_mI_m cos φ; swing ± ½V_mI_m.**
```

## The three special cases: R, L and C alone

**Pure resistor** ($\phi = 0$). $p = VI\big(1 + \cos 2\omega t\big)$ (taking $\theta_v = \theta_i = 0$). It swings between 0 and $2VI$ and **never goes negative**: a resistor only takes energy, never gives it back. $P = VI = I^2R = V^2/R$.

**Pure inductor** ($\phi = +90^\circ$). $\cos\phi = 0$, so $P = 0$. The power $p$ is a pure double-frequency wave, half positive and half negative. For a quarter cycle the current rises and the inductor stores energy $\tfrac12Li^2$ in its magnetic field; for the next quarter the current falls and all of it comes back.

**Pure capacitor** ($\phi = -90^\circ$). Again $P = 0$, with energy $\tfrac12Cv^2$ stored in the electric field and returned. The capacitor's swing is exactly **opposite** to the inductor's: when one is storing, the other is giving back. Keep that in mind for power factor correction.

![p(t) for a pure R, a pure L and a pure C: only the resistor has a non-zero average](fig:ec6-power-rlc)

```remember
- Only resistors absorb real (average) power: $P = I_{rms}^2R$.
- Inductors and capacitors absorb **zero** average power; they only borrow energy and return it twice every cycle.
- So in any circuit, total $P$ = sum of $I^2R$ over all resistors.
```

```example Power into an impedance
A current of 5 A (rms) flows through $\mathbf Z = 6 + j8\ \Omega$.
:::given $\given{I = 5\ \text{A}}$, $\given{R = 6\ \Omega}$, $\given{X = 8\ \Omega}$
:::find Real power $\find{P}$
:::idea Coils and capacitors borrow energy and give it back. Only the resistor keeps it.
:::step Only the resistive part takes average power: $P = I^2R$
$5^2\times6 = 25\times6$
:::step Multiply
$150\ \text{W}$
:::answer $\ans{P = 150\ \text{W}}$. Check the long way: $|\mathbf Z| = 10\ \Omega$, $V = 5\times10 = 50$ V, $\cos\phi = R/|\mathbf Z| = 0.6$, $P = 50\times5\times0.6 = 150$ W ✓.
:::more **Three siblings, but only one eats:** L and C borrow and give back.

**Wrong turns**
- 25 × 10 = 250: this is S.
- 25 × 8 = 200: Q.
- (5√2)² × 6: peak squared: then ½ is needed.
- V²/R = 2500/6: V is not across R alone.

**Triangle:** 150, 200, 250 ✓ 3-4-5.

**If V is given instead:** 50 V: P = V²R/Z² = 2500 × 6/100 = 150 ✓: the correct form with V.

**If the impedances were parallel** (6 Ω ∥ j8): P = V²/6 = 417: different: always look how R is joined.

**Current as phasor** 3 + j4: |I|² = 25: not 3² or (3 + j4)² = −7 + j24: the square of the size.

**In dB or audio:** same: only the real part of a loudspeaker's 8 Ω makes sound and heat.
:::remember **P = I²R, with rms I.**
```

## Splitting the current: real, reactive and apparent power

Draw the phasors with $\mathbf V$ as the reference. For a lagging load the current $\mathbf I$ is $\phi$ behind it. Split $\mathbf I$ into two pieces at right angles:
- $I\cos\phi$, **in step with** $\mathbf V$: the **active (working) component**;
- $I\sin\phi$, **90° behind** $\mathbf V$: the **reactive component**.

![The current split into a working part in step with V and a reactive part at 90°](fig:ec6-current-split)

The working part behaves like a resistor's current, so it carries all the average power: $V\times I\cos\phi = P$. The reactive part behaves like an inductor's current: it carries no average power, only energy that goes to and fro.

We can see both parts inside $p(t)$. Let $\alpha = \omega t + \theta_v$. Since $\theta_v + \theta_i = 2\theta_v - \phi$, the angle of the second term is $2\omega t + \theta_v + \theta_i = 2\alpha - \phi$. Expand $\cos(2\alpha - \phi) = \cos2\alpha\cos\phi + \sin2\alpha\sin\phi$ and collect:

$$p = \underbrace{VI\cos\phi\,(1 + \cos2\alpha)}_{\text{never negative; average } VI\cos\phi} + \underbrace{VI\sin\phi\,\sin2\alpha}_{\text{to and fro; average } 0,\ \text{peak } VI\sin\phi}$$

The first part is a one-way flow, like the resistor's. The second part is pure sloshing, and the **peak** of that sloshing is $VI\sin\phi$. That peak is what we call reactive power: it measures how much energy keeps going back and forth, even though none of it is used up.

```formula
- **Active (real) power:** $P = VI\cos\phi$ (W): the power actually used.
- **Reactive power:** $Q = VI\sin\phi$ (VAR, volt-ampere reactive): positive for inductive (lagging) loads.
- **Apparent power:** $S = VI$ (VA): simply rms volts × rms amps.
- **Complex power:** $\mathbf S = \mathbf V\mathbf I^* = P + jQ$
- **Power triangle:** $S^2 = P^2 + Q^2$, power factor $\cos\phi = P/S$.
```

**Why $S^2 = P^2 + Q^2$.** Square and add: $P^2 + Q^2 = V^2I^2(\cos^2\phi + \sin^2\phi) = V^2I^2 = S^2$. So $P$, $Q$ and $S$ form a right triangle, the **power triangle**, with angle $\phi$.

**Why apparent power matters.** Machines (transformers, generators, cables) are rated in **kVA**, not kW. The heating of a winding depends on the **current**, and the insulation depends on the **voltage**, whatever the power factor. A 10 kVA transformer can safely give 10 kW at unity power factor, but only 6 kW at 0.6.

**Power factor.** $\cos\phi = P/S$, the fraction of the volt-amperes that does work. It is called **lagging** when the current is behind the voltage (inductive load, $Q > 0$) and **leading** when the current is ahead (capacitive load, $Q < 0$).

**Where the triangle comes from.** For a series load $R + jX$ carrying current $I$: $P = I^2R$, $Q = I^2X$, $S = I^2|\mathbf Z|$. So the power triangle is the impedance triangle of lesson 1 with every side multiplied by $I^2$. Same shape, same angle.

![The impedance triangle; scale it by I² and it becomes the power triangle](fig:ec6-triangle)

**Complex power, a first look.** Why the conjugate $\mathbf I^*$ in $\mathbf S = \mathbf V\mathbf I^*$? We want the angle **difference** $\theta_v - \theta_i$. The conjugate flips the sign of the current's angle, and multiplying adds angles: $V\angle\theta_v\times I\angle(-\theta_i) = VI\angle(\theta_v - \theta_i) = VI\cos\phi + jVI\sin\phi = P + jQ$. One multiplication gives both powers. (Chapter 8 uses this a lot.)

```remember
- Only R absorbs $P$; inductors absorb $Q$ (+, equal to $I^2X_L$), capacitors supply $Q$ (−, equal to $I^2X_C$).
- **Conservation:** total $P$ = sum of all $P$'s; total $Q$ = sum of all $Q$'s (with signs). Total $S$ is **not** the sum of the $S$'s.
- $P = S\cos\phi$, $Q = S\sin\phi$, $S = \sqrt{P^2 + Q^2}$.
```

```example A load at 0.8 power factor
A load draws 10 A at 230 V with a power factor of 0.8 lagging.
:::given $\given{V = 230\ \text{V}},\ \given{I = 10\ \text{A}},\ \given{\cos\phi = 0.8}$ lagging
:::find $\find{S}$, $\find{P}$, $\find{Q}$
:::idea S is the whole glass, P the drink, Q the foam. They form a right triangle.
:::step $S = VI$
$230\times10 = 2300\ \text{VA}$
:::step $P = S\cos\phi$
$2300\times0.8 = 1840\ \text{W}$
:::step $\sin\phi = \sqrt{1 - 0.8^2} = \sqrt{0.36}$
$0.6$
:::step $Q = S\sin\phi$
$2300\times0.6 = 1380\ \text{VAR}$
:::answer $\ans{S = 2300\ \text{VA},\ P = 1840\ \text{W},\ Q = 1380\ \text{VAR}}$ (inductive). Check: $\sqrt{1840^2 + 1380^2} = 2300$ ✓. In a multiple-choice question all three numbers appear as options; the real power is 1840 W.
:::more **The glass costs you 2300, the drink in it is 1840.**

**Wrong turns**
- 2300 W.
- Q = 2300 × 0.2.
- W, VA, VAr units mixed: in MCQs the unit alone may decide.

**What does the supply company feel?** It must build wires for 10 A, though 8 A would do: 1.56 times the heat.

**As series elements:** Z = 23 Ω: R = 18.4, X = 13.8 Ω (44 mH).
**As parallel elements:** R_p = 28.75, X_p = 38.3.

**Capacitor for pf 1:** 1380/(314 × 230²) = 83 µF.

**Leading instead:** the same P and |Q|, sign of Q minus.

**Pairs to know:** 0.6 ↔ 0.8; 0.8 ↔ 0.6; 0.707 ↔ 0.707; 0.9 ↔ 0.436; 0.5 ↔ 0.866; 0.95 ↔ 0.312.

**Bill:** the meter at home counts only the 1840 W; factories pay for S (kVA demand) too.
:::remember **pf 0.8 ↔ 0.6: the 3-4-5 triangle.**
```

```example Current from P and Q
A 200 V (rms) source supplies 600 W and 800 VAR.
:::given $\given{V = 200\ \text{V}},\ \given{P = 600\ \text{W}},\ \given{Q = 800\ \text{VAR}}$
:::find Current $\find{I}$ and power factor
:::idea P and Q stand at right angles, so first find S by Pythagoras; S gives the current.
:::step $S = \sqrt{P^2 + Q^2} = \sqrt{360\,000 + 640\,000}$
$\sqrt{1\,000\,000} = 1000\ \text{VA}$
:::step $I = S/V$
$1000/200 = 5\ \text{A}$
:::step $\cos\phi = P/S$
$600/1000 = 0.6$
:::answer $\ans{I = 5\ \text{A at pf } 0.6\ \text{lagging}}$ (lagging since $Q > 0$). Trap: $(600 + 800)/200 = 7$ A adds $P$ and $Q$ as if they were in step; they are at right angles.
:::more **East and north again:** 600 one way, 800 the other: 1000 as the crow flies.

**Wrong turns**
- 7 A.
- 3 A: only P.
- pf 0.8: Q/S.

**Two loads:** add P with P and Q with Q, then the root: never add S or I as numbers, unless the angles agree.

**Current parts:** 3 A in phase ("active"), 4 A at 90° ("reactive"): √(9 + 16) = 5 ✓: this picture of current parts makes capacitor questions easy: the capacitor removes from the 4 A only.

**Z of the load:** 40∠53.1° = 24 + j32.

**If the wires have 1 Ω:** 25 W loss; with full compensation 9 W.

**Same with voltage 100 V:** 10 A: loss four times: why power is sent at high voltage.

**When Q < 0:** "leading": an over-compensated load or a cable at night.
:::remember **Never add W and VAR.**
```

## Why a low power factor is bad, and how to correct it

For a fixed real power $P$ at voltage $V$, the current is $I = \dfrac{P}{V\cos\phi}$. A lower $\cos\phi$ means **more current for the same useful power**. A 10 kW load on 230 V takes 43.5 A at unity pf but 72.5 A at pf 0.6. That extra current:
- heats every cable and winding on the way: loss $= I^2R$ grows as $1/\cos^2\phi$;
- needs bigger cables, transformers and generators (rated in kVA);
- causes a bigger voltage drop in the supply lines.

**The fix: a capacitor across the load.** The load's inductance needs reactive power $Q$ every cycle. A capacitor's energy swing is exactly opposite to an inductor's, so a capacitor placed **in parallel** with the load hands that energy to the load and takes it back, locally. The sloshing then happens between the load and the capacitor, and no longer through the supply lines. The real power $P$ does not change at all.

Why in **parallel** and not in series? A parallel capacitor sits across the same voltage, so the load still sees its normal voltage and works exactly as before; only the line current changes.

**How big a capacitor?** Keep $P$ fixed. From the power triangle, $Q = P\tan\phi$. Before correction the source supplies $Q_1 = P\tan\phi_1$; we want only $Q_2 = P\tan\phi_2$. The capacitor must supply the difference:

$$Q_C = P(\tan\phi_1 - \tan\phi_2)$$

A capacitor on voltage $V$ takes current $V/X_C = V\omega C$, so it supplies $Q_C = V\times V\omega C = \omega CV^2$. Hence $C = \dfrac{Q_C}{\omega V^2}$.

![Power factor correction: the capacitor supplies part of Q, so the triangle gets flatter while P stays the same](fig:ec6-pf-correction)

```remember
- **Power factor correction:** add a shunt capacitor to supply part of the load's reactive power. Capacitor needed: $Q_C = P(\tan\phi_1 - \tan\phi_2)$, and $C = \dfrac{Q_C}{\omega V^2}$.
- Low power factor → more current for the same power → more losses and bigger equipment.
- $P$ does not change; only $Q$ (and so $S$ and $I$) fall.
```

```example Improving 0.6 to 0.9
A 10 kW load works at pf 0.6 lagging on 230 V, 50 Hz. Find the capacitor that raises the pf to 0.9 lagging, and the line current before and after.
:::given $\given{P = 10\ \text{kW}},\ \given{\cos\phi_1 = 0.6},\ \given{\cos\phi_2 = 0.9},\ \given{V = 230\ \text{V}},\ \given{f = 50\ \text{Hz}}$
:::find $\find{Q_C}$, $\find{C}$, $\find{I_1}$, $\find{I_2}$
:::idea The useful kW stay. The capacitor supplies part of the kVAR on the spot, so the line need not bring them.
:::step $\tan\phi_1$: for pf 0.6, $\sin\phi_1 = 0.8$
$\tan\phi_1 = 0.8/0.6 = 1.333$
:::step $\tan\phi_2$: for pf 0.9, $\sin\phi_2 = \sqrt{1 - 0.81} = 0.436$
$\tan\phi_2 = 0.436/0.9 = 0.484$
:::step $Q_C = P(\tan\phi_1 - \tan\phi_2)$
$10\times(1.333 - 0.484) = 10\times0.849 = 8.49\ \text{kVAR}$
:::step $\omega V^2 = 314.16\times230^2 = 314.16\times52\,900$
$1.662\times10^{7}$
:::step $C = Q_C/(\omega V^2)$
$8490/(1.662\times10^7) = 5.11\times10^{-4}\ \text{F}$
:::step $I_1 = P/(V\cos\phi_1)$
$10\,000/(230\times0.6) = 10\,000/138 = 72.5\ \text{A}$
:::step $I_2 = P/(V\cos\phi_2)$
$10\,000/(230\times0.9) = 10\,000/207 = 48.3\ \text{A}$
:::answer $\ans{Q_C = 8.49\ \text{kVAR},\ C \approx 511\ \mu\text{F}}$; the line current falls from 72.5 A to 48.3 A for the same 10 kW. Line losses fall to $(48.3/72.5)^2 = 0.44$ of before.
:::more **Milk with much foam: bring your own foam** and the milkman carries less.

**Wrong turns**
- P(cos φ₂ − cos φ₁).
- S₁ − S₂ = 16.7 − 11.1 = 5.6 kVAr: sizes subtracted.
- C with ωV instead of ωV².
- "The load current falls": only before the point where C is joined.

**With current parts:** reactive: 72.5 × 0.8 = 58 A; after: 48.3 × 0.436 = 21.1 A: capacitor 36.9 A: C = 36.9/(314 × 230) = 511 µF ✓ second way.

**To pf 1:** 13.33 kVAr, 802 µF: 57% more capacitor for only 10% less current: not worthwhile.

**Three-phase:** delta: V = line voltage: a third of the C per phase of a star.

**Too much:** leading pf: current grows again, voltage rises.

**In series instead of parallel?** It changes the load's own voltage: not used for loads.
:::remember **Q_C = P(tan φ₁ − tan φ₂).**
```

## Balanced three-phase power: a first look

A three-phase supply is three single-phase voltages of equal size, 120° apart, feeding three equal loads (Chapter 11 does it fully). Each phase is an ordinary single-phase circuit, so each takes $V_{ph}I_{ph}\cos\phi$, and the total is three times that:

$$P = 3V_{ph}I_{ph}\cos\phi$$

where $V_{ph}$ and $I_{ph}$ are the **phase** voltage and current (across and through one load), and $\phi$ is the angle between them, the load impedance angle.

But we usually measure **line** quantities ($V_L$ between two lines, $I_L$ in a line). How are they related?

**Star (Y).** Each line connects straight to one load, so $I_L = I_{ph}$. The voltage between lines A and B is $\mathbf V_{AB} = \mathbf V_{AN} - \mathbf V_{BN}$: the difference of two arrows of length $V_{ph}$, 120° apart. Subtracting $\mathbf V_{BN}$ is adding $-\mathbf V_{BN}$, which points at 60° from $\mathbf V_{AN}$. Two equal arrows 60° apart add along their bisector, each contributing $V_{ph}\cos30^\circ$ along it:

$$V_L = 2V_{ph}\cos30^\circ = 2V_{ph}\times\frac{\sqrt3}{2} = \sqrt3\,V_{ph}$$

![Line voltage in star: the difference of two phase voltages 120° apart is √3 times longer](fig:ec6-star-vl)

**Delta (Δ).** Each load sits directly between two lines, so $V_L = V_{ph}$. Each line current is the difference of two phase currents 120° apart, and the same geometry gives $I_L = \sqrt3\,I_{ph}$.

Put either pair into $3V_{ph}I_{ph}$:
- Star: $3\times\dfrac{V_L}{\sqrt3}\times I_L = \sqrt3V_LI_L$.
- Delta: $3\times V_L\times\dfrac{I_L}{\sqrt3} = \sqrt3V_LI_L$.

The same formula for both. And there is a bonus: the double-frequency terms of the three phases are $2\times120^\circ = 240^\circ$ apart, so they add to zero. **The total instantaneous power of a balanced three-phase load is constant**, $3V_{ph}I_{ph}\cos\phi$, with no pulsing. That is why three-phase motors run smoothly.

```formula
$$P = 3V_{ph}I_{ph}\cos\phi = \sqrt3V_LI_L\cos\phi$$
$$Q = \sqrt3V_LI_L\sin\phi, \qquad S = \sqrt3V_LI_L$$
$\phi$ is the angle between **phase** voltage and **phase** current (the load impedance angle).
- Star: $V_L = \sqrt3V_{ph}$, $I_L = I_{ph}$. Delta: $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$.
- Same three resistors: power in **delta = 3 ×** power in star (same supply).
```

**Why delta takes three times the power.** With the same resistors $R$ on the same line voltage: in star each resistor sees $V_L/\sqrt3$, so $P_Y = 3\times\dfrac{(V_L/\sqrt3)^2}{R} = \dfrac{V_L^2}{R}$. In delta each sees the full $V_L$, so $P_\Delta = \dfrac{3V_L^2}{R}$. The ratio is 3.

```example Line current of a three-phase motor
A balanced three-phase load takes 10 kW at pf 0.8 from a 400 V (line) supply.
:::given $\given{P = 10\,000\ \text{W}},\ \given{V_L = 400\ \text{V}},\ \given{\cos\phi = 0.8}$
:::find Line current $\find{I_L}$
:::idea Three phases share the work. With line values the factor is √3.
:::step $I_L = \dfrac{P}{\sqrt3V_L\cos\phi}$; denominator
$1.732\times400\times0.8 = 554.3$
:::step Divide
$10\,000/554.3 = 18.0\ \text{A}$
:::answer $\ans{I_L = 18.0\ \text{A}}$. Trap: using $3V_LI_L\cos\phi$ gives 10.4 A (wrong); $\sqrt3V_LI_L$ without $\cos\phi$ is the apparent power (12.5 kVA here).
:::more **Three horses pull one cart:** each takes a third, but the reins cross.

**Wrong turns**
- 10.4.
- 14.4: pf left out.
- V_L/√3 with the √3 as well.

**Per phase:** 3.33 kW; 231 V; 3333/(231 × 0.8) = 18.0 ✓: safest way: think of one phase.

**Output or input?** For a motor the plate gives output: 10 kW at 90%: input 11.1: 20 A: read closely.

**Star or delta inside does not matter** for the line current; the phase current in delta would be 10.4 A: this is where the 10.4 has its true meaning.

**Head rule for 400 V, pf 0.8:** kW × 1.8 = A: 10 kW ≈ 18 A; a 1 hp motor about 1.8 A.

**Q:** 7.5 kVAr ✓ 3-4-5: 7.5, 10, 12.5.

**Neutral current:** 0, balanced.
:::remember **P = √3 V_L I_L cos φ.**
```

```example Star or delta?
Three 40 Ω resistors on a 400 V three-phase supply.
:::given $\given{R = 40\ \Omega}$ each, $\given{V_L = 400\ \text{V}}$
:::find Total power in star and in delta
:::idea In delta each resistor gets the full 400 V, in star only 231 V. The square of √3 is 3.
:::step Star: each resistor gets $400/\sqrt3$
$230.9\ \text{V}$
:::step Star: $P_Y = 3\times230.9^2/40 = 3\times53\,333/40$
$3\times1333 = 4000\ \text{W}$
:::step Delta: each resistor gets 400 V; $P_\Delta = 3\times400^2/40$
$3\times4000 = 12\,000\ \text{W}$
:::answer $\ans{P_Y = 4\ \text{kW},\ P_\Delta = 12\ \text{kW}}$: delta takes 3 times as much ✓. This is why a star-delta starter starts a motor in star (less current and torque), then switches to delta.
:::more **The same three heaters, pressed gently or hard.**

**Wrong turns**
- √3 times.
- Star power more, "as current is larger".
- 3 × 400²/40 for star.

**Line currents:** star: 5.77 A; delta 17.3 A: also 3 : 1 ✓ (phase in delta 10 A).

**A broken wire (one line lost):** star without neutral: two in series on 400 V: 2 kW (half); delta: one on 400 V plus two in series: 4 + 2 = 6 kW (half too).

**One resistor burnt out:** star without neutral: 2 kW; with neutral 2.67; delta: 8 kW. These four cases are asked often: draw each.

**Equivalent:** delta of 40 Ω = star of 13.3 Ω: 3 × 231²/13.3 = 12 kW ✓.

**Star-delta starter:** torque also a third: only for light starts.

**For capacitors:** the same bank in delta makes 3 times the kVAr: therefore delta.
:::remember **P_Δ = 3 P_Y.**
```

## Maximum power transfer in AC

In Chapter 4 a DC source with internal resistance $R_s$ gave the most power to a load $R_L = R_s$. Now the source is the Thevenin equivalent $\mathbf V_{th}$ with $\mathbf Z_{th} = R_{th} + jX_{th}$, and the load is $\mathbf Z_L = R_L + jX_L$.

![An AC source with internal impedance Zth feeding a load ZL; the best load cancels the reactance and matches the resistance](fig:ec6-ac-maxpower)

**Derivation.** The current is $\mathbf I = \dfrac{\mathbf V_{th}}{(R_{th} + R_L) + j(X_{th} + X_L)}$, so its size is

$$I = \frac{|\mathbf V_{th}|}{\sqrt{(R_{th} + R_L)^2 + (X_{th} + X_L)^2}}$$

Only the load's **resistance** takes real power: $P = I^2R_L$.

$$P = \frac{|\mathbf V_{th}|^2R_L}{(R_{th} + R_L)^2 + (X_{th} + X_L)^2}$$

Choose the two load values one at a time:
1. **The reactance.** $X_L$ appears only in the bottom, inside a square. The bottom is smallest (so $P$ largest) when that square is zero: $X_L = -X_{th}$. The load's reactance **cancels** the source's (an inductive source needs a capacitive load).
2. **The resistance.** With the reactances gone, $P = \dfrac{|\mathbf V_{th}|^2R_L}{(R_{th} + R_L)^2}$, which is the DC problem of Chapter 4, so $R_L = R_{th}$.

Together, $\mathbf Z_L = R_{th} - jX_{th} = \mathbf Z_{th}^*$, the **complex conjugate**. Then the current is $|\mathbf V_{th}|/(2R_{th})$ and

$$P_{max} = \Big(\frac{|\mathbf V_{th}|}{2R_{th}}\Big)^2R_{th} = \frac{|\mathbf V_{th}|^2}{4R_{th}}$$

**If only a pure resistance is allowed** ($X_L = 0$), we cannot cancel $X_{th}$. Set $dP/dR_L = 0$ for $P = \dfrac{|\mathbf V_{th}|^2R_L}{(R_{th} + R_L)^2 + X_{th}^2}$:

$$(R_{th} + R_L)^2 + X_{th}^2 - 2R_L(R_{th} + R_L) = 0 \ \Rightarrow\ R_{th}^2 + X_{th}^2 - R_L^2 = 0 \ \Rightarrow\ R_L = \sqrt{R_{th}^2 + X_{th}^2} = |\mathbf Z_{th}|$$

```formula
Load gets maximum power when $Z_L = Z_{th}^*$ (conjugate match): $$P_{max} = \frac{|V_{th}|^2}{4R_{th}}$$
If only a resistive load is allowed: $R_L = |Z_{th}|$.
At the conjugate match the efficiency is only 50 %: the source's $R_{th}$ wastes as much as the load gets.
```

```example Best load for the lesson-1 circuit
Lesson 1 found $\mathbf V_{th} = 8 - j4$ V and $\mathbf Z_{th} = 1.6 - j0.8\ \Omega$. Its 4 Ω load took 10 W.
:::given $\given{\mathbf V_{th} = 8 - j4\ \text{V}}$, $\given{\mathbf Z_{th} = 1.6 - j0.8\ \Omega}$
:::find The best load $\find{\mathbf Z_L}$ and $\find{P_{max}}$; the best pure resistance and its power
:::idea The best load cancels the reactance and equals the resistance. If only a resistor is allowed, take the size of Z.
:::step $|\mathbf V_{th}|^2 = 8^2 + 4^2$
$64 + 16 = 80$
:::step Conjugate match
$\mathbf Z_L = 1.6 + j0.8\ \Omega$
:::step $P_{max} = 80/(4\times1.6)$
$80/6.4 = 12.5\ \text{W}$
:::step Pure resistance: $R_L = |\mathbf Z_{th}| = \sqrt{1.6^2 + 0.8^2} = \sqrt{2.56 + 0.64}$
$\sqrt{3.2} = 1.79\ \Omega$
:::step Its power: bottom $= (1.6 + 1.79)^2 + 0.8^2 = 11.49 + 0.64$
$12.13$
:::step $P = 80\times1.79/12.13$
$143.1/12.13 = 11.8\ \text{W}$
:::answer $\ans{\mathbf Z_L = 1.6 + j0.8\ \Omega,\ P_{max} = 12.5\ \text{W}}$; the best pure resistance (1.79 Ω) gets 11.8 W, and the 4 Ω got 10 W. The order 12.5 > 11.8 > 10 makes sense: the conjugate load is the best possible ✓.
:::more **A handshake:** same firmness, opposite lean.

**Wrong turns**
- Z_L = Z_th: without conjugate: 80 × 1.6/(3.2² + 1.6²) = 10 W: less.
- V²/4|Z|.
- R_L = 1.6 for the pure resistance: 80 × 1.6/(3.2² + 0.8²) = 11.76: near, but not the best 11.8.

**Exact best value:** P = V²/(2(R_th + |Z|)) = 80/(2 × 3.389) = 11.80 ✓: a handy formula for the pure-resistor case.

**With a transformer** in between: it changes only the size of the load (a²R), not its angle: again |Z_th| = a²R.

**With a load of fixed X, variable R:** R = |Z_th + jX|: the general rule: total of everything that is fixed.

**Efficiency at the match:** at most 50%: fine for aerials and loudspeakers, never for power supply.

**4 Ω** takes 10 W ✓ from lesson 1.
:::remember **Conjugate: V²/4R. Pure R: |Z|.**
```

## Lamps in series

Lamp problems test one idea: **a lamp's rating gives its resistance**. A lamp marked "60 W, 230 V" takes 60 W when it has 230 V across it, so from $P = V^2/R$:

$$R = \frac{V_{rated}^2}{P_{rated}}$$

A **higher**-wattage lamp (same rated voltage) has a **lower** resistance. (We take $R$ as constant; a real filament's resistance changes with temperature, but exam questions ignore that.)

- **In parallel**, each lamp gets the full voltage, so each gives its rated power: the higher-wattage lamp is brighter.
- **In series**, the **same current** flows in both. With the same $I$, power $I^2R$ is larger in the **larger** $R$. So the **lower**-wattage lamp glows brighter, the opposite of what most people guess.

![Two lamps in series share one current, so the higher-resistance (lower-watt) lamp glows brighter; a choke drops the extra voltage without wasting power](fig:ec6-lamps)

```example 40 W and 60 W bulbs in series
:::given Two bulbs rated $\given{40\ \text{W}}$ and $\given{60\ \text{W}}$ (same rated voltage $V$) connected in series across $V$.
:::find Which is brighter, and the total power.
:::idea In a row both have the same current, so the larger resistance, the weaker bulb, glows brighter. Together they take less than either alone.
:::step Resistances $R = V^2/P$
$R_{40} = \dfrac{V^2}{40}$, $R_{60} = \dfrac{V^2}{60}$, so $R_{40}$ is larger
:::step Same current in series: power $I^2R$ is larger in the larger $R$
40 W bulb brighter
:::step Total power $= \dfrac{V^2}{R_{40} + R_{60}} = \dfrac{V^2}{V^2/40 + V^2/60}$; the $V^2$ cancels
$\dfrac{1}{1/40 + 1/60}$
:::step $\dfrac1{40} + \dfrac1{60} = \dfrac{3}{120} + \dfrac{2}{120} = \dfrac{5}{120}$
$\dfrac{120}{5} = 24\ \text{W}$
:::answer $\ans{\text{The 40 W bulb glows brighter; together they take only 24 W.}}$ In general $P_{total} = \dfrac{P_1P_2}{P_1 + P_2}$ for two lamps of the same rated voltage in series on that voltage. Sense check: the total is less than either rating ✓. (Split: the 40 W lamp gets $24\times\tfrac{60}{100} = 14.4$ W, the 60 W lamp 9.6 W.)
:::more **In a queue the slowest is worked hardest.**

**Wrong turns**
- 60 W is brighter: true in **parallel**.
- 100 W in total.
- 50 W average.

**With real tungsten lamps** the filament is cooler and has less resistance than at full voltage: they take somewhat more than 24 W, but the order stays.

**Split by voltage:** 40 W lamp: 60% of V (138 of 230), 60 W lamp: 40%: brightness as squares.

**Three lamps:** 1/P = 1/P₁ + 1/P₂ + 1/P₃.

**n equal lamps in series:** each gets V/n, so P/n²; all together P/n ✓: ten of 100 W: 10 W in all.

**Heaters** the same: two rods of a cooker: series, single, parallel: 4 steps of heat: "low, middle, high".

**Quick answer in exam:** series: smaller watt brighter; parallel: bigger watt brighter.
:::remember **P = P₁P₂/(P₁ + P₂), like parallel resistors.**
```

```example Which lamp fuses?
A 100 W, 220 V lamp and a 25 W, 220 V lamp are connected in series across 440 V.
:::given $\given{100\ \text{W}, 220\ \text{V}}$ and $\given{25\ \text{W}, 220\ \text{V}}$; supply $\given{440\ \text{V}}$
:::find The voltage across each lamp
:::idea The weak lamp has the larger resistance and grabs most of the 440 V: more than it can bear.
:::step $R_{100} = 220^2/100 = 48\,400/100$
$484\ \Omega$
:::step $R_{25} = 48\,400/25$
$1936\ \Omega$
:::step $I = 440/(484 + 1936) = 440/2420$
$0.182\ \text{A}$
:::step $V_{100} = 0.182\times484$
$88\ \text{V}$
:::step $V_{25} = 0.182\times1936$
$352\ \text{V}$
:::answer $\ans{\text{The 25 W lamp gets 352 V (far above its 220 V) and fuses}}$; then the circuit opens and both go dark. Two equal lamps would share 440 V equally and be safe; unequal lamps share it in the ratio of their resistances.
:::more **A thin man and a strong man carry a load by sharing length, not strength:** the thin one gets the greater part.

**Wrong turns**
- Each 220 V: only for equal lamps.
- The 100 W lamp fuses, "as more power".
- Compare currents: rated 0.4545 A and 0.1136 A; actual 0.182 A: above the rating of the 25 W lamp ✓: this comparison alone answers the question: no voltages needed.

**Power at the first moment:** 25 W lamp: 64 W: 2.56 times its rating; the other 16 W: dark glow.

**Largest safe voltage for the pair:** current 0.1136 A: 0.1136 × 2420 = 275 V.

**Power then** 25 + 6.25 = 31 W.

**Practical rule:** never put different lamps in series; Christmas-tree chains have all equal ones; one fails → all dark.

**With capacitors in series** the smaller C gets the greater voltage: the same trap.
:::remember **Series: the smaller wattage gets the larger voltage.**
```

**A lamp on a higher AC voltage.** To run a lamp on a supply higher than its rating, put something in series to take the extra voltage. A resistor would work but wastes power as heat. An inductor (a "choke") or a capacitor takes voltage **without** taking real power. But remember lesson 1: the lamp's voltage and the choke's voltage are 90° apart, so they add as arrows, not as plain numbers.

```example A choke for a 100 V lamp on 230 V
A lamp rated 100 V, 60 W is to run on 230 V, 50 Hz mains with a pure inductor in series.
:::given Lamp $\given{100\ \text{V}, 60\ \text{W}}$; supply $\given{230\ \text{V}, 50\ \text{Hz}}$
:::find $\find{L}$, and the power a series resistor would waste instead
:::idea The choke drops voltage without burning power. Its voltage stands at right angles to the lamp's, so use Pythagoras to find it.
:::step Lamp current $I = P/V$
$60/100 = 0.6\ \text{A}$
:::step Lamp and choke voltages are at right angles: $V_L = \sqrt{230^2 - 100^2}$
$\sqrt{52\,900 - 10\,000} = \sqrt{42\,900} = 207.1\ \text{V}$
:::step $X_L = V_L/I$
$207.1/0.6 = 345.2\ \Omega$
:::step $L = X_L/(2\pi f) = 345.2/314.16$
$1.10\ \text{H}$
:::step With a resistor instead, it must drop $230 - 100 = 130$ V (in step with the lamp)
$130\times0.6 = 78\ \text{W wasted}$
:::answer $\ans{L \approx 1.10\ \text{H}}$. The choke needs 207 V, not 130 V, because its voltage is at 90° to the lamp's; but it wastes no power, while a resistor would waste 78 W, more than the lamp itself uses.
:::more **A side wind slows the boat without friction:** the voltage drops, but at a right angle.

**Wrong turns**
- 130 V for the choke: 0.69 H: the lamp would then get 140 V and burn.
- 230 + 100.
- L = X/f.

**pf:** 100/230 = 0.435: poor: so such chokes need a capacitor: 60 W: Q = 207 × 0.6 = 124 VAr: 7.5 µF.

**With a capacitor instead of the choke:** 345 Ω: 9.2 µF: cheaper: used in LED night lamps and small power supplies ("capacitive dropper").

**With coil resistance** of 20 Ω: triangle with R_lamp + 20 as one side: smaller L.

**Tube light:** this is its principle: the choke limits the current and gives the starting kick: 40 W tube, about 110 V, 0.43 A.

**At 60 Hz** the same choke gives more reactance: the lamp gets darker: 86 V.
:::remember **Choke: √(230² − 100²), no heat. Resistor: 78 W wasted.**
```

## How the exam asks it

```remember
- $p(t) = VI\cos\phi + VI\cos(2\omega t + \theta_v + \theta_i)$: constant + double frequency; average $P = VI\cos\phi$.
- $P = VI\cos\phi$, $Q = VI\sin\phi$, $S = VI$; $S^2 = P^2 + Q^2$; pf $= \cos\phi = P/S$.
- Only R takes real power; L and C take reactive power ($Q_L > 0$, $Q_C < 0$).
- Power factor correction: shunt capacitor, $Q_C = P(\tan\phi_1 - \tan\phi_2)$; $P$ unchanged.
- Three-phase: $P = \sqrt3 V_LI_L\cos\phi$; same resistors: delta = 3 × star.
- AC maximum power: $Z_L = Z_{th}^*$, $P_{max} = |V_{th}|^2/(4R_{th})$; resistive load only: $R_L = |Z_{th}|$.
- Lamps: $R = V^2/P$; in series the lower-watt lamp is brighter; total $= P_1P_2/(P_1 + P_2)$.
```

```watchout
- $\phi$ is the angle **between** voltage and current, $\theta_v - \theta_i$, not the angle of either one alone.
- $P$ and $Q$ are at right angles: never add them to get $S$.
- In three-phase, $\phi$ is the **phase** angle (load angle), not the angle between line voltage and line current.
- With **peak** phasors, $P = \tfrac12V_mI_m\cos\phi$ and $P_{max} = |V_{th}|^2/(8R_{th})$: the factor of 2 is easy to lose.
```

**Typical GATE-style question:** A load draws 10 A at 230 V with a power factor of 0.8 lagging. The real power is (A) 2300 W (B) 1840 W (C) 1380 W (D) 2875 W. Answer: (B).
