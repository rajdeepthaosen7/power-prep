A battery, a solar panel or a rectified dc link gives **dc**. But a fan, a pump motor or the grid needs **ac**. A circuit that turns dc into ac is an **inverter**. It has no moving parts: it uses switches to connect the dc source to the load first one way round, then the other way round, again and again. This note builds the two basic single-phase inverters from that one idea, then works out what their square-wave output contains and what it does to an inductive load.

## What an inverter does
<!-- exam: apsc -->

Take a battery, a lamp and a **double-pole change-over switch**. Throw the switch one way: current goes through the lamp from left to right. Throw it the other way: the battery is reversed, and current goes from right to left. Flip the switch 50 times a second and the lamp gets an alternating voltage at 50 Hz. That hand-flipped switch is an inverter.

A real inverter does the same with semiconductor switches (IGBTs, MOSFETs, or thyristors in older designs), flipped by a control circuit at exactly the frequency we want.

```definition
An **inverter** converts **dc into ac** of the wanted frequency (and, with the methods of the next note, the wanted voltage). It is the reverse of a rectifier.
- **Voltage source inverter (VSI):** the dc side is a stiff **voltage** (a battery or a big capacitor). The switches decide the output **voltage** wave; the load decides the current.
- **Current source inverter (CSI):** the dc side is a stiff **current** (a source with a big series inductor). The switches decide the output **current** wave; the load decides the voltage. (The fourth note of this chapter covers it.)
```

Why is the frequency so easy to set? Because the output frequency is simply how often the control circuit flips the switches. Flip them 400 times a second and you get 400 Hz. Nothing in the circuit depends on a supply frequency, because there is no ac supply.

## The half-bridge inverter

**How it is connected.** Split the dc supply into two equal halves, $V_{dc}/2$ each, with a midpoint O (in practice two equal capacitors across one source make this midpoint). Put two switches in series across the whole supply: S1 from the + rail down to a point A, and S2 from A down to the − rail. This pair of switches is called a **leg**, and A is its **pole**. The load goes between A and O.

![The half-bridge inverter: two half supplies with midpoint O, one leg S1 and S2 with their diodes, the load between A and O](fig:pe5-hb-ckt)

**How it works, step by step.**
- **S1 on, S2 off:** A is joined to the + rail. The top half supply drives current through the load. $v_{AO} = +V_{dc}/2$.
- **S2 on, S1 off:** A is joined to the − rail. Now the bottom half supply is across the load, the other way round. $v_{AO} = -V_{dc}/2$.
- Turn S1 on for half a period and S2 for the other half. The load sees a **square wave** between $+V_{dc}/2$ and $-V_{dc}/2$.

**The one rule of every leg.** S1 and S2 must **never** be on together. If they were, they would join the + rail to the − rail through almost zero resistance: a dead short across the supply, called **shoot-through**, which destroys the switches. So the control leaves a tiny gap, the **dead time** (a few microseconds), between turning one switch off and turning the other on.

## The full-bridge inverter

**How it is connected.** Use one whole supply $V_{dc}$ and **two** legs. Left leg: S1 (top) and S4 (bottom), pole A. Right leg: S3 (top) and S2 (bottom), pole B. The load goes between the two poles, A and B. (Each switch has a diode across it; the next section explains why.)

![The full-bridge inverter: two legs, S1/S4 and S3/S2, the load between their poles A and B](fig:pe5-fb-ckt)

**How it works.** The switches work in **diagonal pairs**:
- **S1 and S2 on:** A is on the + rail and B on the − rail. Current flows from A through the load to B. $v_{AB} = +V_{dc}$.
- **S3 and S4 on:** now B is on the + rail and A on the − rail. Current is pushed the other way. $v_{AB} = -V_{dc}$.

So the full bridge gives a square wave between $+V_{dc}$ and $-V_{dc}$: **twice** the swing of the half bridge from the same supply, with no need to split the supply. That is why most single-phase inverters are full bridges.

![The square-wave output of the half bridge (plus and minus Vdc/2) and of the full bridge (plus and minus Vdc)](fig:pe5-hbfb)

| | Half bridge | Full bridge | Why |
|---|---|---|---|
| Switches | 2 (one leg) | 4 (two legs) | the full bridge needs a second pole for the other end of the load |
| Supply | split into two halves (midpoint O) | one supply | the half bridge's load returns to the midpoint |
| Output levels | $\pm V_{dc}/2$ | $\pm V_{dc}$ | the two poles of the full bridge move in opposite directions |
| Peak voltage on each switch | $V_{dc}$ | $V_{dc}$ | an off switch has the whole supply across it, its partner being on |

