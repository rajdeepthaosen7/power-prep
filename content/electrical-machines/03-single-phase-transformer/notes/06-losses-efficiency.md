## Only two kinds of loss

A transformer has no moving parts, so **no friction or windage loss**. That is why its efficiency is so high, 95 to 99 %, the highest of any machine. Follow the power through it: it comes in at the primary, and only two things are taken out of the stream on the way to the load.

![Power flow in a transformer: from the input, the iron loss leaves in the core and the copper loss leaves in the windings; the rest is the output](fig:em3-power-flow)

```formula
| Loss | Where | Depends on | Found by |
|---|---|---|---|
| **Iron (core) loss** $P_i$ = hysteresis + eddy current | core | voltage and frequency; **constant** at all loads | **OC test** |
| **Copper loss** $P_{cu} = I_1^2R_1 + I_2^2R_2$ | windings | **(load current)²** | **SC test** |
```

**Why the iron loss is constant.** It depends on the flux, and lesson 1 showed that the flux is fixed by the supply's V/f, not by the load. The supply voltage and frequency stay the same from no load to full load, so the iron loss stays the same too. (The flux falls very slightly with load, lesson 3, but the change is too small to matter.) This is why it is also called the **constant loss**.

**Why the copper loss goes as load squared.** It is $I^2R$, and the current is proportional to the load (at fixed voltage, kVA = V × I). At a fraction $x$ of full load the current is $x$ times full-load current, so the copper loss is $x^2$ times its full-load value. It is the **variable loss**.

```formula
$$P_h = k_h f B_m^{1.6}\qquad P_e = k_e f^2 B_m^2 t^2\quad(t = \text{lamination thickness})$$
At a fraction $x$ of full load: $P_{cu} = x^2 P_{cu,FL}$, while $P_i$ stays the same.
```

```example Worked example 1: losses at three-quarter load (APSC-type)
A transformer has full-load copper loss $\given{1200\ \text{W}}$ and iron loss $\given{400\ \text{W}}$. Find the copper and iron losses at $\given{75\ \%}$ load.
:::given $P_{cu,FL} = 1200$ W, $P_i = 400$ W, $x = 0.75$
:::find $P_{cu}$ and $P_i$ at 75 % load
:::idea The iron does not notice the load, as the voltage stays. The copper feels the square of the current.
:::step Square the load fraction.
$0.75^2 = 0.5625$
:::step Copper loss. $\fx{P_{cu} = x^2P_{cu,FL}}$
$0.5625 \times 1200 = 675$ W
:::step Iron loss does not change with load.
$400$ W
:::answer $\ans{675\ \text{W and } 400\ \text{W}}$. Trap: $0.75 \times 1200 = 900$ W (forgetting the square).
:::more **Rent stays, petrol goes with the square of the speed.**

**Wrong turns**
- 900.
- Iron loss 300 or 225.
- 75% of 1600.

**Total:** 1075 W.

**At 125%:** 1875 + 400: windings 56% more heat: only for an hour.

**Where is the best load?** √(400/1200) = 0.577.

**When does the iron loss change?** With voltage (and frequency) only.

**In the exam's other direction:** "total loss at full load 1600, at half load 700: separate": x² difference: 0.75 P_cu = 900: 1200 ✓, iron 400 ✓: two equations.

**Hot-spot thinking:** oil temperature follows the total loss, winding above oil follows the copper loss: overload is a matter of time constants: oil 3 h, winding 10 min.
:::remember **P_cu = x² · P_FL; P_i fixed.**
```

## Efficiency

Efficiency is output ÷ input. The input is the output plus the losses, so

$$\eta = \frac{\text{output}}{\text{output} + \text{losses}}$$

This form is better than measuring input and output directly. Both are large and nearly equal (98 % apart), so a 1 % error in either meter would swamp the answer. The losses are small and can be measured accurately by the OC and SC tests (lesson 4).

Now write each part at a fraction $x$ of full load. The output is $x\,S\cos\phi$ ($S$ = rated VA). The losses are $P_i + x^2P_{cu,FL}$.

