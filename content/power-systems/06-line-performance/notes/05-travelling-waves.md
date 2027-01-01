## Why a sudden change travels as a wave

So far we looked at a line in **steady state**: 50 Hz voltages that have been on for a long time. Now think of a **sudden** event: lightning strikes the line, or a breaker closes. The voltage at that point jumps suddenly. Does the far end feel it at the same instant? No.

Hold one end of a long rope lying on the floor and flick it. A hump runs along the rope; the far end does not move until the hump gets there. A line is the same. Picture it as a long row of small capacitors (the shunt capacitance of each piece) joined by small inductors (the series inductance of each piece). To charge the next capacitor, current must flow through the inductor before it, and an inductor does not let its current change instantly. So the voltage reaches each piece a little later than the one before: it spreads along the line as a **wave**, at a definite speed.

## Speed of the wave, and why the line looks like a resistance

Close a switch at $t = 0$ and put a steady voltage $V$ onto one end of a long lossless line ($l$ henry and $c$ farad per metre). A **wavefront** moves along the line at some speed $v$. Behind the front the wire is at voltage $V$ and carries a current $I$; ahead of it, nothing has happened yet.

![A wavefront moving along the line: behind it the line is charged and carrying current](fig:c-ps6-wavefront)

Look at what happens in a short time $dt$. The front moves forward by $v\,dt$.

1. **Charge.** The new piece of length $v\,dt$ is charged to $V$, so it takes a charge $c\,(v\,dt)\,V$. This charge is brought in by the current: $I\,dt = c\,v\,dt\,V$, so
$$I = c\,v\,V$$
2. **Flux.** The same new piece now carries the current $I$, so it gains a magnetic flux $l\,(v\,dt)\,I$. By Faraday's law, a flux growing at this rate needs a voltage equal to its rate of change:
$$V = \frac{l\,v\,dt\,I}{dt} = l\,v\,I$$

Now combine the two results.
- **Multiply** them: $IV = (cvV)(lvI)$, so $v^2lc = 1$ and $v = \dfrac{1}{\sqrt{lc}}$.
- **Divide** them: from step 1, $V/I = 1/(cv)$; from step 2, $V/I = lv$. Multiply these two expressions for $V/I$: $(V/I)^2 = l/c$, so $\dfrac{V}{I} = \sqrt{\dfrac{l}{c}} = Z_c$.

```definition
- A **surge** (travelling wave) is a sudden voltage (and its current) moving along a line.
- **Speed:** $v = \dfrac{1}{\sqrt{lc}}$ ≈ $3\times10^5$ km/s on an overhead line (the speed of light, as topic 3 showed); about half of that in a cable (higher $c$ because of the insulation).
- Voltage and current waves travel together with $\dfrac{V}{I} = Z_c$ (the surge impedance, topic 3).
```

So **to a wave, the line looks like a resistance $Z_c$.** This is a strange resistance: it does not heat up. The energy the source pushes in is stored in the newly charged and magnetised line, half in the electric field ($\tfrac12cV^2$ per metre) and half in the magnetic field ($\tfrac12lI^2$ per metre; these are equal because $V/I = \sqrt{l/c}$). That one fact, "the line is a resistance $Z_c$", solves most surge questions.

## Lightning stroke on a line

When lightning injects a current $I$ in the middle of a line, the charge can run away in **both directions**. Each side of the line looks like a resistance $Z_c$, so the stroke sees two $Z_c$ in parallel, which is $Z_c/2$.

![Lightning current splits: half travels each way along the line](fig:c-ps6-lightning)

```formula
$$V = I\times\frac{Z_c}{2}, \qquad \text{each wave carries } \frac{I}{2}\ \text{travelling each way}$$
```

