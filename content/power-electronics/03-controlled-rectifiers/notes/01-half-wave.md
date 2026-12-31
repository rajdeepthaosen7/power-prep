A diode rectifier gives a fixed dc voltage: each diode switches on by itself the moment it is forward biased. To **adjust** the dc output, we put a **thyristor (SCR)** where the diode was. The SCR waits for a gate pulse. By delaying that pulse in every cycle we decide how much of each half sine reaches the load. This is **phase control**, and every circuit in this chapter works this way. This first note builds it up with the simplest circuit: one SCR feeding a load.

## What phase control means

```definition
- **Firing angle $\alpha$:** the delay, in electrical degrees, from the instant the SCR becomes forward biased (where a diode would have started to conduct) to the instant its gate pulse arrives.
- **Extinction angle $\beta$:** the angle at which the SCR current falls to zero and the SCR turns off.
- **Conduction angle** $= \beta - \alpha$.
- **Phase-controlled rectifier (converter):** a circuit of SCRs (and maybe diodes) that turns ac into an adjustable dc by choosing $\alpha$.
- **Line commutation (natural commutation):** the SCR turns off by itself when its current falls to zero, because the ac supply reverses. No extra turn-off circuit is needed.
```

Remember the two rules of an SCR from Chapter 1. It turns **on** only when it is forward biased **and** gets a gate pulse. It turns **off** only when its current falls to zero (then it must be reverse biased for a short time). A gate pulse cannot turn it off.

Notation in the whole chapter: supply $v_s = V_m\sin\omega t$, rms value $V_s = V_m/\sqrt2$, $\theta = \omega t$, supply frequency $f$ (50 Hz).

## Half-wave converter, resistive load
<!-- exam: apsc -->

One SCR in series with a resistor $R$ across the supply.

- From $0$ to $\alpha$: the SCR is forward biased but has no gate pulse, so it is off and $v_o = 0$.
- At $\alpha$ the pulse comes. The SCR turns on and $v_o = v_s$.
- At $\pi$ the supply voltage, and with it the current through $R$, falls to zero. The SCR turns off.
- From $\pi$ to $2\pi$: the SCR is reverse biased, so $v_o = 0$.

### Average output voltage

The average is the area under the sine from $\alpha$ to $\pi$, spread over the whole cycle $2\pi$:

$$V_{dc} = \frac{1}{2\pi}\int_\alpha^\pi V_m\sin\theta\,d\theta = \frac{V_m}{2\pi}\Big[-\cos\theta\Big]_\alpha^\pi = \frac{V_m}{2\pi}\big(-\cos\pi + \cos\alpha\big)$$

```formula
$$V_{dc} = \frac{V_m}{2\pi}(1 + \cos\alpha), \qquad I_{dc} = \frac{V_{dc}}{R}$$
At $\alpha = 0$ this is $V_m/\pi$, the diode half-wave value. At $\alpha = 180°$ it is zero. So $\alpha$ moves the output from $V_m/\pi$ down to 0.
```

```example Worked example 1: average output of a half-wave SCR
:::given
Single-phase half-wave SCR circuit, anode supply 230 V, 50 Hz, firing angle 60°, resistive load.
:::find
dc output voltage.
:::idea Firing late cuts off the front of each hump.
:::step Peak of the supply
$V_m = \sqrt2\times230 = 325.3$ V
:::step $V_m/2\pi$
$325.3/6.283 = 51.8$ V
:::step Multiply by $1 + \cos60° = 1.5$
$51.8\times1.5 = 77.7$ V
:::answer
**About 78 V.** (The full-wave formula would give twice this, 155 V.)
:::more **A shop that opens an hour late each day:** the rest of the day is sold as usual.

**Wrong turns**
- 230 used as peak: 55 V.
- cos 60° alone: 51.8 × 0.5: belongs to a full converter.
- V_m/π.

**Three values to know:** α = 0: 103.5 V; 90°: 51.8; 180°: 0.

**Current with 10 Ω:** 7.8 A average; rms larger: next example.

**With an L in the load** the current goes on after 180°: the output gets a negative tail: average falls: (V_m/2π)(cos α − cos β): R-load: β = 180° ✓ the same formula.

**With a freewheeling diode:** the tail is cut off: again this formula.

**Reverse voltage at the SCR:** 325 V; forward up to 282 V before firing at 60°.

**In half-wave the mains carry dc:** forbidden for large loads.
:::remember **(V_m/2π)(1 + cos α). Full wave: V_m/π.**
```

