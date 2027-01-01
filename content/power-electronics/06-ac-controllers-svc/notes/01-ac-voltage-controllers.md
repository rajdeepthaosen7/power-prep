Turn the knob of a fan regulator and the fan slows down. Turn a light dimmer and the bulb glows less. Inside both is the same small circuit: an **ac voltage controller**. It does not change the frequency and it does not make dc. It simply waits a little after each zero crossing of the supply before letting the sine wave through to the load. The longer it waits, the less of each half cycle reaches the load, and the lower the rms voltage. This note builds that circuit from its two switches, follows it through one cycle with a resistor and then with an inductive load, and derives every result from what happens in each interval.

## What an ac voltage controller does
<!-- exam: apsc -->

Think of a garden tap that you open only for the last part of each second. Water still comes out every second (the "frequency" is the same), but less of it. An ac voltage controller does the same with each half cycle of the ac supply.

```definition
An **ac voltage controller** (also called an **ac regulator**) is a converter that takes ac of a fixed rms voltage and gives ac of a **variable rms voltage** at the **same frequency**.
- It is an ac-to-ac converter with no dc stage in between.
- Its switches are turned off by the supply itself: each one stops conducting when its current falls to zero (natural or line commutation, as in a controlled rectifier).
- Uses: fan regulators, light dimmers, heater (oven, furnace) control, soft starters for induction motors, and the thyristor-controlled reactor of a static VAR compensator.
```

Why not just use a resistor in series, or an autotransformer? A series resistor wastes power as heat. An autotransformer is heavy, has a moving brush and cannot be changed many times a second. A pair of thyristors is small, has no moving parts, wastes almost nothing (only a volt or so across the conducting device) and can be adjusted every half cycle.

There are two ways to control the switches:
- **Phase control:** in every half cycle the switch is turned on at an angle $\alpha$ after the zero crossing. This note is about phase control.
- **Integral cycle (on-off) control:** the switch passes a few whole cycles, then blocks a few whole cycles. The next note covers it.

## The switch: two SCRs in anti-parallel, or one TRIAC

**The problem.** A thyristor (SCR) conducts in only one direction, from anode to cathode. But an ac load needs current in both directions: positive in one half cycle, negative in the next.

**The answer.** Use **two** thyristors connected **in anti-parallel** (also called inverse-parallel or back-to-back): T1 points from the supply to the load, T2 points from the load back to the supply. Put this pair in series with the load across the supply.
- In the **positive** half cycle the supply's top terminal is positive. T1 is forward biased; T2 is reverse biased. When T1 gets its gate pulse at $\omega t = \alpha$, it turns on and the load gets the supply voltage.
- In the **negative** half cycle the supply's top terminal is negative. Now T2 is forward biased. It is fired at $\omega t = \pi + \alpha$, half a cycle after T1.
- Each thyristor turns off by itself when its current comes back to zero (natural commutation). No extra turn-off circuit is needed, because the ac supply reverses on its own.

![Single-phase ac voltage controller: the supply vs, then T1 and T2 in anti-parallel (or one TRIAC), then the load; T1 carries the positive half cycle and T2 the negative one](fig:pe6-ckt)

**The TRIAC.** A TRIAC is built as two thyristors in anti-parallel on one piece of silicon, with **one** gate (Chapter 1, *The thyristor family*). It conducts in both directions and can be triggered in either half cycle by a gate pulse of either polarity. So a single TRIAC can replace the T1-T2 pair. That is why the cheap fan regulator and the light dimmer use one TRIAC (usually fired through a DIAC).

But the TRIAC has limits, and they decide where it can be used:
- It turns off only when its current falls to zero, like a thyristor. So it needs an **ac supply** to turn it off. Circuits fed from dc (choppers, inverters) need forced turn-off, which a TRIAC cannot give.
- It is slow to recover and has a low $dv/dt$ rating. Right after it stops conducting in one direction, the voltage immediately appears in the other direction; if this voltage rises too fast, the TRIAC turns on again by itself. So it works only at low frequency (50 or 60 Hz) and with modest loads.
- A rectifier needs current in **one** direction only; a TRIAC conducts both ways, so it cannot rectify.

So a TRIAC is used only in ac-to-ac converters at mains frequency: ac voltage controllers and cycloconverters.

| Switch arrangement | What it is | Turned off by | Why it is used, or not |
|---|---|---|---|
| Two SCRs in anti-parallel | two separate devices, two gates | the supply (current zero) | high power: each SCR is rated for large currents and voltages and can be cooled separately |
| One TRIAC | the two SCRs in one device, one gate | the supply (current zero) | low power (fans, lamps): one device, one gate circuit, cheapest |
| One SCR with one diode in anti-parallel | only the positive half cycle is controlled | the supply | gives unequal half cycles, so the output has a **dc component**; not used for motors or transformers |

