## Why run transformers in parallel?

As a town grows, its substation needs more capacity. Instead of throwing away the old transformer and buying one big new one, we add a second transformer **in parallel**: both primaries on the same supply bus, both secondaries on the same load bus. Other reasons:

- **Reliability:** if one fails or is under maintenance, the other keeps part of the supply going.
- **Efficiency at light load:** at night one unit can be switched off, saving its iron loss.
- **Spares:** a spare for a smaller unit is cheaper.
- **Transport:** two medium units are easier to move than one giant one.

To study two transformers in parallel we use the approximate equivalent circuit from Chapter 3 ("Leakage, referred values and the equivalent circuit"). Each transformer, seen from its secondary terminals, is an **ideal voltage source** $E$ (its open-circuit secondary voltage, in volts) in series with its **leakage impedance** $Z = R + jX$ (in ohms, referred to the secondary). The magnetising branch is ignored; it carries too little current to matter here.

![Two transformers in parallel feeding a load](fig:em4-parallel)

So two transformers in parallel are just **two sources with internal impedances, joined at both ends**. Everything in this lesson grows out of that one picture.

## Conditions for parallel operation

Think of two batteries connected face to face. If their voltages differ even slightly, a current flows round the loop between them, even with nothing else connected. Two transformers in parallel are just like that. Their secondaries form a closed loop, and their internal impedances are **very small** (a few percent). So any mismatch drives a large **circulating current**.

```remember
**Essential (must be met):**
1. **Same polarity** (single-phase). Wrong polarity puts the two secondary voltages in series round the loop: a **dead short circuit**.
2. **Same voltage ratio** (same rated primary and secondary voltages). Otherwise a **circulating current** flows even at no load.
3. For three-phase: **same phase sequence** and **same phase shift (vector group)**. A 30° difference between two line voltages drives a huge circulating current.

**Desirable (for good load sharing):**
4. **Equal per-unit (percentage) impedances.** Then each shares the load in proportion to its **kVA rating**, and both reach full load together.
5. **Same X/R ratio.** Then their currents are in phase, they add arithmetically, and the total copper loss is least.
```

Now let us see **why** each condition is there, and how big the trouble is when it is broken. In this lesson a "**per-unit**" (pu) value means a fraction of the rated value: a 5 % impedance is 0.05 pu, which means full-load current drops 5 % of rated voltage across it (Chapter 3, "Per-unit (percentage) drops").

### 1. Same polarity

![Two secondaries in parallel with correct polarity (no loop current) and with one reversed (a dead short)](fig:em4-polarity-loop)

Walk round the loop formed by the two secondaries (and their impedances), with no load connected.
- **(a) Correct polarity:** going round the loop you go **up** through one source and **down** through the other. The two voltages cancel: $E - E = 0$. No current flows.
- **(b) One reversed:** now you go up through both. The voltages **add**: $E + E = 2E$, and only the tiny leakage impedances $Z_1 + Z_2$ oppose it.

How big is it? Take two transformers of 5 % impedance each. In per unit, $E = 1$:
$$I_c = \frac{2E}{Z_1 + Z_2} = \frac{2}{0.05 + 0.05} = 20\ \text{pu}$$
That is **20 times full-load current**, a dead short. This is why polarity is checked (a simple test with a voltmeter across the open switch) before the switch is ever closed.

### 2. Same voltage ratio: the circulating current

Now suppose the polarity is right but the ratios differ slightly, so the open-circuit secondary voltages are $E_1$ and $E_2$ (with $E_1 > E_2$). At no load, Kirchhoff's voltage law round the loop gives
$$E_1 - I_cZ_1 - I_cZ_2 - E_2 = 0$$
so the loop (circulating) current is

```formula
$$I_c = \frac{E_1 - E_2}{Z_1 + Z_2}$$
$E_1$, $E_2$: open-circuit secondary voltages (V); $Z_1$, $Z_2$: leakage impedances referred to the secondary (Ω). The same formula works in per unit.
```

This current flows **even with no load**. It heats both transformers (copper loss) and uses up part of their rating, leaving less for the real load.