```example Lightning stroke in the middle of a line
:::given
Stroke current 10 kA (peak); $Z_c = 250\ \Omega$.
:::find
Over-voltage of the travelling waves.
:::idea The stroke pushes its current both ways; it sees two lines side by side.
:::step The line seen from the stroke point: two $Z_c$ in parallel
$250/2 = 125\ \Omega$
:::step Voltage $= 10\ \text{kA}\times125\ \Omega$
$10\,000\times125$ V
:::step Multiply
$1250$ kV
:::answer
1250 kV, travelling both ways, each wave carrying 5 kA. Check: $5\ \text{kA}\times250\ \Omega = 1250$ kV ✓. Even a modest stroke gives a voltage far above the line's normal voltage, which is why lines need earth wires and arresters.
:::more **A stone falls into the middle of a canal:** waves run both ways, each with half the water.

**Wrong turns**
- 10 kA × 250 = 2500 kV: one direction only.
- At the **end** of the line or at a tower top other sums hold.

**Is 1250 kV dangerous?** A 220 kV line stands about 950 kV: flashover; a 400 kV line 1425: survives this small stroke; typical strokes are 20 to 50 kA: therefore the earth wire must catch them.

**Stroke into the earth wire or tower:** V = I × footing resistance (10 Ω: 100 kV) + tower inductance: good earthing decides: bad earth → "back flashover".

**Speed:** 300 m per µs: 30 km in 0.1 ms.

**On the way** the wave gets flatter by corona: an advantage.

**Energy:** V × I × time: 1250 kV × 10 kA × 50 µs = 0.6 MJ: small energy, huge power.
:::remember **V = I·Z_c/2.**
```

## What happens at a junction

When a wave reaches a point where the impedance changes (the end of the line, a joint with a cable, a transformer), it cannot simply carry on unchanged: on the new side the ratio $V/I$ has to be $Z_2$, not $Z_1$. So the wave splits. Part **bounces back** (the reflected wave) and part **goes on** (the transmitted wave).

![A wave meeting a junction: part is reflected and part is transmitted](fig:c-ps6-junction)

Let an incident wave $V$ come along a line of impedance $Z_1$ and meet $Z_2$. Call the reflected wave $V_r$ and the transmitted wave $V_t$. Two rules hold at the junction, because it is just one point of wire:

1. **Same voltage on both sides:** $V + V_r = V_t$.
2. **Same current on both sides.** Each wave's current is its voltage divided by the impedance of its line. The reflected wave runs backwards, so its current is subtracted:
$$\frac{V}{Z_1} - \frac{V_r}{Z_1} = \frac{V_t}{Z_2}$$

Now solve.
- From rule 1, $V_r = V_t - V$. Put this into rule 2: $\dfrac{V - (V_t - V)}{Z_1} = \dfrac{V_t}{Z_2}$, that is $\dfrac{2V - V_t}{Z_1} = \dfrac{V_t}{Z_2}$.
- Multiply out: $2VZ_2 - V_tZ_2 = V_tZ_1$, so $V_t(Z_1 + Z_2) = 2VZ_2$.
- So $V_t = V\dfrac{2Z_2}{Z_1 + Z_2}$, and $V_r = V_t - V = V\dfrac{2Z_2 - Z_1 - Z_2}{Z_1 + Z_2} = V\dfrac{Z_2 - Z_1}{Z_1 + Z_2}$.

```formula
$$\Gamma = \frac{V_r}{V} = \frac{Z_2 - Z_1}{Z_2 + Z_1} \qquad (\text{reflection coefficient})$$
$$\tau = \frac{V_t}{V} = \frac{2Z_2}{Z_1 + Z_2} \qquad (\text{transmission coefficient}), \qquad \tau = 1 + \Gamma$$
$Z_1$ = the line the wave **comes from**; $Z_2$ = what it **meets**.
```

### A shortcut that explains everything: "2V behind $Z_1$"

Look at the answer $V_t = 2V\cdot\dfrac{Z_2}{Z_1 + Z_2}$. That is exactly the potential-divider result for a source of **$2V$** in series with **$Z_1$**, feeding $Z_2$.

![Seen from the junction, the arriving wave acts like a source of 2V behind Z1](fig:c-ps6-thevenin-end)

