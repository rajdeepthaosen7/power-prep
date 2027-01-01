## The idea

Suppose we connect different loads, one by one, to two terminals a–b of a big circuit: a 2 Ω lamp, then a 5 Ω heater, then a 10 Ω motor winding. We do not want to solve the whole circuit again for every load.

Think of the water supply of a whole town: tanks, pumps, hundreds of pipes. You stand at one tap. All you can ever notice is two things: how strong the pressure is when the tap is closed, and how much the pressure falls when you open it. From your tap, the whole town's plumbing behaves like **one tank and one narrow pipe**.

**Thevenin's theorem** says exactly this for circuits: the big circuit, as far as the load can tell, behaves like **one source and one resistance**. Let us see why.

## Why any linear network is just "one source and one resistor"

Take any linear network with two terminals a and b. Connect any load. The load takes some current $I$ out of terminal a (and returns it to b), and there is some voltage $V$ across a–b. We want to know how $V$ depends on $I$.

**Step 1: replace the load by a current source.** The network only "feels" the load through the current it draws. So, for the network, the load can be replaced by a current source that draws the same $I$. (This is the **substitution theorem**, given at the end of this lesson.)

**Step 2: use superposition** (lesson 1). Now the circuit has the network's own sources plus this one current source $I$. So $V$ is the sum of two parts:

- **Part 1: the network's own sources acting, $I = 0$.** A current source of zero is an open circuit, so this is the voltage with the terminals **open**. Call it the open-circuit voltage $V_{oc}$.
- **Part 2: only $I$ acting, the network's own sources switched off.** Now the network is only resistors. Drawing $I$ out of terminal a through these resistors makes terminal a **lower** by $I$ times the resistance seen between a and b. Call that resistance $R_{Th}$. So this part is $-R_{Th}\,I$.

Add the two parts:

$$V = V_{oc} - R_{Th}\,I$$

That is the equation of a **straight line**. However big the network, its terminal voltage against current is one straight line, and a straight line is fixed by **two numbers**: where it starts ($V_{oc}$) and how steeply it falls ($R_{Th}$).

![Every linear network, seen at its terminals, is a straight V-I line: it meets the V axis at Voc and the I axis at Isc, and its slope is Rth; each load just picks one point on the line](fig:ec4-vi-line)

Now look at a plain circuit made of a voltage source $V_{Th}$ in series with a resistor $R_{Th}$. By KVL its terminal voltage is $V = V_{Th} - R_{Th}I$: the **same line** if $V_{Th} = V_{oc}$. Same line, so the same $V$ and $I$ for **every** load. The load cannot tell the difference.

![Any linear circuit, seen from two terminals, is one source and one resistor](fig:ec4-thevenin)

```definition
**Thevenin's theorem:** Any linear two-terminal network can be replaced, at its terminals a–b, by an **ideal voltage source $V_{Th}$ in series with an impedance $Z_{Th}$** (with DC, a resistance $R_{Th}$).
- $V_{Th}$ = the **open-circuit voltage** at a–b (load removed).
- $Z_{Th}$ = the impedance seen looking into a–b with all **independent** sources switched off (voltage sources shorted, current sources opened).
```

The same line can be written the other way round. Solve $V = V_{oc} - R_{Th}I$ for $I$:

$$I = \frac{V_{oc}}{R_{Th}} - \frac{V}{R_{Th}}$$

The first term is the current when $V = 0$, that is, with a–b **shorted**: the short-circuit current $I_{sc}$. The second term is the current that "leaks" through a resistance $R_{Th}$ placed across the terminals. That is exactly a current source $I_{sc}$ with $R_{Th}$ in **parallel** (lesson 2).

```definition
**Norton's theorem:** The same network can be replaced by an **ideal current source $I_N$ in parallel with an impedance $Z_N$**.
- $I_N$ = the **short-circuit current** through a–b.
- $Z_N = Z_{Th}$.
```

The two forms are the two ends of the same line. The line meets the $V$ axis at $V_{oc}$ and the $I$ axis at $I_{sc}$, and its slope is $R_{Th}$. So slope = rise ÷ run = $V_{oc}/I_{sc}$. This is also just source transformation (lesson 2).