## Why every switch needs a feedback diode

Look again at the circuits: each switch has a diode across it, pointing **up**, back towards the + rail. Why?

Almost every real load has inductance (a motor winding, a transformer, a filter inductor). **The current in an inductor cannot change suddenly.** So think about the moment the bridge reverses the voltage:
- Just before, S1 and S2 were on and the current flowed from A to B (positive).
- Now S1 and S2 turn off and S3, S4 are told to turn on. The voltage across the load reverses to $-V_{dc}$.
- But the inductor keeps the current flowing from A to B for a while. S3 and S4 cannot carry it: a transistor carries current only downward, from its top to its bottom, and this current would have to flow the wrong way through them.
- So the current finds the diodes **D3 and D4**: up through D4 from the − rail into A, through the load, out of B, up through D3 into the + rail. The current is now flowing **into** the + terminal of the source: the load's stored energy is being **fed back** to the supply. That is why these are called **feedback diodes**.
- The current falls (the voltage opposes it), reaches zero, and then reverses. Only now do S3 and S4 actually carry it.

![Square-wave voltage on an R-L load: the current lags, and in each half cycle the diodes conduct first, then the switches](fig:pe5-rl)

So each half cycle has two parts:

| Part of the cycle | Voltage | Current | Devices carrying the current | Energy |
|---|---|---|---|---|
| Just after S1, S2 are turned on | $+V_{dc}$ | still negative | D1 and D2 | load gives energy back to the supply |
| After the current crosses zero | $+V_{dc}$ | positive | S1 and S2 | supply gives energy to the load |
| Just after S3, S4 are turned on | $-V_{dc}$ | still positive | D3 and D4 | given back |
| After the next zero crossing | $-V_{dc}$ | negative | S3 and S4 | taken from the supply |

The rule to remember: **voltage and current of the same sign: switches carry it. Opposite signs: diodes carry it.**

A bonus: when S1 is given its gate signal, its own diode D1 is still conducting, so the voltage across S1 is only a diode drop, nearly zero. S1 then takes over the current as it passes through zero. So with a lagging load the switches turn **on at zero voltage** (zero voltage switching, ZVS), with almost no turn-on loss. They still turn **off** while carrying full current, so turn-off is the lossy event.

```remember
- With an inductive load the current lags the voltage, so after every reversal the **feedback diodes** conduct first and return energy to the dc source.
- Same sign of $v_o$ and $i_o$: the switches conduct. Opposite signs: the diodes conduct.
- With a lagging load the switches turn on at zero voltage (their diode was conducting) but turn off with full current.
```

```example Worked example 1: who carries the current when vo < 0 and io > 0
:::given
A full-bridge VSI (Q1, Q4 on the left leg, Q3, Q2 on the right leg, each with its diode D1 to D4) gives a 50 Hz square wave to an R-L load. The current $i_o$ is taken positive from the left pole through the load.
:::find
The devices that carry the current while $v_o < 0$ and $i_o > 0$.
:::idea The current cannot turn at once after the voltage has turned. Till then the diodes carry it back.
:::step The voltage is negative
Q3 and Q4 have been turned on (Q1 and Q2 are off)
:::step The current is still positive
it flows the old way, from the left pole through L and R to the right pole: the inductor has not let it reverse yet
:::step That direction is impossible for Q3 and Q4
in the right leg it must go up into the + rail (through D3), in the left leg it comes up from the − rail (through D4)
:::answer
**D3 and D4**. (The voltage and current have opposite signs, so the diodes conduct and energy flows back to the source.)
:::more **A heavy ship after the order "back":** the engine already pulls backward, the ship still glides forward.

**Wrong turns**
- Q3 and Q4 named: they have their gate signal, but the current goes the other way.
- D1, D2: these serve the opposite case (voltage +, current −).
- "No device, the current stops".

**A small table settles all such questions**

| voltage | current | devices |
|---|---|---|
| + | + | Q1, Q2 |
| − | + | D3, D4 |
| − | − | Q3, Q4 |
| + | − | D1, D2 |

✓ same signs: transistors; different signs: diodes.

**Where does the energy go?** Voltage times current is negative: the coil gives back to the dc side: "feedback diodes" ✓: the dc capacitor swallows it.

**With pure R** no diode ever works; with pure L half the time (example 9).

**With a leading load** (R, L, C under-damped) the current turns **before** the voltage: then transistors end first and diodes last: thyristors turn off by themselves: load commutation ✓ next chapters.
:::remember **v and i of unlike sign → diodes.**
```

