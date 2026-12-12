## A line both makes and uses reactive power

Think of a line as having two "reactive" parts that work against each other:

- Its **shunt capacitance** acts like a capacitor bank spread along the line. It **makes** (generates) reactive power. The amount depends on **voltage**: $Q_C = V^2\omega c$ per km. Since the voltage of a line stays nearly constant, this is almost fixed.
- Its **series inductance** **uses** (absorbs) reactive power, like any inductor carrying current. The amount depends on **current**: $Q_L = I^2\omega l$ per km. This grows with the load.

```formula
| Load | Current | VAR used by $L$ ($\propto I^2$) | VAR made by $C$ ($\propto V^2$) | Net effect |
|---|---|---|---|---|
| Light (no load) | small | small | same as always | line **makes** extra VAR → voltage **rises** |
| At SIL | "natural" | equal to VAR made | equal | balance → **flat** voltage |
| Heavy | large | large | same as always | line **uses** extra VAR → voltage **falls** |
```

This one table explains SIL, the Ferranti effect and why we need reactors at light load and capacitors at heavy load.

## Surge impedance loading (SIL)

Where exactly is the balance? Set the VARs equal per km:

$$I^2\omega l = V^2\omega c \ \Rightarrow\ \frac{V}{I} = \sqrt{\frac{l}{c}} = Z_c$$

So the balance happens when the line feeds a load whose impedance equals the surge impedance $Z_c$ (topic 3).

```definition
**Surge impedance loading (SIL)**, or natural load, is the power a line delivers to a pure resistance equal to its surge impedance:
$$\text{SIL} = \frac{V_L^2}{Z_c}\qquad (V_L = \text{line-to-line voltage, } Z_c \text{ in ohm})$$
With $V_L$ in kV, SIL comes out in MW.
```

At SIL:
- the voltage magnitude is the **same at every point** of the line (a flat voltage profile);
- current and voltage are **in phase** everywhere (unity power factor along the line);
- the line needs no reactive support from either end.

```example SIL of a 400 kV line
:::given
400 kV line, $Z_c = 400\ \Omega$.
:::find
SIL.
:::step $V_L^2$ in kV²
$400\times400 = 160000$
:::step Divide by $Z_c$
$160000/400 = 400$
:::answer
SIL = 400 MW.
```

```formula
| Voltage (with $Z_c \approx 400\ \Omega$) | SIL |
|---|---|
| 132 kV | ≈ 44 MW |
| 220 kV | ≈ 121 MW |
| 400 kV | 400 MW |
| 765 kV | ≈ 1460 MW |
```

```remember
- SIL depends on **voltage** and $Z_c$ only, **not on length**.
- SIL ∝ $V^2$: double the voltage → four times the SIL. This is a main reason EHV lines are used for bulk power.
- **Bundled conductors** lower $l$ and raise $c$, so they **lower** $Z_c$ and **raise** SIL.
- A cable has a very low $Z_c$ (≈ 40 Ω), so its SIL is very high: a cable almost always runs **below** SIL and makes lots of VAR.
```

![Voltage along a line below, at and above its surge impedance loading](fig:c-ps6-sil)

## How much power can a line carry?

For a lossless line with series reactance $X$ between voltages $V_S$ and $V_R$ (angle $\delta$ between them):

```formula
$$P = \frac{V_SV_R}{X}\sin\delta, \qquad P_{max} = \frac{V_SV_R}{X}\ (\delta = 90^\circ)$$
```

(The next chapter, Power flow, derives this.) Three limits decide the real carrying capability:

```formula
| Line length | What limits it |
|---|---|
| Short (up to ~80 km) | **thermal** limit (conductor heating, sag) |
| Medium (~80–300 km) | **voltage drop** limit |
| Long (above ~300 km) | **stability** limit: $X$ grows with length, so $P_{max}$ falls |
```

So the load-carrying capability of a long AC line is set mainly by **stability**, and it **falls as the line gets longer** (roughly ∝ 1/length).

