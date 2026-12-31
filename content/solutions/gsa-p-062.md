**Answer: (A) Monday.**

### The idea
Every seven days the weekday comes back. So only the **remainder** after division by 7 matters.

And count the **steps**, not the dates: from the 1st to the 2nd is one step. From the 1st to the 26th: 25 steps.

### This question, step by step
1. Steps: $26 - 1 = 25$.
2. $25 = 3\times7 + 4$ → 4 days on.
3. Thursday → Fri, Sat, Sun, **Mon**. Option **(A)**.

Or: 1, 8, 15, 22 January are all Thursdays. 26 = 22 + 4 → Monday. Quick and safe.

### Why not the others
- **(C) Tuesday** = 26 steps, remainder 5: the first day counted too. The main trap.
- **(B) Sunday** = one too few.
- **(D) Thursday**: it would be the 22nd or 29th.

### First day of each month
From month to month the weekday moves on by the days beyond 28: a month with 31 days: **+3**, with 30: +2, February 28: **0**, 29: +1.

So 1 February 2026: Thursday + 3 = Sunday; 1 March also Sunday; 1 April: +3 = Wednesday.

### Republic Day in other years
26 January 2027: one year later, no 29 February between: Monday + 1 = **Tuesday**.

### Without any starting day
Keep an anchor: in every year 4/4, 6/6, 8/8, 10/10 and 12/12 fall on the **same** weekday. 2026: Saturday. (John Conway's *doomsday* trick.)

```remember
Steps = **date − date**, divide by 7, take the remainder.
```