```example Worked example 2: how the IGBTs switch
:::given
The same square-wave VSI with a lagging R-L load.
:::find
Whether the IGBTs turn on or off at zero voltage (ZVS) or zero current (ZCS).
:::idea With a lagging load its diode conducts first, so the transistor turns on with no voltage across it.
:::step Turn-on
each IGBT gets its gate signal while its own anti-parallel diode is conducting, so the voltage across it is about zero; it takes the current when the current reverses
:::step Turn-off
the IGBT is switched off at the end of its half cycle while carrying the full load current; the current is not zero then
:::answer
**ZVS during turn-on.** (Not ZCS at turn-off: the current at that instant is near its peak.)
:::more **Entering a room through a door that already stands open,** and leaving by slamming it.

**Wrong turns**
- ZCS at turn-on called the full answer: the current is also about zero there, but the usual word is ZVS because the diode holds the voltage at zero.
- "Both soft".
- Leading load mixed in.

**Loss at turn-off:** v and i overlap: ½V I t_off: 300 V, 20 A, 0.3 µs: 0.9 mJ each time; at 50 Hz: nothing; at 20 kHz: 18 W ✓ therefore the topic matters only in PWM.

**A capacitor across the switch** helps here: voltage rises slowly while the current dies; and it is not shorted at turn-on because the diode has emptied it ✓: lossless snubber: the idea of resonant bridges.

**Leading load:** mirror: hard turn-on, soft turn-off (ZCS): good for thyristors.

**Dead time** between the two switches of a leg: the diode fills the gap ✓.
:::remember **Lagging: ZVS at turn-on. Leading: ZCS at turn-off.**
```

## The square wave and its harmonics

A square wave is not a sine wave, so the load does not get a pure sine. To know how good the output is, break the square wave into sine waves (a **Fourier series**).

**Setting it up.** Take a square wave that is $+V$ from 0 to $\pi$ and $-V$ from $\pi$ to $2\pi$ (for the full bridge $V = V_{dc}$; for the half bridge $V = V_{dc}/2$).
- Its average is zero: no dc term.
- It is an **odd** function (the part just before 0 is the negative of the part just after), so it has only **sine** terms.
- The second half cycle is the first one turned upside down (**half-wave symmetry**). Such a wave has only **odd** harmonics: 1, 3, 5, 7 ...

**The size of each harmonic.** The coefficient of $\sin n\omega t$ is
$$b_n = \frac{2}{\pi}\int_0^{\pi} V\sin n\theta\,d\theta = \frac{2V}{n\pi}\Big[-\cos n\theta\Big]_0^{\pi} = \frac{2V}{n\pi}(1 - \cos n\pi)$$
For odd $n$, $\cos n\pi = -1$, so $1 - \cos n\pi = 2$ and $b_n = \dfrac{4V}{n\pi}$. For even $n$, $\cos n\pi = +1$ and $b_n = 0$. (We doubled the integral from 0 to $\pi$ because, with half-wave symmetry, the second half cycle gives the same amount as the first.)

$$v_o = \frac{4V}{\pi}\left(\sin\omega t + \frac13\sin3\omega t + \frac15\sin5\omega t + \cdots\right)$$

![A square wave, its fundamental (peak 4V/π, a little taller than the square wave) and its third harmonic; the harmonic peaks fall as 1, 1/3, 1/5 ...](fig:pe5-harm)

Notice that the fundamental's peak, $4V/\pi = 1.27V$, is **taller** than the square wave itself. That is not a mistake: the square wave is "fuller" than a sine of the same height, so its fundamental must be taller to carry the same area.

**The numbers to keep.** The rms of a sine is its peak $/\sqrt2$:
$$V_{1,rms} = \frac{4V}{\pi\sqrt2} = \frac{2\sqrt2}{\pi}V = 0.9V$$
- Full bridge ($V = V_{dc}$): $V_{1,rms} = 0.9V_{dc}$, $V_{1,peak} = \dfrac{4V_{dc}}{\pi}$.
- Half bridge ($V = V_{dc}/2$): $V_{1,rms} = 0.45V_{dc}$, $V_{1,peak} = \dfrac{2V_{dc}}{\pi}$.
- The rms of the whole square wave is just $V$ (its square is $V^2$ all the time).
- The $n$th harmonic is $\dfrac1n$ of the fundamental: 3rd = 33.3 %, 5th = 20 %, 7th = 14.3 %.