```example Worked example 1: circulating current from unequal ratios
Two transformers in parallel have open-circuit secondary voltages of $\given{440\ \text{V}}$ and $\given{430\ \text{V}}$. Their impedances (referred to the secondary) are $\given{0.05\ \Omega}$ and $\given{0.05\ \Omega}$. Find the circulating current at no load.
:::given $E_1 = 440$ V, $E_2 = 430$ V, $Z_1 = Z_2 = 0.05\ \Omega$
:::find $I_c$
:::idea Two sources side by side with unequal voltages push a current round between themselves, and only their small impedances hold it back.
:::step Difference of voltages.
$440 - 430 = 10$ V
:::step Total impedance round the loop.
$0.05 + 0.05 = 0.1\ \Omega$
:::step $\fx{I_c = (E_1 - E_2)/(Z_1 + Z_2)}$
$10 \div 0.1 = 100$ A
:::answer $\ans{I_c = 100\ \text{A}}$, flowing with **no load at all**, just from a 2.3 % voltage mismatch.
:::more **Two lakes at different heights joined by a short pipe:** water runs, although nobody drinks.

**Wrong turns**
- 10/0.05 = 200.
- 435 V as cause.
- "No load, so no current".

**Bus voltage:** 440 − 100 × 0.05 = 435 ✓ the middle.

**How large is it relative?** On a 100 kVA, 440 V unit (227 A): 44%: eats nearly half of the capacity.

**Direction:** out of the higher one, into the lower one; under load the higher one carries more.

**Nature:** Z is mostly X: the current is nearly pure reactive (for equal phase): loads the windings, no kW except I²R.

**Reason in practice:** taps in different positions: one step 2.5%: therefore tap changers of parallel units are locked together (master-follower).

**With 5% taps apart:** 22 V: 220 A: full rated current for nothing.
:::remember **I_c = ΔE/(Z₁ + Z₂).**
```

```example Worked example 2: the same idea in per unit
Two equal transformers with impedances of $\given{4\ \%}$ and $\given{6\ \%}$ are paralleled. Their voltage ratios differ by $\given{1\ \%}$. What fraction of full-load current circulates at no load?
:::given $E_1 - E_2 = 0.01$ pu, $Z_1 = 0.04$ pu, $Z_2 = 0.06$ pu
:::find $I_c$ in pu
:::idea The same in per unit: 1 % voltage error on 10 % loop impedance.
:::step Loop impedance.
$0.04 + 0.06 = 0.10$ pu
:::step $\fx{I_c = (E_1 - E_2)/(Z_1 + Z_2)}$
$0.01 \div 0.10 = 0.1$ pu
:::answer $\ans{I_c = 10\ \%\ \text{of full-load current}}$. A 1 % ratio error costs 10 % of the rating. Rule of thumb: the percentage circulating current is the ratio error divided by the sum of the per-unit impedances.
:::more **A small lie in the voltage, a big one in the current.**

**Wrong turns**
- 1%.
- 0.01 × 0.1.
- 0.01/0.04 = 25%.

**Different ratings?** First to a common base: 6% on 500 kVA is 12% on 1000.

**Loss:** both at 10% of rated current: 1% of the copper loss: harmless; under full load: ±10%: one is at 110 (if in phase), really √(1 + 0.1² + 2 · 0.1 · sin φ): at pf 0.8: 106%.

**Rule limit in standards:** ratio tolerance ±0.5%: circulating 5% for 10% loop.

**Larger impedance** makes parallel work more tolerant: a good side of a "bad" %Z.

**With phase error** instead: 1° = 0.0175 pu: 17% current: active power circles: worse than 1% ratio error.

**Head formula:** ΔV%/(Z₁% + Z₂%) = pu current ✓: 1/10.
:::remember **1 % error → 10 % current.** Same ratio is a must.
```

### 3. Same phase sequence and vector group

In three-phase, even with equal voltage **sizes**, the two LV voltages may be at different **angles**. Suppose one transformer is Yd1 and the other Yd11. Their LV voltages are 60° apart.

![Secondary voltages of a Yd1 and a Yd11 transformer are 60° apart; their difference is as large as each of them](fig:em4-group-mismatch)

