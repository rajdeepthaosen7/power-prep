The voltage at a substation does not stay still. At night, when a long line carries little load, its own capacitance pushes the voltage up. In the evening, when everyone switches on, the voltage sags. The voltage at a bus is held by **reactive power**: give the bus reactive power (from capacitors) and its voltage rises; take reactive power away (with reactors) and it falls. A **static VAR compensator (SVC)** is a bank of reactors and capacitors whose share is set by thyristors every half cycle, so the bus voltage is held steady with no moving parts. It is built from the ac voltage controller of the first note of this chapter.

## Why a power system needs fast reactive power
<!-- exam: apsc -->

A shunt element across a bus of voltage $V$ takes reactive power $Q = V^2/X$:
- a **capacitor** supplies reactive power (raises the voltage);
- a **reactor** (inductor) absorbs reactive power (lowers the voltage).

The old ways to change this were a **mechanically switched** capacitor or reactor bank (slow: a breaker takes cycles to close, and wears out if switched often) and the **synchronous condenser** (a synchronous motor running with no load, over- or under-excited: smooth, but a big rotating machine with losses and maintenance). Thyristors can switch every half cycle, with nothing moving. That is the SVC.

```definition
A **static VAR compensator (SVC)** is a **shunt**-connected set of thyristor-controlled reactors and thyristor-switched capacitors (often with filters) that supplies or absorbs reactive power quickly and smoothly, to hold the bus voltage, improve the power factor and help the system stay stable.
"Static": no rotating parts. "VAR": volt-ampere reactive.
```

Because each element is a plain L or C, the reactive power it gives depends on the **square** of the bus voltage: $Q = V^2/X$. Remember this; it is the SVC's main weakness (last section).

```example Worked example 1: a reactor at a lower voltage
:::given
A shunt reactor is rated 10 Mvar at 33 kV. It is used on a bus at 30 kV.
:::find
The reactive power it absorbs.
:::idea Current and voltage both sink, so the VAr sink twice.
:::step A fixed reactance
$X$ does not change, so $Q \propto V^2$
:::step Ratio
$\left(\dfrac{30}{33}\right)^2 = 0.909^2 = 0.826$
:::answer
$Q = 0.826 \times 10 = $ **8.26 Mvar.** (Every passive shunt element follows $V^2$: this matters when the voltage dips.)
:::more **A brake that weakens just when the wheel turns slower.**

**Wrong turns**
- 9.09: linear.
- 12.1: upside down.
- 10: "rating is rating".

**X** = 33²/10 = 108.9 Ω; 30²/108.9 = 8.26 ✓.

**For a reactor** it is welcome: at low voltage it takes less. For a **capacitor** it is bad: gives less help when help is needed ✓: example 9.

**Voltage 5% high:** 11.0: helps against overvoltage ✓: self-regulating.

**Frequency:** reactor Q ~ 1/f, capacitor ~ f ✓.

**Three-phase or per phase?** With line voltage and total Q the formula V²/X is for all three ✓.

**Where do shunt reactors stand?** At the ends of long 400 kV lines at night: against the Ferranti effect ✓.

**Sum of both:** 10 MVAr C and 10 L: zero at each voltage.
:::remember **Q ∝ V².**
```

## The thyristor-controlled reactor (TCR)

**How it is connected.** A reactor $L$ in series with a pair of anti-parallel thyristors, across the bus. It is exactly the ac voltage controller of the first note with a **pure inductor** as the load.

From that note (Worked example 10): with a pure inductor the load angle is $\phi = 90°$, so the useful range of the firing angle (from the voltage zero) is
$$90° \le \alpha \le 180°$$
- At $\alpha = 90°$ the thyristors conduct all the time: the reactor gets the full voltage and absorbs its full rated VARs.
- At $\alpha = 180°$ they never conduct: zero VARs.
- In between, the current is **smoothly** controlled. So the TCR is a **continuously variable inductor**.

