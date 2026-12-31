## Why a medium line needs a new model

In topic 1 we saw that a 30 km, 33 kV line has a charging current of only about 2 A, so we could drop the capacitance. On a line of 100 to 250 km at 66 or 132 kV, the charging current is a few tens of amperes. That is no longer small next to a load current of a few hundred amperes, so we must keep it.

Once the capacitance is in, one thing changes at once: **the current is not the same at both ends any more.** The charging current leaves the wire on the way, so

$$I_S = I_R + I_C$$

where $I_C$ is the total charging current of the line.

## Where does the charging current really flow?

The capacitance is not at one spot. Every kilometre of the line is a small capacitor of its own, and each one takes a small charging current. So the current in the wire is largest at the sending end and falls little by little towards the receiving end.

![Charging current is drawn little by little along the whole line](fig:c-ps6-charging-spread)

Think of a long garden hose with tiny holes all along it. More water goes in at the tap than comes out at the nozzle, and the flow inside the hose falls bit by bit along its length.

Working with hundreds of tiny leaks is hard. For a medium line we use a simpler idea: **replace the many small leaks by one or two big ones** placed sensibly. Two sensible choices give the two standard models.

- **Nominal π:** put **half** the total capacitance at **each end**. Like carrying a long, evenly loaded plank on two shoulders, one at each end, each taking half the weight.
- **Nominal T:** put **all** the capacitance in the **middle**. Like carrying the same plank on one shoulder at its middle, its balance point.

Both choices are "balanced": the capacitance is placed symmetrically about the middle of the line, just as the real, spread-out capacitance is. That is why both work well for medium lengths.

```definition
For the whole line, per phase:
- $Z$ = total series impedance $= R + jX_L$ (Ω).
- $Y$ = total shunt admittance $= j\omega C$, where $C$ is the **whole** line's capacitance (S). (Admittance is 1/impedance: for a capacitor, $Y = j\omega C = j/X_C$.)
```

![Nominal π and nominal T models of a medium line](fig:c-ps6-pi-t)

## The nominal-π model, worked out step by step

We know the receiving end ($V_R$, $I_R$) and want the sending end ($V_S$, $I_S$). Walk from the receiving end back to the sending end, one branch at a time.

1. **Receiving-end capacitor.** It has $V_R$ across it, so it takes $\dfrac{Y}{2}V_R$.
2. **Current in $Z$.** Kirchhoff's current law at the receiving node: the current coming through $Z$ feeds the load and this capacitor. So $I_{Z} = I_R + \dfrac{Y}{2}V_R$.
3. **Sending voltage.** Add the drop in $Z$ to $V_R$:
$$V_S = V_R + Z\left(I_R + \frac{Y}{2}V_R\right) = \left(1 + \frac{YZ}{2}\right)V_R + Z\,I_R$$
4. **Sending-end capacitor.** It has $V_S$ across it, so it takes $\dfrac{Y}{2}V_S$.
5. **Sending current.** $I_S = I_Z + \dfrac{Y}{2}V_S$. Put in steps 2 and 3:
$$I_S = I_R + \frac{Y}{2}V_R + \frac{Y}{2}\left[\left(1 + \frac{YZ}{2}\right)V_R + Z I_R\right]$$
Collect the $V_R$ terms: $\dfrac{Y}{2} + \dfrac{Y}{2} + \dfrac{Y^2Z}{4} = Y\left(1 + \dfrac{YZ}{4}\right)$. Collect the $I_R$ terms: $1 + \dfrac{YZ}{2}$.

```formula
**Nominal π:**
$$V_S = \left(1 + \frac{YZ}{2}\right)V_R + Z\,I_R$$
$$I_S = Y\left(1 + \frac{YZ}{4}\right)V_R + \left(1 + \frac{YZ}{2}\right)I_R$$
```

