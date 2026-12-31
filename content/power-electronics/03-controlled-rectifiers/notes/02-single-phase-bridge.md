A single SCR uses only one half of the supply. A **bridge** of four devices uses both halves, just as a diode bridge does. If all four devices are SCRs, the bridge is a **full converter**: its output can even be made negative, so it can send power back to the ac side. If two are SCRs and two are diodes, it is a **semi-converter** (half-controlled bridge): cheaper, output never negative, better power factor. Most exam questions ask the average output, the ripple, what a free-wheeling path does, or what happens when a gate pulse goes missing.

## Single-phase full converter

Four SCRs: T1 and T2 fire together at $\alpha$ in the positive half; T3 and T4 fire together at $\pi + \alpha$ in the negative half. Take a **highly inductive load**, so the load current $I_d$ is steady and never stops (continuous conduction).

- From $\alpha$ to $\pi$: T1, T2 conduct and $v_o = v_s$, positive.
- At $\pi$ the supply turns negative, but T3, T4 have no pulse yet. The inductor keeps the current flowing, so T1, T2 **stay on**, and $v_o = v_s$ is now **negative**.
- At $\pi + \alpha$, T3, T4 are fired. They see a forward voltage, turn on, and take the current over; T1, T2 are reverse biased and turn off. Now $v_o = -v_s$, positive again.

So every half cycle the output is one piece of sine from $\alpha$ to $\pi + \alpha$.

![Single-phase full converter at α = 60° with a highly inductive load](fig:pe3-full)

### Average output voltage
<!-- exam: apsc -->

The output repeats every $\pi$, so average one piece over $\pi$:

$$V_{dc} = \frac{1}{\pi}\int_\alpha^{\pi + \alpha}V_m\sin\theta\,d\theta = \frac{V_m}{\pi}\Big[-\cos\theta\Big]_\alpha^{\pi+\alpha} = \frac{V_m}{\pi}\big[\cos\alpha - \cos(\pi + \alpha)\big] = \frac{V_m}{\pi}(2\cos\alpha)$$

```formula
$$V_{dc} = \frac{2V_m}{\pi}\cos\alpha = 0.9\,V_s\cos\alpha \qquad\text{(continuous current)}$$
Largest at $\alpha = 0$: $V_{d0} = 2V_m/\pi = 0.9V_s$, the diode bridge value. So $V_{dc} = V_{d0}\cos\alpha$.
The output rms equals the supply rms, $V_s$ (each piece is a full half sine, only shifted).
```

```example Worked example 1: largest dc from a 230 V full converter
:::given
Single-phase fully controlled bridge supplying a motor from a low-impedance 230 V main.
:::find
Maximum dc voltage available.
:::idea The most comes out when it fires at once, like a diode bridge.
:::step The largest output is at $\alpha = 0$
$V_{d0} = 0.9V_s$
:::step Numbers
$0.9\times230 = 207$ V
:::answer
**207 V.** 230 V is the ac rms, not the dc output.
:::more **A tap opened fully gives what the pipe allows,** not what the reservoir holds.

**Wrong turns**
- 230; 325; 220.
- 0.9 × 230/√2.

**With reserve:** real mains may be −10%: 186 V; commutation and drop: −5 V: so a motor for a 230 V full converter is made for 180 V; for semi-converter the same 207: usual 180/200 V.

**Three-phase from 415:** 560 V: motor 440 V.

**Why "low-impedance main"?** No overlap loss.

**0.9 = 2√2/π:** keep it: every single-phase bridge question has it.

**In reverse:** a 220 V dc motor needs at least 245 V ac.

**At α = 0** an SCR bridge is a diode bridge: gates only allow, they do not add.

**With a capacitor** behind it (no L): up to 325 V: then no 0.9 rule.
:::remember **0.9V_s.**
```

