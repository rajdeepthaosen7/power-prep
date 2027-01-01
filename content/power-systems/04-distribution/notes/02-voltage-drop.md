## The problem: the last house gets the lowest voltage

Every metre of a distributor has some resistance, and current flowing through it causes a voltage drop. The consumers near the substation get nearly full voltage; the ones at the end get what is left. The rule is that the consumer at the far end must still be within about 6 % of the declared voltage. This topic shows how to work out that drop quickly, why feeding the distributor from both ends helps so much, where to open a ring, and how to pick the cheapest wire size.

Think of a water pipe along a street with a tap at every house. The pipe near the tank carries water for every tap on the street, so the pressure falls fastest there. Near the last house the pipe carries water for one tap only. Current in a distributor behaves the same way.

## The one rule: a section carries every load beyond it

![The current in each section is the sum of the loads beyond it](fig:c-ps4-one-end)

Walk from the feeding end towards the far end. The first section must carry the current of **every** load after it, because there is no other way for that current to get there (this is just KCL at each tapping point). After the first tapping, that load has been "dropped off", so the next section carries less, and so on. Each section then drops (its current) × (its resistance), and the drops simply add up along the way:

```formula
$$\fx{\text{Voltage drop} = \sum (\text{section current} \times \text{section resistance})}$$
Use the **loop** resistance (go and return wire) for a 2-wire DC distributor, because the current flows out along one wire and back along the other, and both wires drop voltage.
```

```example Worked example 1: concentrated loads
A DC distributor fed at end A has loads of $\given{50\ \text{A}}$ at $\given{100\ \text{m}}$ and $\given{30\ \text{A}}$ at $\given{200\ \text{m}}$. The loop resistance is $\given{0.1\ \Omega}$ per 100 m. Find the voltage drop at the far end.
:::given loads 50 A and 30 A; 0.1 Ω per 100 m section
:::find drop at the far end
:::idea Each piece of wire carries all loads that lie **behind** it. Drop by drop, then add.
:::step First section carries both loads
$50 + 30 = 80$ A, drop $80 \times 0.1 = 8$ V
:::step Second section carries only the far load
$30 \times 0.1 = 3$ V
:::step $\fx{\text{drop} = \sum IR}$
$8 + 3 = 11$ V
:::answer $\ans{11\ \text{V}}$
:::more **A postman with letters for two houses:** on the first stretch he carries both bundles.

**Wrong turns**
- 50 × 0.1 + 30 × 0.1 = 8 V: each section with its own load only.
- 80 × 0.2 = 16 V.
- Loop resistance doubled again: "loop" already means go and return.

**Second way, by moments:** each load × its whole distance: $50\times0.1 + 30\times0.2 = 11$ ✓. For many loads this is quicker: "ampere-metres": 5000 + 6000 = 11 000 A·m × 0.001 Ω/m.

**Loss:** $80^2\times0.1 + 30^2\times0.1 = 730$ W.

**Supply end at 230 V:** far end 219 V: −4.8%: allowed ±6%.

**Fed from both ends** it gets better: next examples.

**With ac:** add the drops as $I(R\cos\phi + X\sin\phi)$ for each section: the same walk.
:::remember **Σ (current in the piece × its R).**
```

Notice that the near section, with 80 A in it, causes most of the drop. That is the pattern for every distributor.

## Uniformly loaded distributor: where the "half" comes from

Sometimes the load is spread evenly along the street (houses all along it): $i$ amperes per metre over a length $\ell$, with loop resistance $r$ ohms per metre. Apply the one rule at a point $x$ metres from the fed end. Everything beyond that point, a length $\ell - x$, still has to be fed through it:

$$\text{current at } x = i(\ell - x)$$

So the current falls in a straight line, from $i\ell$ at the fed end to zero at the far end. A short piece $dx$ at that point has resistance $r\,dx$ and drops $i(\ell - x)\,r\,dx$. Add up all the pieces from the fed end to a point $x$:

$$v(x) = \int_0^x i r(\ell - s)\,ds = ir\left(\ell x - \frac{x^2}{2}\right)$$

![Current falls in a straight line; the drop builds up as a parabola, steep near the fed end and flat near the far end](fig:c-ps4-uniform)