The phasor diagram shows the same steps as arrows. The receiving-end charging current $I_{C1}$ is 90° ahead of $V_R$. Adding it to $I_R$ pulls the line current forward, so the current in $Z$ is **less lagging** than the load current. After that, the drops are added just as in the short line.

![Phasor diagram of the nominal π for a lagging load](fig:c-ps6-pi-phasor)

## The nominal-T model, worked out step by step

Now all the capacitance $Y$ sits at the middle node M, with $Z/2$ on each side. Again walk from the receiving end.

1. **Middle voltage.** The load current $I_R$ flows through the right-hand $Z/2$: $\;V_M = V_R + \dfrac{Z}{2}I_R$.
2. **Middle capacitor.** It takes $Y V_M$.
3. **Sending current.** It feeds the load and the capacitor: $\;I_S = I_R + YV_M = YV_R + \left(1 + \dfrac{YZ}{2}\right)I_R$.
4. **Sending voltage.** Add the drop in the left-hand $Z/2$, which carries $I_S$:
$$V_S = V_M + \frac{Z}{2}I_S = V_R + \frac{Z}{2}I_R + \frac{Z}{2}\left[YV_R + \left(1 + \frac{YZ}{2}\right)I_R\right]$$
Collect the $V_R$ terms: $1 + \dfrac{YZ}{2}$. Collect the $I_R$ terms: $\dfrac{Z}{2} + \dfrac{Z}{2} + \dfrac{YZ^2}{4} = Z\left(1 + \dfrac{YZ}{4}\right)$.

```formula
**Nominal T:**
$$V_S = \left(1 + \frac{YZ}{2}\right)V_R + Z\left(1 + \frac{YZ}{4}\right)I_R$$
$$I_S = Y\,V_R + \left(1 + \frac{YZ}{2}\right)I_R$$
```

Compare the two. The $(1 + YZ/2)$ terms are the same in both. The extra factor $(1 + YZ/4)$ goes with the current term $Z$ in the T, and with the admittance term $Y$ in the π. This is easy to see from the circuits: in the π, the full $Z$ is in one piece, so the "$Z$" term comes out clean; in the T, the full $Y$ is in one piece, so the "$Y$" term comes out clean.

## One pattern for every line: the ABCD constants

Look at all the results so far (short line, π, T). Each time:

- $V_S$ = (some number) × $V_R$ + (some number) × $I_R$
- $I_S$ = (some number) × $V_R$ + (some number) × $I_R$

This is no accident. A line is made only of $R$, $L$ and $C$, and these are **linear** parts: double the voltage and every current doubles. In a linear circuit, the outputs are always plain sums of the inputs, each multiplied by a fixed number. So we can describe **any** line, short, medium or long, by just four numbers, without caring what is inside the box.

![Any line seen from outside: a box with two terminals at each end](fig:c-ps6-two-port)

```formula
$$V_S = A\,V_R + B\,I_R$$
$$I_S = C\,V_R + D\,I_R$$
```

### What each constant means: two simple tests

To find what each constant is, do two imaginary tests at the receiving end. Each test makes one term vanish.

![The open test gives A and C; the short test gives B and D](fig:c-ps6-abcd-tests)

**Test 1: receiving end open** (no load, $I_R = 0$). The equations become $V_S = AV_R$ and $I_S = CV_R$. So:
- $A = V_S/V_R$ at no load. A ratio of two voltages, so **no unit**.
- $C = I_S/V_R$ at no load: the current the line draws per volt even with no load connected. A current over a voltage, so **siemens**. In plain words, $C$ tells you the line's charging current.

**Test 2: receiving end shorted** ($V_R = 0$). Now $V_S = BI_R$ and $I_S = DI_R$. So:
- $B = V_S/I_R$ with the end shorted: the impedance the source pushes current through. **Ohm**.
- $D = I_S/I_R$ with the end shorted: a ratio of two currents, so **no unit**.

