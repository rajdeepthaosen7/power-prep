## Why a black box?

Think of a mobile charger, an amplifier in a music system, a filter in a radio, or a 100 km power line. Each one has a pair of wires where power goes **in** and a pair of wires where power comes **out**. Inside, there may be dozens of parts.

Very often we do not care what is inside. We only want to know: *if I put this voltage and current in at one end, what voltage and current come out at the other end?* A shopkeeper treats a water pump the same way. He does not open it. He only needs to know: this much water pressure in, this much flow out.

So we close the lid, call the circuit a **black box**, and describe it only by what we can measure at its two pairs of terminals. This idea is the **two-port network**. Its great use: once we know the box by a few numbers, we can join boxes together, put a source on one end and a load on the other, and find everything **without ever opening the box again**.

## Ports and the sign rules

A **port** is a pair of terminals where the current that goes in at one terminal comes out at the other. A wall socket is a port: the current that goes in by one pin returns by the other pin. This "same current in and out" is called the **port condition**.

A two-port has an input port (port 1) and an output port (port 2). At each port we measure one voltage and one current, so there are **four quantities**:

```definition
**Two-port network:** a linear box (made of R, L, C, coupled coils and dependent sources, with **no independent source** inside) seen through two ports.
- $V_1$, $I_1$: voltage (V) and current (A) at port 1, the input.
- $V_2$, $I_2$: voltage (V) and current (A) at port 2, the output.
- **Sign rule:** each voltage is + at the top terminal. **Both currents are counted as flowing INTO the box** at the + terminal.
```

![The two-port conventions: both currents flow into the box](fig:ec10-box)

The rule "both currents into the box" looks strange at first. In real use, current goes into port 1 and comes **out** of port 2 into the load. With our rule, that real output current is $-I_2$. We keep the rule anyway because it treats both ports alike. Then the equations look the same from either side, and the symmetry rules later come out neat. Just remember: **a current that really comes out of port 2 gives a negative $I_2$.**

## Four quantities, two equations

Why can four quantities be tied together by just two equations? Because the box is **linear**: double every input and every output doubles. In a linear circuit, any quantity is a plain sum of the "cause" quantities, each multiplied by a fixed number. So if we choose any **two** of the four as causes (inputs), the other two come out as

(output) = (number) × (cause 1) + (number) × (cause 2).

Two equations, four fixed numbers. These four numbers are the **parameters** of the box. The number of ways to pick 2 causes out of 4 quantities is 6, so there are six parameter sets. Four of them are used all the time:

| Set | Causes (inputs) | Outputs | Used for |
|---|---|---|---|
| **Z** (impedance) | $I_1$, $I_2$ | $V_1$, $V_2$ | passive networks, filters, series joins |
| **Y** (admittance) | $V_1$, $V_2$ | $I_1$, $I_2$ | passive networks, filters, parallel joins |
| **h** (hybrid) | $I_1$, $V_2$ | $V_1$, $I_2$ | **transistors** ($h_{ie}$, $h_{fe}$, …) |
| **ABCD** (transmission) | $V_2$, $-I_2$ | $V_1$, $I_1$ | **power lines**, filters in a chain |

The other two are the **g** parameters (the reverse of h) and the inverse transmission parameters (the reverse of ABCD). They are rarely asked.

Why must there be no **independent** source inside? Because then even with all causes zero, some voltage would still appear, and the equation would need an extra constant term. The plain "number × cause" form would break. A **dependent** source is allowed: it is itself proportional to some voltage or current in the circuit, so it stays linear.

## Z parameters (open-circuit impedance parameters)

Take the two currents as causes and write the voltages:

```formula
$$V_1 = Z_{11}I_1 + Z_{12}I_2$$
$$V_2 = Z_{21}I_1 + Z_{22}I_2$$
In matrix form $\begin{bmatrix}V_1\\V_2\end{bmatrix} = \begin{bmatrix}Z_{11} & Z_{12}\\ Z_{21} & Z_{22}\end{bmatrix}\begin{bmatrix}I_1\\I_2\end{bmatrix}$. Every Z parameter is in **ohm**.
```

**How to measure them.** Each equation has two terms. To find one number at a time, we make one current zero, so one term vanishes. A current is made zero by **opening** that port (nothing connected, so no current can flow). That is why they are called **open-circuit** parameters.

- **Port 2 open** ($I_2 = 0$), push $I_1$ into port 1. Then $V_1 = Z_{11}I_1$ and $V_2 = Z_{21}I_1$.
- **Port 1 open** ($I_1 = 0$), push $I_2$ into port 2. Then $V_1 = Z_{12}I_2$ and $V_2 = Z_{22}I_2$.

```definition
- $Z_{11} = \dfrac{V_1}{I_1}\Big|_{I_2=0}$: **input (driving-point) impedance** with the output open (Ω).
- $Z_{21} = \dfrac{V_2}{I_1}\Big|_{I_2=0}$: **forward transfer impedance**: volts produced at port 2 for each ampere pushed into port 1 (Ω).
- $Z_{12} = \dfrac{V_1}{I_2}\Big|_{I_1=0}$: **reverse transfer impedance** (Ω).
- $Z_{22} = \dfrac{V_2}{I_2}\Big|_{I_1=0}$: **output impedance** with the input open (Ω).
```

### Z parameters of a T network

The **T network** has two series arms $Z_a$ (input side) and $Z_b$ (output side) on the top wire, and one shunt arm $Z_c$ from the middle to the common bottom wire. The **π network** has one series arm and two shunt arms. Both appear again and again.

![The T network and the π network](fig:ec10-t-pi)

Do the two open tests on the T, one at a time.

![Open-circuit tests on a T network: the current flows only where it can](fig:ec10-z-tests)

**Test (a): port 2 open.** No current can enter port 2, so **no current flows in $Z_b$**. All of $I_1$ goes through $Z_a$ and then down $Z_c$. So the input sees $Z_a$ and $Z_c$ in series: $Z_{11} = Z_a + Z_c$. The voltage at port 2 is the voltage across $Z_c$ (there is no drop in $Z_b$, since it carries no current): $V_2 = Z_cI_1$, so $Z_{21} = Z_c$.