```example Worked example 2: from 0° to 60°
:::given
Single-phase fully controlled converter, continuous conduction; at $\alpha = 0°$ the dc output is 300 V.
:::find
Output at $\alpha = 60°$.
:::idea In the full converter the window of half a cycle just slides; with a coil it takes some negative part in.
:::step $V_{dc} = V_{d0}\cos\alpha$
$300\cos60°$
:::answer
**150 V.** The semi-converter formula $V_{d0}(1 + \cos\alpha)/2$ would give 225 V; that is a different circuit.
:::more **A sliding window:** what it loses in front as positive, it takes behind as negative.

**Wrong turns**
- 225.
- 300 × 60/180.
- 300 − 150.

**When does 225 hold?** Semi-converter, or freewheeling diode, or resistive load (no coil!): "continuous conduction" in the text decides ✓.

**Table for V₀ = 1**

| α | full | semi |
|---|---|---|
| 30° | 0.866 | 0.933 |
| 60° | 0.5 | 0.75 |
| 90° | 0 | 0.5 |
| 120° | −0.5 | 0.25 |
| 180° | −1 | 0 |

**A linear controller:** make cos α ∝ control voltage: "cosine firing": then the output follows straight.

**The supply:** 333 V rms.

**Limit in practice:** α up to 150° to 160°: some degrees must remain for turning off.
:::remember **Full: V₀cos α. Semi: V₀(1 + cos α)/2.**
```

### Rectifier and inverter mode

$V_{dc} = V_{d0}\cos\alpha$ is positive for $\alpha < 90°$ and **negative** for $\alpha > 90°$. The current $I_d$ still flows the same way (SCRs pass current one way only). So for $\alpha > 90°$ the power $V_{dc}I_d$ is negative: power flows from the dc side **back to the ac supply**. This is **inverter mode** (line-commutated inverter).

A negative voltage cannot drive a positive current by itself. Inversion needs a **dc source** on the load side that pushes $I_d$ round: a battery or a dc motor's back emf, connected the other way round (its minus end at the converter's + terminal), so that it pushes $I_d$ round the loop.

```formula
For an R-L-E load with the source $E$ helping the current (minus end at the converter's + terminal):
$$V_{dc} = I_dR - E \quad\Rightarrow\quad I_d = \frac{V_{dc} + E}{R}$$
Power to the ac side $= -V_{dc}I_d$ (positive when $\alpha > 90°$). Energy check: $EI_d = I_d^2R + (\text{power to the ac side})$.
```

```example Worked example 3: power fed back at 120°
:::given
Single-phase full bridge, $v_m(t) = 200\pi\sin(100\pi t)$ V, $\alpha = 120°$, $R = 20$ Ω, $E = 800$ V (minus end at the top), large L.
:::find
Real power fed back to the source.
:::idea Beyond 90° the average turns negative. The battery drives the current and the bridge hands the power back.
:::step Average output
$V_o = \dfrac{2\times200\pi}{\pi}\cos120° = 400\times(-0.5) = -200$ V
:::step Loop: $V_o = I_LR - E$
$-200 = 20I_L - 800$, so $I_L = 30$ A
:::step Power to the source
$|V_o|I_L = 200\times30 = 6000$ W
:::answer
**6 kW.** Check: the battery gives $800\times30 = 24$ kW, the resistor uses $30^2\times20 = 18$ kW, and the remaining 6 kW goes back to the ac side.
:::more **A tram going downhill:** the wheels drive the motor, the line gets the energy.

**Wrong turns**
- +200.
- I = (800 + 200)/20 = 50.
- V_m = 200: π is in it: 2V_m/π = 400 ✓ made to fit.

**Two needs for inverting:** α > 90° **and** a dc source of the right polarity greater than |V_o|: without E the current would die.

**Balance:** 24 = 18 + 6 ✓.

**How can more come back?** α = 135°: V_o = −283: I = 25.9 A: 7.3 kW; at −400: 20 A: 8 kW: the more counter-voltage, the less current and heat: efficiency 25% → 50%.

**Largest power:** |V| = 400 is the limit; the maximum of V(800 − V)/20 is just at 400 ✓ 8 kW.

**Where?** Braking of dc drives, HVDC receiving end, solar in the old way.

**pf:** 6000/(444 × 30) = 0.45.
:::remember **α > 90°: inverter. Loop equation with signs!**
```

