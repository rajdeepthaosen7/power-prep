## Why not just one phase?

Think of a bicycle ridden by one person. The push on the pedal is strong when the foot is pressing down and almost zero when the pedal is at the top or the bottom. The ride is jerky. Now picture a cycle with **three** riders whose pedals are set one-third of a turn apart. When one rider is at a dead point, the other two are pushing. The total push hardly changes, and the ride is smooth.

Three-phase supply is exactly this idea. Instead of one AC voltage, we use **three AC voltages of the same size and frequency, each one-third of a cycle (120°) behind the one before**. Almost all generation, transmission and big motors use it. In this lesson we see **why** (two reasons, both derived), and then learn the two ways of connecting the three phases, star and delta, and how to measure their power.

### How three voltages are made

A generator has a magnet that spins inside a fixed ring of iron. Put **three identical coils** in the ring, spaced 120° apart in space. As the magnet sweeps past, it reaches coil A first, then coil B one-third of a turn later, then coil C. So the three induced voltages are the same wave, but each starts 120° later than the one before:

$$v_A = V_m\sin\omega t, \qquad v_B = V_m\sin(\omega t - 120^\circ), \qquad v_C = V_m\sin(\omega t - 240^\circ)$$

Here $V_m$ is the **peak** voltage of each wave (volts, for example 325 V), and $\omega = 2\pi f$ is the angular frequency (radians per second; $f$ = 50 Hz gives $\omega = 314$ rad/s). The rms value is $V_m/\sqrt2$ (325 V peak is 230 V rms).

![Three equal sine waves, each 120 degrees behind the one before; at the instant 90 degrees they are +1, -0.5 and -0.5, which add to zero](fig:ec11-three-waves)

```definition
A **balanced three-phase** set is three voltages (or currents) that are
- **equal in size** (same rms value),
- **equal in frequency**, and
- **120° apart** from each other.
As phasors (from Chapter 6, a phasor $V\angle\theta$ = an arrow of length $V$ rms at angle $\theta$):
$$V_A = V\angle0^\circ, \quad V_B = V\angle-120^\circ, \quad V_C = V\angle+120^\circ \ (= V\angle-240^\circ)$$
```

### A balanced set always adds to zero

Look at the picture at the instant $\omega t = 90^\circ$: $v_A = +1$, $v_B = \sin(-30^\circ) = -0.5$, $v_C = \sin(-150^\circ) = -0.5$. The sum is $1 - 0.5 - 0.5 = 0$. Try any other instant and you get zero again. The phasors show why. Add the three arrows using $\cos120^\circ = -0.5$ and $\sin120^\circ = 0.866$:

$$1\angle0^\circ + 1\angle-120^\circ + 1\angle120^\circ = 1 + (-0.5 - j0.866) + (-0.5 + j0.866) = 0$$

The real parts cancel ($1 - 0.5 - 0.5$) and the $j$ parts cancel ($-0.866 + 0.866$). In a picture: put the three arrows head to tail and they close into an equilateral triangle, ending where they started. Keep this fact in mind. Almost every result of this chapter grows out of it.

```remember
**Three equal arrows 120° apart add to zero.** So for a balanced set: $V_A + V_B + V_C = 0$ and $I_A + I_B + I_C = 0$, at every instant.
```

## Reason 1: the total power is constant

### One phase alone pulses

In one phase, the voltage is $v = V_m\sin\omega t$ and a load takes the current $i = I_m\sin(\omega t - \phi)$. Here $\phi$ is the **load angle**: how far the current lags the voltage (degrees; for a load of power factor 0.8 lagging, $\phi = 36.87^\circ$). The power at each instant is $p = vi$:

$$p = V_mI_m\sin\omega t\,\sin(\omega t - \phi)$$

Use the school identity $2\sin X\sin Y = \cos(X - Y) - \cos(X + Y)$, with $X = \omega t$ and $Y = \omega t - \phi$:

$$p = \frac{V_mI_m}{2}\left[\cos\phi - \cos(2\omega t - \phi)\right] = VI\left[\cos\phi - \cos(2\omega t - \phi)\right]$$

since $\dfrac{V_mI_m}{2} = \dfrac{V_m}{\sqrt2}\cdot\dfrac{I_m}{\sqrt2} = VI$ (rms values). Two parts:
- $VI\cos\phi$: a **steady** part. This is the average power you already know.
- $-VI\cos(2\omega t - \phi)$: a part that swings up and down at **twice** the supply frequency.

So single-phase power **pulses** 100 times a second. A single-phase motor gets a jerky torque, which is why it hums and vibrates.

### Three phases together are steady

Phase B is the same as phase A but 120° later, so its power has $2(\omega t - 120^\circ) = 2\omega t - 240^\circ$ inside the cosine. Phase C is 240° later, so it has $2\omega t - 480^\circ$:

$$p_A + p_B + p_C = 3VI\cos\phi - VI\left[\cos(2\omega t - \phi) + \cos(2\omega t - \phi - 240^\circ) + \cos(2\omega t - \phi - 480^\circ)\right]$$

Now look at the angles in the bracket: they are 0°, −240° and −480° apart. Remove whole turns of 360°: −240° is the same as +120°, and −480° is the same as −120°. So the bracket is **three equal waves 120° apart**, and we just saw that such a set adds to zero. The pulsing parts cancel completely:

