**Answer: (C) 7.**

### The idea
For each person there is a simple question: in or out? Q is always in. So only the other three can decide.

### This question, step by step
1. P, R, S: each in or out: $2\times2\times2 = 8$ teams.
2. One of them is Q quite alone. The team must have more than one member. So take it away.
3. $8 - 1 = $ **7**, option **(C)**.

### Check
Written out: QP, QR, QS (3 teams of two), QPR, QPS, QRS (3 of three), PQRS (1 of four). $3 + 3 + 1 = 7$ ✓.

### Why not the others
- **(D) 8** forgets to take off Q alone. This is the main trap. "Size exceeding one" says it.
- **(B) 6** forgets the team of all four.
- **(A) 5** has no base.

With few people it is safe to write them out. With many people the "in or out" way is much faster: 10 people with one fixed give $2^9 - 1 = 511$ teams.

If Q were not fixed, there would be $2^4 = 16$ groups. Without the empty one and the four single ones: 11.

```remember
"In or out" for each: **2ⁿ**. Then take off what is not allowed.
```