```formula
$$V_{Th} = I_N\,Z_{Th}, \qquad Z_{Th} = \frac{V_{oc}}{I_{sc}}$$
```

```remember
- Thevenin = voltage source **in series** with an impedance.
- Norton = current source **in parallel** with an impedance.
- Only the **network** must be linear. The load can be anything, even a diode, because the proof replaced the load by its current.
```

## Ways to find $R_{Th}$

1. **Switch off and combine.** Switch off all independent sources (voltage → short, current → open), look in from a–b and combine resistors in series and parallel. Fast, but it works only when there is **no dependent source**.
2. **$V_{oc}/I_{sc}$.** Find the open-circuit voltage, then short a–b and find the short-circuit current. Divide. This is the slope of the line, so it always works when both are non-zero.
3. **Test source.** Switch off independent sources, push a test current into a–b (or apply a test voltage) and find the ratio $V/I$. This is the method for dependent sources (lesson 4).
4. **Two measurements** (in a lab, where you cannot see inside): measure $V_{oc}$, then the voltage with a known load. Two points fix the line.

## Method, step by step

1. **Remove the load** from a–b.
2. Find $V_{oc}$ across a–b (any method: divider, nodal, superposition). This is $V_{Th}$.
3. Find $R_{Th}$ (any way above).
4. Draw $V_{Th}$ in series with $R_{Th}$, put the load back, and find what you need.

![Thevenin step by step: remove the load and find the open-circuit voltage 9 V; short the source and find 3 ohm looking in; put the load back on the 9 V, 3 ohm equivalent](fig:ec4-thevenin-steps)

```example Thevenin of a divider
:::given
12 V source; 4 Ω in series; 12 Ω across terminals a–b (the picture above).
:::find
$V_{Th}$, $R_{Th}$, and the current in a 6 Ω load.
:::idea Any linear box looks from outside like one battery with one resistor. The battery: the voltage with nothing connected. The resistor: what one sees with the sources switched off.
:::step Remove the load. Open-circuit voltage (voltage divider): $12\times\dfrac{12}{4+12}$
$12\times0.75 = 9$ V
:::step Short the 12 V source. Looking in from a–b, 4 Ω and 12 Ω are in parallel
$\dfrac{4\times12}{4+12} = \dfrac{48}{16} = 3\ \Omega$
:::step Put the 6 Ω load on the equivalent: series loop $3 + 6$
$9\ \Omega$
:::step Load current
$\dfrac{9}{9} = 1$ A
:::answer
$V_{Th} = 9$ V, $R_{Th} = 3\ \Omega$, $I_{load} = 1$ A. Now any other load is one line of work: a 3 Ω load takes $9/6 = 1.5$ A, a 15 Ω load takes $9/18 = 0.5$ A.
:::more **A black box with two screws:** whatever is inside, it behaves like a battery with an inner resistance.

**Wrong turns**
- $V_{Th} = 12$ V: only without the 12 Ω.
- $R_{Th} = 16$ or 4 Ω: with the source shorted both resistors join a and b.
- Load left in while calculating the open voltage.

**Direct check for 6 Ω:** 12 ∥ 6 = 4; 12/(4 + 4) = 1.5 A; share $\dfrac{12}{18}$: 1 A ✓.

**When is it worth it?** For one single load the direct way is as quick. For several loads, for a variable load, for maximum power, for a diode or capacitor as the load: Thevenin wins clearly.

**Three questions from the same box:** short-circuit current 3 A; largest power $\dfrac{81}{12} = 6.75$ W at 3 Ω; load for 4.5 V: 3 Ω (half the voltage = matched).

**With a capacitor as load:** τ = 3C, end value 9 V: the whole transient question is solved.
:::remember **V_Th open, R_Th with sources off.**
```

![Norton step by step: short a-b, so the 12 ohm carries nothing and the short carries 12 / 4 = 3 A; the Norton form is 3 A in parallel with 3 ohm](fig:ec4-norton-steps)

