## A line both makes and uses reactive power

Every kilometre of a line has two parts that deal in reactive power (VAR), and they pull in opposite directions.

**The capacitance makes VAR.** Each km of line is a small capacitor with voltage $V$ across it. A capacitor takes a current $V\omega c$ that **leads** the voltage by 90°. Reactive power is voltage × that current:
$$Q_C = V\cdot V\omega c = V^2\omega c\ \ \text{per km}$$
This depends on the **voltage** only. It is there even at no load, as long as the line is switched on.

**The inductance uses VAR.** The line current $I$ flows through the inductance of each km, whose reactance is $\omega l$. The reactive power taken by a reactance is $I^2X$:
$$Q_L = I^2\omega l\ \ \text{per km}$$
This depends on the **current**, so it grows with the load.

So at light load the line makes more VAR than it uses (surplus), and at heavy load it uses more than it makes (shortage). Somewhere in between they exactly balance.

![VAR made by the capacitance stays fixed; VAR used by the inductance grows as the square of the load](fig:c-ps6-var-balance)

## Surge impedance loading (SIL)

### Where the balance happens

Set the VAR made equal to the VAR used, per km:
$$I^2\omega l = V^2\omega c\quad\Rightarrow\quad \frac{V^2}{I^2} = \frac{l}{c}\quad\Rightarrow\quad \frac{V}{I} = \sqrt{\frac{l}{c}} = Z_c$$

There is a nice way to see this as an energy balance. In every km, the magnetic field stores energy $\tfrac12 lI^2$ and the electric field stores energy $\tfrac12 cV^2$. Each quarter cycle, energy swings between the two fields. When the two stores are exactly equal, they simply hand energy to each other locally, and nothing has to be brought in from the ends of the line. Setting $\tfrac12 lI^2 = \tfrac12 cV^2$ gives the same $V/I = \sqrt{l/c}$.

So the balance comes when the line is loaded with a resistance equal to its surge impedance $Z_c$ (topic 3).

### What the exact equations say about this load

Put a pure resistance $Z_c$ at the receiving end of a lossless line, so $I_R = V_R/Z_c$. Use the long-line equation from topic 3:
$$V_S = V_R\cos\beta\ell + jZ_c\sin\beta\ell\cdot\frac{V_R}{Z_c} = V_R(\cos\beta\ell + j\sin\beta\ell) = V_R\,e^{j\beta\ell}$$

The size of $V_S$ is the same as $V_R$; only its angle is $\beta\ell$ ahead. The same working at any point $x$ gives $V(x) = V_R\,e^{j\beta x}$: **the voltage has the same size all along the line.**

There is a deeper reason. In topic 3 the reflected wave had size $V_2 = (V_R - I_RZ_c)/2$. With $I_R = V_R/Z_c$ this is zero: **there is no reflected wave.** The forward wave simply walks into the load and is absorbed, as if the line went on forever. With only one wave, nothing can add or cancel, so the voltage cannot vary along the line.

```definition
**Surge impedance loading (SIL)**, or natural load: the power a line delivers to a pure resistance equal to its surge impedance $Z_c$.
```

### The SIL formula

Each phase has $V_{ph}$ across a resistance $Z_c$, so it takes $V_{ph}^2/Z_c$. Three phases take
$$\text{SIL} = 3\,\frac{V_{ph}^2}{Z_c} = 3\,\frac{(V_L/\sqrt3)^2}{Z_c} = \frac{V_L^2}{Z_c}$$
The 3 and the $(\sqrt3)^2$ cancel, leaving a very easy formula.

```formula
$$\text{SIL} = \frac{V_L^2}{Z_c}\qquad (V_L = \text{line-to-line voltage, } Z_c \text{ in ohm})$$
With $V_L$ in kV, SIL comes out in MW.
```

At SIL:
- the voltage size is the **same at every point** of the line (a flat voltage profile);
- current and voltage are **in phase** everywhere (unity power factor along the line);
- the line needs no reactive support from either end.