### rms output voltage

Square the output, average it over $2\pi$, then take the square root. Use $\sin^2\theta = \tfrac12(1 - \cos2\theta)$:

$$V_{rms}^2 = \frac{1}{2\pi}\int_\alpha^\pi V_m^2\sin^2\theta\,d\theta = \frac{V_m^2}{4\pi}\Big[\theta - \frac{\sin2\theta}{2}\Big]_\alpha^\pi = \frac{V_m^2}{4\pi}\Big[(\pi - \alpha) + \frac{\sin2\alpha}{2}\Big]$$

```formula
$$V_{rms} = \frac{V_m}{2\sqrt\pi}\sqrt{(\pi - \alpha) + \frac{\sin2\alpha}{2}} \qquad (\alpha \text{ in radians inside the bracket})$$
At $\alpha = 0$: $V_{rms} = V_m/2$, the diode half-wave value. The load resistance does not enter: the rms voltage depends only on $V_m$ and $\alpha$.
```

```example Worked example 2: rms output at 60°
:::given
1-φ half-wave rectifier (SCR) feeding a load of 8 Ω from 220 V, 50 Hz, firing angle 60°.
:::find
Effective (rms) value of the output voltage.
:::idea For the rms the area under the square counts.
:::step Peak and the front factor
$V_m = 311.1$ V; $\dfrac{V_m}{2\sqrt\pi} = \dfrac{311.1}{3.545} = 87.8$ V
:::step Bracket, with $\alpha = 60° = 1.047$ rad
$(3.142 - 1.047) + \dfrac{\sin120°}{2} = 2.094 + 0.433 = 2.527$
:::step Square root and multiply
$\sqrt{2.527} = 1.590$; $87.8\times1.590 = 139.6$ V
:::answer
**About 140 V.** The 8 Ω is not needed for the voltage; it would give the rms current, 17.4 A.
:::more **Heat counts, not height:** squares are added.

**Wrong turns**
- 78 V: average.
- α in degrees inside the bracket.
- sin 2α with minus: + ✓: late start: check α = 0: V_m/2; α = 90°: V_m/2 · √½ ✓.

**Numbers for memory** (as part of V_m): 0°: 0.5; 60°: 0.448; 90°: 0.354; 120°: 0.221.

**From here:** power: 139.6²/8 = 2.44 kW; supply current rms = load current 17.4 A; S = 3.84 kVA; pf = 0.635 = 139.6/220 ✓ shortcut: V_o,rms/V_s for a resistor load.

**Form factor:** 139.6/74.3 = 1.88.

**The full-wave circuit:** √2 times: 197 V.

**A lamp dimmer** (triac): the same with both halves: 197 V at 60°: 80% of the power: the first 60° hardly change the light ✓ sine is small there.
:::remember **V_m/2·√(1 − α/π + sin 2α/2π), α in radians.**
```

## Half-wave converter, R-L load
<!-- exam: gate -->

Now put an inductor in series with $R$. An inductor does not let its current change suddenly. So at $\pi$, when the supply voltage reaches zero, the current is still flowing. The SCR stays on, and the load is now connected to a **negative** supply voltage. The current keeps falling and reaches zero at the **extinction angle** $\beta$, beyond $\pi$. Only then does the SCR turn off.

![Half-wave converter on an R-L load at α = 60°: without a diode the output goes negative from π to β; with a free-wheeling diode it stops at π](fig:pe3-half-rl)

$$V_{dc} = \frac{1}{2\pi}\int_\alpha^\beta V_m\sin\theta\,d\theta = \frac{V_m}{2\pi}(\cos\alpha - \cos\beta)$$

```formula
$$V_{dc} = \frac{V_m}{2\pi}(\cos\alpha - \cos\beta), \qquad \beta > \pi$$
The negative part from $\pi$ to $\beta$ **lowers** the average. The more inductance, the later $\beta$ and the lower $V_{dc}$.
```

### Pure inductor load

With a pure inductor ($R = 0$) there is no loss, so the average inductor voltage over a cycle must be zero: the voltage-time area from $\alpha$ to $\beta$ must cancel. The positive area from $\alpha$ to $\pi$ is cancelled by the negative area from $\pi$ to $\beta$. By the symmetry of the sine about $\pi$:

