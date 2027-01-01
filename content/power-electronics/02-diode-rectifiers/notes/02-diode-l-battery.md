A diode with a plain resistor is easy: it conducts for exactly half a cycle. GATE likes to change the load. Put a **pure inductor** behind the diode and the diode never turns off. Put a **battery** behind it and the diode conducts for less than half a cycle. Put several dc sources around a few diodes and you must work out which diodes are on. One rule settles all of these: **a diode conducts while its current is positive, and blocks while the voltage across it is negative.**

## A diode feeding a pure inductor
<!-- exam: gate -->

Supply $v_s = V_m\sin\omega t$, an ideal diode, and a pure inductor $L$ with no resistance. Start at $\omega t = 0$ with zero current.

While the diode conducts, the whole supply voltage is across $L$:
$$L\frac{di}{dt} = V_m\sin\omega t \;\Rightarrow\; i = \frac{V_m}{\omega L}\Big[-\cos\theta\Big]_0^{\theta} = \frac{V_m}{\omega L}(1 - \cos\omega t)$$

Now look at this current. $1 - \cos\omega t$ is **never negative**: it rises from 0 to a peak of 2 at $\omega t = \pi$, falls back to 0 at $2\pi$, just touches zero, and rises again. The current never has to reverse, so the diode **never turns off**.

Why does the current keep flowing after $\pi$, when the supply is negative? Because the inductor stored energy while the current rose. After $\pi$ the negative supply voltage slowly takes that energy back. It takes exactly as long to empty the inductor (from $\pi$ to $2\pi$) as it took to fill it (from 0 to $\pi$).

![Diode and pure inductor: the current never goes negative, so the diode conducts for 360°](fig:pe2-diode-l)

```formula
$$i_L = \frac{V_m}{\omega L}(1 - \cos\omega t)$$
- The diode conducts for the **whole cycle, 360°**.
- Peak current $= \dfrac{2V_m}{\omega L}$ at $\omega t = \pi$; average current $= \dfrac{V_m}{\omega L}$.
- An SCR fired at $\alpha = 0$ behaves exactly like the diode.
```

```example Worked example 1: conduction angle
:::given
An ideal diode connects an ac source to a pure inductance L.
:::find
For how long does the diode conduct?
:::idea The coil gives back in the second half all it took in the first. The current just comes back to zero as the next cycle begins.
:::step Current while conducting
$i = (V_m/\omega L)(1 - \cos\omega t) \ge 0$ for every $\omega t$
:::step The current never needs to reverse
the diode never turns off
:::answer
**360°.**
:::more **A swing in still air:** what is given in the first half comes back in the second.

**Wrong turns**
- 180: "the supply turns negative".
- "Never conducts, as the coil blocks".

**What does the output look like?** The diode always conducts, so the coil sees the full sine, not a rectified one. Average coil voltage: 0 ✓ as it must be.

**Average current:** V_m/ωL: a dc current from an ac source by one diode, without any heat.

**With some resistance:** the current ends earlier: between 180° and 360°: conduction angle β from $\sin(\beta - \phi) + \sin\phi\,e^{-\beta/\tan\phi} = 0$. R only: 180°; L only: 360°: everything else lies between: this row (180 → β → 360) is asked.

**With a freewheeling diode:** after 180° the current goes round in L: then it never falls (R = 0) and grows with each period: towards infinity.
:::remember **Pure L: conducts always.**
```

```example Worked example 2: the shape of the current
:::given
$v_s = 10\sin100\pi t$, ideal diode, $L = 0.1/\pi$ H.
:::find
The inductor current waveform.
:::idea The current is a cosine lifted up so that it never goes below zero.
:::step $\omega L$
$100\pi\times0.1/\pi = 10$ Ω
:::step Current
$i = (10/10)(1 - \cos100\pi t) = 1 - \cos100\pi t$ A
:::step Shape
zero at 0, 20, 40 ms; peak (2 A) at 10, 30 ms; never negative; smooth (no sharp corners)
:::answer
A **smooth wave** that touches zero once every 20 ms and peaks halfway between.
:::more **Fill a tank by a pump that later sucks out the same amount.**

**Wrong turns**
- A half sine and then zero.
- Peak 1 A.
- Sharp corners at zero: at 0 the slope is v/L = 0: soft.
- Negative current: the diode forbids it, and it is not needed.

**By areas:** volts × seconds of the positive half: 10 × 2/(100π) = 63.7 mV·s; ÷ L = 31.8 mH: 2 A ✓: this area way works for each wave shape.

**Without the diode**, switched on at the zero crossing: exactly the same current! A pure L with a worst-case offset: the diode makes no difference here: a surprising exam point.

**Averages:** current 1 A, rms √(1 + 0.5) = 1.22 A.

**With a square wave** ±10 V: a triangle up to 3.14 A: 10 × 10 ms/31.8 mH.
:::remember **i = (V_m/ωL)(1 − cos ωt), peak 2V_m/ωL.**
```