```example Lower operating voltage
:::given
A line has maximum power transfer $P$ at 800 kV. It is run at 400 kV with $X$ unchanged.
:::find
New maximum power.
:::step $P_{max} \propto V^2$
ratio $= (400/800)^2$
:::step Square
$(1/2)^2 = 1/4$
:::answer
$P/4$.
```

### Ways to raise the power limit

- Higher voltage ($P \propto V^2$).
- **Series capacitors**: cancel part of $X$ → smaller $X$ → larger $P_{max}$.
- Bundled conductors and double circuits (smaller $X$).
- For very long distances and very large blocks of power, **HVDC** has no stability limit of this kind.

```example Choosing a configuration
:::given
A 500 MW nuclear station, 300 km from the load centre.
:::find
Which line suits best?
:::step SIL of one 400 kV line
$400$ MW (from the table)
:::step One 400 kV single circuit is just below 500 MW and gives no back-up
not enough
:::step Two 400 kV circuits (double circuit)
$2\times400 = 800$ MW, and one can fail without losing the station
:::answer
A **400 kV double-circuit** line. (A 220 kV line has SIL of only ~121 MW; 765 kV would be oversized for 500 MW.)
```

## The Ferranti effect

```definition
**Ferranti effect:** at **no load or light load**, the receiving-end voltage of a long line becomes **higher** than the sending-end voltage.
```

### Why it happens (in plain words)

At no load the only current is the **charging current** $I_C$ of the capacitance. Follow the phasors one at a time:
1. $I_C$ **leads** $V_R$ by 90°.
2. The drop across the inductance, $jX_LI_C$, leads $I_C$ by another 90°.
3. So this drop is 180° from $V_R$: it points **opposite** to $V_R$.
4. $V_S = V_R + jX_LI_C$ is therefore $V_R$ **minus** a little bit. So

$$V_S = V_R - X_LI_C \quad\Rightarrow\quad V_R > V_S$$

```formula
For a line of length $l$ (lossless, no load):
$$\frac{V_R - V_S}{V_S} \approx \frac{\omega^2lc\,\ell^2}{2} = \frac{(\beta\ell)^2}{2}$$
The rise grows with the **square of the length** and with frequency squared.
```

```example How big is the rise?
:::given
Overhead line at 50 Hz, $\beta = 0.06^\circ$/km (wavelength 6000 km). Length 300 km.
:::find
Approximate Ferranti rise.
:::step $\beta\ell$ in degrees
$0.06\times300 = 18^\circ$
:::step In radians ($18^\circ = \pi/10$)
$0.314$ rad
:::step Square and halve
$0.314^2/2 = 0.0987/2 = 0.049$
:::answer
About 5 % rise. At 600 km it would be about four times larger (≈ 20 %).
```

```remember
- It appears at **light load / no load**, on **long** lines (and on cables, which have high capacitance).
- It is **more** with longer lines, higher voltage and higher frequency.
- Cure: **shunt reactors** at the receiving end (they absorb the extra VAR). Switched off at heavy load.
- Also seen in the nominal-π model: $V_{R0} = V_S/A$ with $A < 1$ (topic 2).
```

![Ferranti effect: at no load the charging current makes the receiving voltage rise](fig:c-ps6-ferranti)

## How the exam asks it

```remember
- Capacitance makes VAR ($\propto V^2$); inductance uses VAR ($\propto I^2$).
- SIL $= V_L^2/Z_c$; flat voltage, unity pf; independent of length; 400 kV ≈ 400 MW.
- Below SIL → voltage rises → shunt reactors. Above SIL → voltage falls → shunt/series capacitors.
- Long lines are stability-limited; $P_{max} = V_SV_R/X \propto V^2$.
- Ferranti: light load, $V_R > V_S$, rise ∝ length².
```

```watchout
- Ferranti is a **light-load** effect, never a heavy-load one; its cure is a **reactor**, not a capacitor.
- $\sqrt{l/c}$ is the impedance; $1/\sqrt{lc}$ is the speed. Do not mix them.
- SIL uses **line** voltage squared (no factor 3).
```

**Typical GATE-style question:** *"The Ferranti effect occurs on a long line when it is…"* **Lightly loaded or open at the receiving end**, giving $V_R > V_S$.