```example Worked example 1: which device behaves like two SCRs
:::given
Four devices: TRIAC, MOSFET, JFET, UJT.
:::find
The device that behaves like two SCRs.
:::idea Two SCRs back to back with one gate.
:::step Think of the structure
a TRIAC is two thyristors in anti-parallel on one chip with one gate
:::step The others
a MOSFET and a JFET are field-effect transistors (no latching); a UJT is a trigger device that makes firing pulses
:::answer
**TRIAC.** (It conducts in both directions, so it is the switch of the fan regulator and the dimmer.)
:::more **A swing door that opens both ways, with one handle:** two SCRs are two one-way doors side by side.

**Wrong turns**
- MOSFET: conducts backward through its body diode, but has no latch ✓.
- UJT: only gives the trigger pulse.

**Four ways to trigger:** MT2 and gate, each + or −; most willing: both + or both − ✓ (quadrants 1 and 3 with matching gate); worst: MT2 negative with a positive gate.

**Why not always a TRIAC?** Weak against fast rising voltage (dv/dt) after turn-off with motors: both halves share one crystal; and only up to some kW ✓: for large power two real SCRs.

**DIAC** in the gate wire: fires at 32 V both ways: the dimmer's friend ✓.

**Similar questions:** "device like two diodes back to back": DIAC-like; "SCR + diode": reverse conducting thyristor ✓.

**Symbols:** learn to draw them: asked in one-mark matching.
:::remember **TRIAC: both directions.**
```

```example Worked example 2: where a TRIAC can be used
:::given
The circuits: inverter, rectifier, multiquadrant chopper, cycloconverter.
:::find
The only one of them in which a TRIAC can be used.
:::idea It only goes off when the current becomes zero by itself. So the supply must be AC.
:::step How a TRIAC turns off
only when its current falls to zero; it needs an ac supply to bring the current to zero
:::step Rule out the dc-fed circuits
an inverter and a chopper are fed from dc: their switches must be turned off by force, so a TRIAC cannot be used
:::step Rule out the rectifier
a rectifier must conduct in one direction only; a TRIAC conducts in both
:::answer
**The cycloconverter** (an ac-to-ac converter, line commutated). The ac voltage controller is the other such circuit.
:::more **A door that only closes when the wind stops:** AC has a calm 100 times a second, DC never.

**Wrong turns**
- Rectifier: a TRIAC would let both halves through: no rectifying ✓.
- Inverter "because bidirectional".

**In the cycloconverter:** positive and negative group made of the same TRIACs: saves half ✓: only for low power.

**The word multiquadrant** tempts: but fed by DC.

**What would be needed in the inverter?** Forced turn-off: GTO, IGBT.

**The general key:** sort circuits by their source: AC source → natural commutation → thyristor family; DC source → forced → transistor family ✓: answers five different MCQs.

**Home use:** fan regulator, drill, washing machine heater, flash dimmer.

**At 400 Hz** TRIACs fail: too little time to recover.
:::remember **TRIAC only on AC.**
```

## Phase control with a resistive load

Let the supply be $v_s = V_m\sin\omega t$, with rms value $V_s = V_m/\sqrt2$, and let the load be a resistor $R$. Follow one cycle, interval by interval.

| Interval | T1 | T2 | Load voltage $v_o$ | Voltage across the pair |
|---|---|---|---|---|
| $0$ to $\alpha$ | off (forward biased, but no gate pulse yet) | off (reverse biased) | 0 | the whole $v_s$ |
| $\alpha$ to $\pi$ | **on** (fired at $\alpha$) | off | $v_s$ | 0 |
| at $\pi$ | current $v_s/R$ falls to zero, so T1 turns off | | | |
| $\pi$ to $\pi + \alpha$ | off | off (forward biased, waiting for its pulse) | 0 | the whole $v_s$ |
| $\pi + \alpha$ to $2\pi$ | off | **on** | $v_s$ | 0 |

Why does T1 turn off exactly at $\pi$ with a resistor? Because the current through a resistor is $v_s/R$: it falls to zero at the same instant as the voltage. Nothing stores energy to keep it going.

![Resistive load: the supply (dashed) and the load voltage (blue): each half cycle is cut off for the first α; the current has the same shape, divided by R](fig:pe6-r)

So the load voltage is the supply sine with the first $\alpha$ of each half cycle "chopped" away. The two halves are equal and opposite, so:
- the output has **no dc part** (its average over a cycle is zero);
- the output frequency is the supply frequency;
- at $\alpha = 0$ the load gets the full sine; at $\alpha = \pi$ it gets nothing. So with a resistive load the **control range is $0 \le \alpha \le \pi$**.

### The rms output voltage

The rms value is the square root of the mean of $v_o^2$. Both half cycles give the same area, so one half cycle is enough:
$$V_o^2 = \frac{1}{\pi}\int_\alpha^\pi V_m^2\sin^2\omega t\; d(\omega t)$$
Use $\sin^2\theta = \dfrac{1 - \cos2\theta}{2}$:
$$V_o^2 = \frac{V_m^2}{2\pi}\int_\alpha^\pi (1 - \cos2\theta)\,d\theta = \frac{V_m^2}{2\pi}\Big[\theta - \frac{\sin2\theta}{2}\Big]_\alpha^\pi = \frac{V_m^2}{2\pi}\Big[(\pi - \alpha) + \frac{\sin2\alpha}{2}\Big]$$
(At $\theta = \pi$, $\sin2\pi = 0$; at $\theta = \alpha$ we subtract $\alpha - \frac{\sin2\alpha}{2}$.) Since $\dfrac{V_m^2}{2} = V_s^2$:

```formula
Resistive load, phase control:
$$V_o = V_s\sqrt{\frac{1}{\pi}\Big[(\pi - \alpha) + \frac{\sin2\alpha}{2}\Big]}$$
Check: $\alpha = 0$ gives $V_o = V_s$ (full sine); $\alpha = \pi$ gives $V_o = 0$; $\alpha = \pi/2$ gives $V_o = V_s/\sqrt2$ (half the area of $v^2$ is left).
```

```example Worked example 3: firing at 90 degrees
:::given
A single-phase ac voltage controller on 230 V, 50 Hz feeds a 10 Ω resistor. Both thyristors are fired at $\alpha = 90°$.
:::find
The rms load voltage and the load power.
:::idea Half of each hump is cut off, and just at the middle. So half the power.
:::step Inside the bracket
$(\pi - \pi/2) + \dfrac{\sin180°}{2} = \dfrac{\pi}{2} + 0$
:::step Divide by π
$\dfrac{1}{\pi}\cdot\dfrac{\pi}{2} = \dfrac12$
:::step rms voltage
$V_o = 230\sqrt{0.5} = 230 \times 0.707 = 162.6$ V
:::step Power
$P = \dfrac{V_o^2}{R} = \dfrac{162.6^2}{10} = \dfrac{26450}{10} = 2645$ W
:::answer
**162.6 V and 2645 W.** Full power ($\alpha = 0$) would be $230^2/10 = 5290$ W: firing at 90° gives exactly half, because each half cycle keeps exactly half of its $v^2$ area.
:::more **Every wave cut exactly at its top:** half of the cake is left.

**Wrong turns**
- 115 V: half the voltage: half the power is 70.7% of the voltage ✓.
- 230 cos 90 = 0: formula of rectifiers.
- 2300.

**Finish:** 162.6²/10 = 2645 W ✓ = half of 5290: in one look.

**pf** = 0.707 lagging, although the load is a pure R ✓: the cut itself makes the current late: MCQ.

**Fundamental of the current:** 0.593 of full, lagging 32.5° ✓; the rest: 3rd harmonic 32%.

**Table**

| α | V/V_s | power |
|---|---|---|
| 30° | 0.985 | 97% |
| 60° | 0.897 | 80% |
| 90° | 0.707 | 50% |
| 120° | 0.442 | 20% |
| 150° | 0.170 | 3% |

✓: worth a card: middle steep, ends flat.

**For lamps** resistance changes with heat: not exact.
:::remember **V_o = V√[(π − α + ½ sin 2α)/π].**
```

```example Worked example 4: firing at 60 degrees
:::given
230 V supply, resistive load, $\alpha = 60° = \pi/3$.
:::find
The rms output voltage.
:::idea The first 60° are low, so little is lost.
:::step The angle part
$\pi - \pi/3 = 2\pi/3 = 2.094$
:::step The sine part
$\dfrac{\sin120°}{2} = \dfrac{0.866}{2} = 0.433$
:::step Divide by π
$\dfrac{2.094 + 0.433}{3.1416} = \dfrac{2.527}{3.1416} = 0.804$
:::step Square root
$\sqrt{0.804} = 0.897$
:::answer
$V_o = 0.897 \times 230 = $ **206.3 V**. (Sense check: firing at 60° removes only a small, low part of each half cycle, so the rms falls only about 10 %.)
:::more **A third of the time is gone, but only a fifth of the power.**

**Wrong turns**
- 230 · ⅔ = 153.
- 60 in degrees inside the bracket: π − 60 ✓ alarm.
- sin 60 in place of sin 120.

**Power:** 80.4%: 4254 W on 10 Ω.

**Why so little?** The power goes with sin²: at 60° it has just reached ¾; before that small ✓.

**Formula shape:** the bracket is π − α + ½ sin 2α: for α > 90° the sine is negative: takes away ✓: 120°: 1.047 − 0.433 = 0.614: ÷ π = 0.195.

**Symmetry:** share(α) + share(180° − α) = 1 ✓: 0.804 + 0.196: from one value the other: neat and quick.

**Half-wave relative (one SCR):** divide by 2π.

**In a real dimmer** 60° looks almost full: therefore the first quarter of the knob does nothing.
:::remember **α in radians!**
```

### Power, power factor and the ratings of each thyristor

**Power.** All the power goes into the resistor: $P = V_o^2/R$.

**Input power factor.** The supply current is the load current, so its rms value is $I_o = V_o/R$. The supply gives volt-amperes $V_sI_o$. So
$$\text{pf} = \frac{P}{V_sI_o} = \frac{V_o^2/R}{V_s\,V_o/R} = \frac{V_o}{V_s} = \sqrt{\frac{1}{\pi}\Big[(\pi - \alpha) + \frac{\sin2\alpha}{2}\Big]}$$
Even though the load is a pure resistor, the power factor is **less than 1** once $\alpha > 0$. Why? The chopped current is not a sine. Its fundamental is shifted later than the voltage (the current starts late in each half cycle), and it also carries harmonics. Both lower the power factor. At $\alpha = 90°$ the pf is $0.707$.

