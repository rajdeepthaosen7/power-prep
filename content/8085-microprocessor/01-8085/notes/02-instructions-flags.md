An instruction is a command the processor understands, such as "copy B into A" or "add C to A". The 8085 has 74 instruction types. You do not need to learn them all by heart. You need to know the **groups**, what each common instruction does to the registers, and **which flags it changes**, because exam questions are mostly "what is in A after these lines?" or "which flag is set?".

## How an instruction is written

An instruction has an **opcode** (the operation, such as MOV or ADD) and an **operand** (what it works on). In the assembly form, the destination comes first: MOV A, B means "copy B **into** A".

```definition
- **1-byte instruction:** opcode only, the operands are registers. Example: MOV A, B; ADD C; XRA A.
- **2-byte instruction:** opcode + 8-bit data or port. Example: MVI B, 4FH; ADI 05H; IN 01H.
- **3-byte instruction:** opcode + 16-bit address or data, stored **low byte first**. Example: LXI H, 2050H; LDA 2050H; JMP 2100H.
- **H** after a number means hexadecimal: 2050H = 2050 in base 16.
```

### Addressing modes (how the operand is found)

| Mode | The operand is | Example |
|---|---|---|
| Immediate | in the instruction itself | MVI A, 20H |
| Register | in a register | MOV A, B |
| Direct | in memory, at the 16-bit address written in the instruction | LDA 2050H |
| Register indirect | in memory, at the address held in a register pair | MOV A, M (address in HL); LDAX B |
| Implied (implicit) | understood from the opcode | CMA, RLC, XCHG |

## The flags

![Flag register: S at D7, Z at D6, AC at D4, P at D2, CY at D0](fig:mp1-flags)

After most arithmetic and logic instructions, the 8085 sets or clears five flags. A flag is **set** when it is 1 and **reset** (cleared) when it is 0.

```definition
- **S (sign):** a copy of bit D7 of the result. S = 1 means the result is negative if it is read as a signed (2's complement) number.
- **Z (zero):** Z = 1 when the result is 00H.
- **AC (auxiliary carry):** AC = 1 when there is a carry from bit D3 into bit D4 (used only by DAA for BCD).
- **P (parity):** P = 1 when the result has an **even** number of 1s.
- **CY (carry):** CY = 1 when an addition carries out of bit D7, or when a subtraction needs a borrow.
```

```example Worked example 1: flags after an addition
A = 98H and B = B1H. Find A and the flags after ADD B.
:::given $\given{A = 98H = 1001\,1000}$, $\given{B = B1H = 1011\,0001}$
:::find A and flags
:::idea Add digit by digit in hex, where 16 makes a carry. The flags are only remarks on the result.
:::step Add the low hex digits: 8 + 1.
$9$, no carry into bit 4, so AC = 0
:::step Add the high hex digits: 9 + B (B is 11).
$9 + 11 = 20 = 16 + 4$
:::step Write 4 and carry 1 out of bit D7.
$A = 49H$, CY = 1
:::step 49H in binary.
$0100\,1001$
:::step Count the 1s: three (odd).
P = 0
:::step Bit D7 is 0 and the result is not zero.
S = 0, Z = 0
:::answer $\ans{A = 49H}$, CY = 1, Z = 0, S = 0, P = 0, AC = 0.
Sense check in decimal: 98H = 152 and B1H = 177; 152 + 177 = 329 = 256 + 73, and 73 = 49H.
:::more **The odometer with two hex wheels:** it can show at most FF = 255. 329 runs over: CY tells of the lost 256.

**Wrong turns**
- Carry at 10 instead of 16.
- P as "the result is odd": parity counts the **ones**: 49H has three: odd: P = 0.
- S from the first number (98H has bit 7 = 1): only the result counts.

**Seen as signed numbers:** 98H = −104, B1H = −79: sum −183: outside −128 to +127: result +73 is wrong: overflow. The 8085 has no official overflow flag: one must notice it: two negatives gave a positive.

**Change one thing:** B = 68H: 98 + 68 = 100H: A = 00: Z = 1, CY = 1, P = 1 (zero ones: even), AC = 1 (8 + 8 = 16).

**Order in the flag byte:** S Z − AC − P − CY: here 0000 0001 = 01H (unused bits taken as 0): asked with PUSH PSW.
:::remember **CY: over 8 bits. P = 1: even number of ones. AC: carry from the low digit.**
```

## Data transfer group (no flag changes)

These only copy. **They never change any flag.**

| Instruction | What it does |
|---|---|
| MOV Rd, Rs | Rd ← Rs (copy register to register; M means the memory byte at HL) |
| MVI R, data | R ← 8-bit data |
| LXI Rp, data16 | register pair ← 16-bit data (LXI H, 2050H gives H = 20H, L = 50H) |
| LDA addr / STA addr | A ← (addr) / (addr) ← A |
| **LHLD addr** | L ← (addr), H ← (addr + 1) |
| **SHLD addr** | (addr) ← L, (addr + 1) ← H |
| LDAX B or D / STAX B or D | A ← memory at BC or DE / memory at BC or DE ← A |
| XCHG | swap HL with DE |
| SPHL / PCHL | SP ← HL / PC ← HL (PCHL is a jump to the address in HL) |
| XTHL | swap L with (SP) and H with (SP + 1) |
| IN port / OUT port | A ← input port / output port ← A |

