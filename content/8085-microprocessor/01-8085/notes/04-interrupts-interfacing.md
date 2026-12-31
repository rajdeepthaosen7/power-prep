A processor has to talk to the world outside it: keyboards, displays, sensors and memory chips. This topic covers two things. **Interrupts** let a device ask for the processor's attention without waiting. **Interfacing** is how a memory chip or a port is given its own address, so that it answers only when the processor calls it.

## Interrupts

```definition
- **Interrupt:** a signal from a device that makes the processor stop the main program after the current instruction, run a special routine (the **interrupt service routine**, ISR) and then come back.
- **Vectored interrupt:** the processor goes to a **fixed address** (the vector) by itself.
- **Non-vectored interrupt:** the device must tell the processor where to go, by putting an instruction (usually RST n) on the data bus.
- **Maskable interrupt:** can be switched off (masked) by the program. **Non-maskable:** can never be switched off.
```

The 8085 has five hardware interrupt pins:

| Pin | Priority | Vector address | Maskable? | Triggered by |
|---|---|---|---|---|
| TRAP | 1 (highest) | 0024H | **No** | rising edge **and** high level |
| RST 7.5 | 2 | 003CH | Yes | rising edge |
| RST 6.5 | 3 | 0034H | Yes | high level |
| RST 5.5 | 4 | 002CH | Yes | high level |
| INTR | 5 (lowest) | none: **non-vectored** | Yes | high level |

```formula
- Vector of a hardware RST: **8 × (the number)**, worked in hex. RST 7.5 → 7.5 × 8 = 60 = 3CH → **003CH**; RST 6.5 → 52 = 34H; RST 5.5 → 44 = 2CH; TRAP (4.5) → 36 = 24H.
- Vector of a software RST n: 8 × n. RST 3 → 0018H, RST 7 → 0038H.
```

```remember
- **TRAP** is the only non-maskable interrupt; it is used for power failure.
- **INTR** is the only non-vectored hardware interrupt. When it is accepted, the 8085 sends INTA-bar and the device puts an opcode (RST 0 to RST 7, or a CALL) on the data bus.
- The software instructions RST 0 to RST 7 are all vectored.
- **EI** enables and **DI** disables all the maskable interrupts. After a reset, the interrupts are disabled.
- **SIM** (set interrupt mask) masks or unmasks RST 7.5, 6.5 and 5.5 one by one and also sends a bit out on SOD. **RIM** (read interrupt mask) reads the masks, the pending interrupts and the SID bit into A.
```

```example Worked example 1: giving priorities to three devices
Device A must have the highest priority and C the lowest. Each is joined to a maskable vectored interrupt pin. Which pins?
:::given A highest, B middle, C lowest
:::find a pin for each device
:::idea The larger the number of the RST, the louder its voice.
:::step Maskable, vectored pins in order of priority.
RST 7.5 > RST 6.5 > RST 5.5
:::step The highest device takes the highest pin.
A → RST 7.5
:::step The rest follow in order.
B → RST 6.5, C → RST 5.5
:::answer $\ans{A: RST 7.5,\ B: RST 6.5,\ C: RST 5.5}$
Sense check: TRAP is left out because it cannot be masked.
:::more **The emergency room:** all wait, but the ambulance goes first, whoever came earlier.

**Wrong turns**
- TRAP for A: highest, but not maskable: the question excludes it.
- "Priority by address": it happens to fit (3CH > 34H > 2CH), but TRAP has 24H and is still first.

**The table to learn**

| pin | jumps to | reacts to |
|---|---|---|
| TRAP | 0024H | edge and level |
| RST 7.5 | 003CH | edge |
| RST 6.5 | 0034H | level |
| RST 5.5 | 002CH | level |
| INTR | given by the device | level |

**Address = number × 8:** 7.5 × 8 = 60 = 3CH ✓; TRAP is "4.5": 36 = 24H ✓.

**What does the program need?** SIM to unmask, EI to allow. After each interrupt all are blocked until EI comes again: otherwise the second one is never heard.
:::remember **TRAP > 7.5 > 6.5 > 5.5 > INTR.** TRAP cannot be switched off.
```

### When the processor looks at its request pins

```definition
- **Interrupt request (INTR and the others):** checked **once per instruction**, at the end of the last machine cycle of each instruction. An instruction is never broken in the middle by an interrupt.
- **HOLD (bus request from a DMA controller):** checked **once per machine cycle**. The processor finishes the current machine cycle, tri-states its buses and answers with **HLDA** (hold acknowledge).
- **READY:** checked in every machine cycle; while it is low, the processor waits (adds wait states) for a slow memory or device.
```

## Memory-mapped and I/O-mapped devices

A port (an input or output device) can be given an address in one of two ways.

| | I/O-mapped I/O | Memory-mapped I/O |
|---|---|---|
| Address size | 8 bits (00H–FFH) | 16 bits, like memory |
| Instructions | **IN port, OUT port** only, with A | any memory instruction: MOV, LDA, STA, LXI H + MOV A, M |
| IO/M-bar signal | **1** | **0** |
| Number of ports | 256 in, 256 out | shares the 64 KB with the memory |

