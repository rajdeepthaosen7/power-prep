Often we already know something about the result, for example "the first ball drawn was white". Then the chances of the rest change. This is conditional probability. With it come three tools that GATE uses again and again: the multiplication rule, independence and Bayes' theorem.

## Conditional probability and independence

```definition
- **Conditional probability $P(A \mid B)$:** the probability of $A$ when we know that $B$ has happened. Read it as "$A$ given $B$".
- **Independent events:** knowing that $B$ happened does not change the chance of $A$, so $P(A \mid B) = P(A)$.
- Tosses of a coin and rolls of a die are independent of each other. Draws **without putting back** are not.
```

```formula
- $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$, $\quad P(B) > 0$.
- **Multiplication rule:** $P(A \cap B) = P(B)\,P(A \mid B) = P(A)\,P(B \mid A)$.
- **Independence test:** $A$, $B$ independent $\iff P(A \cap B) = P(A)\,P(B)$.
- For independent events: $P(A \cap B \cap C) = P(A)P(B)P(C)$ and $P(\text{none}) = (1 - P(A))(1 - P(B))\cdots$
```

### Why we divide by $P(B)$

Somebody tells you: "it is raining outside". From this moment all dry days are out. Your world has become smaller: only the rainy days are left. So ask: **of the rainy days, how many are also windy?** That is the share of $A\cap B$ in $B$, and that is exactly $\frac{P(A\cap B)}{P(B)}$. Conditional probability is not a new thing. It is the old counting in a smaller world.

Multiply both sides by $P(B)$ and you have the multiplication rule: first $B$ must happen, and then, in the new world, $A$.

**Independent** means that the news about $B$ does not help you with $A$. The share of windy days is the same among rainy days and among all days.

```example Worked example 1: drawing without putting back
A bag has 5 red and 3 green balls. Two balls are drawn one after the other without putting back. Find the probability that both are red.
:::given first draw from 8 balls, second draw from the 7 that are left
:::find $P(\text{red, red})$
:::idea After the first ball the bag has changed.
:::step First red.
$\dfrac58$
:::step Second red, given the first was red (4 red of 7 left).
$\dfrac47$
:::answer $\ans{P = \dfrac58 \times \dfrac47 = \dfrac{5}{14}}$
:::more **Each sweet eaten changes the bag.**

**Wrong turns**
- 25/64: with putting back.
- 5/8 + 4/7.
- 4/8.

**By counting:** C(5,2)/C(8,2) = 10/28 ✓ the same: "both at once" = "one after another without return".

**All cases:** RR 20/56, RG 15, GR 15, GG 6: sum 56 ✓.

**One of each colour:** 30/56: two orders!

**Second red, first unknown:** 20/56 + 15/56 = ⅝ ✓ unchanged (example 5).

**Big bag** (5000 and 3000): 0.39: with or without return equal.

**In factories:** drawing 2 of 8 parts of which 3 are bad: both good: this very number.
:::remember **P(A)·P(B after A).**
```

```example Worked example 2: a condition that changes the count
Two dice are rolled and the sum is 8. Find the probability that one of them shows 6.
:::given the pairs with sum 8: $(2,6), (3,5), (4,4), (5,3), (6,2)$, 5 pairs
:::find $P(\text{a } 6 \mid \text{sum} = 8)$
:::idea With what you already know the world is smaller.
:::step Pairs with a 6 among these.
$(2,6), (6,2)$
:::answer $\ans{P = \dfrac25}$. The condition makes the 5 pairs our new sample space.
:::more **A witness says "the sum was 8":** 31 of 36 worlds vanish.

**Wrong turns**
- 2/36; 11/36.
- ⅖ of (4,4) counted twice.
- ⅓.

**By formula:** P(6 and sum 8)/P(sum 8) = (2/36)/(5/36) ✓.

**Compare without the hint:** 11/36 = 0.31 → 0.40: the hint raised it; for sum 5: 0; for sum 12: 1.

**Other way round:** P(sum 8 | a six) = 2/11: not the same!: confusing the two is **the** mistake of courts and doctors: needs Bayes.

**Words:** "given that", "if it is known", "of those which": all mean: smaller world.

**Tip:** write the small list; formulas only when lists are too long.
:::remember **Count only within the condition.**
```