<!-- paper: 2025 -->
```example Worked example 3: an SCR at zero firing angle
:::given
$v = 230\sqrt2\sin(2\pi\times50t)$ V feeds an ideal inductor $L = 100$ mH through an ideal SCR fired at $\alpha = 0°$.
:::find
Peak inductor current.
:::idea The SCR fired at 0° is the same as a diode.
:::step $\omega L$
$314.16\times0.1 = 31.42$ Ω
:::step Peak $= 2V_m/\omega L$
$2\times325.27/31.42$
:::answer
**20.71 A.**
:::more **The coil is filled during the whole positive half,** so the peak comes at 180°, when the voltage is zero.

**Wrong turns**
- V_m/ωL = 10.35.
- Peak at 90°.
- 230 for the peak voltage: 14.6.

**With α = 90°:** i = (V_m/ωL)(cos α − cos ωt): peak at 180°: 10.35 A, end at 270°: conduction 180°. General: from α to 360° − α: symmetrical about 180°; peak (V_m/ωL)(1 + cos α).

**And with α > 90°?** Still works for one SCR: shorter hump.

**Two SCRs back to back** with L (ac controller, thyristor-controlled reactor): control only for α between 90° and 180°: at 90° full sine: this is the TCR of a static VAR compensator: the same formula.

**di/dt at firing:** at α = 0 zero: soft; at 90°: V_m/L = 3.25 A/ms: harmless.

**Energy at the peak:** ½ · 0.1 · 20.7² = 21 J, given back completely.
:::remember **Peak twice V_m/ωL.**
```

### Switching on part-way through the cycle

Suppose a switch in series closes at $\omega t = \theta_0$ (not at a zero crossing). Integrate from $\theta_0$ instead of 0:
$$i = \frac{V_m}{\omega L}(\cos\theta_0 - \cos\omega t)$$

This current rises to a peak at $\omega t = \pi$ (where $-\cos$ is largest) and falls back to zero at $\omega t = 2\pi - \theta_0$, where $\cos\omega t = \cos\theta_0$ again. There the current would have to go negative, so the diode turns off.

```formula
Switched on at $\theta_0$: peak $= \dfrac{V_m}{\omega L}(1 + \cos\theta_0)$, the diode conducts from $\theta_0$ to $2\pi - \theta_0$.
```

```example Worked example 4: switch closed at 2.5 ms
:::given
$v_s = 100\sin\omega t$, $\omega = 100\pi$ rad/s, $L = 31.83$ mH, a switch and a diode in series with $L$. The switch closes at $t = 2.5$ ms; initial current zero.
:::find
Peak inductor current in the first cycle.
:::idea Starting later leaves less of the positive half to build up current.
:::step $\omega L$
$314.16\times0.03183 = 10$ Ω
:::step Switching angle
$\theta_0 = \omega t = 100\pi\times0.0025 = \pi/4 = 45°$
:::step Peak $= (V_m/\omega L)(1 + \cos\theta_0)$
$(100/10)(1 + 0.707)$
:::answer
**17.07 A.**
:::more **A visitor who comes late sees only the rest of the film,** but the biggest part is still to come.

**Wrong turns**
- 10(1 − cos 45°) = 2.93: sign: draw the area from 45° to 180°.
- Time in degrees: 2.5 ms of 20 ms = 45° ✓.
- 20 A as in the first examples.

**Area way:** ∫ from 45° to 180° of sin = 1.707 ✓.

**What about the next period?** Current ends at 315°; then the diode blocks until 360°; from then on it starts at 0°: peak 20 A and conduction 360° in all following periods: therefore the text says "first cycle".

**Closing at other moments:** 5 ms (90°): 10 A; 10 ms (180°) or later: nothing until the next positive half: then 20 A. So the peak is at most 20 A.

**Compare the inrush of a transformer:** there too the moment of switching decides: worst at zero voltage.
:::remember **(V_m/ωL)(1 + cos θ₀).**
```