```example Norton equivalent of the same circuit
:::given
The same circuit.
:::find
The Norton equivalent, and a check of $R_{Th}$.
:::idea Norton is the same box as a current source: the current when the two terminals are joined by a wire.
:::step Short a–b: the 12 Ω now has 0 V across it, so it carries nothing. All current goes through the short
$I_N = 12/4 = 3$ A
:::step $R_N = R_{Th}$
$3\ \Omega$
:::step Check: $R_{Th} = V_{oc}/I_{sc}$
$9/3 = 3\ \Omega$ ✓
:::answer
3 A in parallel with 3 Ω. Transform back: $3\times3 = 9$ V in series with 3 Ω ✓, the same as the Thevenin form.
:::more **Same person, other clothes.**

**Wrong turns**
- $I_N = \dfrac{12}{16}$: the 12 Ω is shorted too.
- $\dfrac{12}{3}$: source voltage over $R_{Th}$: it must be **V_Th**/R_Th.
- $R_N$ in series.

**Which is easier?** Look at the drawing: if a short removes branches (as here), start with $I_{sc}$. If the open end removes branches, start with $V_{oc}$. You need two of the three: $V_{oc}$, $I_{sc}$, $R_{Th}$: take the two easiest.

**Load of 6 Ω:** $3\times\dfrac{3}{9} = 1$ A ✓.

**In practice** nobody shorts a battery to measure $I_{sc}$: 12 V/0.05 Ω = 240 A. One measures two loads instead: next example.

**With dependent sources** the ratio $V_{oc}/I_{sc}$ is often the quickest way to $R_{Th}$; but if both are zero (no independent source inside) one needs a test source.
:::remember **I_N = V_Th/R_Th, the resistor is the same.**
```

```example Finding the equivalent by measurement
:::given
A car battery reads 12 V with nothing connected. When it gives 10 A, its terminal voltage drops to 11.5 V.
:::find
Its Thevenin equivalent, and the current into a 0.55 Ω load.
:::idea Nobody can look into a battery, but two readings are enough: one without load, one with. The drop between them happens inside.
:::step The open-circuit reading is $V_{Th}$
$V_{Th} = 12$ V
:::step Voltage lost inside at 10 A
$12 - 11.5 = 0.5$ V
:::step $R_{Th}$ = lost voltage ÷ current (the slope of the line)
$0.5/10 = 0.05\ \Omega$
:::step Load current: series loop $0.05 + 0.55$
$12/0.6 = 20$ A
:::answer
12 V in series with 0.05 Ω; 20 A into 0.55 Ω. Sense check: at 20 A the terminal voltage is $12 - 20\times0.05 = 11$ V, and $11/0.55 = 20$ A ✓.
:::more **The car's lamp gets dim when the engine starts:** you see the inner resistance with your own eyes.

**Wrong turns**
- $\dfrac{11.5}{10} = 1.15$ Ω: that is the load.
- 12/10.
- 12/0.55 = 21.8 A.

**From any two readings:** $R = \dfrac{V_1 - V_2}{I_2 - I_1}$, no open-circuit reading needed: (5 A, 11.75 V) and (10 A, 11.5 V): 0.05 Ω, $V_{oc} = 11.75 + 0.25 = 12$ ✓. GATE's form: "10 Ω load takes 2 A, 20 Ω takes 1.5 A": $2(R + 10) = 1.5(R + 20)$: R = 20 Ω, V = 60 V.

**Starting the engine:** 200 A: with 0.05 Ω only 2 V would be left. So a real starter battery must have about 0.01 Ω: at 0.05 Ω it is worn out: garages test just this.

**Short-circuit current:** 240 A.

**The same for a transformer or a generator:** its impedance in per cent says how much the voltage falls at full load, and how large the fault current is.
:::remember **R_Th = lost volts ÷ amperes.**
```

### A harder one: the unbalanced bridge

Thevenin is the neat way to find the current in the **middle** branch of a bridge, which is awkward by series–parallel rules.

