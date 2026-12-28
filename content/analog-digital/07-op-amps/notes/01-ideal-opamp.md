## What an op-amp is

An **operational amplifier (op-amp)** is a ready-made amplifier on a small chip (the classic one is the 741). It has:
- two inputs: the **non-inverting input (+)** and the **inverting input (−)**;
- one output;
- two supply pins, $+V_{CC}$ and $-V_{EE}$ (for example ±15 V).

It amplifies the **difference** between its two inputs:

```formula
$$v_o = A\,(v_+ - v_-)$$
$A$ = **open-loop gain** (gain without any feedback). For a 741, $A \approx 2\times10^5$.
```

The name comes from old analog computers, where these amplifiers performed mathematical **operations** (add, subtract, integrate).

## Ideal vs real values

```formula
| Property | Ideal | 741 (typical) | Why it matters |
|---|---|---|---|
| Open-loop gain $A$ | ∞ | 200 000 | makes feedback circuits depend only on resistors |
| Input resistance $R_i$ | ∞ | 2 MΩ | draws no current from the source |
| Output resistance $R_o$ | 0 | 75 Ω | output voltage does not drop with load |
| Bandwidth | ∞ | ~1 MHz (gain–bandwidth product) | |
| CMRR | ∞ | 90 dB | rejects signals common to both inputs |
| Offset voltage | 0 | ~1 mV | output is 0 when inputs are equal |
| Slew rate | ∞ | 0.5 V/µs | how fast the output can change |
```

```remember
An op-amp has **very large input resistance** and **very small output resistance**: it takes almost nothing from what drives it, and gives its output voltage to any load.
```

## The output can never go beyond the supply

However big $A(v_+ - v_-)$ is, the output can only swing between the supply rails (in real chips about 1–2 V less): $+V_{sat}$ and $-V_{sat}$.

```example Open-loop output
:::given
$A = 2\times10^5$, supply ±15 V ($V_{sat} \approx \pm13$ V).
:::find
Input difference that saturates the output.
:::idea With so much gain a few microvolts drive the output to the end.
:::step $v_{diff} = V_{sat}/A = 13/(2\times10^5)$
$65\ \mu$V
:::answer
Only about 65 µV. So without feedback an op-amp is almost always saturated at $+V_{sat}$ or $-V_{sat}$: it acts as a **comparator** (output $+V_{sat}$ if $v_+ > v_-$, $-V_{sat}$ if $v_+ < v_-$).
:::remember **Open loop = comparator.**
```

## The two golden rules (with negative feedback)

When part of the output is fed back to the **inverting** input (negative feedback, topic 2), the op-amp adjusts its output until its two inputs are almost equal. With $A = \infty$:

```definition
1. **No current into the inputs:** $i_+ = i_- = 0$ (because $R_i = \infty$).
2. **Virtual short:** $v_+ = v_-$ (the difference $v_o/A$ is practically zero). If the + input is grounded, the − input sits at 0 V: a **virtual ground**.
```

Why "virtual": the two inputs are at the same voltage, like a short, but **no current** flows between them, unlike a real short.

```remember
- Rule 2 holds **only with negative feedback** and while the output is **not saturated**.
- With no feedback or with positive feedback (comparators, Schmitt triggers), the output sits at $\pm V_{sat}$ and $v_+ \ne v_-$.
- After solving any circuit, check the answer lies inside the rails. If it does not, the op-amp is saturated.
```

## A circuit that drifts into saturation

An **integrator** (topic 4) has only a capacitor in its feedback path. A capacitor blocks DC, so at DC there is **no** feedback at all: the DC gain is the open-loop gain. A small constant input (or even the op-amp's own offset) makes the output ramp steadily until it hits a rail.

```example Integrator with a DC input
:::given
Inverting integrator (input resistor, feedback capacitor only), input +0.1 V DC, supplies $+V_{CC}$ and $-V_{EE}$.
:::find
Steady-state output.
:::idea A steady input fills the capacitor without end, until the supply says stop.
:::step Inverting integrator: $v_o = -\dfrac{1}{RC}\int v_i\,dt$
$v_o = -\dfrac{0.1}{RC}\,t$ (a falling ramp)
:::step The ramp has no end, but the output cannot pass the rail
it stops at $-V_{EE}$
:::answer
It saturates at $-V_{EE}$. Practical integrators put a large resistor across the capacitor to give a finite DC gain.
:::remember **Integrator with DC runs to the rail.** Inverting: + in, − out.
```

## Common-mode rejection

```definition
- **Differential-mode** signal: $v_d = v_+ - v_-$ (what we want to amplify).
- **Common-mode** signal: $v_{cm} = \dfrac{v_+ + v_-}{2}$ (what is the same on both inputs, often noise or hum).
- **CMRR** (common-mode rejection ratio) $= \dfrac{A_d}{A_{cm}}$, usually in dB: $20\log_{10}(A_d/A_{cm})$. Higher is better.
```

## How the exam asks it

```remember
- $v_o = A(v_+ - v_-)$; ideal: $A = \infty$, $R_i = \infty$, $R_o = 0$.
- Open loop → comparator → $\pm V_{sat}$.
- With negative feedback: no input current, $v_+ = v_-$.
- Output limited to the rails; a capacitor-only feedback integrator saturates with any DC input.
- CMRR = $A_d/A_{cm}$, high is good.
```

```watchout
- Do not use the virtual-short rule for comparators or positive-feedback circuits.
- An answer larger than the supply voltage means saturation.
```

**Typical GATE-style question:** The CMRR of an ideal op-amp is (A) 0 (B) 1 (C) infinite (D) 100 dB. Answer: (C)