### Adding resistance

With $R$ in series with $L$, energy is lost in $R$, so the inductor cannot give back everything it stored. The current reaches zero a little **after** $\pi$ but **before** $2\pi$, at the extinction angle $\beta$ ($\pi < \beta < 2\pi$). The larger $\omega L/R$, the closer $\beta$ comes to $2\pi$. Pure $R$: $\beta = \pi$. Pure $L$: $\beta = 2\pi$ (the 360° case above).

## Charging a battery through a diode
<!-- exam: gate -->

A battery of voltage $E$ is charged from the ac supply through a diode and a current-limiting resistor $R$. The diode can conduct only while the supply is **higher** than the battery: $V_m\sin\theta > E$.

![Battery charging: the diode conducts only while the supply is above E](fig:pe2-battery)

```formula
- Turn-on angle: $\theta_1 = \sin^{-1}(E/V_m)$; turn-off angle $\theta_2 = \pi - \theta_1$; conduction angle $\pi - 2\theta_1$.
- Charging current: $i = \dfrac{V_m\sin\theta - E}{R}$ between $\theta_1$ and $\pi - \theta_1$.
- Average current:
$$I_{avg} = \frac{1}{2\pi R}\int_{\theta_1}^{\pi-\theta_1}(V_m\sin\theta - E)\,d\theta = \frac{1}{2\pi R}\Big[2V_m\cos\theta_1 - E(\pi - 2\theta_1)\Big]$$
- Power into the battery $= EI_{avg}$. PIV of the diode $= V_m + E$ (at the negative peak the supply and the battery add).
```

```example Worked example 5: 12 V battery from a 4:1 transformer
:::given
230 V, 50 Hz mains, 4:1 step-down transformer, half-wave diode charging a 12 V battery through 19.04 Ω.
:::find
Charging (average) current.
:::idea The diode opens only when the supply is above the battery.
:::step Secondary peak
$V_s = 230/4 = 57.5$ V; $V_m = 57.5\sqrt2 = 81.32$ V
:::step Turn-on angle
$\theta_1 = \sin^{-1}(12/81.32) = 8.49° = 0.148$ rad
:::step Bracket
$2\times81.32\times\cos8.49° - 12(\pi - 0.296) = 160.85 - 34.14 = 126.71$
:::step Divide by $2\pi R = 119.63$
$I_{avg} = 1.06$ A
:::answer
**About 1.06 A** (the nearest option in the GATE paper is 1.0 A).
:::more **Water flows into a high tank only while the wave is above its edge.**

**Wrong turns**
- 57.5 as the peak: θ₁ = 12.0°.
- (V_dc − 12)/R: negative current parts would be counted.
- π in degrees.
- One option "1.0" thought wrong: nearest is meant.

**Other questions for the same circuit:** conduction 163°; peak current (81.3 − 12)/19.04 = 3.64 A; PIV = 81.3 + 12 = 93.3 V: the battery **adds** in the reverse half: often forgotten.

**Charging time:** 60 Ah: about 57 h: trickle.

**Power into the battery:** 12 × 1.06 = 12.7 W: average current counts there; heat in R: rms current²: about 1.71² × 19 = 56 W: a very bad charger! Modern ones use a coil instead of the resistor.

**R chosen for a wanted current:** I = 126.71/(2πR): 5 A: 4.03 Ω.

**With a bridge:** two humps: double: 2.12 A.
:::remember **sin θ₁ = E/V_m.** Peak value of the secondary!
```

<!-- paper: 2026 -->
```example Worked example 6: battery of 50 V
:::given
$v_s = 100\sin(2\pi50t)$ V, ideal diode, $R = 10$ Ω, battery $V_{dc} = 50$ V.
:::find
Average diode current.
:::idea The same: conducts from θ₁ to 180° − θ₁.
:::step Turn-on angle
$\theta_1 = \sin^{-1}(50/100) = 30° = \pi/6$
:::step Bracket
$2\times100\times\cos30° - 50(\pi - \pi/3) = 173.21 - 104.72 = 68.49$
:::step Divide by $2\pi R = 62.83$
$I_{avg} = 1.09$ A
:::answer
**1.09 A.**
:::more **The tank's edge is at half the height of the wave:** only the upper cap flows.

**Wrong turns**
- 60° as turn-on: cos instead of sin.
- 100/π = 31.8 V: "below 50, so no current at all": average against instantaneous value: a very instructive mistake.
- E(π − 2θ₁) with θ₁ in degrees.

**Conduction:** 120° = 6.67 ms. Peak current 5 A. PIV 150 V.

**Estimate:** the cap: width 1/3 of the period, average height about 0.65 of 5 A: 1.09 ✓.

**rms current:** 2.21 A or so: heat 49 W; battery gets 54.5 W; supply gives the sum 103 W; pf = 103/(70.7 × 2.21) = 0.66.

**When E → V_m:** current → 0; E = 0: V_m/πR = 3.18 A ✓ formula: 200/62.8.

**A bigger battery voltage** makes shorter, higher pulses: the same happens with the capacitor in each power supply: poor pf: today a PFC stage is required.
:::remember **I = [2V_m cos θ₁ − E(π − 2θ₁)]/2πR.**
```