```remember
- **L goes with the lower address, H with the higher address** (low byte first): LHLD 2100H puts the byte at 2100H into L and the byte at 2101H into H. SHLD 2050H stores L at 2050H and H at 2051H.
- STAX and LDAX take only B or D (the pair holds the address); "STAX 2050H" is not a valid instruction.
- SPHL takes no address: it copies HL into SP.
```

## Arithmetic group

| Instruction | What it does | Flags |
|---|---|---|
| ADD R / ADI data | A ← A + R / A + data | all |
| ADC R / ACI data | A ← A + R + CY | all |
| SUB R / SUI data | A ← A − R / A − data | all (CY = 1 means a borrow) |
| SBB R / SBI data | A ← A − R − CY | all |
| INR R / DCR R | R ← R + 1 / R − 1 | all **except CY** |
| INX Rp / DCX Rp | Rp ← Rp + 1 / Rp − 1 (16 bit) | **none** |
| DAD Rp | HL ← HL + Rp (16-bit addition) | **only CY** |
| DAA | turns A into a correct BCD number after an addition | all |

How the 8085 subtracts: it adds the 2's complement of the number and then complements the carry, so that **CY = 1 when a borrow was needed** (when the number taken away is bigger).

```example Worked example 2: XRA A, MVI B, F0H, SUB B
Find A after these three instructions (GATE EE 2009).
:::given XRA A, MVI B, F0H, SUB B
:::find $\find{A}$
:::idea XRA A is the quick way to write zero. From zero one can only subtract by borrowing 100H.
:::step XRA A makes A zero (any number XOR itself is 0).
$A = 00H$
:::step MVI B, F0H loads B.
$B = F0H$
:::step SUB B: A − B in 8 bits; borrow a 1 from bit 8.
$100H - F0H$
:::step Work it out.
$= 10H$
:::answer $\ans{A = 10H}$, and CY = 1 because a borrow was needed.
Sense check: $F0H + 10H = 100H$, which is 00H with a carry, so 00H − F0H = 10H.
:::more **A clock with 256 hours:** 240 steps back from 0 is the same as 16 forward.

**Wrong turns**
- F0H: "0 minus F0 is F0".
- −F0H: a register has no minus sign.
- XRA A taken as "leaves A": it writes 0 and also clears CY (Z = 1).

**How does the 8085 do it inside?** It adds the 2's complement: F0 → 0F + 1 = 10H; 00 + 10 = 10H, no carry from the adder: and for subtraction the carry is turned round: CY = 1 = borrow.

**All flags at the end:** S = 0, Z = 0, P = 0 (one 1), CY = 1.

**Comparison uses the same idea:** CMP B subtracts without keeping the result: CY = 1 → A < B; Z = 1 → equal; both 0 → A > B. This sentence solves most program questions.
:::remember **0 − x = 100H − x, CY = 1.**
```

## Logic group

