**Answer: (A) 5.**

### The idea, as a story
In Morse code *E* is one dot and *Q* four signs: good for a human ear, bad for a machine, which wants each letter to be **equally long**. **Émile Baudot**, a French telegraph officer, took five keys (1870s): 5 fingers, 5 bits for each letter. **Donald Murray** changed it around 1901 so that the most used letters needed the fewest holes in the paper tape. With it the teleprinters rattled in every newspaper office till the 1980s.

### This question
→ **5 bits**. Option **(A)**.

### Why not the others
- **(B) 7**: **ASCII** (1963): $2^7 = 128$ characters. The main trap.
- **(C) 8**: extended ASCII, EBCDIC (IBM): 256.
- **(D) 4**: BCD: only the digits.

### But 5 bits give only 32 patterns!
26 letters + 10 digits = 36: too many. The trick: a **shift** sign, as on a keyboard: "now letters", "now figures". So each pattern has two meanings.

### Codes in a row
| Code | Bits | Characters |
|---|---|---|
| BCD | 4 | 10 digits |
| **Baudot/Murray** | **5** | 32 (× 2 by shift) |
| ASCII | 7 | 128 |
| EBCDIC | 8 | 256 |
| Unicode | 8 to 32 | all scripts, also Assamese |

### His name today
**Baud** = number of signal changes per second.

```remember
One hand, **5** fingers: **Baudot, Murray: 5 bits**. ASCII: 7.
```