```formula
$$\beta = 2\pi - \alpha \qquad\text{(pure L)}$$
Conduction angle $= 2(\pi - \alpha)$. Example: $\alpha = 120°$ gives $\beta = 240°$.
```

### Firing angle from the peak output

The output peak tells you where the SCR was fired. If $\alpha \le 90°$, the output reaches the full peak $V_m$ (at 90°). If $\alpha > 90°$, the output jumps up at $\alpha$ to $V_m\sin\alpha$ and only falls after that, so the peak of the output is $V_m\sin\alpha$.

```remember
- Output peak $= V_m$ if $\alpha \le 90°$; output peak $= V_m\sin\alpha$ if $\alpha > 90°$.
- Example: on 230 V rms ($V_m = 325$ V) the output peak is 230 V. Then $\sin\alpha = 230/325 = 0.707$ and $\alpha > 90°$, so $\alpha = 135°$.
```

## Free-wheeling diode

```definition
**Free-wheeling diode (FWD):** a diode connected across the load, pointing so that it is reverse biased while the load voltage is positive. When the load voltage tries to go negative, the diode turns on and gives the load current another path.
```

How it works on an R-L load:

1. From $\alpha$ to $\pi$ the SCR conducts and $v_o = v_s > 0$. The diode is reverse biased.
2. At $\pi$ the supply tries to make $v_o$ negative. The diode turns on and holds $v_o$ at zero.
3. The inductor current now flows round the loop load → diode → load. It **free-wheels**. The SCR current falls to zero, and the SCR turns off because the negative supply now reverse biases it.

So the output never goes negative. If the current stays on all the time (continuous), the output is just the positive piece from $\alpha$ to $\pi$, the same shape as with a resistive load:

```formula
$$V_{dc} = \frac{V_m}{2\pi}(1 + \cos\alpha) \qquad\text{(half-wave with FWD, any load)}$$
```

```remember
The free-wheeling diode:
- carries the load current while the SCR is **off** (the "OFF period");
- lets the SCR turn off at $\pi$ (it is reverse biased from then on), so it gets time to recover;
- removes the negative part of the output, so $V_{dc}$ **rises**;
- makes the load current smoother;
- improves the input power factor (the supply gives no current while the load free-wheels, and no power goes back to the supply).
```

```example Worked example 3: what the free-wheeling diode does
:::given
A thyristor converter with a free-wheeling diode across its load.
:::find
The job of the diode.
:::idea The coil's current wants to go on when the SCRs stop. The diode gives it a short way round.
:::step While the thyristors conduct
the load voltage is positive and the diode is reverse biased: it carries nothing
:::step When the thyristors are off
the inductor keeps the load current going; the diode gives it a path
:::answer
**It conducts the load current during the OFF period of the thyristors.** It does not add to or oppose the thyristor current, and it does not turn the thyristors on.
:::more **A side door for the crowd when the main gate closes.**

**Wrong turns**
- "It protects against reverse voltage".
- "Improves the average, so it carries current all the time".
- Turns the SCR on.

**What does it change?** (1) no negative output: higher average; (2) smoother current; (3) SCR can block earlier: safe turn-off; (4) better input pf, as the source current ends at 180°.

**What does it cost?** No inversion any more: one quadrant.

**In numbers:** share of the diode in the current: single-phase full converter with FWD: α/π; chopper: 1 − d.

**Where the coil's energy goes:** round through L and R: heats R, decays with τ = L/R.

**Every relay coil** driven by a transistor has the same diode: without it: hundreds of volts at switching off.

**Which way round?** Cathode at +: blocks normally ✓.
:::remember **FWD: works in the off time; no negative output.**
```