```example Worked example 3: is it independent?
For two switches, $P(A \text{ works}) = 0.6$, $P(B \text{ works}) = 0.5$ and $P(\text{both work}) = 0.3$. Are they independent?
:::given $P(A)P(B) = 0.6 \times 0.5 = 0.3$
:::find whether $P(A \cap B) = P(A)P(B)$
:::idea Independent: one tells nothing about the other.
:::step Compare.
$0.3 = 0.3$
:::answer $\ans{\text{Yes, independent}}$. If the product had not matched, they would be dependent.
:::more **Two lamps on separate wires:** one says nothing about the other.

**Wrong turns**
- "Both work can happen together, so dependent".
- Exclusive = independent: just the opposite: exclusive events (both never) with P > 0 are strongly dependent.

**All four fields:** both 0.3; only A 0.3; only B 0.2; none 0.2 ✓ = 0.4 · 0.5.

**At least one:** 0.6 + 0.5 − 0.3 = 0.8 = 1 − 0.2 ✓.

**If both = 0.35:** positive link (same power supply); 0.1 (smallest possible: 0.6 + 0.5 − 1): negative link.

**Test in conditional form:** P(B | A) = 0.3/0.6 = 0.5 = P(B) ✓.

**Three events:** pairwise independent is not enough: also the triple product.

**In reality:** two pumps on one cable are not independent: common-cause failure.
:::remember **P(both) = P(A)·P(B).**
```

```example Worked example 4: taking turns (a geometric series)
A and B take turns to toss a fair coin, A first. Whoever gets the first head wins. Find the chance that A wins.
:::given each toss gives a head with $p = \tfrac12$
:::find $P(\text{A wins})$
:::idea A wins now, or both miss and it starts again.
:::step A wins on toss 1, 3, 5, ... Each round of two tails multiplies by $\tfrac14$.
$P = \dfrac12 + \dfrac14\cdot\dfrac12 + \left(\dfrac14\right)^2\dfrac12 + \cdots$
:::step Sum of a geometric series $\dfrac{a}{1 - r}$.
$\dfrac{1/2}{1 - 1/4} = \dfrac23$
:::answer $\ans{P(\text{A wins}) = \dfrac23}$. Short cut: $P = \dfrac{p}{1 - q^2}$ with $q = 1 - p$.
:::more **Who begins has the first bite in every round.**

**Wrong turns**
- ½: "fair coin".
- ½ + ¼ = ¾: B's toss counted.

**By one equation:** P = ½ + ½ · ½ · P (after two misses the game begins anew): ¾P = ½: ⅔ ✓: quicker than the series.

**B wins:** ⅓ = half of A's: since B stands always one miss behind: ratio 1 : q: P_A = 1/(1 + q) ✓ short formula.

**With a die** (six wins): 6/11.

**Three players:** 1 : ½ : ¼ → 4/7, 2/7, 1/7.

**Expected number of tosses:** 2.

**GATE** has this almost yearly: with dice, coins, archers of different skill: then ratio p₁ : q₁p₂: e.g. 0.3 and 0.5: 0.3 : 0.35.
:::remember **First player: p/(1 − q²).**
```

## Total probability and Bayes' theorem

```formula
- **Total probability:** if $B_1, B_2, \dots, B_n$ split the sample space (one and only one of them happens), then
  $P(A) = P(B_1)P(A \mid B_1) + P(B_2)P(A \mid B_2) + \dots + P(B_n)P(A \mid B_n)$.
- **Bayes' theorem:** $P(B_i \mid A) = \dfrac{P(B_i)\,P(A \mid B_i)}{P(A)}$.
- Use total probability for "what is the chance of $A$?". Use Bayes for "$A$ happened; which cause was it?".
```

### Total probability and Bayes with plain numbers

Two machines make bulbs. Machine 1 makes 60 % of them, 2 % of its bulbs are bad. Machine 2 makes 40 %, and 5 % are bad. A bulb is bad. Which machine made it?

Imagine 1000 bulbs. Machine 1 made 600, and 12 of them are bad. Machine 2 made 400, and 20 of them are bad. So there are 32 bad bulbs in all. That was **total probability**: walk along each branch and add. Of these 32 bad ones, 20 come from machine 2. So the chance is $\frac{20}{32} = 0.625$. That was **Bayes**: the share of one branch in the total.

![Follow each branch, multiply along it, add at the end](fig:pr-tree)

You see why Bayes' formula looks as it does: the branch you ask for on top, the sum of all branches below. And you see what surprises people: machine 2 makes fewer bulbs, but it is the more likely culprit.