### Ripple frequency

The output repeats twice every supply cycle (one piece per half cycle). The single-phase bridge, full or semi, is a **2-pulse** converter.

```formula
Ripple frequency $= p\times f$; single-phase bridge: $p = 2$, so $2\times50 = 100$ Hz.
```

```example Worked example 4: ripple on the dc side
:::given
Phase-controlled single-phase full bridge, highly inductive load, 230 V, 50 Hz.
:::find
Fundamental frequency of the dc-side ripple.
:::idea Two humps per cycle.
:::step Pulse number
single-phase bridge: $p = 2$
:::step Ripple frequency
$2\times50 = 100$ Hz
:::answer
**100 Hz.** (A 3-phase bridge would give 300 Hz; the 230 V is not needed.)
:::more **Two heartbeats per cycle.**

**Wrong turns**
- 50.
- 230 or α used.
- 200: 4 SCRs.

**The same for semi and full,** any α.

**Half-wave:** 50. If one SCR fails: 50 Hz appears: fault signal ✓.

**Higher parts:** 200, 300 Hz: 2k·f.

**Size at α = 0:** 100 Hz part 42% of V_m; at α = 90° much more: ripple is greatest there: chokes are laid out for 90°.

**On the ac side:** 3, 5, 7: odd.

**The filter:** series L, parallel C with resonance far below 100 Hz.

**Speed of response:** one can act only every 10 ms: dead time on average 5 ms: limits the current controller: three-phase 3.3/2 ms: a reason for more pulses.
:::remember **Ripple = p·f.**
```

### When one thyristor fails open

If one SCR of a bridge is open, the bridge can only work in one half of the cycle: it becomes a **half-wave** circuit. On a battery load with no inductor, current flows only while the supply is above the battery voltage, exactly as with diodes (Chapter 2). If the SCRs get a **constant dc gate signal**, each one fires the moment it is forward biased, so they behave just like diodes.

```formula
Diode-like charging of a battery $E$ through $R$, from $V_m\sin\theta$, conduction from $\theta_1 = \sin^{-1}(E/V_m)$ to $\pi - \theta_1$:
$$I_{avg} = \frac{1}{2\pi R}\Big[2V_m\cos\theta_1 - E(\pi - 2\theta_1)\Big]\quad\text{(one pulse per cycle)}$$
With both halves working (healthy bridge) the average current is **twice** this.
```

```example Worked example 5: battery charger with one SCR open
:::given
Single-phase SCR bridge on 230 V, 50 Hz charging a 200 V battery through 2 Ω; gates fed with a constant dc signal; SCR2 open-circuited.
:::find
Average charging current.
:::idea With one SCR dead, one half of the cycle is lost.
:::step Peak and the start angle
$V_m = 325.3$ V; $\theta_1 = \sin^{-1}(200/325.3) = 37.9° = 0.662$ rad
:::step Bracket
$2\times325.3\times\cos37.9° - 200(\pi - 1.324) = 513.0 - 363.4 = 149.6$
:::step Only one half cycle works now
$I_{avg} = \dfrac{149.6}{2\pi\times2} = 11.9$ A
:::answer
**11.9 A.** With all four SCRs working it would be 23.8 A.
:::more **A four-legged animal limping on one side:** half the pace.

**Wrong turns**
- 23.8.
- (207 − 200)/2 = 3.5: the average way: wrong, since no coil keeps the current: it flows only near the peaks.
- 1.324 rad and degrees mixed.

**"Constant gate signal"** makes the SCRs into diodes ✓: conduct by themselves when v > E.

**Conduction:** 104.2° around the peak; peak current 62.7 A! average 23.8: rms about 32 A: hot.

**Where SCR2 sits** decides which half is lost; the other pair goes on.

**If instead SCR2 were short-circuited:** the next half cycle would short the supply: fuse: worse.

**PIV:** 325 V for bridge.

**The mains current then has dc:** transformer buzzes: found by its sound.

**Formula check** by triangle: peak 125 V above E, base 104° ✓ area about ⅔ · 125 · 1.82 = 152 ✓.
:::remember **Steady gate signal: starts when supply > battery.** Half of the current.
```

