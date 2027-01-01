## The story of this chapter

Picture a power station at one end of a line and a town at the other end. The station is the **sending end** (S). The town is the **receiving end** (R). Between them is a few kilometres, or a few hundred kilometres, of aluminium wire hung on towers.

The town does not care about the wire. It cares about three things, and these three things are what "performance of a line" means:

1. **Steady voltage.** When the evening load comes on, does the town's voltage fall a lot? (This is **voltage regulation**.)
2. **Little waste.** How much of the station's power is lost as heat in the wire on the way? (This is **efficiency**.)
3. **Enough power.** How much power can the line carry at all? (This is the **power limit**, in topic 4.)

To answer these, we cannot work with towers and wires. We need a **circuit** that behaves like the line. So the first job is to ask: electrically, what is a line made of?

## What a line is made of: the four line constants

Take one wire of the line and look at it carefully. Four things happen in it.

**1. The wire heats up: resistance $R$.** Aluminium is a good conductor, but not a perfect one. Current pushing through it loses some energy as heat, like water losing pressure to friction in a long pipe. That loss is $I^2R$. The resistance sits **in the path of the current**, so it is in **series**.

**2. The wire has a magnetic field around it: inductance $L$.** Any current makes a magnetic field around the wire. With AC this field grows and shrinks 50 times a second, and a changing field induces a voltage that opposes the current. So the wire behaves like a coil. Its opposition is the reactance $X_L = 2\pi fL$ ($f$ = 50 Hz). The load current flows through it, so it is also in **series**. On an overhead line $X_L$ is usually several times $R$, so **inductance causes most of the voltage drop**.

**3. Two wires with air between them: capacitance $C$.** A capacitor is just two conductors with an insulator between them. A line has exactly that: two conductors (or a conductor and the earth) with air between them. So the whole line is a very long, thin capacitor. Under AC this capacitor keeps charging and discharging, and that needs a current, called the **charging current**. It flows **across the air, from the wire to the other wire (or to earth)**, not along the wire. So $C$ is in **shunt**.

**4. A little current leaks over the insulators: conductance $G$.** Dirty or wet insulators, and corona on very high voltage lines, let a tiny current leak to the tower. This also goes from the wire to earth, so it is in **shunt** too. It is so small that we almost always drop it.

![The four line constants for one small piece of line: R and L in series, C and G in shunt](fig:c-ps6-four-constants)

```definition
The **line constants** are $R$, $L$, $C$ and $G$, given **per km of line, per phase**:
- **Series:** resistance $R$ (Ω) and inductance $L$ (H). The load current flows through them.
- **Shunt:** capacitance $C$ (F) and conductance $G$ (S). They connect the wire to neutral and let a current flow across.
They are spread evenly along the whole length: every kilometre has its own small share of all four.
```

Why do we care whether a part is "series" or "shunt"? Because it decides **which current flows through it**. A series part carries the load current, so its effect grows with the load. A shunt part feels the voltage, so its effect is there even at no load. Keep this in mind: the whole chapter grows out of it.

## Why the length of the line matters

If the capacitance is always there, why do we sometimes ignore it? Because what matters is **how big the charging current is compared with the load current**. Let us actually measure it on two lines.

The charging current of a capacitor is $I_C = V/X_C = V\cdot 2\pi f C$. So it grows with the **voltage** $V$, and with the **total capacitance** $C$, which grows with the **length**. A typical overhead line has about 0.01 µF per km.

