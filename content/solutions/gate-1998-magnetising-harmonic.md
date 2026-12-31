**Answer: (A) 3rd harmonic.**

### The idea
The supply voltage is a sine, so the flux must be a sine as well. But iron **saturates**: near the peak of the flux it is almost full, and a lot of extra current is needed for the last bit. So the current has a sharp **peak** in the middle of each half-cycle.

What does such a peaked wave consist of? Take a sine and add a small wave with three times the frequency, so that it helps in the middle and works against the sides. The result is narrow and high, just the shape we need.

### This question, step by step
1. The positive and the negative half look alike. So there are only **odd** harmonics: 3, 5, 7, …
2. The higher the harmonic, the smaller it is.
3. The largest one is the **3rd**, option **(A)**. It can reach 40% of the fundamental at rated voltage.

### Why not the others
**(B) 5th**, **(C) 7th** and **(D) 13th** are present too, but much smaller. The trap is a mix-up with **converters**: a six-pulse rectifier has the 5th and 7th as its largest harmonics, and no 3rd.

Why it matters: in a three-phase star without a neutral, the third-harmonic currents cannot flow, because all three are in phase. Then the voltages are distorted. A **delta** winding gives them a closed path.

```remember
Saturated iron: **3rd**. Six-pulse converter: 5th and 7th.
```