```definition
**ABCD (transmission) constants** of a line:
- $A = \dfrac{V_S}{V_R}\Big|_{I_R = 0}$ (no unit). So the **no-load** receiving voltage is $V_{R0} = V_S/A$.
- $B = \dfrac{V_S}{I_R}\Big|_{V_R = 0}$ (ohm).
- $C = \dfrac{I_S}{V_R}\Big|_{I_R = 0}$ (siemens).
- $D = \dfrac{I_S}{I_R}\Big|_{V_R = 0}$ (no unit).
```

### Finding the short line's ABCD by the two tests

Do not memorise the short line's constants; get them from the tests in a few seconds.
- **Open the end.** No current flows, so no drop: $V_S = V_R$, giving $A = 1$. And no current at all: $I_S = 0$, giving $C = 0$.
- **Short the end.** The source drives current through $Z$ alone: $V_S = ZI_R$, giving $B = Z$. The same current flows everywhere: $I_S = I_R$, giving $D = 1$.

```formula
| Model | $A$ | $B$ | $C$ | $D$ |
|---|---|---|---|---|
| Short line | 1 | $Z$ | 0 | 1 |
| Nominal π | $1 + \dfrac{YZ}{2}$ | $Z$ | $Y\left(1 + \dfrac{YZ}{4}\right)$ | $1 + \dfrac{YZ}{2}$ |
| Nominal T | $1 + \dfrac{YZ}{2}$ | $Z\left(1 + \dfrac{YZ}{4}\right)$ | $Y$ | $1 + \dfrac{YZ}{2}$ |
| Long line (topic 3) | $\cosh\gamma l$ | $Z_c\sinh\gamma l$ | $\dfrac{\sinh\gamma l}{Z_c}$ | $\cosh\gamma l$ |
```

### Two checks every line passes: $AD - BC = 1$ and $A = D$

**$AD - BC = 1$ (reciprocity).** A line is made of $R$, $L$ and $C$ only. None of these is "one-way" (unlike a diode or a transistor). Such a network obeys the **reciprocity theorem**: if a source at one end gives a certain current at the other end, the same source moved to the other end gives the same current back at the first end. In ABCD language this always comes out as $AD - BC = 1$. It is a quick way to check your working.

**$A = D$ (symmetry).** The π and T circuits look the same from both ends. To see what that means, turn the equations around and solve for the receiving end (using $AD - BC = 1$):

$$V_R = D\,V_S - B\,I_S, \qquad I_R = -C\,V_S + A\,I_S$$

So if power is fed from the other end, $A$ and $D$ swap places. For a line that looks the same from both ends, swapping must change nothing, so $A = D$.

```example Check AD − BC for the nominal π
:::given
Nominal π: $A = D = 1 + \dfrac{YZ}{2}$, $B = Z$, $C = Y\left(1 + \dfrac{YZ}{4}\right)$.
:::find
$AD - BC$.
:::idea A line is a passive box that works alike from both ends.
:::step $AD = \left(1 + \dfrac{YZ}{2}\right)^2$
$1 + YZ + \dfrac{Y^2Z^2}{4}$
:::step $BC = Z\,Y\left(1 + \dfrac{YZ}{4}\right)$
$YZ + \dfrac{Y^2Z^2}{4}$
:::step Subtract
$1$
:::answer
$AD - BC = 1$ ✓. For the short line: $1\times1 - Z\times0 = 1$ ✓.
:::more **A bookkeeper's cross-check:** if it is not 1, there is an error somewhere.

**Wrong turns**
- C = Y: this is the nominal T's C; B then is Z(1 + YZ/4): π and T exchange their roles.
- AC − BD.

**When is it not 1?** Never for passive two-way networks (R, L, C, transformer, line). For amplifiers it is.

**Two uses in exams:** (1) one of four values missing: C = (AD − 1)/B; (2) test of a given option.

**A = D** means symmetrical: the same from both ends.

**Example with numbers:** A = D = 0.95, B = j100: C = (0.9025 − 1)/j100 = j9.75 × 10⁻⁴ S ✓ positive capacitive: another sense check: C of a line must be nearly +j.

**Units:** A, D none; B ohm; C siemens: a formula with wrong units falls out at once.
:::remember **AD − BC = 1: a check for every line.** Here also A = D.
```