**Total harmonic distortion (THD)** measures how far the wave is from a sine: the rms of all the harmonics together, divided by the fundamental rms. Since $V_{rms}^2 = V_1^2 + (\text{all the harmonics})^2$:
$$\text{THD} = \frac{\sqrt{V_{rms}^2 - V_1^2}}{V_1}$$

```formula
| | Full bridge (square wave) | Half bridge (square wave) |
|---|---|---|
| Output levels | $\pm V_{dc}$ | $\pm V_{dc}/2$ |
| Fundamental peak | $\dfrac{4V_{dc}}{\pi} = 1.27V_{dc}$ | $\dfrac{2V_{dc}}{\pi} = 0.637V_{dc}$ |
| Fundamental rms | $0.9V_{dc}$ | $0.45V_{dc}$ |
| Total rms | $V_{dc}$ | $V_{dc}/2$ |
| Harmonic $n$ (odd only) | $\dfrac1n$ of the fundamental | $\dfrac1n$ of the fundamental |
| THD | 48.3 % | 48.3 % |
```

```example Worked example 3: fundamental of a full bridge from 230 V
:::given
A single-phase full-bridge inverter has a dc input of 230 V (square-wave output).
:::find
The rms value of the fundamental component of the output voltage.
:::idea A square wave holds a sine that is even a little higher than the square itself.
:::step Fundamental peak
$\dfrac{4 \times 230}{\pi}$
:::step rms
$0.9 \times 230 = 207$ V
:::answer
**207 V.** (A half bridge would give $0.45 \times 230 = 103.5$ V. The 230 V itself is the rms of the whole square wave, not of its fundamental.)
:::more **A box filled with a soft ball:** the ball's top looks out above the box, yet its volume is smaller.

**Wrong turns**
- 230: rms of the whole wave.
- 293: peak.
- 230/√2 = 163.
- 103.5: half bridge.

**Peak 293 V is higher than 230:** no contradiction: harmonics cut it down ✓.

**Do the harmonics add up?** 207² + 69² + 41.4² + 29.6² + 23² = 42,849 + 4761 + 1714 + 876 + 529 = 50,729; whole: 52,900 ✓ the rest is higher orders.

**To get 230 V fundamental** one needs 255 V dc; from rectified 230 V mains (325 V) by a pulse width of 104° ✓ next lesson.

**Motor on this wave:** torque only from 207 V; the rest only heats.

**0.9 again:** full-wave rectifier mean 0.9V_rms ✓ the same number seen from the other side.
:::remember **Rms of the fundamental 0.9V, half bridge 0.45V.**
```

```example Worked example 4: a 400 Hz square wave from 220 V
:::given
A full bridge fed from 220 V dc gives a 400 Hz square wave across the load.
:::find
The rms value of the fundamental of the load voltage.
:::idea The frequency only says how fast, not how high.
:::step The frequency
does not change the size: only the levels $\pm 220$ V matter
:::step rms of the fundamental
$0.9 \times 220 = 198$ V
:::answer
**198 V** (the official range is 196 to 200).
:::more **The drummer beats faster, not harder.**

**Wrong turns**
- 220 · 8.
- 280 (peak).
- 99 (half bridge).

**Why 400 Hz?** Aircraft and ships: transformers and motors there are about a third of the weight, since V = 4.44 f φ N: eight times f: eight times less flux needed ✓.

**With an L in the load** the frequency does matter: current falls: X = ωL.

**First harmonic to be filtered:** 1200 Hz: small filter ✓: another gain.

**Harmonic voltages:** 66 V at 1200 Hz, 39.6 V at 2000 Hz.

**Range 196 to 200:** made for 0.9 and 0.9003 ✓: no worry about rounding.

**Time per question:** 15 seconds; so read "rms or peak", "half or full bridge" for 10 of them.
:::remember **0.9V_dc.**
```