The voltage that drives the loop current is the **difference** $E_1 - E_2$. Two phasors of the same size $E$ with an angle $\theta$ between them form an isosceles triangle. Cut it down the middle: each half is a right-angled triangle with hypotenuse $E$ and angle $\theta/2$ at the top, so half the base is $E\sin(\theta/2)$. The whole base is

```formula
$$|E_1 - E_2| = 2E\sin\frac{\theta}{2}\qquad\qquad I_c = \frac{2E\sin(\theta/2)}{Z_1 + Z_2}$$
$\theta$: angle between the two secondary voltages. $\theta = 30°$ gives 0.52 E; $\theta = 60°$ gives E; $\theta = 180°$ (wrong polarity) gives 2E.
```

```example Worked example 3: paralleling a Yd1 with a Yd11
A Yd1 and a Yd11 transformer, each of $\given{6\ \%}$ impedance and the same rating and voltage ratio, are wrongly paralleled. Find the circulating current.
:::given $\theta = 30° - (-30°) = 60°$; $Z_1 = Z_2 = 0.06$ pu; $E = 1$ pu
:::find $I_c$ in pu
:::idea Equal voltages, but 60° apart. The tips of the arrows are then a full voltage apart.
:::step Driving voltage. $\fx{|E_1 - E_2| = 2E\sin(\theta/2)}$
$2 \times 1 \times \sin 30° = 2 \times 0.5 = 1$ pu
:::step Loop impedance.
$0.06 + 0.06 = 0.12$ pu
:::step $\fx{I_c = |E_1 - E_2|/(Z_1 + Z_2)}$
$1 \div 0.12 = 8.33$ pu
:::answer $\ans{I_c \approx 8.3 \times \text{full-load current}}$: a short circuit in all but name. The protection would trip at once.
:::more **Two dancers holding hands while one is a sixth of a turn ahead.**

**Wrong turns**
- "Same voltage, so fine".
- 30° taken: 2 sin 15° = 0.518: 4.3 pu: for Yd1 with Yy0: also forbidden.
- 1/0.06.

**Table**

| angle between | ΔE | current at 6% each |
|---|---|---|
| 30° | 0.52 | 4.3 |
| 60° | 1.0 | 8.3 |
| 120° | 1.73 | 14.4 |
| 180° | 2.0 | 16.7 |

**Compare the terminal short circuit:** 1/0.06 = 16.7 pu ✓ equal to 180°.

**Before joining** one measures between the terminals to be joined with a voltmeter: must read 0: here it would show the full line voltage: "phasing out".

**Can Yd1 and Yd11 be made to work together?** Yes: exchange two phases on the HV **and** the matching two on the LV of one: Yd1 becomes Yd11 ✓: favourite question.

**Four must-conditions:** same ratio, polarity, phase order, vector group; wish: same %Z, same X/R.
:::remember **2E sin(θ/2). Never mix clock groups 1 and 11.**
```

The **phase sequence** must match for the same reason: if one transformer's lines are connected A-B-C and the other's A-C-B, two of the three phases are 120° apart, which gives an even larger difference. (Groups III and IV, the ±30° groups, can be paralleled only after relabelling the phases of one transformer so that their angles line up.)

## How the load is shared

Now take two transformers that meet all the essential conditions: same ratio ($E_1 = E_2 = E$), same polarity, same group. How do they share a load?

### Equal voltage ratios: a current divider

Both secondaries feed the same load bus, so both have the same terminal voltage $V$:
$$E - I_1Z_1 = V = E - I_2Z_2$$
So $I_1Z_1 = I_2Z_2$, which gives $\dfrac{I_1}{I_2} = \dfrac{Z_2}{Z_1}$. The current divides **inversely** as the impedances, just like current in two parallel resistors: the "easier" path takes more. With $I_1 + I_2 = I$ (the load current):
$$I_1 = I\,\frac{Z_2}{Z_1 + Z_2},\qquad I_2 = I\,\frac{Z_1}{Z_1 + Z_2}$$
Multiply each by the common voltage $V$ to turn currents into kVA. (These are phasor equations; when the two impedances have the same angle, the fraction is a plain number and the sizes work directly.)

