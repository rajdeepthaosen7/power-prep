## Why a real transformer is not ideal

The ideal transformer of Chapter 1 had no losses and no voltage drops. A real one differs in four ways. The trick of this lesson is to treat each imperfection as a **small outside part** attached to a perfect transformer. Together they make the **equivalent circuit**, a diagram that behaves exactly like the real transformer. Once you have it, regulation (lesson 5) and efficiency (lesson 6) become simple circuit problems.

```formula
| Imperfection | What it does | Shown as |
|---|---|---|
| Winding **resistance** | $I^2R$ copper loss; a voltage drop | $R_1$, $R_2$ in **series** |
| **Leakage flux** (a little flux links only its own winding) | a reactive voltage drop | leakage reactances $X_1$, $X_2$ in **series** |
| **Core loss** | power lost even on no load | $R_0$ in **shunt** |
| Finite permeability | needs a magnetising current | $X_0$ in **shunt** |
```

Why series for some and shunt for others? Ask **which current flows through it**. The winding resistance and the leakage are **in the path of the winding current**, so they are in series: their effect grows with the load. The core loss and the magnetising need are set by the **voltage** (it fixes the flux), so they sit across the supply, in shunt: they are there even at no load. (The same "series or shunt" question sorts out the parts of a transmission line in Power Systems.)

![A real transformer drawn as an ideal transformer with six small outside parts: R1 and X1 for the primary, R0 and X0 for the core, R2 and X2 for the secondary](fig:em3-real-model)

### What is leakage flux?

Most of the flux made by the windings stays in the iron and links **both** windings. This is the **mutual flux** $\phi$, and it transfers the power. But a small part of each winding's flux takes a short cut through the air near the winding and links **only that winding**. This is the **leakage flux**.

![Mutual flux stays in the iron and links both windings; leakage flux closes through the air around one winding and links only that winding](fig:em3-leakage)

Why does some flux leak? The iron is much easier for flux than air (thousands of times), but air is not a perfect wall. Some lines of flux from the primary find it easier to loop round through the window and the air beside the coil than to go all the way round the core. Like water in a hose with a few small holes: most goes to the nozzle, a little sprays out on the way.

What does leakage flux do? It is made by the winding's **own** current, it rises and falls with that current, and it induces a voltage **only in that winding**. That is exactly what a small inductor in series with the winding does. So we show it as a series **leakage reactance**: $X_1$ for the primary, $X_2$ for the secondary. Two facts follow:

- Leakage flux passes mostly through **air**, which does not saturate. So $X_1$ and $X_2$ are **constant**, unlike $X_0$ (whose path is iron).
- Leakage flux is proportional to the **load current**, so the leakage drop grows with load. At no load it is almost nil.

Leakage is reduced by putting the LV and HV windings close together (one over the other, concentric) or by interleaving them (sandwich windings), so that very little air space is linked by one winding alone.

## The exact equivalent circuit

Now put every part in its place. The real transformer becomes: primary parts, then the core branch, then a perfect transformer, then secondary parts. One more step makes it a single simple circuit: **move the secondary parts across the perfect transformer to the primary side**. Then the perfect transformer has nothing left to do, and we can drop it. The result:

![Exact equivalent circuit referred to the primary](fig:em3-exact-circuit)

Read the figure from left to right:

1. The supply $V_1$ first meets the primary's own resistance $R_1$ and leakage reactance $X_1$.
2. Then comes the **shunt branch**, $R_0$ parallel to $X_0$. It draws the no-load current $I_0$ (lesson 2).
3. Then the secondary's $R_2'$ and $X_2'$, and finally the load, which sees $V_2'$.

The dashes (′) mean "**referred to the primary side**". That needs explaining, and it is the heart of this lesson.

## Referring quantities to one side

The primary and secondary are at different voltages. To draw them as **one** circuit, we pretend the secondary has been rewound with $N_1$ turns instead of $N_2$, so that the transformer becomes 1 : 1. The secondary values change, but **nothing that matters physically may change**: the same mmf on the core, the same volts per turn, the same copper loss, the same stored magnetic energy. Each rule below comes straight from one of these.