```example Charging current: a short line and a long line
:::given
Line A: 33 kV, 30 km. Line B: 400 kV, 300 km. Both about 0.01 µF/km, 50 Hz ($2\pi f \approx 314$).
:::find
The charging current of each line, compared with a normal load current.
:::idea Compare the charging current with the load current. When it is tiny, forget it.
:::step Line A total capacitance
$0.01\times30 = 0.3\ \mu\text{F}$
:::step Line A: $2\pi fC = 314\times0.3\times10^{-6}$
$9.4\times10^{-5}$ S
:::step Line A phase voltage $= 33/\sqrt3$
$19$ kV
:::step Line A: $I_C = 19000\times9.4\times10^{-5}$
$1.8$ A
:::step Line B total capacitance
$0.01\times300 = 3\ \mu\text{F}$
:::step Line B: $2\pi fC = 314\times3\times10^{-6}$
$9.4\times10^{-4}$ S
:::step Line B phase voltage $= 400/\sqrt3$
$231$ kV
:::step Line B: $I_C = 231000\times9.4\times10^{-4}$
$217$ A
:::answer
Line A: about 2 A, while its load current is a few hundred amperes. Ignoring it changes nothing.
Line B: about 220 A, the same size as a real load current. Ignoring it would be a big mistake.
The reason: line B has 10 times the length **and** 12 times the voltage, so about 120 times the charging current.
:::more **A garden hose and a city main:** both must first be filled, but only for the second does the filling matter.

**Wrong turns**
- Line voltage in I_C: 3.1 A and 375 A.
- "Low voltage, so more current": charging current **grows** with voltage.
- Capacitance per phase and between lines mixed.

**Borders to remember:** short up to 80 km (or below 66 kV), medium 80 to 250, long above 250 km.

**A cable is another matter:** about 0.2 to 0.3 µF/km: 25 times more: a 33 kV cable of 30 km takes about 45 A: there even 30 km is not "short". A 400 kV cable of 40 km is full with its own charging current: that is why long sea cables are dc.

**In numbers of power:** line B: √3 × 400 × 217 = 150 MVAr made by the line itself: needs shunt reactors at light load.

**Quick rule:** 400 kV overhead: about 0.5 MVAr per km.
:::remember **Short: below 80 km, C left out.**
```

So the rule is not about kilometres for their own sake. **Longer and higher-voltage lines have more charging current, so their capacitance matters more.** That gives three classes of line:

```formula
| Class | Length (approx.) | Voltage (approx.) | Capacitance | Model used |
|---|---|---|---|---|
| **Short** | up to 80 km | up to 20 kV | so small we drop it | only $R + jX$ in series |
| **Medium** | 80 km to 250 km | 20 kV to 100 kV | matters, but can be lumped at one or two points | nominal π or nominal T (topic 2) |
| **Long** | above 250 km | above 100 kV | must be taken as spread along the line | exact equations (topic 3) |
```

Books give slightly different limits (some say 50 km and 150 km). Do not learn the numbers alone; remember **why** the classes exist: the longer the line, the more its capacitance matters.

## The short-line circuit

In a short line we drop $C$ and $G$. Only the series part is left: $R$ and $X$ in series between the station and the load.

![The short-line circuit: a source, R and X in series, and the load](fig:c-ps6-short-circuit)

Two facts follow straight from the picture, so there is nothing to memorise:

- **The same current flows at both ends.** There is no side path for current to leave the wire, just as water in a single pipe with no taps comes out at the same flow that went in. So $I_S = I_R = I$.
- **The sending voltage is the receiving voltage plus the drop in the wire.** That is Kirchhoff's voltage law around the loop.

```formula
$$Z = R + jX \quad(\text{whole line, one phase}), \qquad I_S = I_R = I, \qquad V_S = V_R + I\,Z$$
```

**Why we always work "per phase".** A balanced three-phase line is really three identical single-phase circuits, 120° apart, sharing a neutral that carries no current. So we solve **one** phase (phase voltage = line voltage ÷ $\sqrt3$ in star) and multiply the power by 3 at the end. Mixing a line voltage with a per-phase impedance is the most common mistake in this chapter.

## Drawing the phasor diagram, one arrow at a time

$V_S = V_R + IR + jIX$ is an addition of arrows (phasors), so let us draw it. Take $V_R$ as the reference, pointing to the right.

1. **The current $I$.** A normal load (motors, fans) takes a lagging current, so $I$ is drawn **below** $V_R$, at the power factor angle $\phi_R$.
2. **The drop $IR$.** In a resistor, voltage and current are in step. So $IR$ points **the same way as $I$**. Draw it starting from the tip of $V_R$.
3. **The drop $jIX$.** In an inductor the voltage is 90° **ahead** of the current (the "j" means "turn 90° forward"). So draw $jIX$ at the tip of $IR$, at right angles to $I$.
4. **$V_S$** is the arrow from the origin to the end of the last drop.