```formula
With impedances $Z_1$, $Z_2$ in ohms (referred to the same side) and total load $S$:
$$S_1 = S\,\frac{Z_2}{Z_1 + Z_2}\qquad S_2 = S\,\frac{Z_1}{Z_1 + Z_2}$$
With **per-unit** impedances, each on its **own** rating, the load shares in proportion to $\dfrac{S_{rated}}{Z_{pu}}$.
```

### Why "equal per-unit impedance" means "share by rating"

The last line of the box needs a reason. The ohmic impedance of a transformer is its per-unit impedance times its **base impedance**, and the base impedance is (rated voltage)² ÷ (rated VA):
$$Z_{ohm} = Z_{pu} \times \frac{V^2}{S_{rated}}$$
Both transformers have the same rated voltage $V$ (same ratio). Put this into $S_1/S_2 = Z_2/Z_1$:
$$\frac{S_1}{S_2} = \frac{Z_{2,pu}V^2/S_{2,rated}}{Z_{1,pu}V^2/S_{1,rated}} = \frac{S_{1,rated}/Z_{1,pu}}{S_{2,rated}/Z_{2,pu}}$$

If $Z_{1,pu} = Z_{2,pu}$, they cancel and $\dfrac{S_1}{S_2} = \dfrac{S_{1,rated}}{S_{2,rated}}$: each takes load **in proportion to its rating**, so both reach full load at the same moment. That is the ideal. A big transformer must therefore have a **smaller** ohmic impedance than a small one, in the inverse ratio of the ratings, but the **same** percentage impedance.

```example Worked example 4: load shared by two transformers from their ohmic reactances
Two $\given{11\ \text{kV}/400\ \text{V}}$ single-phase transformers of $\given{500\ \text{kVA}}$ and $\given{300\ \text{kVA}}$ are in parallel and share a load of $\given{600\ \text{kVA}}$. Their reactances referred to the secondary are $\given{0.020\ \Omega}$ and $\given{0.030\ \Omega}$ (resistances negligible). Find the load on each.
:::given $X_1 = 0.020\ \Omega$, $X_2 = 0.030\ \Omega$, $S = 600$ kVA
:::find $S_1$, $S_2$
:::idea Two roads side by side: more goes through the easier one.
:::step Sum of reactances.
$0.020 + 0.030 = 0.050\ \Omega$
:::step Share of unit 1. $\fx{S_1 = S \times X_2/(X_1 + X_2)}$
$0.030 \div 0.050 = 0.6$
$600 \times 0.6 = 360$ kVA
:::step Share of unit 2. $\fx{S_2 = S \times X_1/(X_1 + X_2)}$
$0.020 \div 0.050 = 0.4$
$600 \times 0.4 = 240$ kVA
:::step How loaded is each?
$360 \div 500 = 72\ \%$; $\ 240 \div 300 = 80\ \%$
:::answer $\ans{S_1 = 360\ \text{kVA},\ S_2 = 240\ \text{kVA}}$. Neither is overloaded. Check: $360 + 240 = 600$ ✓. Notice the **lower-reactance** unit takes more, and the two are not equally loaded (72 % and 80 %), so their per-unit impedances are not equal.
:::more **Two roads into town:** three lanes and two lanes: cars split 3 : 2.

**Wrong turns**
- By ratings: 375 : 225.
- S₁ = S·X₁/ΣX: own instead of the other's.

**In pu:** Z_b = 400²/500k = 0.32: 6.25%; 400²/300k = 0.533: 5.625% ✓ different: smaller pu → higher loaded (80%) ✓.

**Greatest load:** unit 2 full first at 300/0.4 = 750 kVA; ideal would be 800.

**Current:** 600k/400 = 1500 A: 900 and 600; drop: 900 × 0.02 = 18 V = 600 × 0.03 ✓ same drop: this is the law behind it: equal voltages at both ends.

**Ohms allowed?** Only since both are referred to the same side.

**With resistances:** complex division: example 8.

**If a third one of 0.06 Ω** joins: conductances 50, 33.3, 16.7: shares ½, ⅓, 1/6.
:::remember **Own share = the other's X over the sum.**
```