```formula
$$\eta = \frac{\text{output}}{\text{output} + \text{losses}} = \frac{x\,S\cos\phi}{x\,S\cos\phi + P_i + x^2P_{cu,FL}}$$
$S$ = kVA rating, $x$ = fraction of full load, $\cos\phi$ = load power factor.
```

```example Worked example 2: efficiency at full load and half load
A $\given{50\ \text{kVA}}$ transformer has iron loss $\given{500\ \text{W}}$ and full-load copper loss $\given{800\ \text{W}}$. Find its efficiency at full load and at half load, both at $\given{0.8}$ pf.
:::given $S = 50$ kVA, $P_i = 500$ W, $P_{cu,FL} = 800$ W, $\cos\phi = 0.8$
:::find $\eta$ at $x = 1$ and $x = 0.5$
:::idea At half load: half the output, a quarter of the copper loss, the full iron loss.
:::step Full-load output.
$50{,}000 \times 0.8 = 40{,}000$ W
:::step Full-load losses.
$500 + 800 = 1300$ W
:::step $\eta$ at full load.
$40{,}000 + 1300 = 41{,}300$
$40{,}000 \div 41{,}300 = 0.9685$
:::step Half-load output.
$0.5 \times 40{,}000 = 20{,}000$ W
:::step Half-load copper loss.
$0.5^2 = 0.25$
$0.25 \times 800 = 200$ W
:::step Half-load losses.
$500 + 200 = 700$ W
:::step $\eta$ at half load.
$20{,}000 + 700 = 20{,}700$
$20{,}000 \div 20{,}700 = 0.9662$
:::answer $\ans{\eta_{FL} \approx 96.9\ \%,\ \eta_{HL} \approx 96.6\ \%}$. At half load the copper loss fell to a quarter, but the iron loss stayed, so the efficiency dropped a little.
:::more **A bus half full:** the driver costs the same, the petrol less.

**Wrong turns**
- 50,000 as output at pf 0.8.
- Half-load copper 400.
- Iron loss halved.
- η = (out − loss)/out.

**Best load:** √(500/800) = 0.79: η = 31,623/(31,623 + 1000) = 96.93%: between: the curve is flat.

**At 10%:** 4000/(4000 + 508) = 88.7%: here it falls steeply.

**Why is it so high?** No moving parts, no air gap: large units 99.7%.

**Small difference, big money:** 0.3% of 500 MVA = 1.5 MW.

**How to calculate safely with the GATE calculator:** η = 1/(1 + loss/out): 1/(1 + 0.0325) = 0.96852.

**By input and output meters** one could never see it: 0.5% meters: therefore by losses.
:::remember **η = x S cos φ/(x S cos φ + P_i + x² P_cu).**
```

## When is efficiency the highest?

![Losses and efficiency against load](fig:em3-efficiency)

Look at the figure. At light load the fixed iron loss is large compared with the tiny output, so the efficiency is poor. At heavy load the copper loss, growing as $x^2$, takes over. The best point lies where the two loss lines **cross**. Let us see why, first in words and then by calculus.

**In words.** Look at the losses **per unit of output**. Divide the losses by $x$: $\dfrac{P_i}{x} + xP_{cu,FL}$. The first part (iron loss shared over more output) **falls** as load rises; the second part **rises**. It is like sharing a fixed taxi fare among friends while each friend also pays a growing toll: the cost per person is lowest when the shared part and the growing part are equal. The best point is where $\dfrac{P_i}{x} = xP_{cu,FL}$, i.e. $x^2P_{cu,FL} = P_i$.

**By calculus.** Work with the secondary current $I_2$ (amperes), at fixed terminal voltage $V_2$ and power factor $\cos\phi$. Let $R_{02}$ be the equivalent resistance referred to the secondary, so the copper loss is $I_2^2R_{02}$.