## Which diodes conduct? Circuits with dc sources
<!-- exam: gate -->

When a circuit has several ideal diodes and dc sources, guess the states and check them. Two facts speed this up:

```remember
- An **on** diode has zero voltage across it and a forward (positive) current. An **off** diode has zero current and a reverse (negative) voltage.
- A **current source** must always find a path. If only one path is open, the diode on that path must conduct, whatever voltage it needs.
- Between two possible paths, the current takes the one that ends at the **lower** voltage: the diode to the higher voltage is then reverse biased.
```

```example Worked example 7: three diodes, a switch and three cells
:::given
Common bottom rail. A 10 V cell feeds a 4 A dc current source into node X. D2 goes from X to node Y, which a 20 V cell holds at 20 V. A 2 A dc current source goes from Y into node Z. Switch S connects Z to the bottom rail. D3 goes from Z to a 40 V cell. D1 goes from X to Z. All ideal.
:::find
Which diodes conduct with S ON and with S OFF.
:::idea A current source must have a way. Try the lowest voltage: there it will go, and this keeps the others shut.
:::step S ON: Z is held at 0 V
D3 has 0 V on its anode and 40 V on its cathode: **off**
:::step The 4 A from X can go through D1 (to Z, 0 V) or D2 (to Y, 20 V)
it takes D1, so X = 0 V and D2 (0 V anode, 20 V cathode) is **off**. Only D1 conducts.
:::step S OFF: the 2 A into Z has only one way out
through D3, so **D3 conducts** and Z = 40 V
:::step The 4 A from X can go through D1 (to 40 V) or D2 (to 20 V)
it takes D2, so X = 20 V and D1 (20 V anode, 40 V cathode) is **off**
:::answer
S ON: D1 conducts, D2 and D3 are off. S OFF: D1 is off, D2 and D3 conduct.
:::more **Water always takes the lowest outlet,** and once it flows there, the higher ones stay dry.

**Wrong turns**
- "All diodes with a positive voltage somewhere conduct".
- D2 always, since 10 V or 20 V seem to push.
- Current sources that "stop": a current source never stops: some path must be there.

**Method for such puzzles:** (1) find each source current that needs a path, (2) list the possible ends with their voltages, (3) the lowest wins, (4) check that all others are in reverse.

**Voltage of the sources:** S on: the 4 A source works between 10 V and 0; S off: 10 V → 20 V: it must lift: a real current source is a coil in a chopper.

**What circuit is it?** Boost-like stages: the coils (4 A, 2 A) charge when S is on and push into the higher voltage when S is off: a two-stage (quadratic) boost converter with a single switch: "coil = current source, capacitor = cell": the usual trick for reading a converter.

**Blocking voltages:** D3 40 V; D2 20 V; D1 20 V.
:::remember **Current takes the lowest end.** Then check each diode.
```

## How the exam asks it

### What GATE asks
<!-- exam: gate -->

```remember
- Diode (or SCR at $\alpha = 0$) + pure L: conducts 360°, $i = (V_m/\omega L)(1 - \cos\omega t)$, peak $2V_m/\omega L$.
- Switched on at $\theta_0$: peak $(V_m/\omega L)(1 + \cos\theta_0)$.
- Battery charging: $\theta_1 = \sin^{-1}(E/V_m)$, $I_{avg} = [2V_m\cos\theta_1 - E(\pi - 2\theta_1)]/(2\pi R)$.
- Diode states: a current source must find a path; the current takes the path to the lower voltage.
```

### What APSC asks
<!-- exam: apsc -->

APSC has asked the plainest case: a diode feeding a pure inductance conducts for **360°** (APGCL 2023, copied from GATE 2007).
