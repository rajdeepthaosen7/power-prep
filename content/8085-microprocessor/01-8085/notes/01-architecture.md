A microprocessor is the "brain" chip of a small computer. It does only three things, again and again: it **fetches** an instruction from memory, **decodes** it (works out what it means) and **executes** it. The Intel 8085 is the classic teaching chip. APSC and old GATE papers ask about its registers, its flags, its instructions and how it talks to memory and devices. This topic builds the picture of the chip first; the next topics use it.

## What a microprocessor is

```definition
- **Microprocessor:** a single chip that holds the ALU (arithmetic logic unit), the registers and the control unit of a computer. Memory and input/output (I/O) chips are **outside** it.
- **Microcontroller:** a single chip that holds a processor **plus** memory (RAM and ROM), timers and I/O ports. It is a small computer on one chip, used inside washing machines, meters and relays.
- **Word length:** the number of bits the processor handles at one time. The 8085 is an **8-bit** processor: its data bus, its ALU and its accumulator are 8 bits wide.
- **Program:** a list of instructions stored in memory, one after the other.
```

The 8085 in numbers:

| Item | Value |
|---|---|
| Data bus | 8 bits (D7–D0) |
| Address bus | 16 bits (A15–A0), so it can address $2^{16} = 65\,536$ bytes = **64 KB** |
| Supply | single **+5 V** |
| Package | **40 pins** |
| Clock | a crystal of up to 6 MHz is connected; the chip divides it by 2, so it runs at up to **3 MHz** (one T-state = 1/3 µs ≈ 0.33 µs) |
| I/O ports | 8-bit port address, so 256 input and 256 output ports |

## Inside the chip: the registers

![Block diagram of the 8085: accumulator, flags, ALU, register array, instruction decoder, timing and control](fig:mp1-block)

A **register** is a tiny, very fast store inside the processor. The 8085 has these:

```definition
- **Accumulator (A):** the main 8-bit register. Almost every arithmetic and logic result goes **into A**. When an instruction says ADD B, it means $A \leftarrow A + B$.
- **General purpose registers B, C, D, E, H, L:** six 8-bit registers. They can be used in pairs as 16-bit registers: **BC**, **DE** and **HL**. The first letter is the high byte: in the pair HL, H holds the high byte and L the low byte.
- **HL as a memory pointer:** the pair HL is special. The letter **M** in an instruction means "the memory byte whose address is in HL". MOV A, M copies that memory byte into A.
- **Flag register:** five one-bit flags that tell what happened in the last arithmetic or logic operation (zero, carry and so on). The next topic covers them fully.
- **Program counter (PC):** a 16-bit register that holds the **address of the next instruction** to be fetched. After each byte is fetched, PC goes up by 1 by itself.
- **Stack pointer (SP):** a 16-bit register that holds the address of the **top of the stack** (an area of RAM used to save return addresses and register contents).
- **Instruction register and decoder:** hold the opcode just fetched and turn it into control signals. The programmer cannot use them.
- **Temporary register:** holds the second operand for the ALU. The programmer cannot use it.
```

```remember
- The programmer can use A, B, C, D, E, H, L, SP and PC (and the flags). The instruction register and the temporary register are hidden.
- **PC points to the next instruction**, not the one being executed, and it does not count instructions.
- 8-bit registers: A, B, C, D, E, H, L, flags. 16-bit registers: SP, PC (and the pairs BC, DE, HL).
- **PSW** (program status word) = accumulator + flag register, 16 bits. PUSH PSW saves both.
```

```example Worked example 1: where is the next instruction?
The 8085 is executing a 3-byte instruction stored at 2000H, 2001H and 2002H. What does PC hold once the whole instruction has been fetched?
:::given $\given{\text{instruction at } 2000H\text{–}2002H}$
:::find $\find{PC}$
:::idea The program counter is a finger on the next line to read. It moves on by one with every byte read.
:::step First byte fetched from 2000H, PC moves on by 1.
$PC = 2001H$
:::step Second byte fetched, PC moves on by 1.
$PC = 2002H$
:::step Third byte fetched, PC moves on by 1.
$PC = 2003H$
:::answer $\ans{PC = 2003H}$, the address of the **next** instruction.
Sense check: a 3-byte instruction moves PC by 3, from 2000H to 2003H.
:::more **A finger in a recipe book:** as soon as you have read a line, the finger is on the next one, before you have even started to cook.

**Wrong turns**
- 2000H: where it began.
- 2002H: the last byte read.
- After the first byte only: 2001H: read whether "opcode fetch" or "whole instruction" is meant.

**Why does this matter?** A CALL is 3 bytes: when it is carried out, PC already shows the instruction after it: exactly this address goes on the stack as the way back. A CALL at 2050H saves 2053H: asked very often.

**With a jump** (JMP 3000H at 2000H): after reading, PC = 2003H for a moment, then 3000H is put in.

**Lengths to know:** register work 1 byte (MOV, ADD, INR); with 8-bit data 2 bytes (MVI, ADI); with a 16-bit address or data 3 bytes (LXI, LDA, STA, JMP, CALL).
:::remember **PC always shows the next byte.**
```

## The three buses

A **bus** is a group of wires that carry one kind of signal between the processor, memory and I/O.

```definition
- **Address bus (16 lines, A15–A0):** one way only, **out of** the processor. It says which memory byte or which I/O port is wanted.
- **Data bus (8 lines, D7–D0):** both ways. It carries the byte being read in or written out.
- **Control bus:** signals that say what kind of transfer is happening: $\overline{RD}$ (read, active low), $\overline{WR}$ (write, active low), $IO/\overline{M}$ (1 for an I/O port, 0 for memory), ALE, $S_1$, $S_0$.
```