| Instruction | What it does | Flags |
|---|---|---|
| ANA R / ANI data | A ← A AND R | CY = 0, **AC = 1**, S Z P set by the result |
| ORA R / ORI data | A ← A OR R | CY = 0, AC = 0, S Z P by the result |
| XRA R / XRI data | A ← A XOR R | CY = 0, AC = 0, S Z P by the result |
| CMP R / CPI data | compares A with R; **A is not changed** | A < R: CY = 1; A = R: Z = 1; A > R: CY = 0 and Z = 0 |
| CMA | A ← NOT A (1's complement) | none |
| STC / CMC | CY ← 1 / CY ← NOT CY | only CY |

```remember
- **XRA A**: A becomes 00H, so **Z = 1**, CY = 0, P = 1 (zero 1s is an even number), S = 0. It is the quickest way to clear A and the carry together.
- **ORA A** and **ANA A** leave A as it was but clear CY and set Z, S, P from A.
- **CMP and CPI never change A**; they only set the flags. ANI, ORI, XRI do change A.
```

## Rotate group (only CY changes)

| Instruction | What happens to the 8 bits of A |
|---|---|
| RLC | rotate left: D7 goes into D0 **and** into CY |
| RRC | rotate right: D0 goes into D7 **and** into CY |
| RAL | rotate left **through** carry: D7 goes into CY, old CY goes into D0 (a 9-bit loop) |
| RAR | rotate right **through** carry: D0 goes into CY, old CY goes into D7 |

```example Worked example 3: RAR four times
A = 03H and CY = 0. Find A after RAR is done 4 times (GATE EE 2014).
:::given $\given{A = 0000\,0011}$, $\given{CY = 0}$
:::find $\find{A}$
:::idea Think of a ring with nine places: eight bits and the carry. Each RAR turns it by one place.
:::step 1st RAR: CY (0) goes into D7, D0 (1) goes into CY.
$A = 0000\,0001$, CY = 1
:::step 2nd RAR: CY (1) goes into D7, D0 (1) goes into CY.
$A = 1000\,0000$, CY = 1
:::step 3rd RAR: CY (1) goes into D7, D0 (0) goes into CY.
$A = 1100\,0000$, CY = 0
:::step 4th RAR: CY (0) goes into D7, D0 (0) goes into CY.
$A = 0110\,0000$, CY = 0
:::answer $\ans{A = 60H}$
Sense check: the two 1s walked right through the carry and came round to the top: 0110 0000.
:::more **A round table with nine chairs:** eight bits and CY. After 9 turns all sit where they were. Four turns to the right is the same as five to the left.

**Quick way:** write CY and A in one row: 0 | 0000 0011. Turn right by 4: the last four (0011) go to the front: 0011 | 0 0000 → nine bits: 0 0110 0000 ✓: CY = 0, A = 60H. One step instead of four.

**Wrong turns**
- 30H: turned without CY (that is RRC): the answer to a different question.
- Zeros shifted in from the left: 00H.

**Four commands, two pairs**

| | through CY (9) | only 8 bits |
|---|---|---|
| left | RAL | RLC |
| right | RAR | RRC |

Letters: with "C" at the end the bit goes round and is only **copied** to CY.

**Use:** RAR with CY = 0 halves an unsigned number.
:::remember **RAR goes through CY; RRC does not.**
```

### Dividing a signed number by 2 with rotates

Shifting a binary number one place to the right divides it by 2. For a **signed** (2's complement) number the sign bit must be kept: the new bit D7 must be a copy of the old D7. This is called an **arithmetic shift right**. A plain rotate brings bit D0 into D7, which is wrong, so the carry has to be loaded with the sign bit first.

```example Worked example 4: 11010110 divided by 2
Reg holds the 2's complement number 1101 0110. What should the result of dividing by 2 be?
:::given $\given{1101\,0110}$ (2's complement)
:::find $\find{\text{Reg}/2}$
:::idea A minus number must stay minus when halved. So the sign bit is copied in from the left.
:::step The value: invert and add 1 to read the size.
$0010\,1001 + 1 = 0010\,1010 = 42$, so the number is $-42$
:::step Divide by 2.
$-42 / 2 = -21$
:::step Write +21 in binary.
$0001\,0101$
:::step 2's complement of it gives −21.
$1110\,1010 + 1 = 1110\,1011$
:::answer $\ans{1110\,1011}$: shift right with the sign bit 1 copied into D7.
Sense check: arithmetic shift right of 1101 0110 is 1 + 110 1011 = 1110 1011.
:::more **Halving a debt:** owe 42 → owe 21. If you shift in a 0, the debt turns into a fortune: 0110 1011 = +107.

**Wrong turns**
- 0110 1011: logical shift.
- Reading 1101 0110 as 214 and answering 107: right only for unsigned numbers.

**How to do it on the 8085:** it has no arithmetic shift: MOV A, B; RLC (sign goes into CY); MOV A, B; RAR (CY comes in at the top): four instructions: GATE asked just for this sequence.

**Odd negative numbers:** −5 = 1111 1011 → 1111 1101 = −3, not −2: it rounds **down**.

**Doubling** is easier: shift left, add 0: valid as long as the sign bit does not change.

**In Java** the same pair: `>>` repeats the sign, `>>>` brings zeros: the idea is the same.
:::remember **Arithmetic shift: repeat the sign bit.**
```

## Branch group (no flag changes)

| Instruction | Jumps when |
|---|---|
| JMP addr | always |
| JZ / JNZ | Z = 1 / Z = 0 |
| JC / JNC | CY = 1 / CY = 0 |
| JP / JM | S = 0 (plus) / S = 1 (minus) |
| JPE / JPO | P = 1 (even parity) / P = 0 (odd) |

CALL, RET and RST are also branch instructions; they use the stack and are in the next topic.

## Overflow (in microcontrollers)

The 8085 has no overflow flag, but most microcontrollers have one, called **O** or **V**. Overflow means a **signed** result is too big for 8 bits: the range of an 8-bit signed number is −128 to +127.

```formula
- Overflow = 1 when two numbers of the **same sign** are added and the result has the **opposite sign**.
- Two positive numbers (D7 = 0) whose sum is 128 or more give a result with D7 = 1: overflow.
- Adding a positive and a negative number can never overflow.
```

```watchout
- INR and DCR do **not** change CY; INX and DCX change **no** flag. A loop that counts with DCX cannot use JZ unless a flag is set some other way.
- DAD changes only CY.
- In LHLD / SHLD the **lower** address goes with **L**.
- CMP leaves A as it was; only the flags change.
- After a subtraction, CY = 1 means a **borrow**, not a carry.
- Parity flag P = 1 for an **even** number of 1s.
```
