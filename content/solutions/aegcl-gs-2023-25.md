**Answer: (B) EFMIJ.**

### The idea
A code is a machine: the same change is made to every letter. Find out what the machine did to the first word, letter by letter. Then put the second word through the same machine.

### This question, step by step
1. N → O, O → P, I → J, D → E, A → B.
2. Every letter became the **next** letter: +1.
3. Do it for DELHI: D → **E**, E → **F**, L → **M**, H → **I**, I → **J**.
4. Result: **EFMIJ**. Option **(B)**.

```formula
rule: letter + 1
```

### A faster way
Look at the first letter only. D + 1 = E. Only option (B) begins with E. Done in five seconds. But first make sure that the rule is the same for all letters (check two or three of them).

### Why not the others
- **(A) CDKGH** is −1, going backwards.
- **(C) FGNJK** is +2.
- **(D) IHLED** is DELHI written backwards.

Each wrong option is another common machine. That is how such options are made.

```remember
Common machines: +1, −1, +2, written backwards, and A ↔ Z (opposite letters add up to 27). Test the first two letters, and you know which one it is.
```

**Asked before (APSC):** AEGCL Paper II 2023 Q25.
