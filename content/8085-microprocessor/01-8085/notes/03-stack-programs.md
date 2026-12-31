The **stack** is a part of the read/write memory (RAM) that the processor uses to keep data for a short time, mostly the return address of a subroutine. Many exam questions give you a short program and ask what is in a register, in memory or in SP at the end. This topic shows how to trace such programs one line at a time.

## The stack and the stack pointer

```definition
- **Stack:** a group of memory locations used in **last in, first out** (LIFO) order: the byte put in last comes out first, like a pile of plates.
- **Stack pointer (SP):** a 16-bit register that holds the address of the **top of the stack** (the last byte stored).
- The 8085 stack **grows downwards**: each store makes SP smaller.
- The programmer sets the stack first, for example LXI SP, 2000H.
```

![PUSH B: SP goes from 2000H to 1FFEH; B is stored at 1FFFH and C at 1FFEH](fig:mp1-stack)

### PUSH and POP

The stack always works with **pairs** (two bytes at a time).

```formula
- **PUSH rp:** SP ← SP − 1, (SP) ← high byte; SP ← SP − 1, (SP) ← low byte. **SP goes down by 2.**
- **POP rp:** low byte ← (SP), SP ← SP + 1; high byte ← (SP), SP ← SP + 1. **SP goes up by 2.**
- The pairs are B (BC), D (DE), H (HL) and **PSW** (A and the flags; A is the high byte).
```

```example Worked example 1: PUSH B
SP = 2000H, B = 32H, C = 57H. What happens on PUSH B?
:::given $\given{SP = 2000H}$, $\given{B = 32H}$, $\given{C = 57H}$
:::find memory and SP
:::idea The stack grows downward, like a pile hanging from the ceiling. First the high byte, then the low one.
:::step SP − 1, store the high byte B.
$(1FFFH) = 32H$
:::step SP − 1 again, store the low byte C.
$(1FFEH) = 57H$
:::answer $\ans{SP = 1FFEH}$, with 32H at 1FFFH and 57H at 1FFEH. B and C keep their values.
Sense check: one PUSH always takes SP down by 2.
:::more **Why downwards?** Program and data grow from below, the stack from the top: they share the free room in the middle and meet as late as possible.

**Wrong turns**
- C first: the order is **high byte first**; so the low byte lies at the lower address.
- Storing at 2000H: first count down, then store. What was at 2000H stays.
- SP = 2002H.

**POP goes the other way:** first the low byte from 1FFEH, then the high byte from 1FFFH: SP = 2000H again.

**A favourite trick:** PUSH B, then POP D: DE = 3257H: a copy of a pair in two bytes of program.

**Order matters:** PUSH B, PUSH D, later POP D, POP B: last in, first out. Turned round, the contents change places: sometimes on purpose.

**PSW** = A (high byte) and flags (low).
:::remember **PUSH: SP − 2. POP: SP + 2.**
```

```remember
- PUSH: SP − 2. POP: SP + 2. Nothing else about SP needs to be learnt for counting questions.
- **XTHL** swaps HL with the two bytes on top of the stack: L ↔ (SP), H ↔ (SP + 1). **SP does not change.**
- **SPHL** copies HL into SP.
- A **jump** (JMP, JZ, …) never touches SP.
```

```example Worked example 2: counting SP
SP = A001H. Find SP after PUSH PSW, XTHL, PUSH D, JMP FC70H (GATE EE 1994).
:::given $\given{SP = A001H}$
:::find $\find{SP}$
:::idea Only PUSH, POP, CALL, RET and RST move the pile. XTHL and JMP do not.
:::step PUSH PSW takes SP down by 2.
$A001H - 2 = 9FFFH$
:::step XTHL swaps data only; SP stays.
$9FFFH$
:::step PUSH D takes SP down by 2.
$9FFFH - 2 = 9FFDH$
:::step JMP changes PC only.
$9FFDH$
:::answer $\ans{SP = 9FFDH}$
Sense check: two PUSHes, so SP is 4 less than A001H.
:::more **Counting table**

| instruction | SP |
|---|---|
| PUSH, CALL, RST, interrupt | −2 |
| POP, RET | +2 |
| INX SP / DCX SP | ±1 |
| LXI SP, SPHL | new value |
| XTHL, JMP, PCHL, DAD SP | no change |

**Wrong turns**
- A001 − 2 = 9999: decimal borrow. In hex: A001 → A000 → 9FFF ✓.
- XTHL counted as a PUSH: it swaps HL with the two top bytes: one lies down, one is taken up: height the same.

**What does the target FC70H do?** Nothing for SP: put in to mislead.

**A conditional CALL** (CNZ) that is not taken leaves SP alone: check the flag first. And at the end of a subroutine the number of PUSHes and POPs must agree: otherwise RET takes data as an address: the most common real mistake.
:::remember **Count only what moves SP.**
```