```example Worked example 5: size of the 5th harmonic
:::given
A single-phase inverter with a square-wave output.
:::find
The 5th harmonic as a percentage of the fundamental.
:::idea The higher the order, the smaller, in just that ratio.
:::step From the series
$b_5/b_1 = \dfrac{4V/5\pi}{4V/\pi} = \dfrac15$
:::answer
**20 %.** (3rd: 33.3 %, 7th: 14.3 %.)
:::more **A family photo:** each child exactly as small as its number says.

**Wrong turns**
- 1/25 = 4%: that is for a triangle wave (or for the current in a pure coil) ✓.
- 5%.
- Even harmonics listed.

**In the current of an inductive load** each harmonic is divided once more by n: 4% ✓: so the current looks like a triangle.

**Power in R:** 1/25 of the fundamental's: 4%.

**Percent of the whole rms:** 18/100 V: 18%: read "of the fundamental".

**Memory row:** 100, 33.3, 20, 14.3, 11.1, 9.1.

**For three-phase line voltage** the same 20% for the 5th, but no 3rd ✓.

**Filter thought:** LC with corner at 100 Hz: the 3rd is weakened by about 8, the 5th by 24 ✓ (n² · ¼ − 1).
:::remember **V_n = V₁/n, n odd.**
```

```example Worked example 6: THD of a square wave
:::given
A full-bridge square wave of height $V$.
:::find
Its total harmonic distortion.
:::idea The whole less the fundamental is the dirt.
:::step Squares
$V_{rms}^2 = V^2$; $V_1^2 = (0.9V)^2 = 0.81V^2$
:::step Harmonics
$\sqrt{V^2 - 0.81V^2} = \sqrt{0.19}\,V = 0.436V$
:::step THD
$0.436V/0.9V = 0.484$
:::answer
About **48 %.** (A sine has 0 %. This large distortion is why the next note shapes the wave.)
:::more **The skin of the fruit:** whole minus flesh, but in squares.

**Wrong turns**
- 1 − 0.9 = 10%.
- 0.436 (relative to the whole).
- Only the 3rd: 33.3%.

**Exact:** √(π²/8 − 1) = 0.4834 ✓ a formula with a nice proof: 1 + 1/9 + 1/25 and so on = π²/8.

**Without the triplens** (three-phase line voltage): 31% ✓: √(π²/9 − 1) = 0.311.

**Table**

| wave | THD |
|---|---|
| square | 48.3% |
| 120° pulse | 31.1% |
| best single pulse (about 134°) | 29% |
| three-phase line | 31.1% |

**Distortion factor** (fundamental/whole) = 0.9 ✓ other name, other number.

**Grid rule:** below 5%: so inverters need PWM and a filter.
:::remember **THD = √(V² − V₁²)/V₁ = 48 %.**
```

## A square wave across a pure inductor

A large motor winding is close to a pure inductor. What current does a square wave push through it?

The inductor rule is $v = L\,\dfrac{di}{dt}$, so $\dfrac{di}{dt} = \dfrac{v}{L}$.
- While $v = +V_{dc}$ (a constant), the current rises at a **constant** rate $V_{dc}/L$: a straight line up.
- While $v = -V_{dc}$, it falls at the same rate: a straight line down.

So the current is a **triangle**. In steady state it has no dc part (if it had one, nothing would ever remove it), so the triangle sits symmetrically between $-I_p$ and $+I_p$.

**The peak.** In one half period $T/2$ the current rises from $-I_p$ to $+I_p$, a change of $2I_p$:
$$2I_p = \frac{V_{dc}}{L}\cdot\frac{T}{2} \qquad\Rightarrow\qquad I_p = \frac{V_{dc}T}{4L}, \qquad \text{peak-to-peak} = \frac{V_{dc}T}{2L}$$

![Square-wave voltage across a pure inductor: a triangular current; the diodes carry the first quarter of each half cycle, the switches the second](fig:pe5-lcur)

**Who carries the current?** The current crosses zero exactly in the middle of each half cycle (a quarter period after the switching). So in each half cycle the **diodes conduct for the first quarter period** (voltage and current of opposite sign), and the switches for the second quarter. The average power is zero: what the inductor takes in one quarter, it gives back in the next.

```example Worked example 7: peak current of a 0.1 H load
:::given
A single-phase VSI from 200 V dc feeds a pure inductance of 0.1 H in 180° square-wave mode at 50 Hz. The load current has no dc component.
:::find
The peak inductor current $i_o$.
:::idea Steady voltage on a coil: a straight ramp. From −I_p to +I_p in half a period.
:::step Half period
$T/2 = 10$ ms
:::step Rise in a half period
$\Delta i = \dfrac{200 \times 0.01}{0.1} = 20$ A (from $-I_p$ to $+I_p$)
:::step No dc part
$I_p = 20/2$
:::answer
**10 A.**
:::more **Filling and emptying a tank with the same pump:** level swings equally above and below the middle.

**Wrong turns**
- 20 A: whole swing.
- 5: a quarter.
- 200/(2π · 50 · 0.1) = 6.4: that is dc voltage over reactance: not a peak of anything.

**Compare the fundamental:** peak 254.6/31.4 = 8.1 A ✓ below 10: triangle peak/(π²/8) = 8.1 ✓.

**rms of the triangle:** 10/√3 = 5.77 A.

**"No dc component" matters:** switching on at zero current: the first half wave climbs to 20 A and the current swings between 0 and 20: with a dc part that R later eats ✓: inrush of transformers.

**Formula also:** I_p = V/(4fL) = 200/20 = 10 ✓ quick.

**The peak lies** at the voltage's turning moment; zero in the middle ✓.
:::remember **I_p = V(T/2)/(2L).**
```

