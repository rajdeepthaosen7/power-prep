So far we assumed that when a new SCR is fired, it takes the whole load current from the old one in an instant. A real supply has **inductance** (transformer leakage, cables), and current through an inductance cannot jump. So the hand-over takes a short time, the **overlap**, and the output loses a little voltage. This note also covers what power a converter takes from the ac side, and the **dual converter**, two full converters back to back that let a dc motor run in all four quadrants.

## Source inductance and overlap

```definition
- **Commutation:** the hand-over of the load current from the outgoing SCR to the incoming one.
- **Overlap angle $\mu$:** the angle the hand-over takes. During it, the outgoing and incoming SCRs **both** conduct.
- **Source inductance $L_s$:** the inductance in series with each supply line.
```

What happens during the overlap:

- **Single-phase bridge:** for $\mu$ degrees all four SCRs conduct. The bridge output is short-circuited, so $v_o = 0$. The supply drives its full voltage across $L_s$ and the supply current swings from $-I_d$ to $+I_d$.
- **Three-phase bridge:** two phases conduct together through their source inductances. The output terminal sits half way between them: at the **average of the two conducting phase voltages**.

### Overlap in a single-phase full converter
<!-- exam: gate -->

During the overlap the supply voltage sits wholly across $L_s$:

$$L_s\frac{di_s}{dt} = V_m\sin\omega t \quad\Rightarrow\quad \omega L_s\,di_s = V_m\sin\theta\,d\theta$$

The supply current changes by $2I_d$ (from $-I_d$ to $+I_d$) while $\theta$ goes from $\alpha$ to $\alpha + \mu$:

$$\omega L_s(2I_d) = \int_\alpha^{\alpha+\mu}V_m\sin\theta\,d\theta = V_m\big[\cos\alpha - \cos(\alpha + \mu)\big]$$

The output was zero during that time, instead of following the sine. The lost area per half cycle is exactly this integral, $2\omega L_sI_d$. Averaged over $\pi$:

```formula
$$\cos\alpha - \cos(\alpha + \mu) = \frac{2\omega L_sI_d}{V_m}$$
$$V_{dc} = \frac{2V_m}{\pi}\cos\alpha - \frac{2\omega L_s}{\pi}I_d = \frac{V_m}{\pi}\big[\cos\alpha + \cos(\alpha + \mu)\big]$$
The drop $\dfrac{2\omega L_s}{\pi}I_d = 4fL_sI_d$ acts like a resistance $4fL_s$ in series with the output, but it uses no power.
```

### Overlap in a three-phase bridge

Here each commutation moves $I_d$ (not $2I_d$) from one line to another, and the loop contains two source inductances driven by a line voltage. The same steps give:

```formula
$$\cos\alpha - \cos(\alpha + \mu) = \frac{2\omega L_sI_d}{V_{ml}}, \qquad V_{dc} = \frac{3V_{ml}}{\pi}\cos\alpha - \frac{3\omega L_s}{\pi}I_d = \frac{3V_{ml}}{2\pi}\big[\cos\alpha + \cos(\alpha + \mu)\big]$$
Drop $= \dfrac{3\omega L_s}{\pi}I_d = 6fL_sI_d$.
```

### Solving for the overlap angle

A numerical question usually gives the load (say a resistance $R$ with a large inductor) and asks for $\mu$. Do it in two steps: first the current from the dc loop, then $\mu$ from the commutation equation.