1. $\eta = \dfrac{V_2I_2\cos\phi}{V_2I_2\cos\phi + P_i + I_2^2R_{02}}$.
2. Divide the top and the bottom by $I_2$: $\eta = \dfrac{V_2\cos\phi}{V_2\cos\phi + \dfrac{P_i}{I_2} + I_2R_{02}}$.
3. The top is fixed. So $\eta$ is largest when the bottom is smallest, that is, when $y = \dfrac{P_i}{I_2} + I_2R_{02}$ is smallest.
4. Differentiate: $\dfrac{dy}{dI_2} = -\dfrac{P_i}{I_2^2} + R_{02}$.
5. Set it to zero: $R_{02} = \dfrac{P_i}{I_2^2}$, i.e. $I_2^2R_{02} = P_i$.
6. Check it is a minimum: $\dfrac{d^2y}{dI_2^2} = \dfrac{2P_i}{I_2^3}$, which is positive. ✓

$I_2^2R_{02}$ is the copper loss at that current. So: **efficiency is maximum when the copper loss equals the iron loss** (the variable loss equals the constant loss).

**Which load is that?** At a fraction $x$ of full load the copper loss is $x^2P_{cu,FL}$. Set it equal to $P_i$ and solve: $x^2 = P_i/P_{cu,FL}$, so $x = \sqrt{P_i/P_{cu,FL}}$. The load in kVA is $x$ times the rating. At that point the total loss is simply $2P_i$, which gives the value of the maximum efficiency.

```formula
$$\eta_{max}\ \text{when}\ \ x^2P_{cu,FL} = P_i\qquad\Longleftrightarrow\qquad\textbf{copper loss = iron loss}$$
$$x = \sqrt{\frac{P_i}{P_{cu,FL}}}\qquad \text{kVA at } \eta_{max} = S\sqrt{\frac{P_i}{P_{cu,FL}}}\qquad I_2 \text{ at } \eta_{max} = I_{2,FL}\sqrt{\frac{P_i}{P_{cu,FL}}}$$
$$\eta_{max} = \frac{x\,S\cos\phi}{x\,S\cos\phi + 2P_i}$$
```

(The same rule held for the DC machine: variable loss = constant loss.)

```example Worked example 3: load for maximum efficiency (APSC-type)
A $\given{200\ \text{kVA}}$ transformer has constant (iron) loss $\given{900\ \text{W}}$ and full-load copper loss $\given{1600\ \text{W}}$. At what load is its efficiency maximum, and what is that efficiency at unity pf?
:::given $S = 200$ kVA, $P_i = 900$ W, $P_{cu,FL} = 1600$ W, $\cos\phi = 1$
:::find load at $\eta_{max}$, and $\eta_{max}$
:::idea The best load is where the copper loss has just grown up to the iron loss.
:::step Ratio of losses.
$900 \div 1600 = 0.5625$
:::step Square root. $\fx{x = \sqrt{P_i/P_{cu,FL}}}$
$\sqrt{0.5625} = 0.75$
:::step Load.
$0.75 \times 200 = 150$ kVA
:::step Output at unity pf.
$150{,}000$ W
:::step Losses: copper loss = iron loss, so total $= 2P_i$.
$2 \times 900 = 1800$ W
:::step $\fx{\eta_{max} = \text{output}/(\text{output} + 2P_i)}$
$150{,}000 + 1800 = 151{,}800$
$150{,}000 \div 151{,}800 = 0.9881$
:::answer $\ans{150\ \text{kVA (three-quarter load)},\ \eta_{max} \approx 98.8\ \%}$. Check: copper loss at 0.75 load $= 0.5625 \times 1600 = 900$ W = iron loss ✓.
:::more **The scales are level:** here the machine is at its best.

**Wrong turns**
- 0.5625 × 200 = 112.5 kVA: root forgotten.
- √(1600/900) = 133%.
- Losses 900 only once.

**9, 16 → 3, 4:** examiners take squares: if the root is ugly, check the ratio.

**Neighbours:** full load: 200/(202.5) = 98.77%; 98.81 at best: tiny gain: but over 30 years it pays.

**Power or distribution transformer?** Best at 75%: between: power transformers in stations: near full load; village transformers: 50% or lower.

**If the voltage falls 10%:** iron 729: best x = 0.675 in current.

**At which load is efficiency 98%?** Two answers: quadratic: 0.24 and beyond 1: two loads with equal η always have x₁x₂ = x_max² ✓ example 6.
:::remember **x = √(P_i/P_cu). Losses there = 2P_i.**
```

