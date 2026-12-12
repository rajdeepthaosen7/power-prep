## Ideal and practical sources

```definition
- An **ideal voltage source** keeps its voltage fixed whatever current it gives. Internal resistance = **0**.
- An **ideal current source** keeps its current fixed whatever voltage appears across it. Internal resistance = **∞**.
- A **practical voltage source** = ideal $V_s$ in **series** with a resistance $R_s$.
- A **practical current source** = ideal $I_s$ in **parallel** with a resistance $R_p$.
```

## Source transformation

A practical voltage source and a practical current source are **equivalent** (they give the same voltage and current to any load) when

```formula
$$I_s = \frac{V_s}{R_s}, \qquad R_p = R_s$$
$V_s$ in series with $R$ ⇔ $I_s = V_s/R$ in parallel with the same $R$.
```

Why: with the terminals open, the voltage source gives $V_s$ and the current source gives $I_sR = V_s$; with the terminals shorted, the voltage source gives $V_s/R$ and the current source gives all of $I_s$. Same open-circuit voltage and same short-circuit current → same straight $V$–$I$ line → equivalent for every load.

```example Transform and combine
:::given
Two branches in parallel across terminals a–b: 10 V with 2 Ω in series, and 6 V with 3 Ω in series.
:::find
One equivalent source.
:::step First branch → current source
$10/2 = 5$ A with 2 Ω
:::step Second branch → current source
$6/3 = 2$ A with 3 Ω
:::step Current sources in parallel add
$5 + 2 = 7$ A
:::step Resistors in parallel
$2\times3/(2+3) = 1.2\ \Omega$
:::step Back to a voltage source
$7\times1.2 = 8.4$ V in series with 1.2 Ω
:::answer
8.4 V in series with 1.2 Ω.
```

```remember
- Transformation works only for a **practical** source (with its $R$). An ideal voltage source has no current-source equivalent, and an ideal current source has no voltage-source equivalent.
- The current arrow of the new source points towards the **+** terminal of the old voltage source.
```

## Redundant elements next to ideal sources

Two rules save a lot of work:

```remember
1. Anything connected **in parallel with an ideal voltage source** does not change the voltage seen by the rest of the circuit. For the outside circuit it can be **removed** (it only changes the current the source supplies).
2. Anything connected **in series with an ideal current source** does not change the current. For the outside circuit it can be **replaced by a short** (it only changes the voltage across the source).
```

```example Thevenin voltage with a redundant resistor
:::given
A 4 V source has a 3 Ω resistor across it. From its + terminal a 2 Ω resistor goes to node N. A 5 A current source pushes current into N, returning to the source's − terminal. A 3 Ω resistor goes from N to output terminal a; output open.
:::find
$V_{TH}$ (voltage at a).
:::step Output open → no current in the output 3 Ω
$V_a = V_N$
:::step The 3 Ω across the 4 V source is redundant
ignore it
:::step The 5 A must return through the 2 Ω to the source
drop across 2 Ω $= 5\times2 = 10$ V
:::step $N$ is 10 V above the 4 V terminal
$V_N = 4 + 10 = 14$ V
:::answer
$V_{TH} = 14$ V.
```

## Voltage sources fix node voltages directly

If ideal voltage sources connect node to node, their values give the node voltages at once, without any equations.

```example Node voltages from sources
:::given
With node W as reference: a 100 V source from W to X; a 20 V source from X to Y (Y higher); a 20 V source from W to Z (Z higher); some resistors across these sources.
:::find
Thevenin voltage and resistance between Y and Z.
:::step $V_X$
$100$ V
:::step $V_Y = V_X + 20$
$120$ V
:::step $V_Z$
$20$ V
:::step $V_{YZ}$
$120 - 20 = 100$ V
:::step Switch off the voltage sources (short them): Y joins X joins W, and Z joins W
Y and Z are shorted together → $R_{TH} = 0$
:::answer
$V_{TH} = 100$ V, $R_{TH} = 0$. The resistors, all across ideal sources, play no part.
```

## How the exam asks it

```remember
- $V_s$ series $R$ ⇔ $V_s/R$ parallel $R$.
- Ideal $V$ source: $R_{int} = 0$; ideal $I$ source: $R_{int} = \infty$.
- Parallel with ideal $V$ source → redundant; series with ideal $I$ source → redundant.
- Switching off ideal voltage sources can short nodes together and make $R_{TH} = 0$.
```

```watchout
- Do not include a resistor that sits across an ideal voltage source when finding outside voltages.
- Keep the source direction right when transforming.
```

**Typical GATE-style question:** A 10 Ω resistor is in parallel with an ideal 20 V source, and the pair feeds a load. Removing the 10 Ω resistor changes the load current by (A) 2 A (B) 0 (C) 1 A (D) half. Answer: (B), the ideal source fixes the voltage.