### Networks in a row (cascade)

Often a line is joined to a transformer, or two lines are joined end to end. Each has its own ABCD. How do we get the ABCD of the whole chain?

![Two networks in a row: the output of one is the input of the next](fig:c-ps6-cascade)

Follow the power backwards from the load. Network 2 turns $(V_R, I_R)$ into the middle values $(V_M, I_M)$:
$$V_M = A_2V_R + B_2I_R, \qquad I_M = C_2V_R + D_2I_R$$
Network 1 then turns $(V_M, I_M)$ into $(V_S, I_S)$: $\;V_S = A_1V_M + B_1I_M$. Put the first pair in:
$$V_S = (A_1A_2 + B_1C_2)\,V_R + (A_1B_2 + B_1D_2)\,I_R$$

That is exactly how two matrices multiply (row of the first × column of the second). So:

```formula
$$\begin{bmatrix}A & B\\ C & D\end{bmatrix} = \begin{bmatrix}A_1 & B_1\\ C_1 & D_1\end{bmatrix}\begin{bmatrix}A_2 & B_2\\ C_2 & D_2\end{bmatrix}\qquad(\text{sending side first})$$
```

```example Two short lines in a row
:::given
Two short lines with impedances $Z_1$ and $Z_2$, joined end to end.
:::find
The ABCD of the pair.
:::idea In a row the matrices multiply, and out comes just the sum of the impedances.
:::step $A = A_1A_2 + B_1C_2 = 1\times1 + Z_1\times0$
$1$
:::step $B = A_1B_2 + B_1D_2 = 1\times Z_2 + Z_1\times1$
$Z_1 + Z_2$
:::step $C = C_1A_2 + D_1C_2 = 0 + 0$
$0$
:::step $D = C_1B_2 + D_1D_2 = 0 + 1$
$1$
:::answer
A short line of impedance $Z_1 + Z_2$, exactly as common sense says for two impedances in series ✓.
:::more **Two hoses joined:** one longer hose.

**Wrong turns**
- Matrices added.
- Multiplied element by element: B = Z₁Z₂.
- Order changed: here without effect, in general it matters: the sending side stands on the left.

**A less simple case:** line Z followed by a capacitor Y at the end: $\begin{bmatrix}1&Z\\0&1\end{bmatrix}\begin{bmatrix}1&0\\Y&1\end{bmatrix} = \begin{bmatrix}1 + YZ&Z\\Y&1\end{bmatrix}$; the other way round (capacitor first): D = 1 + YZ, A = 1. Compare ✓ order matters.

**From these two bricks** (series Z, shunt Y) everything is built: π = Y/2, Z, Y/2: multiply three: example 1's A ✓.

**Two equal lines in parallel:** A and D the same, B half, C double: also asked: check: AD − BC ✓.

**Two long lines in a row:** A = A₁A₂ + B₁C₂: not simply a product.
:::remember **Cascade: multiply ABCD.**
```

## Using A: the no-load voltage and regulation

At no load $I_R = 0$, so $V_S = A\,V_{R0}$ and the no-load receiving voltage is $V_{R0} = V_S/|A|$. This is the general way to find regulation for **any** line model:

```formula
$$\text{Regulation} = \frac{V_S/|A| - V_{R,\text{FL}}}{V_{R,\text{FL}}}\times100\%$$
For a short line $A = 1$, and this becomes $(V_S - V_R)/V_R$ from topic 1.
```

Notice something new: in a medium line $A = 1 + YZ/2$. With $Y$ positive-imaginary (capacitor) and $Z$ mostly positive-imaginary (inductor), the product $YZ$ is close to a **negative** real number, so $|A|$ is a little **less than 1**. Then $V_{R0} = V_S/|A|$ is **more** than $V_S$: at no load, the receiving voltage rises above the sending voltage. Keep this in mind; it is the Ferranti effect of topic 4.