```example SIL of a 400 kV line
:::given
400 kV line, $Z_c = 400\ \Omega$.
:::find
SIL.
:::idea At this load the line makes as much reactive power as it uses, and the voltage stays flat.
:::step $V_L^2$ in kV²
$400\times400 = 160000$
:::step Divide by $Z_c$
$160000/400 = 400$
:::answer
SIL = 400 MW.
:::more **A cyclist's natural speed:** at it he neither pushes nor brakes.

**Wrong turns**
- V in volts with the answer in MW.
- Phase voltage: V_ph²/Z_c = 133 MW: one phase.
- "SIL = maximum power": no: only the balance point.

**Below SIL:** the line makes VAr: voltage rises; above: it eats VAr: voltage falls.

**Values:** 132 kV: 44 MW; 220: 121 to 132; 400: 400 to 600 (bundled 300 Ω: 533); 765: about 2300 with Z_c 254.

**Real loading:** short lines up to 3 SIL (limit: heat), 300 km: 1.3 (limit: voltage), 600 km and more: below 1 (limit: stability): St. Clair curve: three limits in this order: a good theory question.

**How is SIL raised?** Higher V (square!), bundling, compact towers, series capacitors (virtual Z_c smaller).

**Current at SIL:** 577 A, in phase with the voltage all along.
:::remember **SIL = V²/Z_c.**
```

```formula
| Voltage (with $Z_c \approx 400\ \Omega$) | SIL |
|---|---|
| 132 kV | ≈ 44 MW |
| 220 kV | ≈ 121 MW |
| 400 kV | 400 MW |
| 765 kV | ≈ 1460 MW |
```

### Why bundling and cables change SIL

From topic 3, $Z_c \approx 60\ln(D/r)$. A **bundle** of two or four conductors per phase behaves like one fat conductor with a much bigger equivalent radius. A bigger $r$ makes $\ln(D/r)$ smaller, so $Z_c$ falls (to about 300 Ω for a twin bundle) and **SIL rises**. A **cable** has a very low $Z_c$ (about 40 Ω), so its SIL is huge; a cable almost always runs far **below** SIL and makes lots of VAR.

```remember
- SIL depends on **voltage** and $Z_c$ only, **not on length**.
- SIL ∝ $V^2$: double the voltage → four times the SIL. This is a main reason EHV lines are used for bulk power.
- **Bundled conductors** lower $l$ and raise $c$, so they **lower** $Z_c$ and **raise** SIL.
```

### Above and below SIL

- **Below SIL** (light load): the capacitance's surplus VAR has to go somewhere, so the voltage **rises** towards the receiving end. Cure: shunt reactors.
- **Above SIL** (heavy load): the inductance needs more VAR than the line makes, so the voltage **sags** towards the receiving end. Cure: shunt or series capacitors.

![Voltage along a line below, at and above its surge impedance loading](fig:c-ps6-sil)

## How much power can a line carry?

### The power-angle equation

Take a lossless line of series reactance $X$, with $V_S$ at angle $\delta$ ahead of $V_R$. The current is $I = (V_S - V_R)/(jX)$. Working out the real part of $V_RI^*$ (the received power) leaves only the part of $V_S$ that is at right angles to $V_R$, which is $V_S\sin\delta$. So:

```formula
$$P = \frac{V_SV_R}{X}\sin\delta, \qquad P_{max} = \frac{V_SV_R}{X}\ (\text{at } \delta = 90^\circ)$$
For a long lossless line, the exact equations give the same form with $X$ replaced by $Z_c\sin\beta\ell$.
```

Think of a long steel shaft joining an engine to a machine. The more power it carries, the more it twists; the twist angle is like $\delta$. Twist it too far and it snaps. On a line, pushing $\delta$ past 90° means the power can no longer increase, and the machines at the two ends slip out of step. That is a loss of **stability**.