```example Worked example 4: from OC and SC test results (APSC-type)
An OC test gives a no-load loss of $\given{36\ \text{W}}$. An SC test at $\given{80\ \%}$ of rated current gives $\given{64\ \text{W}}$. At what fraction of rated current is the efficiency maximum?
:::given $P_i = 36$ W, $W_{sc} = 64$ W at $0.8$ rated current
:::find $x$ for $\eta_{max}$
:::idea First bring the SC loss to full load, then compare with the iron loss.
:::step Full-load copper loss (lesson 4: scale by current squared).
$0.8^2 = 0.64$
$64 \div 0.64 = 100$ W
:::step Ratio.
$36 \div 100 = 0.36$
:::step Square root.
$\sqrt{0.36} = 0.6$
:::answer $\ans{60\ \%\ \text{of rated current}}$. Check: at 0.6 the copper loss is $0.36 \times 100 = 36$ W = iron loss ✓.
:::more **First make the two weights comparable, then balance.**

**Wrong turns**
- √(36/64) = 0.75: the trap: "looks so neat".
- 0.75 × 0.8 = 0.6 ✓ right by another way: 0.75 of the **test** current: a good shortcut!
- 64 × 0.64.

**General:** x = x_test·√(P_i/W_sc) ✓.

**η there:** for a 5 kVA unit: 3000/(3072) = 97.7%.

**Is copper loss at 80% to be corrected for heat?** Not in exams.

**Continuation:** "efficiency at full load pf 0.8": 4000/(4000 + 136) = 96.7%.

**Neat numbers** 36, 64, 100 are built so that both ways give a clean answer: the wrong one too: so always say aloud: "at which current was the SC test?"
:::remember **Copper to full load first: ÷ 0.8².**
```

## Power factor and the maximum efficiency

Look again at the condition: $x = \sqrt{P_i/P_{cu,FL}}$. The power factor does not appear in it. That is because both losses depend only on volts and amps, never on the power factor (the same reason the rating is in kVA, lesson 1). So the **load in kVA** at which the efficiency peaks is the same at every power factor.

But the **height** of the peak does depend on the pf: at a lower pf the same kVA (and so the same losses) gives less useful output in watts, so the efficiency is lower.

![Efficiency against load for the same transformer at three power factors: every curve peaks at the same load, but the peak is highest at unity pf](fig:em3-eta-pf)

```example Worked example 5: the same peak at two power factors
For the transformer of worked example 3 ($\given{200\ \text{kVA}}$, $P_i = \given{900\ \text{W}}$, $P_{cu,FL} = \given{1600\ \text{W}}$), find $\eta_{max}$ at $\given{0.8}$ pf.
:::given $x = 0.75$ (from worked example 3; independent of pf), $\cos\phi = 0.8$
:::find $\eta_{max}$ at 0.8 pf
:::idea The power factor changes the output, not the losses. So the best load stays where it is.
:::step Output. $\fx{x\,S\cos\phi}$
$0.75 \times 200{,}000 = 150{,}000$ VA
$150{,}000 \times 0.8 = 120{,}000$ W
:::step Losses (still $2P_i$).
$1800$ W
:::step Efficiency.
$120{,}000 + 1800 = 121{,}800$
$120{,}000 \div 121{,}800 = 0.9852$
:::answer $\ans{\eta_{max} \approx 98.5\ \%}$ at 0.8 pf, against 98.8 % at unity pf. Same load (150 kVA), lower peak ✓.
:::more **The same car on the same road, less cargo:** the best speed stays.

**Wrong turns**
- New x with 0.8 in it.
- 98.8 × 0.8 = 79%.
- Losses × 0.8.

**General formula:** η_max = xS cos φ/(xS cos φ + 2P_i).

**At pf 0:** η = 0: no useful power, but all losses.

**So the highest of all** efficiencies: pf 1 and x = 0.75.

**Two different questions:** "maximum with load" (x) and "maximum with pf" (always 1).

**Backwards:** "η_max = 98.5% at 0.8 pf, 150 kVA: iron loss?" loss = 120(1/0.985 − 1) = 1.83 kW: half: 0.91 ✓.

**Graph:** a family of curves with peaks on one vertical line, one above the other: a picture question.
:::remember **pf moves the height of the peak, not its place.**
```

