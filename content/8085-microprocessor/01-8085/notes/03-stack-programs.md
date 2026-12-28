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