**The current, interval by interval.** Let $v = V_m\sin\omega t$ and fire T1 at $\alpha$ (with $\alpha \ge 90°$). While T1 conducts, $v = L\,di/dt$, so
$$i = \frac{1}{\omega L}\int_\alpha^{\omega t} V_m\sin\theta\,d\theta = \frac{V_m}{\omega L}\Big[-\cos\theta\Big]_\alpha^{\omega t} = \frac{V_m}{\omega L}(\cos\alpha - \cos\omega t)$$
- At $\omega t = \alpha$: $i = 0$ (it starts from zero, as an inductor current must).
- It is largest at $\omega t = \pi$, where $-\cos\pi = 1$: $i_{peak} = \dfrac{V_m}{\omega L}(1 + \cos\alpha)$.
- It returns to zero when $\cos\omega t = \cos\alpha$ again, that is at $\omega t = 2\pi - \alpha$: the current is symmetrical about $\pi$ (no resistance, so no loss).

So each thyristor conducts for $\sigma = 2(\pi - \alpha)$, and T2 does the same half a cycle later with a negative current.

![TCR at α = 120°: the bus voltage (dashed) and the reactor current (red): two pulses per cycle, each centred on a voltage zero at π and 2π, each lasting 2(π − α) = 120°](fig:pe6-tcr)

**The fundamental current and the TCR's susceptance.** The current pulses are not a sine, but their fundamental is a sine lagging the voltage by exactly $90°$ (each pulse is centred on a voltage zero). Its amplitude is (the Fourier integral over the two pulses):
$$I_{1,peak} = \frac{2}{\pi}\int_\alpha^{2\pi - \alpha}\frac{V_m}{\omega L}(\cos\omega t - \cos\alpha)\cos\omega t\;d(\omega t)$$
The two pieces are $\displaystyle\int_\alpha^{2\pi - \alpha}\cos^2\theta\,d\theta = (\pi - \alpha) - \frac{\sin2\alpha}{2}$ and $\displaystyle\int_\alpha^{2\pi - \alpha}\cos\alpha\cos\theta\,d\theta = -\sin2\alpha$. Subtracting:
$$I_{1,peak} = \frac{V_m}{\omega L}\cdot\frac{2(\pi - \alpha) + \sin2\alpha}{\pi}$$
So the TCR behaves, at the fundamental, like a variable susceptance:

```formula
TCR (α measured from the voltage zero, $90° \le \alpha \le 180°$):
$$i = \frac{V_m}{\omega L}(\cos\alpha - \cos\omega t)\ \text{ for } \alpha \le \omega t \le 2\pi - \alpha$$
$$B_{TCR}(\alpha) = \frac{1}{\omega L}\cdot\frac{2(\pi - \alpha) + \sin2\alpha}{\pi}, \qquad Q = V^2B_{TCR}$$
Check: $\alpha = 90°$ gives $\dfrac{\pi + 0}{\pi} = 1$ (full $1/\omega L$); $\alpha = 180°$ gives 0. Conduction angle of each thyristor $\sigma = 2(\pi - \alpha)$.
```