![Bridge by Thevenin: remove the galvanometer, find the voltage between C and D (6 V minus 4 V = 2 V); short the source and see 4 parallel 6 from C plus 6 parallel 4 from D = 4.8 ohm](fig:ec4-bridge-thevenin)

```example Galvanometer current in an unbalanced bridge
:::given
A 10 V source between node A (+) and node B (−). Arms: A–C 4 Ω, C–B 6 Ω, A–D 6 Ω, D–B 4 Ω. A galvanometer of 5.2 Ω is connected between C and D.
:::find
The galvanometer current.
:::idea A bridge out of balance has no simple series or parallel. So take the meter out, find what the box offers between C and D, and put it back.
:::step Remove the galvanometer. Left path A–C–B is a divider: voltage of C above B
$10\times\dfrac{6}{4+6} = 6$ V
:::step Right path A–D–B: voltage of D above B
$10\times\dfrac{4}{6+4} = 4$ V
:::step $V_{Th} = V_C - V_D$
$6 - 4 = 2$ V
:::step Short the source (A and B become one node). From C: 4 Ω and 6 Ω in parallel
$\dfrac{4\times6}{10} = 2.4\ \Omega$
:::step From D: 6 Ω and 4 Ω in parallel
$2.4\ \Omega$
:::step These two are in series between C and D
$R_{Th} = 2.4 + 2.4 = 4.8\ \Omega$
:::step Galvanometer current
$\dfrac{2}{4.8 + 5.2} = \dfrac{2}{10} = 0.2$ A
:::answer
0.2 A from C to D. Sense check: if the bridge were balanced ($V_C = V_D$), $V_{Th}$ would be 0 and no current would flow, as it should ✓.
:::more **The meter as a guest:** first look at the house without the guest.

**Wrong turns**
- $R_{Th} = (4 + 6) \parallel (6 + 4) = 5$: the source is shorted, so A and B are **one** point: 4 ∥ 6 on each side.
- V_Th = 6 + 4.
- Balance test: 4 × 4 ≠ 6 × 6 ✓ unbalanced.

**Star-delta would take ten lines;** Thevenin five: for the middle branch always Thevenin.

**With an ideal ammeter** (0 Ω): 2/4.8 = 0.417 A. With a voltmeter: 2 V.

**Best galvanometer:** 4.8 Ω: then it gets the most power: sensitivity highest: exam sentence.

**Small unbalance formula:** all arms R, one R + ΔR: $V_{Th} = \dfrac{V}{4}\cdot\dfrac{\Delta R}{R}$, $R_{Th} = R$: used in the measurements chapter.

**Direction:** C is higher: the current flows C → D ✓: which tells you which arm is too large.
:::remember **Unbalanced bridge: Thevenin seen by the meter.**
```

## Thevenin with AC (impedances)

With AC sources everything is the same, but $Z_{Th}$ is a **complex** impedance $R + jX$ ($X$ = reactance in ohms). Add series impedances as complex numbers, and combine parallel ones by product ÷ sum — never by adding magnitudes.