```example Worked example 4: firing angle for 70 V with a free-wheeling diode
:::given
Supply $325\sin(314t)$ V; one SCR in series; an ideal diode across the load (cathode at the + end); load 10 Ω in series with 0.05 H.
:::find
Firing angle for an average load voltage of 70 V.
:::idea The diode cuts off everything negative, so only the hump from α to 180° counts.
:::step The diode stops the output from going negative
$V_o = \dfrac{V_m}{2\pi}(1 + \cos\alpha)$
:::step Put in the numbers
$70 = \dfrac{325}{2\pi}(1 + \cos\alpha) = 51.73(1 + \cos\alpha)$
:::step Solve
$1 + \cos\alpha = 1.353$, so $\cos\alpha = 0.353$
:::answer
**$\alpha \approx 69.3°$.** The R and L values are not needed, because the diode fixes the output shape whatever the load.
:::more **With the diode the load's coil cannot change the shape:** so L and R are only decoration.

**Wrong turns**
- Formula with β.
- cos α = 70/103.5.
- 230 V rms from 325 and then used in V_m's place.

**Current:** 7 A average.

**Is the current continuous?** τ = 5 ms, free time from 180° to 360° + 69° = 13.9 ms: 2.8 τ: nearly dies: whatever: the output voltage formula holds as long as the diode conducts or the current is zero: in both cases v_o = 0 ✓.

**Largest possible:** 103.5 V.

**If a battery were in the load,** v_o = E at zero current: then L and R do matter: read the circuit.

**Without the diode:** β from the transcendental equation: about 235°: average lower.

**cos⁻¹ 0.353:** between 60° (0.5) and 90°: 69° ✓ plausible.
:::remember **V_o = (V_m/2π)(1 + cos α).** R and L do not matter.
```

### A diode across a purely resistive load

With **no inductance**, the load current is just $v_o/R$. When the voltage reaches zero, the current is zero too: nothing keeps it flowing, so nothing goes through the free-wheeling diode. **The diode carries zero current with an R load.** It matters only for inductive loads.

```example Worked example 5: free-wheeling diode on a resistive load
:::given
230 V, 50 Hz supply, 10:1 transformer, a bridge of two thyristors T1, T2 (top) and two diodes D1, D2 (bottom), a diode D3 across the load, and a resistive load R. T1 fired at 90°, T2 at 270°.
:::find
rms current of D3.
:::idea A resistor stores nothing. When the voltage is gone, so is the current, and the diode has no work.
:::step Load voltage and current at the end of each half cycle
$v_o \to 0$ and $i_o = v_o/R \to 0$ together
:::step D3 needs a current to carry
there is none: the conducting SCR and diode of the bridge simply stop
:::answer
**0 A.** The transformer ratio and the firing angles are there to tempt you into a calculation.
:::more **An umbrella on a sunny day:** it is there, but has nothing to do.

**Wrong turns**
- Calculated with α/π·I.
- 325/10 V and R searched for.
- "The bridge freewheels itself, so half".

**When would it carry something?** With L: then in 0 to α: rms I·√(α/π) = 0.707I at 90°.

**What does the load get?** V_m = 32.5 V: (32.5/π)(1 + cos 90°) = 10.4 V.

**SCR:** each conducts 90° of 360.

**Exam psychology:** much data (10:1, 90°, 270°) and a component without work: first ask "which law makes current flow here?".

**The same trick question:** current of the diode across a resistor in a chopper: 0; and "with R-load, is conduction continuous?" no: ends at each zero.

**Discharge:** only C, L or E can drive current when the source is off.
:::remember **FWD only matters with a coil.**
```

### A diode across a full converter's load

The same diode across the output of a **full** converter (four SCRs) does the same thing: it turns on whenever $v_o$ tries to go negative and clamps it at zero. So $v_o \ge 0$ always. SCRs pass current one way only, so $i_o \ge 0$ always. The converter can then work only in the **first quadrant** (positive voltage, positive current), like a semi-converter. It can no longer work as an inverter.

```example Worked example 6: full converter with a diode across the load
:::given
A single-phase fully controlled bridge (four SCRs) with a diode connected across (anti-parallel to) the load.
:::find
What is true for the instantaneous load voltage $v_o$ and current $i_o$?
:::idea The diode cuts off the negative voltage, the SCRs forbid the negative current.
:::step The diode clamps the voltage
$v_o$ can never go below zero: $v_o \ge 0$
:::step The SCRs set the current direction
current flows only from anode to cathode: $i_o \ge 0$
:::answer
**$v_o \ge 0$ and $i_o \ge 0$.** Without the diode, a full converter can have $v_o < 0$ while $i_o > 0$.
:::more **Two bans:** no negative voltage (diode), no negative current (valves).

**Wrong turns**
- "Full converter: v_o may be negative": without the diode yes.
- "The diode lets the current reverse": it reverses inside the diode, not in the load.

**Quadrants**

| circuit | v | i |
|---|---|---|
| semi / full + diode | + | + |
| full converter | ± | + |
| dual | ± | ± |

**Use:** no regeneration: a motor cannot brake with it.

**Then why four SCRs and a diode?** Same output as a semi-converter; better: no half-waving problem.

**Average:** (V_m/π)(1 + cos α).

**Instantaneous, not average:** the question asks for each moment: with a large L v_o without diode dips below zero already at α = 10°, although its average is positive: words matter.
:::remember **Both ≥ 0: one quadrant.**
```