<!-- paper: 2024 -->
```example Worked example 8: peak-to-peak current of a 20 mH load
:::given
A single-phase full-bridge VSI, 100 V dc, square wave in 180° mode at 50 Hz, purely inductive load of 20 mH.
:::find
The peak-to-peak load current.
:::idea The whole climb in a half period is the peak-to-peak value.
:::step Rise in one half period
$\dfrac{V_{dc}}{L}\cdot\dfrac{T}{2} = \dfrac{100}{0.02} \times 0.01$
:::answer
**50 A** peak to peak ($\pm 25$ A).
:::more **The same tank: here the whole difference of the levels is asked.**

**Wrong turns**
- 25 A.
- 100/6.28 = 15.9.
- Full period: 100 A.

**ΔI = V/(2fL)** = 100/2 = 50 ✓.

**Which one is asked?** "peak" ±25; "peak-to-peak" 50; "rms" 14.4; "fundamental rms" 90/6.28 = 14.3 ✓ nearly the same as the whole rms: since the current is almost clean.

**THD of the triangle current:** √(1.0147 − 1) = 12% ✓ against 48% of the voltage: the coil as a filter.

**With 20 kHz switching** the same coil: 0.125 A: PWM.

**Twice the L or f:** half; twice V: double.

**Stored energy at the peak:** ½ · 0.02 · 625 = 6.25 J, swings to the dc capacitor and back twice per cycle ✓.
:::remember **ΔI = V(T/2)/L.**
```

```example Worked example 9: how long each feedback diode conducts
:::given
A full-bridge VSI with transistors T1 to T4 and feedback diodes D1 to D4 feeds a purely inductive load in square-wave mode at 50 Hz. The average load current is zero.
:::find
The time each feedback diode conducts in one cycle.
:::idea With a pure coil the current is still backward for a quarter of a period.
:::step Where the current is zero
in the middle of each half cycle, a quarter period after the switching
:::step Diode interval
from the switching to that zero: $T/4 = 20/4 = 5$ ms; each diode pair does this once per cycle
:::answer
**5 ms** (and each transistor pair also 5 ms).
:::more **A swing pushed from behind while it still comes back:** for a quarter of the time the push only brakes.

**Wrong turns**
- 10 ms: a half cycle.
- 2.5 ms.
- 0: "diodes only protect".

**Balance:** in 5 ms the coil gives back just what it took in the other 5 ms ✓: mean power zero.

**R-L load:** diode time = φ/ω for a rough estimate with the fundamental: with 45°: 2.5 ms ✓.

**Each diode's mean current:** for ±25 A: triangle ½ · 25 · 5 ms per 20 ms = 3.1 A; the transistor the same ✓.

**At 60 Hz** 4.17 ms.

**Word check:** "each feedback diode in one cycle": once per cycle, 5 ms. Two pairs together 10 ms.

**Rating rule:** motors with low pf need big diodes; with pf 1 small ones; in regeneration the diodes carry the most ✓.
:::remember **Diode T/4, transistor T/4.**
```

