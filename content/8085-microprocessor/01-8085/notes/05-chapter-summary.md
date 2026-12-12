## The whole chapter on one page

### Numbers and rules

```formula
- 8085: 8-bit data bus, 16-bit address bus ($2^{16}$ = 64 KB), +5 V, 40 pins, up to 3 MHz (crystal ÷ 2).
- One T-state = $1/f$; instruction time = (number of T-states) × $1/f$.
- PUSH: SP − 2; POP: SP + 2; CALL: SP − 2; RET: SP + 2.
- CALL saves (address of CALL + 3) and loads PC with the new address.
- Hardware interrupt vectors = 8 × number in hex: TRAP 0024H, RST 7.5 003CH, RST 6.5 0034H, RST 5.5 002CH. Software RST n → 8 × n.
- Priority: TRAP > RST 7.5 > RST 6.5 > RST 5.5 > INTR.
- Nested delay loop with inner count N and outer count M (inner register not reloaded): $N + (M - 1) \times 256$ passes of the inner instruction.
```

### One-line facts that are asked again and again

```remember
- PC holds the address of the **next** instruction to be executed.
- HLT: the processor stops and tri-states its buses; only a reset or an interrupt brings it out.
- Register pairs: BC, DE, HL; the first letter is the high byte. M = memory at HL.
- LHLD addr: L ← (addr), H ← (addr + 1). SHLD addr: (addr) ← L, (addr + 1) ← H.
- XRA A: A = 00H, Z = 1, CY = 0. ANA/ANI set AC = 1 and clear CY.
- CMP and CPI change only the flags; ANI, ORI, XRI change A.
- INR/DCR change all flags but CY; INX/DCX change none; DAD changes only CY.
- RLC/RRC/RAL/RAR change only CY.
- XTHL, SPHL, PCHL: swap HL with the stack top, copy HL into SP, copy HL into PC.
- XCHG swaps HL and DE: XCHG then INR M increments the byte whose address was in DE.
- TRAP: non-maskable. INTR: non-vectored. RST 7.5: edge triggered.
- Interrupts are sampled once per instruction; HOLD once per machine cycle.
- IN/OUT use 8-bit port addresses and IO/M-bar = 1; memory-mapped I/O uses memory instructions and IO/M-bar = 0.
- Speed of memory, slowest to fastest: magnetic tape, CD-ROM, DRAM, cache, registers.
```

### Traps

```watchout
- INR L does not carry into H: 1FFFH with INR L becomes 1F00H.
- A loop count of 00H runs 256 times.
- An arithmetic shift right keeps the sign bit; a plain rotate does not.
- In a NAND decoder, plain lines must be 1 and bubbled lines must be 0.
- After SUB or CMP, CY = 1 means a borrow (the number taken away was bigger).
```
