**Answer: (B) 3 A and 2 Ω.**

### The idea
A source decides one thing and the resistor decides the rest.

- A **current source** pushes its current through any resistor. Power is $P = I^2R$. A bigger $R$ takes **more** power.
- A **voltage source** holds its voltage on any resistor. Power is $P = \dfrac{V^2}{R}$. A bigger $R$ takes **less** power.

"The same magnitude" means the same number: $x$ amperes in one case, $x$ volts in the other.

```formula
$$P_1 = x^2R, \qquad P_2 = \frac{x^2}{R}$$
Divide: $\dfrac{P_1}{P_2} = R^2$. Multiply: $P_1P_2 = x^4$.
```

### This question, step by step
1. $x^2R = 18$.
2. $\dfrac{x^2}{R} = 4.5$.
3. Divide the first by the second: $R^2 = \dfrac{18}{4.5} = 4$, so $R = 2$ Ω.
4. Put it back: $x^2 = \dfrac{18}{2} = 9$, so $x = 3$. The current source is 3 A. Option **(B)**.

**Check:** $3^2 \times 2 = 18$ W ✓ and $\dfrac{3^2}{2} = 4.5$ W ✓

### A faster way: test the options
The current source case gives **more** power (18 > 4.5), so $R$ must be more than 1 Ω. (A) and (D) are out at once. For (C), $1^2 \times 18 = 18$ ✓ but $\dfrac{1}{18} \ne 4.5$ ✗. Only (B) is left.

### Why not the others
All four options give $I^2R = 18$: (A) $18 \times 1$, (B) $9 \times 2$, (C) $1 \times 18$, (D) $36 \times 0.5$. So the first condition alone tells nothing. The trap is to stop there and tick the first one that fits.

```remember
When options all pass the first test, use the second condition. Ratio of the two powers = $R^2$.
```