![For a resistive load: the rms output Vo/Vs and the input power factor (the same curve) fall from 1 at α = 0 to 0 at α = 180°; the power P/P_full falls as the square](fig:pe6-power)

**Peak values.** For $\alpha < 90°$ the thyristor is already on when the supply reaches its peak at $\omega t = 90°$. So the load sees the full peak $V_m$, and the peak power is $V_m^2/R$, whatever $\alpha$ is (as long as $\alpha \le 90°$). For $\alpha > 90°$ the peak of the output is $V_m\sin\alpha$.

**Each thyristor's current.** Each thyristor carries one half cycle only.
- Average: $I_{T,avg} = \dfrac{1}{2\pi}\displaystyle\int_\alpha^\pi \frac{V_m}{R}\sin\theta\,d\theta = \frac{V_m}{2\pi R}(1 + \cos\alpha)$.
- rms: the load current's square is shared equally by the two thyristors, so $I_{T,rms}^2 = \dfrac{I_o^2}{2}$, that is $I_{T,rms} = \dfrac{I_o}{\sqrt2}$.
- Each thyristor must block the peak supply voltage $V_m$ in both directions (forward while waiting for its pulse, reverse while its partner conducts).

```example Worked example 5: peak power with a TRIAC
:::given
A TRIAC controls the power to a resistive load $R = 10$ Ω from a supply $230\sqrt2\sin\omega t$, with firing angle $\alpha = \pi/4$ in each half cycle.
:::find
The peak power dissipation in the load.
:::idea If it fires before 90°, the top of the wave still comes through.
:::step Is the peak reached?
the TRIAC turns on at 45°, before the supply peak at 90°, so the load sees the full peak
:::step Peak voltage
$V_m = 230\sqrt2 = 325.3$ V
:::step Peak power
$\dfrac{V_m^2}{R} = \dfrac{(230\sqrt2)^2}{10} = \dfrac{2 \times 52900}{10} = 10580$ W
:::answer
**10580 W.** (Do not mix it up with the average power at full conduction, $230^2/10 = 5290$ W, or the average power at 45°, about 4.8 kW.)
:::more **Is the mountain top still inside the cut piece?**

**Wrong turns**
- V_m sin 45°: 5290 W: thinking the firing moment is the highest ✓: that is true only for α > 90°.
- 5290: average at full.
- rms value for 45°.

**Finish:** (325.3)²/10 = 10,580 W ✓ = twice 230²/10.

**For α = 120°:** peak at the firing moment: (325.3 · 0.866)²/10 = 7935 W ✓.

**Average power at 45°:** 91%: 4810 W.

**Two words to separate:** peak power (one instant) and maximum average power (α = 0) ✓: read the question twice.

**Peak current** 32.5 A: for the choice of the TRIAC and its fuse.

**The first moment of a cold lamp:** ten times more: TRIACs die with bulbs.

**di/dt** at 90° firing is worst: highest voltage at the jump ✓.
:::remember **Peak power V_m²/R = twice the average.**
```

```example Worked example 6: thyristor ratings at 60 degrees
:::given
230 V, 50 Hz supply, $R = 10$ Ω, $\alpha = 60°$.
:::find
The average and rms current of each thyristor, and the input power factor.
:::idea Each SCR takes one half cycle.
:::step Peak current
$\dfrac{V_m}{R} = \dfrac{325.3}{10} = 32.53$ A
:::step Average per thyristor
$\dfrac{32.53}{2\pi}(1 + \cos60°) = 5.177 \times 1.5 = 7.77$ A
:::step rms load current
$I_o = \dfrac{V_o}{R} = \dfrac{206.3}{10} = 20.63$ A (from Worked example 4)
:::step rms per thyristor
$\dfrac{20.63}{\sqrt2} = 14.59$ A
:::answer
**7.77 A average and 14.59 A rms per thyristor; power factor $206.3/230 = 0.897$ lagging.**
:::more **Two workers in day and night shift.**

**Wrong turns**
- 20.63/2 = 10.3 as rms: heat halves, not current ✓.
- Average from the rms.
- pf = cos 60.

**pf** = 206.3/230 = 0.897 ✓ = V_o/V_s: always for R loads.

**Form factor of one SCR:** 14.59/7.77 = 1.88: the later the firing the larger ✓: heat with the same average grows: data sheets give curves for each conduction angle.

**PIV:** 325 V: choose 800 V ✓.

**At α = 0:** 10.36 and 16.26: worst case for the choice.

**Loss:** 1.0 V · 7.77 + 10 mΩ · 14.59² = 7.8 + 2.1 = 10 W each ✓: heat sink.

**TRIAC instead:** rms 20.6 A: whole current: "25 A type".

**Average of the load current:** zero ✓: no dc: a quick MCQ. If one SCR fails: dc: transformer hums.
:::remember **I_T = I/√2; pf = V_o/V.**
```

### What the chopped wave contains
<!-- exam: gate -->