## Subroutines: CALL and RET

A **subroutine** is a group of instructions written once and used many times. The main program jumps to it with CALL; at the end, RET brings the processor back to the line after the CALL.

```definition
- **CALL addr** (3 bytes): pushes the **return address** (the address of the instruction after CALL, that is CALL's address + 3) onto the stack, then loads PC with addr. SP goes down by 2.
- **RET:** pops the top two bytes of the stack into PC. SP goes up by 2.
- Conditional forms: CZ, CNZ, CC, CNC, … and RZ, RNZ, RC, RNC, … work only when the flag condition is true.
- **RST n** (n = 0 to 7): a 1-byte CALL to the fixed address **8 × n** in hex (RST 0 → 0000H, RST 5 → 0028H, RST 7 → 0038H).
```

```formula
On the real 8085, CALL does these steps in this order:
1. SP ← SP − 1, (SP) ← high byte of the return address
2. SP ← SP − 1, (SP) ← low byte of the return address
3. PC ← addr
```

```remember
- The return address is the address of the **next** instruction after the CALL: CALL's address + 3.
- A subroutine can change its own return address: POP H takes it into HL, the program changes HL, and PUSH H puts it back. The RET then goes to the new address.
- **PCHL** copies HL into PC: it is a jump to the address held in HL.
- **DAD rp** adds a pair to HL (HL ← HL + rp). DAD SP adds the stack pointer to HL.
```

```example Worked example 3: DAD SP and PCHL
SP = 2700H, PC = 2100H, HL = 0000H. At 2100H is DAD SP and at 2101H is PCHL. Find PC and SP after both run (GATE EE 2008).
:::given $\given{SP = 2700H}$, $\given{HL = 0000H}$
:::find $\find{PC}$, $\find{SP}$
:::idea HL is zero, so adding SP just copies it. Then PCHL jumps there.
:::step DAD SP: HL ← HL + SP.
$HL = 0000H + 2700H = 2700H$
:::step PCHL: PC ← HL.
$PC = 2700H$
:::step Neither instruction changes SP.
$SP = 2700H$
:::answer $\ans{PC = 2700H}$, $\ans{SP = 2700H}$
Sense check: the memory bytes around 2700H are never read; they are there to mislead.
:::more **How do you read the stack pointer?** There is no "MOV H, SP". So: HL = 0, add SP: a copy. That is what LXI H, 0; DAD SP is for in real programs.

**Wrong turns**
- PC = 2102H: PCHL is a jump, although no address is written.
- PCHL loads the **contents** of memory at HL: no, HL itself.
- SP = 2702H: DAD only reads SP.

**DAD touches only CY** (from bit 15), no other flag: asked too.

**Why is PCHL useful?** Jump tables: calculate an address from a key number, put it into HL, jump: a "switch" in machine language.

**Similar pairs**

| | does |
|---|---|
| SPHL | SP ← HL |
| PCHL | PC ← HL |
| XCHG | HL ↔ DE |
| XTHL | HL ↔ top of the stack |
:::remember **PCHL = jump to the address in HL.**
```

## Tracing a program, line by line

The safest way to answer a "what is in A at the end?" question is to make a small table with one row per instruction and write down every register that changes. Watch the flags each instruction changes, because the jumps depend on them.

```example Worked example 4: a loop with RLC
MVI A, 10H; MVI B, 10H; BACK: NOP; ADD B; RLC; JNC BACK; HLT. How many times is NOP done? (GATE EE 2001)
:::given $\given{A = 10H}$, $\given{B = 10H}$
:::find number of NOPs
:::idea Do each round by hand, in hex, and watch the top bit before the RLC.
:::step 1st pass: NOP, then ADD B.
$A = 10H + 10H = 20H$
:::step RLC moves D7 (0) into CY.
$A = 40H$, CY = 0, so jump back
:::step 2nd pass: NOP, ADD B, then RLC.
$40H + 10H = 50H \to A0H$, CY = 0, jump back
:::step 3rd pass: NOP, ADD B.
$A0H + 10H = B0H = 1011\,0000$
:::step RLC moves D7 (1) into CY.
$A = 61H$, CY = 1, no jump
:::answer NOP runs $\ans{3}$ times.
Sense check: the loop stops at the first pass where bit D7 is 1 before RLC.
:::more **Make a table, never do it in the head:**

| round | after ADD | after RLC | CY |
|---|---|---|---|
| 1 | 20 | 40 | 0 |
| 2 | 50 | A0 | 0 |
| 3 | B0 | 61 | 1 |

**Wrong turns**
- Looking at the CY of ADD: RLC writes CY anew just before JNC.
- 60H in the last round: with RLC the bit also comes in at the bottom: 61H.
- Counting jumps (2) instead of rounds (3): the body runs once more than one jumps back.

**RLC = times 2** as long as bit 7 is 0: 20 → 40 ✓. So each round: (A + 10H) × 2.

**With B = 00H:** A = 10 → 20 → 40 → 80 → 01 with CY = 1: 4 rounds.

**How many T-states?** Would need: 4 + 4 + 4 + 10 (or 7 the last time): 22 + 22 + 19 = 63.
:::remember **JNC: goes back as long as CY = 0.**
```