**1. Current, from the mmf balance.** The new winding must put the same ampere-turns on the core as the old one: $N_1I_2' = N_2I_2$. So
$$I_2' = I_2\,\frac{N_2}{N_1}$$

**2. Voltage, from volts per turn.** Every turn links the same flux, so the volts per turn stay the same: $V_2'/N_1 = V_2/N_2$. So
$$V_2' = V_2\,\frac{N_1}{N_2}$$

**3. Resistance, from power balance.** The copper loss in the secondary must stay the same: $I_2'^2R_2' = I_2^2R_2$. So
$$R_2' = R_2\left(\frac{I_2}{I_2'}\right)^2 = R_2\left(\frac{N_1}{N_2}\right)^2$$

**4. Reactance, from reactive power balance.** The reactive power (magnetic energy) of the leakage must stay the same: $I_2'^2X_2' = I_2^2X_2$. By the same steps, $X_2' = X_2(N_1/N_2)^2$.

**5. The load.** $Z_L' = \dfrac{V_2'}{I_2'} = \dfrac{V_2(N_1/N_2)}{I_2(N_2/N_1)} = \dfrac{V_2}{I_2}\left(\frac{N_1}{N_2}\right)^2 = Z_L\left(\frac{N_1}{N_2}\right)^2$. The same square, as it must be.

Why a **square** for impedances? Because the transformer acts on impedance **twice**: it multiplies the voltage by $N_1/N_2$ **and** divides the current by $N_1/N_2$, and impedance is voltage ÷ current. (Chapter 1, "Referring an impedance to the other side", shows the same thing for the ideal transformer.)

```formula
**Secondary referred to primary:**
$$R_2' = R_2\left(\frac{N_1}{N_2}\right)^2\qquad X_2' = X_2\left(\frac{N_1}{N_2}\right)^2\qquad Z_L' = Z_L\left(\frac{N_1}{N_2}\right)^2$$
$$V_2' = V_2\,\frac{N_1}{N_2}\qquad I_2' = I_2\,\frac{N_2}{N_1}$$
**Primary referred to secondary:** the same rules with $N_1$ and $N_2$ swapped, e.g. $R_1'' = R_1(N_2/N_1)^2$.
```

```remember
- **Impedances** go by the **square** of the turns ratio.
- **Voltages** go by the ratio. **Currents** go by the inverse ratio.
- Referring to the **HV** side makes impedances **bigger**; to the LV side, smaller.
- Powers (watts and VArs) **do not change** when referred: that is the whole point.
- A quick check: the per-unit value of an impedance is the **same** whichever side it is referred to.
```

```example Worked example 1: referring the secondary resistance
A $\given{2000/200\ \text{V}}$ transformer has a secondary resistance $R_2 = \given{0.02\ \Omega}$. Find $R_2$ referred to the HV side.
:::given $N_1/N_2 = 2000/200$, $R_2 = 0.02\ \Omega$
:::find $R_2'$
:::idea The same loss must come out on both sides. The HV side has a tenth of the current, so a hundred times the resistance.
:::step Turns ratio.
$2000 \div 200 = 10$
:::step Square it.
$10^2 = 100$
:::step Multiply. $\fx{R_2' = R_2(N_1/N_2)^2}$
$0.02 \times 100 = 2\ \Omega$
:::answer $\ans{R_2' = 2\ \Omega}$. Check by power: at 100 A in the 200 V winding the loss is $100^2 \times 0.02 = 200$ W; the referred current is 10 A, and $10^2 \times 2 = 200$ W ✓.
:::more **Changing money:** the value stays, the number on the notes changes.

**Wrong turns**
- × 10: ratio not squared.
- ÷ 100: wrong direction.
- Voltages referred with a², too: V × a, I ÷ a, Z × a².

**Which way?** The high side always has the bigger ohms ✓.

**In pu no referring at all:** 0.02/(200²/20,000 = 2 Ω) = 0.01; 2/(2000²/20,000 = 200) = 0.01 ✓ equal: the reason why power engineers love pu.

**Impedance matching:** 8 Ω loudspeaker to 800 Ω amplifier: a = 10: the same rule used on purpose.

**Series capacitor on one side:** X × a² means C ÷ a².

**Current transformer:** ratio 1/20: burden 1 Ω seen from the bar: 0.0025 Ω: that is why it does not disturb.
:::remember **To the HV side × a², to the LV side ÷ a².**
```

## The approximate equivalent circuit

The exact circuit is correct but awkward: the shunt branch sits in the middle, so the load current and the no-load current flow through different parts, and every calculation needs two loops.

Look at the sizes. The no-load current is only 2 to 5 % of the full-load current. So the extra drop that $I_0$ causes in $R_1$ and $X_1$ is a few percent of an already small drop (the whole $R_1 + jX_1$ drop is only 1 to 3 % of $V_1$). For example, 3 % of a 2 % drop is 0.06 % of the voltage: far below anything we can measure. So we lose almost nothing if we **move the shunt branch to the supply terminals**. Then the series parts are all in one line, carrying the same current $I_2'$, and they simply add:

![Approximate equivalent circuit](fig:em3-approx-circuit)

```formula
$$R_{01} = R_1 + R_2' = R_1 + R_2\left(\frac{N_1}{N_2}\right)^2\qquad X_{01} = X_1 + X_2'\qquad Z_{01} = \sqrt{R_{01}^2 + X_{01}^2}$$
(subscript 01 = "equivalent, referred to the primary".)
Referred to the secondary: $R_{02} = R_2 + R_1\left(\dfrac{N_2}{N_1}\right)^2 = R_{01}\left(\dfrac{N_2}{N_1}\right)^2$, and the same for $X_{02}$, $Z_{02}$.
```

For regulation we can go one step further and **drop the shunt branch altogether**: it is across the supply, so it changes the supply current a little but has no effect on the voltage reaching the load. What is left is just $R_{01} + jX_{01}$ in series between the supply and the load. This simplest circuit is the one used for **regulation** and the copper-loss part of **efficiency**, and its values come straight out of the OC and SC tests (lesson 4).

```example Worked example 2: equivalent resistance and reactance
A $\given{2000/200\ \text{V}}$ transformer has $R_1 = \given{2\ \Omega}$, $X_1 = \given{4\ \Omega}$, $R_2 = \given{0.02\ \Omega}$, $X_2 = \given{0.04\ \Omega}$. Find the equivalent resistance and reactance referred to the HV side, and then referred to the LV side.
:::given $(N_1/N_2)^2 = 100$
:::find $R_{01}$, $X_{01}$, $R_{02}$, $X_{02}$
:::idea Bring all to one side and add.
:::step Refer $R_2$.
$0.02 \times 100 = 2\ \Omega$
:::step Refer $X_2$.
$0.04 \times 100 = 4\ \Omega$
:::step Add. $\fx{R_{01} = R_1 + R_2'}$
$2 + 2 = 4\ \Omega$
:::step Add. $\fx{X_{01} = X_1 + X_2'}$
$4 + 4 = 8\ \Omega$
:::step Refer to the LV side: divide by 100. $\fx{R_{02} = R_{01}(N_2/N_1)^2}$
$4 \div 100 = 0.04\ \Omega$
$8 \div 100 = 0.08\ \Omega$
:::answer $\ans{R_{01} = 4\ \Omega,\ X_{01} = 8\ \Omega;\ R_{02} = 0.04\ \Omega,\ X_{02} = 0.08\ \Omega}$
:::more **All bills into one currency, then add.**

**Wrong turns**
- 2 + 0.02 = 2.02.
- R₀₂ = R₁ + R₂.
- Back with ÷10.

**Direct for LV:** 2/100 + 0.02 = 0.04 ✓.

**Good design:** both windings with equal pu resistance: 2 and 2 ✓: equal losses in both.

**dc or ac?** R measured with dc is smaller: skin and stray effects add 10 to 20% in large units.

**Leakage X** depends on the space between the windings: far apart: large X, small short-circuit current; close: small X, good regulation: the maker can choose: arc furnace transformers get large X.

**In per cent:** 4 × 10/2000 = 2%; 8 × 10/2000 = 4% ✓ next examples.

**Short-circuit current on the HV side:** 2000/8.94 = 224 A = 22 times rated.
:::remember **R₀₁ = R₁ + a²R₂.** Same for X.
```

```example Worked example 3: a load seen through the equivalent circuit
The transformer of worked example 2 has a $\given{4\ \Omega}$ resistive load on its 200 V side and $\given{2000\ \text{V}}$ on its HV side. Using the approximate circuit (shunt branch ignored), find the secondary terminal voltage.
:::given $R_{01} = 4\ \Omega$, $X_{01} = 8\ \Omega$, $Z_L = 4\ \Omega$ on the LV side, $V_1 = 2000$ V
:::find $V_2$
:::idea Seen from the HV side the load is 400 Ω. Then it is one series circuit. At the end go back over the ratio.
:::step Refer the load to the HV side. $\fx{Z_L' = Z_L \times 100}$
$4 \times 100 = 400\ \Omega$
:::step Total resistance in the loop.
$4 + 400 = 404\ \Omega$
:::step Total impedance. $\fx{|Z| = \sqrt{404^2 + 8^2}}$
$404^2 = 163\,216$
$163\,216 + 64 = 163\,280$
$\sqrt{163\,280} = 404.08\ \Omega$
:::step Current (HV side).
$2000 \div 404.08 = 4.950$ A
:::step Voltage across the referred load. $\fx{V_2' = I \times Z_L'}$
$4.950 \times 400 = 1980$ V
:::step Back to the LV side: divide by 10.
$1980 \div 10 = 198$ V
:::answer $\ans{V_2 \approx 198\ \text{V}}$ (instead of 200 V at no load). Sense check: the resistive drop is $4.95 \times 4 \approx 20$ V on the HV side, i.e. 1 %: the loss of 2 V on the LV side ✓.
:::more **A long hose with the nozzle at its end:** a bit of pressure is lost on the way.

**Wrong turns**
- Load left at 4 Ω on the HV side: a current of 177 A.
- V₂ = 1980 forgotten to divide.
- 404.08 rounded too early: 200 × 400/404.08 = 197.98 ✓ in one line: divider × 200.

**On the LV side directly:** 200 V behind 0.04 + j0.08, load 4: 200 × 4/|4.04 + j0.08| = 197.98 ✓ quicker.

**By regulation:** current 49.5 A (half load): drop 49.5 × 0.04 = 1.98 V ✓ X does nothing at pf 1.

**Load of the same size but inductive (j4):** 200 × 4/|0.04 + j4.08| = 196.1: X counts fully now.

**Capacitive −j4:** 200 × 4/3.92 = 204: rise.

**Power:** 9.8 kW; loss 98 W.
:::remember **Refer, solve, refer back.**
```

## Per-unit (percentage) drops

Nameplates and exam questions often give the impedance as a **percentage** rather than in ohms. It is the voltage drop at full-load current, as a fraction of rated voltage.

```definition
- $\varepsilon_r = \dfrac{I_{FL}R_{01}}{V_1}$: per-unit **resistance** drop. It also equals full-load copper loss ÷ kVA rating.
- $\varepsilon_x = \dfrac{I_{FL}X_{01}}{V_1}$: per-unit **reactance** drop.
- $\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}$: per-unit **impedance** drop (the "% impedance" on the nameplate).
```

Why is $\varepsilon_r$ also the copper loss as a fraction of the rating? Multiply the top and bottom by $I_{FL}$:
$$\varepsilon_r = \frac{I_{FL}R_{01}}{V_1} = \frac{I_{FL}^2R_{01}}{V_1I_{FL}} = \frac{\text{full-load copper loss}}{\text{rated VA}}$$

And why is it the same on both sides? $I_{FL}$ changes by the turns ratio one way, $V$ the other way, and $R$ by the ratio squared: the three changes cancel exactly.

```example Worked example 4: per-unit drops
The transformer of worked example 2 is rated $\given{20\ \text{kVA}}$, 2000/200 V. Find $\varepsilon_r$, $\varepsilon_x$, $\varepsilon_z$ and the full-load copper loss.
:::given $S = 20$ kVA, $V_1 = 2000$ V, $R_{01} = 4\ \Omega$, $X_{01} = 8\ \Omega$
:::find $\varepsilon_r$, $\varepsilon_x$, $\varepsilon_z$, $P_{cu,FL}$
:::idea Drops as a share of the rated voltage are the same on both sides. And pu resistance is also the full-load copper loss in pu.
:::step Full-load HV current. $\fx{I_{FL} = S/V_1}$
$20\,000 \div 2000 = 10$ A
:::step $\fx{\varepsilon_r = I_{FL}R_{01}/V_1}$
$10 \times 4 = 40$ V
$40 \div 2000 = 0.02$
:::step $\fx{\varepsilon_x = I_{FL}X_{01}/V_1}$
$10 \times 8 = 80$ V
$80 \div 2000 = 0.04$
:::step $\fx{\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}}$
$0.0004 + 0.0016 = 0.0020$
$\sqrt{0.0020} = 0.0447$
:::step Copper loss. $\fx{I_{FL}^2R_{01}}$
$10^2 \times 4 = 400$ W
:::answer $\ans{\varepsilon_r = 2\ \%,\ \varepsilon_x = 4\ \%,\ \varepsilon_z = 4.47\ \%,\ P_{cu,FL} = 400\ \text{W}}$. Check: $400/20\,000 = 2\ \%$ = $\varepsilon_r$ ✓. (We use this transformer again in lesson 5.)
:::more **The same percentage on each side of the scale.**

**Wrong turns**
- ε_z = 2 + 4 = 6.
- With LV current and HV ohms.
- Copper loss = ε_z × S.

**What does each number tell?** ε_r: copper loss in pu, regulation at pf 1; ε_x: regulation at pf 0; ε_z: short-circuit current = 1/0.0447 = 22 × rated; SC test voltage 4.47% = 89 V.

**On the name plate** only "%Z = 4.47" is written: for a small unit R matters, for large ones Z ≈ X (10 to 15%).

**Parallel running:** two units share the load as 1/Z(pu): equal %Z wanted; also equal X/R.

**At another base** (100 MVA): × S_new/S_old: fault calculations ✓.

**Voltage unit:** 2000 V × 4.47%: with the secondary shorted one needs only 89 V for full current.
:::remember **ε_r = P_cu/S.**
```

```remember
The **% impedance** is also the voltage that, applied to one winding with the other shorted, drives **full-load current** (the SC test voltage, lesson 4). A 5 % impedance transformer on a dead short at rated voltage would carry $1/0.05 = 20$ times full-load current.
```

## On-load phasor diagrams

The equivalent circuit is a set of rules; the phasor diagram is its picture. We build it for the exact circuit referred to the primary, for a **lagging** load (the usual case), walking from the load back to the supply.

One point about signs first. In lesson 2 we drew the induced emf $E_1$ 90° **behind** the flux, and the supply voltage $V_1 = -E_1$ 90° **ahead**. In the circuit, $E_1$ is the voltage **across** the shunt branch, measured + at the top like any terminal voltage: it is the voltage that balances the induced emf (lesson 2's $-E_1$). So in this diagram $E_1$ points the **same way as $V_1$** (nearly), and the flux is 90° **behind** it.

![Full on-load phasor diagram for a lagging load, referred to the primary: from V2′ add the secondary drops to get E1, add I0 to I2′ to get I1, then add the primary drops to get V1](fig:em3-onload-full)

1. **$V_2'$**, the load voltage, along the horizontal: the reference.
2. **$I_2'$** lags $V_2'$ by the load angle $\phi_2$.
3. **Secondary drops.** $I_2'R_2'$ is **along** $I_2'$ (a resistor's voltage is in step with its current). $I_2'X_2'$ is **90° ahead** of $I_2'$ (an inductor's voltage leads its current). Add both to the tip of $V_2'$: the end point is $E_1 = V_2' + I_2'(R_2' + jX_2')$.
4. **The flux** is 90° behind $E_1$. $I_\mu$ lies **along** the flux; $I_w$ lies **along** $E_1$. Their sum is $I_0$ (lesson 2).
5. **Primary current.** $I_1 = I_2' + I_0$ (complete the parallelogram).
6. **Primary drops.** $I_1R_1$ along $I_1$, then $I_1X_1$ 90° ahead of $I_1$, added to the tip of $E_1$. The end point is $V_1 = E_1 + I_1(R_1 + jX_1)$.