```example Worked example 10: rms current of one switch
:::given
A full-bridge VSI made of ideal MOSFETs feeds an inductor. S1 and S2 are on for the first 10 µs, S3 and S4 for the next 10 µs. The inductor current is a triangle between −5 A and +5 A, rising while S1 and S2 are on.
:::find
The rms current of S1.
:::idea A ramp through zero has rms peak over √3; then only half of the time.
:::step What S1 carries
while it is on (0 to 10 µs) it carries the inductor current, which ramps from −5 A to +5 A (an ideal MOSFET channel conducts both ways, so we count all of it); for the other 10 µs, nothing
:::step Mean square of a ramp from −5 to +5
$\dfrac{5^2}{3} = \dfrac{25}{3}$ A², over its 10 µs
:::step Over the whole 20 µs
$\dfrac{25}{3} \times \dfrac{10}{20} = \dfrac{25}{6}$
:::answer
$\sqrt{25/6} = $ **2.04 A**.
:::more **Half the day on duty, with a load that goes from minus to plus.**

**Wrong turns**
- 5/√3 = 2.89: whole time.
- 5/√2 = 3.5: sine rule.
- Only the positive part counted: 5/√12 = 1.44: this is right for an IGBT with a separate diode ✓: read the device!

**Two answers for two devices:** MOSFET channel 2.04; IGBT 1.44 and its diode 1.44: 1.44² + 1.44² = 2.04² ✓.

**Why does the MOSFET conduct backward?** The channel is only a resistor; with 20 mΩ it drops 0.1 V: the body diode (0.8 V) does not even open: "synchronous rectification" ✓.

**Loss:** 4.17 · 20 mΩ = 83 mW.

**Ramp rule:** mean square = (a² + ab + b²)/3: (25 − 25 + 25)/3 = 25/3 ✓ general formula for any ramp: learn it.

**Mean of S1:** zero.
:::remember **I_p/√6.**
```

## A square wave across an R-L load

With a resistor in series, the current no longer rises in a straight line. In each half cycle it rises towards $V_{dc}/R$ along an **exponential** with time constant $\tau = L/R$, but is reversed before it gets there.

**The peak current (time method).** Let the current start each positive half cycle at $-I_{max}$. During that half cycle
$$i(t) = \frac{V_{dc}}{R} - \left(\frac{V_{dc}}{R} + I_{max}\right)e^{-t/\tau}$$
At the end of the half cycle ($t = T/2$) it must reach $+I_{max}$ (steady state, by symmetry). Put $x = e^{-T/2\tau}$:
$$I_{max} = \frac{V_{dc}}{R} - \left(\frac{V_{dc}}{R} + I_{max}\right)x \;\Rightarrow\; I_{max}(1 + x) = \frac{V_{dc}}{R}(1 - x) \;\Rightarrow\; I_{max} = \frac{V_{dc}}{R}\cdot\frac{1 - e^{-T/2\tau}}{1 + e^{-T/2\tau}}$$
- Big $\tau$ (mostly inductive): $x$ is close to 1 and the current is nearly a triangle.
- Small $\tau$ (mostly resistive): $x$ is close to 0 and the current is nearly a square wave of height $V_{dc}/R$.

**The harmonic method** is often quicker. Each voltage harmonic drives its own sine current through the impedance at its own frequency: $I_n = \dfrac{V_n}{|R + jn\omega L|}$. Because $|Z_n|$ grows with $n$, the inductance **filters** the harmonics: the 3rd harmonic voltage is $\frac13$ of the fundamental, but its current is close to $\frac13 \times \frac13 = \frac19$ of the fundamental current when the load is mostly inductive. That is why the current looks much more like a sine than the voltage does.

```example Worked example 11: fundamental current in an R-L load
:::given
A full-bridge square-wave VSI from 100 V dc at 50 Hz feeds $R = 3\ \Omega$ in series with $L = 9.55$ mH.
:::find
The rms value of the fundamental load current.
:::idea Take only the fundamental and solve like a normal AC circuit.
:::step Reactance at 50 Hz
$X = 2\pi \times 50 \times 9.55\times10^{-3} = 3.0\ \Omega$
:::step Impedance
$|Z_1| = \sqrt{3^2 + 3^2} = 4.24\ \Omega$, lagging by 45°
:::step Voltage
$V_1 = 0.9 \times 100 = 90$ V
:::answer
$I_1 = 90/4.24 = $ **21.2 A**, lagging the fundamental voltage by 45°. (The 3rd harmonic current is only $30/|3 + j9| = 30/9.49 = 3.2$ A.)
:::more **Out of the noisy choir only the leading voice is listened to.**

**Wrong turns**
- 100/4.24 = 23.6.
- 90/6 = 15: R + X.
- 30 A peak given as rms.

**Whole current:** √(21.2² + 3.16² + 1.2²) = 21.5 A: only 1% more ✓: in R-L loads the fundamental is enough.

**Power:** 21.2² · 3 = 1350 W; harmonics add about 34 W: 2.5%.

**dc side:** 1384/100 = 13.8 A mean ✓.

**Current THD:** 16%: against 48% of the voltage.

**The 3rd in detail:** Z = 3 + j9: 9.49 Ω; V₃ = 30 ✓.

**9.55 mH = 3/(100π)** ✓: number made to give 3 Ω: recognise: 31.8 mH = 10 Ω, 15.9 mH = 5 Ω, 9.55 mH = 3 Ω at 50 Hz.

**At 25 Hz:** X = 1.5: 26.8 A: current grows: V/f control needed ✓.
:::remember **I₁ = 0.9V/√(R² + X²).** Harmonics meet n·X.
```