The drop grows quickly near the fed end (big current) and hardly at all near the far end (almost no current), so its graph is a parabola that flattens out. At the far end, $x = \ell$:

```formula
Fed at one end (total load $I = i\ell$, total loop resistance $R = r\ell$):
$$\fx{V_{drop,max} = \frac{ir\ell^2}{2} = \frac{IR}{2}}$$
That is **half** of the drop you would get with the whole load bunched at the far end.
```

**Why half?** If the whole current $I$ had to travel the whole length, the drop would be $IR$. With the load spread out, the average current along the wire is only half of $I$ (the current triangle's average height), so the drop is half of $IR$. A quick way to remember it: a uniform load behaves like the **same total load placed at the middle**, since $I \times \frac{R}{2}$ is the drop of $I$ flowing through half the length.

## Feeding from both ends: where the "quarter" comes from

![Voltage along a uniformly loaded distributor, fed at one end and at both ends](fig:c-ps4-profile)

If the same distributor is fed from **both** ends at equal voltage, then by symmetry the point in the middle gets no current from either side: the left half is fed only from the left end, and the right half only from the right end. So each half is just a one-end distributor of length $\ell/2$. Put $\ell/2$ in place of $\ell$ in the one-end result:

$$V_{drop,max} = \frac{ir(\ell/2)^2}{2} = \frac{ir\ell^2}{8}$$

```formula
Uniform loading, fed at both ends at equal voltage:
$$\fx{V_{drop,max} = \frac{ir\ell^2}{8}}\quad\text{at the middle}$$
That is **one quarter** of the one-end value. Feeding from both ends also means a fault can be isolated without losing supply.
```

The quarter comes from two halvings working together. Each feeding point now supplies **half the load** (half the current) and that current travels through **half the length** (half the resistance). Half × half = a quarter.

```example Worked example 2: one end versus both ends
A $\given{500\ \text{m}}$ distributor carries a uniform load of $\given{0.4\ \text{A/m}}$. Its loop resistance is $\given{0.05\ \Omega}$ per 100 m. Find the maximum drop when fed (a) at one end, (b) at both ends at equal voltage.
:::given $i = 0.4$ A/m, $\ell = 500$ m, $r = 0.0005$ Ω/m
:::find $V_{drop,max}$ for both cases
:::idea With an even load the current falls to zero toward the end, so on average it is half. Fed from both ends each side has half the load and half the way.
:::step Total load and total resistance
$I = 0.4 \times 500 = 200$ A, $R = 0.0005 \times 500 = 0.25$ Ω
:::step One end: $\fx{IR/2}$
$200 \times 0.25 \div 2 = 25$ V
:::step Both ends: a quarter of that
$25 \div 4 = 6.25$ V
:::answer $\ans{(a)\ 25\ \text{V},\ (b)\ 6.25\ \text{V}}$
:::more **Watering a long bed with a hose full of holes:** at the beginning much water flows, at the end nothing.

**Why IR/2?** The mean current is half. Written out: $\int_0^l i(l - x)r\,dx = \dfrac{irl^2}{2} = \dfrac{IR}{2}$ ✓.

**Why an eighth from both ends?** The middle gets no current. Each half: half the load, half the way: ¼ of 25 V ✓ = $\dfrac{IR}{8}$.

**Wrong turns**
- 50 V: IR.
- 12.5 V for both ends: only one of the two halves seen.

**At a point x from the feeding end:** $ir\left(lx - \dfrac{x^2}{2}\right)$: at the middle (250 m) already 18.75 V: three quarters of the whole drop: the first part of the way is the expensive one: so thicker wire there (tapering).

**Loss:** one end: $\dfrac{I^2R}{3} = 3333$ W; both ends: $\dfrac{I^2R}{12} = 833$ W: again a quarter: these fractions ⅓ and 1/12 are asked too.
:::remember **One end IR/2, both ends IR/8.**
```

With one end, 25 V is more than 6 % of 230 V (13.8 V), so the far houses would get poor voltage. Fed from both ends, the same wire is well inside the limit. That is why feeding from both ends is such a cheap fix.

## Both ends at different voltages

When the two ends are at **different** voltages, the symmetry is gone, so we cannot say "the middle gets nothing". Instead, let an unknown current $I_A$ come in at end A. Every section's current then follows from the one rule (subtract each load as you pass it). The total drop from A to B through all the sections must equal $V_A - V_B$, which gives one equation for $I_A$.

```example Worked example 3: fed at 230 V and 228 V
A $\given{300\ \text{m}}$ distributor AB is fed at A at $\given{230\ \text{V}}$ and at B at $\given{228\ \text{V}}$. It has loads of $\given{40\ \text{A}}$ at C, $\given{100\ \text{m}}$ from A, and $\given{60\ \text{A}}$ at D, $\given{200\ \text{m}}$ from A. The loop resistance is $\given{0.1\ \Omega}$ per 100 m. Find the current from each end and the lowest voltage.
:::given three 100 m sections, each 0.1 Ω; loads 40 A at C and 60 A at D
:::find $I_A$, $I_B$ and the point of lowest voltage
:::idea Call the first current I_A, take off each load on the way. The drops must add up to the difference of the two ends.
:::step Section currents in terms of $I_A$ (subtract each load as you pass it)
AC: $I_A$, CD: $I_A - 40$, DB: $I_A - 100$
:::step Drop from A to B equals $V_A - V_B$
$0.1 I_A + 0.1(I_A - 40) + 0.1(I_A - 100) = 230 - 228 = 2$
:::step Solve
$0.3 I_A - 14 = 2 \Rightarrow I_A = 53.33$ A
:::step Current from B is the rest of the load
$I_B = 100 - 53.33 = 46.67$ A
:::step Voltage at C
$230 - 53.33 \times 0.1 = 224.67$ V
:::step Voltage at D (section CD carries $53.33 - 40 = 13.33$ A)
$224.67 - 13.33 \times 0.1 = 223.33$ V
:::step Check from the B side: section DB carries 46.67 A from B
$228 - 46.67 \times 0.1 = 223.33$ V, the same
:::answer $\ans{I_A = 53.33\ \text{A},\ I_B = 46.67\ \text{A, lowest voltage 223.33 V at D}}$
:::more **Two villages feed a road from both sides:** the traffic meets somewhere: there is the lowest point.

**Wrong turns**
- 50 A each.
- Lowest voltage in the middle of the line: it is always **at a load**.
- $I_A - 100$ taken as positive: it is −46.67: the current flows the other way ✓.

**Split the thinking:** (1) both ends at 230 V: $I_A = \dfrac{40\times0.2 + 60\times0.1}{0.3} = 46.67$ A (moments about B). (2) The 2 V drive an extra current of 2/0.3 = 6.67 A from A to B. Sum 53.33 ✓: superposition: a fast way.

**What if $V_B = 223$ V?** Extra 23.3 A: $I_A = 70$, $I_B = 30$.

**The circulating current** loads the wires without use: keep both ends equal.

**Where do the streams meet?** Go along until the section current changes its sign: CD +13.3, DB −46.7: at D ✓.

**This is a load flow in small.**
:::remember **Lowest voltage: where the two streams meet.**
```

![Voltage along the distributor: it falls from both ends and is lowest at D](fig:c-ps4-two-end)

**Why is D the lowest point?** Walking from A, the voltage keeps falling as long as current flows away from A. The current from A is 53.33 A, which covers the 40 A load at C, and the leftover 13.33 A reaches D. At D it is used up, and beyond D the current flows the other way, coming from B. The lowest voltage is always where the two currents meet: the load point where the current from one end **runs out**. Note also that the higher end, A, supplies the bigger share, so the meeting point moves towards the **lower-voltage** end.

## Choosing where to open a ring

A ring main is often **run as a radial system** with one switch left open (the tie point), because radial protection is simpler. Which branch should be opened?

```example Worked example 4: currents in a closed ring, and the losses with each branch open
A ring ABC is fed at A. Loads: $\given{60\ \text{A}}$ at B and $\given{40\ \text{A}}$ at C. Resistances: AB $\given{0.1\ \Omega}$, BC $\given{0.1\ \Omega}$, CA $\given{0.2\ \Omega}$. Find the currents in the closed ring, and compare the losses when each branch is opened.
:::given loads 60 A at B, 40 A at C; AB 0.1 Ω, BC 0.1 Ω, CA 0.2 Ω
:::find branch currents and losses
:::idea Once round the ring the drops must cancel, as you are back where you began.
:::step Let $x$ amperes flow from A to B, and subtract each load as you pass it
AB: $x$, BC: $x - 60$, CA: $x - 100$
:::step Going round the closed loop, the drops must add to zero (KVL)
$0.1x + 0.1(x - 60) + 0.2(x - 100) = 0$
:::step Solve
$0.4x = 26 \Rightarrow x = 65$ A
:::step Branch currents
AB $= 65$ A, BC $= 65 - 60 = 5$ A (B to C), AC $= 100 - 65 = 35$ A (A to C)
:::step Loss with the ring closed
$65^2 \times 0.1 + 5^2 \times 0.1 + 35^2 \times 0.2 = 422.5 + 2.5 + 245 = 670$ W
:::step Open BC: AB carries 60 A, AC carries 40 A
$360 + 320 = 680$ W
:::step Open AB: AC carries 100 A, CB carries 60 A
$2000 + 360 = 2360$ W
:::answer $\ans{\text{AB 65 A, BC 5 A, AC 35 A; opening BC (least current) costs only 10 W extra}}$
:::more **A round trip through the hills:** whoever comes home has climbed as much as he went down.

**Shorter:** cut the ring at A: a line A - B - C - A' fed at both ends with equal voltage: moments about A': $x = \dfrac{60\times0.3 + 40\times0.2}{0.4} = 65$ ✓: one line.

**Wrong turns**
- Loads taken as resistances.
- Opening the branch with the largest resistance: here AC: then AB carries 100, BC 40: 1000 + 160 = 1160 W.

**Why is the closed ring always best?** Current shares itself so that the loss is least: nature's rule (for resistances). Any opened branch means more loss: 680, 1160, 2360 ✓.

**Why open it then?** Short-circuit currents and protection: a radial line needs only simple relays. So rings are **built** closed and **run** open; after a fault one closes the gap: supply returns in minutes.

**Voltages:** B: −6.5 V, C: −7 V: the lowest point is C ✓.
:::remember **Open the ring where least current flows.**
```

![Closed ring: the least current flows in BC, so that is the branch to open](fig:c-ps4-ring)

**Why does the closed ring give the least loss?** Write the loss in terms of $x$:

$$P = 0.1x^2 + 0.1(x - 60)^2 + 0.2(x - 100)^2$$

The loss is least where its slope is zero: $0.2x + 0.2(x - 60) + 0.4(x - 100) = 0$. That is exactly twice the KVL equation above. So the current pattern that nature picks in a closed ring is the very one that makes the $I^2R$ loss smallest. Opening a branch forces the current in it to zero. Opening the branch that was carrying almost nothing anyway disturbs that best pattern the least, so the loss rises only a little (670 W to 680 W). Opening a busy branch forces a very different pattern and the loss jumps (to 2360 W).

```remember
Open the branch that carries the **least current** when the ring is closed. The radial network then stays close to the minimum-loss current pattern.
```

## Kelvin's law: the cheapest conductor size
<!-- gate: skip -->

A thicker conductor costs more to buy, but loses less energy every year. Look at the two yearly costs that depend on the cross-section $a$:

- **Interest and depreciation** on the copper or aluminium: more metal means more money tied up, so this grows in proportion to $a$. Call it $P \cdot a$ per year.
- **Cost of energy lost:** the loss is $I^2R$ and $R = \rho L / a$, so this falls as $1/a$. Call it $Q / a$ per year.

The yearly cost that depends on the size is $C = Pa + \dfrac{Q}{a}$. It is least where its slope is zero:

$$\frac{dC}{da} = P - \frac{Q}{a^2} = 0 \quad\Rightarrow\quad Pa = \frac{Q}{a}$$

```formula
**Kelvin's law:** the most economical cross-section is the one for which the **annual cost of energy lost** equals the **annual interest and depreciation** on the part of the capital cost that depends on the cross-section.
$$\fx{Pa = \frac{Q}{a} \quad\Rightarrow\quad a = \sqrt{\frac{Q}{P}}}$$
```

![Interest grows with size, energy loss falls with size; the total is least where they are equal](fig:c-ps4-kelvin)

```example Worked example 5: Kelvin's law
For a feeder, the yearly interest and depreciation that depend on size come to $\given{₹ 40}$ per mm² of cross-section, and the yearly cost of energy lost is $\given{1.6 \times 10^6 / a}$ rupees, with $a$ in mm². Find the most economical cross-section.
:::given $P = 40$ ₹/mm² per year, $Q = 1.6 \times 10^6$ ₹·mm² per year
:::find the economical $a$
:::idea A thick wire costs interest, a thin one costs losses. The sum is least where both are equal.
:::step $\fx{a = \sqrt{Q/P}}$
$\sqrt{1.6 \times 10^6 \div 40} = \sqrt{40000}$
:::step So
$a = 200$ mm²
:::step Check: both costs are equal there
$40 \times 200 = 8000$ ₹ and $1.6 \times 10^6 \div 200 = 8000$ ₹
:::answer $\ans{a = 200\ \text{mm}^2,\ \text{each yearly cost}\ ₹\ 8000}$
:::more **A pair of shoes:** cheap ones wear out soon, very good ones cost too much: somewhere is the best.

**Why equal?** $y = Pa + \dfrac Qa$: slope: $P - \dfrac{Q}{a^2} = 0$: $Pa = \dfrac Qa$ ✓. True for every sum of this form: also for the economic lot size in a store.

**Wrong turns**
- $a = \dfrac QP = 40\,000$: root forgotten.
- Fixed yearly costs (poles) added: they do not depend on a: leave them out.

**How flat is the best point?** a = 150: 6000 + 10 667 = 16 667: only 4% more than 16 000. a = 300: 12 000 + 5333 = 17 333: 8% more. So take the next size in the catalogue without fear.

**Economic current density:** I/a: independent of the voltage and length: with dearer energy thicker wires pay.

**Limits of Kelvin's law:** says nothing about voltage drop, heating, strength and corona: these may ask for a larger size. State exams like this sentence.
:::remember **Kelvin: a = √(Q/P).**
```

It is the same "two terms, one rising and one falling, least where they are equal" idea as the transformer's best-efficiency load in the previous topic. Kelvin's law gives the cheapest size, but it ignores voltage drop and heating, so the size is always checked against both afterwards. For a distributor, the voltage-drop check usually wins.

## The reason behind each result

- **Section current = sum of loads beyond it:** KCL at each tapping; there is no other path.
- **Uniform load, one end, $IR/2$:** current falls in a straight line, so its average is half of $I$.
- **Both ends, $ir\ell^2/8$:** each end feeds half the load through half the length; half × half.
- **Different end voltages:** one unknown current, one equation (total drop = $V_A - V_B$); the lowest point is where the current from one end runs out.
- **Open the least-current branch:** the closed ring already has the minimum-loss pattern; opening a near-idle branch changes it least.
- **Kelvin's law:** minimise $Pa + Q/a$; the slope is zero where the two terms are equal.

## How the exam asks it

```remember
- Section current = sum of all loads beyond it; drop = $\sum IR$.
- Uniform load, one end: drop $= IR/2$ (half of the lumped value).
- Uniform load, both ends equal voltage: drop $= ir\ell^2/8$, **a quarter** of the one-end value, minimum at the middle.
- Unequal end voltages: lowest voltage at the load where the current from the higher end runs out; it shifts towards the lower-voltage end.
- To run a ring radially with least loss, open the branch with the **least** current.
- Kelvin's law: annual energy-loss cost = annual interest and depreciation; $a = \sqrt{Q/P}$.
```

```watchout
For a 2-wire distributor, use the **loop** resistance (both wires). If a question gives the resistance of one conductor, double it.
```

**Typical GATE-style question:** *"A uniformly loaded distributor fed at one end has a maximum drop of 20 V. If it is fed at both ends at the same voltage, the maximum drop becomes…"* **5 V.**