![Power carried rises with the angle δ up to a peak at 90°](fig:c-ps6-p-delta)

In practice the line is run well below the peak (with δ around 30° to 45°) to keep a safety margin for disturbances. Since $X$ grows with length, a longer line reaches that angle at a smaller power.

You can see this in SIL terms. With rated voltage at both ends, $P = \dfrac{V^2}{Z_c\sin\beta\ell}\sin\delta = \text{SIL}\times\dfrac{\sin\delta}{\sin\beta\ell}$. For a 480 km line, $\beta\ell \approx 29^\circ$, so with $\delta = 30^\circ$ the line carries about 1 SIL. A shorter line, with smaller $\sin\beta\ell$, can carry several times its SIL at the same angle.

### What limits each length of line

![How much a line can carry (as a multiple of SIL) falls as the line gets longer](fig:c-ps6-loadability)

```formula
| Line length | What limits it | Why |
|---|---|---|
| Short (up to ~80 km) | **thermal** limit | $X$ is small, so voltage and stability are easy; the current would overheat the conductor and make it sag first |
| Medium (~80–300 km) | **voltage drop** limit | the drop $I(R\cos\phi + X\sin\phi)$ grows with length and hits the usual 5 % limit first |
| Long (above ~300 km) | **stability** limit | $X$ grows with length, so $P_{max} = V_SV_R/X$ falls |
```

So the load-carrying capability of a long AC line is set mainly by **stability**, and it **falls as the line gets longer**.

```example Lower operating voltage
:::given
A line has maximum power transfer $P$ at 800 kV. It is run at 400 kV with $X$ unchanged.
:::find
New maximum power.
:::idea Both end voltages are halved, and they multiply.
:::step $P_{max} = V_SV_R/X$, and both voltages are halved
$P_{max} \propto V^2$
:::step Ratio $= (400/800)^2$
$(1/2)^2 = 1/4$
:::answer
$P/4$.
:::more **Two people pull a rope at each end; both with half strength.**

**Wrong turns**
- P/2.
- X in per unit "unchanged" but with other base: in ohms it is meant.

**If only one end is halved:** P/2 ✓: a frequent variant.

**The other way:** 220 → 400 kV on the same towers' route: 3.3 times; at the same power the current is 0.55 and the loss 0.30.

**With the same current** (heat limit) instead: only half: P = √3VI: short lines feel this one. So "effect of voltage" depends on which limit rules.

**History:** 800 kV lines are often charged at 400 kV in the first years, till the load has grown: this question describes a real practice in India.

**Transient stability** gets worse at the lower voltage: the angle for the same P rises: sin δ four times.
:::remember **P_max ∝ V².**
```

### Ways to raise the power limit

Every method attacks the formula $P_{max} = V_SV_R/X$:
- Higher voltage (raises $V_SV_R$, so $P \propto V^2$).
- **Series capacitors**: cancel part of $X$, so $P_{max}$ rises.
- Bundled conductors and double circuits (smaller $X$).
- Holding the voltage up with static VAR compensators (keeps $V_R$ from sagging).
- For very long distances and very large blocks of power, **HVDC**, which has no angle-stability limit of this kind.