In a real transformer the drops are only 1 to 5 % of the voltages, so a true-scale drawing would show nothing; the figure blows them up.

### Lagging, unity and leading loads

The effect of the load's power factor is clearest in the simplest circuit: all of $R$ and $X$ lumped on one side (here the secondary, $R = R_{02}$, $X = X_{02}$), the shunt branch dropped. The source behind them, referred to the secondary, is just the **no-load secondary voltage**; call it $E_2$. The rule is $E_2 = V_2 + I_2R + jI_2X$.

![The same drops IR and IX added to V2 for a lagging, a unity and a leading load: E2 ends up well above V2, a little above it, or even below it](fig:em3-onload-pf)

- **(a) Lagging pf.** $I_2$ is below $V_2$. The $IR$ arrow points down-right, the $IX$ arrow up-right: both push the tip **outward**, so $E_2$ is clearly **longer** than $V_2$. The voltage falls a lot on load.
- **(b) Unity pf.** $I_2$ is along $V_2$. $IR$ adds straight on; $IX$ is at right angles and only tilts $E_2$. $E_2$ is **a little** longer than $V_2$.
- **(c) Leading pf.** $I_2$ is above $V_2$. Now $IX$, 90° ahead of $I_2$, points **up and backwards**. It pulls the tip back, so $E_2$ can be **shorter** than $V_2$: the voltage **rises** on load.