```example Thevenin impedance with phasors
:::given
Source $100\angle0^\circ$ V in series with $Z_1 = 10\angle-60^\circ\ \Omega$; $Z_2 = 10\angle60^\circ\ \Omega$ across to the return line; then $Z_3 = 50\angle53.13^\circ\ \Omega$ in series to terminal a.
:::find
$Z_{Th}$.
:::idea The same rules hold with phasors. Only add in x + jy form, multiply in size-and-angle form.
:::step Short the source: $Z_1 \parallel Z_2$. Sum in rectangular form: $10\cos60^\circ = 5$ each, and $\pm j8.66$ cancel
$Z_1 + Z_2 = 5 + 5 = 10$
:::step Product: magnitudes multiply, angles add
$Z_1Z_2 = 100\angle0^\circ$
:::step Parallel = product ÷ sum
$100/10 = 10\ \Omega$
:::step $Z_3$ in rectangular form (3-4-5 triangle: $\cos53.13^\circ = 0.6$, $\sin53.13^\circ = 0.8$)
$50\times0.6 + j50\times0.8 = 30 + j40$
:::step Add the series parts
$10 + 30 + j40 = 40 + j40$
:::answer
$Z_{Th} = 40\sqrt2\angle45^\circ = 56.6\angle45^\circ\ \Omega$. Adding magnitudes ($10 + 50 = 60$) would be wrong.
:::more **Two mirror-image impedances:** what one lags, the other leads: together a plain resistor.

**Wrong turns**
- $Z_1 \parallel Z_2 = 5$: magnitudes only.
- 10 + 50 = 60 at some angle.
- Angles added in a sum.

**$V_{Th}$ belongs to it:** $100\angle0° \times\dfrac{10\angle60°}{10} = 100\angle60°$ V: the divider with $Z_1 + Z_2 = 10$: the size stays 100 V: surprising, but right: each of the two has 100 V across it, and at ±60° they still add to 100: an equilateral triangle.

**Best load:** $40 - j40$: power $\dfrac{100^2}{4\times40} = 62.5$ W.

**Which form when?**
- add, subtract: x + jy
- multiply, divide: size and angle

**Angles by heart:** 53.13° ↔ 3-4-5, 45° ↔ 1-1-√2, 30/60° ↔ 1-√3-2: examiners use nearly only these.
:::remember **Never add the sizes of impedances.**
```

### What does an impedance "look like"?

At one frequency $\omega$ (rad/s), any impedance $Z = R + jX$ can be built from:
- a resistor and an **inductor** in series if $X > 0$ ($X = \omega L$);
- a resistor and a **capacitor** in series if $X < 0$ ($|X| = 1/\omega C$).

```example Minimal realisation
:::given
$Z_0 = 2.38 - j0.667\ \Omega$ at $\omega = 5$ rad/s.
:::find
What two elements realise it, and their values.
:::idea A minus in the imaginary part means a capacitor. One R and one C are enough.
:::step The imaginary part is negative
capacitive
:::step $C = 1/(\omega|X|)$
$1/(5\times0.667) = 1/3.33 = 0.3$ F
:::answer
A 2.38 Ω resistor in series with a 0.3 F capacitor: **a resistor and a capacitor**. ("Minimal" means no extra elements.)
:::more **Two bricks are enough** to build any passive impedance at **one** frequency.

**Wrong turns**
- L = 0.667/5 = 0.133 H: positive sign needed.
- $C = \dfrac{0.667}{5}$.
- Two elements for all frequencies: the replacement holds only at 5 rad/s: at another frequency the original network behaves differently.

**As a parallel pair instead:** $Y = \dfrac{1}{2.38 - j0.667} = \dfrac{2.38 + j0.667}{6.11} = 0.39 + j0.109$ S: 2.57 Ω in parallel with C = 0.0218 F: other values, same behaviour at this frequency. So read whether series or parallel is asked.

**Series ↔ parallel is a frequent step:** $R_p = \dfrac{|Z|^2}{R_s}$, $X_p = \dfrac{|Z|^2}{X_s}$: 6.11/2.38 = 2.57 ✓, 6.11/0.667 = 9.16 Ω ✓.

**If the imaginary part is zero:** one resistor: resonance.
:::remember **−j: C. +j: L.**
```

## When there is no Thevenin or Norton form

Look again at the line. An **ideal voltage source** alone has a flat line: $V_{oc} = V_s$ but $I_{sc}$ is infinite, so there is no Norton form. An **ideal current source** alone has a vertical line: $I_{sc} = I_s$ but $V_{oc}$ is infinite, so there is no Thevenin form.

## Substitution and compensation theorems
<!-- gate: skip -->

**Substitution theorem.** If we know the voltage $V$ across a branch and the current $I$ in it, we may replace that branch by an ideal voltage source $V$ or an ideal current source $I$, and nothing else in the circuit changes. Reason: the rest of the circuit only "knows" the branch through its $V$ and $I$; KCL and KVL are still satisfied with the same numbers. (We used this in the Thevenin proof.)

