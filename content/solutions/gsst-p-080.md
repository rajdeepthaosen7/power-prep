**Answer: (C) RAM.**

### The idea, as a story
You write on the **blackboard** and in your **notebook**. In the evening the board is wiped; the notebook stays. The board is quick and large, all can see it, but only for now.

- blackboard = **RAM**: works only with power: *volatile* (it flies away; *volare* = fly)
- notebook = hard disk, SSD
- printed book = **ROM**: can only be read

### This question
Contents lost without power → **RAM**. Option **(C)**.

### Why not the others
- **(D) ROM** is the main trap: only one letter different. *Read Only Memory*: it keeps the start program (BIOS).
- **(A) Hard disk**: stores by magnetism. **(B) SSD**: stores by trapped charge (flash). Both keep it for years.

### Why does RAM forget?
In *DRAM* each bit is a tiny **capacitor**. It leaks, so it must be refreshed many times in a second. No power, no refresh, all gone. *SRAM* (in the cache) is a flip-flop of transistors: needs no refresh, but power all the same.

| | DRAM | SRAM |
|---|---|---|
| made of | capacitor | flip-flop |
| speed | slower | faster |
| used as | main memory | cache |

### So
Save your file! Until you press *save*, it stands only on the blackboard.

```remember
**RAM** = blackboard, volatile. **ROM** = printed book.
```