## Single-phase semi-converter

Replace two of the SCRs with diodes. Then the load current can always find a path through **one SCR and one diode of the same leg**, or **two diodes**, without going through the supply. So when the supply reverses, the load current **free-wheels inside the bridge** and the output sits at zero instead of going negative.

There are two common layouts:

- **Symmetrical (common-cathode):** both SCRs on top (cathodes joined to the + bus), both diodes at the bottom. Free-wheeling goes through one SCR and the diode below it.
- **Asymmetrical:** one leg has the two SCRs and the other leg has the two diodes. Free-wheeling goes through the two diodes.

![Single-phase semi-converter at α = 60°: the output is zero while the load free-wheels, and the supply current is a block from α to π](fig:pe3-semi)

### Average output voltage of a semi-converter

The output is $|v_s|$ from $\alpha$ to $\pi$ and zero from $0$ to $\alpha$ in every half cycle:

$$V_{dc} = \frac{1}{\pi}\int_\alpha^\pi V_m\sin\theta\,d\theta = \frac{V_m}{\pi}(1 + \cos\alpha)$$

```formula
$$V_{dc} = \frac{V_m}{\pi}(1 + \cos\alpha) = \frac{V_{d0}}{2}(1 + \cos\alpha)$$
From $V_{d0}$ (at $\alpha = 0$) down to 0 (at $180°$). It is never negative, so a semi-converter is a **one-quadrant** converter: no inverter mode.
```

```example Worked example 6: output wave shape of a half-controlled bridge
:::given
Half-controlled single-phase converter, constant dc current, $\alpha = 30°$.
:::find
Shape of the output voltage.
:::idea As soon as the voltage would go negative, a diode takes over and holds it at zero.
:::step From $30°$ to $180°$
the fired SCR and a diode conduct: $v_o$ follows the sine hump
:::step From $180°$ to $210°$
the load free-wheels inside the bridge: $v_o = 0$
:::step Next half cycle
the other SCR fires at $210°$ and the hump repeats
:::answer
**Sine humps from α to π, then zero until π + α, never negative.** A shape that dips below zero belongs to a full converter.
:::more **A floor in the picture:** it never goes under zero.

**Wrong turns**
- Dips from 180° to 210°.
- Zero from 0 to 30° only for resistive loads: here too ✓ but by freewheeling.
- Current also zero.

**Two sorts of semi-converters:** symmetrical (SCRs in different legs, common cathode) and asymmetrical (both SCRs in one leg): output equal; diode/SCR conduction times differ: asym.: SCR 180 − α, diode 180 + α.

**Average:** (325/π)(1.866) = 193 V.

**Source current:** blocks from α to 180° ✓ zero in between: displacement α/2 only.

**Advantage over full:** better pf, less ripple, cheaper; disadvantage: no inversion.

**Look for the mark** in picture questions: below zero? → full. Flat zero? → semi. Exactly sinus from α, zero gap **and** no L → resistor with either.
:::remember **Semi: never below zero.**
```

### How long the free-wheeling path conducts

With continuous current, the load free-wheels from $0$ to $\alpha$ in **every** half cycle. That is two intervals of $\alpha$ in each $2\pi$.

```formula
- Free-wheeling (diode) conduction: $2\alpha$ per $2\pi$, a fraction $\alpha/\pi$ of the cycle.
- Each SCR conducts from $\alpha$ to $\pi$: $(\pi - \alpha)$ per cycle.
```