Lesson 5 turns these three pictures into one formula for the voltage regulation.

## The transformer as coupled coils

Leakage can also be described by self and mutual inductances (Electric Circuits, "Coupled circuits"). Let $L_1$, $L_2$ be the self-inductances (henry) and $M$ the mutual inductance. Ignore resistance and short the secondary ($V_2 = 0$):

1. Secondary loop: $0 = j\omega L_2I_2 + j\omega MI_1$, so $I_2 = -\dfrac{M}{L_2}I_1$.
2. Primary: $V_1 = j\omega L_1I_1 + j\omega MI_2$.
3. Substitute $I_2$: $V_1 = j\omega L_1I_1 - j\omega\dfrac{M^2}{L_2}I_1 = j\omega\left(L_1 - \dfrac{M^2}{L_2}\right)I_1$.

The source sees an inductance $L_1 - M^2/L_2$. With perfect coupling ($M^2 = L_1L_2$) it would be **zero**: a dead short, as for an ideal transformer. Whatever is left is due to the leakage.

```formula
$$L_{eff} = L_1 - \frac{M^2}{L_2} = L_1(1 - k^2),\qquad k = \frac{M}{\sqrt{L_1L_2}}$$
This is the leakage inductance seen from the primary with the secondary shorted, i.e. during an SC test. $k$ = coupling coefficient (1 = no leakage).
```