The output is not a sine, so it carries harmonics. Its two half cycles are mirror images ($v_o(\omega t + \pi) = -v_o(\omega t)$), so it has **only odd harmonics** (3rd, 5th, 7th ...), and no dc. The supply current has the same shape, so these harmonics are drawn from the supply too. The 3rd harmonic is the largest; it is largest around $\alpha = 90°$.

This is the price of phase control: a lagging power factor and harmonic currents, even with a resistive load. For a heater the harmonics do no harm to the heater itself, but they flow in the supply.

## Phase control with an R-L load

Most loads that need ac control (fans, motors, transformers) are inductive. An inductor changes one thing: **the current in an inductor cannot change suddenly**, so it does not stop when the voltage reaches zero.

Let the load be $R$ in series with $L$. Call its impedance $Z = \sqrt{R^2 + (\omega L)^2}$ and its **load angle** $\phi = \tan^{-1}\dfrac{\omega L}{R}$. If the load were connected straight to the supply, its current would be a sine lagging the voltage by $\phi$:
$$i_{ss} = \frac{V_m}{Z}\sin(\omega t - \phi)$$

**What happens when T1 is fired at $\alpha$.** Before $\alpha$ the current is zero. When T1 turns on, the load is suddenly connected to the supply. The current must start from zero (an inductor will not jump), so it is the steady sine plus a dying exponential that makes it start at zero:
$$i(\omega t) = \frac{V_m}{Z}\Big[\sin(\omega t - \phi) - \sin(\alpha - \phi)\,e^{-(\omega t - \alpha)/\tan\phi}\Big], \qquad \alpha \le \omega t \le \beta$$
(Check: at $\omega t = \alpha$ the bracket is $\sin(\alpha - \phi) - \sin(\alpha - \phi) = 0$. The time constant of the exponential is $L/R$; in angle it is $\omega L/R = \tan\phi$.)

**Why the current goes past $\pi$.** At $\omega t = \pi$ the supply voltage is zero, but the inductor still holds energy and keeps pushing current through T1. The current flows on, against a now-negative supply voltage, until the stored energy is used up and the current reaches zero. That angle is the **extinction angle** $\beta$, and $\beta > \pi$. T1 conducts for the **conduction angle** $\gamma = \beta - \alpha$.

During $\pi$ to $\beta$ the load voltage equals the supply voltage, which is now negative. So the output now contains a **negative strip** after each positive half cycle.

![R-L load with α greater than φ: the current starts at zero at α, rises, and goes on past π until β; the load voltage follows the supply from α to β, including a negative strip after π; then zero until T2 fires at π + α](fig:pe6-rl)

```remember
With an R-L load each thyristor conducts from $\alpha$ until its current falls to zero at the extinction angle $\beta$, where $\pi < \beta$. While it conducts, $v_o = v_s$, even when $v_s$ has gone negative. This is the same "inductor keeps the current going" story as the half-wave converter of Chapter 3.
```

### Why control is lost when the firing angle is less than the load angle

**Case 1: fire exactly at $\alpha = \phi$.** Now $\sin(\alpha - \phi) = 0$, so the exponential term vanishes. The current is just the steady sine $\dfrac{V_m}{Z}\sin(\omega t - \phi)$. It reaches zero at $\omega t = \pi + \phi$, so $\beta = \pi + \phi$ and T1 conducts for exactly $180°$. At that very instant, $\pi + \phi = \pi + \alpha$, T2 is fired and takes over. The load current is a **full, continuous sine**, and the load voltage is the **full supply voltage**. The controller has disappeared: it is as if the load were connected straight to the supply.

**Case 2: fire later, $\alpha > \phi$.** Now the current dies out before T2 is fired ($\beta < \pi + \alpha$). There is a gap with zero current and zero load voltage. The later the firing, the bigger the gap and the lower the rms voltage. **This is the useful control range.**

**Case 3: fire earlier, $\alpha < \phi$.** T1 is fired before the steady current would have started. Its current now has the exponential term with the opposite sign, and T1 conducts for **more** than 180°: $\beta > \pi + \alpha$. So when T2's gate pulse arrives at $\pi + \alpha$, T1 is still conducting. T1's small on-state drop is across T2, in T2's **reverse** direction, so T2 cannot turn on.
- **With a short gate pulse**, the pulse is over before T1 stops. T2 never fires. Only T1 conducts, once every cycle: the load current flows in one direction only and has a large **dc component**. For a motor or a transformer this is harmful (the dc saturates the iron).
- **With a long pulse or a pulse train** (a gate signal lasting until $\pi$), T2 turns on the moment T1's current falls to zero. The current becomes the full continuous sine again, exactly as in Case 1. The output is the full supply voltage, **whatever $\alpha$ is below $\phi$.**

![α smaller than φ: with a short pulse T2 misses its turn and only T1 conducts (a one-way current with a dc part); with a pulse train T2 starts the moment T1 stops and the load gets the full sine](fig:pe6-lost)

So for any $\alpha \le \phi$ the output either stays the full sine (no control) or goes wrong (dc). Changing $\alpha$ between $0$ and $\phi$ changes nothing useful.