So whenever a wave $V$ arrives on a line $Z_1$, you can replace the whole line by this simple circuit and just solve it. This one picture gives all the special ends at once:
- **Open end** ($Z_2 = \infty$): no current flows, so the full $2V$ appears. The voltage **doubles**.
- **Short-circuited end** ($Z_2 = 0$): the voltage is 0.
- **Matched end** ($Z_2 = Z_1$): the divider halves $2V$, giving $V$. The wave goes on as if nothing changed, and **nothing is reflected**.

### Why the voltage doubles at an open end: the energy view

Before the wave arrives, each metre behind it holds energy $\tfrac12cV^2 + \tfrac12lI^2 = cV^2$ (the two halves are equal). At the open end the current is forced to zero, yet the source keeps pushing in energy at the same rate $VI$, and nothing can leave. So in the region the reflected wave has already passed through, each metre ends up holding **twice** the energy, $2cV^2$, and all of it is now electric (the current is zero there):
$$\tfrac12c\,V_{\text{new}}^2 = 2cV^2\quad\Rightarrow\quad V_{\text{new}} = 2V$$

## Special ends you must know

```formula
| What the wave meets | $Z_2$ | $\Gamma$ | Voltage at that point |
|---|---|---|---|
| Open end | $\infty$ | $+1$ | **doubles**: $2V$ |
| Short-circuited end | 0 | $-1$ | zero |
| Matched load $Z_2 = Z_1$ | $Z_1$ | 0 | $V$; **no reflection** at all |
| Inductor (reactor, transformer winding): first instant | behaves as open | $+1$ | $2V$, then falls to 0 |
| Capacitor: first instant | behaves as short | $-1$ | 0, then rises to $2V$ |
```

![A voltage wave meeting an open end and a short-circuited end](fig:c-ps6-waves)

### An inductor or capacitor at the end

Use the "2V behind $Z_1$" circuit again; now it is a simple RL or RC circuit.

- **Inductor $L$.** Its current cannot jump, so at the first instant it takes **no** current, just like an open end: the voltage across it is $2V$. As its current builds up, the voltage across it falls:
$$v_L = 2V\,e^{-t/T},\qquad T = \frac{L}{Z_1}$$
After a long time it behaves like a short (for a steady voltage) and the voltage is 0.
- **Capacitor $C$.** Its voltage cannot jump, so at the first instant it is like a **short**: 0 V. Then it charges up:
$$v_C = 2V\left(1 - e^{-t/T}\right),\qquad T = Z_1C$$
After a long time it is like an open end: $2V$.

![Voltage at an inductor end and at a capacitor end, against time](fig:c-ps6-lc-ends)

A capacitor at the end makes the voltage rise **slowly**. That is why surge capacitors are put near rotating machines: they soften the steep front of a surge.

```example Wave meeting a reactor
:::given
A 1 pu step wave reaches a line terminated in a reactor.
:::find
Voltage across the reactor at the instant the wave arrives.
:::idea A coil lets no current start at once, so in the first moment it is like an open end.
:::step Reactor at the first instant behaves like an open end
$\Gamma = +1$
:::step Voltage = incident + reflected
$1 + 1 = 2$ pu
:::answer
2 pu (then it decays towards zero with time constant $L/Z_1$).
:::more **A heavy closed door:** at the first push it does not move, then it slowly gives way.

**Wrong turns**
- 0: this is for the capacitor.
- 1 pu.
- "Final value 2": in the end the coil is a short circuit: 0.

**Time function:** $v = 2e^{-tZ_1/L}$; for a capacitor $v = 2(1 - e^{-t/Z_1C})$: 0 → 2.

**From Thevenin:** each line end is seen as a source of 2V behind Z₁: then ordinary circuit theory: this is the best tool: load R: 2V·R/(R + Z₁) ✓ = τV.

**What does it mean for equipment?** A transformer winding is first an open end: doubled voltage: so an arrester must stand close before it. A capacitor (or a piece of cable) in front flattens the steep wave: surge absorber.

**L with 10 mH, Z₁ 400:** τ = 25 µs.
:::remember **Coil: first open (2V). Capacitor: first short (0).**
```

