**Answer: (C) 0100.**

### The idea
*Complement* = what is missing to make it full. For a binary digit, full is 1. If I have 1, 0 is missing; if I have 0, 1 is missing. So: **turn every bit over**, like a photo negative.

### This question, step by step
1. 1 0 1 1
2. 0 1 0 0
3. **0100**. Option **(C)**.
4. Check: number + complement = 1111: 1011 + 0100 = 1111 ✓.

### Why not the others
- **(D) 0101** is the **2's** complement: 0100 + 1. The main trap: read the number in front of *complement*.
- **(A) 1100**: 1011 + 1.
- **(B) 1011**: the number itself.

### In decimal it's the 9's complement
9's complement of 374: 625 (each digit up to 9). 10's complement: 626. The same pair of ideas.

### What is it for?
A computer can only add. $A - B$ becomes $A +$ (complement of B). With the 1's complement there's one ugly thing: **two zeros**: 0000 and 1111. That's why one uses the 2's complement.

### In hardware
Just a row of **NOT** gates. Or XOR gates with a control line: 0 → number passes, 1 → turned over. This is the adder-subtractor from your digital book.

```remember
1's = **flip** all. 2's = flip **+ 1**. Check: number + 1's = all ones.
```