**Compensation theorem.** A branch carries current $I$ through resistance $R$. Now $R$ is changed to $R + \Delta R$. The change in every current in the network equals the current that a source of value $I\,\Delta R$ (the **compensation voltage**) would drive, placed in that branch opposing $I$, with all independent sources switched off.

Why? Reduce the rest of the network to its Thevenin form $V_{Th}$, $R_{Th}$. Before: $I = \dfrac{V_{Th}}{R_{Th} + R}$. After: $I' = \dfrac{V_{Th}}{R_{Th} + R + \Delta R}$. Write $V_{Th} = I(R_{Th} + R)$ in the second and subtract:

$$\Delta I = I' - I = \frac{I(R_{Th} + R) - I(R_{Th} + R + \Delta R)}{R_{Th} + R + \Delta R} = -\frac{I\,\Delta R}{R_{Th} + R + \Delta R}$$

That is exactly the current a source $I\Delta R$ drives round the changed loop, in the opposite direction. It is used to find the error caused by inserting an ammeter's resistance into a branch.

```example Compensation theorem
:::given
The divider above: $V_{Th} = 9$ V, $R_{Th} = 3\ \Omega$, load 6 Ω carrying 1 A. The load changes to 7.5 Ω.
:::find
The change in load current, by compensation, and a direct check.
:::idea A change of the load acts like a small extra battery against the old current. So one can find the change alone, without solving anew.
:::step $\Delta R$
$7.5 - 6 = 1.5\ \Omega$
:::step Compensation voltage $I\Delta R$
$1\times1.5 = 1.5$ V
:::step Current it drives round the new loop (sources off): $3 + 7.5$
$\Delta I = -1.5/10.5 = -0.143$ A
:::step Direct: new current
$9/(3 + 7.5) = 9/10.5 = 0.857$ A
:::answer
The current falls by 0.143 A, from 1 A to 0.857 A, by both routes ✓.
:::more **Instead of moving the table, push against it.** The change is described by one small source.

**Wrong turns**
- 1.5/9: the old total: the new resistance must be in the loop.
- Original source left on: only the compensation source works.
- +0.143: a larger resistance gives less current.

**What is it good for?** Large networks: one line changes, one wants to know what happens elsewhere, without solving all again. In measuring: "how much does the ammeter change the current?" An ammeter with 0.5 Ω in the 9 Ω loop: $\Delta I = -\dfrac{1\times0.5}{9.5} = -0.053$ A: −5.3%.

**Close relative: substitution theorem:** a branch may be replaced by a voltage source of its own voltage, or a current source of its own current: nothing else notices. The compensation theorem comes from it.

**In exams** it appears as a one-mark statement question: linear, bilateral networks; the change is found with all original sources switched off.
:::remember **ΔI = −I·ΔR ÷ (new total).**
```

## How the exam asks it

```remember
- Any linear network at two terminals: $V = V_{oc} - R_{Th}I$, a straight line fixed by two numbers.
- Thevenin: $V_{oc}$ in series with $Z_{Th}$. Norton: $I_{sc}$ in parallel with $Z_{Th}$. $V_{Th} = I_NZ_{Th}$.
- $Z_{Th}$: switch off independent sources and look in from the load terminals; or $V_{oc}/I_{sc}$; or a test source.
- AC: use complex impedances; $X < 0$ → R + C; $X > 0$ → R + L.
- Ideal voltage source: no Norton form; ideal current source: no Thevenin form.
- Substitution: a branch with known $V$ and $I$ can be replaced by a source of that $V$ (or $I$).
- Compensation voltage $= I\,\Delta R$, opposing the original current.
```

```watchout
- Remove the load before finding $V_{oc}$ and $Z_{Th}$.
- Never add impedance magnitudes; add complex numbers.
- "Switch off and combine" fails if the network has a dependent source (lesson 4).
```

**Typical GATE-style question:** A circuit gives 12 V on open circuit and 3 A on short circuit at its terminals. $R_{th}$ is (A) 36 Ω (B) 4 Ω (C) 0.25 Ω (D) 9 Ω. Answer: (B), $12/3$.
