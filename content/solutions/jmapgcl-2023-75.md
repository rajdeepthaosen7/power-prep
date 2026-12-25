**Answer: (C) 99.**

### The idea
A **transistor** has three legs: emitter, base, collector. The emitter sends out electrons. The base is very thin, so almost all of them fly through to the collector. Only a few are lost in the base.

Say 100 electrons start from the emitter. 99 reach the collector, 1 is lost in the base.

![Out of 100, one goes to the base](fig:sol-jmapgcl-2023-75)

Now we can compare in two ways:

- Collector against **emitter**: $\alpha = \dfrac{99}{100} = 0.99$. This is the current gain in **common base** mode, where the emitter is the input.
- Collector against **base**: $\beta = \dfrac{99}{1} = 99$. This is the current gain in **common emitter** mode, where the base is the input.

It is the same transistor. Only the way we look at it changes. In common emitter a tiny base current controls a current 99 times larger. That is why this mode is used in most amplifiers.

### Where the formula comes from
1. Kirchhoff: $I_E = I_C + I_B$.
2. $I_C = \alpha I_E$, so what is left for the base is $I_B = I_E - \alpha I_E = (1 - \alpha)I_E$.
3. $\beta = \dfrac{I_C}{I_B} = \dfrac{\alpha I_E}{(1 - \alpha)I_E}$.

```formula
$$\beta = \frac{\alpha}{1 - \alpha} \qquad \alpha = \frac{\beta}{1 + \beta}$$
```

### This question
$\beta = \dfrac{0.99}{1 - 0.99} = \dfrac{0.99}{0.01} = 99$. Option **(C)**.

### Why not the others
- **(D) 100** is $\dfrac{1}{1 - \alpha}$, the emitter current against the base current. It is the gain of the **common collector** mode, $\beta + 1$. This is the trap.
- **(A) 0.99** is $\alpha$ itself.
- **(B) 10.1** has no meaning here.

```remember
Think of 100 electrons: $\alpha = 0.99$ → 99 against 1. $\alpha = 0.98$ → 98 against 2 → $\beta = 49$.
```