```example Worked example 7: fraction of the cycle for the free-wheeling diode
:::given
Half-controlled single-phase bridge on an R-L load, firing angle $\alpha$, continuous load current.
:::find
Fraction of the cycle for which the free-wheeling diode conducts.
:::idea In each half cycle the current runs through the diodes from 0 to α.
:::step Free-wheeling happens from $0$ to $\alpha$ in each half
two intervals of $\alpha$ per $2\pi$
:::step Fraction
$\dfrac{2\alpha}{2\pi} = \dfrac{\alpha}{\pi}$
:::answer
**$\alpha/\pi$.** $\alpha/2\pi$ counts only one half cycle.
:::more **The current walks 30° or 60° through the side door in each half.**

**Wrong turns**
- α/2π.
- (π − α)/π: that is the share of the SCR + diode pair together.

**Average and rms:** I·α/π; I·√(α/π).

**At 60°:** one third: with 30 A: 10 A average, 17.3 rms.

**Each SCR:** (π − α)/2π: 10 A ✓: 10 + 10 + 10 = 30: three equal parts at 60° ✓ pretty.

**For three-phase semi:** diode only when α > 60°: 3(α − 60°)/360°.

**For full converter with FWD** (single-phase) the same α/π.

**When α is large,** the diode is the hardest-worked part: choose it for full current.

**Without FWD:** the bridge's own SCR-diode pair takes this time.
:::remember **α/π.**
```

### Why an extra free-wheeling diode is still added

The common-cathode semi-converter already free-wheels, through an SCR and the diode under it. The trouble comes when a **gate pulse is missed** (or the pulses stop). Say T1 is conducting at the end of a positive half cycle. The load current free-wheels through T1 and the diode under it, so T1's current **never falls to zero** and T1 never turns off. In the next positive half T1 simply carries on with the other diode. So T1 conducts all the time: the converter runs out of control as a **half-wave rectifier** and T1 carries the whole load current. This is called **half-wave effect**.

An extra diode across the load solves this. It takes the free-wheeling current away from T1, so T1's current does fall to zero at $\pi$ and it turns off.

```example Worked example 8: why the common-bus semi-converter needs a free-wheeling diode
:::given
Single-phase half-controlled bridge, inductive load, the two SCRs on a common dc bus.
:::find
Why add a free-wheeling diode?
:::idea If one pulse is missing, the other SCR would never stop conducting. The diode takes the current from it.
:::step Without it
free-wheeling goes through one SCR and a diode, so that SCR's current never reaches zero
:::step If a gate pulse is missed
that SCR stays on, keeps conducting, and carries a high load current
:::answer
**Otherwise, if a gate pulse to one of the SCRs is missed, a high load current flows in the other SCR.** The bridge does free-wheel by itself, so "it cannot free-wheel" is wrong.
:::more **A guard who takes over the current so that the runner may sit down.**

**Wrong turns**
- "To avoid negative voltage": the bridge does that alone.
- "To increase the output".

**The story of the fault:** T1 conducts, pulse of T2 missing: T1 freewheels with D below it, then supply gets positive again: T1 conducts a **full** half wave: no control: "half-waving" ✓ next example.

**Why does the FWD help?** Its drop (0.7 V) is less than T1 + D (about 2 V): the current goes over, T1 turns off.

**Asymmetrical semi:** two diodes in one leg do this job by themselves: no extra diode needed ✓: good answer in theory.

**In numbers for a motor:** α = 120° normally 0.25 V₀; with half-waving 0.5 V₀: the motor suddenly speeds up: dangerous.
:::remember **FWD against half-waving.**
```