## Power delivered by an inverter

Power is voltage times current, averaged. A useful fact from Fourier series: **a voltage harmonic and a current harmonic of different frequencies give zero average power.** So if the load current is a pure sine at the fundamental frequency, only the **fundamental** of the voltage delivers power, however many harmonics the voltage has:
$$P = V_{1,rms}I_{1,rms}\cos\phi_1 = \frac12V_{1,peak}I_{1,peak}\cos\phi_1$$
where $\phi_1$ is the angle between the fundamental voltage and the current.

<!-- paper: 2022 -->
```example Worked example 12: active power with a sinusoidal current
:::given
An ideal full-bridge inverter on a 1000 V dc bus makes a square wave ($+1000$ V for the first half period, $-1000$ V for the second) by switching diagonal pairs with 50 % duty. The load current is $i(t) = 10\sin(\omega t - \pi/3)$ A.
:::find
The active power delivered to the load.
:::idea The current is a clean sine, so only the fundamental of the voltage works with it.
:::step Fundamental of the voltage
peak $\dfrac{4 \times 1000}{\pi} = 1273.2$ V, in phase with $\sin\omega t$
:::step Only the fundamental counts
the current is a pure sine, so the harmonics give no average power
:::step Power
$P = \dfrac12 \times 1273.2 \times 10 \times \cos60^\circ = \dfrac12 \times 1273.2 \times 10 \times 0.5$
:::answer
**3183 W.** (Quick check: $\dfrac{4000}{\pi} \times 2.5 = \dfrac{10000}{\pi}$.)
:::more **A dancer who only hears one beat:** the other tones pass by.

**Wrong turns**
- 1000 · 7.07 · 0.5 = 3535: rms of the whole square.
- 6366: ½ forgotten.
- cos 60° left out.

**Second way, directly by the integral:** mean of 1000 · 10 sin(θ − 60°) over 0 to π: (10,000/π)[cos 60° + cos 60°] = (10,000/π) · 1 = 3183 ✓ no Fourier needed.

**dc current:** 3183/1000 = 3.18 A ✓.

**Reactive power of the fundamental:** 5513 VAr.

**Power factor:** 3183/(1000 · 7.07) = 0.45 = 0.9 · 0.5 ✓ distortion × displacement: compare the rectifier chapter: the roles of v and i are exchanged.

**When does the shift make zero power?** 90°.

**General rule:** different frequencies never make a mean product: orthogonality ✓ the most useful sentence of Fourier theory.
:::remember **P = V₁I₁cos φ, both rms.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the two numbers of the square wave and the meaning of the parts:
- fundamental rms of a full bridge $= 0.9V_{dc}$ (APDCL 2023: 207 V from 230 V);
- what a VSI is fed from, and why it needs feedback diodes;
- full bridge versus half bridge (twice the voltage).

```remember
- Full bridge square wave: $V_1 = 0.9V_{dc}$ rms, $4V_{dc}/\pi$ peak. Half bridge: $0.45V_{dc}$ rms.
- Only odd harmonics; the $n$th is $\frac1n$ of the fundamental (5th = 20 %).
- The rms of the whole square wave is $V_{dc}$ (not $0.9V_{dc}$).
```

### What GATE asks
<!-- exam: gate -->

GATE asks what happens with an inductive load:
- which devices conduct in a given interval (opposite signs of $v$ and $i$: the diodes);
- ZVS turn-on of the switches with a lagging load;
- the triangular current through a pure inductor: peak $V_{dc}T/4L$, diodes for a quarter period;
- the rms current of a switch from the triangular current;
- power from the fundamental only, $\frac12V_{1m}I_m\cos\phi$.

```remember
- Pure L: $\Delta i_{pp} = V_{dc}(T/2)/L$; no dc means $\pm\Delta i/2$.
- R-L: $I_{max} = \dfrac{V_{dc}}{R}\cdot\dfrac{1 - e^{-T/2\tau}}{1 + e^{-T/2\tau}}$; or use $I_n = V_n/|Z_n|$.
```

```watchout
- 0.9 is for the full bridge. The half bridge gives 0.45.
- The frequency does not change the fundamental's size; it changes the current through an inductor.
```
