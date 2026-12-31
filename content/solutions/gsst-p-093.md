**Answer: (B) Sentinel.**

### The idea, as a story
A *sentinel* is a **guard** at the gate. Data comes in one after another: marks of students: 45, 67, 82, ... The program doesn't know how many there will be. So one agrees: when **−1** comes, it's over. −1 can never be a mark, so there's no mix-up. The guard stands at the end of the row.

### This question
A special value at the end → **Sentinel**. Option **(B)**.

### Why not the others
- **(C) Flag** is the main trap: a flag is a variable that is **raised** when something has happened: *found = true*. You know the flags of the 8085: zero, carry, sign. A flag stands **beside** the data, a sentinel stands **in** the row.
- **(A) Parity bit**: extra bit to find errors: makes the number of ones even or odd.
- **(D) Pointer**: holds an **address**.

### Where do you meet sentinels?
- In C a text ends with `\0`.
- A linked list ends with *NULL*.
- *EOF* at the end of a file.

### Choose it well
It must be a value that can **never** be real. For temperatures −1 would be bad: in Tawang it's possible. Take −999.

### In a loop
Read → is it −1? → no: add, read again; yes: stop. Read once **before** the loop, otherwise −1 is added too: a classical mistake.

```remember
Guard at the end of the row = **sentinel**. Flag = raised beside it.
```
