**Answer: (D) 1,024 bytes.**

### The idea
We count in tens, because we have ten fingers. A computer has only two (0 and 1), so round numbers are powers of **2**: 2, 4, 8, ..., 512, **1024**. $2^{10} = 1024$ lies so near to 1000 that people borrowed the word *kilo* for it.

### This question, step by step
1. $1\,\text{KB} = 2^{10}$ bytes = **1,024 bytes**. Option **(D)**.

### Why not the others
- **(A) 1,000 bytes** is the main trap. In physics kilo = 1000. Makers of hard disks count so too: your "1 TB" disk shows only 931 GB in the computer. Nobody has cheated you; they count differently.
- **(C) 1,024 bits**: right number, wrong unit: that would be 1 K**b**.
- **(B) 1,000 bits**: both wrong.

### The clean names
Since 1998 there's an own word: **KiB** (*kibibyte*) = 1024, KB = 1000. In exams the old way is still meant.

### Powers of two worth keeping
| | |
|---|---|
| $2^{10}$ | 1024: 1 K |
| $2^{16}$ | 65,536: **64 K**: memory of the 8085 |
| $2^{20}$ | 1 M |
| $2^{30}$ | 1 G |
| $2^{32}$ | 4 G |

With them: "How many address lines for 4 KB?" $4\,\mathrm K = 2^2\times2^{10} = 2^{12}$ → **12**.

```remember
1 KB = $2^{10}$ = **1024 bytes** (not bits, not 1000).
```
