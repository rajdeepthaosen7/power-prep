## A decision made with switches

"The lift moves if the door is closed **and** a button is pressed." "The bell rings if the front **or** the back door is pushed." We use *and*, *or* and *not* all day long. In 1847 George Boole showed that you can calculate with them, like with numbers. Ninety years later Claude Shannon, still a student, saw that a circuit of switches does exactly this calculation. The whole digital world grew from that remark.

- Two switches **in series**: the lamp is on only if the first **and** the second are closed.
- Two switches **in parallel**: the lamp is on if the first **or** the second is closed.
- A switch that **short-circuits** the lamp when closed: the lamp is on if the switch is **not** closed.

![AND as switches in series, OR as switches in parallel, NOT as a switch across the lamp](fig:ad1-switches)

A **logic gate** is a small circuit that does one such decision, with voltages in place of fingers: a high voltage (say 5 V) means 1, a low voltage (0 V) means 0. The switches inside are transistors (Chapter 4 opens the box).

## The basic gates

A gate is fully described by its **truth table**: all input combinations, and the output for each. With $n$ inputs there are $2^n$ rows, because each input doubles the number of cases.

![Symbols of the seven gates](fig:ad1-symbols)

- **AND** is strict. One 0 at any input makes the output 0.
- **OR** is generous. One 1 at any input makes the output 1.
- **NOT** turns it round. A small circle (bubble) on a symbol always means "turned round".
- **NAND** is AND turned round: one 0 is enough to make it 1.
- **NOR** is OR turned round: one 1 is enough to make it 0.
- **XOR** says "they are **different**".
- **XNOR** says "they are the **same**".

```definition
| Gate | Expression | Output is 1 when | 00 | 01 | 10 | 11 |
|---|---|---|---|---|---|---|
| AND | $Y = AB$ | **all** inputs are 1 | 0 | 0 | 0 | 1 |
| OR | $Y = A + B$ | **any** input is 1 | 0 | 1 | 1 | 1 |
| NAND | $Y = \overline{AB}$ | **any** input is 0 | 1 | 1 | 1 | 0 |
| NOR | $Y = \overline{A + B}$ | **all** inputs are 0 | 1 | 0 | 0 | 0 |
| XOR | $Y = A\bar B + \bar AB$ | inputs are **different** | 0 | 1 | 1 | 0 |
| XNOR | $Y = AB + \bar A\bar B$ | inputs are **equal** | 1 | 0 | 0 | 1 |
```

**One input as a gatekeeper.** Look at the AND gate with $B$ fixed. If $B = 0$, the output is 0 whatever $A$ does: the gate is shut. If $B = 1$, the output is just $A$: the gate is open. That is where the word "gate" comes from. For the XOR gate, $B = 0$ lets $A$ pass, and $B = 1$ passes it **turned round**. So XOR is an inverter that you can switch on and off. You will meet it again in the adder that can also subtract.

```example Worked example 1: the staircase lamp (GATE 2013)
A lamp on a staircase has one switch below and one above. Each switch, whatever the other one does, must be able to change the lamp. Which gate is this?
:::given two switches $\given{A, B}$, lamp $\given{Y}$
:::find the gate
:::idea Changing ONE input must always change the output. Test the gates with this rule.
:::step Begin with 00 and say the lamp is off.
$Y(00) = 0$
:::step Change one switch.
$Y(01) = 1$ and $Y(10) = 1$
:::step Change the other one too.
$Y(11) = 0$
:::step Compare with the table.
0, 1, 1, 0
:::answer $\ans{\text{XOR}}$. If the lamp is on for 00, you get XNOR. AND and OR fail: in AND, with $B = 0$, moving $A$ does nothing.
:::more **The real wiring at home:** two-way switches with two wires between them: the lamp burns when both levers point the same way or, depending on the wiring, opposite ways: XNOR or XOR: both are right for the user.

**Wrong turns**
- OR: with A = 1, B does nothing.
- AND: with A = 0, B does nothing.

**The general sentence:** XOR changes its output with **every** change of one input. With three switches: $A\oplus B\oplus C$: lamp on for an odd number of ones: a corridor with three doors: two two-way switches and one intermediate switch.

**Other faces of XOR**

| sentence | function |
|---|---|
| different or not? | XOR |
| odd number of ones | XOR (parity) |
| sum bit of a half adder | XOR |
| turn round on command | XOR with 1 |

**Equal?** XNOR: the heart of a comparator.
:::remember **"Either switch changes it" = XOR.**
```