**Test (b): port 1 open.** Now $Z_a$ carries no current. $I_2$ goes through $Z_b$ and down $Z_c$: $Z_{22} = Z_b + Z_c$, and $V_1$ is the drop on $Z_c$: $Z_{12} = Z_c$.

```formula
**T network:** $\;Z_{11} = Z_a + Z_c,\quad Z_{22} = Z_b + Z_c,\quad Z_{12} = Z_{21} = Z_c$
```

The T and the Z matrix fit each other perfectly: the shared arm $Z_c$ is the "transfer" part, and each series arm adds only to its own side.

```example Z parameters of a T network
:::given
T network: input series arm $\given{10\ \Omega}$, shunt arm $\given{50\ \Omega}$, output series arm $\given{5\ \Omega}$.
:::find
$\find{Z_{11}}$, $\find{Z_{12}}$, $\find{Z_{21}}$, $\find{Z_{22}}$.
:::idea Z parameters are found with ports left **open**. Send a current in at one side and ask what voltage appears on each side.
:::step $Z_{11}$: output open, so the input sees the 10 Ω and the 50 Ω in series
$Z_{11} = 10 + 50 = 60\ \Omega$
:::step $Z_{21}$: output open, $V_2$ = drop on the 50 Ω shunt (no drop on the 5 Ω, it carries no current)
$V_2 = 50\times I_1$, so $Z_{21} = 50\ \Omega$
:::step $Z_{22}$: input open, so port 2 sees the 5 Ω and the 50 Ω in series
$Z_{22} = 5 + 50 = 55\ \Omega$
:::step $Z_{12}$: input open, $V_1$ = drop on the 50 Ω shunt
$V_1 = 50\times I_2$, so $Z_{12} = 50\ \Omega$
:::answer
$\ans{Z_{11} = 60\ \Omega,\ Z_{12} = Z_{21} = 50\ \Omega,\ Z_{22} = 55\ \Omega}$.
Sense check: $Z_{12} = Z_{21}$, as it must be for a network of plain resistors (see reciprocity below). The common trap is $Z_{12} = 55$: adding the output arm, which carries no current when the output is open.
:::more **A box with two doors:** knock at one door and listen at both.

**Wrong turns**
- Z₁₂ = 55 or 60: an arm without current has no drop.
- Z₁₁ = 10 + 50 ∥ 5 = 14.5: port 2 shorted instead of open.
- Z₂₂ = 15: 10 and 5 in line.

**At first sight:** T: the shunt arm is Z₁₂; what is left over at each side is the series arm ✓. Backward too: given Z = [60, 50; 50, 55]: T with 10, 50, 5 in three seconds.

**What may be negative?** Z₁₁ − Z₁₂ < 0 is possible in ac or with sources: then no T of plain resistors exists.

**A test by numbers:** I₁ = 1 A, I₂ = 0: V₁ = 60 V, V₂ = 50 V ✓. Both currents 1 A: V₁ = 110, V₂ = 105.

**Change one thing:** shunt arm taken away (∞): Z does not exist: current could not enter at an open port 2. Series arms taken away: all four = 50.

**Names:** Z₁₁ driving point, Z₂₁ transfer. "Open-circuit parameters".
:::remember **T network: Z₁₁ = left + middle, Z₂₂ = right + middle, Z₁₂ = middle.**
```

### Z parameters of a π network

In the π, call the shunt arms $Z_A$ (at port 1) and $Z_B$ (at port 2), and the series arm $Z_C$. With port 2 open, $I_1$ splits two ways: down $Z_A$, or along $Z_C$ and down $Z_B$. So the input sees $Z_A$ in parallel with $(Z_C + Z_B)$. The part of $I_1$ that takes the second path is $I_1\dfrac{Z_A}{Z_A + Z_B + Z_C}$ (current divider), and it makes $V_2$ across $Z_B$.

```formula
**π network** (with $\Sigma = Z_A + Z_B + Z_C$):
$$Z_{11} = \frac{Z_A(Z_B + Z_C)}{\Sigma},\qquad Z_{22} = \frac{Z_B(Z_A + Z_C)}{\Sigma},\qquad Z_{12} = Z_{21} = \frac{Z_AZ_B}{\Sigma}$$
```

```example Z parameters of a π network
:::given
π network: shunt $\given{10\ \Omega}$ at port 1, series $\given{5\ \Omega}$, shunt $\given{20\ \Omega}$ at port 2.
:::find
The Z parameters.
:::idea The same two tests. With port 2 open, the current splits into the first arm and the long way round.
:::step Total of the three arms
$\Sigma = 10 + 5 + 20 = 35\ \Omega$
:::step $Z_{11}$: 10 Ω in parallel with $(5 + 20)$
$\dfrac{10\times25}{35} = \dfrac{250}{35} = 7.14\ \Omega$
:::step Port 2 open: share of $I_1$ in the 25 Ω path $= I_1\times\dfrac{10}{35}$
$0.286\,I_1$
:::step $V_2$ = that current × 20 Ω
$0.286\times20 = 5.71$, so $Z_{21} = 5.71\ \Omega$
:::step $Z_{22}$: 20 Ω in parallel with $(5 + 10)$
$\dfrac{20\times15}{35} = \dfrac{300}{35} = 8.57\ \Omega$
:::answer
$\ans{Z_{11} = 7.14,\ Z_{12} = Z_{21} = 5.71,\ Z_{22} = 8.57\ \Omega}$.
Sense check: each of $Z_{11}$ and $Z_{22}$ is smaller than the shunt arm on its own side, as a parallel combination must be.
:::more **A canal with two ways:** water divides itself, and only what passes the far weir counts there.

**Wrong turns**
- Z₁₁ = 10 + 5 + 20.
- Z₂₁ = 7.14 · 20/35: divider wrong: V₂ = V₁ · 20/25 = 5.71 ✓: second way: voltage divider: shorter!
- Z₁₂ ≠ Z₂₁ after a slip: use reciprocity as the check.

**Symmetrical formulas** (shunts a, b; bridge c; Σ = sum): Z₁₁ = a(b + c)/Σ, Z₂₂ = b(a + c)/Σ, Z₁₂ = ab/Σ ✓: this is delta → star: the T has arms ac/Σ = 1.43, bc/Σ = 2.86 and ab/Σ = 5.71 ✓: 1.43 + 5.71 = 7.14.

**So:** convert to a T and read off: often the quickest for a π.

**Which parameters fit which shape?** T → Z by eye; π → Y by eye ✓; L-sections → ABCD.

**For the exam:** if the picture is a π and Z is asked: Y by eye, then invert (next lesson), or star.
:::remember **π by Z: Z₁₂ = product of the shunts ÷ sum of all.**
```