```example Worked example 5: equal per-unit impedances
A $\given{600\ \text{kVA}}$ and a $\given{300\ \text{kVA}}$ transformer, both with $\given{6\ \%}$ impedance and the same X/R ratio, share a $\given{720\ \text{kVA}}$ load. Find the load on each.
:::given $S_{r1} = 600$ kVA, $S_{r2} = 300$ kVA, equal % impedance, $S = 720$ kVA
:::find $S_1$, $S_2$
:::idea With equal per-unit impedance each takes what it can bear.
:::step Equal pu impedance → load shares in the ratio of ratings.
$600 : 300 = 2 : 1$
:::step $S_1$.
$720 \times 2 \div 3 = 480$ kVA
:::step $S_2$.
$720 \times 1 \div 3 = 240$ kVA
:::answer $\ans{480\ \text{kVA and } 240\ \text{kVA}}$: both at 80 % of their rating. This is ideal sharing.
:::more **Two workers of different strength who tire equally:** each at 80%.

**Wrong turns**
- 360 each: "equal impedance".
- In ohms they are not equal: the smaller unit has twice the ohms ✓: that is why it takes half.

**Maximum:** 900 kVA: both full together: the ideal.

**Why do makers standardise %Z?** 4 to 5% for distribution, 10 to 15% for power units: so that any two may be put side by side.

**Tolerance:** ±10% of the %Z: small differences are accepted.

**Loss thinking:** at which load should one be switched off? When the saved iron loss exceeds the added copper loss: e.g. two equal units: at S < S_r·√(2P_i/P_cu).

**Quick answers:** share = load × own rating/total rating: only with equal pu.

**If X/R differ slightly:** the currents add as arrows: total capacity a little under 900.
:::remember **Same pu Z: share by rating.** Ideal.
```

```example Worked example 6: unequal per-unit impedances
Two $\given{500\ \text{kVA}}$ transformers have impedances of $\given{4\ \%}$ and $\given{6\ \%}$ (same X/R). They share a $\given{900\ \text{kVA}}$ load. Find the load on each. Is either overloaded? What is the most load the pair can carry without overloading either?
:::given $S_r = 500$ kVA each, $Z_1 = 4\ \%$, $Z_2 = 6\ \%$, $S = 900$ kVA
:::find $S_1$, $S_2$, largest load
:::idea The smaller impedance takes more, though both have the same size. It is full first and sets the limit.
:::step Same rating, so shares go inversely as % impedance. Sum.
$4 + 6 = 10$
:::step $S_1$ (lower impedance takes more). $\fx{S_1 = S \times Z_2/(Z_1 + Z_2)}$
$900 \times 6 \div 10 = 540$ kVA
:::step $S_2$.
$900 \times 4 \div 10 = 360$ kVA
:::step Unit 1 reaches 500 kVA first. It always takes 6/10 of the total.
$S_{max} \times 0.6 = 500$
$S_{max} = 500 \div 0.6 = 833$ kVA
:::answer $\ans{S_1 = 540\ \text{kVA (overloaded by 8 \%)},\ S_2 = 360\ \text{kVA}}$. The pair can carry only $\ans{833\ \text{kVA}}$, not their combined 1000 kVA, without overloading unit 1.
:::more **The eager worker gets overloaded first.**

**Wrong turns**
- S₁ = 900 × 4/10.
- Max = 1000.
- Limit by the 6% unit: 500/0.4 = 1250: larger: not the one that binds.

**Rule:** the unit with the **smallest pu impedance** is the one that sets the limit ✓ for any ratings.

**S_max quickly:** 500 × (1 + 4/6) = 833 ✓.

**Remedy:** a small reactor in series with unit 1: +2%: equal sharing: 1000; or accept 8% overload for a few hours (oil is slow).

**Voltage drop** at S_max: 4% × (sin-part).

**Fault level:** both together: 500/0.04 + 500/0.06 = 20.8 MVA: parallel operation raises the short-circuit level: breakers must bear it: reason for running with open bus coupler.

**Ohmic equal?** Same rating: pu and ohms in the same ratio.
:::remember **S_max: when the weaker-Z unit is full.**
```