```example Worked example 5: effective inductance with the secondary shorted (APSC-type)
A transformer has $L_1 = \given{500\ \text{mH}}$, $L_2 = \given{200\ \text{mH}}$ and $M = \given{240\ \text{mH}}$. Find the inductance seen by the source when the secondary is shorted (winding resistances neglected).
:::given $L_1 = 500$ mH, $L_2 = 200$ mH, $M = 240$ mH
:::find $L_{eff}$
:::idea The shorted secondary works against the flux and takes most of it away. What is left is leakage.
:::step Square $M$.
$240^2 = 57\,600$
:::step Divide by $L_2$. $\fx{M^2/L_2}$
$57\,600 \div 200 = 288$ mH
:::step Subtract from $L_1$. $\fx{L_{eff} = L_1 - M^2/L_2}$
$500 - 288 = 212$ mH
:::answer $\ans{L_{eff} = 212\ \text{mH}}$. Check with $k$: $L_1L_2 = 100\,000$, $\sqrt{100\,000} = 316.2$, $k = 240/316.2 = 0.759$, $k^2 = 0.576$, and $500 \times (1 - 0.576) = 212$ ✓.
:::more **The shorted coil says "no" to every change of flux:** only what does not reach it is left.

**Wrong turns**
- L₁ − M = 260.
- L₁ − L₂.
- M²/L₁ subtracted.

**By equations:** 0 = jωL₂I₂ + jωMI₁: I₂ = −(M/L₂)I₁: put into the first ✓.

**Extremes:** k = 1: 0: ideal: the short circuit passes fully; k = 0: 500: no effect.

**With an open secondary:** 500 mH.

**With a load R:** in between, frequency-dependent.

**From this comes the leakage** σ = 1 − k² = 0.424: huge here; real transformers 0.002 or so.

**T-equivalent:** L₁ − M = 260, L₂ − M = −40 (!), M = 240: negative inductance is only arithmetic: 260 + (−40 ∥ 240) = 260 − 48 = 212 ✓.

**Used in:** measuring M: two readings (open, shorted); induction cooker: pot = shorted turn.
:::remember **L₁ − M²/L₂ = L₁(1 − k²).**
```