```example Choosing a configuration
:::given
A 500 MW power station, 300 km from the load centre.
:::find
Which line suits best?
:::idea Compare the power with what one circuit can do, then ask what happens if it fails.
:::step SIL of one 400 kV circuit
$400$ MW (from the table)
:::step At 300 km a line can carry roughly 1.3 to 1.4 SIL (loadability curve)
$\approx 520$ to $560$ MW per circuit
:::step So one circuit can just carry 500 MW, with almost nothing to spare. If that one circuit trips, the whole station is cut off
not reliable enough
:::step Two 400 kV circuits (double circuit)
each carries 250 MW normally; if one trips, the other can carry the full 500 MW
:::answer
A **400 kV double-circuit** line. A 220 kV line (SIL about 121 MW) would need many circuits; 765 kV (SIL about 1460 MW) would be far bigger than needed for 500 MW.
:::more **Two bridges into a town are better than one wide one:** repairs, floods.

**Wrong turns**
- One 765 kV circuit "since it has enough".
- Thermal limit only: twin conductors at 400 kV carry over 800 MW: heat is not the point at 300 km.
- 220 kV double: 2 × 160.

**What is the rule called?** N − 1: the network must survive the loss of any one part.

**After the trip:** 500 MW on one circuit: 1.25 SIL: just within the curve, voltage help needed.

**Costs:** double circuit on one tower: about 1.6 times a single one; but one tower fall takes both: for very important stations two separate routes.

**Alternatives today:** series compensation 40%, HVDC (worthwhile from about 600 to 800 km).

**Exam use:** first SIL by V²/Z_c, then factor from the curve, then N − 1: three steps for each "choose the voltage" question.
:::remember **A big station needs two circuits.**
```

## The Ferranti effect

```definition
**Ferranti effect:** at **no load or light load**, the receiving-end voltage of a long line becomes **higher** than the sending-end voltage.
```

It is just the "below SIL" case pushed to the extreme: with no load at all, the line has only its surplus VAR and nothing to use it up.

### Why it happens, step by step on the phasor diagram

At no load the only current is the **charging current** $I_C$ of the capacitance.
1. $I_C$ **leads** $V_R$ by 90° (it is a capacitor current).
2. The drop across the inductance, $jX_LI_C$, leads $I_C$ by another 90°.
3. So this drop is 180° from $V_R$: it points **opposite** to $V_R$.
4. $V_S = V_R + jX_LI_C$ is therefore $V_R$ **minus** a little bit:
$$V_S = V_R - X_LI_C \quad\Rightarrow\quad V_R > V_S$$

![Ferranti effect: at no load the charging current makes the receiving voltage rise](fig:c-ps6-ferranti)

In plain words: a capacitive current flowing through an inductance **raises** the voltage instead of dropping it. The inductance and capacitance are partly in resonance.

### How big is the rise? Two ways to the same answer

**Way 1, from the exact equations.** In topic 3 we found $V_R = V_S/\cos\beta\ell$ at no load. For a small angle, $\cos\theta \approx 1 - \theta^2/2$, so $1/\cos\theta \approx 1 + \theta^2/2$. Hence
$$\frac{V_R - V_S}{V_S} \approx \frac{(\beta\ell)^2}{2}$$

**Way 2, from the circuit.** The charging current is not the same everywhere: it is zero at the open receiving end and grows steadily towards the sending end. At distance $x$ from the receiving end, the current is the charging of the $x$ km beyond it: $V\omega c\,x$. Across a slice $dx$ it makes a "rise" of $(V\omega c\,x)(\omega l\,dx)$. Add up all the slices from $0$ to $\ell$ (the sum of $x\,dx$ is $\ell^2/2$):
$$\text{rise} = V\omega^2lc\,\frac{\ell^2}{2}\quad\Rightarrow\quad \frac{\text{rise}}{V} = \frac{\omega^2lc\,\ell^2}{2} = \frac{(\beta\ell)^2}{2}$$
(since $\beta = \omega\sqrt{lc}$, $\beta^2 = \omega^2lc$).

Way 2 shows clearly **why the rise grows with the square of the length**: a longer line has more charging current (one factor of $\ell$) and that current flows through more inductance (another factor of $\ell$).

```formula
For a lossless line at no load:
$$\frac{V_R - V_S}{V_S} \approx \frac{(\beta\ell)^2}{2} = \frac{\omega^2lc\,\ell^2}{2}$$
The rise grows with the **square of the length** and with **frequency squared**.
```