```example Worked example 5: a ball removed without looking
A box has 4 white and 6 black balls. One ball is taken out and thrown away without looking. Find the chance that the next ball is white.
:::given the first ball is white with $\tfrac4{10}$, black with $\tfrac6{10}$
:::find $P(\text{second white})$
:::idea A ball you did not see changes nothing.
:::step Total probability over the two cases.
$\dfrac{4}{10}\cdot\dfrac39 + \dfrac{6}{10}\cdot\dfrac49 = \dfrac{12 + 24}{90}$
:::answer $\ans{P = \dfrac{36}{90} = \dfrac25}$, the same as before. A ball we did not look at changes nothing.
:::more **A letter thrown away unread changes no news.**

**Wrong turns**
- 3/9 or 4/9: as if we knew.
- 0.4 · 0.9.

**By symmetry:** each place in the row is equal: the second ball has the same chance as the first, as the tenth ✓: lottery: it does not matter whether you draw first or last.

**If you did look:** white: 3/9; black: 4/9: mean 0.4 ✓.

**Two thrown away unseen:** still 0.4.

**Backwards:** the second is white: what was the first? P(first white | second white) = 12/36 = ⅓ ✓ Bayes.

**Total probability** = weighted mean of the cases: weights 0.4 and 0.6: this formula carries the whole lesson.

**A puzzle against it:** the show with three doors: the host **knows** and shows a goat: then information flows, and changing is worth ⅔.
:::remember **Still 4 of 10.**
```

```example Worked example 6: Bayes with two machines
Machine M1 makes 60% of the bulbs and 2% of its bulbs are faulty. Machine M2 makes 40% and 5% of its bulbs are faulty. A bulb is found faulty. Find the chance that M2 made it.
:::given $P(M_1) = 0.6$, $P(F \mid M_1) = 0.02$, $P(M_2) = 0.4$, $P(F \mid M_2) = 0.05$
:::find $P(M_2 \mid F)$
:::idea Take 1000 bulbs: 12 bad ones from M1, 20 from M2. So 20 of 32.
:::step Total probability of a faulty bulb.
$P(F) = 0.6(0.02) + 0.4(0.05) = 0.012 + 0.020 = 0.032$
:::step Bayes.
$P(M_2 \mid F) = \dfrac{0.020}{0.032}$
:::answer $\ans{P(M_2 \mid F) = 0.625}$
:::more **32 broken lamps in the box:** 20 carry the stamp M2.

**Wrong turns**
- 0.4; 0.05; 0.02.
- 5/(5 + 2) = 0.714: production shares forgotten.

**As a table for 1000 pieces**

| | M1 | M2 | sum |
|---|---|---|---|
| bad | 12 | 20 | 32 |
| good | 588 | 380 | 968 |

All questions can be read: M1 given good: 588/968 = 0.607.

**Before 40%, after 62.5%:** evidence shifts belief.

**The medical classic:** 1% ill, test 99% right: positive: ill only with 50%: because the many healthy make as many false alarms.

**In engineering:** which unit caused the alarm? Repair first the one with the greatest posterior ✓.

**Three machines:** one more row, nothing new.

**Ratio form:** 12 : 20 = 3 : 5 ✓.
:::remember **Bayes = this way ÷ all ways.**
```

```remember
- "Given that ..." means conditional probability: shrink the sample space to what is given.
- Drawing without putting back: multiply the chances step by step, changing the counts each time.
- An unseen ball that is thrown away does not change the chance for the next draw.
- Repeated independent tries until a success: the chances form a geometric series, $\sum ar^k = \dfrac{a}{1 - r}$.
```

```watchout
- $P(A \mid B)$ and $P(B \mid A)$ are different. Bayes turns one into the other.
- Mutually exclusive events (with positive chances) are never independent: if one happens, the other cannot.
- To test independence from a table, find the single-event chances by adding rows or columns first.
```

## Exercise 3B

1. $P(A) = 0.4$, $P(B) = 0.5$, $P(A \cap B) = 0.2$. Find $P(A \mid B)$. Are $A$ and $B$ independent?
2. Two cards are drawn without putting back from a pack of 52. Find the probability that both are aces.
3. A die is rolled and the result is even. Find the probability that it is 6.
4. A fair coin is tossed until the first head. Find the probability that it takes exactly 3 tosses.
5. Two independent switches close with probability 0.9 each. Find the chance that at least one closes.
6. A and B take turns rolling a fair die, A first. The first to roll a 6 wins. Find $P(\text{A wins})$.
7. Box 1 has 2 red, 3 blue balls; box 2 has 4 red, 1 blue. A box is chosen at random and a ball is drawn. Find $P(\text{red})$.
8. In question 7 the ball is red. Find the chance that it came from box 2.
9. A test finds a disease with probability 0.95 when it is present and gives a false alarm with probability 0.1. 2% of people have the disease. A person tests positive. Find the chance that the person has the disease (2 decimals).
10. Two coins: $P(HH) = 0.25$, $P(HT) = 0.25$, $P(TH) = 0.25$, $P(TT) = 0.25$. Are the tosses independent?

**Answers:** 1. $0.4$; yes 2. $\tfrac{1}{221}$ 3. $\tfrac13$ 4. $\tfrac18$ 5. $0.99$ 6. $\tfrac{6}{11}$ 7. $\tfrac35$ 8. $\tfrac23$ 9. $0.16$ 10. yes
