**Answer: (D) Control unit.**

### The idea, as a story
A kitchen in a hotel. The **head cook** reads the order slip aloud: "Two dosas, one tea!" He himself cooks nothing; he only **tells** each one what to do and when. The cooks at the stove do the work. On the table lie the things just needed.

- head cook = **control unit** (CU)
- cooks = **ALU**: adds, subtracts, compares
- table = **registers**
- small shelf beside it = **cache**

### This question
*Reads, interprets and sends control signals* → **control unit**. Option **(D)**.

### Why not the others
- **(A) ALU** is the main trap: "the part that works". It calculates, but only when told.
- **(C) Register** and **(B) Cache** only **keep** data for a short time.

### The round that never stops
**Fetch → Decode → Execute** (→ Store). The CU fetches the instruction from memory, decodes it, and gives the order to execute. A 3 GHz processor has three thousand million ticks a second for this.

### CPU = CU + ALU + registers
This line is asked again and again. RAM and hard disk are **not** part of the CPU.

### Two registers with a name
- *Program counter*: address of the **next** instruction
- *Instruction register*: the one being worked on now

You know both from the 8085.

```remember
**CU commands, ALU calculates, registers hold.**
```