```example Receiving voltage at no load (nominal π)
:::given
Nominal π: $Z = 100\angle80^\circ\ \Omega$ (take it as almost $j100$), each shunt branch $-j3300\ \Omega$. $V_S = 400$ kV, load removed.
:::find
$V_R$ at no load.
:::idea Empty, the line's own capacitance draws a leading current, and this pushes the far end up.
:::step Each shunt admittance $Y/2 = 1/(-j3300)$
$j\,3.03\times10^{-4}$ S
:::step $YZ/2 = (Y/2)\times Z = j3.03\times10^{-4}\times j100$
$-0.0303$ (since $j\times j = -1$)
:::step $A = 1 + YZ/2$
$1 - 0.0303 = 0.9697$
:::step $V_{R0} = V_S/A = 400/0.9697$
$412.5$ kV
:::answer
About 412 kV: **higher** than the sending voltage.
A second way, by plain circuit sense: at no load the circuit is just $j100$ in series with $-j3300$ (the receiving capacitor). By the potential divider, $V_R = 400\times\dfrac{3300}{3300 - 100} = 400\times1.03125 = 412.5$ kV ✓. The capacitor's voltage is bigger than the source's because the inductor and the capacitor partly cancel, leaving a smaller total impedance.
:::more **A swing pushed at the right moment** goes higher than the hand that pushes.

**Wrong turns**
- 400 × 0.9697 = 388.
- C taken as +j3300.
- Both capacitors in the divider: the sending one lies directly at the source and does not matter.

**Current at the sending end:** through Z: 400/√3 kV ÷ 3200 = 72 A, plus the first capacitor 70 A: together 142 A leading.

**What helps?** A shunt reactor at the far end with 3300 Ω: cancels the capacitor: V_R = 400 kV exactly: rating 400²/3300 = 48.5 MVAr.

**Why dangerous?** After a load rejection the voltage rises within milliseconds: arresters, transformers saturate.

**Rule without calculation:** rise ≈ X/(2X_C whole) in form ω²LC/2: 3%: grows with length squared.

**With frequency 52 Hz** after load rejection: 8% more rise.
:::remember **V_R0 = V_S/|A|; |A| below 1 → rise.**
```

```example Regulation from A
:::given
A medium line has $|A| = 0.96$. At full load $V_S = 138$ kV and $V_R = 132$ kV (line values).
:::find
Voltage regulation.
:::idea Regulation compares no load with full load at the **far** end.
:::step No-load receiving voltage $= V_S/|A| = 138/0.96$
$13800/96 = 143.75$ kV
:::step Rise when the load is removed
$143.75 - 132 = 11.75$ kV
:::step Divide by the full-load voltage
$11.75/132 = 0.089$
:::answer
About 8.9 %. Notice: using $(V_S - V_R)/V_R = 6/132 = 4.5\ \%$ would be wrong here, because at no load the receiving voltage is not $V_S$ but $V_S/A$.
:::more **When the last guest leaves, the room gets bigger than it was at the start.**

**Wrong turns**
- 4.5%.
- 138 × 0.96 = 132.5: then regulation 0.4%.
- Divide by 138 or 143.75.

**In words:** two effects: 6 kV drop from the load disappears, and 5.75 kV Ferranti rise appears.

**For a short line** A = 1: both formulas agree: that is where the wrong habit comes from.

**In GATE** often with |A| and angle: only the size counts for the regulation.

**Can it be negative?** With leading load: V_R at full load higher than V_S/A.

**What are the allowed limits?** In the grid 400 kV may be between 380 and 420: ±5%; at 132 kV +10% −10%: 143.75 kV is just inside 145.

**Tap changers and reactors** keep the real change smaller than this number.
:::remember **(V_S/|A| − V_R)/V_R.**
```