```example Worked example 7: different ratings and different impedances
A $\given{1000\ \text{kVA}}$, $\given{5\ \%}$ transformer and a $\given{500\ \text{kVA}}$, $\given{4\ \%}$ transformer (same ratio, same X/R) share a $\given{1200\ \text{kVA}}$ load. Find the share of each and the largest load before one is overloaded.
:::given unit 1: 1000 kVA, 0.05 pu; unit 2: 500 kVA, 0.04 pu (each on its own rating)
:::find $S_1$, $S_2$, $S_{max}$
:::idea Different sizes and impedances: give each a weight, rating over impedance, and divide the load by weights.
:::step "Weight" of unit 1. $\fx{S_{rated}/Z_{pu}}$
$1000 \div 0.05 = 20{,}000$
:::step Weight of unit 2.
$500 \div 0.04 = 12{,}500$
:::step Total weight.
$20000 + 12500 = 32{,}500$
:::step $S_1$.
$1200 \times 20000 \div 32500 = 738.5$ kVA
:::step $S_2$.
$1200 \times 12500 \div 32500 = 461.5$ kVA
:::step Loading of each.
$738.5 \div 1000 = 74\ \%$; $\ 461.5 \div 500 = 92\ \%$
:::step Unit 2 (the more heavily loaded one) hits 500 kVA first. It always takes 12500/32500 of the total.
$S_{max} = 500 \times 32500 \div 12500 = 1300$ kVA
:::answer $\ans{S_1 \approx 738.5\ \text{kVA},\ S_2 \approx 461.5\ \text{kVA};\ S_{max} = 1300\ \text{kVA}}$ (out of 1500 kVA installed). Sense check: the smaller unit has the lower % impedance, so it is the one pushed harder.
:::more **Give each a weight = how easily × how big,** then share like a cake.

**Wrong turns**
- 5% and 4% used without base: 533 : 667.
- Unit 1 as limit, "as it carries more kVA".

**On one base** (1000 kVA): 5% and 8%: shares 8/13 and 5/13 ✓ 738.5, 461.5: the usual textbook way: same.

**Weights = short-circuit MVA** 20 and 12.5 ✓: "load shares go as fault levels": a beautiful sentence to remember.

**S_max = 1300** of 1500: 87% usable.

**Check the pu loading ratio:** 0.7385/0.923 = 0.8 = 4%/5% ✓: loadings are inverse to pu impedances.

**What if ratios differ too?** Add circulating current: example 9.

**In stations** one asks for new units with the same or a slightly **higher** %Z than the bigger old one: then the big one fills first: better use.
:::remember **Weight = S_rated/Z_pu.** The smaller Z_pu fills first.
```

### Why equal X/R matters too

The divider formula is a **phasor** formula. If $Z_1$ and $Z_2$ have the same angle (the same X/R ratio), the fraction $Z_2/(Z_1 + Z_2)$ is a plain number, so $I_1$ and $I_2$ point the same way as the load current. They **add like ordinary numbers** (panel a below).

If the X/R ratios differ, the fraction has an angle, and $I_1$ and $I_2$ point in **different** directions (panel b). Their phasor sum is still the load current $I$, but now $|I_1| + |I_2|$ is **more** than $|I|$. Both transformers carry more current than needed, waste more copper loss, and work at different power factors: part of the rating of each is used just to pass reactive power back and forth.

![Currents of two parallel transformers in step (same X/R) and out of step (different X/R)](fig:em4-xr-phasor)