```example Worked example 1: overlap angle of a single-phase bridge
:::given
Single-phase full thyristor bridge, 230 V, 50 Hz; load 10 Ω with a very large inductance; cable inductance 2.28 mH (no resistance); $\alpha = 45°$.
:::find
Overlap angle $\mu$.
:::idea The coil in the supply does not let the current jump. For a short time old and new pair both conduct.
:::step dc loop: $\dfrac{2V_m}{\pi}\cos\alpha - \dfrac{2\omega L_s}{\pi}I_d = I_dR$
$207.1\times0.7071 = 146.4$ V; $\dfrac{2\omega L_s}{\pi} = \dfrac{2\times314.16\times0.00228}{\pi} = 0.456$ Ω
:::step Current
$I_d = \dfrac{146.4}{10 + 0.456} = 14.0$ A
:::step Commutation equation
$\cos(45° + \mu) = 0.7071 - \dfrac{2\times0.7163\times14.0}{325.3} = 0.7071 - 0.0617 = 0.6454$
:::step Angle
$45° + \mu = 49.80°$
:::answer
**$\mu \approx 4.80°$.**
:::more **A hand-over takes time, and during it the hill gives nothing.**

**Wrong turns**
- 14.6 A without the drop; small effect.
- One ωL_sI instead of 2.
- μ = 49.8°: this is α + μ.

**μ = 4.8°** ≈ 0.27 ms.

**The two equations always together:** (1) loop: gives I; (2) cos α − cos(α + μ) = 2ωL_sI/V_m.

**Average output:** 140 V, instead of 146.4: 4% less.

**At α = 0** with the same current: μ = 20.2°: greater! At 90°: 3.5°: μ is smallest near 90°, as there the supply voltage that drives the change-over is greatest: often asked qualitatively.

**In inverter mode** μ must end before 180°.

**2.28 mH:** ωL = 0.716 Ω: a long, thin cable.

**No heat** by this "resistance" 0.456 Ω.
:::remember **cos α − cos(α + μ) = 2ωL_sI/V_m.**
```

### Displacement factor with overlap

The supply current is no longer a sharp square wave: it rises during the overlap. Its fundamental lags the voltage by about the middle of the rise, so

```formula
$$\text{Displacement factor} = \cos\phi_1 \approx \cos\left(\alpha + \frac{\mu}{2}\right)$$
Overlap makes the input power factor a little **worse**.
```

```example Worked example 2: displacement factor with overlap
:::given
Single-phase full thyristor bridge; $\alpha = 25°$, $\mu = 10°$, constant 20 A dc.
:::find
Fundamental power factor (displacement factor) at the ac mains.
:::idea The current now changes over a little later: on average half an overlap.
:::step $\alpha + \mu/2$
$25° + 5° = 30°$
:::step Cosine
$\cos30° = 0.866$
:::answer
**0.866.** $\cos25° = 0.906$ ignores the overlap.
:::more **The delayed train leaves at 25, is fully gone at 35:** on average at 30.

**Wrong turns**
- 0.906.
- cos 35°.
- 0.9 multiplied: that is the total pf: 0.78.

**Exact:** ½[cos α + cos(α + μ)] = ½(0.906 + 0.819) = 0.863: near ✓.

**Why does overlap also help?** Edges softer: distortion factor from 0.90 to about 0.91.

**Fundamental's rms:** 18 A; Q = V·18·0.5.

**20 A is needed for nothing** in this question.

**Three-phase:** the same formula.

**Diode bridge with overlap** μ = 20°: cos 10° = 0.985.

**In inverter:** α = 150°, μ = 10: cos 155°: the power sign minus; pf in size 0.906.

**HVDC:** cos φ = cos(α + μ/2) is the base of all reactive power planning there.
:::remember **DPF = cos(α + μ/2).**
```

### Output voltage during overlap

```example Worked example 3: output of a 3-phase full converter during overlap
:::given
3-phase full converter; overlap in progress.
:::find
Output voltage during the overlap.
:::idea Two phases hold on to one rail with equal coils. The rail lies in the middle.
:::step Two phases conduct together through equal source inductances
the common terminal sits half way between them
:::answer
**The average of the two conducting phase voltages.** (In a single-phase bridge, where both supply terminals are shorted together, it is zero.)
:::more **Two people of equal strength hold a rope's end:** it stays in the middle.

**Wrong turns**
- Zero.
- The higher one: before; the lower one.
- Line voltage/2 only: plus the other rail: the output is (average of two phases) − third phase = −1.5 times the third phase ✓.

**Example:** at the instant when v_a = v_b = 0.5: v_c = −1: output 1.5V_m (phase).

**Loss of area** each time: L_s·I_d: six times a cycle: 6fL_sI_d ✓ = 3ωL_sI/π: formula from this picture.

**In the line voltage at the plant** one sees notches: v_ab = 0 during the overlap: disturb other devices: "notching": cured by input chokes.

**Single-phase bridge:** all four conduct: supply shorted by L_s: output 0 ✓.

**During the overlap three valves are on;** otherwise two.
:::remember **Three-phase: average of both. Single-phase: zero.**
```

