Probability is a number between 0 and 1 that says how likely something is. In GATE EE this chapter gives about 2 marks a paper, and most questions are short: dice, coins, balls in a box, or a random signal. This first lesson covers the words, the counting tools and the basic rules. Almost every later question uses them.

## What does "probability one half" mean?

Toss a coin once. Nobody can say what comes. Toss it 10 000 times, and everybody can say: about 5000 heads. That is the whole subject. **One result is a riddle, but many results together follow a rule.** Probability is the share that you would find in a very long row of tries.

So when a question frightens you, imagine that the experiment is done 1000 times, and simply count. "A machine makes 2 % bad parts" means: of 1000 parts, about 20 are bad. With such numbers even Bayes' theorem becomes easy.

## Words we use

```definition
- **Experiment:** something whose result we cannot say in advance (tossing a coin, rolling a die).
- **Outcome:** one possible result. **Sample space $S$:** the set of all outcomes.
- **Event:** a set of outcomes we care about, for example "an even number shows".
- **Equally likely outcomes:** every outcome has the same chance (a fair coin, a fair die).
- **Complement $A'$:** "not $A$". **$A \cup B$:** "$A$ or $B$ or both". **$A \cap B$:** "both $A$ and $B$".
- **Mutually exclusive:** $A$ and $B$ cannot happen together, so $P(A \cap B) = 0$.
```

```formula
- **Classical probability (equally likely outcomes):** $P(A) = \dfrac{\text{number of outcomes in } A}{\text{total number of outcomes}}$.
- $0 \le P(A) \le 1$, $\quad P(S) = 1$, $\quad P(A') = 1 - P(A)$.
- **Addition rule:** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. If $A, B$ are mutually exclusive: $P(A \cup B) = P(A) + P(B)$.
- **Not equally likely:** $P(A)$ = sum of the probabilities of the outcomes in $A$. All outcome probabilities add up to 1.
```

### Why these rules are true

**Addition rule.** Draw $A$ and $B$ as two circles. If you add their areas, the part in the middle is counted **twice**. So take it away once.

![Adding both circles counts the middle twice](fig:pr-venn)

**Complement.** Either $A$ happens or it does not. The two shares make the whole, which is 1.

**Why "at least one" goes by the complement.** "At least one six in 4 rolls" means one or two or three or four: many cases. Its opposite is only one case: no six at all. So find the easy one and take it from 1.

## Counting tools

```formula
- **Multiplication principle:** a job in two steps with $m$ and $n$ ways: $m \times n$ ways.
- **Permutations (order matters):** $^nP_r = \dfrac{n!}{(n - r)!}$. All $n$ things in a row: $n!$.
- **Combinations (order does not matter):** $^nC_r = \dbinom{n}{r} = \dfrac{n!}{r!\,(n - r)!}$. Also $\dbinom{n}{r} = \dbinom{n}{n - r}$.
- **Repetition allowed, order matters:** $n^r$ (for example $6^3 = 216$ results for three dice).
- **Repetition allowed, order does not matter** ($r$ items from $n$ kinds): $\dbinom{n + r - 1}{r}$.
- $n$ coin tosses: $2^n$ outcomes. Number with exactly $k$ heads: $\dbinom{n}{k}$.
```

### Where $^nP_r$ and $^nC_r$ come from

Five people, three chairs. For the first chair you have 5 choices, for the second only 4 are left, for the third 3. So $5\times4\times3 = 60$ ways. That is $^5P_3$. The formula $\frac{n!}{(n-r)!}$ only cuts off the tail: $\frac{5\cdot4\cdot3\cdot2\cdot1}{2\cdot1}$.

Now you only want a **team** of three, no chairs. The same three people were counted in every order: A B C, A C B, and so on, $3! = 6$ times. So divide: $60/6 = 10$. **A combination is a permutation in which we forgive the order.** That is the $r!$ in $^nC_r = \frac{n!}{r!(n-r)!}$.

**With repetition, order not important** (for example 3 pens from 4 colours): lay the pens in a row and put walls between the colours. With 4 colours you need 3 walls. So you have $3 + 3 = 6$ places, and you choose which of them are walls: $\binom63 = 20$. In general $\binom{n + r - 1}{r}$. (GATE 2016 asked this.)

```example Worked example 1: one die
A fair die is rolled. Find the probability of getting a number greater than 4.
:::given 6 equally likely outcomes $\{1, 2, 3, 4, 5, 6\}$
:::find $P(\text{number} > 4)$
:::idea Count the good ones and divide by all.
:::step Favourable outcomes.
$\{5, 6\}$, that is 2 outcomes
:::answer $\ans{P = \dfrac{2}{6} = \dfrac13}$
:::remember **Only when all are equally likely.**
```