```remember
- R-L load: the output voltage can be controlled only for $\phi \le \alpha \le \pi$. The **minimum** firing angle is the **load angle** $\phi = \tan^{-1}(\omega L/R)$.
- For $0 \le \alpha \le \phi$ the output voltage is **not controllable**: the load gets the full sine (with a pulse train) or a harmful one-way current (with short pulses).
- So the gates of an ac controller with an inductive load are fed a **pulse train** or a wide pulse, not a single short pulse.
- Pure resistor: $\phi = 0$, range $0$ to $\pi$. Pure inductor: $\phi = 90°$, range $90°$ to $180°$.
```

<!-- paper: 2024 -->
```example Worked example 7: the minimum firing angle
:::given
A single-phase TRIAC-based ac voltage controller feeds a series R-L load from 230 V, 50 Hz. $R = 10$ Ω and $L = 18.37$ mH.
:::find
The minimum triggering angle that gives a controllable output voltage.
:::idea The current lags by φ. Before this angle the other SCR still conducts, so firing has no effect.
:::step Reactance
$X_L = 2\pi \times 50 \times 0.01837 = 314.16 \times 0.01837 = 5.77$ Ω
:::step Load angle
$\tan\phi = \dfrac{5.77}{10} = 0.577$
:::step Which angle has tan 0.577?
$\tan30° = \dfrac{1}{\sqrt3} = 0.577$, so $\phi = 30°$
:::answer
**30°.** Below 30° the output stays the full sine; control starts at $\alpha = \phi$. (The 230 V does not matter here.)
:::more **You cannot open a door that is still open:** the current of the last half wave must end first.

**Wrong turns**
- 0°.
- 57.7°: tan and angle mixed.
- 60°: X and R exchanged ✓.

**Finish:** φ = 30° ✓.

**What happens below 30°?** Output stays at 230 V full; if the gate pulse is short, the second SCR misses its chance and only one conducts: half-wave: dangerous dc ✓: therefore long pulses or pulse trains: MCQ.

**At α = φ exactly:** pure sine, no transient ✓: like switching a coil at the right moment (short-circuit chapter).

**Range:** 30° to 180°.

**Full current:** 230/11.55 = 19.9 A.

**18.37 mH = 5.77 Ω:** chosen for tan 30°: other friends: 31.8 mH ↔ 10 Ω: 45° ✓.

**Motors:** φ changes with the load: controllers measure the current zero.
:::remember **α_min = φ = tan⁻¹(X/R).**
```

```example Worked example 8: the range where control is lost
:::given
A single-phase ac voltage controller (two anti-parallel thyristors) feeds a load of $50 + j50$ Ω.
:::find
The range of triggering angle $\alpha$ for which the output voltage is not controllable.
:::idea R and X equal means 45°.
:::step Load angle
$\phi = \tan^{-1}\dfrac{50}{50} = \tan^{-1}1 = 45°$
:::step Apply the rule
for $\alpha < \phi$ the output stays the full sine
:::answer
**$0° < \alpha < 45°$.** Control works from 45° to 180°.
:::more **A dead zone at the beginning of the knob.**

**Wrong turns**
- 45° to 180°: this is where one **can** control: read "not" ✓.
- 0 to 90.
- cos φ = 0.707 as angle.

**Current in the dead zone:** 230/70.7 = 3.25 A, 45° late ✓.

**Extremes**

| load | dead zone |
|---|---|
| R | none |
| R = X | 0 to 45° |
| L | 0 to 90° |

✓.

**Meaning of j50 at other frequency:** at 25 Hz: 26.6°.

**With R = 86.6, X = 50:** 30° ✓.

**The same thought in rectifiers:** at α ≤ φ the current becomes continuous ✓ (single-phase bridge).

**Conduction angle there:** 180° each.

**Exam speed:** two lines: tan φ, sentence. 20 seconds.
:::remember **Not controllable: 0 < α < φ.**
```

```example Worked example 9: the thyristor current at the edge of control
:::given
A single-phase SCR-based ac regulator feeds a load of 5 Ω in series with 16 mH from 230 V, 50 Hz.
:::find
The largest firing angle at which the voltage across the thyristors stays zero all the time, and the rms current of each SCR at that angle.
:::idea At α = φ the pair is like a plain wire.
:::step When is the voltage across the pair always zero?
when one of the two SCRs is always conducting: the continuous-sine case, which needs $\alpha \le \phi$; the largest such angle is $\alpha = \phi$
:::step Reactance
$X_L = 314.16 \times 0.016 = 5.03$ Ω
:::step Load angle
$\tan\phi = 5.03/5 = 1.005$, so $\phi \approx 45°$
:::step Load current (the full sine)
$|Z| = \sqrt{5^2 + 5.03^2} = \sqrt{50.3} = 7.09$ Ω; $I = 230/7.09 = 32.4$ A rms
:::step Each SCR carries one half cycle
$I_{T,rms} = \dfrac{I}{\sqrt2} = \dfrac{32.4}{1.414} = 22.9$ A
:::answer
**45° and about 23 A.** (Trap: 32 A is the load current; each SCR carries only half of the cycle, so divide by $\sqrt2$, not by 2.)
:::more **An open gate is invisible:** the voltmeter across it shows nothing.

**Wrong turns**
- 32.4: load current.
- 16.2: ÷ 2 ✓: the trap.
- α = 0: also true, but the **largest** is asked.

**Average of each SCR:** √2 · 32.4/π = 14.6 A ✓: may be asked in the twin.

**Loads:** P = 32.4² · 5 = 5.26 kW, pf 0.705.

**Above 45°:** small gaps in the current: during them the voltage across the pair is the supply's ✓: picture question: pulses at each zero.

**Below 45°** the pair is a wire too: so the condition holds for the whole range 0 to 45.

**Snubber:** just for α > φ: when the current stops, voltage jumps: R-C across the pair.

**Rounding:** 5.03 against 5: made for 45°.
:::remember **I/√2 per SCR.**
```