![The TCR's susceptance as a share of its full value: 1 at α = 90°, 0.5 near 114°, 0.39 at 120°, 0.06 at 150°, 0 at 180°: smooth, but not a straight line](fig:pe6-bvar)

```example Worked example 2: the reactor current of a TCR
:::given
A single-phase supply $V_s\sin\omega t$ feeds an inductance $L$ through an anti-parallel pair of thyristors. The forward thyristor is fired at $\alpha \ge \pi/2$ after the positive-going zero crossing, the reverse one at $\alpha$ after the negative-going zero crossing. The thyristor drops are negligible.
:::find
The inductor current in each cycle.
:::idea The current starts at zero at α and builds as long as the voltage is positive; then it comes down the same way.
:::step While the forward thyristor conducts
$L\dfrac{di}{dt} = V_s\sin\omega t$, starting from $i = 0$ at $\omega t = \alpha$
:::step Integrate
$i = \dfrac{V_s}{\omega L}\Big[-\cos\theta\Big]_\alpha^{\omega t} = \dfrac{V_s}{\omega L}(\cos\alpha - \cos\omega t)$
:::step When it stops
$i = 0$ again when $\cos\omega t = \cos\alpha$, at $\omega t = 2\pi - \alpha$
:::step The reverse thyristor
the same shape, negative, half a cycle later: $i = -\dfrac{V_s}{\omega L}(\cos\alpha + \cos\omega t)$ for $\pi + \alpha \le \omega t \le 3\pi - \alpha$
:::answer
$i = \dfrac{V_s}{\omega L}(\cos\alpha - \cos\omega t)$ for $\alpha \le \omega t \le 2\pi - \alpha$, zero until $\pi + \alpha$, then the mirror pulse. **Peak $\dfrac{V_s}{\omega L}(1 + \cos\alpha)$ at $\omega t = \pi$.**
:::more **A stone thrown up at 90° flies highest; later throws lower and shorter.**

**Wrong turns**
- Starting value of −cos ωt forgotten: current would jump ✓.
- End at π.
- sin instead of cos.

**For α = 90°:** −(V/ωL)cos ωt: the plain coil ✓: test.

**Average of a pulse:** (2V/ωL)[(π − α)cos α + sin α]/(2π) ✓ per thyristor.

**No resistance:** dc offsets would live for ever: symmetrical firing needed.

**Mirror:** both pulses equal: only odd harmonics.

**Voltage on L:** supply voltage while conducting, zero else ✓: on the thyristors the rest.

**Sketch it once:** voltage sine, below cosine hill lowered by cos α: then all formulas are plain ✓.

**In the exam** the four options differ at one point: test ωt = α (must be 0) and ωt = π.
:::remember **i = (V_m/ωL)(cos α − cos ωt), until 2π − α.**
```

```example Worked example 3: numbers for one TCR
:::given
A TCR on a 230 V (rms), 50 Hz supply has $\omega L = 10$ Ω, fired at $\alpha = 120°$.
:::find
The peak current, the conduction angle of each thyristor, and the fundamental reactive power.
:::idea First peak and duration, then the share of the full VAr.
:::step Peak voltage
$V_m = 230\sqrt2 = 325.3$ V
:::step Peak current
$\dfrac{325.3}{10}(1 + \cos120°) = 32.53 \times 0.5 = 16.3$ A
:::step Conduction angle
$2(180° - 120°) = 120°$
:::step Susceptance share
$\dfrac{2(\pi - 2\pi/3) + \sin240°}{\pi} = \dfrac{2.094 - 0.866}{3.1416} = \dfrac{1.228}{3.1416} = 0.391$
:::step Reactive power
full $Q = \dfrac{230^2}{10} = 5290$ var; at 120°: $0.391 \times 5290 = 2068$ var
:::answer
**16.3 A peak, 120° conduction, about 2.07 kvar** (39 % of full).
:::more **A tap that closes from both sides:** shorter and lower at once.

**Wrong turns**
- 50% of the VAr because the peak is half: 39% ✓: also the time is shorter.
- 32.5(1 − 0.5): same by luck.
- 60°.

**Fundamental current:** 23 · 0.391 = 9.0 A rms ✓.

**Table of shares**

| α | share |
|---|---|
| 90° | 100% |
| 100° | 78% |
| 110° | 57% |
| 120° | 39% |
| 130° | 24% |
| 150° | 6% |

✓.

**3rd harmonic** at just 120°: its largest: 13.8% of 23 = 3.2 A ✓.

**Seen by the network:** a coil of 10/0.391 = 25.6 Ω: "variable reactance" ✓: that is the idea of FACTS.

**Response:** within one half cycle: 10 ms.

**True rms** is a bit higher than 9.0.
:::remember **B/B_L = [2(π − α) + sin 2α]/π.**
```

```example Worked example 4: the firing angle for half the VARs
:::given
A TCR is to absorb half of its rated reactive power.
:::find
The firing angle.
:::idea The share falls steeply at first, so half lies much before the middle.
:::step Equation
$\dfrac{2(\pi - \alpha) + \sin2\alpha}{\pi} = 0.5$
:::step Try 120°
gives 0.391: too small, so fire earlier
:::step Try 110°
$\dfrac{2(1.222) + \sin220°}{\pi} = \dfrac{2.443 - 0.643}{3.1416} = 0.573$: too big
:::step Between them
about $114°$ gives 0.50
:::answer
**About 114°**, not 135° (the midpoint of 90° and 180°): the susceptance is not a straight line in $\alpha$.
:::more **The first steps of the knob do the most.**

**Wrong turns**
- 135°: only 18%: too little ✓.
- 45°.
- cos α = −0.5: 120: from the peak formula.

**How to solve without a computer:** two trials and a straight line: 110: 0.573; 120: 0.391: (0.573 − 0.5)/0.182 · 10 = 4: 114 ✓.

**Control engineers** put a table between controller and firing: so that the loop feels straight ✓ "linearising function".

**With σ = 2(π − α):** share = (σ − sin σ)/π ✓: shorter to type: σ = 132° = 2.304: (2.304 − 0.743)/π = 0.497.

**Quarter:** about 129°; three quarters: 101°.

**Losses** at half: about half the current's square.

**Combining** a TSC step brings it back to a good place.
:::remember **Half: about 114°.** By trial.
```

### Harmonics of the TCR
<!-- exam: gate -->

The TCR current is a train of pulses, not a sine, so it carries harmonics.
- The two pulses of a cycle are equal and opposite, so there is no dc and **only odd harmonics** (3rd, 5th, 7th ...).
- At $\alpha = 90°$ the current is a full sine: no harmonics. At $\alpha = 180°$ there is no current. In between, the harmonics rise and fall. The largest is the **3rd**, which reaches about **13.8 %** of the full fundamental near $\alpha = 120°$; the 5th reaches about 5 % and the 7th about 2.6 %.

How a real SVC gets rid of them:
- **Delta connection.** The three single-phase TCRs are connected in delta. The 3rd, 9th, 15th ... (triplen) currents of the three branches are in phase with each other, so they go round and round inside the delta and never reach the lines.
- **Twelve-pulse arrangement:** two TCR banks fed from transformer windings 30° apart cancel the 5th and 7th as well.
- **Filters:** small tuned L-C branches for the 5th and 7th. At 50 Hz these filters are capacitive, so they also supply some of the SVC's capacitive VARs.

```example Worked example 5: harmonics reaching the line
:::given
A delta-connected three-phase TCR whose full fundamental branch current is 100 A. It is operated at the angles where each harmonic is largest.
:::find
The largest 3rd, 5th and 7th harmonic currents in a branch, and which reach the supply lines.
:::idea In the delta the triplens run round in a circle and never reach the line.
:::step Branch values
3rd: $0.138 \times 100 = 13.8$ A; 5th: about 5 A; 7th: about 2.6 A
:::step Triplens in delta
the three branches' 3rd harmonics are in phase, so they circulate inside the delta
:::answer
**About 13.8 A of 3rd, 5 A of 5th and 2.6 A of 7th in each branch; only the 5th and 7th (and higher non-triplen) reach the lines**, which is why the 5th and 7th filters are fitted.
:::more **Guests who only dance in a ring of three never leave the hall.**

**Wrong turns**
- Line 3rd = √3 · 13.8.
- All stay inside.
- 5th = 20: a square wave's rule ✓: here smoother.

**Lines:** 5th √3 · 5.05 = 8.7 A, 7th 4.5 A; fundamental 173 A ✓: same percent as the branch: 5% and 2.6%.

**The maxima come at different angles:** 3rd at 120°, 5th at 108°, 7th at 103° ✓: so never all at once.

**If unbalanced firing** (used to balance a load): the 3rd does get out: a 3rd filter then.

**12-pulse TCR:** two deltas, 30° apart: 5th and 7th cancel; 11th and 13th are left ✓.

**The filter** looks like a capacitor at 50 Hz: gives part of the fixed C ✓: two jobs.

**TSC** makes no harmonics.
:::remember **3rd: 13.8 %, 5th: 5 %, 7th: 2.6 % at most.**
```

## The thyristor-switched capacitor (TSC)

**How it is connected.** A capacitor bank in series with a pair of anti-parallel thyristors and a small reactor (to limit any current surge), across the bus. Several such branches are used.

**Why a capacitor is switched, never phase-controlled.** A capacitor's current is $i = C\,dv/dt$. If the thyristors were fired at a moment when the bus voltage differs from the voltage already on the capacitor, the capacitor voltage would have to jump, and the current would be a huge spike (limited only by the small reactor and the wiring). Phase control would do this in every half cycle. So a TSC branch is used **only fully on or fully off**: it adds capacitive VARs in **steps**.

**When to switch it on.** Switch on at the instant when the bus voltage **equals** the capacitor's voltage, and preferably at the **peak** of the bus voltage (where $dv/dt = 0$, so the capacitor current starts from zero). Then there is no transient at all.

**When to switch it off.** A thyristor stops when its current falls to zero. A capacitor's current is zero at the **peak** of the voltage. So the capacitor is left **charged to the peak voltage**, and it stays charged, ready to be switched on again at the next matching peak with no transient.

![TSC: a capacitor C with a small series reactor and an anti-parallel thyristor pair across the bus; switched on at a voltage peak, when the bus voltage equals the capacitor's stored voltage](fig:pe6-tsc)

Because each branch is either fully on (a plain capacitor across a sine) or off, a TSC makes **no harmonics**. But it can change its VARs only in steps, and only once per cycle per branch.

```example Worked example 6: one TSC step
:::given
A TSC branch has $C = 100$ µF on a 400 V (rms), 50 Hz single-phase bus.
:::find
The reactive power of the branch when it is switched on, and the capacitor voltage after it is switched off.
:::idea A capacitor is only on or off. Left charged to the peak, it is switched on again at the peak.
:::step Reactance
$X_C = \dfrac{1}{\omega C} = \dfrac{1}{314.16 \times 10^{-4}} = 31.8$ Ω
:::step Reactive power
$Q = \dfrac{V^2}{X_C} = \dfrac{400^2}{31.8} = \dfrac{160000}{31.8} = 5027$ var (capacitive)
:::step After turn-off
the thyristor stops at a current zero, which is a voltage peak: $400\sqrt2 = 566$ V
:::answer
**About 5.0 kvar per step; the capacitor stays charged to 566 V**, ready for a transient-free switch-on at the next peak of the same polarity.
:::more **Parking a pendulum at its highest point** and letting it go again from there.

**Wrong turns**
- V_C = 400 after switching off: peak 566 V ✓.
- V² with 566.
- Q in watts.

**Why at the peak?** Current through C is zero when the voltage is at its top: thyristors stop at current zero ✓: so C stays charged to 566 V.

**Thyristor must stand** 2 · 566 = 1131 V half a cycle later ✓ important MCQ.

**Best moment to switch on:** supply voltage = capacitor voltage, at the peak: no jump ✓; small series coil limits the rest and avoids resonance.

**If discharged:** at zero crossing.

**Control only on/off:** 1 cycle delay; steps.

**Steps in ratio 1 : 2 : 4** give 7 levels with 3 units ✓.

**I** = 12.6 A.
:::remember **Q = V²ωC.**
```

## Putting them together: FC-TCR and TSC-TCR

A TCR alone can only **absorb** VARs. To give both capacitive and inductive VARs, it is combined with capacitors.

**FC-TCR (fixed capacitor + TCR).** A fixed capacitor bank (often the harmonic filters) supplies a constant $Q_C$. The TCR absorbs a variable $Q_L(\alpha)$. The net output is
$$Q_{net} = Q_C - Q_L(\alpha)$$
- $\alpha = 180°$ (TCR off): full capacitive output $Q_C$.
- As $\alpha$ moves towards $90°$, the TCR cancels more and more of the capacitor, and finally (if the TCR is larger) the output becomes inductive.
- Drawback: to give **zero** output, the TCR must run at a large current just to cancel the capacitor. Large currents flow inside the SVC doing nothing useful: high losses at light output.

**TSC-TCR.** Several TSC branches give the capacitive VARs in **coarse steps**; one TCR fills the gaps **smoothly**. At zero output all capacitors are off and the TCR carries little, so the losses are low. It covers the whole range, from capacitive to inductive, smoothly and with low losses: it is the **most versatile** arrangement.

![FC-TCR and TSC-TCR side by side: a fixed capacitor with a TCR, and several switched capacitor branches with one TCR, all across the bus](fig:pe6-svc-types)

| Arrangement | Range | Control | Losses at zero output | Why |
|---|---|---|---|---|
| TCR alone | inductive only | smooth | low | only a reactor |
| TSC alone | capacitive only | in steps | low | capacitors cannot be phase-controlled |
| FC-TCR | capacitive to inductive | smooth | **high** | the TCR must cancel the fixed capacitor |
| **TSC-TCR** | capacitive to inductive | smooth | **low** | capacitors switched in only as needed; the TCR only trims |

```example Worked example 7: an FC-TCR's range
:::given
An FC-TCR has a 50 Mvar fixed capacitor and a TCR rated 60 Mvar (at rated voltage).
:::find
Its output range, and the TCR's firing angle for zero output.
:::idea A fixed capacitor gives, the reactor takes away as much as wanted.
:::step TCR off (α = 180°)
$Q_{net} = 50 - 0 = 50$ Mvar capacitive
:::step TCR full (α = 90°)
$Q_{net} = 50 - 60 = -10$ Mvar, i.e. 10 Mvar inductive
:::step Zero output
the TCR must absorb 50 Mvar: share $50/60 = 0.833$ of full, which needs $\alpha \approx 97.5°$
:::answer
**From 50 Mvar capacitive to 10 Mvar inductive; zero output at α ≈ 97.5°**, where the TCR carries 83 % of its full current just to cancel the capacitor: that is the FC-TCR's loss problem.
:::more **A fixed gift and an adjustable tax.**

**Wrong turns**
- 0 to 110.
- −60 to 50.
- α = 90 at zero.

**Current loss:** at zero output still 83% of the coil current: heat for nothing ✓: contrary: TSC-TCR has small losses at zero.

**Loss curves (MCQ):** FC-TCR: losses fall with capacitive output; TSC-TCR: rise in steps ✓.

**Output of 20 capacitive:** TCR 30: share 0.5: α = 114° ✓ uses example 4.

**V-I curve:** slope between two ends; beyond: like a plain C or L ✓: V² law.

**Why is the TCR larger than the capacitor?** To have some inductive range for light load at night.

**At 0.9 pu voltage:** 40.5 to −8.1 Mvar ✓.

**Purpose:** holds the bus voltage within 1 to 2% within 2 to 3 cycles.
:::remember **Q = Q_C − Q_TCR.** Zero: TCR takes 50 of 60.
```

```example Worked example 8: the most versatile combination
:::given
Four ways of compensating reactive power in parallel: TCR with a fixed capacitor; TCR with a capacitor bank; a TCR bank with a TSC bank; TCR banks with TSC banks.
:::find
The most accurate and versatile method.
:::idea Steps from the capacitors, the fine part from the reactor.
:::step What a TCR gives
smooth control, inductive only
:::step What a TSC gives
capacitive steps, fast, no harmonics, no transient
:::step Banks of both
coarse capacitive steps from several TSCs, fine smooth trimming from TCRs, inductive range from the TCRs, low losses
:::answer
**TCR banks and TSC banks (TSC-TCR).**
:::more **Coins and a purse of small change:** pay each sum exactly.

**Wrong turns**
- TCR + FC: always the full tax paid: losses.
- One TCR and many C: good, but if this TCR fails, all fine control is gone ✓.

**How do they work together?** Need 73 of 100: three TSC of 25 on + TCR 2 ✓: small TCR (25) is enough: small harmonics.

**Several TCR banks:** each at an own angle: harmonics cancel in part.

**Overview**

| | range | harmonics | loss at zero |
|---|---|---|---|
| TCR | inductive | yes | small |
| TSC | capacitive steps | no | small |
| FC-TCR | both | yes | large |
| TSC-TCR | both | little | small |
| STATCOM | both | with PWM little | small |

✓ this table answers most FACTS questions.

**Price:** in the reverse order.
:::remember **TSC + TCR: both sides, few losses.**
```

### The SVC's voltage-current characteristic

The SVC's controller watches the bus voltage and sets the TCR's firing angle (and the TSC steps):
- if the voltage is low, it gives more capacitive VARs;
- if the voltage is high, it gives more inductive VARs.

Plot the bus voltage against the SVC current. Inside its range, the SVC holds the voltage almost constant: the line is nearly flat, with a small **slope** (typically 1 to 5 %) on purpose, so that several compensators share the load. At the ends of its range, the SVC is just a fixed capacitor (all capacitors on, TCR off) or a fixed reactor (TCR fully on), and the current simply follows $I = BV$: a straight line through the origin.

![SVC V-I characteristic: a nearly flat control range with a small slope between the capacitive limit (a straight line through the origin, I = B_C V) and the inductive limit (I = B_L V)](fig:pe6-svc-vi)

## STATCOM and other FACTS devices

**STATCOM (static synchronous compensator).** Instead of thyristor-switched L and C, a STATCOM is a **voltage source converter** (the grid-connected inverter of Chapter 5, built of IGBTs or GTOs) with a dc capacitor. It makes its own ac voltage $E$ behind a small reactance $X$:
- If $E > V$ (the bus voltage), current flows **out** to the bus, leading: it supplies VARs, like a capacitor.
- If $E < V$, current flows in, lagging: it absorbs VARs, like a reactor.
- $Q = \dfrac{V(E - V)}{X}$, changed smoothly by changing $E$.

Its big advantage shows when the bus voltage **dips** (during a fault). An SVC at its capacitive limit is just a capacitor, so its output falls as $V^2$. A STATCOM is limited only by its **current** rating; it can keep its full current at low voltage, so its output falls only as $V$. It also responds faster and is smaller (no big capacitor and reactor banks).

| Device | Connection | Built from | What it controls | Why it is used |
|---|---|---|---|---|
| **SVC** | shunt | TCR + TSC (thyristors, L, C) | bus voltage via reactive power | proven, cheap per Mvar |
| **STATCOM** | shunt | voltage source converter | bus voltage via reactive power | better at low voltage ($Q \propto V$), faster, smaller |
| **TCSC** (thyristor-controlled series capacitor) | **series** | a capacitor in parallel with a TCR | the line's series reactance | controls power flow, damps oscillations |
| **UPFC** (unified power flow controller) | series + shunt | two converters sharing a dc link | voltage, line impedance and angle together | the most flexible |

These are all **FACTS** devices (flexible ac transmission systems): power electronic controllers that make the transmission network itself controllable.

```example Worked example 9: SVC and STATCOM in a voltage dip
:::given
An SVC and a STATCOM are each rated 100 Mvar capacitive at 1.0 pu voltage. A fault makes the bus voltage fall to 0.5 pu. Each is at its capacitive limit.
:::find
The reactive power each can give.
:::idea The SVC is a capacitor, so it weakens with V². The STATCOM is a source and holds its current.
:::step SVC at its limit
a fixed capacitor: $Q \propto V^2$, so $100 \times 0.5^2 = 25$ Mvar
:::step STATCOM at its limit
rated current at any voltage: $Q = VI \propto V$, so $100 \times 0.5 = 50$ Mvar
:::answer
**SVC 25 Mvar, STATCOM 50 Mvar.** The STATCOM gives twice as much exactly when the voltage needs the most support.
:::more **A spring and a muscle:** the spring slackens with the load, the muscle holds its force.

**Wrong turns**
- Both 25.
- Both 100.
- STATCOM 25: V² for a source ✗.

**At 0.8 pu:** 64 and 80 ✓.

**More reasons for the STATCOM:** smaller (no big coils and capacitors), quicker (half a cycle), short overload 120% ✓; with battery also active power.

**What is it?** A VSI behind a reactance: Q = V(E − V)/X: like a synchronous condenser without rotor ✓: E > V: gives; E < V: takes.

**Synchronous condenser:** in the dip even more than rated for a second: plus inertia.

**Why does it matter?** After a fault motors want to speed up and draw VARs: if they don't get them: voltage collapse ✓.

**Memory:** SVC: impedance, square; STATCOM: source, straight line.
:::remember **SVC V², STATCOM V.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks what the parts are and which combination is best:
- the most accurate and versatile method of reactive power compensation: **TCR banks + TSC banks** (APDCL 2023);
- an SVC is **shunt** connected; TCR gives inductive VARs smoothly; TSC gives capacitive VARs in steps;
- STATCOM, TCSC, UPFC: what each is (one line).

```remember
- TCR: $90° \le \alpha \le 180°$; full VARs at 90°, none at 180°; $B = \dfrac{2(\pi - \alpha) + \sin2\alpha}{\pi\omega L}$; odd harmonics, 3rd largest (13.8 % at 120°), trapped by a delta.
- TSC: switched on at a voltage peak when $v_{bus} = v_C$; off at current zero (capacitor stays charged to the peak); steps, no harmonics.
- FC-TCR: smooth but lossy at zero output. TSC-TCR: smooth and low loss: most versatile.
- SVC output $\propto V^2$ at its limit; STATCOM $\propto V$.
```

### What GATE asks
<!-- exam: gate -->

GATE asked the TCR's current once, in the old descriptive part of GATE 2000 (Worked example 2). The shunt reactor's VARs at a lower voltage (the $V^2$ law) are asked in the Power Systems chapter on compensation. Expect: the TCR's firing range, its current and conduction angle, the susceptance at a given $\alpha$, and SVC versus STATCOM.

```watchout
- The TCR's $\alpha$ is measured from the **voltage zero**: 90° is full conduction, not zero. (Some books measure from the voltage peak; then the range is 0 to 90°.)
- The TCR's VARs are not linear in $\alpha$: half the VARs needs about 114°, not 135°.
- A TSC is switched, never phase-controlled.
```