![Phasor diagram of a short line at lagging power factor](fig:c-ps6-short-phasor)

## Why the drop is $I(R\cos\phi + X\sin\phi)$

The exact $V_S$ needs complex numbers. In an exam without a calculator we want a shortcut, and the picture gives it.

Split the total drop $IZ$ into two parts:
- the part **along** $V_R$ (it makes $V_S$ longer), and
- the part **at right angles** to $V_R$ (it only tilts $V_S$ a little).

Now find the "along" part. Split $I$ into $I\cos\phi_R$ (along $V_R$) and $I\sin\phi_R$ (90° behind $V_R$).
- $IR$ points along $I$, so its part along $V_R$ is $IR\cos\phi_R$.
- $jIX$ is $I$ turned 90° forward. Turning the piece $I\sin\phi_R$ (which is 90° behind $V_R$) forward by 90° puts it exactly on $V_R$. So $jIX$ adds $IX\sin\phi_R$ along $V_R$.

Total part along $V_R$: $\;I(R\cos\phi_R + X\sin\phi_R)$.

**Why can we ignore the sideways part?** Walk 100 m east and then 5 m north. You are $\sqrt{100^2 + 5^2} = 100.12$ m from the start. The 5 m sideways step added only 0.12 m. A small sideways step hardly changes a long distance. Here $V_S$ is long and the sideways part of $IZ$ is small, so

```formula
$$|V_S| \approx V_R + I(R\cos\phi_R + X\sin\phi_R) \qquad (\text{lagging pf})$$
$$|V_S| \approx V_R + I(R\cos\phi_R - X\sin\phi_R) \qquad (\text{leading pf: } I \text{ is above } V_R, \text{ so the } X \text{ part points backwards})$$
```

```example Sending-end voltage
:::given
Short line, per phase: $R = 3\ \Omega$, $X = 4\ \Omega$. Load: $V_R = 6000$ V (phase), $I = 100$ A at pf 0.8 lagging.
:::find
$V_S$ by the shortcut, and how good the shortcut is.
:::idea Only the parts of the drops along the voltage count much; the sideways part hardly makes it longer.
:::step $\sin\phi_R$ for pf 0.8 (the 3-4-5 triangle)
$\sin\phi_R = 0.6$
:::step $R\cos\phi_R$
$3\times0.8 = 2.4\ \Omega$
:::step $X\sin\phi_R$
$4\times0.6 = 2.4\ \Omega$
:::step Add
$2.4 + 2.4 = 4.8\ \Omega$
:::step Drop along $V_R$
$100\times4.8 = 480$ V
:::step $V_S$ by the shortcut
$6000 + 480 = 6480$ V
:::step Sideways part $= I(X\cos\phi_R - R\sin\phi_R)$
$100\times(3.2 - 1.8) = 140$ V
:::step Extra length it adds, about $(\text{sideways})^2/(2V)$
$140^2/(2\times6480) = 19600/12960 \approx 1.5$ V
:::answer
$V_S \approx 6480$ V. The exact answer is 6481.5 V: the sideways 140 V added only 1.5 V, just like the 5 m step in the walk.
:::more **Walking 480 steps forward and 140 aside:** you end nearly as far as if you had only gone forward.

**Wrong turns**
- 6000 + 100 × 5 = 6500: |Z| added as a number.
- X cos φ and R sin φ exchanged.
- Line value with phase value: here all per phase: V_S(line) = 11.2 kV.

**Regulation:** 480/6000 = 8%.

**At other power factors**

| pf | drop | regulation |
|---|---|---|
| 1 | 300 V | 5% |
| 0.8 lag | 480 | 8% |
| 0.8 lead | 0 | about 0.2% |

Here R = 3, X = 4: with 0.8 leading: 2.4 − 2.4 = 0: the zero-regulation power factor: tan φ = R/X leading.

**Loss:** 3 × 100² × 3 = 90 kW; delivered 1440 kW: 94.1%.

**If P, Q are given:** ΔV = (RP + XQ)/V: the same formula in other clothes: chapter 7.
:::remember **V_S ≈ V_R + I(R cos φ + X sin φ).**
```