## Why the flux falls slightly with load

In the exact circuit, $E_1 = V_1 - I_1(R_1 + jX_1)$. As load rises, $I_1$ rises, the drop grows, and $E_1$ falls a little. Since $\phi_m$ is proportional to $E_1$ (lesson 1), the **core flux decreases slightly as load increases**. (In an ideal transformer it would stay exactly constant.) The fall is only a percent or so, which is why we still treat the iron loss as **constant** at all loads.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Series elements: $R_1, X_1, R_2, X_2$ (copper loss, leakage). Shunt: $R_0, X_0$ (core loss, magnetising).
- Leakage flux links only its own winding → **leakage reactance**; its path is mostly air, so it is constant.
- Refer impedances by the **square** of the turns ratio; voltages by the ratio; currents by the inverse ratio. Powers do not change.
- Approximate circuit: shunt branch moved to the supply; $R_{01} = R_1 + R_2'$, $X_{01} = X_1 + X_2'$.
- $\varepsilon_r$ = full-load copper loss ÷ rating; % impedance = SC voltage as % of rated.
- Lagging load: $E_2 > V_2$; leading load: $E_2$ can be less than $V_2$.
- Secondary shorted: $L_{eff} = L_1 - M^2/L_2 = L_1(1 - k^2)$.
- Flux of a practical transformer **decreases slightly** with load.
```

```watchout
- Impedances use the **square** of the turns ratio; voltages and currents do not.
- Referring to the HV side makes impedances **bigger**.
- In the approximate circuit the shunt branch is at the **supply** terminals, not at the load.
```

**Typical GATE-style question:** *"A 2000/200 V transformer has $R_1 = 1.5\ \Omega$ and $R_2 = 0.025\ \Omega$. The equivalent resistance referred to the HV side is…"* $R_2' = 0.025 \times 100 = 2.5\ \Omega$, so $R_{01} = 1.5 + 2.5 = $ **4 Ω**.
