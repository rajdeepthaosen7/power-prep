Percentages, profit, ratio and averages are all the same idea: **compare one quantity with another**. If you can turn every sentence into "what is the base, what is the part", these questions become one-line sums. Below, every shortcut is first worked out from scratch, so you know why it is true and can rebuild it in the hall if you forget it.

## Percentages: "out of 100"

```definition
**Per cent** means "per hundred". $x\%$ of a number $N$ is $\dfrac{x}{100}\times N$.
```

**Why $x\%$ of $y$ = $y\%$ of $x$:** $\dfrac{x}{100}\times y = \dfrac{xy}{100} = \dfrac{y}{100}\times x$. So 8% of 25 is the same as 25% of 8, which is 2. Use this to swap a hard sum for an easy one.

```remember
Fractions worth knowing by heart (they save time in every percent question):
- $\frac12 = 50\%$, $\frac13 = 33\frac13\%$, $\frac14 = 25\%$, $\frac15 = 20\%$, $\frac16 = 16\frac23\%$
- $\frac18 = 12\frac12\%$, $\frac19 = 11\frac19\%$, $\frac1{10} = 10\%$, $\frac1{11} = 9\frac1{11}\%$, $\frac1{12} = 8\frac13\%$
```

### Percentage change

Change % $= \dfrac{\text{new} - \text{old}}{\text{old}}\times100$. The base is always the **old** value.

**Successive changes.** A price $P$ goes up by $a\%$ and then by $b\%$:

$$P\left(1 + \tfrac{a}{100}\right)\left(1 + \tfrac{b}{100}\right) = P\left(1 + \tfrac{a + b}{100} + \tfrac{ab}{100^2}\right)$$

So the net change is $\left(a + b + \dfrac{ab}{100}\right)\%$. For a fall, put $a$ or $b$ as negative.

```formula
Net change for $+a\%$ then $+b\%$: $$a + b + \frac{ab}{100}\ \%$$
- Up 20% then down 20%: $20 - 20 - \frac{400}{100} = -4\%$ (a loss, not zero).
- Successive discounts 20% and 10%: $-20 - 10 + \frac{200}{100} = -28\%$, a single discount of 28%.
```

**Price up, use down (keep spending the same).** If the price rises by $r\%$, the new price is $\left(1 + \frac r{100}\right)$ times the old. To spend the same money you must use $\dfrac{1}{1 + r/100}$ of the old amount, a cut of

$$\frac{r}{100 + r}\times100\ \%$$

Price up 25% → cut use by $\frac{25}{125} = 20\%$.

```watchout
"A is 25% more than B" does **not** mean "B is 25% less than A". If B = 100, A = 125, and B is $\frac{25}{125} = 20\%$ less than A. The base changed.
```

## Profit, loss and discount

```definition
- **Cost price (CP):** what the seller paid. **Selling price (SP):** what the buyer pays.
- **Marked price (MP):** the price printed on the tag. **Discount** is given on the MP.
```

```formula
- Profit $= SP - CP$; Profit % $= \dfrac{SP - CP}{CP}\times100$ (always on **CP**).
- Discount % $= \dfrac{MP - SP}{MP}\times100$ (always on **MP**).
- $SP = CP\left(1 + \dfrac{p}{100}\right)$ for a profit of $p\%$.
```

**Selling two items at the same price, one at $x\%$ profit and one at $x\%$ loss.** Say each is sold for $S$. Costs are $\dfrac{S}{1 + x/100}$ and $\dfrac{S}{1 - x/100}$. Total cost $= S\cdot\dfrac{2}{1 - x^2/100^2}$, total sale $= 2S$. Total cost is bigger, so there is always a **loss** of

$$\frac{x^2}{100}\ \%$$

At 10% profit and 10% loss: loss $= 1\%$.

**Dishonest shopkeeper.** He sells at cost price but gives 900 g for 1 kg. He gets the price of 1000 g for goods costing 900 g, so his gain is $\dfrac{100}{900}\times100 = 11\frac19\%$. Rule: gain % $= \dfrac{\text{error}}{\text{true weight given}}\times100$.

