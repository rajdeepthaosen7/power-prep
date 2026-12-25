**Answer: (C) always complementary.**

### The idea
A normal gate forgets at once. Take the input away, and the output changes. But a computer must **remember**. The smallest memory is one bit: 0 or 1. The circuit that keeps it is the **flip-flop**.

How can gates remember? Take two gates and let **each one hold the other**. The output of the first goes to the input of the second, and back.

![Two gates holding each other](fig:sol-jmaegcl-2023-82)

Say the upper output is 1. It forces the lower one to 0. The lower 0 keeps the upper one at 1. So the state holds itself. It is just like a see-saw: if one side is up, the other is **down**. It can rest in only two positions.

The two outputs are called $Q$ and $\bar Q$ ("Q bar").

```formula
$Q = 1$ → $\bar Q = 0$ (the flip-flop stores 1, "set")

$Q = 0$ → $\bar Q = 1$ (it stores 0, "reset")
```

One is always the opposite of the other: **complementary**. Option **(C)**.

### Why two outputs?
The opposite value is needed very often in the next gates, and here it comes free. No extra inverter is needed.

### Why not the others
- **(A) always 0** and **(B) always 1:** then it could store nothing.

**The one exception:** in a simple SR latch of NOR gates, if you put $S = R = 1$, both outputs become 0. This input is **forbidden**, just because it breaks the rule. The JK flip-flop was invented to remove this problem.

```remember
Flip-flop = see-saw: $Q$ and $\bar Q$ are always **opposite**. One flip-flop stores **one bit**.
```