### A harder one: a bridged T

When a resistor bridges across the T, the open test still works. You just follow the current honestly.

```example Transfer impedance of a bridged T
:::given
From terminal 1 a $\given{6\ \Omega}$ goes to node N, and a $\given{2\ \Omega}$ goes from N to terminal 2. A $\given{4\ \Omega}$ goes from N to the bottom wire. A $\given{1\ \Omega}$ bridges terminal 1 to terminal 2 directly.
:::find
$\find{Z_{21}}$.
:::idea Follow the current. It has two ways to N, then all of it goes down the 4 Ω. Terminal 2 is not at N: the drop on the 2 Ω comes on top.
:::step Port 2 open: $I_1$ can reach N by the 6 Ω, or by the 1 Ω then the 2 Ω
path A $= 6\ \Omega$, path B $= 1 + 2 = 3\ \Omega$
:::step Current divider: share in path B $= I_1\times\dfrac{6}{6 + 3}$
$\dfrac{2}{3}I_1$
:::step All of $I_1$ then flows down the 4 Ω, so the voltage of N is
$V_N = 4\times I_1 = 4I_1$
:::step Terminal 2 is above N by the drop in the 2 Ω (current $\tfrac23 I_1$ flows from 2 to N)
$2\times\dfrac{2}{3}I_1 = \dfrac{4}{3}I_1$
:::step Add
$V_2 = 4I_1 + \dfrac43 I_1 = \dfrac{16}{3}I_1$
:::answer
$\ans{Z_{21} = 16/3 = 5.33\ \Omega}$. The trap: taking $V_2 = V_N$ (forgetting the drop in the 2 Ω) gives 4 Ω. Lesson 2 gets the same answer a second way, by adding Y matrices.
:::more **A shortcut over the roof:** part of the current arrives at terminal 2 before it goes down.

**Wrong turns**
- 4 Ω.
- Direction in the 2 Ω wrong: 4 − 4/3 = 2.67.
- Share 3/9 instead of 6/9: the larger current takes the path with **less** resistance ✓.

**Second way, delta → star:** the three resistors 6, 1, 2 form a triangle (1, 2, N): star arms: at 1: 6 · 1/9 = 0.667; at 2: 1 · 2/9 = 0.222; at N: 6 · 2/9 = 1.333. Then Z₂₁ = 1.333 + 4 = 5.33 ✓ in 30 seconds: the best way.

**All values:** Z₁₁ = 0.667 + 5.333 = 6 Ω; Z₂₂ = 5.56 Ω.

**Z₂₁ larger than the shunt arm:** possible because of the bridge.

**Where such networks occur:** bridged-T attenuators and notch filters (with R and C): the bridge can cancel the signal at one frequency: Z₂₁ = 0 ✓.
:::remember **V₂ is measured at the terminal, not at the inner node.**
```

**When Z does not exist.** Take a single impedance $Z$ in the top wire between the ports (bottom wire common). Open port 2: there is now no closed path at all, so $I_1 = 0$ whatever $V_1$ is. $Z_{11} = V_1/0$ is infinite. So a pure **series** element has **no Z parameters**.

## Y parameters (short-circuit admittance parameters)

Now take the two voltages as causes and write the currents:

```formula
$$I_1 = Y_{11}V_1 + Y_{12}V_2$$
$$I_2 = Y_{21}V_1 + Y_{22}V_2$$
Every Y parameter is in **siemens** (S), the unit of admittance (1 S = 1 A per V = 1/Ω).
```

To kill one term, we make a **voltage** zero. A voltage is made zero by **shorting** the port with a wire. So these are the **short-circuit** parameters:

```definition
- $Y_{11} = \dfrac{I_1}{V_1}\Big|_{V_2=0}$: input admittance with the output shorted (S).
- $Y_{21} = \dfrac{I_2}{V_1}\Big|_{V_2=0}$: forward transfer admittance (S).
- $Y_{12} = \dfrac{I_1}{V_2}\Big|_{V_1=0}$: reverse transfer admittance (S).
- $Y_{22} = \dfrac{I_2}{V_2}\Big|_{V_1=0}$: output admittance with the input shorted (S).
```

### Y parameters of a π network

Use admittances for the π: $Y_a$ (shunt at port 1), $Y_b$ (shunt at port 2) and $Y_c$ (series arm).

