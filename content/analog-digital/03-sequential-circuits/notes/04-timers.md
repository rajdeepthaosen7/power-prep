## The idea: making time with a capacitor

Every counter needs a clock. Where does the clock come from? We need something that takes a known time, again and again. The oldest answer is a capacitor. Let it fill through a resistor, and it needs a known time to reach a known voltage. When it gets there, throw a switch and let it empty. When it is low enough, let it fill again. That is an oscillator.

Circuits that jump between two states in this way are called **multivibrators**.

```definition
- **Bistable:** two stable states. It stays until it is pushed. This is the flip-flop: a memory.
- **Monostable (one-shot):** one stable state. Push it, and it goes to the other state for a **fixed time**, then comes back by itself. A staircase light.
- **Astable:** no stable state. It jumps for ever. A clock.
```

![Three multivibrators: how many states are stable?](fig:ad3-multi)

## One formula for all timing

A capacitor always runs towards a final voltage. The **distance** that is left shrinks as $e^{-t/RC}$. So the time to get from one level to another is

```formula
$$t = RC\ln\frac{V_{final} - V_{start}}{V_{final} - V_{end}}$$
In words: distance at the beginning ÷ distance at the end.
```

Everything below is this one line with different numbers.

## The 555 timer

The 555 is a small chip that has all we need for such a circuit:

- three equal resistors that make two marks: $\frac13V_{CC}$ and $\frac23V_{CC}$,
- two comparators that say "above $\frac23$" and "below $\frac13$",
- an SR flip-flop that keeps the state,
- a transistor that can empty the capacitor.

![Inside the 555: two marks, two comparators, one flip-flop, one switch](fig:ad3-555)

**The story of the name:** the three resistors are 5 kΩ each. (A nice way to keep it, whether or not the name came from there.)

### Astable: a clock

The capacitor fills through $R_A + R_B$. At $\frac23V_{CC}$ the upper comparator resets the flip-flop, and the transistor turns on. Now the capacitor empties through $R_B$ only. At $\frac13V_{CC}$ the lower comparator sets it again. So the voltage swings between the two marks for ever.

- **Rising:** from $\frac13$ to $\frac23$, on the way to 1. Distances: $\frac23$ at the beginning, $\frac13$ at the end. Ratio 2. So $t_H = (R_A + R_B)C\ln2$.
- **Falling:** from $\frac23$ to $\frac13$, on the way to 0. Ratio 2 again: $t_L = R_BC\ln2$.

$V_{CC}$ has cancelled. So the frequency does not depend on the supply. That is why the chip became so popular.

```formula
$$t_H = 0.693(R_A + R_B)C, \qquad t_L = 0.693R_BC$$
$$f = \frac{1.44}{(R_A + 2R_B)C}, \qquad \text{duty} = \frac{R_A + R_B}{R_A + 2R_B}$$
```

The duty is always above 50 %, because the filling goes through more resistance than the emptying. A diode across $R_B$, which lets the filling skip it, cures this.

```example Worked example 1: a 555 clock
$R_A = 1$ kΩ, $R_B = 10$ kΩ, $C = 0.1$ µF. Find the frequency and the duty.
:::given $\given{R_A = 1\ \text{k}\Omega},\ \given{R_B = 10\ \text{k}\Omega},\ \given{C = 0.1\ \mu\text{F}}$
:::find $f$ and duty
:::idea Filling through both, emptying through one.
:::step $t_H$.
$0.693\times11\times10^3\times10^{-7} = 0.762$ ms
:::step $t_L$.
$0.693\times10\times10^3\times10^{-7} = 0.693$ ms
:::step Period and its inverse.
$T = 1.455$ ms, $f = 687$ Hz
:::answer $\ans{f \approx 687\ \text{Hz},\ \text{duty} = 11/21 = 52\ \%}$
:::more **A water clock that fills through two narrow places and empties through one.**

**Wrong turns**
- R_A + R_B for the period: R_A + 2R_B ✓ 21 k.
- Duty 50%: never below or equal in this circuit: always above ½.
- 0.1 µF as 10⁻⁶.

**One line:** f = 1.44/((R_A + 2R_B)C) = 1.44/(21 × 0.1) kHz = 0.686 ✓.

**Where does 0.693 come from?** From ⅓ to ⅔ V_CC: the gap halves: ln 2.

**Independent of V_CC:** thresholds move along: 5 V or 15 V: same f: the clever thing about the 555.

**Duty below 50%:** a diode across R_B: then t_H = 0.693R_AC.

**R_A too small:** when the transistor discharges, V_CC lies on R_A: 5 V/1 kΩ = 5 mA fine; not under some hundred ohms.

**First pulse longer:** starts from 0: ln 3: 1.1.

**Pin 5** with a voltage: frequency modulation.
:::remember **kΩ × µF = ms.**
```

### Monostable: one pulse

At rest the transistor holds the capacitor at 0. A short trigger below $\frac13V_{CC}$ sets the flip-flop. The transistor lets go, and the capacitor fills through $R$. At $\frac23V_{CC}$ it is reset and all is quiet again.