```remember
- IO/M-bar = 1 means an I/O operation (IN, OUT); IO/M-bar = 0 means a memory operation.
- A memory-mapped device is read with memory instructions, for example **LXI H, 2500H** then **MOV A, M** to bring the byte at 2500H into A.
- LHLD 2500H is different: it loads L and H from the memory at 2500H and 2501H. It does not point HL at 2500H.
```

## Address decoding

A memory chip or port must answer only to its own addresses. A small logic circuit, the **decoder**, watches the high address lines and pulls the chip select (CS-bar, active low) down only when they have the right pattern. The lower address lines go straight to the chip to choose a byte inside it.

![Four address lines into a NAND gate; A15 goes through an inverting bubble](fig:mp1-nand-decode)

```formula
A NAND gate gives 0 only when **all** its inputs are 1. An input with a bubble is 1 when the address line is **0**.
So CS-bar = 0 only when every plain input line is 1 and every bubbled line is 0.
```

```example Worked example 2: address range from a NAND decoder
In the figure, A15 goes in through a bubble and A14, A13, A12 go in directly. A11–A0 go to the chip. Find the address range.
:::given A15 bubbled; A14, A13, A12 direct
:::find address range of the chip
:::idea The NAND says 0 only if all inputs are 1. The bubble turns A15, so it must be 0.
:::step CS-bar = 0 needs every NAND input at 1.
A15 = 0, A14 = 1, A13 = 1, A12 = 1
:::step Write the top hex digit from A15 A14 A13 A12.
$0111 = 7$
:::step A11 to A0 can be anything: all 0s to all 1s.
$000H$ to $FFFH$
:::answer $\ans{7000H \text{ to } 7FFFH}$ (4 KB).
Sense check: 12 free lines give $2^{12} = 4096$ addresses = 4 KB.
:::more **A house number:** the first digit is the street (fixed by the gates), the last three the house (free).

**Wrong turns**
- F000H: the bubble overlooked: all four 1.
- 7000H to 7FFH: one F lost.
- NAND taken as AND: CS with a bar is active at 0: so NAND fits.

**How large is the memory?** From the number of free lines: 10 → 1 KB, 11 → 2, 12 → 4, 13 → 8 KB. Backwards: 7FFF − 7000 + 1 = 1000H = 4096 ✓.

**If A12 were not connected:** it could be 0 or 1: the chip would answer at 6000H and at 7000H: "foldback": two addresses for each cell: a frequent question.

**Next 4 KB chip:** 8000H to 8FFFH: only A15 = 1, the other three through bubbles.
:::remember **Fixed lines give the first digit, free lines 0…0 to F…F.**
```

### Decoding with a 3-to-8 decoder (74LS138)

A 3-line to 8-line decoder has three select inputs (I2 I1 I0), eight active-low outputs (O0-bar to O7-bar) and three enable inputs: **E1 active high**, **E2-bar and E3-bar active low**. Only when all three enables are true does exactly one output go low: the one whose number is the binary value on I2 I1 I0.

```example Worked example 3: address of a port on decoder output 5
I2 = A15, I1 = A14, I0 = A13. E1 = A12, E2-bar = A11, E3-bar = IO/M-bar. The port is driven by output 5. Its other address lines are not used. Find its address.
:::given I2 I1 I0 = A15 A14 A13, output 5
:::find address of the port
:::idea The decoder's output number is the code on its three select lines. Add what the enables ask for.
:::step Output 5 is selected when I2 I1 I0 = 101.
A15 = 1, A14 = 0, A13 = 1
:::step Enables: E1 needs a 1, E2-bar needs a 0.
A12 = 1, A11 = 0
:::step E3-bar = IO/M-bar must be 0.
a memory-mapped port
:::step Top 5 bits 1 0 1 1 0, the rest taken as 0.
$1011\,0000\,0000\,0000$
:::answer $\ans{B000H}$
Sense check: IO/M-bar = 0 means it is used with memory instructions, so it has a 16-bit address.
:::more **Two locks:** the enables open the door, the select lines choose the room.

**Wrong turns**
- 5000H: the output number written as the first digit: but the code sits in A15 to A13, not in A14 to A12.
- A12 = 0: then the decoder sleeps: all outputs at 1.
- Order of the select lines: I2 is the highest: 101 is the same backwards: for output 6 (110) or 3 (011) it matters.

**All outputs of this decoder**

| output | address |
|---|---|
| 0 | 1000H |
| 1 | 3000H |
| 5 | B000H |
| 7 | F000H |

Step 2000H ✓, since A13 is the lowest select line.

**Each output has room for** A10 to A0: 2 KB: B000H to B7FFH: the port answers at all of them.

**With E3-bar on the inverted signal** it would be an I/O port: 8-bit address, IN and OUT.
:::remember **Output 5 = 101. Write the bits in fours.**
```

```watchout
- TRAP is non-maskable; INTR is non-vectored. Do not mix them up.
- RST 7.5's vector is 003CH, not 0075H: multiply 7.5 by 8 and write it in hex.
- Interrupts are checked once per **instruction**, HOLD once per **machine cycle**.
- In a NAND decoder, a plain line must be **1** and a bubbled line must be **0**.
- When IO/M-bar must be 0 for the decoder to work, the device is memory-mapped: give a 16-bit address, not an 8-bit port number.
```