## Same efficiency at two loads

Sometimes a question says the efficiency is the **same** at two loads $x_1$ and $x_2$. That fixes the ratio of the losses. Equal efficiency means equal losses per unit output (as in the "in words" argument above):

1. $\dfrac{P_i}{x_1} + x_1P_{cu,FL} = \dfrac{P_i}{x_2} + x_2P_{cu,FL}$
2. Collect the $P_i$ terms on one side: $P_i\left(\dfrac{1}{x_1} - \dfrac{1}{x_2}\right) = P_{cu,FL}(x_2 - x_1)$
3. The bracket is $\dfrac{x_2 - x_1}{x_1x_2}$. Cancel $(x_2 - x_1)$ from both sides (the loads are different, so it is not zero): $\dfrac{P_i}{x_1x_2} = P_{cu,FL}$, i.e. $P_i = x_1x_2\,P_{cu,FL}$.
4. The maximum is at $x = \sqrt{P_i/P_{cu,FL}} = \sqrt{x_1x_2}$: the **geometric mean** of the two loads. The efficiency curve rises to its peak and falls again, and the two equal points sit on either side of the peak.

```example Worked example 6: equal efficiency at full load and 64 % load
A transformer has the same efficiency at full load and at $\given{64\ \%}$ load. At what load is its efficiency maximum, and how does its full-load copper loss compare with its iron loss?
:::given $x_1 = 1$, $x_2 = 0.64$, same efficiency
:::find $x$ at $\eta_{max}$; $P_{cu,FL}$ against $P_i$
:::idea The peak lies between the two equal points, at their geometric mean.
:::step $\fx{x = \sqrt{x_1x_2}}$
$1 \times 0.64 = 0.64$
$\sqrt{0.64} = 0.8$
:::step $\fx{P_i = x_1x_2P_{cu,FL}}$
$P_i = 0.64\,P_{cu,FL}$
:::step Turn it round.
$P_{cu,FL} = P_i \div 0.64 = 1.5625\,P_i$
:::answer $\ans{\eta_{max}\ \text{at } 80\ \%\ \text{load};\ P_{cu,FL} \approx 1.56\,P_i}$. Whenever the maximum lies **below** full load, the full-load copper loss is **more** than the iron loss.
:::more **A hill symmetrical in ratio, not in distance:** 64% and 100% lie equally far from 80% by factor 1.25.

**Wrong turns**
- Mean 82%.
- P_i = 1.56P_cu.
- pf needed: no: the same at both.

**Proof:** loss per output: P_i/x + xP_cu equal at both: P_i(1/x₂ − 1/x₁) = P_cu(x₁ − x₂) → P_i/P_cu = x₁x₂ ✓.

**With numbers:** P_cu = 1000, P_i = 640, 100 kVA: 1.0: 1640/100; 0.64: 640 + 410 = 1050/64 = 16.4 ✓ equal.

**Other pairs:** 50% and 100%: 70.7%, P_i = ½P_cu; a very frequent question: "same efficiency at full and half load".

**If also the efficiency is given** (say 98% at 100 kVA, pf 1): loss 2.04 kW = P_i + P_cu = 1.64P_cu: P_cu = 1.24, P_i = 0.8 kW: complete solution.
:::remember **x_max = √(x₁x₂), P_i/P_cu = x₁x₂.**
```