From 0 to $\frac23$, on the way to 1: distances 1 and $\frac13$, ratio 3. So

```formula
$$T = RC\ln3 = 1.1RC$$
```

```example Worked example 2: a pulse of one second
Which $R$ gives a pulse of 1 s with 100 µF?
:::given $\given{T = 1\ \text{s}},\ \given{C = 100\ \mu\text{F}}$
:::find $R$
:::idea Turn the formula round.
:::step $R = T/(1.1C)$.
$1/(1.1\times10^{-4})$
:::answer $\ans{R \approx 9.1\ \text{k}\Omega}$
:::more **A stair light:** press once, it stays on for a fixed time.

**Wrong turns**
- 0.693: 14.4 kΩ.
- 100 µF as 10⁻⁶.
- 11 kΩ: multiplied by 1.1.

**Why 1.1?** From 0 to ⅔V_CC: gap from 1 to ⅓: ln 3 = 1.0986 ✓.

**Practical:** electrolytic capacitors ±20% and leakage: for exact seconds rather 1 µF and 910 kΩ, or a counter behind a fast astable.

**Trigger:** below ⅓V_CC, shorter than the pulse: otherwise the output stays high longer; a second trigger during the pulse does nothing (non-retriggerable); 74123: retriggerable: starts anew: "missing pulse detector".

**Five minutes:** C = 1000 µF, 273 kΩ.

**Reverse question:** R = 10 k, C = 0.1 µF: 1.1 ms.

**Use:** debouncing, delay of alarms, contactors.
:::remember **Mono: 1.1RC. Astable: 0.693 each.**
```

## Multivibrators from transistors and gates

The same three can be made from two transistors, each of which switches the other off. In the astable type each coupling capacitor charges from $-V_{CC}$ towards $+V_{CC}$, and the other transistor turns on at about 0. Distances: $2V_{CC}$ and $V_{CC}$, ratio 2. So each half lasts $0.693RC$, and for equal halves $T = 1.386RC$.

```remember
- Transistor astable, equal halves: $T = 1.386RC$, $f = \dfrac{0.72}{RC}$.
- Transistor monostable: $T = 0.693RC$.
- **Schmitt trigger:** two states with **two different** switching levels. It makes a clean square wave from a slow or noisy one. (Details in the op-amp chapter.)
```

```example Worked example 3: two one-shots in a ring (GATE 2008 idea)
The first monoshot gives a pulse $T_1$. When it ends, it triggers the second with a pulse $T_2$. When this ends, it triggers the first again. Find the frequency and duty at $Q_1$.
:::given $\given{T_1},\ \given{T_2}$
:::find $f$ and duty of $Q_1$
:::idea Two people throw a ball to each other. Each holds it for a fixed time.
:::step One round.
$T = T_1 + T_2$
:::step $Q_1$ is high during $T_1$.
duty $= T_1/(T_1 + T_2)$
:::answer $\ans{f = \dfrac{1}{T_1 + T_2},\quad \text{duty} = \dfrac{T_1}{T_1 + T_2}}$
:::more **Ping-pong with thinking time.**

**Wrong turns**
- T₁ + T₂ as frequency.
- Duty T₁/T₂.
- "Starts by itself": it needs a first trigger; if a pulse gets lost, it stands still: a disadvantage against the 555 astable.

**Numbers:** 3 ms and 7 ms: 100 Hz, 30%.

**At Q₂:** 70%; Q₂ is the inverse of Q₁ (but for the small gate delays) ✓.

**With both in a chain without ring:** delayed pulse: first gives the delay, second the width: used to fire a thyristor at angle α: T₁ = α, T₂ = width: practical power electronics.

**Three in a ring:** traffic lights: green, yellow, red.

**T = 0.693RC** for a 74121: T₁ = 0.693 × 10 k × 1 µF = 6.9 ms: other factor than the 555: look which chip is given.
:::remember **Two one-shots in a ring make an astable, with both times free to choose.**
```

## The reason behind each result

```remember
- **ln 2:** between the marks one third and two thirds the distance halves.
- **ln 3 = 1.1:** from 0 to two thirds the distance falls to one third.
- **No $V_{CC}$ in the formulas:** marks and charging both go with it.
- **Duty above 50 %:** filling through two resistors, emptying through one.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Bistable = flip-flop, monostable = one pulse, astable = clock.
- 555 astable: $f = \dfrac{1.44}{(R_A + 2R_B)C}$. Monostable: $T = 1.1RC$.
- The marks are $\frac13V_{CC}$ and $\frac23V_{CC}$.
```

### What GATE asks

```remember
- Frequency and duty of one-shots in a ring.
- Time of an RC step between two levels: the ln formula.
```

**Typical GATE-style question:** In a 555 astable circuit the capacitor voltage swings between (A) 0 and V_CC (B) V_CC/3 and 2V_CC/3 (C) 0 and 2V_CC/3 (D) V_CC/2 and V_CC. Answer: (B)
