## Keeping the voltage in its lane

A line is like a long hose that leaks a little (capacitance makes reactive power) and resists flow (inductance uses reactive power). At night, with little load, the line makes more reactive power than it uses and the far-end voltage creeps **up**. In the evening peak it uses more than it makes and the voltage **sags**. Compensation means adding equipment that takes in or gives out reactive power, so the voltage stays near its rated value at every load, and the line can carry more.

## Why compensate? The line's own reactive balance

A line both **produces** and **absorbs** reactive power, and the two behave differently:

- Its shunt capacitance produces $V^2\omega C$. The voltage hardly changes with load, so this is roughly **fixed**, day and night.
- Its series inductance absorbs $I^2X$. This grows with the **square of the load**.

At one particular load the two are equal. That load is the **surge impedance loading** (SIL) from the line-performance chapter, and there the line needs no help at all: the voltage is flat along its length.

![Line charging is fixed; the line's own I²X grows as load squared; they balance at SIL](fig:c-ps7-q-balance)

To see the size of this, take a 400 kV twin-bundle line 300 km long, with about 11 nF/km and 0.33 Ω/km (the line parameters chapter worked these out). Its charging is $V^2\omega C = (400\times10^3)^2 \times 314 \times 3.3\times10^{-6} \approx 166$ MVAr. At its SIL of about 520 MW the current is 750 A, and $3I^2X = 3 \times 750^2 \times 98\ \Omega \approx 166$ MVAr: the same number, as it should be. At night, with almost no load, those 166 MVAr have nowhere to go, so the far-end voltage rises (the Ferranti effect). At twice the SIL the line would absorb four times as much, 660 MVAr, and the voltage collapses unless someone supplies it.

```remember
- Below SIL: surplus reactive power, voltage **rises** → absorb it (**shunt reactor**).
- Above SIL: shortage, voltage **sags** → supply it (**shunt capacitor**, synchronous condenser, SVC, STATCOM) or cut the line's $X$ (**series capacitor**).
```

## Why reactive power moves the voltage

The drop along a line (or a feeder, or a transformer) is the phasor $I(R + jX)$, but only its part **along** the receiving voltage changes the voltage's size much.

![The drop: IR lies along the current, IX at right angles to it; only their parts along V_R matter](fig:c-ps7-drop)

$IR$ points along $I$, so its part along $V_R$ is $IR\cos\phi$. $IX$ points at right angles to $I$, so its part along $V_R$ is $IX\sin\phi$. For a three-phase circuit, writing $P$ and $Q$ for the total powers and $V$ for the line voltage:

```formula
$$\fx{\Delta V \approx IR\cos\phi + IX\sin\phi = \frac{RP + XQ}{V}}$$
On a transmission line $X$ is several times $R$, so the $XQ$ term dominates: **cut the reactive power that flows and you cut the drop.**
```

```example Worked example 1: a capacitor holds up a feeder's voltage
An $\given{11\ \text{kV}}$ feeder has $\given{R = 1\ \Omega}$ and $\given{X = 2\ \Omega}$ per phase. It supplies $\given{3\ \text{MW}}$ and $\given{2\ \text{MVAr}}$. Find the voltage drop, then find it again with a $\given{1.5\ \text{MVAr}}$ capacitor at the load.
:::given $R = 1$ Ω, $X = 2$ Ω, $V = 11$ kV, $P = 3$ MW, $Q = 2$ MVAr
:::find $\Delta V$ without and with the capacitor
:::idea Reactive current on a long X makes the drop. The capacitor gives it on the spot, so it need not travel.
:::step $\fx{\Delta V = (RP + XQ)/V}$, MW × Ω ÷ kV gives kV
$(1 \times 3 + 2 \times 2) \div 11 = 0.636$ kV, that is 5.8 %
:::step With the capacitor the feeder carries only $2 - 1.5 = 0.5$ MVAr
$(3 + 2 \times 0.5) \div 11 = 0.364$ kV, that is 3.3 %
:::answer $\ans{\text{drop falls from 5.8 \% to 3.3 \%}}$
:::more **Growing vegetables in your own garden** instead of carrying them from the city: the road stays free.

**Wrong turns**
- Result as volts: MW·Ω/kV = kV.
- Phase voltage below.
- 3 + 0.5 only: X forgotten.

**Other gains:** current from 189 to 160 A; loss from 107 to 76 kW: −29%.

**Full compensation:** Q = 0: 0.273 kV: 2.5%: the rest comes from R·P: capacitors cannot remove it.

**Too much of it:** at night, P = 0.5, Q = 0.3 − 1.5 = −1.2: (0.5 − 2.4)/11 = −0.17 kV: the voltage **rises** above the sending end: so capacitors are switched in steps.

**Where to put it?** For evenly spread load: two thirds of the length, two thirds of the Q: a famous rule.

**What is needed for zero drop?** RP + XQ = 0: Q = −1.5 MVAr: capacitor 3.5: seldom worthwhile.
:::remember **ΔV ≈ (RP + XQ)/V.**
```

## Shunt compensation

```definition
- **Shunt reactor:** absorbs reactive power. Used at **light load** to stop the receiving-end voltage rising (Ferranti effect) on long EHV lines and cables.
- **Shunt capacitor:** supplies reactive power. Used at **heavy load** and at industrial loads to **improve power factor**, cut current and losses, and raise voltage.
- **Synchronous condenser:** an unloaded synchronous motor; over-excited it supplies VARs, under-excited it absorbs them, with smooth control both ways.
- **SVC / STATCOM:** power-electronic, fast, continuously variable.
```

A fixed reactor or capacitor is just a reactance connected across the bus, so its reactive power is $V^2$ divided by its reactance. A reactor's reactance $2\pi fL$ grows with frequency; a capacitor's $1/(2\pi fC)$ shrinks with it:

```formula
Reactive power of fixed shunt elements:
- Reactor: $Q = \dfrac{V^2}{\omega L} \propto \dfrac{V^2}{f}$
- Capacitor: $Q = V^2\omega C \propto V^2f$
```

```example Worked example 2: shunt reactor at low voltage
A $\given{50\ \text{MVAR}}$, $\given{400\ \text{kV}}$ shunt reactor is at a bus whose voltage is $\given{360\ \text{kV}}$. Find the reactive power it absorbs.
:::given rated 50 MVAR at 400 kV; actual 360 kV
:::find $Q$
:::idea A reactor's VAr go with the voltage squared.
:::step $Q \propto V^2$: $(360/400)^2$
$0.81$
:::step $50\times0.81$
$40.5$ MVAR
:::answer $\ans{40.5\ \text{MVAR}}$
:::more **A sponge that sucks less, the lower the water stands.**

**Wrong turns**
- 45: linear.
- 50/0.81 = 61.7.
- Line and phase: the ratio is the same.

**Good or bad?** Voltage low: the reactor takes less: helps a little by itself; a **capacitor** at low voltage gives less just when it is needed: 81%: bad: the reason for SVC and STATCOM (the last gives constant **current**: 90%).

**At 420 kV:** 55.1 MVAr: takes more when needed ✓.

**Reactance:** 400²/50 = 3200 Ω: 360²/3200 = 40.5 ✓ second way.

**Which reactor may be switched off at 360 kV?** All: they pull down the voltage further: first duty of the operator: open shunt reactors, then switch on capacitors.

**Two of them in parallel:** 81.
:::remember **Q = Q_r·(V/V_r)².**
```

```example Worked example 3: reactor at off-nominal voltage and frequency
A $\given{100\ \text{MVAR}}$ reactor runs at $\given{98\ \%}$ voltage and $\given{96\ \%}$ frequency. Find the reactive power absorbed.
:::given $V = 0.98$ pu, $f = 0.96$ pu
:::find $Q$
:::idea At lower frequency the coil resists less, so it takes more.
:::step $Q \propto V^2/f$: $0.98^2/0.96$
$0.9604/0.96 = 1.0004$
:::step $100\times1.0004$
$100.04$ MVAR
:::answer $\ans{100.04\ \text{MVAR}}$
:::more **A lazy pendulum gets easier to pull at slow rhythm.**

**Wrong turns**
- V²·f: capacitor: 92.2.
- 98 or 96.
- 0.98/0.96.

**Quick by small changes:** −2% twice = −4%, and +4% from f: 0 ✓: mental answer 100.

**Same for a capacitor:** −4% − 4% = −8%.

**Magnetic flux** goes as V/f: 0.98/0.96 = 1.02: 2% more: near saturation: overfluxing: for transformers there is a V/f relay ✓.

**When would the grid have 48 Hz?** In great emergencies; India's band is 49.90 to 50.05 Hz: today such a question is theory, but the exam likes it.

**Induction motor load** at lower f: P falls (fan ∝ f³), Q rises: grid voltage falls too: a dangerous combination.

**In general:** write Q = V²/(2πfL), take the ratio of the changed quantities: never memorise special cases.
:::remember **Reactor: V²/f. Capacitor: V²·f.**
```

**The weak point of a shunt capacitor.** Its output goes as $V^2$. When the voltage sags by 10 %, it gives $0.9^2 = 0.81$, that is 19 % less reactive power, just when the system needs more. A STATCOM, which behaves like a controlled current source, loses output only in proportion to $V$, so it holds up better in a deep sag.

**The synchronous condenser** follows straight from the two-bus formula with $\delta = 0$ (it carries no real power). With internal voltage $E$, bus voltage $V$ and reactance $X_s$, it sends the bus $Q = V(E - V)/X_s$. Raise the field so that $E > V$ (over-excited) and it supplies reactive power; lower it so that $E < V$ (under-excited) and it absorbs. The field current is a smooth knob for both directions.

![Series capacitor, shunt reactor and shunt capacitor on a line](fig:c-ps7-compensation)

## Power factor correction

A load needs a fixed real power $P$ to do its work. Its reactive power $Q = P\tan\phi$ does no useful work but still flows through every wire and transformer, and the current is $I \propto \sqrt{P^2 + Q^2}$. A capacitor at the load supplies part of $Q$ locally, so less of it has to come down the line. $P$ is untouched; only the reactive side of the power triangle shrinks.

```formula
Capacitor needed to raise pf from $\cos\phi_1$ to $\cos\phi_2$ at constant real power $P$:
$$\fx{Q_C = P(\tan\phi_1 - \tan\phi_2)}$$
For the same $P$, the current goes as $1/\text{pf}$, so the line loss goes as $1/\text{pf}^2$.
```

![Power factor correction: P stays the same, the capacitor supplies part of Q](fig:c-ps7-pf)

```example Worked example 4: capacitor for an induction motor
A motor draws $\given{12\ \text{MW}}$ at $\given{0.6}$ lagging. Find the capacitor needed to improve the pf to $\given{0.8}$ lagging, and the effect on line loss.
:::given $P = 12$ MW, $\cos\phi_1 = 0.6$, $\cos\phi_2 = 0.8$
:::find $Q_C$ and the change in loss
:::idea The motor still needs its 16 MVAr, but now 7 come from next door.
:::step $\tan\phi_1 = 0.8/0.6$
$1.333$, so $Q_1 = 16$ MVAR
:::step $\tan\phi_2 = 0.6/0.8$
$0.75$, so $Q_2 = 9$ MVAR
:::step $Q_C = Q_1 - Q_2$
$16 - 9 = 7$ MVAR
:::step Loss goes as $1/\text{pf}^2$: $(0.6/0.8)^2$
$0.5625$
:::answer $\ans{7\ \text{MVAR; the line loss falls to about 56 \% of what it was}}$
:::more **A beer with much foam:** the glass is full, but little to drink: the capacitor skims the foam.

**Wrong turns**
- P(cos φ₂ − cos φ₁).
- Q_C = 12 × (0.8 − 0.6).
- "Motor current falls": only the **line** current falls; the motor's own stays.

**In apparent power:** 20 → 15 MVA: 5 MVA of the transformer free: can feed 4 MW more at 0.8.

**Until where?** To 1.0 needs 16 MVAr in all: the first 7 save 44% of the loss, the other 9 only 20% more: diminishing gain: 0.95 is usual.

**Capacitor size** at 11 kV, delta: C = Q/(3ωV²) = 61 µF per phase; star: 3 times as much capacitance.

**Not directly at a motor in star-delta or with too much C:** self-excitation after switching off.

**Table:** tan φ: 0.6 → 1.333; 0.8 → 0.75; 0.9 → 0.484; 0.95 → 0.329.
:::remember **Q_C = P(tan φ₁ − tan φ₂). Loss ∝ 1/pf².**
```

```example Worked example 5: capacitor goes out of service
A $\given{4\ \text{MW}}$ load is held at $\given{0.97}$ lagging by a $\given{2\ \text{MVAR}}$ capacitor. Find the power factor if the capacitor trips.
:::given $P = 4$ MW, pf 0.97 with the capacitor, $Q_C = 2$ MVAR
:::find pf without the capacitor
:::idea The capacitor hid part of the load's Q. Without it, all of it shows.
:::step Net Q at 0.97: $4\tan(\cos^{-1}0.97)$
$4\times0.2506 = 1.0$ MVAR
:::step Load's own Q $= 1.0 + 2$
$3$ MVAR
:::step $\cos\phi = 4/\sqrt{16 + 9}$
$0.80$
:::answer $\ans{0.80\ \text{lagging}}$
:::more **The curtain falls: now one sees the mess behind it.**

**Wrong turns**
- 1 − 2 = −1: leading.
- 0.97 lowered by a guess.
- MVA 4/0.97 mixed with MW.

**What happens in the feeder?** Current from 4.12 to 5 MVA: +21%; loss +47%; voltage falls (X·ΔQ): then motors slow and take still more current.

**How does one protect?** Several steps instead of one large bank: if one of four fails, pf = 0.936.

**Turned round** (usual form): "4 MW at 0.8, 2 MVAr added: new pf": 4/√(16 + 1) = 0.97 ✓ the same picture.

**Penalty:** many electricity boards charge extra below 0.9 or 0.85: a tripped bank shows itself in the bill at the end of the month.

**3-4-5:** 4 MW, 3 MVAr, 5 MVA: examiners use this triangle: recognise it and the answer is 0.8 without a calculator.
:::remember **Q_load = Q_net + Q_C.**
```

## Series compensation

```definition
**Series capacitor:** a capacitor in series with the line cancels part of its inductive reactance.
$$X_{eff} = X_L - X_C, \qquad \text{degree of compensation } k = \frac{X_C}{X_L}\ (\text{usually }25\text{–}70\%)$$
```

Every benefit follows from putting $X_{eff}$ into the formulas you already have:

- **Power and stability:** $P_{max} = V_SV_R/X_{eff}$. With $k = 0.4$, $X_{eff} = 0.6X_L$ and the limit rises by $1/0.6 = 1.67$ times (the power-flow topic worked this through: 1600 MW to 2667 MW).
- **Voltage drop:** $\Delta V \approx I(R\cos\phi + (X_L - X_C)\sin\phi)$, so the drop shrinks. The capacitor's own reactive output is $I^2X_C$: it **grows with the load by itself**, at once, with no control. That is why a series capacitor on a distribution feeder smooths the voltage **flicker** of a welding set or arc furnace.

![A shunt capacitor gives less as the voltage sags; a series capacitor gives more as the load grows](fig:c-ps7-shunt-series)

**Why a series capacitor does little at unity power factor in a distribution line.** At unity pf, $\sin\phi \approx 0$, so the $X$ term of the drop is already about zero, and cutting $X$ removes nothing. What is left is $IR\cos\phi$, and a capacitor cannot cancel resistance. Distribution feeders also have $R$ close to $X$, which makes it worse.

**The risk: sub-synchronous resonance (SSR).** The series capacitor and the line inductance form an $LC$ circuit. Its natural frequency satisfies $X_C/X_L = (f_r/f)^2$, so:

$$f_r = f\sqrt{k}$$

For any $k$ below 1 this is **below** 50 Hz (hence "sub-synchronous"). With $k = 0.5$, $f_r = 50\sqrt{0.5} = 35.4$ Hz. A current at 35.4 Hz in the stator makes a torque on the rotor at the difference, $50 - 35.4 = 14.6$ Hz. If the long turbine-generator shaft happens to have a twisting mode near 14.6 Hz, the two feed each other and the oscillation grows until the shaft is damaged. Careful choice of $k$, damping filters or thyristor-controlled series capacitors (TCSC) avoid this.

![The electrical resonance lies below 50 Hz; the rotor sees 50 Hz minus it](fig:c-ps7-ssr)

```remember
Benefits:
- **More power transfer** and better **steady-state and transient stability** ($P_{max} = V_SV_R/X_{eff}$). This is the preferred way to boost power on long EHV lines.
- Less voltage drop; in **distribution** lines, a series capacitor reduces voltage drop and **flicker** caused by fluctuating loads (it acts instantly, in proportion to current).
- Better load sharing between parallel lines.
Problems: **sub-synchronous resonance** (SSR) at $f\sqrt{k}$ with turbine-generator shafts; high voltage across the capacitor during faults (protected by MOV/spark gap).
```

```watchout
- Shunt capacitors improve **power factor**; series capacitors mainly improve **power transfer and voltage drop**.
- A series capacitor does little for a load with near-unity power factor in a **distribution** line where R dominates.
```

## The reason behind each result

- **Voltage rises at light load:** line charging is fixed, $I^2X$ is small; the surplus has nowhere to go.
- **Reactive power moves the voltage:** $\Delta V \approx (RP + XQ)/V$ and $X \gg R$ on lines.
- **Reactor $\propto V^2/f$, capacitor $\propto V^2f$:** $Q = V^2/X$ and each reactance depends on $f$ its own way.
- **Synchronous condenser both ways:** $Q = V(E - V)/X_s$; the field sets $E$.
- **$Q_C = P(\tan\phi_1 - \tan\phi_2)$:** $P$ fixed, only the reactive side of the power triangle shrinks.
- **Series capacitor raises the limit:** $P_{max} = V^2/X_{eff}$; its output $I^2X_C$ rises with load.
- **SSR:** the series $LC$ circuit resonates at $f\sqrt{k}$, below 50 Hz.

## How the exam asks it

```remember
- Light load / Ferranti rise → **shunt reactor**. Heavy load / low pf → **shunt capacitor**.
- Capacitor needed: $Q_C = P(\tan\phi_1 - \tan\phi_2)$.
- Shunt capacitor $Q \propto V^2 f$; shunt reactor $Q \propto V^2/f$.
- **Series capacitor**: raises power transfer and stability, cuts voltage drop and flicker; risk of **sub-synchronous resonance**.
- Synchronous condenser: over-excited gives VAr, under-excited absorbs VAr.
- Voltage drop $\approx (RP + XQ)/V$.
```

**Typical GATE-style question:** *"Series capacitors on long EHV lines are used mainly to…"* **Increase power transfer capability (and improve stability).**