```example How big is the rise?
:::given
Overhead line at 50 Hz, wavelength 6000 km, length 300 km.
:::find
Approximate Ferranti rise.
:::idea The angle of the line in radians, squared and halved.
:::step $\beta$ in degrees per km ($360^\circ$ per $6000$ km)
$0.06^\circ$/km
:::step $\beta\ell = 0.06\times300$
$18^\circ$
:::step In radians ($18^\circ = \pi/10$)
$0.314$ rad
:::step Square and halve
$0.314^2/2 = 0.0987/2 = 0.049$
:::answer
About 5 % rise (it agrees with 400 → 420.6 kV in topic 3). At 600 km it would be about four times larger (about 20 %).
:::more **A small angle, but squared:** double the way, four times the rise.

**Wrong turns**
- 18²/2 = 162: radians!
- (βl)² without ½: 10%.
- Linear: 10% at 600 km.

**Exactly at 600 km:** 1/cos 36° = 1.236: 23.6%: the approximation says 19.7: for larger angles use the cosine.

**Another form:** ω²l²LC/2, with v = 1/√(LC): $\dfrac{\omega^2\ell^2}{2v^2}$: with ω = 314, l = 300, v = 3e5: 0.0493 ✓: this form is in many Indian books: "rise = ω²l²/18 × 10⁻¹⁰ × V" with l in km: the same.

**At 60 Hz:** 1.44 times.

**Which lines show it?** Lightly loaded EHV lines and cables.

**Load needed to make it vanish:** SIL. A resistor of Z_c at the end: flat.

**Shunt reactor sizes** in India: 50, 63, 80 MVAr at each end.
:::remember **Rise ≈ (βl)²/2: 5 % at 300 km, 20 % at 600 km.**
```

### The cure: shunt reactors

A **shunt reactor** is a big coil connected from the line to earth, usually at the receiving end. It draws a current that **lags** the voltage by 90°, exactly opposite to the leading charging current. The two cancel, so less net charging current flows through the line inductance, and the rise shrinks. In VAR terms, the reactor **absorbs** the surplus VAR that the line makes.

![A shunt reactor draws a lagging current that cancels the line's charging current](fig:c-ps6-reactor)

At heavy load the line needs its own VAR, so the reactors are switched **out**.

```remember
- It appears at **light load / no load**, on **long** lines (and on cables, which have high capacitance).
- It is **more** with longer lines, higher voltage and higher frequency.
- Cure: **shunt reactors** at the receiving end (they absorb the extra VAR). Switched off at heavy load.
- Also seen in the nominal-π model: $V_{R0} = V_S/A$ with $A < 1$ (topic 2).
```

## How the exam asks it

```remember
- Capacitance makes VAR ($V^2\omega c$ per km); inductance uses VAR ($I^2\omega l$ per km).
- Balance when $V/I = \sqrt{l/c} = Z_c$: no reflected wave, flat voltage.
- SIL $= V_L^2/Z_c$; flat voltage, unity pf; independent of length; 400 kV ≈ 400 MW.
- Below SIL → voltage rises → shunt reactors. Above SIL → voltage falls → shunt or series capacitors.
- $P = \dfrac{V_SV_R}{X}\sin\delta$; $P_{max} = V_SV_R/X \propto V^2$.
- Short lines: thermal limit. Medium: voltage-drop limit. Long: stability limit.
- Ferranti: light load, $V_R > V_S$, rise $\approx(\beta\ell)^2/2$, ∝ length².
```

```watchout
- Ferranti is a **light-load** effect, never a heavy-load one; its cure is a **reactor**, not a capacitor.
- $\sqrt{l/c}$ is the impedance; $1/\sqrt{lc}$ is the speed. Do not mix them.
- SIL uses **line** voltage squared (no factor 3).
```

**Typical GATE-style question:** *"The Ferranti effect occurs on a long line when it is…"* **Lightly loaded or open at the receiving end**, giving $V_R > V_S$.
