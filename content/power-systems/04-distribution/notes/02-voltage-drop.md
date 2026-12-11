## The problem: the last house gets the lowest voltage

Every metre of a distributor has some resistance, and current flowing through it causes a voltage drop. The consumers near the substation get nearly full voltage; the ones at the end get what is left. The rule of thumb is that the consumer at the far end must still be within about 6 % of the declared voltage. This topic shows how to work out that drop quickly, and how feeding the distributor from both ends helps so much.

## The one rule: a section carries every load beyond it

![The current in each section is the sum of the loads beyond it](fig:c-ps4-one-end)

Walk from the feeding end towards the far end. The first section must carry the current of **every** load after it. After the first tapping, that load has been "dropped off", so the next section carries less, and so on. Then:

```formula
$$\fx{\text{Voltage drop} = \sum (\text{section current} \times \text{section resistance})}$$
Use the **loop** resistance (go and return wire) for a 2-wire DC distributor.
```

```example Worked example 1: concentrated loads
A DC distributor fed at end A has loads of $\given{50\ \text{A}}$ at $\given{100\ \text{m}}$ and $\given{30\ \text{A}}$ at $\given{200\ \text{m}}$. The loop resistance is $\given{0.1\ \Omega}$ per 100 m. Find the voltage drop at the far end.
:::given loads 50 A and 30 A; 0.1 Ω per 100 m section
:::find drop at the far end
:::step First section carries both loads
$50 + 30 = 80$ A, drop $80 \times 0.1 = 8$ V
:::step Second section carries only the far load
$30 \times 0.1 = 3$ V
:::step $\fx{\text{drop} = \sum IR}$
$8 + 3 = 11$ V
:::answer $\ans{11\ \text{V}}$
```

## Uniformly loaded distributor

Sometimes the load is spread evenly along the street (houses all along it): $i$ amperes per metre over a length $\ell$. The current falls steadily from $i\ell$ at the start to zero at the end, so the drop builds up like the area of a triangle.

```formula
Fed at one end (total load $I = i\ell$, total loop resistance $R = r\ell$):
$$\fx{V_{drop,max} = \frac{ir\ell^2}{2} = \frac{IR}{2}}$$
That is **half** of the drop you would get with the whole load bunched at the far end.
```

## Feeding from both ends

![Voltage along a uniformly loaded distributor, fed at one end and at both ends](fig:c-ps4-profile)

If the same distributor is fed from **both** ends at equal voltage, each half is fed from its own end. The lowest voltage moves to the **middle**, and each feeding point supplies only half the length.

```formula
Uniform loading, fed at both ends at equal voltage:
$$\fx{V_{drop,max} = \frac{ir\ell^2}{8}}\quad\text{at the middle}$$
That is **one quarter** of the one-end value. Feeding from both ends also means a fault can be isolated without losing supply.
```

```example Worked example 2: one end versus both ends
A $\given{500\ \text{m}}$ distributor carries a uniform load of $\given{0.4\ \text{A/m}}$. Its loop resistance is $\given{0.05\ \Omega}$ per 100 m. Find the maximum drop when fed (a) at one end, (b) at both ends at equal voltage.
:::given $i = 0.4$ A/m, $\ell = 500$ m, $r = 0.0005$ Ω/m
:::find $V_{drop,max}$ for both cases
:::step Total load and total resistance
$I = 0.4 \times 500 = 200$ A, $R = 0.0005 \times 500 = 0.25$ Ω
:::step One end: $\fx{IR/2}$
$200 \times 0.25 \div 2 = 25$ V
:::step Both ends: a quarter of that
$25 \div 4 = 6.25$ V
:::answer $\ans{(a)\ 25\ \text{V},\ (b)\ 6.25\ \text{V}}$
```

When the two ends are at **different** voltages, the point of minimum voltage shifts towards the lower-voltage end. Find it by letting a current $I_A$ come in from end A, writing the drop from A to B through all the loads, and equating it to $V_A - V_B$. The minimum is where the current from A has "run out" (where the section current changes direction).

## Choosing where to open a ring

A ring main is often **run as a radial system** with one switch left open (the tie point), because radial protection is simpler. Which branch should be opened? The one whose opening disturbs the current pattern least. When the ring is closed, current splits naturally in the way that gives the **least loss**. So:

```remember
Open the branch that carries the **least current** when the ring is closed. The radial network then stays close to the minimum-loss current pattern.
```

## Kelvin's law: the cheapest conductor size

A thicker conductor costs more to buy, but loses less energy every year. Kelvin's law balances the two:

```formula
The most economical cross-section is the one for which the **annual cost of energy lost** equals the **annual interest and depreciation** on the part of the capital cost that depends on the cross-section.
```

It gives the cheapest size, but it ignores voltage drop and heating, so the size is always checked against both afterwards.

## How the exam asks it

```remember
- Section current = sum of all loads beyond it; drop = $\sum IR$.
- Uniform load, one end: drop $= IR/2$ (half of the lumped value).
- Uniform load, both ends equal voltage: drop $= ir\ell^2/8$, **a quarter** of the one-end value, minimum at the middle.
- To run a ring radially with least loss, open the branch with the **least** current.
- Kelvin's law: annual energy-loss cost = annual interest and depreciation.
```

**Typical GATE-style question:** *"A uniformly loaded distributor fed at one end has a maximum drop of 20 V. If it is fed at both ends at the same voltage, the maximum drop becomes…"* **5 V.**