```example Worked example 8: different X/R ratios
Two $\given{500\ \text{kVA}}$ transformers of the same ratio have impedances $\given{Z_1 = (1 + j5)\ \%}$ and $\given{Z_2 = (2 + j4)\ \%}$. They share an $\given{800\ \text{kVA}}$ load at $\given{0.8}$ pf lagging. Find the kVA, kW and pf of each.
:::given equal ratings, so the % values can be used directly; $S = 800\angle{-36.87°}$ kVA
:::find $S_1$, $S_2$ and their power factors
:::idea Now the angles differ too, so divide with complex numbers. The currents are then not quite in step.
:::step Sum of impedances.
$Z_1 + Z_2 = 3 + j9$
:::step Size and angle of $Z_2$.
$|Z_2| = \sqrt{2^2 + 4^2} = \sqrt{20} = 4.472$
$\angle Z_2 = \tan^{-1}(4/2) = 63.43°$
:::step Size and angle of $Z_1 + Z_2$.
$\sqrt{3^2 + 9^2} = \sqrt{90} = 9.487$
$\tan^{-1}(9/3) = 71.57°$
:::step Fraction for unit 1. $\fx{Z_2/(Z_1 + Z_2)}$
$4.472 \div 9.487 = 0.4714$
$63.43° - 71.57° = -8.13°$
:::step $S_1$ (multiply sizes, add angles).
$800 \times 0.4714 = 377.1$ kVA
$-36.87° - 8.13° = -45.0°$
:::step Size and angle of $Z_1$.
$|Z_1| = \sqrt{1^2 + 5^2} = \sqrt{26} = 5.099$
$\angle Z_1 = \tan^{-1}5 = 78.69°$
:::step Fraction for unit 2. $\fx{Z_1/(Z_1 + Z_2)}$
$5.099 \div 9.487 = 0.5375$
$78.69° - 71.57° = +7.12°$
:::step $S_2$.
$800 \times 0.5375 = 430.0$ kVA
$-36.87° + 7.12° = -29.75°$
:::step Real power of each.
$P_1 = 377.1 \times \cos 45.0° = 377.1 \times 0.7071 = 266.7$ kW
$P_2 = 430.0 \times \cos 29.75° = 430.0 \times 0.8682 = 373.3$ kW
:::answer $\ans{S_1 = 377.1\ \text{kVA at pf 0.707},\ S_2 = 430.0\ \text{kVA at pf 0.868}}$.
Check: $266.7 + 373.3 = 640$ kW $= 800 \times 0.8$ ✓. But $377.1 + 430.0 = 807.1$ kVA, more than the 800 kVA load: the mismatch in X/R wastes 7 kVA of capacity.
:::more **Two rowers pulling with slightly different rhythm:** together a bit less than the sum of their pulls.

**Wrong turns**
- Shares by sizes only: 374/426 without angles: near.
- S₁ with Z₁ on top.
- kW and kVA added straight: 377 + 430 = 807 > 800 ✓ must be a bit more.

**Unit 2:** 5.099/9.487 = 0.5375: 430 kVA at −36.87 + 7.12 = −29.75°: pf 0.868; unit 1: pf 0.707: kW 266.7 + 373.3 = 640 ✓; kVAr 266.7 + 213.3 = 480 ✓.

**Who gets the kW?** The unit with less reactance (more R) takes more kW: similar to a generator with less X.

**How bad is it?** Extra 7 kVA of 800: under 1%: X/R of 5 and 2 is a great difference, still harmless: so "same X/R" is only a wish, not a must.

**Head check:** the angles of S₁ and S₂ differ by angle(Z₂) − angle(Z₁) = −15.3° ✓.
:::remember **Unlike X/R: the kVA add to more than the load.**
```

### Unequal voltage ratios under load

Finally, what if the ratios are slightly unequal **and** there is a load? Write the terminal voltage $V$ both ways again, now with different source voltages:
$$E_1 - I_1Z_1 = V = E_2 - I_2Z_2$$
Subtract: $I_1Z_1 - I_2Z_2 = E_1 - E_2$. Put $I_2 = I - I_1$ and collect $I_1$:
$$I_1(Z_1 + Z_2) = I\,Z_2 + (E_1 - E_2)$$

![The current in each transformer is its share of the load current plus or minus the circulating current](fig:em4-share-superpose)

```formula
$$I_1 = I\,\frac{Z_2}{Z_1 + Z_2} + \frac{E_1 - E_2}{Z_1 + Z_2},\qquad I_2 = I\,\frac{Z_1}{Z_1 + Z_2} - \frac{E_1 - E_2}{Z_1 + Z_2}$$
Each current = its **load share** (as if the ratios were equal) ± the **circulating current** $I_c$. All are phasors.
```

Read it slowly: the first part is the current divider we already know; the second part is exactly the no-load circulating current. The two effects simply **add**. The transformer with the **higher** open-circuit voltage gets the extra current, and can be overloaded while the other is lightly loaded.