```remember
- Output 1 when **all inputs are 0**: NAND, NOR, XNOR (and NOT).
- $n$ inputs: $2^n$ rows.
- 0 shuts an AND gate, 1 shuts an OR gate.
- XOR with 1 inverts; XOR with 0 lets pass.
```

## Universal gates

A factory would like to make **one** kind of gate and build everything from it. Which gate can do that? It must be able to make AND, OR and NOT.

AND alone cannot: from inputs that are all 1 it can only ever make 1, never 0. So it can never make a NOT. OR has the same fault. But **NAND** has the "turning round" built in. Let us see how it makes all three.

![NOT, AND and OR made from NAND gates only](fig:ad1-nand)

1. **NOT.** Tie the two inputs together: $\overline{A\cdot A} = \bar A$, since $A\cdot A = A$. One gate.
2. **AND.** A NAND followed by this inverter: turned round twice. Two gates.
3. **OR.** "$A$ or $B$" is the same as "not (both off)". Turn each input round, then NAND: $\overline{\bar A\cdot\bar B} = A + B$. Three gates.

With NOR it works the same way, with AND and OR exchanged: NOT takes one gate, OR two, AND three. So NAND and NOR are called **universal gates**. They are the only two of the seven.

### NAND-NAND is AND-OR

Take two NAND gates that feed a third one:

$$Y = \overline{\overline{AB}\cdot\overline{CD}}$$

Read it slowly. The last NAND gives 1 if **any** of its inputs is 0. The first one is 0 when $A$ and $B$ are both 1. So $Y = 1$ if ($A$ and $B$) or ($C$ and $D$):

$$Y = AB + CD$$

The two inversions in the middle have cancelled. So every "sum of products" can be built with NAND gates alone, by replacing each gate in the AND-OR circuit with a NAND. In the same way NOR-NOR equals OR-AND.

![An AND-OR circuit, two bubbles added on each middle wire, and the same circuit with NAND gates only](fig:ad1-nand-nand)

**The bubble trick.** Two bubbles on one wire cancel each other. And a bubble may be pushed through a gate if you change the gate: an OR with bubbles at its inputs **is** a NAND, an AND with bubbles at its inputs **is** a NOR. Use this to read any circuit without algebra.

```formula
- NAND: NOT = 1 gate, AND = 2, OR = 3, XOR = 4.
- NOR: NOT = 1 gate, OR = 2, AND = 3, XNOR = 4.
- NAND-NAND = AND-OR: $\overline{\overline{AB}\cdot\overline{CD}} = AB + CD$.
- NOR-NOR = OR-AND: $\overline{\overline{A + B} + \overline{C + D}} = (A + B)(C + D)$.
```

