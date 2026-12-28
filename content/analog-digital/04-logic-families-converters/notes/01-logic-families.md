A logic gate on paper is just a truth table, but on a chip it is built from transistors, and the way it is built decides how fast it is, how much power it eats and how much noise it can shrug off. TTL and CMOS are the two families the exam keeps asking about, mostly by comparing their numbers.

## Logic families

A logic family is a type of circuit technology used to build gates. They differ in speed, power and noise immunity.

```definition
- **Fan-out:** the number of gate inputs one output can drive.
- **Propagation delay $t_{pd}$:** time from an input change to the output change.
- **Power dissipation** per gate; **speed–power product** = $t_{pd}\times P$ (energy per switching, lower is better).
- **Noise margin:** how much noise an input can take without being misread: $NM_H = V_{OH} - V_{IH}$, $NM_L = V_{IL} - V_{OL}$.
```

| Family | Basic gate | Speed | Power | Notes |
|---|---|---|---|---|
| RTL, DTL | NOR, NAND | slow | — | historical |
| **TTL** (74xx) | NAND | medium (≈10 ns) | ≈10 mW | 5 V; fan-out 10 |
| **ECL** | OR/NOR | **fastest** (non-saturating) | **highest** | negative supply, small swing, small noise margin |
| **CMOS** (4000, 74HC) | NAND/NOR/NOT | medium–fast | **lowest** (static power ≈ 0) | wide supply 3–15 V, best noise margin, huge fan-out |

## TTL output stages

```remember
- **Totem-pole output:** active pull-up and pull-down → low output impedance in both states → **fast switching** (less delay). Two totem-pole outputs must **not** be tied together.
- **Open-collector output:** needs an external **pull-up resistor**; outputs can be tied together to form **wired-AND** logic (and to drive loads at other voltages).
- **Tri-state output:** high, low, or high-impedance (disconnected) → used on shared buses.
- An open (floating) TTL input behaves as logic **1**.
```

```example Wired-AND of open-collector NAND gates
:::given
Two open-collector NAND gates (inputs P, Q and R, S) share one pull-up resistor.
:::find
Output.
:::idea One resistor pulls up, any gate can pull down. So the line is high only if all let go.
:::step Wired-AND of the two outputs
$Y = \overline{PQ}\cdot\overline{RS}$
:::step De Morgan
$Y = \overline{PQ + RS}$
:::answer
**$Y = \overline{PQ + RS}$** (an AND-OR-INVERT function).
:::remember **Wired AND of the outputs.**
```

## CMOS

A CMOS inverter is a PMOS (pull-up) and an NMOS (pull-down) in series; only one is on in steady state, so static current is nearly zero. Power is used mainly while switching: $P = CV_{DD}^2f$.

## How the exam asks it

```remember
- CMOS: lowest static power, high noise margin, high fan-out; power rises with frequency.
- ECL: fastest (transistors never saturate), highest power.
- TTL: totem-pole output; open-collector outputs can be wired-ANDed with a pull-up.
- Noise margin = $V_{OH} - V_{IH}$ (high) and $V_{IL} - V_{OL}$ (low).
```

**Typical GATE-style question:** The fastest logic family, because its transistors never go into saturation, is (A) TTL (B) CMOS (C) ECL (D) RTL. Answer: (C)
