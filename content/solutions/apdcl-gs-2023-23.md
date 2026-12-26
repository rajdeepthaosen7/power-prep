**Answer: (C) 5.**

### The idea, as a story
Before e-mail there was the **teleprinter**: a typewriter that sends its letters through a wire to another typewriter far away. How do you send letters through a wire that knows only "current on" and "current off"?

A Frenchman, **Émile Baudot**, gave each letter a pattern of **5** on/off signals (about 1870). Donald **Murray** from New Zealand improved it in 1901: the letters used most often got the patterns with the fewest holes, so the punching machine wore out less.

### Why just 5?
With $n$ bits one can make $2^n$ patterns.
- 4 bits: 16 patterns. Not enough for 26 letters.
- **5 bits: 32 patterns.** Enough.

### This question
Murray code → **5** bits. Option **(C)**.

### Why not the others
- **(D) 4** gives only 16 patterns. It is the trap for those who do not count.
- **(B) 9** and **(A) 25** are far too many for a slow machine.

And the figures? 26 letters + 10 figures = 36, more than 32. So there is a **shift** key: the same pattern means a letter or a figure.

```remember
Murray/Baudot 5 bits → ASCII 7 bits (128 signs) → Unicode for all scripts of the world. The unit **baud** is named after Baudot.
```

**Asked before (APSC):** APDCL Paper II 2023 Q23.
