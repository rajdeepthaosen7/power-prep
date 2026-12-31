## What voltage regulation measures

Switch on a load. The secondary current flows through the transformer's own resistance and leakage reactance (lesson 3), and drops some voltage inside. So the secondary terminal voltage **falls** a little from its no-load value. Consumers want this fall to be small: lights should not dim when the neighbour switches on a heater.

Think of the water pressure at your tap. At night, with nobody using water, the pressure is full. In the morning everyone opens their taps, more water flows through the pipe, friction in the pipe eats more pressure, and the pressure at your tap drops. A good supply is one where this drop is small.

```definition
**Voltage regulation:** the change in secondary terminal voltage from no load to full load, as a fraction of the no-load (rated) secondary voltage, with the primary voltage held constant.
$$\%\ \text{Regulation} = \frac{V_{2,NL} - V_{2,FL}}{V_{2,NL}}\times100$$
Smaller regulation = steadier voltage = better transformer.
```

Two things in this definition matter. The **primary voltage is held fixed**: we are measuring the transformer, not the supply. And at no load the secondary voltage is simply $E_2 = V_1 \times N_2/N_1$ (no current, so no drop), which is the **rated** secondary voltage.

(Some books divide by the full-load voltage instead; the usual exam convention is to divide by the no-load (rated) voltage. The two differ only slightly, because the change itself is small.)

```example Worked example 1: regulation from terminal voltages (APSC-type)
A transformer gives $\given{230\ \text{V}}$ at its secondary terminals on no load. At full load (same primary voltage) the terminal voltage is $\given{220\ \text{V}}$. Find the regulation.
:::given $V_{2,NL} = 230$ V, $V_{2,FL} = 220$ V
:::find % regulation
:::idea How much of the voltage is lost between empty and loaded, as a share of the no-load voltage?
:::step Fall in voltage.
$230 - 220 = 10$ V
:::step Divide by the no-load voltage.
$10 \div 230 = 0.0435$
:::answer $\ans{4.35\ \%}$. (Divided by the full-load voltage it would be $10/220 = 4.55\ \%$: close, but read which one the question wants.)
:::more **A shop's shelf price and the price after the discount:** per cent of which?

**Wrong turns**
- 10%: volts read as per cent.
- 230/220.

**Both definitions:** "regulation down": /V_NL = 4.35; "up": /V_FL = 4.55. If options contain both, look for words; without a hint: most Indian books: no-load as base for transformers.

**In phasor questions:** V_NL = E₂ rated.

**At half load:** about 5 V: 2.2%.

**What does the customer see?** Lamps 9% less bright (V²).

**How to counter it:** taps on the HV winding: ±5% in steps of 2.5%: fewer HV turns → higher LV voltage; on-load tap changer in large units.

**If the load is capacitive:** full-load voltage above 230: negative.

**A small number is not always the best:** small Z → large short-circuit current.
:::remember **Transformer: usually over V_NL; machines: over V_FL.** Read the question.
```

## Seeing the drop on a phasor diagram