```example Worked example 2: two dice
Two fair dice are rolled. Find the probability that the sum is 7.
:::given $6 \times 6 = 36$ equally likely ordered pairs
:::find $P(\text{sum} = 7)$
:::idea Two dice are two different things: 36 pairs.
:::step Pairs with sum 7.
$(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$: 6 pairs
:::answer $\ans{P = \dfrac{6}{36} = \dfrac16}$
:::remember **Sum 7: 6 pairs, the most of all.**
```

```example Worked example 3: complement ("at least one")
A fair coin is tossed 4 times. Find the probability of at least one head.
:::given $2^4 = 16$ outcomes, only one of them (TTTT) has no head
:::find $P(\text{at least one head})$
:::idea "At least one" has many cases, "none" has only one.
:::step Use the complement.
$P(\text{no head}) = \dfrac{1}{16}$
:::answer $\ans{P = 1 - \dfrac{1}{16} = \dfrac{15}{16}}$. "At least one" is almost always easier through "none".
:::remember **1 − P(none).**
```

```example Worked example 4: a die that is not fair
On a loaded die, the chance of face $n$ is proportional to $n$. Find the chance of an even face.
:::given $P(n) = kn$ for $n = 1, \dots, 6$
:::find $P(\text{even})$
:::idea The shares are 1 to 6, 21 in all.
:::step All probabilities add up to 1.
$k(1 + 2 + \dots + 6) = 21k = 1$, so $k = \dfrac1{21}$
:::step Add the even faces.
$\dfrac{2 + 4 + 6}{21} = \dfrac{12}{21}$
:::answer $\ans{P(\text{even}) = \dfrac47}$
:::remember **First make the total 1.**
```

```example Worked example 5: choosing a committee
From 5 men and 4 women, 3 people are chosen at random. Find the probability that exactly 2 are women.
:::given total ways $\binom{9}{3} = 84$
:::find $P(\text{exactly 2 women})$
:::idea Choose the women, choose the men, multiply.
:::step Choose 2 of the 4 women and 1 of the 5 men.
$\binom42 \times \binom51 = 6 \times 5 = 30$
:::answer $\ans{P = \dfrac{30}{84} = \dfrac{5}{14}}$
:::remember **C(4,2)·C(5,1)/C(9,3).**
```

```example Worked example 6: the birthday type question
Four people are in a room. Each was born on one of the 7 days of the week, all days equally likely. Find the probability that at least two share the same day.
:::given $7^4$ equally likely ways to give each person a day
:::find $P(\text{at least two share})$
:::idea It is easier to count when all are different.
:::step Count the ways with all days different: $7 \times 6 \times 5 \times 4$.
$P(\text{all different}) = \dfrac{840}{2401} \approx 0.35$
:::answer $\ans{P(\text{at least two share}) \approx 1 - 0.35 = 0.65}$
:::remember **1 − 7·6·5·4/7⁴.**
```

```remember
- "At least one", "at least two share": find the chance of "none" or "all different", then take it away from 1.
- With order: permutations. Without order: combinations. Ask "does swapping two items give a new result?".
- For a die or coin that is not fair, first find the constant so that all chances add up to 1.
```

```watchout
- Ordered or not? "Values 1, 5 and 6 on three dice" can mean in that order (one way) or in any order (6 ways). Look at the options to see which one the paper means.
- Mutually exclusive is not the same as independent (see the next lesson).
- When outcomes are not equally likely, you cannot just count. Add their probabilities.
```

## Exercise 3A

1. A fair die is rolled. Find the probability of a prime number.
2. Two fair dice are rolled. Find the probability that the sum is 10 or more.
3. A coin is tossed 3 times. Find the probability of exactly 2 heads.
4. A card is drawn from a pack of 52. Find the probability that it is a king or a heart.
5. A box has 6 red and 4 blue balls. Two balls are drawn together. Find the probability that both are red.
6. In how many ways can 5 people stand in a row?
7. On a loaded die, $P(n) \propto n^2$. Find $P(6)$.
8. Three people each pick a number from 1 to 10 at random. Find the probability that all three numbers are different.
9. A fair coin is tossed 5 times. Find the probability of at least one tail.
10. $P(A) = 0.5$, $P(B) = 0.4$, $P(A \cap B) = 0.2$. Find $P(A \cup B)$ and $P(\text{neither})$.

**Answers:** 1. $\tfrac12$ 2. $\tfrac16$ 3. $\tfrac38$ 4. $\tfrac{4}{13}$ 5. $\tfrac13$ 6. 120 7. $\tfrac{36}{91}$ 8. $0.72$ 9. $\tfrac{31}{32}$ 10. $0.7$, $0.3$