```example Matched end
:::given
$Z_1 = 300\ \Omega$ terminated in a 300 Ω resistor.
:::find
Reflection coefficient.
:::idea The wave meets the same Z as before and notices no end.
:::step $\Gamma = (300 - 300)/(300 + 300)$
$0$
:::answer
0: the wave is fully absorbed, nothing comes back.
:::more **A tunnel that opens into another tunnel of the same width:** no echo.

**Wrong turns**
- "All reflected, as it ends".
- 300 Ω of **coil** reactance: that is no matching: a resistor is needed.

**Voltage and current at the end:** 1 pu and 1/300: like in the middle of an endless line.

**Neighbouring values:** 600 Ω: +1/3; 150 Ω: −1/3; open +1; short −1: sign tells: larger than Z_c: plus.

**Where is it used?** Aerial cables (75 Ω), Ethernet (100 Ω), CAN bus (120 Ω at both ends): without them bits get echoes. In power lines nobody puts such a resistor (it would eat SIL), but a **load** of SIL acts so ✓: the link between this lesson and the last.

**Current coefficient:** always −Γ.
:::remember **R = Z_c: no reflection.**
```

```example Overhead line meets a cable
:::given
Line $Z_1 = 400\ \Omega$, cable $Z_2 = 100\ \Omega$, incoming surge 50 kV.
:::find
Transmitted and reflected waves.
:::idea The cable is a low-Z road, so most of the voltage is thrown back.
:::step $\tau = 2\times100/(400 + 100)$
$200/500 = 0.4$
:::step Transmitted
$0.4\times50 = 20$ kV
:::step $\Gamma = (100 - 400)/(100 + 400)$
$-300/500 = -0.6$
:::step Reflected
$-0.6\times50 = -30$ kV
:::answer
20 kV goes into the cable; −30 kV comes back. Check: $50 + (-30) = 20$ ✓ (same voltage both sides).
:::more **A wide road meets a road that is easy to enter:** the cable takes much current at little voltage.

**Wrong turns**
- τ = Z₂/(Z₁ + Z₂) = 0.2: factor 2.
- Γ = +0.6.
- Reflected power forgotten: energy check.

**Energy:** in: 50²/400 = 6.25 MW; into the cable 20²/100 = 4; back 30²/400 = 2.25 ✓ sum.

**Currents:** in 125 A; reflected −(−30)/400 = +75; transmitted 200 A ✓.

**From cable to line** (turned round): τ = 1.6: 20 kV → 32 kV: the voltage rises: at the far end of a short cable the wave goes back and forth and climbs step by step to 50 kV: so the protection by a cable lasts only for its travel time.

**At an open transformer** behind the cable: 20 → 40 kV first.

**With a junction of three lines:** Z₂ = parallel value.
:::remember **τ = 2Z₂/(Z₁ + Z₂), Γ = τ − 1.**
```

## Many reflections: the Bewley lattice diagram
<!-- gate: skip -->

On a line of finite length, the reflected wave travels back to the source end and reflects **again**, then again at the far end, and so on. To keep track of all these trips, draw a **lattice diagram** (Bewley diagram): distance along the line goes across, time goes down, and each wave is a slanted line bouncing between the two ends. Every time a wave arrives at an end, multiply it by that end's $\Gamma$.

![Bewley lattice: a wave bouncing between a source end (Γ = −0.5) and an open end (Γ = +1)](fig:c-ps6-lattice)