## Voltage regulation: how much the town's voltage moves

Think of the water pressure at a house at the end of a long pipe. At night, when nobody uses water, the pressure is high. In the morning every house opens its taps, the flow through the pipe rises, friction in the pipe eats more pressure, and the pressure at your tap falls. **The bigger that change, the worse the supply.**

A line behaves the same way. At no load there is no current, so no drop. At full load the drop is largest. Regulation measures this change.

```definition
**Voltage regulation** is the rise in the receiving-end voltage when the full load is removed (sending-end voltage kept the same), as a fraction of the full-load receiving voltage:
$$\text{Regulation} = \frac{V_{R,\text{no load}} - V_{R,\text{full load}}}{V_{R,\text{full load}}}\times100\%$$
A **small** regulation is good: the consumer's voltage hardly changes as the load changes.
```

For a short line, at no load the current is zero, so the drop $IZ$ is zero and $V_{R,\text{no load}} = V_S$. Put that into the definition:

```formula
$$\text{Regulation (short line)} = \frac{V_S - V_R}{V_R}\times100\% \approx \frac{I(R\cos\phi_R \pm X\sin\phi_R)}{V_R}\times100\%$$
(+ for lagging, − for leading power factor)
```

In the example above, regulation $= 480/6000 = 8\%$.

## How the power factor changes regulation

The shortcut tells us everything. The drop along $V_R$ is $I(R\cos\phi \pm X\sin\phi)$. Watch what the $X$ part does as the current swings from lagging to leading:

![How the power factor of the load changes V_S compared with V_R](fig:c-ps6-pf-phasors)

- **Lagging pf.** Both terms add. Since $X$ is bigger than $R$ on most lines, $X\sin\phi$ is the big one. Regulation is **large and positive**.
- **Unity pf.** $\sin\phi = 0$, so only $IR$ is left. Regulation is **small and positive**.
- **Leading pf.** The current is now **ahead** of $V_R$, so the drop $jIX$ is turned backwards and partly **subtracts**. Regulation becomes **smaller, zero, or even negative**. Negative means the receiving voltage is **higher** than the sending voltage.

This is why capacitors at the load improve regulation: they make the total current less lagging, and the big $X\sin\phi$ term shrinks.

### Zero regulation: when does the drop vanish?

Regulation is zero when the drop along $V_R$ is zero (leading pf):

$$R\cos\phi_R - X\sin\phi_R = 0 \ \Rightarrow\ X\sin\phi_R = R\cos\phi_R \ \Rightarrow\ \tan\phi_R = \frac{R}{X}$$

**What it means in the picture:** the whole drop arrow $IZ$ stands at right angles to $V_R$ (third panel above). An arrow at right angles only tilts $V_S$; it does not make it longer.

```formula
$$\text{Zero regulation: } \tan\phi_R = \frac{R}{X}\ \text{(leading)}, \qquad \cos\phi_R = \frac{X}{\sqrt{R^2+X^2}} = \frac{X}{Z}$$
If $\theta = \tan^{-1}(X/R)$ is the line's impedance angle, then $\phi_R = 90^\circ - \theta$.
```

(Strictly, the tilt makes $V_S$ a hair longer, as in the walk, so for exactly zero the current must lead a little more. Exams always use the simple rule above.)

### Maximum regulation: when is the drop biggest?

The drop along $V_R$ is the **shadow** of the arrow $IZ$ on $V_R$. When is a shadow longest? When the arrow lies **flat along** that direction, not tilted. So the drop is largest when $IZ$ points exactly along $V_R$.

The direction of $IZ$ is the angle of $I$ plus the angle $\theta$ of $Z$. For a lagging current at $-\phi_R$, $IZ$ points at $\theta - \phi_R$. That is zero when $\phi_R = \theta$.

```formula
$$\text{Maximum regulation: } \phi_R = \theta \quad\Leftrightarrow\quad \tan\phi_R = \frac{X}{R}\ \text{(lagging)}$$
Then the whole of $IZ$ lies along $V_R$, so the drop is simply $IZ$.
```