![Short-circuit tests on a π network: the short sends one shunt arm's voltage to zero](fig:ec10-y-tests)

**Test (a): port 2 shorted.** The right-hand node is tied to the bottom wire, so $Y_b$ has zero volts across it and carries nothing. Both $Y_a$ and $Y_c$ now have the full $V_1$ across them, so $I_1 = (Y_a + Y_c)V_1$: $\;Y_{11} = Y_a + Y_c$.

The current in $Y_c$ is $Y_cV_1$, flowing left to right. At the right-hand end it goes down the short and **out** of the box at port 2. But $I_2$ is counted **into** the box. So $I_2 = -Y_cV_1$, and $Y_{21} = -Y_c$. **The minus sign is just the sign rule**: the real current comes out.

**Test (b): port 1 shorted.** In the same way, $Y_{22} = Y_b + Y_c$ and $Y_{12} = -Y_c$.

```formula
**π network:** $\;Y_{11} = Y_a + Y_c,\quad Y_{22} = Y_b + Y_c,\quad Y_{12} = Y_{21} = -Y_c$
```

Notice the pattern: the π fits Y just as neatly as the T fits Z.

```example Y parameters of a π network
:::given
The same π: shunt $\given{10\ \Omega}$ at port 1, series $\given{5\ \Omega}$, shunt $\given{20\ \Omega}$ at port 2.
:::find
The Y parameters.
:::idea Y parameters are found with ports **shorted**. For a π they can be read off: what touches the port adds, what lies between gives a minus.
:::step Convert each arm to admittance: $1/10$, $1/5$, $1/20$
$Y_a = 0.1$ S, $Y_c = 0.2$ S, $Y_b = 0.05$ S
:::step $Y_{11} = Y_a + Y_c$
$0.1 + 0.2 = 0.3$ S
:::step $Y_{22} = Y_b + Y_c$
$0.05 + 0.2 = 0.25$ S
:::step $Y_{12} = Y_{21} = -Y_c$
$-0.2$ S
:::answer
$\ans{Y_{11} = 0.3,\ Y_{12} = Y_{21} = -0.2,\ Y_{22} = 0.25\ \text{S}}$.
Notice $Y_{11} = 0.3$ S while $1/Z_{11} = 1/7.14 = 0.14$ S. They are **not** reciprocals of each other, because they are measured with port 2 in different states (shorted for Y, open for Z).
:::more **With the other door locked by a short:** each branch at the door simply counts.

**Wrong turns**
- 1/0.1 and so on as resistances.
- +0.2.
- Y₁₁ = 0.1 + 0.2 + 0.05.
- Reciprocals of Z.

**Why minus?** V₁ = 1 V, port 2 shorted: 0.2 A flows through the bridge and **out** at port 2; I₂ is counted inward ✓.

**Like the bus matrix of a power grid:** Y_ii = sum at the bus, Y_ij = −y: the same rule ✓: the π network is the small Ybus.

**The 20 Ω and Y₁₁:** shorted: it does not matter ✓.

**Backward:** Y = [0.3, −0.2; −0.2, 0.25]: bridge 0.2, shunts 0.1 and 0.05: π drawn at once.

**Existence:** the series arm alone (shunts open): Y = 0.2[1, −1; −1, 1]: exists, but its determinant is 0: Z does not exist ✓ a favourite MCQ: "series element: which parameters do not exist?" Z.
:::remember **π: Y₁₁ = Y_a + Y_c, Y₁₂ = −Y_c.**
```

### Y parameters of a T network

The T is not as neat in Y, but the short test still works step by step.

```example Y parameters of the T network
:::given
The T from before: series $\given{10\ \Omega}$, shunt $\given{50\ \Omega}$, series $\given{5\ \Omega}$.
:::find
$\find{Y_{11}}$, $\find{Y_{21}}$, $\find{Y_{22}}$.
:::idea A T with the far end shorted: the last arm falls beside the middle one. So first the parallel pair, then the share of the current.
:::step Port 2 shorted: the 5 Ω now sits in parallel with the 50 Ω
$\dfrac{50\times5}{50 + 5} = \dfrac{250}{55} = 4.545\ \Omega$
:::step Input sees 10 Ω in series with that
$10 + 4.545 = 14.545\ \Omega$
:::step $Y_{11} = 1/14.545$
$0.06875$ S
:::step Share of $I_1$ that goes through the 5 Ω into the short $= I_1\times\dfrac{50}{55}$
$0.909\,I_1$
:::step It comes out of port 2, so $I_2 = -0.909\,I_1 = -0.909\times0.06875\,V_1$
$I_2 = -0.0625\,V_1$, so $Y_{21} = -0.0625$ S
:::step Port 1 shorted: port 2 sees 5 Ω + (10 Ω parallel 50 Ω)
$5 + \dfrac{10\times50}{60} = 5 + 8.33 = 13.33\ \Omega$
:::step $Y_{22} = 1/13.33$
$0.075$ S
:::answer
$\ans{Y_{11} = 0.06875,\ Y_{12} = Y_{21} = -0.0625,\ Y_{22} = 0.075\ \text{S}}$.
Again $Y_{11} \ne 1/Z_{11}$ ($1/60 = 0.0167$). Lesson 2 shows that the whole Y matrix is the matrix inverse of the whole Z matrix.
:::more **A road that forks behind the first bridge:** 10 of 11 cars take the short way.

**Wrong turns**
- 1/60.
- 5/55 instead of 50/55: share turned round.
- Sign of Y₂₁.
- 10 + 5 = 15 for the 50 Ω forgotten.

**Test:** V₁ = 14.545 V: I₁ = 1 A, I₂ = −0.909 A ✓.

**In one formula (T: a, b, shunt c; Δ = ab + bc + ca = 800):** Y₁₁ = (b + c)/Δ, Y₂₂ = (a + c)/Δ, Y₁₂ = −c/Δ ✓: 55/800, 60/800, 50/800. Same Δ as in star-delta.

**The equivalent π:** bridge 800/50 = 16 Ω, shunts 160 and 80 ✓ (last example of lesson 2).

**Which test for what?** Open: Z; short: Y; mixed: h; output only: ABCD ✓ one line for the whole topic.

**Reciprocity check:** Y₂₂ way: share of I₂ into the 10 Ω: 50/60 · 0.075 = 0.0625 ✓.
:::remember **Y₁₁ is not 1/Z₁₁: one is shorted, the other open.**
```

**When Y does not exist.** Take a single impedance $Z$ connected **across** the line (shunt), with plain wires running from port 1 to port 2. Short port 2: that short also shorts port 1, so $V_1$ must be 0 whatever current flows. $Y_{11} = I_1/0$ is infinite. So a pure **shunt** element has **no Y parameters**. (Its Z parameters are all equal to $Z$.)

## h parameters (hybrid parameters)

Now take $I_1$ and $V_2$ as causes:

```formula
$$V_1 = h_{11}I_1 + h_{12}V_2$$
$$I_2 = h_{21}I_1 + h_{22}V_2$$
```

They are called **hybrid** (mixed) because the four numbers have different kinds of unit. The tests are mixed too: to kill the $V_2$ term we **short port 2**; to kill the $I_1$ term we **open port 1**.

```definition
- $h_{11} = \dfrac{V_1}{I_1}\Big|_{V_2=0}$: **input impedance** with the output shorted (Ω).
- $h_{21} = \dfrac{I_2}{I_1}\Big|_{V_2=0}$: **forward current gain** (no unit).
- $h_{12} = \dfrac{V_1}{V_2}\Big|_{I_1=0}$: **reverse voltage gain** (no unit).
- $h_{22} = \dfrac{I_2}{V_2}\Big|_{I_1=0}$: **output admittance** with the input open (S).
```

**Why transistors use h.** A transistor's input (base) behaves like a small resistance, and its output (collector) behaves like a current source with a large resistance across it. The natural way to test it is: short the output to find the current gain, and open the input to see what leaks back. Those are exactly the h tests. So a transistor datasheet gives $h_{ie}$ (input impedance, the $h_{11}$), $h_{fe}$ (forward current gain $\beta$, the $h_{21}$), $h_{re}$ and $h_{oe}$, where the "e" means common emitter.

```example h parameters of the T network
:::given
The T: series $\given{10\ \Omega}$, shunt $\given{50\ \Omega}$, series $\given{5\ \Omega}$.
:::find
$\find{h_{11}}$, $\find{h_{21}}$, $\find{h_{12}}$, $\find{h_{22}}$.
:::idea h is a mixture: short the output for h₁₁ and h₂₁, open the input for h₁₂ and h₂₂.
:::step Short port 2. The input sees 10 Ω + (50 parallel 5), found above
$h_{11} = 14.545\ \Omega$
:::step Same test: the current into the short is $\dfrac{50}{55}I_1$, and it comes out of port 2
$I_2 = -\dfrac{50}{55}I_1$, so $h_{21} = -0.909$
:::step Open port 1, apply $V_2$: current flows through 5 Ω and 50 Ω in series; $V_1$ is the voltage on the 50 Ω
$V_1 = V_2\times\dfrac{50}{55}$, so $h_{12} = 0.909$
:::step Same test: $I_2 = V_2/(5 + 50)$
$h_{22} = \dfrac{1}{55} = 0.0182$ S
:::answer
$\ans{h_{11} = 14.55\ \Omega,\ h_{12} = 0.909,\ h_{21} = -0.909,\ h_{22} = 0.0182\ \text{S}}$.
Sense check: $h_{12} = -h_{21}$. That is the reciprocity rule for h (proved below).
:::more **A mixed recipe:** half open test, half short test.

**Wrong turns**
- h₂₁ positive: current out of port 2.
- h₁₁ = 60.
- h₂₂ = 55: it is a conductance.
- h₁₂ = 55/50.

**The equations:** V₁ = h₁₁I₁ + h₁₂V₂; I₂ = h₂₁I₁ + h₂₂V₂: read from them which quantity is set to zero ✓ no need to learn the tests by heart.

**Why for transistors?** Input: low resistance: best measured with short output; output: high resistance: with open input. h_ie, h_re, h_fe, h_oe: for a common emitter stage 1 kΩ, 10⁻⁴, 100, 20 µS: h_fe = β ✓.

**Here h₂₁ = −0.909,** in a transistor +100: gain: not reciprocal.

**For an ideal transformer:** h₁₁ = 0, h₁₂ = 1/n, h₂₁ = −1/n, h₂₂ = 0: h exists although Z and Y do not ✓ MCQ.

**Inverse:** g parameters.
:::remember **h₁₁ in Ω, h₂₂ in S, the other two plain numbers.**
```

A **dependent source** inside the box changes the answers, often in a surprising way. Always include it in the KCL.

```example Input impedance with a dependent source
:::given
From port 1 a $\given{1\ \Omega}$ carries $I_1$ to node X. From X, a $\given{2\ \Omega}$ goes down to the bottom wire, and another $\given{2\ \Omega}$ goes to port 2. A dependent current source of value $\given{0.5\,I_1}$ sits across this last 2 Ω, pushing current from X towards port 2.
:::find
$\find{h_{11}}$.
:::idea Short the output, then ordinary KCL at X. The controlled source takes away half of the current, so less is left to make a voltage.
:::step Short port 2 ($V_2 = 0$). Now both 2 Ω resistors go from X to 0 V. KCL at X: current in = current out
$I_1 = \dfrac{V_X}{2} + \dfrac{V_X}{2} + 0.5I_1$
:::step Collect
$I_1 - 0.5I_1 = V_X$, so $V_X = 0.5\,I_1$
:::step Walk from port 1: add the drop in the 1 Ω
$V_1 = 1\times I_1 + 0.5I_1 = 1.5\,I_1$
:::answer
$\ans{h_{11} = 1.5\ \Omega}$. Without the source it would be $1 + (2\parallel2) = 2\ \Omega$. The source carries away half of $I_1$ by itself, so the resistors pass less current and the input looks smaller. A dependent source can make an input impedance smaller than the series resistor alone, even zero or negative.
:::more **A thief at the crossing:** he takes half of the current away before it can press on the resistors.

**Wrong turns**
- 2 Ω: source ignored.
- Source set to zero, "as in Thevenin": only independent ones.
- 0.5I₁ against the arrow: V_X = 1.5I₁: 2.5 Ω.

**With another gain k:** V_X = (1 − k)I₁; h₁₁ = 1 + (1 − k): k = 2: 0; k = 3: −1 Ω: negative: oscillator ✓.

**h₂₁ too:** current out of port 2: V_X/2 + 0.5I₁ = 0.25 + 0.5 = 0.75: h₂₁ = −0.75.

**Method with dependent sources:** feed I₁ = 1 A, call the unknown node X, one KCL ✓. Never use series/parallel formulas across the source.

**Miller's thought:** a source tied to the input current changes the look of the input: that is how feedback makes amplifiers with 0.1 Ω or 10 MΩ input.

**Time:** 1.5 minutes: a typical 2-mark NAT.
:::remember **Controlled source: keep it in, follow the current.**
```

**g parameters** are the h set turned around: causes $V_1$ and $I_2$, so $I_1 = g_{11}V_1 + g_{12}I_2$ and $V_2 = g_{21}V_1 + g_{22}I_2$. The g matrix is the inverse of the h matrix. They suit an amplifier driven by a voltage, but exams rarely ask them.

## ABCD parameters (transmission parameters)

Power engineers think in one direction: from the sending end (port 1) to the receiving end (port 2). They want the **input** in terms of the **output**:

```formula
$$V_1 = A\,V_2 + B\,(-I_2)$$
$$I_1 = C\,V_2 + D\,(-I_2)$$
```

Why $-I_2$? Because $-I_2$ is the current that really **leaves** port 2 and goes into the load. When two boxes are joined in a chain, the current leaving box 1 is exactly the current entering box 2. Writing the equations with $-I_2$ makes this hand-over clean, so the matrices simply multiply (lesson 2).

The tests are both at **port 2**:

```definition
- **Port 2 open** ($I_2 = 0$): $\;A = \dfrac{V_1}{V_2}$ (no unit), $\;C = \dfrac{I_1}{V_2}$ (S).
- **Port 2 shorted** ($V_2 = 0$): $\;B = \dfrac{V_1}{-I_2}$ (Ω), $\;D = \dfrac{I_1}{-I_2}$ (no unit).
- $A$ is the reverse voltage ratio, $D$ the reverse current ratio, $B$ a transfer impedance and $C$ a transfer admittance.
```

A quick way to remember the units: $B$ multiplies a current to give a voltage, so it is an impedance. $C$ multiplies a voltage to give a current, so it is an admittance.

```example ABCD of the T network
:::given
The T: series $\given{10\ \Omega}$, shunt $\given{50\ \Omega}$, series $\given{5\ \Omega}$.
:::find
$\find{A, B, C, D}$.
:::idea ABCD says what is needed at the **sending** end for something at the receiving end. Open end: A and C. Shorted end: B and D.
:::step Port 2 open: $I_1$ flows through 10 Ω and 50 Ω; $V_2$ is the drop on the 50 Ω
$V_1 = 60I_1$ and $V_2 = 50I_1$
:::step $A = V_1/V_2 = 60/50$
$1.2$
:::step $C = I_1/V_2 = 1/50$
$0.02$ S
:::step Port 2 shorted: $V_1 = 14.545\,I_1$ and $-I_2 = \dfrac{50}{55}I_1 = 0.909\,I_1$ (found above). $B = V_1/(-I_2)$
$B = \dfrac{14.545}{0.909} = 16\ \Omega$
:::step $D = I_1/(-I_2) = 1/0.909$
$1.1$
:::answer
$\ans{A = 1.2,\ B = 16\ \Omega,\ C = 0.02\ \text{S},\ D = 1.1}$.
Check: $AD - BC = 1.2\times1.1 - 16\times0.02 = 1.32 - 0.32 = 1$ ✓ (reciprocal). $A \ne D$, so not symmetric, as expected with unequal 10 Ω and 5 Ω arms.
:::more **What must I send so that one unit arrives?**

**Wrong turns**
- A = V₂/V₁ = 0.833.
- B = V₁/I₂ with minus sign: −16.
- D = A.
- C in Ω.

**By multiplying:** [1 10; 0 1][1 0; 0.02 1][1 5; 0 1] = [1.2 10; 0.02 1][1 5; 0 1] = [1.2, 16; 0.02, 1.1] ✓ second way: no tests needed.

**Meaning in words**

| | |
|---|---|
| A = 1.2 | 20% more voltage must be sent at no load |
| B = 16 Ω | volts per ampere into a short |
| C = 0.02 S | amperes needed for 1 V at the open end |
| D = 1.1 | 10% more current must be sent |

**Transmission lines:** A = D = 0.96∠1°, B = 80∠80° Ω, C = j10⁻³ S: the same box ✓.

**Check AD − BC = 1** finds almost each slip: always do it.
:::remember **T: AD − BC = 1 is the check.**
```

Doing the same tests with letters gives the general results. For the π, the series arm is in one piece, so $B$ comes out as just that arm; for the T, the shunt arm is in one piece, so $C$ comes out as just that arm.

```formula
| Network | $A$ | $B$ | $C$ | $D$ |
|---|---|---|---|---|
| Series element $Z$ alone | 1 | $Z$ | 0 | 1 |
| Shunt element $Y$ alone | 1 | 0 | $Y$ | 1 |
| T ($Z_a$, $Z_c$ shunt, $Z_b$) | $1 + \dfrac{Z_a}{Z_c}$ | $Z_a + Z_b + \dfrac{Z_aZ_b}{Z_c}$ | $\dfrac{1}{Z_c}$ | $1 + \dfrac{Z_b}{Z_c}$ |
| π ($Y_a$, $Y_c$ series, $Y_b$) | $1 + \dfrac{Y_b}{Y_c}$ | $\dfrac{1}{Y_c}$ | $Y_a + Y_b + \dfrac{Y_aY_b}{Y_c}$ | $1 + \dfrac{Y_a}{Y_c}$ |
```

Check the T row with our numbers: $A = 1 + 10/50 = 1.2$ ✓, $B = 15 + 50/50 = 16$ ✓, $C = 1/50$ ✓, $D = 1 + 5/50 = 1.1$ ✓. And the π row with the 10, 5, 20 Ω π ($Y_a = 0.1$, $Y_c = 0.2$, $Y_b = 0.05$ S): $A = 1.25$, $B = 5\ \Omega$, $C = 0.175$ S, $D = 1.5$, and $AD - BC = 1.875 - 0.875 = 1$ ✓. Notice that ABCD exists for a series element **and** a shunt element, where Z or Y failed. That is one more reason power engineers like it.

## Which test for which set

Every parameter is found by the same trick: drive one port, and either **open** or **short** a port so that one term of an equation vanishes.

![The test for each parameter set: open kills a current, short kills a voltage](fig:ec10-tests-map)

```formula
| Set | Equations | How to find |
|---|---|---|
| **Z** (open-circuit impedance) | $V_1 = Z_{11}I_1 + Z_{12}I_2$, $V_2 = Z_{21}I_1 + Z_{22}I_2$ | open the other port ($I = 0$) |
| **Y** (short-circuit admittance) | $I_1 = Y_{11}V_1 + Y_{12}V_2$, $I_2 = Y_{21}V_1 + Y_{22}V_2$ | short the other port ($V = 0$) |
| **h** (hybrid) | $V_1 = h_{11}I_1 + h_{12}V_2$, $I_2 = h_{21}I_1 + h_{22}V_2$ | $h_{11}, h_{21}$: output shorted; $h_{12}, h_{22}$: input open |
| **ABCD** (transmission) | $V_1 = AV_2 - BI_2$, $I_1 = CV_2 - DI_2$ | $A, C$: output open; $B, D$: output shorted |

$Y = Z^{-1}$ (the matrix inverse, lesson 2).
```

## Reciprocity: does the box work the same both ways?

The **reciprocity theorem** (from the theorems chapter) says: in a network of R, L, C and coupled coils, with **no dependent sources**, if a source at place 1 gives a certain response at place 2, then the same source moved to place 2 gives the same response back at place 1. Think of a plain pipe: water pushed from the left end flows exactly as well as water pushed from the right end. A one-way valve (a diode, a transistor, a dependent source) breaks this.

Now translate the theorem into each parameter set.

![Reciprocity: swap the source and the meter, and the reading stays the same](fig:ec10-reciprocity)

**Z.** Push current $I$ into port 1 and read the open-circuit voltage at port 2: that reading is $Z_{21}I$. Swap: push $I$ into port 2 and read port 1: $Z_{12}I$. The theorem says the readings are equal, so $\mathbf{Z_{12} = Z_{21}}$.

**Y.** Put voltage $E$ on port 1 and short port 2: the current in the short is $Y_{21}E$. Swap: $E$ on port 2, port 1 shorted: $Y_{12}E$. Equal, so $\mathbf{Y_{12} = Y_{21}}$.

**ABCD.** Do the same short-circuit swap with the ABCD equations.
1. $E$ on port 1, port 2 shorted ($V_2 = 0$): the first equation gives $E = B(-I_2)$, so the current out into the short is $E/B$.
2. $E$ on port 2, port 1 shorted ($V_1 = 0$): the first equation gives $0 = AE - BI_2$, so $I_2 = AE/B$. The second gives $I_1 = CE - D\dfrac{AE}{B} = -\dfrac{(AD - BC)E}{B}$. The current out into the short at port 1 is $-I_1 = \dfrac{(AD - BC)E}{B}$.
3. Reciprocity says the two short-circuit currents are equal: $\dfrac{E}{B} = \dfrac{(AD - BC)E}{B}$, so $\mathbf{AD - BC = 1}$.

**h.** Write two of the h in terms of Z. With port 1 open ($I_1 = 0$), the Z equations give $V_1 = Z_{12}I_2$ and $V_2 = Z_{22}I_2$, so $h_{12} = V_1/V_2 = Z_{12}/Z_{22}$. With port 2 shorted ($V_2 = 0$), the second Z equation gives $0 = Z_{21}I_1 + Z_{22}I_2$, so $h_{21} = I_2/I_1 = -Z_{21}/Z_{22}$. If $Z_{12} = Z_{21}$, these differ only in sign: $\mathbf{h_{12} = -h_{21}}$. The minus sign has the same cause as before: the short-circuit current really comes out of port 2.

```example A box that is not reciprocal
:::given
A simple amplifier model: port 1 is a $\given{5\ \Omega}$ resistor to the bottom wire. Port 2 is a $\given{2\ \Omega}$ resistor in series with a dependent voltage source $\given{10\,I_1}$ (+ at the top).
:::find
The Z parameters, and whether the box is reciprocal.
:::idea Write down the two voltages directly and read off the factors. From left to right something goes over, from right to left nothing.
:::step Port 1 side: whatever happens at port 2, $V_1$ is just the drop on the 5 Ω
$V_1 = 5I_1 + 0\times I_2$
:::step Port 2 side: walk down through the 2 Ω and the source
$V_2 = 10I_1 + 2I_2$
:::step Read off
$Z_{11} = 5,\ Z_{12} = 0,\ Z_{21} = 10,\ Z_{22} = 2\ \Omega$
:::answer
$\ans{Z_{12} = 0 \ne Z_{21} = 10}$: **not reciprocal.** A signal at port 1 reaches port 2, but nothing at port 2 comes back to port 1. That is exactly what an amplifier is meant to do.
:::more **A one-way street:** you hear me, I do not hear you.

**Wrong turns**
- Z₂₁ = 2 · 10.
- Z₁₂ = 10: exchanged.
- "Has resistors, so reciprocal": the source spoils it.
- Z₁₁ = 15.

**Equation first:** V₁ = Z₁₁I₁ + Z₁₂I₂: just write what the picture says and compare ✓.

**With load 8 Ω:** V₂ = 10I₁ · 8/10 = 8I₁; input 5 Ω: voltage gain 8/5 = 1.6 ✓.

**Reciprocity in all sets**

| set | condition |
|---|---|
| Z | Z₁₂ = Z₂₁ |
| Y | Y₁₂ = Y₂₁ |
| h | h₁₂ = −h₂₁ |
| ABCD | AD − BC = 1 |

Here ABCD: A = 0.5, B = 1, C = 0.1, D = 0.2: AD − BC = 0 ✓ not 1. (General: AD − BC = Z₁₂/Z₂₁.)

**Which networks are reciprocal?** All of R, L, C, transformers; not: with dependent sources, gyrators, transistors.
:::remember **Z₁₂ ≠ Z₂₁: a one-way box (amplifier).**
```

## Symmetry: do the two ends look the same?

A network is **symmetrical** when you can swap port 1 and port 2 and nobody can tell from outside. A T with equal arms $Z_a = Z_b$, or a uniform power line, are examples. A symmetrical network of R, L and C is also reciprocal.

**Z.** Looking in at port 1 with port 2 open must look the same as looking in at port 2 with port 1 open: $\mathbf{Z_{11} = Z_{22}}$.

**Y.** Same idea with shorts: $\mathbf{Y_{11} = Y_{22}}$.

**ABCD.** Find the two open-circuit input impedances from the ABCD equations.
- Port 2 open ($I_2 = 0$): $V_1 = AV_2$ and $I_1 = CV_2$, so $Z_{11} = V_1/I_1 = A/C$.
- Port 1 open ($I_1 = 0$): the second equation gives $0 = CV_2 - DI_2$, so $V_2/I_2 = D/C = Z_{22}$.
- Symmetry needs $A/C = D/C$, so $\mathbf{A = D}$.

**h.** Write the other two h in terms of Z as well. Short port 2: from $0 = Z_{21}I_1 + Z_{22}I_2$ we get $I_2 = -\dfrac{Z_{21}}{Z_{22}}I_1$, and then $V_1 = Z_{11}I_1 + Z_{12}I_2 = \dfrac{Z_{11}Z_{22} - Z_{12}Z_{21}}{Z_{22}}I_1$, which is $h_{11}$. Open port 1: $V_2 = Z_{22}I_2$, so $h_{22} = 1/Z_{22}$. Now combine with $h_{12}$ and $h_{21}$ from above:
$$h_{11}h_{22} - h_{12}h_{21} = \frac{Z_{11}Z_{22} - Z_{12}Z_{21}}{Z_{22}^2} + \frac{Z_{12}Z_{21}}{Z_{22}^2} = \frac{Z_{11}}{Z_{22}}$$
This is 1 exactly when $Z_{11} = Z_{22}$. So the h test for symmetry is $\mathbf{h_{11}h_{22} - h_{12}h_{21} = 1}$. (Check with our unequal T: $Z_{11}/Z_{22} = 60/55 = 1.09$, not 1, so not symmetric.)

```example A symmetric T
:::given
A T with both series arms $\given{4\ \Omega}$ and shunt arm $\given{8\ \Omega}$.
:::find
ABCD, and check both conditions.
:::idea Two questions: is it the same seen from both ends? Does a signal pass equally both ways?
:::step $A = 1 + Z_a/Z_c = 1 + 4/8$
$1.5$
:::step $B = Z_a + Z_b + Z_aZ_b/Z_c = 4 + 4 + 16/8$
$10\ \Omega$
:::step $C = 1/Z_c = 1/8$
$0.125$ S
:::step $D = 1 + Z_b/Z_c = 1 + 4/8$
$1.5$
:::step $AD - BC = 1.5\times1.5 - 10\times0.125$
$2.25 - 1.25 = 1$
:::answer
$\ans{A = D = 1.5,\ B = 10\ \Omega,\ C = 0.125\ \text{S}}$: reciprocal ($AD - BC = 1$) ✓ and symmetric ($A = D$) ✓. In Z: $Z_{11} = Z_{22} = 12\ \Omega$, $Z_{12} = Z_{21} = 8\ \Omega$.
:::more **A person with equal face from both sides,** and a fair street: two different virtues.

**Wrong turns**
- "Symmetric, so reciprocal": not by definition; and reciprocal does not mean symmetric (the earlier T).
- B = 8 (4 + 4): the third part forgotten.
- C = 8.

**Symmetric in all sets:** Z₁₁ = Z₂₂; Y₁₁ = Y₂₂; A = D; h: Δh = 1 ✓.

**Characteristic impedance:** Z₀ = √(B/C) = √80 = 8.94 Ω: if one hangs 8.94 Ω on the end, the input also shows 8.94 ✓: test: 4 + 8 ∥ 12.94 = 4 + 4.944 = 8.944 ✓. A chain of such T's is an artificial line.

**Only three numbers are free** in a reciprocal box, only two in a symmetric one: so two measurements (open, short) are enough: Z_oc = 12, Z_sc = 6.67: Z₀ = √(12 · 6.67) = 8.94 ✓ this is how lines are measured.

**In each unit of the chain** the voltage falls by the factor A + √(BC) = 1.5 + 1.118 = 2.618.
:::remember **Symmetric A = D. Reciprocal AD − BC = 1.**
```

```remember
| Condition | Z | Y | h | ABCD |
|---|---|---|---|---|
| **Reciprocal** (R, L, C, transformers; no dependent sources) | $Z_{12} = Z_{21}$ | $Y_{12} = Y_{21}$ | $h_{12} = -h_{21}$ | $AD - BC = 1$ |
| **Symmetrical** (ports can be swapped) | $Z_{11} = Z_{22}$ | $Y_{11} = Y_{22}$ | $h_{11}h_{22} - h_{12}h_{21} = 1$ | $A = D$ |

A reciprocal network needs only **3** numbers (one pair is equal); a reciprocal **and** symmetrical one needs only **2**.
```

## How the exam asks it

```remember
- Z: open-circuit tests, ohm. Y: short-circuit tests, siemens. h: short port 2 for $h_{11}$, $h_{21}$; open port 1 for $h_{12}$, $h_{22}$. ABCD: open port 2 for $A$, $C$; short port 2 for $B$, $D$.
- T network: $z_{11} = Z_a + Z_c$, $z_{22} = Z_b + Z_c$, $z_{12} = z_{21} = Z_c$. π network: $y_{11} = Y_a + Y_c$, $y_{22} = Y_b + Y_c$, $y_{12} = y_{21} = -Y_c$.
- Reciprocal: $z_{12} = z_{21}$, $y_{12} = y_{21}$, $h_{12} = -h_{21}$, $AD - BC = 1$.
- Symmetric: $z_{11} = z_{22}$, $y_{11} = y_{22}$, $\Delta h = 1$, $A = D$.
- Uses: h for **transistors**; ABCD for **transmission lines** and chains; Z and Y for passive networks and filters.
- Series element alone: no Z. Shunt element alone: no Y. ABCD exists for both.
```

```watchout
- $Y_{11} \ne 1/Z_{11}$: one is measured with port 2 shorted, the other with port 2 open.
- In an open test, an arm that carries no current has no drop. Do not add the output arm into $Z_{21}$ of a T.
- $I_2$ is counted **into** the box, so a current that comes out of port 2 makes $Y_{21}$ and $h_{21}$ negative. ABCD uses $-I_2$ for this reason.
- A dependent source inside the box: include it in every KCL, and do not expect reciprocity.
```

**Typical GATE-style question:** For a reciprocal two-port, $AD - BC$ equals (A) 0 (B) 1 (C) −1 (D) $A + D$. Answer: (B), because a reciprocal box gives the same short-circuit current whichever end is driven.