```example Worked example 2: reading a NAND circuit (GATE 2017)
The first NAND gets $P$ and $\bar Q$, the second gets $Q$ and $R$. A 3-input NAND gets both outputs and also $Q$. Find $Z$.
:::given $\given{n_1 = \overline{P\bar Q}},\ \given{n_2 = \overline{QR}},\ \given{Z = \overline{n_1\cdot Q\cdot n_2}}$
:::find $Z$
:::idea Start from the last gate. A NAND gives 1 as soon as ANY of its inputs is 0. So write down when each input is 0, and join them with OR.
:::step $n_1$ is 0 when.
$P\bar Q$
:::step $Q$ is 0 when.
$\bar Q$
:::step $n_2$ is 0 when.
$QR$
:::step Join them.
$Z = P\bar Q + \bar Q + QR$
:::step $P\bar Q$ is already part of $\bar Q$.
$Z = \bar Q + QR$
:::step If $Q = 0$ it is 1; if $Q = 1$ it is $R$.
$Z = \bar Q + R$
:::answer $\ans{Z = \bar Q + R}$
:::more **From behind:** a NAND is lazy: as soon as one input is 0 it says 1 and looks no further.

**The normal way as a check:** $Z = \overline{(\bar P + Q)\,Q\,(\bar Q + \bar R)}$. Inside: $(\bar P + Q)Q = Q$ (absorption); $Q(\bar Q + \bar R) = Q\bar R$. Bar: $\bar Q + R$ ✓.

**Wrong turns**
- $\overline{P\bar Q} = \bar P\bar Q$: the sign between must change too.
- Stopping at $\bar Q + QR$: right, but not simplest: options show $\bar Q + R$.

**Test with one row:** P = 0, Q = 1, R = 1: n₁ = 1, n₂ = 0: Z = 1; formula: 0 + 1 = 1 ✓. Q = 1, R = 0: n₁ = 1, n₂ = 1: Z = 0 ✓.

**P has vanished:** in a big plant this saves a whole gate and a wire.

**Rule for two levels:** NAND-NAND = AND-OR: read the first level as AND, the last as OR.
:::remember **NAND at the end: "when is each input 0?", joined with OR.**
```

## XOR: parity and special properties

XOR adds two bits and forgets the carry: $0 + 0 = 0$, $0 + 1 = 1$, $1 + 1 = 10$, keep the 0. Everything special about XOR comes from this.

**Many inputs.** In a chain $A \oplus B \oplus C \oplus D$, each 1 changes the result once. Start at 0. After one 1 it is 1, after two it is 0, after three it is 1. So the output says whether the **number of ones is odd**. The order of the inputs does not matter.

**As a parity maker.** Send the bits $A, B, C, D$ together with $Y = A\oplus B\oplus C\oplus D$. If the number of ones was odd, $Y$ is 1 and makes it even. If it was even, $Y$ is 0 and leaves it even. So the total is **always even** (GATE 2007).

```formula
- $A\oplus0 = A$, $A\oplus1 = \bar A$, $A\oplus A = 0$, $A\oplus\bar A = 1$.
- $A\oplus B = C$ means also $A\oplus C = B$ and $B\oplus C = A$ (XOR both sides with $A$).
- $\overline{A\oplus B} = \bar A\oplus B = A\oplus\bar B$: one bar can be moved anywhere. Two bars cancel: $\bar A\oplus\bar B = A\oplus B$.
- $A\oplus B\oplus C\oplus\dots = 1$ when an **odd** number of inputs are 1.
- $A + B = A\oplus B$ when $AB = 0$ (never both 1).
```

```example Worked example 3: XOR of a signal with its own inverse (GATE 2011)
$X$ goes to one input of an XOR gate directly, and to the other through a NOT gate. Find the output.
:::given inputs $\given{X}$ and $\given{\bar X}$
:::find $Y$
:::idea XOR says 1 when its inputs differ. A signal always differs from its opposite.
:::step $X = 0$: inputs 0 and 1.
$Y = 1$
:::step $X = 1$: inputs 1 and 0.
$Y = 1$
:::answer $\ans{Y = 1 \text{ always}}$
:::more **The contrary friend:** whatever X says, he says the opposite: so "do you differ?" is always yes.

**Wrong turns**
- X or $\bar X$: "it must depend on X".
- 0: that is XNOR.

**The small table that solves such questions**

| | result |
|---|---|
| X ⊕ 0 | X |
| X ⊕ 1 | $\bar X$ |
| X ⊕ X | 0 |
| X ⊕ $\bar X$ | 1 |

**Chains:** X ⊕ X ⊕ X = X: an odd number of the same leaves X, an even number 0. GATE: "a chain of n XOR gates": just count.

**In real life not quite always 1:** the NOT gate is some nanoseconds late: during this time both inputs are equal and the output dips to 0 for a moment: a needle: "hazard". The next example makes a useful pulse of just this.
:::remember **X ⊕ X̄ = 1, X ⊕ X = 0.**
```

### A real gate needs time
<!-- exam: gate -->