```example Voltage at an open end, trip by trip
:::given
A source of EMF $E$ with internal resistance $R_s = Z_c/3$ is switched onto an open-ended line. The travel time along the line is $T$.
:::find
The voltage at the open end over time.
:::idea The wave runs to and fro; each end gives it back with its own factor. Add up at the open end.
:::step Wave launched: the source sees $Z_c$, so by the potential divider $V = E\,\dfrac{Z_c}{Z_c + Z_c/3}$
$V = \tfrac34E$; take $V = 100$ kV, so $E = 133.3$ kV
:::step Source-end reflection coefficient $\Gamma_S = \dfrac{R_s - Z_c}{R_s + Z_c} = \dfrac{1/3 - 1}{1/3 + 1}$
$\dfrac{-2/3}{4/3} = -0.5$
:::step Time $T$: 100 kV arrives at the open end ($\Gamma = +1$), so 100 kV is reflected
open-end voltage $100 + 100 = 200$ kV
:::step Time $3T$: the 100 kV wave reflected at the source comes back as $-50$ kV, and doubles at the open end
$200 - 100 = 100$ kV
:::step Time $5T$: next it returns as $+25$ kV, doubled
$100 + 50 = 150$ kV
:::step Time $7T$: $-12.5$ kV, doubled
$150 - 25 = 125$ kV
:::answer
200, 100, 150, 125, … The swings shrink by half each round trip, and the voltage settles at **133.3 kV**, which is the source EMF $E$, as it must be: in the end no current flows into an open line, so the source's internal resistance drops nothing. For a 300 km overhead line, $T = 300/(3\times10^5)$ s $= 1$ ms, so all this is over in about 10 ms.
:::more **A ball between a hard wall and a soft wall:** each time it comes back with half the height and upside down.

**Wrong turns**
- Final value 200.
- Γ_S = +0.5: R_s is **smaller** than Z_c: minus.
- Arrival times 2T, 4T: at the open end odd multiples of T.

**Sum as a series:** 200(1 − 0.5 + 0.25 and so on) = 200/1.5 = 133.3 ✓.

**A lattice diagram** (Bewley): zigzag lines between two vertical ones, with the factor at each turn: draw it: no mistakes.

**If R_s = Z_c:** launched E/2, doubled to E at the open end, and quiet for ever after T: matched source: used in pulse technique.

**If R_s = 0:** launched E; 2E, 0, 2E, 0: endless square wave: real lines damp it: closing an empty line gives up to 2 pu: therefore closing resistors of 400 Ω in EHV breakers ✓ this example in practice.
:::remember **Open end doubles each arriving wave. End value: plain divider.**
```

## Protecting equipment from surges
<!-- gate: skip -->

```remember
- A short **cable section** in front of a substation lowers the surge reaching the equipment, because its low $Z_c$ gives a small $\tau$ (as in the 400 Ω to 100 Ω example: only 0.4 of the wave gets in).
- The open end of a line, and a transformer winding (which acts like an open end at first), see **double** the incoming voltage. This is why line ends and transformers need **surge arresters**, which conduct heavily above a set voltage and send the surge to earth.
```

## How the exam asks it

```remember
- For a wave, the line is a resistance $Z_c = \sqrt{l/c}$; $v = 1/\sqrt{lc}$.
- Lightning in mid-line: $V = I Z_c/2$.
- $\Gamma = (Z_2 - Z_1)/(Z_2 + Z_1)$, $\tau = 2Z_2/(Z_1 + Z_2) = 1 + \Gamma$.
- Arriving wave = source of $2V$ behind $Z_1$.
- Open end: $2V$; short: 0; matched: no reflection.
- Inductor: open at first ($2V$), time constant $L/Z_1$. Capacitor: short at first (0), time constant $Z_1C$.
- Lattice: multiply by each end's $\Gamma$ on every arrival; the final value is the steady-state answer.
```

```watchout
- $Z_1$ is the side the wave comes **from**.
- The reflected wave at a line-to-cable joint is **negative**.
- In the lightning case use $Z_c/2$, not $Z_c$.
```

**Typical GATE-style question:** *"A voltage surge reaches an open-circuited end of a line. The voltage there becomes…"* **Twice the incident voltage.**