```example Worked example 5: a nested delay loop
MVI H, 255; MVI L, 255; LOOP: DCR L; JNZ LOOP; DCR H; JNZ LOOP. How many times does DCR L run? (GATE EE 2006)
:::given $\given{H = 255}$, $\given{L = 255}$
:::find count of DCR L
:::idea The inner counter is loaded only once. After reaching 0, the next step makes it FF, so later rounds are 256 long.
:::step First inner run: L goes from 255 down to 0.
255 times
:::step After that, L starts each run at 0; DCR L makes it FFH (255), so it counts 256 times before 0.
256 per run
:::step H is decremented to 254 at the end of the first run, so 254 more runs follow.
$254 \times 256 = 65024$
:::step Add the first run.
$255 + 65024$
:::answer DCR L runs $\ans{65279}$ times.
Sense check: it is not 255 × 255, because L is not reloaded inside the loop.
:::more **The second lap is one step longer:** L stands at 0 when the next lap begins; the first DCR makes FF: 256 steps to come back to 0.

**Wrong turns**
- 255 × 255 = 65 025: L loaded anew each time.
- 256 × 255 = 65 280: just 1 too many: the first lap has 255.

**Test with small numbers:** H = 2, L = 3: first lap 3, then 256: 259. Formula: $L + (H - 1)\times256$ ✓. With H = L = 255: 65 279.

**How to see it in the program:** to which label does the outer JNZ go? To LOOP (after the MVI): not loaded again. If it went to the line "MVI L", the answer would be 255 × 255.

**Starting with 00H** gives the longest lap: 256, not zero: DCR comes before the test.

**Why is DCR allowed here?** It sets Z. DCX does **not** set flags: a loop with DCX B; JNZ would be wrong: use MOV A, B; ORA C.
:::remember **Not reloaded: 255 once, then 256.**
```

```example Worked example 6: INR L does not carry into H
LXI H, 1FFEH; MOV B, M; INR L; MOV A, M; ADD B; INR L; MOV M, A. Where is the sum stored? (GATE EE 2003)
:::given $\given{HL = 1FFEH}$
:::find address of the result
:::idea INR L turns only the last two digits; FF goes to 00 and H knows nothing of it.
:::step First INR L.
$L = FFH$, HL = 1FFFH
:::step Second INR L: FFH + 1 wraps round to 00H.
$L = 00H$
:::step INR L is an 8-bit increment; H does not change.
$HL = 1F00H$
:::answer The sum is stored at $\ans{1F00H}$, not at 2000H.
Sense check: INX H would have given 2000H, because INX works on the whole 16-bit pair.
:::more **A house with two counters** that do not know of each other: L jumps from FF to 00 and H is not told.

**Wrong turns**
- 2000H.
- 1FFFH: only one INR counted.
- The carry: INR does not even set CY: so nobody notices the overflow (only Z = 1).

**What was added?** The bytes at 1FFEH and 1FFFH; the sum overwrites what stood at 1F00H, 255 places before: in a real program a mean mistake: something quite different is destroyed.

**How is it done right?** INX H: 16 bits in one step, 6 T, no flags.

**INR and INX side by side**

| | bits | flags |
|---|---|---|
| INR r | 8 | all except CY |
| INX rp | 16 | none |

**The same trap with DCR L** at xx00H: gives FF, H unchanged.
:::remember **INR L: 8 bits. INX H: 16 bits.**
```

## Instruction timing and delay loops

```formula
- Time of one T-state: $T = \dfrac{1}{f_{clock}}$ (for a 3 MHz clock, T = 0.333 µs).
- Delay of a loop = (number of T-states in the loop) × (number of times it runs) × T.
- A loop that counts down from N with DCR and JNZ runs **N** times; a count of 00H runs **256** times.
```

```watchout
- PUSH and POP move SP by 2, never by 1.
- XTHL, PCHL, jumps and DAD SP leave SP as it was.
- CALL saves the address of the **next** instruction, not of the CALL itself.
- INR L / DCR L wrap round inside L; they do not touch H. INX H / DCX H change the whole pair.
- A loop counter loaded with 00H gives 256 passes, not 0.
- Some exam options describe CALL as "SP incremented"; the real 8085 **decrements** SP. Pick the option with the right **order**: save PC on the stack, adjust SP, then load the new address.
```