![Each phase's power pulses between 0 and 2VI, but the three pulses are shifted so the total stays flat at 3VI](fig:ec11-power-smooth)

```formula
**Instantaneous power of a balanced three-phase load:**
$$p = p_A + p_B + p_C = 3\,V_{ph}I_{ph}\cos\phi \qquad (\text{constant: it does not depend on } t)$$
$V_{ph}$, $I_{ph}$ = rms voltage across and current through one phase; $\phi$ = load angle of one phase.
Single-phase power, by contrast, pulses at twice the supply frequency.
```

This is the bicycle with three riders. A three-phase motor gets a steady torque and runs smoothly. (The same is true of any balanced polyphase system, including the two-phase one in topic 2.)

```example Check that the total really stays still
:::given
A balanced resistive load ($\phi = 0$): $V = 230$ V and $I = 10$ A per phase.
:::find
$p_A$, $p_B$, $p_C$ and their total at the instant $\omega t = 0$.
:::idea Each phase pulses, but when one is at zero the other two are high. Together they give an even push.
:::step With $\phi = 0$ each phase gives $p = VI[1 - \cos(2\omega t - \text{shift})]$. First $VI$
$230\times10 = 2300$ W
:::step Phase A: shift 0°, so $\cos(0^\circ) = 1$
$p_A = 2300\times(1 - 1) = 0$
:::step Phase B: shift 240°, $\cos(-240^\circ) = -0.5$
$p_B = 2300\times(1 + 0.5) = 3450$ W
:::step Phase C: shift 480°, $\cos(-480^\circ) = \cos(120^\circ) = -0.5$
$p_C = 2300\times(1 + 0.5) = 3450$ W
:::step Add
$0 + 3450 + 3450 = 6900$ W
:::answer
$\ans{p = 6900\ \text{W}}$. Sense check: $3VI\cos\phi = 3\times2300\times1 = 6900$ W ✓. At this instant phase A gives nothing, and phases B and C make up for it.
:::more **Three people pushing a merry-go-round:** each pushes in jerks, yet the wheel feels an even force.

**Wrong turns**
- 2300 W: one phase only.
- 3 · 2300 · 2: peak values.
- "At t = 0 the power is zero": only in phase A.

**Another moment, ωt = 90°:** A: 4600; B: 2300(1 − cos(180° − 240°)) = 1150; C: 2300(1 − cos(180° − 480°)) = 1150: together 6900 ✓.

**Why it works:** the three wobbling parts have equal size and stand 240° apart: they close a triangle: sum zero ✓.

**What is it good for?** A three-phase motor has a constant torque and runs quietly; a single-phase one hums at 100 Hz and needs a heavy frame. A rectifier behind three phases needs only a small capacitor.

**With φ ≠ 0:** still constant: 3VI cos φ; the reactive power is the exchange **between** the phases, not a wobble of the total ✓.

**Unbalanced:** a 100 Hz wobble returns.
:::remember **Three-phase power is constant: motors run smoothly.**
```

## Reason 2: less copper for the same job
<!-- gate: skip -->

Suppose we must send a power $P$ over a distance, at the same voltage between wires $V$, at the same power factor $\cos\phi$, and with the **same loss** in the wires. Compare a single-phase line (2 wires) with a three-phase line (3 wires).

**Single-phase.** Current $I_1 = \dfrac{P}{V\cos\phi}$. Each wire has resistance $R_1$, so the loss is $2I_1^2R_1 = \dfrac{2P^2R_1}{V^2\cos^2\phi}$.

**Three-phase** (power formula derived later in this lesson). Current $I_3 = \dfrac{P}{\sqrt3V\cos\phi}$. Loss $= 3I_3^2R_3 = 3\cdot\dfrac{P^2}{3V^2\cos^2\phi}\cdot R_3 = \dfrac{P^2R_3}{V^2\cos^2\phi}$.

**Equal loss:** $2R_1 = R_3$. So each three-phase wire may have **twice** the resistance, which means **half** the cross-section area (resistance goes as 1/area). Count the copper, wires × area:
- single-phase: $2\times A_1 = 2A_1$
- three-phase: $3\times\dfrac{A_1}{2} = 1.5A_1$

```formula
**Copper needed (same power, distance, voltage between wires, loss and pf):**
$$\frac{\text{three-phase copper}}{\text{single-phase copper}} = \frac{1.5}{2} = \frac34 = 75\%$$
```

```example Copper saved
:::given
A single-phase 2-wire line needs 1200 kg of copper.
:::find
Copper for a three-phase 3-wire line doing the same job.
:::idea Three phases share the wires better: for the same job and loss only three quarters of the copper.
:::step Three-phase needs $\tfrac34$ of the copper
$1200\times0.75$
:::step Multiply
$900$ kg
:::answer
$\ans{900\ \text{kg}}$: a saving of 300 kg, one quarter.
:::more **One shared return path instead of three:** at balance nobody even uses it.

**Wrong turns**
- 1200 · 4/3 = 1600.
- 1200/√3 = 693.
- 1200/3 = 400.

**Where does ¾ come from?** Same power P, same line voltage V, same loss. Single-phase: I = P/V, two wires. Three-phase: I/√3, three wires. Loss: 2I²R₁ = 3(I²/3)R₃: R₃ = 2R₁: half the cross-section; three wires of half size against two of full size: 1.5/2 = ¾ ✓.

**With pf:** falls out: equal on both sides.

**Compared by voltage to earth** instead of line voltage the numbers change: 0.5: read the basis of the question ✓: the usual trap in distribution chapters.

**With a neutral of half size:** (3 + 0.5)/2 · 0.5 = 87.5%.

**Other savings:** motors and transformers get smaller too: so all grids of the world are three-phase.

**DC two-wire** needs even less: cos²φ/2 and so on.
:::remember **3-phase 3-wire: 75% of single phase.**
```

```remember
Why three-phase: (1) **constant total power**, so smooth torque; (2) **75% of the copper** of single-phase for the same job; (3) three-phase currents make a **rotating magnetic field**, so induction motors start by themselves (Electrical Machines); (4) a three-phase machine gives more output from the same frame size.
```

## Phase sequence

The **phase sequence** is the order in which the three voltages reach their peaks. Imagine the three phasor arrows spinning anticlockwise (that is how phasors rotate) and a watcher standing still at one place. The order in which the arrows pass the watcher is the phase sequence.

![ABC and ACB sequences: the same three arrows spinning anticlockwise; a fixed watcher sees A, B, C in one case and A, C, B in the other](fig:ec11-sequence)

```definition
- **Positive sequence ABC** (also written RYB): $V_B$ lags $V_A$ by 120°, and $V_C$ lags $V_B$ by 120°. So $V_A = V\angle0^\circ$, $V_B = V\angle-120^\circ$, $V_C = V\angle120^\circ$.
- **Negative sequence ACB** (RBY): $V_C$ lags $V_A$ by 120°, and $V_B$ lags $V_C$. So $V_B = V\angle120^\circ$, $V_C = V\angle-120^\circ$.
(R, Y, B = red, yellow, blue are the Indian names of A, B, C.)
```

Why does the order matter? A three-phase motor turns in the direction of the sequence. **Swap any two supply lines and the motor runs backwards.** Two generators may be connected together only if their sequences match. And, as we will see, the sequence decides whether line voltages lead or lag phase voltages, and which wattmeter reads more. Unless a question says otherwise, take **ABC**.

## Star (Y) connection

Join one end of each of the three coils at a common point **N**, the **neutral** or **star point**. The other three ends A, B, C go out as the **lines**. A fourth wire may come from N (the neutral wire), or it may not.

![A star-connected source: the windings meet at N; the phase voltage V_AN is across one winding, the line voltage V_AB is between two lines, and I_A flows through winding A and line A](fig:ec11-star-circuit)

Two kinds of voltage now exist:
- **Phase voltage** $V_{ph}$: across **one** winding, from a line to N. Example: $V_{AN}$.
- **Line voltage** $V_L$: between **two lines**. Example: $V_{AB}$ (the voltage of A measured from B).

And one kind of current: line A is simply the continuation of winding A, like a pipe that carries on into the next pipe. So **line current = phase current**.

### Line voltage from phase voltages, by phasor subtraction

Going from B to A through the star, Kirchhoff's voltage law gives

$$V_{AB} = V_{AN} - V_{BN}$$

**The algebra.** Take $V_{AN} = V\angle0^\circ = V$ and $V_{BN} = V\angle-120^\circ = V(-0.5 - j0.866)$:

$$V_{AB} = V - V(-0.5 - j0.866) = V(1.5 + j0.866)$$

Its size is $V\sqrt{1.5^2 + 0.866^2} = V\sqrt{2.25 + 0.75} = V\sqrt3$, and its angle is $\tan^{-1}(0.866/1.5) = \tan^{-1}(0.577) = 30^\circ$. So $V_{AB} = \sqrt3\,V\angle30^\circ$.

**The picture.** Subtracting an arrow is adding its reverse: $V_{AB} = V_{AN} + (-V_{BN})$. The reverse of $V_{BN}$ (which points at −120°) points at +60°. So we add two arrows of equal length $V$ that are 60° apart. Equal sides make a rhombus, and the diagonal of a rhombus cuts the angle exactly in half: it lies **30°** from each arrow. Its length is two shadows of length $V\cos30^\circ$ each: $2V\cos30^\circ = 2V\times0.866 = \sqrt3V$.

![Phasor subtraction in a star: V_AB = V_AN + (-V_BN) is the diagonal of a rhombus, 30 degrees ahead of V_AN and √3 times as long](fig:ec11-star-phasor)

The same happens for every pair: $V_{BC} = \sqrt3V_{BN}\angle30^\circ$ and $V_{CA} = \sqrt3V_{CN}\angle30^\circ$. The three line voltages are again a balanced set, 120° apart.

**For ACB sequence** $V_{BN} = V\angle120^\circ = V(-0.5 + j0.866)$, so $V_{AB} = V(1.5 - j0.866) = \sqrt3V\angle-30^\circ$: the line voltage now **lags** its phase voltage by 30°.

![Star connection summary: line voltage = √3 × phase voltage and leads it by 30°; line current = phase current](fig:ec11-star)

```formula
**Star (Y):**
$$V_L = \sqrt3\,V_{ph}, \qquad I_L = I_{ph}$$
Sequence ABC: $V_{AB} = \sqrt3\,V_{AN}\angle+30^\circ$ (line voltage **leads** its phase voltage by 30°).
Sequence ACB: $V_{AB} = \sqrt3\,V_{AN}\angle-30^\circ$ (line voltage **lags** by 30°).
```

So the familiar "400 V three-phase" is the line voltage, and each house gets the phase voltage $400/\sqrt3 = 230.9 \approx 230$ V.

**Why the neutral wire carries nothing in a balanced star.** By KCL at N, the neutral current is $I_N = I_A + I_B + I_C$. For a balanced load the three currents are equal and 120° apart, so they add to zero. The neutral wire could be removed and nothing would change. (In topic 2 the load is unbalanced, and then it matters a lot.)

```example Line voltage from a phase voltage
:::given
Balanced star, sequence ABC, $\given{V_{AN} = 20\angle10^\circ\ \text{V}}$.
:::find
$\find{V_{AB}}$, $\find{V_{BC}}$ and $\find{V_{CA}}$.
:::idea The line voltage is the gap between two star arms 120° apart: √3 as long and turned 30° ahead.
:::step Size of a line voltage: $\sqrt3\times20$
$34.64$ V
:::step Angle of $V_{AB}$: 30° ahead of $V_{AN}$
$10^\circ + 30^\circ = 40^\circ$
:::step So
$V_{AB} = 34.64\angle40^\circ$ V
:::step $V_{BC}$ lags $V_{AB}$ by 120° (sequence ABC)
$40^\circ - 120^\circ = -80^\circ$
:::step $V_{CA}$ lags $V_{BC}$ by 120°
$-80^\circ - 120^\circ = -200^\circ$, the same as $+160^\circ$
:::answer
$\ans{V_{AB} = 20\sqrt3\angle40^\circ}$, $\ans{V_{BC} = 20\sqrt3\angle-80^\circ}$, $\ans{V_{CA} = 20\sqrt3\angle160^\circ}$ V.
Sense check: the three angles 40°, −80°, 160° are 120° apart, as a balanced set must be ✓.
:::more **Two spokes of a wheel and the line between their ends:** longer than a spoke, and turned.

**Wrong turns**
- 40 V: 20 + 20.
- −20°: lagging by 30: that is for sequence ACB ✓.
- V_BA in place of V_AB: turned round by 180°.

**By calculation:** 20∠10° − 20∠−110° = (19.70 + j3.47) − (−6.84 − j18.79) = 26.54 + j22.26 = 34.64∠40° ✓.

**The three sum to zero** always ✓: a check even in unbalanced systems.

**Backward:** V_AB = 400∠0°: V_AN = 231∠−30° ✓: the more frequent direction in exams.

**Delta currents likewise:** I_A = √3 I_AB∠−30°: lags ✓: voltage: line ahead by 30; current: line behind by 30.

**Sequence ACB:** replace +30 by −30, and order of the angles is exchanged. A motor would turn the other way.

**Transformer Dy11** makes just these 30° ✓.
:::remember **V_L = √3 V_ph, 30° ahead (ABC).**
```

## Delta (Δ) connection

Now join the three coils (or loads) **end to end in a closed ring**, like a triangle. Each corner of the triangle goes out as a line. There is no star point, so there is no neutral wire.

![A delta load: each load sits between two lines; the line current I_A splits at corner A into the phase currents](fig:ec11-delta-circuit)

**Voltages.** Each load sits directly across two lines. So **phase voltage = line voltage**.

**Currents.** Now the currents differ. At corner A, the line current $I_A$ comes in, the phase current $I_{CA}$ also comes in (from side CA), and the phase current $I_{AB}$ goes out (into side AB). KCL at the corner:

$$I_A + I_{CA} = I_{AB} \quad\Rightarrow\quad I_A = I_{AB} - I_{CA}$$

This is the same pattern as the star voltages: a difference of two equal arrows 120° apart. Take $I_{AB} = I\angle0^\circ$; for sequence ABC, $I_{BC} = I\angle-120^\circ$ and $I_{CA} = I\angle120^\circ = I(-0.5 + j0.866)$:

$$I_A = I - I(-0.5 + j0.866) = I(1.5 - j0.866) = \sqrt3\,I\angle-30^\circ$$

In the picture, $-I_{CA}$ points at −60°. Adding it to $I_{AB}$ gives the diagonal of a rhombus: $\sqrt3$ times as long, lying 30° **behind** $I_{AB}$.

![Phasor subtraction in a delta: I_A = I_AB + (-I_CA) is √3 times I_AB and lags it by 30 degrees](fig:ec11-delta-phasor)

```formula
**Delta (Δ):**
$$V_L = V_{ph}, \qquad I_L = \sqrt3\,I_{ph}$$
Sequence ABC: $I_A = \sqrt3\,I_{AB}\angle-30^\circ$ (line current **lags** its phase current by 30°).
```

Notice the mirror image. In star, voltages get the $\sqrt3$ and currents stay equal. In delta, currents get the $\sqrt3$ and voltages stay equal. The reason is the same in both: a line quantity is the **difference of two phase quantities** 120° apart.

A delta of **source** windings is a closed loop. Does a current race round it with no load? No: the loop voltage is $V_A + V_B + V_C = 0$ for a balanced set, so nothing pushes a current round the ring.

## Power in a three-phase load

Each phase is a plain single-phase load: power $V_{ph}I_{ph}\cos\phi$. The three phases are equal, so the total is three times one phase:

$$P = 3\,V_{ph}I_{ph}\cos\phi$$

Usually we know the **line** values (they are what meters on the lines show). Put them in:
- **Star:** $V_{ph} = V_L/\sqrt3$, $I_{ph} = I_L$. So $P = 3\cdot\dfrac{V_L}{\sqrt3}\cdot I_L\cos\phi = \sqrt3\,V_LI_L\cos\phi$ (because $3/\sqrt3 = \sqrt3$).
- **Delta:** $V_{ph} = V_L$, $I_{ph} = I_L/\sqrt3$. So $P = 3\cdot V_L\cdot\dfrac{I_L}{\sqrt3}\cos\phi = \sqrt3\,V_LI_L\cos\phi$.

The **same formula for both**. In the same way, reactive power uses $\sin\phi$ and apparent power drops the angle.

```formula
**Power of a balanced three-phase load (star or delta):**
$$P = \sqrt3\,V_LI_L\cos\phi\ \ (\text{W}), \qquad Q = \sqrt3\,V_LI_L\sin\phi\ \ (\text{var}), \qquad S = \sqrt3\,V_LI_L\ \ (\text{VA})$$
$\phi$ = angle between the **phase** voltage and the **phase** current = angle of the load impedance.
```

```watchout
- $\phi$ is **not** the angle between the line voltage and the line current. In a star, the line voltage is 30° away from the phase voltage, so the angle between $V_L$ and $I_L$ is $30^\circ \pm \phi$. At unity pf that angle is **30°**, not 0°.
- Never put the line voltage across a star impedance. Each star impedance has only $V_L/\sqrt3$ across it.
```

```example Star load on a 400 V supply
:::given
Balanced star load, $\given{Z = 10\angle36.87^\circ\ \Omega}$ per phase, on a $\given{400\ \text{V}}$ (line) supply.
:::find
Line current $\find{I_L}$, power $\find{P}$ and reactive power $\find{Q}$.
:::idea Take one phase alone, with its 231 V. What is found there is true for all three; then times 3.
:::step Phase voltage in star: $400/\sqrt3$
$230.9$ V
:::step Phase current $= V_{ph}/|Z|$: $230.9/10$
$23.09$ A
:::step Star: line current = phase current
$I_L = 23.09$ A
:::step $\cos36.87^\circ$ and $\sin36.87^\circ$ (the 3-4-5 triangle)
$0.8$ and $0.6$
:::step $\sqrt3V_LI_L$: $1.732\times400\times23.09$
$16\,000$ VA
:::step $P = 16\,000\times0.8$
$12\,800$ W
:::step $Q = 16\,000\times0.6$
$9600$ var
:::answer
$\ans{I_L = 23.1\ \text{A}}$, $\ans{P = 12.8\ \text{kW}}$, $\ans{Q = 9.6\ \text{kvar}}$.
Sense check by heat in the resistance: $R = 10\times0.8 = 8\ \Omega$, and $3\times23.09^2\times8 = 3\times533.3\times8 = 12\,800$ W ✓.
:::more **Look at one brother and you know all three.**

**Wrong turns**
- 400/10 = 40 A: that is the delta.
- P = 3 · 400 · 23.1 · 0.8: √3 used wrongly.
- 53° for the angle.

**Second way:** P = V_L²cos φ/|Z| = 160,000 · 0.8/10 = 12.8 kW ✓: no current needed: quickest.

**S = V_L²/|Z|** = 16 kVA for a star of Z; 3V_L²/|Z| for a delta ✓ two formulas worth keeping.

**Improve pf to 1:** three capacitors in star: Q per phase 3.2 kvar: C = 3200/(314 · 230.9²) = 191 µF; in delta only 64 µF, but for 400 V ✓ favourite follow-up.

**Current after that:** 18.5 A.

**Energy per 10 h:** 128 kWh.

**Neutral current:** zero: the wire may be missing: result the same ✓.

**R = 8, X = 6 Ω: L = 19.1 mH.**
:::remember **Star: I_L = I_ph, V_ph = V_L/√3.**
```

```example The same three impedances in delta
:::given
The same three $\given{10\angle36.87^\circ\ \Omega}$ impedances, now in **delta** on $\given{400\ \text{V}}$.
:::find
Phase current, line current and power.
:::idea The same impedances now feel the full 400 V. √3 more voltage, √3 more current, and the line carries √3 more again.
:::step Delta: each impedance has the full line voltage
$V_{ph} = 400$ V
:::step Phase current $400/10$
$40$ A
:::step Line current $= \sqrt3\times40$
$69.28$ A
:::step $P = 3I_{ph}^2R = 3\times40^2\times8$
$3\times1600\times8 = 38\,400$ W
:::answer
$I_{ph} = 40$ A, $\ans{I_L = 69.3\ \text{A}}$, $\ans{P = 38.4\ \text{kW}}$.
Sense check: $38.4/12.8 = 3$. In delta each impedance gets $\sqrt3$ times the voltage, so $(\sqrt3)^2 = 3$ times the power. **The same impedances take 3 times the power in delta as in star.** (Star-delta starters of motors use exactly this to cut the starting current.)
:::more **The same three lamps, now each hung between two full ropes.**

**Wrong turns**
- 40 A as line current.
- P = 3 · 69.3² · 8: line current put into the phase.
- 12.8 · √3.

**Second way:** delta 10 Ω = star 10/3 Ω: 230.9/3.333 = 69.3 A ✓.

**Three factors to keep apart:** voltage √3, winding current √3, line current 3, power 3 ✓.

**Star-delta starter:** begins with ⅓ of line current and torque: this example read backward ✓.

**Danger:** a motor made for star at 400 V (plate 230/400 V) connected in delta burns: three times the heat.

**Heater with a switch star/delta:** two heat levels 1 : 3 ✓ kitchen stoves, ovens.

**One delta side burnt out:** power ⅔: 25.6 kW; one star arm burnt out (no neutral): ½: 6.4 kW ✓ nice comparison: asked often.
:::remember **Delta: I_L = √3 I_ph. Power three times star.**
```

```example Angle between line voltage and line current at unity pf
:::given
A balanced star load at unity power factor ($\phi = 0$), sequence ABC.
:::find
The angle between the line voltage $V_{AB}$ and the line current $I_A$.
:::idea The power factor speaks about **phase** quantities. The line voltage is already 30° ahead of the phase voltage.
:::step Unity pf: $I_A$ is in phase with the **phase** voltage $V_{AN}$
angle of $I_A$ = angle of $V_{AN}$
:::step Star, ABC: $V_{AB}$ is 30° ahead of $V_{AN}$
so $V_{AB}$ is 30° ahead of $I_A$
:::answer
$\ans{30^\circ}$, not 0°. A common trap: "unity pf" is about phase quantities, not line quantities.
:::more **Two clocks that differ by half an hour,** though both are right.

**Wrong turns**
- 0°.
- 60°.
- Sign: V_AB is ahead ✓; V_AC would be 30° behind.

**With φ lagging:** 30° + φ between V_AB and I_A; between V_CB and I_C: 30° − φ: just the two wattmeters ✓: the next examples grow from this one.

**When are V_AB and I_A in phase?** Load leading by 30° ✓: pf 0.866 leading.

**For a delta load:** looks from outside like a star: same 30° ✓.

**Protection relays** use it: "90° connection": I_A with V_BC: at unity pf 90° apart; at a fault (current lags a lot) nearly in phase: strong torque.

**Exam wording:** "unity pf load: angle between line voltage and line current?" one mark, 10 seconds.

**Thyristor bridges:** firing angle counted from the crossing of phase voltages = 30° after zero ✓ the same 30.
:::remember **Unity pf: V_L and I_L still 30° apart.**
```

## The per-phase method and star-delta conversion

A balanced circuit is really three identical single-phase circuits, 120° apart. So we solve **one phase** and get the other two by shifting the angle by ±120°. To do that easily, we like every part to be in **star**, so that one phase is a simple loop from a line to the neutral.

**Changing a balanced delta into an equal star.** The equal star must take the **same line current** from the same lines.
- Delta of $Z_\Delta$: phase current $V_L/|Z_\Delta|$, so line current $= \sqrt3V_L/|Z_\Delta|$.
- Star of $Z_Y$: line current $= \dfrac{V_L/\sqrt3}{|Z_Y|}$.

Set them equal: $\dfrac{\sqrt3V_L}{|Z_\Delta|} = \dfrac{V_L}{\sqrt3|Z_Y|}$. Cross-multiply: $3|Z_Y| = |Z_\Delta|$. The angle stays the same (both draw current at the same power factor).

You can also get it from the delta-star formula of Chapter 4: $Z_Y = \dfrac{Z_\Delta\cdot Z_\Delta}{Z_\Delta + Z_\Delta + Z_\Delta} = \dfrac{Z_\Delta^2}{3Z_\Delta} = \dfrac{Z_\Delta}{3}$.

```formula
**Balanced star-delta conversion:**
$$Z_Y = \frac{Z_\Delta}{3}, \qquad Z_\Delta = 3Z_Y$$
```

![Per-phase method: change each delta into an equal star of Z_Δ/3, then solve one phase as a single loop with V_ph = V_L/√3](fig:ec11-per-phase)

```remember
**Per-phase method, step by step:**
1. Change every delta (load or source) into its equal star: $Z_Y = Z_\Delta/3$.
2. Draw one phase: source $V_{ph} = V_L/\sqrt3$, then the line impedance and the star load impedances in series (and in parallel where two loads sit on the same lines). The neutral joins the star points; it carries no current.
3. Solve this single-phase circuit for $I_L$.
4. Power of all three phases $= 3\times$ (one phase). Currents in phases B and C: shift the angle by −120° and +120°.
5. If you need the current **inside** an original delta, divide the line current by $\sqrt3$.
```

<!-- paper: 2022 -->
```example A delta load and a star load on the same lines
:::given
A $\given{173.2\ \text{V}}$ ($= 100\sqrt3$ V) three-phase supply feeds two balanced loads at once: a delta of $\given{Z_1 = 9 + j12\ \Omega}$ per phase and a star of $\given{Z_2 = 3 + j4\ \Omega}$ per phase.
:::find
The current in each supply line.
:::idea Turn the delta into a star (a third), then both loads lie side by side in each phase.
:::step Delta to star: $Z_1/3$
$(9 + j12)/3 = 3 + j4\ \Omega$
:::step Per phase, two equal $3 + j4$ in parallel: half of one
$1.5 + j2\ \Omega$
:::step Size: $\sqrt{1.5^2 + 2^2} = \sqrt{2.25 + 4}$
$\sqrt{6.25} = 2.5\ \Omega$
:::step Phase voltage: $173.2/\sqrt3$
$100$ V
:::step Line current $100/2.5$
$40$ A
:::answer
$\ans{I_L = 40\ \text{A}}$.
Sense check by loads: the star takes $100/5 = 20$ A; the delta takes $\sqrt3\times(173.2/15) = \sqrt3\times11.55 = 20$ A; both at the same angle (53.13°), so they add straight: 40 A ✓. Using 173.2 V across a star impedance would give an answer $\sqrt3$ times too big.
:::more **Translate both into one language (star), then simply add.**

**Wrong turns**
- Delta and star put in parallel directly: (9 + j12) ∥ (3 + j4).
- 173.2/2.5 = 69.
- Currents 11.55 + 20: the delta's phase current without √3.

**Why may they be added as numbers?** Both have 53.13°: same angle; otherwise as phasors ✓.

**Power:** 3 · 40² · 1.5 = 7.2 kW; Q = 9.6 kvar ✓ 3-4-5.

**Star points:** the star point of the real star and the imagined centre of the delta have the same potential (balance): so they may be joined in thought ✓.

**Line impedance added:** e.g. 0.5 + j0: per phase 2 + j2: 100/2.83 = 35.4 A: only in the star picture is this so easy ✓.

**Capacitors for unity:** 9.6 kvar: per phase 3.2 kvar.

**173.2 = 100√3:** sign of the examiner: phase voltage 100.
:::remember **Two loads: all in star first.**
```

## The two-wattmeter method

### What a wattmeter reads

A wattmeter has two coils. The **current coil** (CC) is put in series with a line, so it carries a current $I$. The **pressure coil** (PC) is put across two points, so it feels a voltage $V$. The pointer settles at the average of $v\times i$:

$$W = V\,I\cos(\text{angle between that } V \text{ and that } I)$$

The meter does not know or care whether $V$ is a phase or a line voltage. It just multiplies what its two coils see. Keep this in mind; it is the key to the whole method.

### Why two meters are enough for any 3-wire load (Blondel)

Put meter $W_1$ with its current coil in line A and its pressure coil from A to C. Put $W_2$ with its current coil in line B and its pressure coil from B to C. Line C has no meter.

![Two-wattmeter connection: current coils in lines A and B, both pressure coils going to the common line C](fig:ec11-twowatt-circuit)

The power taken by the load at any instant, measured from any point N (real or imaginary), is

$$p = v_{AN}i_A + v_{BN}i_B + v_{CN}i_C$$

With only three wires, KCL says $i_A + i_B + i_C = 0$, so $i_C = -i_A - i_B$. Put it in:

$$p = v_{AN}i_A + v_{BN}i_B - v_{CN}i_A - v_{CN}i_B = (v_{AN} - v_{CN})\,i_A + (v_{BN} - v_{CN})\,i_B = v_{AC}\,i_A + v_{BC}\,i_B$$

The first term is exactly what $W_1$ multiplies ($v_{AC}$ and $i_A$). The second is what $W_2$ multiplies. So $W_1 + W_2$ = total power, **for any 3-wire load, star or delta, balanced or not**. We never needed the neutral.

### The two readings for a balanced load

Now take a balanced load with load angle $\phi$ (lagging), sequence ABC. Use the star picture: $V_{AN}$ at 0°, so $I_A$ at $-\phi$ and $I_B$ at $-120^\circ - \phi$. The line voltages, from the star rule (each $\sqrt3V_{ph}$, 30° ahead of its own phase voltage):
- $V_{AC} = -V_{CA}$. $V_{CA}$ is 30° ahead of $V_{CN}$ (at 120°), so at 150°; reversing it adds 180°: $V_{AC}$ is at **−30°**.
- $V_{BC}$ is 30° ahead of $V_{BN}$ (at −120°), so at **−90°**.

**$W_1$:** $V_{AC}$ at −30°, $I_A$ at $-\phi$. The angle between them is $\phi - 30^\circ$. So $W_1 = V_LI_L\cos(\phi - 30^\circ) = V_LI_L\cos(30^\circ - \phi)$ (a cosine does not care about the sign of its angle).

**$W_2$:** $V_{BC}$ at −90°, $I_B$ at $-120^\circ - \phi$. The angle between them is $(-90^\circ) - (-120^\circ - \phi) = 30^\circ + \phi$. So $W_2 = V_LI_L\cos(30^\circ + \phi)$.

![Phasors for the two-wattmeter method: W1 sees V_AC and I_A at an angle φ − 30°, W2 sees V_BC and I_B at an angle 30° + φ](fig:ec11-twowatt-phasor)

```formula
**Two wattmeters, balanced load, lagging angle $\phi$:**
$$W_1 = V_LI_L\cos(30^\circ - \phi), \qquad W_2 = V_LI_L\cos(30^\circ + \phi)$$
(For a leading load the two expressions swap meters: the other meter becomes the bigger one.)
```

### Total power, reactive power and power factor from the two readings

**Add them.** Use $\cos(X - Y) + \cos(X + Y) = 2\cos X\cos Y$ with $X = 30^\circ$, $Y = \phi$:

$$W_1 + W_2 = V_LI_L\cdot2\cos30^\circ\cos\phi = V_LI_L\cdot2\cdot\frac{\sqrt3}{2}\cos\phi = \sqrt3V_LI_L\cos\phi = P$$

**Subtract them.** Use $\cos(X - Y) - \cos(X + Y) = 2\sin X\sin Y$:

$$W_1 - W_2 = V_LI_L\cdot2\sin30^\circ\sin\phi = V_LI_L\cdot2\cdot\frac12\sin\phi = V_LI_L\sin\phi$$

Multiply by $\sqrt3$ and you get the reactive power $Q = \sqrt3V_LI_L\sin\phi$. Finally $\tan\phi = Q/P$:

```formula
$$P = W_1 + W_2, \qquad Q = \sqrt3\,(W_1 - W_2), \qquad \tan\phi = \sqrt3\,\frac{W_1 - W_2}{W_1 + W_2}$$
Power factor $= \cos\phi$. (The $P$ result holds for any 3-wire load; the $Q$ and $\tan\phi$ results need a **balanced** load.)
```

### What the readings tell you: the special cases

$W_2 = V_LI_L\cos(30^\circ + \phi)$ falls as $\phi$ grows. A cosine becomes zero at 90° and negative beyond. So watch $30^\circ + \phi$:

![W1 and W2 against the load angle: equal at pf 1, ratio 2 to 1 at pf 0.866, W2 zero at pf 0.5, W2 negative below pf 0.5](fig:ec11-twowatt-graph)

- **pf = 1** ($\phi = 0$): $W_1 = W_2 = V_LI_L\cos30^\circ$. **Equal readings.**
- **pf = 0.866** ($\phi = 30^\circ$): $W_1 = V_LI_L\cos0^\circ = V_LI_L$, $W_2 = V_LI_L\cos60^\circ = 0.5V_LI_L$. **Ratio 2 : 1.**
- **pf = 0.5** ($\phi = 60^\circ$): $W_2 = V_LI_L\cos90^\circ = 0$. **One meter reads zero**; the other reads the whole power.
- **pf below 0.5** ($\phi > 60^\circ$): $30^\circ + \phi > 90^\circ$, so the cosine is negative. **$W_2$ reads negative.** The pointer tries to move below zero. In practice you reverse that meter's current-coil (or pressure-coil) connection to get an upscale reading, and then **count it as negative** in every formula.
- **pf = 0** ($\phi = 90^\circ$): $W_1 = V_LI_L\cos(-60^\circ) = +0.5V_LI_L$, $W_2 = V_LI_L\cos120^\circ = -0.5V_LI_L$. **Equal and opposite**: total power zero, as it must be for a pure reactance.

```remember
| pf | $\phi$ | Readings |
|---|---|---|
| 1 | 0° | equal |
| 0.866 | 30° | ratio 2 : 1 |
| 0.5 | 60° | one reads **zero** |
| below 0.5 | above 60° | one reads **negative** (reverse its coil, take it as negative) |
| 0 | 90° | equal and opposite |
```

```example Readings from a known load
:::given
Balanced load on $\given{V_L = 400\ \text{V}}$, $\given{I_L = 10\ \text{A}}$, pf $\given{0.8}$ lagging.
:::find
$\find{W_1}$, $\find{W_2}$, and check their sum.
:::idea The two meters see angles of 30° − φ and 30° + φ. So they differ, but their sum is the total.
:::step $\phi = \cos^{-1}0.8$
$36.87^\circ$
:::step $V_LI_L = 400\times10$
$4000$ VA
:::step $W_1$: angle $30^\circ - 36.87^\circ$
$-6.87^\circ$, $\cos(-6.87^\circ) = 0.9928$
:::step $W_1 = 4000\times0.9928$
$3971$ W
:::step $W_2$: angle $30^\circ + 36.87^\circ$
$66.87^\circ$, $\cos66.87^\circ = 0.3928$
:::step $W_2 = 4000\times0.3928$
$1571$ W
:::step Sum
$3971 + 1571 = 5542$ W
:::answer
$\ans{W_1 = 3971\ \text{W}}$, $\ans{W_2 = 1571\ \text{W}}$.
Sense check: $\sqrt3\times400\times10\times0.8 = 1.732\times3200 = 5542$ W ✓.
:::more **Two witnesses who see the same event from different sides:** neither alone is right, but their sum is.

**Wrong turns**
- Each reads half: only at pf 1.
- Both with cos(30° + φ).
- 4000 · 0.8 = 3200.

**Difference:** 3971 − 1571 = 2400 = V I sin φ ✓: × √3 = 4157 var = √(6928² − 5542²) ✓.

**Table for V_L I_L = 1**

| pf | W₁ | W₂ |
|---|---|---|
| 1 | 0.866 | 0.866 |
| 0.866 | 1 | 0.5 |
| 0.8 | 0.993 | 0.393 |
| 0.5 | 0.866 | 0 |
| 0 | 0.5 | −0.5 |

✓.

**Which one is larger?** Lagging load: the meter whose voltage lags its partner; leading: they change places ✓.

**The sum is right** also for unbalanced loads, as long as there is no neutral: Blondel; pf formula only for balanced.
:::remember **W₁ + W₂ = P.**
```

```example Power factor from a 2 : 1 ratio
:::given
Two-wattmeter readings $\given{W_1 = 8\ \text{kW}}$ and $\given{W_2 = 4\ \text{kW}}$ on a balanced load.
:::find
Total power, reactive power and power factor.
:::idea The sum tells P, the difference tells Q. The larger the difference, the poorer the power factor.
:::step $P = W_1 + W_2$
$8 + 4 = 12$ kW
:::step $W_1 - W_2$
$8 - 4 = 4$ kW
:::step $Q = \sqrt3\times4$
$6.93$ kvar
:::step $\tan\phi = \sqrt3\times4/12$
$1.732/3 = 0.577$
:::step $\phi = \tan^{-1}0.577$
$30^\circ$
:::step $\cos30^\circ$
$0.866$
:::answer
$\ans{P = 12\ \text{kW}}$, $\ans{Q = 6.93\ \text{kvar}}$, $\ans{\text{pf} = 0.866}$. Any 2 : 1 ratio gives 0.866, as the table says ✓.
:::more **A see-saw:** the more it tilts, the more reactive power.

**Wrong turns**
- pf = 4/8 = 0.5.
- Factor √3 forgotten: tan φ = 0.333: 0.949: the common slip.
- Q = 4.

**Table to know**

| W₂/W₁ | pf |
|---|---|
| 1 | 1 |
| ½ | 0.866 |
| 0 | 0.5 |
| −½ | 0.189 |
| −1 | 0 |

✓ (−½: tan φ = √3 · 1.5/0.5 = 5.2).

**S** = √(12² + 6.93²) = 13.86 kVA = 8√3 ✓: at pf 0.866 W₁ = V I: so V I = 8 kVA.

**Lagging or leading?** The numbers alone cannot say: put a capacitor in parallel: if the difference shrinks: lagging ✓ MCQ.

**Direct formula:** pf = (1 + r)/(2√(1 − r + r²)), r = W₂/W₁: r = ½: 1.5/(2 · 0.866) = 0.866 ✓.
:::remember **tan φ = √3 (W₁ − W₂)/(W₁ + W₂). 2 : 1 → 0.866.**
```

```example One meter reads negative
:::given
On a balanced load, $W_1 = 5$ kW. $W_2$ gave a backward kick; after reversing its current coil it read 1 kW. So $\given{W_2 = -1\ \text{kW}}$.
:::find
Total power and power factor.
:::idea A meter that had to be reversed counts as minus. So sum and difference change places in size.
:::step $P = W_1 + W_2 = 5 + (-1)$
$4$ kW
:::step $W_1 - W_2 = 5 - (-1)$
$6$ kW
:::step $\tan\phi = \sqrt3\times6/4 = 10.39/4$
$2.598$
:::step $\phi = \tan^{-1}2.598$
$68.95^\circ$
:::step $\cos68.95^\circ$
$0.359$
:::answer
$\ans{P = 4\ \text{kW}}$, $\ans{\text{pf} = 0.36}$ lagging.
Sense check: a negative reading means pf below 0.5, and 0.36 is below 0.5 ✓. Forgetting the minus sign gives $P = 6$ kW and pf 0.76, both wrong.
:::more **A helper who pulls backward** counts against you.

**Wrong turns**
- 6 kW and 0.76.
- 4/6 as pf.
- "A wrong connection": no: it is physics below pf 0.5 ✓.

**By the table formula:** r = −0.2: 0.8/(2√1.24) = 0.359 ✓.

**Q** = 10.39 kvar; S = 11.1 kVA.

**Where does it happen?** Motor without load: pf 0.1 to 0.3: always one negative meter ✓: no-load test of induction motors: P = W₁ − |W₂|.

**Which coil to turn?** Current coil or pressure coil: one of them; many meters have a switch.

**After correction to pf 0.9:** Q must fall to 1.94 kvar: capacitor 8.45 kvar ✓.

**Digital meters** simply show the minus.

**Exam wording:** "after reversing the current coil" or "after reversing the connection": both mean minus.
:::remember **One negative: pf below 0.5.**
```

```example One meter reads zero
:::given
In a two-wattmeter test one meter reads zero.
:::find
The power factor.
:::idea cos(30° + φ) is zero at 60°.
:::step Zero reading: $W_2 = V_LI_L\cos(30^\circ + \phi) = 0$
$30^\circ + \phi = 90^\circ$
:::step So
$\phi = 60^\circ$
:::answer
$\ans{\text{pf} = \cos60^\circ = 0.5}$. By the tan formula: $\tan\phi = \sqrt3(W_1 - 0)/(W_1 + 0) = \sqrt3$, so $\phi = 60^\circ$ ✓.
:::more **One witness looks exactly sideways and sees nothing.**

**Wrong turns**
- Unity: both equal.
- 0.866.
- "Meter broken."

**Leading 60°** as well: then the other meter is zero ✓: pf 0.5 in both cases.

**The working meter shows all:** P = V I cos 30° = 0.866 V I: check: √3 · V I · 0.5 = 0.866 ✓.

**Numbers:** 400 V, 10 A: 3464 W and 0.

**Range picture:**
- pf above 0.5: both positive
- pf 0.5: one zero
- pf below 0.5: one negative ✓

**A second possible zero:** φ = −60°.

**R and X:** X = 1.73 R.

**Question style:** "ratio of the readings for pf 0.5?" infinite or 0. And "at which pf is one twice the other?" 0.866 ✓: three questions, one formula cos(30° ± φ).
:::remember **One meter 0: pf 0.5. Both equal: pf 1.**
```

### Reactive power with one wattmeter

A single wattmeter can measure the reactive power of a balanced load. Put its current coil in line A and its pressure coil **across the other two lines**, B and C. It multiplies $V_{BC}$ and $I_A$. From the phasor picture above, $V_{BC}$ is at −90° and $I_A$ at $-\phi$; the angle between them is $90^\circ - \phi$. So

$$W = V_LI_L\cos(90^\circ - \phi) = V_LI_L\sin\phi$$

```formula
**One-wattmeter reactive power (balanced load):** current coil in line A, pressure coil across lines B and C:
$$W = V_LI_L\sin\phi, \qquad Q = \sqrt3\,W$$
```

```example Reactive power from one meter
:::given
A wattmeter with its current coil in line A and its pressure coil across B and C reads $\given{2\ \text{kW}}$ (balanced load).
:::find
The reactive power of the load.
:::idea This meter's voltage comes from the two **other** lines, turned by 90°. So it measures the reactive part.
:::step $Q = \sqrt3\times W$
$1.732\times2$
:::step Multiply
$3.464$ kvar
:::answer
$\ans{Q = 3.46\ \text{kvar}}$. The meter's scale says "watts", but connected this way it measures $V_LI_L\sin\phi$, which is a reactive quantity.
:::more **A man who looks sideways sees the width, not the length.**

**Wrong turns**
- 2 kvar.
- 2/√3.
- 6 kvar: 3 · 2.

**Why?** V_BC is at right angles to V_A: V_BC · I_A · cos(90° − φ) = V_L I_L sin φ; total Q = √3 V_L I_L sin φ ✓.

**Compared with two meters:** W₁ − W₂ = V_L I_L sin φ: the same number: 2 ✓: this one meter shows the difference directly.

**Sign:** positive for lagging, negative for leading (sequence ABC) ✓: so it also tells which; with the sequence exchanged the sign turns.

**Total P** from one meter: phase A with neutral: 3 × reading.

**Unbalanced:** not valid.

**pf with P = 4 kW:** tan φ = 0.866: 0.756.

**Unity pf:** reads zero ✓: used to adjust synchronous motors.
:::remember **Q = √3 × reading.**
```

## How the exam asks it

```remember
- Balanced set: equal sizes, 120° apart; the three always add to zero.
- Balanced three-phase power is **constant**: $p = 3V_{ph}I_{ph}\cos\phi$. Single-phase power pulses at $2f$.
- Three-phase needs **75%** of the copper of single-phase for the same job.
- Sequence ABC: B lags A by 120°. Swapping two lines reverses a motor.
- Star: $V_L = \sqrt3V_{ph}$ (leading by 30° for ABC), $I_L = I_{ph}$. Delta: $V_L = V_{ph}$, $I_L = \sqrt3I_{ph}$ (lagging by 30° for ABC).
- $P = \sqrt3V_LI_L\cos\phi$ for both; $\phi$ = phase angle of the load. At upf, $V_L$ and $I_L$ are 30° apart.
- $Z_Y = Z_\Delta/3$. Same impedances take 3 times the power in delta as in star.
- Two wattmeters: $W_{1,2} = V_LI_L\cos(30^\circ \mp \phi)$; $P = W_1 + W_2$; $Q = \sqrt3(W_1 - W_2)$; $\tan\phi = \sqrt3\dfrac{W_1 - W_2}{W_1 + W_2}$.
- pf 1: equal. pf 0.866: 2 : 1. pf 0.5: one reads zero. pf below 0.5: one reads negative. pf 0: equal and opposite.
- One wattmeter with PC across the other two lines reads $V_LI_L\sin\phi$; $Q = \sqrt3W$.
```

```watchout
- Use $V_L/\sqrt3$ across a **star** impedance, the full $V_L$ across a **delta** impedance.
- A negative wattmeter reading must enter the formulas **with its minus sign**.
- The 30° shift between line and phase quantities flips sign with the sequence (ABC: line voltage leads; ACB: it lags).
```

**Typical GATE-style question:** In the two-wattmeter method one wattmeter reads zero. The power factor is (A) 1 (B) 0.866 (C) 0.5 (D) 0. Answer: (C), because $W_2 = V_LI_L\cos(30^\circ + \phi) = 0$ needs $\phi = 60^\circ$.