## Real and reactive power of a converter
<!-- exam: gate -->

Think of the converter as a load on the ac mains.

- **Real power** is $P = V_{dc}I_d$. It is positive for $\alpha < 90°$ (rectifier: the converter **takes** power) and negative for $\alpha > 90°$ (inverter: the converter **gives** power to the ac side).
- **Reactive power.** The fundamental of the supply current lags the voltage by $\alpha$, whatever $\alpha$ is. A current that lags means the converter **draws** reactive power, $Q = V_sI_1\sin\alpha$. For $0 < \alpha < 180°$, $\sin\alpha > 0$: the converter **always draws** reactive power, in both modes.

```remember
| Mode | Real power | Reactive power |
|---|---|---|
| Rectifier ($\alpha < 90°$) | drawn from the ac side | drawn |
| Inverter ($\alpha > 90°$) | delivered to the ac side | still drawn |

A line-commutated converter can never deliver reactive power. That is why HVDC stations need large capacitor banks.
```

```example Worked example 4: inverter mode, P and Q
:::given
A line-commutated converter working in inverter mode.
:::find
Which way do real and reactive power flow?
:::idea It fires with delay, so the current always lags. This holds in both directions of power.
:::step Real power
$\alpha > 90°$: $V_{dc}I_d < 0$, so it **delivers** real power to the ac supply
:::step Reactive power
the current still lags by $\alpha$: it **draws** reactive power
:::answer
**It delivers real power to the ac supply and draws reactive power from it.** "Delivers both" is the classic slip.
:::more **The late riser is late in both directions.**

**Wrong turns**
- "Delivers both".
- Leading.
- Q changes its sign with P.

**Picture:** current phasor at −α: α from 0 to 180: always in the lower half: P = VI₁ cos α ±, Q = VI₁ sin α always + ✓: half circle diagram.

**Worst at 90°:** only Q.

**Example HVDC:** inverter with 1000 MW needs 500 to 600 MVAr: filters and capacitor banks fill halls.

**What could give leading current?** Forced commutation (GTO, IGBT): fire early, turn off early: today's converters choose Q freely.

**Synchronous generator nearby** gives the voltage **and** the Q: a line-commutated inverter cannot feed a dead network (no black start) ✓: another exam sentence.
:::remember **A line-commutated converter always takes Q.**
```

## Dual converter
<!-- exam: gate -->

A full converter gives current only one way. To reverse a dc motor (or brake it while running backwards), the armature current must reverse too. A **dual converter** is two full converters connected back to back (anti-parallel) across the load:

- Converter 1 supplies positive current (forward motoring, or forward braking when it inverts).
- Converter 2 supplies negative current.
- Together they cover all **four quadrants** of the $V$-$I$ plane.

Both converters must give the **same** average voltage at the load. Converter 2 is connected the other way round, so its own output must be the negative of converter 1's:

$$V_{d0}\cos\alpha_1 = -V_{d0}\cos\alpha_2 \quad\Rightarrow\quad \cos\alpha_2 = -\cos\alpha_1 = \cos(180° - \alpha_1)$$

```formula
$$\alpha_1 + \alpha_2 = 180°$$
When converter 1 rectifies ($\alpha_1 < 90°$), converter 2 inverts ($\alpha_2 > 90°$), and the other way round.
```

### Circulating and non-circulating modes

The **average** voltages match, but the **instantaneous** voltages of the two converters do not. Their difference drives a current round the loop formed by the two converters: the **circulating current**.

```remember
- **Circulating-current mode:** both converters are fired all the time; a **reactor** between them limits (does not stop) the circulating current. Either converter is always ready, so the load current reverses **smoothly and at once**: fast response. Cost: the reactor, and extra losses.
- **Non-circulating mode:** only one converter is fired at a time. Before the other is started, the current must reach zero and a short **dead time** is allowed. No reactor is needed, but the reversal is slower.
```