```example Worked example 9: firing pulses suddenly removed
:::given
Single-phase half-controlled converter, SCRs on top (common cathode), diodes below, highly inductive load, $\alpha = 60°$. The firing pulses are suddenly removed.
:::find
Steady-state output voltage waveform.
:::idea Without pulses the SCR that is on stays on, as the coil keeps the current alive.
:::step The SCR that was conducting never sees zero current
it free-wheels with the diode below it in the negative half, then conducts with the other diode in the positive half
:::step Output
$v_o = v_s$ in every positive half (0 to $\pi$); $v_o = 0$ in every negative half (free-wheeling)
:::answer
**A half-wave output: full positive half sines from 0 to π and zero from π to 2π.** The bridge has become an uncontrolled half-wave rectifier.
:::more **The horseman falls off, the horse runs on.**

**Wrong turns**
- Output zero: "no pulses".
- Steady decay.
- Full-wave.

**Average:** V_m/π: at 230 V: 103.5 V; before at 60°: 155 V.

**How long?** For ever: until the ac breaker opens: so blocking the pulses does **not** stop such a converter: a safety point!

**A full converter with pulses removed:** the conducting pair stays on: output becomes the full ± sine: average falls to 0 and the current dies: safer.

**With FWD:** the output goes to zero, the current decays ✓.

**With low L:** the SCR turns off in the negative half: over.

**Exam picture:** full half sine from 0, not from 60° ✓: this detail tells it from wrong options.
:::remember **Half-waving: full half sines, uncontrolled.**
```

## Bridges with thyristors and diodes mixed
<!-- exam: gate -->

GATE likes odd bridges: one thyristor and three diodes, or three thyristors and one diode. Do not look for a formula. **Go through the cycle in pieces** and ask, for each piece: which devices conduct, and what is $v_o$?

- A **diode** conducts the moment it is forward biased.
- An **SCR** waits for its pulse, then stays on until its current is taken over.
- If two devices **in the same leg** both conduct, the load is shorted through them: $v_o = 0$ (free-wheeling).
- With a **resistive** load, $v_o = 0$ whenever no path to the supply is on.
- With a **constant-current** load, the current must flow every instant, so some path is always on, even if it makes $v_o$ negative.

```example Worked example 10: one thyristor and three diodes on a resistor
:::given
Bridge with T1 (top left) and diodes D3 (top right), D4 (bottom left), D2 (bottom right); $v_s = 100\sin(100\pi t)$ V with + at the left; load R; T1 fired at $30°$.
:::find
Average voltage across R.
:::idea In one half the thyristor decides, in the other only diodes work. Take each half on its own.
:::step Positive half, $30°$ to $180°$
T1 and D2 conduct: $v_o = v_s$; area $= V_m(1 + \cos30°) = 1.866V_m$
:::step Positive half, $0$ to $30°$
T1 not yet fired, no other path: $v_o = 0$
:::step Negative half, $180°$ to $360°$
D3 and D4 conduct by themselves: $v_o = -v_s$; area $= 2V_m$
:::step Average
$\dfrac{V_m}{2\pi}(3 + \cos30°) = \dfrac{100}{2\pi}\times3.866 = 61.5$ V
:::answer
**About 61.5 V.** The general result for this bridge is $V_o = \dfrac{V_m}{2\pi}(3 + \cos\alpha)$.
:::more **One gate with a guard, the other half without a door.**

**Wrong turns**
- (V_m/π)(1 + cos α) = 59.4: near! as if both controlled.
- (V_m/2π)(1 + cos α).
- 100 as rms.

**Range:** α 0 → 180°: from 63.7 to 31.8 V: never to zero: two diodes alone deliver half.

**DC in the supply:** the halves are unequal: (V_m/2πR)(1 − cos α): bad for transformers: that is why this circuit is only for exams.

**With inductive load:** from 0 to 30° the current freewheels through D3 and D2, the two diodes of the right leg: v_o = 0 again ✓ the same average.

**Check:** 3.866 × 15.92 = 61.5 ✓.

**rms** in case of need: add the squares of both halves.
:::remember **(V_m/2π)[(1 + cos α) + 2].**
```