Calculus gives the same answer: differentiate $R\cos\phi + X\sin\phi$ and set it to zero, $-R\sin\phi + X\cos\phi = 0$, so $\tan\phi = X/R$. The shadow picture gets there with no calculation.

<!-- paper: 2025 -->
```example Feeder with R/X = 5
:::given
A distribution feeder has $R/X = 5$ (mostly resistance, as low-voltage cables are).
:::find
The load power factor that gives the **maximum** voltage drop.
:::idea The drop is greatest when the load has the same angle as the line.
:::step Maximum drop when $\tan\phi = X/R$
$\tan\phi = 1/5 = 0.2$
:::step $\cos\phi = 1/\sqrt{1 + \tan^2\phi}$
$1/\sqrt{1.04}$
:::step $\sqrt{1.04} \approx 1.02$ (for small $a$, $\sqrt{1+a} \approx 1 + a/2$)
$\cos\phi \approx 1/1.02 = 0.98$
:::answer
pf ≈ 0.98 lagging. Sense check: a feeder that is mostly resistance has the angle of its $Z$ close to 0°, so its worst load is one close to unity pf ✓.
:::more **Pushing a cart just along its rails:** the push counts fully only in the direction of the rails.

**Wrong turns**
- tan φ = R/X = 5: that is for **zero** regulation (leading).
- 0.2 as the pf.
- 1: near, but not the maximum.

**Proof in one line:** R cos φ + X sin φ = Z cos(θ − φ): greatest when φ = θ, the angle of the line ✓. The greatest drop is then I·|Z|.

**For a transmission line** with X/R = 5: tan φ = 5: pf 0.196: any ordinary load is far away; there Q makes the drop.

**What does it teach?** In low-voltage networks (much R) capacitors help the voltage little; there it is **active** power that moves the voltage: solar roofs at noon push it up. In high-voltage lines (much X) it is Q.

**And minimum?** Zero at 90° − θ leading: the two special power factors belong together: learn them as a pair.
:::remember **tan φ = X/R lagging.**
```

## Line losses and efficiency

Each of the three phase wires carries current $I$ and has resistance $R$, so each heats up by $I^2R$. The total heat lost is three times that.

```formula
$$\text{Loss (3-phase)} = 3I^2R, \qquad \eta = \frac{\text{power received}}{\text{power sent}} = \frac{P_R}{P_R + 3I^2R}\times100\%$$
$R$ = resistance of one phase wire; $P_R$ = power delivered at the receiving end.
```

Now let us see **what the loss depends on**. For a 3-phase load of $S$ volt-amperes at line voltage $V_L$, the current is $I = S/(\sqrt3V_L)$. Put it in:

$$\text{Loss} = 3\left(\frac{S}{\sqrt3V_L}\right)^2R = 3\cdot\frac{S^2}{3V_L^2}\cdot R = \frac{S^2R}{V_L^2}$$

and since $S = P/\cos\phi$:

```formula
$$\text{Loss} = \frac{S^2R}{V_L^2} = \frac{P^2R}{V_L^2\cos^2\phi}$$
```

Read this one formula slowly. Three exam facts come out of it, each with its reason:
- **Loss falls as $1/V^2$.** At double the voltage the same power needs half the current, and loss goes with current squared, so it becomes one quarter. This is the whole reason for high-voltage transmission.
- **Loss rises as $1/\cos^2\phi$.** At a poor power factor the line carries extra current that does no useful work, and that current still heats the wire.
- The 3 and the $\sqrt3$ cancel, so here you use the line voltage and the resistance of one wire, with no extra "per phase" care.