```example Worked example 10: a pure inductor as the load
:::given
An ac voltage controller feeds a pure inductor $L$ (no resistance).
:::find
The range of firing angle over which the inductor current can be controlled, and the conduction angle of each thyristor at $\alpha = 120°$.
:::idea With a pure coil φ is 90°, so control begins there.
:::step Load angle
$\phi = \tan^{-1}(\omega L/0) = 90°$
:::step Control range
$90° \le \alpha \le 180°$
:::step Conduction with a pure inductor
with no resistance there is no loss, so the current rises and falls symmetrically about the voltage zero at $\pi$: it dies at $\beta = 2\pi - \alpha$
:::step Conduction angle at 120°
$\gamma = \beta - \alpha = 2\pi - 2\alpha = 360° - 240° = 120°$
:::answer
**Range 90° to 180°; each thyristor conducts for 120° at α = 120°** (in general $2(\pi - \alpha)$). This circuit is the thyristor-controlled reactor of the last note of this chapter.
:::more **A heavy swing without friction:** goes out as far to the right as it came from the left.

**Wrong turns**
- 0 to 180.
- Conduction 60°: 180 − 120: twice that ✓.
- 240° for smaller α.

**Finish:** conduction 2(180° − α) = 120°: from 120° to 240° ✓.

**Why symmetrical around 180°?** Voltage positive till 180: current rises; then negative: falls the same way ✓: equal areas.

**Average load power:** zero.

**This circuit is the TCR** of the SVC ✓: last lesson of the chapter.

**Below 90°:** if fired with short pulses: one SCR conducts more than 180°, the other never: dc in the coil ✓: danger.

**Current size:** (V_m/ωL)(1 + cos α): at 120° half of the full peak.

**Fundamental at 120°:** 39%.

**Real coil (Q = 50):** φ = 88.9°.
:::remember **Conducts 2(180° − α).**
```

### The rms output voltage with an R-L load
<!-- exam: gate -->

While a thyristor conducts, $v_o = v_s$; so the output is the supply from $\alpha$ to $\beta$ in each half cycle. Repeat the resistive-load integral with the upper limit $\beta$ in place of $\pi$:
$$V_o^2 = \frac{V_m^2}{2\pi}\Big[\theta - \frac{\sin2\theta}{2}\Big]_\alpha^\beta$$

```formula
R-L load ($\phi \le \alpha \le \pi$):
$$V_o = V_s\sqrt{\frac{1}{\pi}\Big[(\beta - \alpha) + \frac{\sin2\alpha - \sin2\beta}{2}\Big]}$$
$\beta$ comes from $\sin(\beta - \phi) = \sin(\alpha - \phi)\,e^{-(\beta - \alpha)/\tan\phi}$ (the current falls to zero). It has no neat formula: it is read from a chart or found by trial. With $\beta = \pi$ the formula becomes the resistive one; with $\beta = \pi + \alpha$ (the edge, $\alpha = \phi$) the bracket becomes $\pi$ and $V_o = V_s$.
```

```example Worked example 11: rms output when β is known
:::given
A 230 V ac controller feeds an R-L load with $\phi = 45°$, fired at $\alpha = 90°$. Solving the current equation gives the extinction angle $\beta = 220.9°$.
:::find
The rms load voltage.
:::idea The coil keeps the current going beyond the zero of the voltage, so a piece of the negative half gets through too.
:::step Conduction angle in radians
$\beta - \alpha = 130.9° = 2.285$ rad
:::step The sine terms
$\sin2\alpha = \sin180° = 0$; $\sin2\beta = \sin441.8° = \sin81.8° = 0.990$
:::step The bracket
$2.285 + \dfrac{0 - 0.990}{2} = 2.285 - 0.495 = 1.790$
:::step Divide by π and take the root
$\sqrt{1.790/3.1416} = \sqrt{0.570} = 0.755$
:::answer
$V_o = 0.755 \times 230 = $ **173.6 V.** (A resistor at the same 90° would get 162.6 V: the inductor keeps the thyristor on past $\pi$, so the load gets a little more.)
:::more **A cart that rolls on after the push has ended,** even a bit uphill.

**Wrong turns**
- 162.6: R formula.
- sin 2β = sin 220.9.
- 130.9 in degrees in the bracket.

**With β = 180°** the formula falls back to the R case ✓: test.

**Where does β come from?** sin(β − φ) = sin(α − φ)e^(−(β − α)/tan φ) ✓: only by trial: therefore given.

**Check:** sin 175.9° = 0.0715; sin 45° · e^(−2.285) = 0.707 · 0.1018 = 0.072 ✓.

**Current zero for** 180 − 130.9 = 49° in each half cycle.

**Is it still less than full?** Yes: 75%.

**As α → 45°:** β → 225°: conduction 180° ✓.

**Power** not from V²/Z: harmonics: I²R with the true current.

**General lesson:** with L, area of the negative piece also counts in V_rms (squares), but gives power back.
:::remember **V_o = V√[(β − α + ½ sin 2α − ½ sin 2β)/π].**
```