```example Marked price and discount
:::given
A shop marks an item 40% above cost and gives a 25% discount.
:::find
Profit or loss %.
:::step Take CP = 100, then MP
140
:::step SP after 25% off $= 140\times0.75$
105
:::answer
**5% profit.**
```

## Ratio and proportion

```definition
A **ratio** $a : b$ compares two quantities of the same kind. It does not change when both terms are multiplied or divided by the same number ($6 : 9 = 2 : 3$).
```

**Dividing a sum in a ratio.** If $S$ is split as $a : b$, there are $a + b$ equal shares in all, each worth $\dfrac{S}{a + b}$. So the parts are $\dfrac{a}{a + b}S$ and $\dfrac{b}{a + b}S$.

**Joining two ratios.** $A : B = 2 : 3$ and $B : C = 4 : 5$. Make $B$ the same in both: multiply the first by 4 and the second by 3. Then $A : B : C = 8 : 12 : 15$.

```remember
- Mean proportional of $a$ and $b$: $\sqrt{ab}$ (because $a : x = x : b$ gives $x^2 = ab$).
- Partnership: profit is shared in the ratio **money × time** of each partner.
```

## Averages

```definition
**Average** = sum of the values ÷ number of values. So **sum = average × count**: this one line solves nearly every average question.
```

**A new value joins.** 10 students average 50 marks (sum 500). A new student with 72 marks joins: new sum 572, new count 11, average 52. The newcomer brings $72 - 50 = 22$ marks above the old average, and these 22 are spread over 11 people, raising the average by 2.

**Average speed** is not the plain average of speeds; see the speed lesson ($\frac{2ab}{a+b}$ for equal distances).

```example Wrong entry
:::given
The average of 20 numbers was 45. One number, 64, was read as 46.
:::find
Correct average.
:::step Wrong sum $= 20\times45$
900
:::step Correct sum $= 900 - 46 + 64$
918
:::answer
**45.9.**
```

## Ages

Ages change by the same amount for everyone: in 5 years, everyone is 5 years older. So the **difference** between two people's ages never changes.

```example Ratio of ages
:::given
The ratio of A's and B's present ages is 3 : 5. After 6 years it will be 3 : 4.
:::find
A's present age.
:::step Write ages as $3x$ and $5x$; after 6 years $\dfrac{3x + 6}{5x + 6} = \dfrac34$
$12x + 24 = 15x + 18$
:::step Solve
$x = 2$
:::answer
**A is 6 years old** (B is 10).
```

## Mixtures and alligation

**Alligation** finds the ratio in which two things are mixed to get a mean value. If a cheap item costs $c$, a dear one $d$, and the mixture is worth $m$:

$$\frac{\text{cheap}}{\text{dear}} = \frac{d - m}{m - c}$$

**Why:** with quantities $q_1$ (cheap) and $q_2$ (dear), total cost $q_1c + q_2d = (q_1 + q_2)m$. Rearrange: $q_1(m - c) = q_2(d - m)$.

```example Rice at two prices
:::given
Rice at ₹40/kg and ₹55/kg is mixed to sell at ₹45/kg (no profit).
:::find
Ratio of mixing.
:::step Cheap : dear $= (55 - 45) : (45 - 40)$
$10 : 5$
:::answer
**2 : 1.**
```

**Repeated replacement.** A vessel holds $V$ litres of milk. Take out $r$ litres and fill with water, $n$ times. Each time the milk left is multiplied by $\left(1 - \frac rV\right)$, because the same fraction of whatever milk is there goes out. So milk left $= V\left(1 - \dfrac rV\right)^n$.

## How the exam asks it

```remember
- Profit % on **cost price**; discount % on **marked price**.
- Successive changes: $a + b + \frac{ab}{100}$.
- Same SP, $x\%$ profit and $x\%$ loss → always a loss of $\frac{x^2}{100}\%$.
- Average: sum = average × count.
- Ages: the difference never changes.
- Alligation: cheap : dear $= (d - m) : (m - c)$.
```

**Typical APSC question:** If the price of sugar rises by 25%, by how much must a family cut its use to keep spending the same? (A) 25% (B) 20% (C) 15% (D) 30%. Answer: (B)