```example Resistance from the loss
:::given
110 kV line, load 150 MVA, line loss 15 MW.
:::find
Resistance per phase.
:::idea Take the current out of the loss formula, and only power, voltage and R stay.
:::step Rearrange $\text{Loss} = S^2R/V_L^2$
$R = \text{Loss}\times V_L^2/S^2$
:::step Use kV and MVA directly (kV²/MVA² × MW comes out in Ω): $(110/150)^2$
$(0.7333)^2 = 0.5378$
:::step $R = 15\times0.5378$
$8.07\ \Omega$
:::answer
About 8 Ω. Sense check: $I = 150\text{ M}/(1.732\times110\text{ k}) = 787$ A, and $3\times787^2\times8.07 \approx 15$ MW ✓.
:::more **From the lost flour one finds the size of the hole in the sack.**

**Wrong turns**
- 15/787²: factor 3 forgotten: 24 Ω.
- 3 also in the formula with V_L: it has cancelled: S = √3VI.
- Phase voltage in it.

**Loss in per cent:** 10%: much for a line: 110 kV is too low for 150 MVA: at 220 kV the loss falls to a quarter: 3.75 MW.

**In per unit:** base 150 MVA, 110 kV: Z_base = 80.7 Ω; loss 0.1 pu at I = 1 pu: R = 0.1 pu = 8.07 Ω ✓: the shortest way of all: R in pu = loss in pu at full current.

**pf does not appear:** S was given, not P. If "150 MW at 0.8": S = 187.5: R would come out smaller.

**How long is this line?** At 0.08 Ω/km: 100 km.
:::remember **R = Loss·V²/S², in kV and MVA.**
```

```example Efficiency
:::given
A line delivers 30 MW; current 200 A; $R = 10\ \Omega$ per phase.
:::find
Efficiency.
:::idea What arrives, over what was sent.
:::step Loss $= 3I^2R$
$3\times200^2\times10 = 3\times40000\times10$
:::step Multiply
$1\,200\,000$ W $= 1.2$ MW
:::step Power sent
$30 + 1.2 = 31.2$ MW
:::step Efficiency
$30/31.2 = 0.9615$
:::answer
96.2 %. Hand trick: $1.2/31.2 \approx 0.04$, so about 4 % is lost and 96 % arrives.
:::more **Milk spilled on the way from the dairy to the town.**

**Wrong turns**
- 1.2/30 = 4% as loss, 96.0 as efficiency: near; divide by what was sent.
- One phase only: 0.4 MW: 98.7%.
- R of the whole line for go and return: in three-phase no return.

**Where does the voltage enter?** 30 MW at 200 A: √3V·pf = 150 kV: about 96 kV at 0.9: it was not needed.

**At half the load:** loss a quarter: 0.3/15.3: 98%: a line is best at **small** load, as it has (nearly) no constant loss: different from a transformer.

**Economy:** 1.2 MW × 8760 h × 3 rupees = 3.2 crore a year at full load: so conductor size is chosen by Kelvin's law: cost of wire = cost of losses.

**With corona and leakage:** a small constant part is added.
:::remember **Loss = 3I²R.**
```

## How the exam asks it

```remember
- Line constants: $R$, $L$ in series (carry the load current); $C$, $G$ in shunt (feel the voltage). $G$ is neglected.
- Capacitance matters more on longer and higher-voltage lines, because the charging current grows with both.
- Short line: only series $R + jX$; $I_S = I_R$; $V_S = V_R + IZ$; regulation $= (V_S - V_R)/V_R$.
- Drop along $V_R$ $= I(R\cos\phi \pm X\sin\phi)$; + lagging, − leading.
- Zero regulation: leading pf, $\tan\phi = R/X$ ($IZ$ at right angles to $V_R$).
- Maximum regulation: lagging pf, $\tan\phi = X/R$ (load angle = line impedance angle; $IZ$ along $V_R$).
- Negative regulation is possible only at leading pf.
- Loss $= S^2R/V_L^2$: falls as $1/V^2$, rises as $1/\cos^2\phi$.
```

```watchout
- Use **phase** voltage with per-phase impedance. A line voltage with per-phase $Z$ gives a $\sqrt3$ error.
- Zero regulation needs **leading** pf; maximum regulation needs **lagging** pf. Do not swap $R/X$ and $X/R$.
- Regulation is divided by the **full-load** receiving voltage, not by $V_S$.
```

**Typical GATE-style question:** *"A short line has $R = X$. The load power factor for zero voltage regulation is…"* $\tan\phi = R/X = 1$, so $\phi = 45^\circ$ and the pf is **0.707 leading**.