```example Worked example 11: R-L-E load on such a bridge
:::given
A single-phase rectifier with $V_o = \dfrac{V_m}{2\pi}(3 + \cos\alpha)$, $V_m = 80\pi$ V, feeding 2 Ω, 10 mH and an 80 V lossless battery. Power into the battery 1600 W.
:::find
Firing angle $\alpha$.
:::idea The coil takes no average voltage. So battery plus drop on R.
:::step Current from the battery power
$I = 1600/80 = 20$ A
:::step Average voltage needed (L has no average voltage)
$V_o = 80 + 20\times2 = 120$ V
:::step Solve
$\dfrac{80\pi}{2\pi}(3 + \cos\alpha) = 40(3 + \cos\alpha) = 120$, so $\cos\alpha = 0$
:::answer
**$\alpha = 90.00°$.**
:::more **A chain of simple steps:** power → current → voltage → angle.

**Wrong turns**
- 10 mH used for a drop.
- V_o = 80.
- V_m = 80.

**V_m/2π = 40** ✓ made to fit: numbers with π tell you which formula the examiner has in mind.

**Check:** 120 V × 20 A = 2400 = 1600 + 800 ✓.

**Range of V_o:** 80 to 160 V: so the battery's 80 V is just the lower limit: at α = 180° the current is zero.

**Largest charging current:** (160 − 80)/2 = 40 A.

**If the battery were reversed,** the current would be 100 A: danger.

**"Lossless battery"** = ideal voltage source.

**Ripple:** 50 Hz part remains because of the asymmetry: 10 mH = 3.1 Ω at 50 Hz: the current pulses strongly.
:::remember **V_o = E + IR, then solve for α.**
```

```example Worked example 12: three thyristors and a diode on a constant current
:::given
Bridge: left leg T1 (top) over T2 (bottom); right leg D1 (top) over T3 (bottom); $v_{in} = 100\sin(100\pi t)$ V, + at the left; 10 A constant-current load. T1, T3 fired at $60°$; T2 fired at $240°$.
:::find
Average load voltage $V_O$.
:::idea With a steady current some pair must always conduct. Write down for each stretch which, and add with the sign.
:::step $60°$ to $180°$
T1 and T3 conduct: $v_o = v_{in}$; area $= V_m(\cos60° - \cos180°) = 1.5V_m$
:::step $180°$ to $240°$
$v_{in}$ turns negative, so D1 turns on and takes the current from T1. D1 and T3 (same leg) free-wheel: $v_o = 0$
:::step $240°$ to $360°$
T2 fires; T2 and D1 conduct: $v_o = -v_{in}$ (positive); area $= V_m(\cos240° - \cos360°)$ with a minus sign $= 1.5V_m$
:::step $0°$ to $60°$
nothing new is fired and there is no free-wheeling path, so T2 and D1 stay on: $v_o = -v_{in}$, now **negative**; area $= -V_m(1 - \cos60°) = -0.5V_m$
:::step Average
$\dfrac{V_m}{2\pi}(1.5 + 1.5 - 0.5) = \dfrac{100\times2.5}{2\pi} = 39.79$ V
:::answer
**39.79 V.** Forgetting the negative piece from $0$ to $60°$ gives 47.7 V.
:::more **A round dance in which each dancer lets go only when another takes the hand.**

**Wrong turns**
- 47.7.
- Formula of semi or full converter used blindly.
- v_o = 0 from 0 to 60.

**Method for every odd bridge:** list who conducts: a valve goes out only when its partner in the **same row** (top or bottom) takes over: top: T1 ↔ D1; bottom: T2 ↔ T3 ✓.

- top: D1 takes over by itself as soon as its anode is higher; T1 only when fired.
- bottom: only by firing.

**General:** V_m/2π·[(1 + cos α) + 2 cos α] = (V_m/2π)(1 + 3 cos α): 60°: 2.5 ✓: a nice relative of (3 + cos α): one diode more or less.

**At 90°:** 15.9 V; zero at α = 109.5°.

**Power:** 398 W at 10 A.

**Input current:** ±10 A blocks of 120° and 180°: with dc part.
:::remember **Mind the negative piece.**
```

## Recognising converter waveforms

Each converter leaves a fingerprint on its output. Learn the shapes:

```remember
| Waveform | Circuit |
|---|---|
| Sine pieces from $\alpha$ to $\pi + \alpha$, dipping below zero after each zero crossing | 1-phase **full** converter, continuous current |
| Sine humps from $\alpha$ to $\pi$, zero until the next firing | 1-phase **semi**-converter (or full converter with a free-wheeling diode) |
| Six small humps per cycle close to the peak $V_m$ | 3-phase **diode bridge** (6-pulse) |
| Steps of $E/3$ and $2E/3$ (six steps per cycle) | **phase** voltage of a star load fed by a 3-phase 180° inverter |
| $+E$ for 120°, zero for 60°, $-E$ for 120°, zero for 60° | **line** voltage of a six-step inverter |
| Level $E$ with a ramp up to $2E$ just before turn-off, then zero | voltage-commutated chopper (the capacitor adds its voltage at commutation) |
```

```example Worked example 13: match the waveforms
:::given
(a) steps $E/3$, $2E/3$, $E/3$ and the same negative; (b) $+E$ for 0 to $2\pi/3$, zero, $-E$ for $\pi$ to $5\pi/3$; (c) sine pieces with negative dips from $\alpha$ onwards; (d) six humps per cycle near $V_m$; (e) $E$ with a ramp to $2E$ before each turn-off.
:::find
Circuits: (P) 1-ph full converter, (Q) voltage-commutated chopper, (R) star phase voltage of a 180° inverter, (S) line voltage of a six-step inverter, (T) 3-ph diode bridge.
:::idea Know each by its mark: thirds, gaps of 60°, dips below zero, six humps, jump to 2E.
:::step Steps of thirds
star phase voltage: a-R
:::step 120° blocks with gaps
line voltage: b-S
:::step Negative dips after the zero crossing
full converter: c-P
:::step Six humps per cycle
diode bridge: d-T
:::step Ramp to $2E$
chopper: e-Q
:::answer
**a-R, b-S, c-P, d-T, e-Q.**
:::more **Know the birds by their silhouette.**

**Wrong turns**
- a and b exchanged: phase voltage has **six** steps with two heights; line voltage has three levels with gaps.
- d as a 3-pulse: count: six.

**More silhouettes**

| picture | circuit |
|---|---|
| blocks of 120° in the current | bridge with coil load |
| square ±E | single-phase inverter |
| flat zero after π | semi-converter |
| triangle current | L with square voltage |
| 3 humps, never zero | 3-phase half-wave |

**Values:** a: rms 0.471E, b: 0.816E ✓ ratio √3.

**e:** at turn-off the commutating capacitor adds its E to the supply: load sees 2E, falling straight with I/C.

**Matching questions:** fix the two certain ones first; usually only one option is left: d-T and c-P already decide.
:::remember **Star phase of a 180° inverter: thirds.**
```

```watchout
- Full converter: $\dfrac{2V_m}{\pi}\cos\alpha$. Semi-converter: $\dfrac{V_m}{\pi}(1 + \cos\alpha)$. Half-wave: divide by $2\pi$, not $\pi$.
- Inverter mode needs $\alpha > 90°$ **and** a dc source on the load side. A semi-converter cannot invert.
- In odd bridges with a constant-current load, check every interval: the output can go negative where no free-wheeling path exists.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- Full converter: $V_{dc} = 0.9V_s\cos\alpha$; largest $0.9V_s$ (207 V on 230 V).
- Semi-converter: $V_{dc} = 0.45V_s(1 + \cos\alpha)$.
- Ripple of a single-phase bridge: $2f = 100$ Hz.
- Inverter mode: $\alpha > 90°$, full converter only.
```

### What GATE asks
<!-- exam: gate -->

```remember
- $V_{dc} = V_{d0}\cos\alpha$; for R-L-E: $V_{dc} = E + I_dR$ (or $I_dR - E$ when inverting).
- Semi-converter: free-wheeling fraction $\alpha/\pi$; a missed pulse leaves one SCR on (half-wave output).
- Odd bridges: go interval by interval; e.g. one SCR and three diodes on R: $\dfrac{V_m}{2\pi}(3 + \cos\alpha)$.
- Open SCR: the bridge becomes half-wave; the average current halves.
```