### Why the low address lines share pins with the data lines

The 8085 has only 40 pins, so the lower 8 address lines and the 8 data lines share the same pins, called **AD7–AD0** (multiplexed). At the start of each machine cycle these pins carry the low address byte A7–A0. A little later they carry data. The pin **ALE** (address latch enable) goes high only during the first part of the cycle; it tells an outside **latch** chip (such as 74LS373) to catch and hold the address byte. This separating is called **demultiplexing** the bus.

![AD7-AD0 go to a latch that is enabled by ALE; the latch gives A7-A0, the same pins later carry D7-D0](fig:mp1-demux)

```remember
- A15–A8: address only. AD7–AD0: address first, then data (time-shared).
- ALE = 1 in the first T-state of a machine cycle: the latch takes A7–A0.
- $IO/\overline{M} = 0$ → memory operation; $IO/\overline{M} = 1$ → I/O operation.
```

## Timing words: T-state, machine cycle, instruction cycle

```definition
- **T-state:** one clock period of the processor. At 3 MHz, one T-state $= \dfrac{1}{3 \times 10^6}$ s $\approx 0.33$ µs.
- **Machine cycle:** one complete use of the bus: one memory read, one memory write, one I/O read, one I/O write, or the opcode fetch. A machine cycle takes 3 to 6 T-states.
- **Instruction cycle:** all the machine cycles needed to fetch and execute one instruction (1 to 5 machine cycles).
- The first machine cycle of every instruction is the **opcode fetch**: 4 T-states (6 for a few instructions such as INX, DCX, PCHL, SPHL, CALL).
```

```example Worked example 2: time of one instruction
MVI A, 32H takes 7 T-states. How long does it take on an 8085 running at 3 MHz?
:::given $\given{7\ \text{T-states}}$, clock $\given{3\ \text{MHz}}$
:::find time $\find{t}$
:::idea One tick of the clock is one T-state. Count the ticks.
:::step One T-state is one clock period.
$T = \dfrac{1}{3 \times 10^6}\ \text{s}$
:::step Work it out.
$T = 0.333\ \mu\text{s}$
:::step Multiply by the number of T-states.
$t = 7 \times 0.333\ \mu\text{s}$
:::step Work it out.
$t = 2.33\ \mu\text{s}$
:::answer $\ans{t \approx 2.33\ \mu\text{s}}$
Sense check: a few T-states of a third of a microsecond each give a couple of microseconds.
:::more **Where do the 7 come from?** Two walks to the memory: opcode fetch 4 T, reading the byte 32H 3 T. Count the bytes to be moved: each further byte 3 T.

**Wrong turns**
- Crystal and clock: a crystal of 6 MHz gives a clock of 3 MHz (the 8085 halves it). If "6 MHz crystal" is given: T is still 0.333 µs.
- $\dfrac37$ or 7 × 3 = 21.

**Useful T-states**

| instruction | T |
|---|---|
| MOV A, B; ADD B | 4 |
| MVI, ADI, MOV A, M | 7 |
| LXI, JMP, INR M | 10 |
| LDA, STA | 13 |
| CALL | 18 |
| JNZ | 10 jumps, 7 not |

**From time to delay loops:** 1 ms at 3 MHz = 3000 T. A loop DCR C, JNZ takes 14 T: about 214 rounds: that is how one answers "which count gives 1 ms?"
:::remember **time = T-states/f.**
```

## HLT, HOLD and the other control pins

```definition
- **HLT (halt) instruction:** the processor stops executing. It enters a **halt state** and puts its address and data buses in the high-impedance (tri-state) condition. It leaves this state only on a reset or a valid interrupt. (A HOLD request is still served: the buses are handed over and, when HOLD ends, the processor goes back to the halt state.)
- **RESET IN:** clears PC to 0000H, so after a reset the 8085 starts at address 0000H.
- **READY:** a slow memory pulls READY low to make the processor wait (wait states).
- **HOLD / HLDA:** a DMA controller (another bus master) asks for the buses with HOLD; the 8085 finishes the current **machine cycle**, floats its buses and answers with HLDA (hold acknowledge).
- **SID / SOD:** serial input and serial output pins (bit-by-bit data), used with RIM and SIM.
```

## Memory hierarchy

A computer uses several kinds of memory. The ones close to the processor are fast but small and costly; the far ones are slow but large and cheap.

| Store | Speed of access | Size |
|---|---|---|
| Processor registers | fastest | a few bytes |
| Cache memory | very fast | KB to MB |
| Main memory (dynamic RAM) | fast | GB |
| Disk, CD-ROM | slow | hundreds of GB |
| Magnetic tape | slowest (it must be wound to the place) | very large |

```remember
- Increasing order of speed: **magnetic tape < CD-ROM < dynamic RAM < cache < registers**.
- Static RAM (flip-flops) is faster than dynamic RAM (capacitors that need refreshing); cache is made of static RAM.
- ROM keeps its data without power (non-volatile); RAM loses it (volatile).
```

```watchout
- PC holds the **address** of the next instruction, not a count of instructions.
- The 8085 address bus is 16 bits (64 KB), but the data bus is only 8 bits.
- On HLT the processor does not "return to monitor" and does not reload anything: it simply stops with its buses floating.
- HOLD is checked in every machine cycle; interrupts are checked only at the end of an instruction (see the interrupts topic).
```