```example Worked example 9: unequal ratios with a load
Two transformers in parallel each have $\given{Z = j0.5\ \Omega}$ (referred to the secondary). Their open-circuit voltages differ by $\given{E_1 - E_2 = 10\ \text{V}}$. They supply a load current of $\given{200\ \text{A}}$ at $\given{0.8}$ pf lagging. Find the current in each.
:::given $Z_1 = Z_2 = j0.5\ \Omega$; $E_1 - E_2 = 10$ V; $I = 200\angle{-36.87°}$ A
:::find $|I_1|$, $|I_2|$
:::idea Two stories on top of each other: the load, shared fairly, and the current round the loop.
:::step Load current in parts ($\cos = 0.8$, $\sin = 0.6$).
$200 \times 0.8 = 160$; $\ 200 \times 0.6 = 120$
$I = 160 - j120$ A
:::step Equal impedances, so each load share is half.
$(160 - j120) \div 2 = 80 - j60$ A
:::step Loop impedance.
$j0.5 + j0.5 = j1.0\ \Omega$
:::step Circulating current. $\fx{I_c = (E_1 - E_2)/(Z_1 + Z_2)}$
$10 \div j1.0 = -j10$ A
:::step $I_1$ = share + $I_c$.
$80 - j60 - j10 = 80 - j70$
$|I_1| = \sqrt{80^2 + 70^2} = \sqrt{11300} = 106.3$ A
:::step $I_2$ = share − $I_c$.
$80 - j60 + j10 = 80 - j50$
$|I_2| = \sqrt{80^2 + 50^2} = \sqrt{8900} = 94.3$ A
:::answer $\ans{|I_1| \approx 106.3\ \text{A},\ |I_2| \approx 94.3\ \text{A}}$. Without the 10 V mismatch each would carry 100 A. The circulating current is purely reactive here (the loop is a pure reactance), so it adds to the reactive part of one unit's current and takes it from the other's.
:::more **Two people carry a table evenly, and besides one pushes the other.**

**Wrong turns**
- Circulating current added as number: 110 and 90.
- 10/0.5 = 20.
- Real instead of −j.

**By node equation:** bus voltage V: (E₁ − V)/j0.5 + (E₂ − V)/j0.5 = I ✓ same result: superposition is quicker.

**Without the load:** ±10 A only.

**At pf 1:** 100 − j10: 100.5 both sizes equal: the circulating reactive current hardly matters: the lower pf, the worse.

**Which one is hotter?** Unit 1: (106.3/100)² = +13% loss.

**Cure:** put the taps equal; or if desired: use it on purpose: to shift VArs between two units.

**Sum check:** 80 − j70 + 80 − j50 = 160 − j120 ✓.

**With 100 V difference** (as a mistake of a tap position in HV): 100 A more: dangerous.
:::remember **I₁ = share + I_c, I₂ = share − I_c.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Essential: **same polarity**, **same voltage ratio**, and for 3-phase **same phase sequence and vector group**.
- Desirable: **equal % impedance** (load shared in ratio of kVA ratings) and **equal X/R** (currents in phase, least copper loss).
- Unequal voltage ratios → **circulating current** $I_c = (E_1 - E_2)/(Z_1 + Z_2)$ even at no load.
- Wrong polarity → $2E/(Z_1 + Z_2)$: a dead short (20 × full load with 5 % + 5 %).
- Different groups: driving voltage $2E\sin(\theta/2)$; Yd1 with Yd11 gives 1 pu.
- Load divides **inversely** as the impedances: the **lower-impedance** unit takes more load.
- In per unit on own ratings, load shares in proportion to $S_{rated}/Z_{pu}$.
- With unequal ratios under load: each current = load share ± $I_c$.
```

```watchout
- Divide load **inversely** as impedance: $S_1$ gets $Z_2$ in the numerator.
- Per-unit impedances must be on each transformer's **own** rating before using the "ratio of ratings" shortcut. Equal **ohmic** impedances would make a big and a small transformer share the load equally, overloading the small one.
- Equal per-unit impedance alone gives the right sizes of share; equal X/R as well is needed for the currents to be in phase.
```

**Typical GATE-style question:** *"Two identical-rating transformers with impedances of 3 % and 5 % (same X/R, same ratio) share a load in parallel. What fraction of the load does the 3 % unit carry?"* Load goes inversely as impedance: $\dfrac{5}{3 + 5} = \dfrac58 = 62.5\ \%$. The lower-impedance unit takes **more**, and it reaches full load first.