```example Worked example 5: what the circulating current gives
:::given
A dual converter working with circulating current.
:::find
Its effect on current reversal.
:::idea Both work all the time, so the motor current can change its direction without a pause.
:::step Both converters conduct all the time
no waiting for the current to die out
:::answer
**It allows smooth reversal of load current with improved speed of response.** The reactor limits the circulating current; it does not stop it.
:::more **Two engines always running, one in each direction:** no time for starting.

**Wrong turns**
- "Improves pf": it gets worse.
- "Reduces the losses".
- "No reactor needed".

**Two modes**

| | circulating | non-circulating |
|---|---|---|
| both fired | yes, α₁ + α₂ = 180° | one only |
| reactor | needed | not |
| reversal | at once | pause 5 to 20 ms |
| losses, pf | worse | better |

**Why circulating at all?** Averages equal, instantaneous values not: difference drives the current through the reactor.

**Continuous current even at no load:** speed curves straight ✓ a second gain.

**Where?** Rolling mills reversing in a second; lifts; today mostly the pause-type with quick electronics.
:::remember **Quick, but needs a reactor.**
```

```example Worked example 6: firing angles of a dual converter for a motor
:::given
220 V, 1400 rpm, 40 A separately excited dc motor, $R_a = 0.4$ Ω; single-phase circulating-current dual converter on 220 V ac. Motoring at 50 % rated torque and 1000 rpm.
:::find
Firing angles of the two converters.
:::idea Both must give the same average voltage.
:::step Back emf at rated speed
$E = 220 - 40\times0.4 = 204$ V
:::step At 1000 rpm (same field)
$E = 204\times\dfrac{1000}{1400} = 145.7$ V
:::step Half torque means half current
$I_a = 20$ A; $V = 145.7 + 20\times0.4 = 153.7$ V
:::step Converter 1
$0.9\times220\cos\alpha_1 = 198\cos\alpha_1 = 153.7$, so $\cos\alpha_1 = 0.776$ and $\alpha_1 = 39.1°$
:::step Converter 2
$\alpha_2 = 180° - 39.1° = 140.9°$
:::answer
**About 39° and 141°.**
:::more **Two men on a seesaw set to the same level.**

**Wrong turns**
- α₂ = 39.1 or 129.
- 1000 rpm: V ratio of 220: 157.
- Half torque → half voltage.

**Order:** speed → E; torque → I; sum → V; → α ✓.

**For regenerative braking** at 1000 rpm with 20 A: V = 145.7 − 8 = 137.7: 2 takes over: α₂: 198 cos α₂ = −137.7: 134.1°, α₁ = 45.9 ✓.

**For reverse running:** both signs change: α₁ = 140.9, α₂ = 39.1.

**Rated point:** 220 V needed, but only 198 available at α = 0!: this motor cannot reach rated speed from 220 V ac: the examiner's circuit works only at reduced speed: such a check is worth a thought.

**0.776:** cos⁻¹ → 39.1 ✓.
:::remember **α₁ + α₂ = 180°.**
```

```watchout
- Overlap lowers $V_{dc}$ and lowers the displacement factor ($\cos(\alpha + \mu/2)$).
- Single-phase overlap equation has $2\omega L_sI_d$ on the right with $V_m$; three-phase has $2\omega L_sI_d$ with $V_{ml}$, but the voltage drop is $3\omega L_sI_d/\pi$.
- Dual converter: $\alpha_1 + \alpha_2 = 180°$, not $90°$.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- Output during overlap: single-phase 0; three-phase the average of the two conducting phases.
- Dual converter: $\alpha_1 + \alpha_2 = 180°$; circulating mode gives fast, smooth reversal.
- A line-commutated converter always draws reactive power.
```

### What GATE asks
<!-- exam: gate -->

```remember
- $\cos\alpha - \cos(\alpha + \mu) = \dfrac{2\omega L_sI_d}{V_m}$ (single-phase); $V_{dc} = \dfrac{2V_m}{\pi}\cos\alpha - 4fL_sI_d$.
- Displacement factor $\approx \cos(\alpha + \mu/2)$.
- Dual converter with a motor: find $E$ and $I_a$ first, then $\alpha_1$; $\alpha_2 = 180° - \alpha_1$.
```