A gate answers a few nanoseconds after its input changes. This is its **propagation delay**. Mostly it is a nuisance. But look at the last example again with a real NOT gate that needs 10 ns. When $X$ jumps from 0 to 1, $\bar X$ is still 1 for 10 ns. For that short time both inputs are 1, and the XOR gives **0**. So a short pulse appears at each change of $X$. Such an unwanted pulse is called a **glitch** or hazard. If you want it, it is an edge detector.

![X, its late inverse, and the XOR output with a short low pulse at each edge of X](fig:ad1-glitch)

```example Worked example 4: pulses from a delay (GATE 2010 idea)
$X$ and the same $X$ delayed by two inverters (10 ns each) go into an XOR gate with a delay of 10 ns. $X$ rises at $t = 0$ and falls at $t = 100$ ns. When is $Y$ high?
:::given each gate $\given{10\ \text{ns}}$; edges at $\given{0}$ and $\given{100\ \text{ns}}$
:::find $Y(t)$
:::idea Two inverters bring $X$ back unchanged, only late. XOR is 1 while the old and the new value differ.
:::step Delay of the second input.
$2\times10 = 20$ ns
:::step The inputs differ from 0 to 20 ns, and from 100 to 120 ns.
two windows of 20 ns
:::step The XOR gate shows them 10 ns later.
10 to 30 ns, and 110 to 130 ns
:::answer $\ans{Y \text{ is high from 10 to 30 ns and from 110 to 130 ns}}$
:::more **An echo:** X speaks, 20 ns later its echo. XOR hears only the difference: at every start and every end a short bark.

**Wrong turns**
- Pulse from 0 to 20 ns: XOR's own delay forgotten.
- Only at the rising edge: both edges make one.
- Using three inverters in the head: then the second input is also turned round: XOR would be 1 all the time except at the needles.

**What is it good for?** Doubling the frequency: two pulses for each period: a clock doubler. And with an AND gate and an odd number of inverters: a pulse only at the **rising** edge: the inside of an edge-triggered flip-flop.

**Width of the pulse** = delay of the chain (20 ns), not of the XOR.

**Shorter than 20 ns input pulse?** Then the two windows overlap: draw it.

**Method:** one line per wire, same time axis, shift, compare: no formula.
:::remember **Draw each wire under the other, shifted by its delay. Then compare.**
```

### A gate that remembers
<!-- exam: gate -->

Lead the output of a gate back to its own input, and something new happens: it can **hold** a value. GATE 2005 showed a circuit with $Q = X_1\cdot\overline{X_2\cdot Q}$ and asked about it for $X_1 = X_2 = 1$. Then $Q = \bar Q$. No steady value can satisfy this. So the output cannot rest: it keeps jumping between 0 and 1, once for each trip round the loop. With an even number of inversions in the loop, it would rest and remember. That is a latch, the start of Chapter 3.

```watchout
- A bubble at an **input** and a bubble at the output are not the same: $\overline{AB}\ne\bar A\bar B$.
- A 3-input XOR gives 1 for 111 (three ones are odd). "Inputs are different" is only true for two inputs.
- For two inputs XNOR is the inverse of XOR. For a chain of **three** inputs, $A\odot B\odot C = A\oplus B\oplus C$.
```

## The reason behind each result

- **NAND is universal:** it can invert, and with De Morgan "or" is "not (both off)".
- **AND, OR alone are not:** from all ones they can never make a 0.
- **NAND-NAND = AND-OR:** two bubbles on a wire cancel.
- **Staircase = XOR:** changing one input must always change the output.
- **XOR chain = odd parity:** each 1 changes the result once.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Which gates are universal: NAND and NOR.
- Name the gate from its truth table. Output 1 for all inputs 0: NOR (also NAND, XNOR).
- Two-way switch: XOR. $n$ inputs: $2^n$ rows.

### What GATE asks
<!-- exam: gate -->

- Find the output of a small gate circuit (2017, 2018, 2019, 2026). Go from the last gate backwards.
- XOR facts: $X\oplus\bar X$ (2011), parity (2007), the staircase (2013).
- Delay and glitches (2010). A loop that cannot rest (2005).

**Typical GATE-style question:** Which gate gives output 1 only when its two inputs are different? (A) NAND (B) XNOR (C) XOR (D) NOR. Answer: (C)