Use the simplest circuit of lesson 3: the whole series resistance $R$ and reactance $X$ lumped on the **secondary** side ($R = R_{02}$, $X = X_{02}$), the shunt branch dropped. Behind them sits the no-load voltage $E_2$, fixed by the supply. The load takes current $I_2$ at a lagging power factor angle $\phi$ (so the load's pf is $\cos\phi$).

Kirchhoff's voltage law round this circuit is $E_2 = V_2 + I_2R + jI_2X$. Draw it, taking $V_2$ along the horizontal:

![On-load phasor diagram for a lagging load](fig:em3-load-phasor)

Starting from the tip of $V_2$, add the two internal drops:

1. **$I_2R$** is **in phase with $I_2$** (a resistor's voltage is in step with its current).
2. **$I_2X$** is **90° ahead of $I_2$** (an inductor's voltage leads its current by 90°).

The phasor from the origin to the end is $E_2$, the voltage the secondary would show at no load. The **regulation is about lengths**: how much longer is $E_2$ than $V_2$? (The angle between them does not matter to the consumer: a 230 V supply is 230 V whatever its phase.)

## Deriving the approximate formula

The exact length of $E_2$ needs complex numbers. In an exam we want something faster, and the geometry gives it. Name the points: O is the origin, A the tip of $V_2$, B the end of the $IR$ arrow, C the end of the $IX$ arrow (the tip of $E_2$). Extend the line OA and drop perpendiculars onto it from B (foot M) and from C (foot D).

![The drop broken into pieces along V2: AM is the part of IR along V2, MD the part of IX along V2; OD is very nearly the length of E2](fig:em3-reg-geometry)

**Step 1: the part of IR along V₂.** AB has length $IR$ and points along $I$, which makes an angle $\phi$ with the line OA. Its shadow on the line is $AM = IR\cos\phi$.

**Step 2: the part of IX along V₂.** BC has length $IX$ and points at 90° to $I$. Since $I$ is $\phi$ below the horizontal, BC is $\phi$ away from the vertical, tilted forward. Its shadow on the line is $MD = IX\sin\phi$.

**Step 3: add the shadows.** $OD = OA + AM + MD = V_2 + IR\cos\phi + IX\sin\phi$.

**Step 4: OC is almost exactly OD.** C sits only a little above the line (the height $DC$ is small compared with the long $OD$). Walk 100 m east and then 5 m north: you are $\sqrt{100^2 + 5^2} = 100.12$ m from the start. The 5 m sideways step added only 0.12 m. In the same way, the small height DC hardly makes OC longer than OD. So

$$E_2 = OC \approx OD = V_2 + I(R\cos\phi + X\sin\phi)$$

and the drop in length is

$$E_2 - V_2 \approx I(R\cos\phi + X\sin\phi)$$

**If you want more accuracy** (rarely needed): by Pythagoras, $OC^2 = OD^2 + DC^2$, so $OC \approx OD + \dfrac{DC^2}{2\,OD}$, where $DC = I(X\cos\phi - R\sin\phi)$ is the sideways part.

## The approximate formula

Divide the drop by the rated voltage. Each term becomes a per-unit drop of lesson 3: $\dfrac{IR}{V} = \varepsilon_r$ and $\dfrac{IX}{V} = \varepsilon_x$ at full-load current.

```formula
$$\text{Regulation} \approx \varepsilon_r\cos\phi + \varepsilon_x\sin\phi\qquad(\textbf{lagging pf})$$
$$\text{Regulation} \approx \varepsilon_r\cos\phi - \varepsilon_x\sin\phi\qquad(\textbf{leading pf})$$
$\varepsilon_r$, $\varepsilon_x$ = per-unit resistance and reactance drops at full load. At a fraction $x$ of full load, multiply by $x$ (the drops are proportional to the current).
In ohms: drop $\approx I(R\cos\phi \pm X\sin\phi)$, using $R$, $X$ and $I$ all on the **same side**.
```

Why the minus sign for a leading load? Then $I$ is **above** $V_2$, so the $IX$ arrow (90° ahead of $I$) tilts **backwards**, and its shadow on the line points back towards O. It shortens $E_2$ instead of lengthening it.

(This is the same formula as for a short transmission line: Power Systems, "Line performance". A transformer and a short line are both just a series $R + jX$.)

```example Worked example 2: regulation in ohms
The $\given{20\ \text{kVA}}$, $\given{2000/200\ \text{V}}$ transformer of lesson 3 has $R_{02} = \given{0.04\ \Omega}$ and $X_{02} = \given{0.08\ \Omega}$ (LV side). Find the regulation at full load, $\given{0.8}$ pf lagging, and check how good the approximation is.
:::given $S = 20$ kVA, $V_2 = 200$ V, $R = 0.04\ \Omega$, $X = 0.08\ \Omega$, $\cos\phi = 0.8$ lagging
:::find % regulation
:::idea Only the part of each drop that lies **along** the voltage counts: R with cos, X with sin.
:::step Full-load LV current. $\fx{I = S/V_2}$
$20\,000 \div 200 = 100$ A
:::step $\sin\phi$ for pf 0.8 (the 3-4-5 triangle).
$\sin\phi = 0.6$
:::step $R\cos\phi$
$0.04 \times 0.8 = 0.032\ \Omega$
:::step $X\sin\phi$
$0.08 \times 0.6 = 0.048\ \Omega$
:::step Drop. $\fx{I(R\cos\phi + X\sin\phi)}$
$0.032 + 0.048 = 0.080\ \Omega$
$100 \times 0.080 = 8$ V
:::step Regulation.
$8 \div 200 = 0.04$
:::step Check: sideways part $DC = I(X\cos\phi - R\sin\phi)$
$0.08 \times 0.8 = 0.064$
$0.04 \times 0.6 = 0.024$
$100 \times (0.064 - 0.024) = 4$ V
:::step Extra length it adds. $\fx{DC^2/(2\,OD)}$
$4^2 = 16$
$16 \div (2 \times 208) = 0.04$ V
:::answer $\ans{4\ \%}$. The sideways part added only 0.04 V to an 8 V drop, so the shortcut is excellent ✓.
:::more **Walking 8 steps forward and 4 aside:** the aside hardly counts.

**Wrong turns**
- I·Z = 8.94 V: 4.47%: arrows added as numbers.
- HV ohms with LV current.
- X cos φ + R sin φ.

**In per cent quicker:** 2 × 0.8 + 4 × 0.6 = 4.0 ✓.

**Exact:** √(208² + 4²) − 200 = 8.04 V: 4.02%.

**When does the shortcut fail?** Large drops (> 15%) or near zero regulation: leading: add (ε_x cos φ + ε_r sin φ)²/200.

**On HV:** 10 × (3.2 + 4.8) = 80 V of 2000 ✓ 4%: same.

**Terminal voltage** if the primary stays at 2000: 192 V.

**To hold 200 V at the load:** primary 2080 V.

**Formula twin:** short transmission line: exactly the same: R cos φ + X sin φ: one formula, two chapters.
:::remember **I(R cos φ + X sin φ).** Lagging plus.
```

## How power factor changes regulation

```remember
- **Lagging pf:** both terms add → regulation is **positive** (voltage falls on load), and it **rises** as the pf gets worse (while $X > R$, which is usual), up to its maximum at $\cos\phi = \varepsilon_r/\varepsilon_z$.
- **Unity pf:** $\sin\phi = 0$ → regulation $= \varepsilon_r$, small.
- **Leading pf:** the reactance term subtracts → regulation can be **zero** or even **negative** (the voltage **rises** on load).
```

Plot the formula against the power factor angle, from fully leading to fully lagging, for a transformer with $\varepsilon_r = 2\ \%$ and $\varepsilon_x = 4\ \%$:

![Regulation against load power factor angle for εr = 2 % and εx = 4 %: negative at strongly leading loads, zero at 0.894 leading, 2 % at unity, and a maximum of 4.47 % at 0.447 lagging](fig:em3-reg-vs-pf)

The curve shows everything at once. It crosses zero on the **leading** side, passes through $\varepsilon_r$ at unity pf, and has a single **highest point** on the **lagging** side. The next section finds those two special points exactly.

```example Worked example 3: from % drops, at three power factors
A transformer has $\varepsilon_r = \given{2\ \%}$ and $\varepsilon_x = \given{4\ \%}$. Find its full-load regulation at $\given{0.8}$ pf lagging, at unity pf, and at $\given{0.8}$ pf leading.
:::given $\varepsilon_r = 2\ \%$, $\varepsilon_x = 4\ \%$; $\cos\phi = 0.8$, $\sin\phi = 0.6$
:::find regulation at the three power factors
:::idea The sign of the X part follows the load: lagging pulls the voltage down, leading pushes it up.
:::step Resistance part at 0.8 pf.
$2 \times 0.8 = 1.6$
:::step Reactance part at 0.8 pf.
$4 \times 0.6 = 2.4$
:::step Lagging: add.
$1.6 + 2.4 = 4.0\ \%$
:::step Unity pf: only $\varepsilon_r$ is left.
$2 \times 1 + 4 \times 0 = 2.0\ \%$
:::step Leading: subtract.
$1.6 - 2.4 = -0.8\ \%$
:::answer $\ans{4.0\ \%\ \text{lagging},\ 2.0\ \%\ \text{unity},\ -0.8\ \%\ \text{leading}}$. The minus sign is real: at this leading load the terminal voltage **rises** by 0.8 % when the load comes on.
:::more **Wind from ahead, from the side, from behind.**

**Wrong turns**
- Leading: +0.8.
- Unity: 2 × 1 + 4 × 1.
- sin φ negative **and** minus sign: twice.

**Table for the memory**

| pf | regulation |
|---|---|
| 0 lag | +4 (ε_x) |
| 0.447 lag | 4.47 max |
| 0.8 lag | 4.0 |
| 1 | 2.0 |
| 0.894 lead | 0 |
| 0.8 lead | −0.8 |
| 0 lead | −4 |

**Refined for unity:** + (4²)/200 = 0.08: 2.08.

**Why can the voltage rise?** The leading current through X adds a voltage in the direction of V: a small resonance with the capacitor load.

**Practical:** at night cables and capacitors left on: voltage in villages above 250 V: lamps burn out.
:::remember **ε_r cos φ ± ε_x sin φ. Unity: ε_r alone.**
```

## Zero and maximum regulation

Two special cases are asked again and again. Both come straight out of the formula.

### Zero regulation

Regulation is zero when the two terms cancel. With a lagging load both terms are positive, so they can never cancel: **zero regulation needs a leading load**. Set the leading formula to zero:

1. $\varepsilon_r\cos\phi - \varepsilon_x\sin\phi = 0$
2. $\varepsilon_x\sin\phi = \varepsilon_r\cos\phi$
3. Divide both sides by $\varepsilon_x\cos\phi$: $\tan\phi = \dfrac{\varepsilon_r}{\varepsilon_x}$ (or $R/X$ in ohms).

**What it means in the picture:** the whole drop arrow $IZ$ stands at **right angles** to $V_2$. An arrow at right angles only tilts $E_2$; it does not make it longer (panel (a) below).

### Maximum regulation

When is the drop biggest? Use calculus on the lagging formula. Call it $f(\phi) = \varepsilon_r\cos\phi + \varepsilon_x\sin\phi$.

1. Differentiate: $\dfrac{df}{d\phi} = -\varepsilon_r\sin\phi + \varepsilon_x\cos\phi$.
2. Set it to zero: $\varepsilon_x\cos\phi = \varepsilon_r\sin\phi$, so $\tan\phi = \dfrac{\varepsilon_x}{\varepsilon_r}$ (or $X/R$).
3. Draw the right-angled triangle with sides $\varepsilon_r$ (next to $\phi$) and $\varepsilon_x$ (opposite): its long side is $\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}$. So $\cos\phi = \dfrac{\varepsilon_r}{\varepsilon_z}$ and $\sin\phi = \dfrac{\varepsilon_x}{\varepsilon_z}$.
4. Put them back: $f_{max} = \varepsilon_r\cdot\dfrac{\varepsilon_r}{\varepsilon_z} + \varepsilon_x\cdot\dfrac{\varepsilon_x}{\varepsilon_z} = \dfrac{\varepsilon_r^2 + \varepsilon_x^2}{\varepsilon_z} = \dfrac{\varepsilon_z^2}{\varepsilon_z} = \varepsilon_z$.

(A second derivative check, $-\varepsilon_r\cos\phi - \varepsilon_x\sin\phi < 0$, confirms it is a maximum.)

**What it means in the picture:** $\tan\phi = X/R$ means the load's angle equals the transformer's own impedance angle $\theta$. Then the whole drop $IZ$ lies **flat along** $V_2$, and all of it adds to the length. A shadow is longest when the stick lies along the ground (panel (b)).

![(a) Zero regulation: the drop IZ stands at right angles to V2, so E2 is no longer than V2. (b) Maximum regulation: IZ lies along V2, so the whole drop adds to the length](fig:em3-reg-zero-max)

```formula
**Zero regulation:** only at a **leading** pf, when $\varepsilon_r\cos\phi = \varepsilon_x\sin\phi$, i.e.
$$\tan\phi = \frac{\varepsilon_r}{\varepsilon_x}\quad(\text{leading}),\qquad \cos\phi = \frac{\varepsilon_x}{\varepsilon_z}$$
**Maximum regulation:** at a **lagging** pf with
$$\tan\phi = \frac{\varepsilon_x}{\varepsilon_r},\qquad\cos\phi = \frac{\varepsilon_r}{\varepsilon_z}$$
and its value is then $\varepsilon_z$ (the whole impedance drop lines up with $V_2$).
```

```example Worked example 4: maximum regulation
A transformer has $\varepsilon_r = \given{2\ \%}$ and $\varepsilon_x = \given{4\ \%}$. Find the maximum regulation and the pf at which it occurs.
:::given $\varepsilon_r = 2\ \%$, $\varepsilon_x = 4\ \%$
:::find maximum regulation and its pf
:::idea The drop is worst when the load has the same angle as the transformer itself. Then the whole impedance drop counts.
:::step Impedance drop. $\fx{\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}}$
$2^2 + 4^2 = 4 + 16 = 20$
$\sqrt{20} = 4.47\ \%$
:::step Maximum regulation equals $\varepsilon_z$.
$4.47\ \%$
:::step Power factor. $\fx{\cos\phi = \varepsilon_r/\varepsilon_z}$
$2 \div 4.47 = 0.447$ lagging
:::answer $\ans{4.47\ \%\ \text{at } 0.447\ \text{pf lagging}}$. Check with the formula: $\sin\phi = 4/4.47 = 0.894$; $2 \times 0.447 + 4 \times 0.894 = 0.894 + 3.578 = 4.47$ ✓. It is higher than the 4.0 % at 0.8 pf, as it must be.
:::more **Rowing straight against the current:** the whole force is lost.

**Wrong turns**
- 6%.
- cos φ = ε_x/ε_z: that is for zero regulation.
- Leading.

**In ohms:** tan φ = X/R = 2: the load angle equals the impedance angle: 63.4° ✓.

**Proof:** ε_z cos(θ − φ): greatest with φ = θ.

**What load is it?** E.g. a motor at start: pf 0.3 to 0.45!: exactly the worst: lights go dim when the pump starts: at 6 times the current: 27% drop: that is why start current is limited.

**Large transformer** with X/R = 20: maximum at pf 0.05: there ε_z ≈ ε_x.

**Sense check:** never above ε_z, whatever the load: if a result is larger, there is a mistake.
:::remember **Max = ε_z, at cos φ = ε_r/ε_z lagging.**
```

```example Worked example 5: the pf for zero regulation
For the same transformer ($\varepsilon_r = \given{2\ \%}$, $\varepsilon_x = \given{4\ \%}$), find the load power factor that gives zero regulation.
:::given $\varepsilon_r = 2\ \%$, $\varepsilon_x = 4\ \%$
:::find $\cos\phi$ for zero regulation
:::idea The rise by the reactance just wipes out the drop by the resistance. That needs a leading load.
:::step $\fx{\tan\phi = \varepsilon_r/\varepsilon_x}$ (leading)
$2 \div 4 = 0.5$
:::step $\fx{\cos\phi = \varepsilon_x/\varepsilon_z}$
$4 \div 4.47 = 0.894$
:::answer $\ans{0.894\ \text{pf leading}}$. Check: $\sin\phi = 2/4.47 = 0.447$; $2 \times 0.894 - 4 \times 0.447 = 1.789 - 1.789 = 0$ ✓. A little more leading than this, and the regulation turns negative (worked example 3 at 0.8 leading gave −0.8 %).
:::more **Two hands that hold each other in balance.**

**Wrong turns**
- 0.447.
- Lagging: both parts plus: never zero.
- tan φ = 2.

**Pair to remember:** maximum: cos φ = R/Z lagging; zero: cos φ = X/Z leading ✓: angles 63.4° and 26.6°: sum 90°.

**Exact value:** the sideways part (ε_x cos φ + ε_r sin φ) = 4.47: 4.47²/200 = 0.1%: so really zero is at slightly more leading: 0.884 or so: not asked.

**Practice:** a large transformer (X/R = 20): zero at pf 0.9988 leading: so nearly unity already gives a flat voltage: a hint for STATCOM operation.

**Capacitor needed** for a 16 kW load (pf 0.8 lag) to reach it: from +12 to −8 kVAr: 20 kVAr: more than for pf 1.

**In MCQ:** the word "leading" is half of the answer.
:::remember **tan φ = ε_r/ε_x, leading.**
```

## Regulation at part load, and from the test results

The drops are proportional to the current, so at a fraction $x$ of full load every term is $x$ times its full-load value. And lesson 4 gives $\varepsilon_r$ and $\varepsilon_z$ straight from the SC test, so regulation can be predicted without ever loading the transformer.

```example Worked example 6: from the SC test, at part load
The transformer of lesson 4, worked example 4, had $\varepsilon_r = \given{2.5\ \%}$ and $\varepsilon_z = \given{5\ \%}$ from its SC test. Find its regulation at $\given{75\ \%}$ of full load, $\given{0.8}$ pf lagging.
:::given $\varepsilon_r = 2.5\ \%$, $\varepsilon_z = 5\ \%$, $x = 0.75$, $\cos\phi = 0.8$ lagging
:::find % regulation
:::idea V_sc gives ε_z, not ε_x. Find ε_x by Pythagoras first. Drops grow in step with the load.
:::step Reactance drop. $\fx{\varepsilon_x = \sqrt{\varepsilon_z^2 - \varepsilon_r^2}}$
$5^2 - 2.5^2 = 25 - 6.25 = 18.75$
$\sqrt{18.75} = 4.33\ \%$
:::step Full-load regulation, lagging.
$2.5 \times 0.8 = 2.0$
$4.33 \times 0.6 = 2.6$
$2.0 + 2.6 = 4.6\ \%$
:::step At 75 % load, multiply by $x$.
$0.75 \times 4.6 = 3.45\ \%$
:::answer $\ans{\text{about } 3.45\ \%}$. Trap: putting $\varepsilon_z = 5$ in place of $\varepsilon_x$ (that gives 5 % at full load, too high).
:::more **A road's bumps are felt in step with speed, not with its square.**

**Wrong turns**
- ε_z in place of ε_x.
- x² = 0.5625: 2.6%.
- pf also multiplied with x.

**Check by volts:** 2000 V: 75% of 5 A = 3.75 A; × (10 · 0.8 + 17.3 · 0.6 = 18.4) = 69 V: 3.45% ✓.

**What goes with what?**

| quantity | with load x |
|---|---|
| voltage drop | x |
| copper loss | x² |
| iron loss | constant |
| output | x |

**At unity pf:** 0.75 × 2.5 = 1.9%.

**Largest at 75%:** 0.75 × 5 = 3.75%.

**The 5% on the plate** is ε_z ✓ "impedance voltage": the word "voltage" leads many to think of regulation: it is only its upper limit.
:::remember **Part load: × x (not x²).**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Regulation $= (V_{NL} - V_{FL})/V_{NL}$, primary voltage held constant.
- Regulation $\approx \varepsilon_r\cos\phi \pm \varepsilon_x\sin\phi$ (+ lagging, − leading); it comes from the shadows of $IR$ and $IX$ on $V_2$.
- **Zero regulation** is possible only at a **leading** pf: $\tan\phi = \varepsilon_r/\varepsilon_x$.
- Negative regulation (voltage rises on load) → leading pf.
- Maximum regulation $= \varepsilon_z$, at $\cos\phi = \varepsilon_r/\varepsilon_z$ lagging (load angle = impedance angle).
- At unity pf, regulation $= \varepsilon_r$.
- At a fraction $x$ of full load, regulation is $x$ times the full-load value.
```

```watchout
- Use $\varepsilon_x = \sqrt{\varepsilon_z^2 - \varepsilon_r^2}$; don't put $\varepsilon_z$ in place of $\varepsilon_x$.
- At a fraction $x$ of full load, regulation is $x$ times the full-load value (not $x^2$: that is for copper loss).
- Zero regulation at a **lagging** pf is impossible (both terms are positive).
- Do not swap the two conditions: zero needs $\tan\phi = R/X$ (leading), maximum needs $\tan\phi = X/R$ (lagging).
```

**Typical GATE-style question:** *"A transformer has equal per-unit resistance and reactance. Its regulation is zero at a power factor of…"* $\tan\phi = \varepsilon_r/\varepsilon_x = 1$, so $\phi = 45°$ and the pf is **0.707 leading**.