## Battery charging with a thyristor
<!-- exam: gate -->

A battery (emf $E$) charged through an SCR. The SCR is forward biased only while $v_s > E$. So:

- A gate pulse given before $v_s$ rises above $E$ does nothing: the smallest useful firing angle is $\alpha_{min} = \sin^{-1}(E/V_m)$.
- If the circuit has a **large inductor** and a free-wheeling diode, the current stays on all the time. Then the average voltage across the load branch is the same $\dfrac{V_m}{2\pi}(1 + \cos\alpha)$ as before.
- In the steady state the inductor has no average voltage, so the average voltage splits between the battery and the resistor:

```formula
$$\frac{V_m}{2\pi}(1 + \cos\alpha) = E + I_{avg}R$$
```

```example Worked example 7: thyristor battery charger with a large inductor
:::given
$e = \sqrt2\times200\sin314t$ V; SCR in series; free-wheeling diode across the load branch; load branch: 0.2 Ω, large L, 20 V battery. Average current 100 A.
:::find
In which half cycle is the SCR gated, and at what delay angle?
:::idea First ask what voltage the battery and the resistor need, then find α for it.
:::step Average load voltage needed
$E + I R = 20 + 100\times0.2 = 40$ V
:::step It must equal $\dfrac{V_m}{2\pi}(1 + \cos\alpha)$, with $V_m = 282.8$ V
$45.0(1 + \cos\alpha) = 40$, so $\cos\alpha = -0.111$
:::step Angle
$\alpha = 96.4°$
:::answer
**Positive half cycle, $\alpha \approx 96.4°$.** The SCR can conduct only when its anode is positive, that is, in the positive half of $e$.
:::more **A pump must lift water 20 m and overcome 20 m of friction.**

**Wrong turns**
- Only 20 V.
- 83.6: sign lost: cos negative → above 90° ✓ positive average still, as (1 + cos).
- "Negative half, since α > 90°".

**Would it work without L?** A resistor-only charger conducts only while v > 20 V.

**Firing condition:** at 96.4° the supply is 281 V > 20 ✓; here with freewheeling current running, the voltage at the SCR before firing is the supply itself ✓.

**Power:** battery 2 kW, heat 2 kW: 50%: too much resistance.

**Currents:** SCR 180 − 96.4 = 83.6°: average 23.2 A, diode 76.8 A; rms 48.2 and 87.6.

**Input:** S = 200 × 48.2 = 9.64 kVA for 4 kW: pf 0.41.

**A bridge** with the same diode would need 90(1 + cos α) = 40: α = 123.7°.
:::remember **V_o = E + IR.**
```

```watchout
- The half-wave formulas have $2\pi$ in the denominator (one hump per cycle). Using $V_m/\pi$ gives the full-wave value, twice too big.
- With an R-L load and **no** diode, $V_{dc}$ needs $\beta$; with a free-wheeling diode, $\beta$ is not needed.
- A free-wheeling diode on a purely resistive load carries nothing.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

```remember
- $V_{dc} = \dfrac{V_m}{2\pi}(1 + \cos\alpha)$: 230 V and 60° give **78 V**.
- $V_{rms} = \dfrac{V_m}{2\sqrt\pi}\sqrt{\pi - \alpha + \tfrac12\sin2\alpha}$: 220 V and 60° give **140 V**.
- Free-wheeling diode: carries the load current while the SCR is off.
```

### What GATE asks
<!-- exam: gate -->

```remember
- R-L load without a diode: $V_{dc} = \dfrac{V_m}{2\pi}(\cos\alpha - \cos\beta)$; pure L: $\beta = 2\pi - \alpha$.
- With a free-wheeling diode the output stops at $\pi$: solve $\dfrac{V_m}{2\pi}(1+\cos\alpha) = $ the voltage you need.
- Diode across the load: $v_o \ge 0$, $i_o \ge 0$; on an R load it carries nothing.
- Battery charger: average voltage $= E + I R$; the SCR fires in the positive half, above $\sin^{-1}(E/V_m)$.
```