## Efficiency of a medium line

Efficiency is still power received ÷ power sent, $\eta = P_R/P_S$. Now $P_S$ is worked out from the sending-end values, $P_S = 3V_SI_S\cos\phi_S$ (per-phase $V_S$, $I_S$). A capacitor itself uses no real power, but the **charging current flows through the line resistance** and heats it. So the loss is a little different from $3I_R^2R$, and the safe way is always $P_S - P_R$.

## How big is the charging current?

```example Charging current and charging VAR
:::given
132 kV, 3-phase, 100 km line; capacitance 0.01 µF/km per phase; 50 Hz.
:::find
Charging current per phase, and the reactive power the line makes (whole capacitance taken at full voltage, a rough value).
:::idea The line makes reactive power like a big capacitor.
:::step Total $C$
$0.01\times100 = 1\ \mu\text{F}$
:::step $X_C = 1/(2\pi fC) = 1/(314\times10^{-6})$
$3183\ \Omega$
:::step Phase voltage $= 132/\sqrt3$
$76.2$ kV
:::step $I_C = 76200/3183$
$23.9$ A
:::step Charging VAR $= 3\times V_{ph}\times I_C = 3\times76.2\text{ kV}\times23.9$ A
$5.5$ MVAr
:::answer
About 24 A per phase, and the line makes about 5.5 MVAr all by itself, even at no load. It grows with **voltage** (both $V$ and $I_C$ rise) and with **length**. Topic 4 builds on this VAR.
:::more **A line is a very long, thin capacitor:** wire above earth.

**Wrong turns**
- 132 kV in I_C: 41 A.
- Q = V_ph²/X_C for all three phases: one third: 1.8.
- MVAr = V_L²/X_C = 132²/3183 = 5.47 ✓ already three-phase.

**Compared with the load:** SIL of 132 kV about 44 MW: the charging power is 12% of it.

**Per km:** 0.055 MVAr; 220 kV: 0.15; 400 kV: 0.5 to 0.6; 765 kV: 2.3: with V².

**At full load** the line's coils take 3I²X: with 200 A and 40 Ω: 4.8 MVAr: nearly equal: near SIL ✓.

**Who feels it?** At night the generators must take up these VArs (under-excited): near their stability limit: so reactors.

**Switching off an empty line:** the breaker must cut 24 A capacitive: small but dangerous (restrikes): a special test for breakers.
:::remember **Q = V²ωC (V line, C per phase).**
```

## How the exam asks it

```remember
- Medium line: capacitance lumped. Nominal π = half $Y$ at each end; nominal T = all $Y$ in the middle.
- With capacitance, $I_S \ne I_R$: $I_S = I_R + I_C$.
- $V_S = AV_R + BI_R$, $I_S = CV_R + DI_R$. $A$, $D$ no unit; $B$ ohm; $C$ siemens.
- Open test ($I_R = 0$) gives $A$, $C$; short test ($V_R = 0$) gives $B$, $D$.
- Short line: $A = D = 1$, $B = Z$, $C = 0$.
- Nominal π: $B = Z$ exactly. Nominal T: $C = Y$ exactly. Both: $A = D = 1 + YZ/2$.
- Every line: $AD - BC = 1$ (reciprocal). Symmetrical line: $A = D$.
- Cascade: multiply the matrices, sending side first.
- No-load receiving voltage $= V_S/|A|$; with capacitance $|A| < 1$, so it is above $V_S$.
```

```watchout
- In nominal π, $B = Z$; in nominal T, $C = Y$. Do not swap them.
- For a medium or long line, regulation uses $V_S/|A|$, not $V_S$, as the no-load voltage.
- $Y$ in these formulas is the **whole** line's admittance; each π branch has only $Y/2$.
```

**Typical GATE-style question:** *"For a short transmission line, the ABCD constants are…"* Open the end: $A = 1$, $C = 0$. Short the end: $B = Z$, $D = 1$.