```remember
- If the efficiency is the **same** at two loads $x_1$ and $x_2$, the maximum is at $x = \sqrt{x_1x_2}$, and $P_i = x_1x_2\,P_{cu,FL}$.
- Maximum efficiency below full load ($x < 1$) → $P_{cu,FL} > P_i$. Maximum exactly at full load → $P_{cu,FL} = P_i$.
- The **load** (kVA) at which $\eta_{max}$ occurs does **not** depend on the pf. The **value** of $\eta_{max}$ is highest at **unity** pf (more output for the same losses).
```

## All-day (energy) efficiency
<!-- gate: skip -->

A **distribution transformer** (the one on the pole near your house) is switched on all 24 hours, but it is fully loaded only for a few hours each evening. Its **iron loss runs all day**, even at 3 a.m. when nobody uses power, while its copper loss is large only for those few hours.

![A day's load on a distribution transformer: the iron loss (blue strip) runs all 24 hours; the copper loss comes only with the load](fig:em3-allday-load)

So the ordinary (power) efficiency at full load does not tell the true story: it describes a moment, not a day. We judge it by **energy** over a whole day, because the electricity board pays for energy (kWh) lost, not for a moment's watts:

```formula
$$\eta_{\text{all-day}} = \frac{\text{energy output in 24 h (kWh)}}{\text{energy output} + \text{energy lost in 24 h (kWh)}}$$
Energy lost $= 24P_i + \sum (\text{copper loss} \times \text{hours})$ at each load, with copper loss $= x^2P_{cu,FL}$.
```

```example Worked example 7: all-day efficiency
A $\given{100\ \text{kVA}}$ distribution transformer has iron loss $\given{1\ \text{kW}}$ and full-load copper loss $\given{2\ \text{kW}}$. In a day it runs: full load for $\given{6\ \text{h}}$, half load for $\given{10\ \text{h}}$, no load for $\given{8\ \text{h}}$ (the day in the figure above), all at unity pf. Find the all-day efficiency.
:::given $S = 100$ kVA, $P_i = 1$ kW, $P_{cu,FL} = 2$ kW, unity pf
:::find $\eta_{\text{all-day}}$
:::idea A distribution transformer is on all day, loaded only some hours. So count energy, and iron loss for 24 hours.
:::step Output energy at full load.
$100 \times 6 = 600$ kWh
:::step Output energy at half load.
$50 \times 10 = 500$ kWh
:::step Total output.
$600 + 500 = 1100$ kWh
:::step Iron loss energy (all 24 h).
$1 \times 24 = 24$ kWh
:::step Copper loss energy at full load.
$2 \times 6 = 12$ kWh
:::step Copper loss at half load: $0.25 \times 2 = 0.5$ kW, for 10 h.
$0.5 \times 10 = 5$ kWh
:::step Total losses.
$24 + 12 + 5 = 41$ kWh
:::step $\fx{\eta = \text{output}/(\text{output} + \text{losses})}$
$1100 + 41 = 1141$
$1100 \div 1141 = 0.964$
:::answer $\ans{\eta_{\text{all-day}} \approx 96.4\ \%}$. Its full-load (power) efficiency is $100/(100 + 1 + 2) = 97.1\ \%$, higher. Notice the iron loss (24 kWh) is the biggest loss of the day.
:::more **A watchman paid for 24 hours, porters only by work.**

**Wrong turns**
- Iron loss for 16 h only.
- Half load: 1 kW copper instead of 0.5.
- Efficiencies averaged.
- kVA × h with pf ≠ 1: multiply by pf.

**Compare:** full load 100/103 = 97.1%; all-day 96.4%.

**What improves it?** Lower iron loss: amorphous core: ⅓: saves 16 kWh a day = 5,840 a year: 35,000 rupees: pays the higher price in few years: star-labelled transformers in India.

**Order of work:** table with rows: hours, kW, kWh, copper; last row iron × 24.

**Load factor:** 1100/2400 = 46%.

**Formula:** none needed: energy out/(energy out + losses).

**Switching one of two** parallel units off at night: practical saving.
:::remember **Iron × 24 h, copper × x² × its hours.**
```

```example Worked example 8: which design suits a distribution transformer?
Two 100 kVA transformers serve the load cycle of worked example 7 (unity pf). Design A: $P_i = \given{1\ \text{kW}}$, $P_{cu,FL} = \given{2\ \text{kW}}$. Design B: $P_i = \given{0.5\ \text{kW}}$, $P_{cu,FL} = \given{3\ \text{kW}}$. Which wastes less energy in a day?
:::given Output 1100 kWh per day for both; load cycle 6 h full, 10 h half, 8 h none
:::find daily energy lost by B, compared with A (41 kWh)
:::idea Lightly loaded for most of the day: here iron loss costs more than copper loss.
:::step B: iron loss energy.
$0.5 \times 24 = 12$ kWh
:::step B: copper loss at full load.
$3 \times 6 = 18$ kWh
:::step B: copper loss at half load: $0.25 \times 3 = 0.75$ kW, for 10 h.
$0.75 \times 10 = 7.5$ kWh
:::step B: total.
$12 + 18 + 7.5 = 37.5$ kWh
:::step B: all-day efficiency.
$1100 + 37.5 = 1137.5$
$1100 \div 1137.5 = 0.967$
:::answer $\ans{\text{Design B: } 37.5\ \text{kWh lost},\ 96.7\ \%}$, better than A (41 kWh, 96.4 %), even though B's full-load efficiency is **lower** ($100/103.5 = 96.6\ \%$ against 97.1 %). Cutting the all-day iron loss matters more than the few hours of copper loss.
:::more **Two workers: one cheap to keep but dear when working, one the other way.**

**Wrong turns**
- Compared at full load: A 3 kW, B 3.5: "A is better": true only at full load.
- Copper of B at half load 1.5.

**B:** 12 + 18 + 7.5 = 37.5 kWh against 41: 3.5 kWh a day less ✓ B wins: about 1,280 kWh a year.

**Which load cycle would turn it?** 24 h full load: A 72, B 84: A. Equal: when 12 kWh (iron) = 1 kW × (h_full + ¼h_half): e.g. 12 h full load.

**Best loads:** A: 0.71; B: 0.41: near the average load of this day ✓: rule: maximum near the average load.

**Buying decision:** total owning cost = price + iron loss × A-factor + copper loss × B-factor: tenders of Indian utilities are decided by this formula: iron kW counts several times as much as copper kW.
:::remember **Distribution: small iron loss. Power transformer: best near full load.**
```

```remember
- **Distribution transformers** are designed with **low iron loss**, so that their maximum efficiency comes at a lower load (about 50 to 70 %), and their all-day efficiency is high.
- **Power transformers** (in generating stations and substations) run near full load all the time, so they are designed for maximum efficiency **near full load**.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Iron loss is **constant** (flux fixed by V/f); copper loss ∝ **load²**.
- $\eta = \dfrac{xS\cos\phi}{xS\cos\phi + P_i + x^2P_{cu,FL}}$.
- $\eta_{max}$ when **copper loss = iron loss** (by calculus: minimise $P_i/I + IR$); $x = \sqrt{P_i/P_{cu,FL}}$; total loss there $= 2P_i$.
- Same efficiency at $x_1$ and $x_2$ → $x_{max} = \sqrt{x_1x_2}$, and $P_i = x_1x_2P_{cu,FL}$.
- $\eta_{max}$ load is independent of pf; its value is highest at unity pf.
- **All-day efficiency** is the figure of merit for **distribution transformers** → designed for low iron loss.
- No rotating parts → highest efficiency of all machines.
```

```watchout
- Remember the **square root** in $x$.
- Copper loss at half load is **one quarter**, not one half.
- All-day efficiency uses **energy** (kWh), and the iron loss counts for all **24** hours, even the no-load hours.
- Use the **pf** for the output (kW), but the **kVA** fraction $x$ for the losses.
```

**Typical GATE-style question:** *"A transformer has iron loss 400 W and full-load copper loss 900 W. Its maximum efficiency occurs at what fraction of full load?"* $x = \sqrt{400/900} = 2/3$, so at about **66.7 %** of full load.
