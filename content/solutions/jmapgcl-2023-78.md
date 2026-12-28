**Answer: (A) cut-off and linear regions.**

### The idea
A good switch is either fully open or like a piece of wire. For a MOSFET:
- **Off:** cut-off, no channel.
- **On:** the channel is wide open and behaves like a very small **resistor** $R_{DS(on)}$. Here $V$ and $I$ go in a straight line. So this region is called **ohmic** or **linear**.

### This question
Option **(A)**.

### Why not the others
- **(B) cut-off and saturation** is the great trap. For a **BJT** the *on* state is called saturation. For a MOSFET the word *saturation* means something else: the current is held constant and a big voltage stands on the device. There it is an **amplifier**, and it would burn as a switch.
- **(C)** never turns off. **(D)** is no switching at all.

| | Off | On |
|---|---|---|
| BJT | cut-off | saturation |
| MOSFET | cut-off | **linear (ohmic)** |

```remember
**Same word, other meaning.** BJT saturation = MOSFET linear: low voltage across the device.
```

**Asked before (APSC):** JM APGCL 2023 Q78.