### What changes with a capacitive load
<!-- exam: gate -->

With an R-C load the current **leads** the voltage, and a capacitor behaves very differently from an inductor: it **keeps its voltage** when the thyristors are off. So when a thyristor is fired, the voltage across the R-C load jumps from the capacitor's stored voltage to the supply voltage, and the current **jumps** (limited only by $R$). The "$\alpha \ge \phi$" rule of the R-L load does not carry over: the power is no longer the smooth falling curve of the R-L case. Ac voltage controllers are not used with capacitive loads for this reason (and a thyristor fired into a capacitor sees a large current surge). The static VAR compensator therefore **switches** its capacitors only at the right instant, never phase-controls them (last note of this chapter).

```example Worked example 12: an ac controller with a capacitive load
:::given
Thyristor T1 is triggered at $\alpha$ and T2 at $180° + \alpha$ in each cycle of a 200 V, 50 Hz supply. The load is $10\angle{-60°}$ Ω (R and C in series). The thyristors are ideal. We want to control the load power from 0 to 2 kW.
:::find
The minimum range of variation of $\alpha$.
:::idea A capacitor makes the current lead, so the rule for R-L loads does not fit any more.
:::step Full-conduction power
$I = 200/10 = 20$ A; $P = VI\cos\phi = 200 \times 20 \times 0.5 = 2000$ W: so 2 kW is the power of an always-on switch
:::step The answer the R-L rule would give
"no control below the load angle": $\alpha$ from $60°$ to $180°$
:::step Why that rule fails here
the current of a capacitive load leads, so a thyristor fired at $\alpha \ge 0$ always starts late; between pulses the capacitor holds its charge, so at each firing the current jumps; worked out cycle by cycle, the power is about 3 kW at $\alpha = 0$, rises to about 4 kW near $60°$, and falls to 2 kW only near $\alpha \approx 108°$
:::answer
None of the usual ranges is exactly right; GATE 2020 gave marks to all for this question. The answer its setters expected is **$60°$ to $180°$**, by the R-L rule with $|\phi| = 60°$. Learn the R-L rule, and remember that it is for **lagging** (inductive) loads.
:::more **A rule borrowed from the wrong family:** the capacitor leads, the coil lags.

**Wrong turns**
- Believing the 60 to 180 as physics ✓: it is only what was expected.
- 0 to 60.

**Why is a phase controller with C bad?** At firing the capacitor's old voltage and the supply differ: current limited only by R: a jump: di/dt destroys the SCR ✓: so capacitors are switched only at the right moment: TSC.

**What to learn from such a question?**
1. Full power needs the switch always on.
2. α_min = φ for lagging loads.
3. If a question looks broken, take the textbook rule and go on: do not lose five minutes ✓.

**Power check:** R = 5, X = 8.66: 20² · 5 = 2000 ✓.

**"Marks to all"** happens in one or two questions per paper: leave none blank that has no penalty.
:::remember **α_min = φ only holds for lagging loads.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the one-line facts of this note:
- which device behaves like two SCRs in anti-parallel (the TRIAC), and where a TRIAC is used (fan regulators, dimmers, ac-to-ac only);
- that an ac voltage controller changes the rms voltage at the **same frequency** (a cycloconverter changes the frequency: third note);
- the minimum firing angle of an R-L load, $\phi = \tan^{-1}(\omega L/R)$, often with numbers that give 30°, 45° or 60°.

```remember
- Two SCRs in anti-parallel, or one TRIAC; output frequency = supply frequency.
- R load: $V_o = V_s\sqrt{\frac1\pi[(\pi - \alpha) + \frac{\sin2\alpha}{2}]}$; at 90° it is $V_s/\sqrt2$ and the power is half.
- R-L load: control only for $\phi \le \alpha \le \pi$.
```

### What GATE asks
<!-- exam: gate -->

GATE asks the R-L load from every side:
- the minimum firing angle (2024) and the range of no control (2008): both are $\phi$;
- the thyristor rms current at the edge of control: the full sine divided by $\sqrt2$ (2014);
- the peak power with a resistive load (2004): $V_m^2/R$ when $\alpha < 90°$;
- what a TRIAC can be used in (1996); and once a capacitive load (2020, marks to all).

```watchout
- The minimum angle uses $\tan^{-1}(X/R)$, not $\cos^{-1}$ or $\sin^{-1}$.
- Each thyristor's rms current is the load rms current divided by $\sqrt2$ (half the cycle), not by 2.
- With a resistor the power factor is $V_o/V_s$, less than 1, even though the load is resistive.
```
