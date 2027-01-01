Today's choppers use MOSFETs and IGBTs, which the gate can turn **off** as well as on. The older, high-power choppers (traction, big dc drives) used **thyristors**. A thyristor turns on with one gate pulse, but the gate cannot turn it off. On ac, the current falls to zero every half cycle and the thyristor goes off by itself. On a dc supply the current never falls to zero, so a thyristor chopper needs an extra little circuit, made of a capacitor, an inductor and an **auxiliary thyristor**, whose only job is to force the main thyristor off. This note explains the two ways of doing it, **voltage commutation** and **current commutation**, and the handful of results GATE asks: the turn-off time, the peak currents, the minimum on time and the output voltage.

## Why a thyristor chopper needs commutation
<!-- exam: apsc -->

```definition
- **Commutation** = turning a conducting thyristor **off**. Its current must fall to zero and then a **reverse voltage** must be held across it long enough for it to regain its blocking power.
- **Device turn-off time** $t_q$: how long the thyristor needs (a data-sheet value, tens of µs).
- **Circuit turn-off time** $t_c$: how long the circuit actually holds the thyristor reverse biased. Commutation succeeds only if $t_c > t_q$.
- **Forced commutation**: an outside circuit (usually a charged capacitor) makes the current zero. A dc chopper always needs it.
```

Think of a door that locks itself shut once you push it open: the gate pulse pushes it open, but to close it you must push it the other way, hard, for a moment. In a chopper, the "push the other way" is a capacitor charged beforehand and switched across the main thyristor by the auxiliary thyristor.

There are three ways to arrange this:
- **Voltage (impulse) commutation**: the charged capacitor is put straight across the conducting main thyristor in the **reverse** direction. The thyristor's current falls to zero at once and the capacitor's voltage holds it reverse biased.
- **Current (resonant) commutation**: an L-C circuit rings and sends a pulse of current **backwards** through the main thyristor. When that pulse exceeds the load current, the thyristor's current falls to zero; a diode across it carries the extra current, so it is reverse biased only by a diode drop.
- **Load commutation**: the load itself (with a capacitor) brings the current to zero; possible only with special loads.

```example Worked example 1: the best commutation for a dc chopper
:::given
A thyristor dc chopper; the choice is voltage, current, load or supply commutation.
:::find
Which gives the best performance.
:::idea On DC the current never becomes zero by itself; one must force it.
:::step Supply commutation
needs an ac supply that reverses by itself: impossible on dc
:::step Voltage commutation
works, but it slams a large reverse voltage on the thyristor, puts up to $2V_s$ on the load, and its turn-off time shrinks as the load current grows
:::step Current commutation
the thyristor's current is brought to zero gently by a resonant pulse, it sees only a diode drop in reverse, the load sees no voltage spike, and the capacitor is always left charged the right way
:::answer
**Current commutation.** (No official key exists for this old question; current commutation is the usual textbook answer because of the reasons above.)
:::more **A heavy door that only falls shut when the wind stops:** on dc the wind never stops, so you must make a gust against it.

**Wrong turns**
- Supply (line) commutation: for ac: rectifiers.
- Load commutation: needs a load that rings: used at high frequency induction heating.
- Voltage commutation "since simplest".

**The old classes:** A load resonance, B LC across, C complementary, D auxiliary thyristor (voltage), E external pulse, F line. Questions like "impulse commutation = class D".

**Compare**

| | voltage | current |
|---|---|---|
| reverse voltage on SCR | large V_s | 1 V (diode) |
| turn-off time | falls with load | nearly fixed |
| load voltage spike | up to 2V_s | no |
| commutation | quick | safe |

**Today** IGBTs and MOSFETs need none of this. But GATE and APSC still like the arithmetic: CV/I, π√LC, V√(C/L). For these three formulas the lesson is worth it.
:::remember **Current commutation: safe up to the load current, inductor in the pulse.**
```

## Voltage commutation: the circuit and its four stages

The usual voltage-commutated chopper is drawn below. M is the main thyristor; A is the auxiliary thyristor; C is the commutating capacitor; the inductor L with its diode lets the capacitor swing its charge round; FD is the freewheeling diode across the load. The load current $I_o$ is taken as constant (a motor or a large inductor).

![Voltage-commutated chopper: main thyristor M, capacitor C from the positive rail, auxiliary thyristor A, ringing inductor L with a diode, freewheeling diode and the load](fig:pe4-vccircuit)

Follow one period.

1. **M is fired.** The load gets $V_s$. At the same moment the capacitor, which was charged to $V_s$ in the last cycle, discharges through M, L and the diode. An L-C circuit rings like a pendulum: after **half a cycle**, $\pi\sqrt{LC}$, the capacitor's charge has swung round to $V_s$ with the **opposite** polarity, and the diode stops the swing going back. Now C is "cocked", ready to turn M off.
2. **M conducts** the load current for as long as we want the switch on.
3. **A is fired.** The cocked capacitor is now connected across M in reverse. M's current is taken over by C at once, and M is reverse biased. The load current $I_o$ now flows through C and A.
4. **C recharges.** A constant current changes a capacitor's voltage in a straight line, at $I_o/C$ volts per second. The capacitor goes from $V_s$ (reverse biasing M) through zero to $V_s$ the other way. When it passes the supply voltage, FD takes the load current and A goes off. The capacitor is now charged ready for step 1 again.

![Voltage commutation with a constant load current: capacitor voltage and load voltage after the auxiliary thyristor is fired](fig:pe4-vcomm)

## Turn-off time of voltage commutation

M stays reverse biased only while the capacitor voltage has not yet crossed zero. The capacitor starts at $V_s$ and loses voltage at the steady rate $I_o/C$, so it takes

$$t_c = \frac{V_s}{I_o/C} = \frac{CV_s}{I_o}$$

(It is the same as charge ÷ current: the capacitor holds $Q = CV_s$, and the load current carries it away at $I_o$ coulombs per second.)

```formula
$$t_c = \frac{CV_s}{I_o} \qquad \text{commutation succeeds if } t_c > t_q \;\Rightarrow\; C > \frac{I_o\,t_q}{V_s}$$
- Size $C$ for the **largest** load current: a heavier load empties the capacitor faster and leaves the least turn-off time.
- The capacitor voltage is the one it starts with. If the question says "initially charged to 50 V", use 50 V.
```

```watchout
Do not halve it. $CV/(2I)$ is a common slip; the capacitor must lose all of its $V_s$, not half of it, before M sees forward voltage again.
```

```example Worked example 2: turn-off time at 400 Hz
:::given
A voltage-commutated thyristor chopper: commutating capacitor 2 µF, ringing inductor 1 mH, freewheeling diode across the load, 400 Hz, 50% duty cycle, load current almost ripple free at 10 A, input 200 V.
:::find
The turn-off time available to the main thyristor.
:::idea The capacitor stands reversed across the SCR until the load current has emptied it.
:::step The capacitor starts at the supply voltage
$V_s = 200$ V
:::step It discharges linearly at the load current
$t_c = CV_s/I_o = 2\times10^{-6} \times 200/10$
:::answer
$t_c = 40$ **µs**. (The frequency, the duty cycle and the inductor do not enter.)
:::more **A tank of fixed size, a steady outflow:** time = content/flow.

**Wrong turns**
- π√(LC) = 140 µs: that is the ringing time.
- D · T = 1.25 ms.
- 2CV/I = 80 µs: whole recharge from −V to +V.

**Is 40 µs enough?** Inverter grade SCR: 10 to 25 µs ✓; converter grade (50 to 100 µs): no.

**When is it worst?** At the largest load current: 20 A: 20 µs. So C is chosen for the overload: C = I_max t_q/V.

**When is it a nuisance?** At light load: 1 A: 400 µs for each swing: the recharge takes so long that the smallest output voltage goes up: at no load it does not commute at all.

**Units:** µF · V/A = µs ✓: 2 · 200/10.

**Change one thing:** supply falls to 150 V: 30 µs: low voltage and high current together are the danger.
:::remember **t_c = CV/I.**
```

<!-- paper: 2024 -->
```example Worked example 3: a capacitor charged to 50 V
:::given
A forced-commutated thyristor step-down chopper from 50 V. The 10 µF capacitor is initially charged to 50 V with the polarity that reverse biases $Th_M$ when $Th_A$ is fired. The load current is constant at 10 A.
:::find
The turn-off time available to $Th_M$ when $Th_A$ is triggered (µs).
:::idea Same thing: the load current is steady, so the capacitor empties in a straight line.
:::step When $Th_A$ fires
the capacitor is across $Th_M$ in reverse; the 10 A load current flows through it
:::step Time for the capacitor voltage to reach zero
$t_c = 10\times10^{-6} \times 50/10$
:::answer
**50 µs.** (25 µs is the $CV/2I$ slip.)
:::more **The same tank with another filling.**

**Wrong turns**
- 25: with a factor ½.
- 100 µs: whole swing.
- ln: an exponential: only with a resistor as load; here the current is constant.

**With a resistive load of 5 Ω instead:** v = −50 + 100(1 − e^(−t/RC)): zero at t = RC ln 2 = 34.7 µs ✓ shorter, since the first current is double (100 V on 5 Ω). Both kinds can be asked, "constant current" or "resistive": look at the load.

**Polarity:** plate at the anode of Th_M negative: reverse biased ✓.

**After 50 µs:** Th_M gets forward voltage again; it must have recovered by then. After 100 µs C is full with the other sign.

**What brings the charge back?** L with a diode when Th_M is fired next: example 5.

**10 µF for 10 A:** generous.
:::remember **Large load current: less time.**
```

## The reapplied dv/dt
<!-- exam: gate -->

Once the capacitor voltage passes zero, the voltage across M turns **forward** and keeps rising at the same straight-line rate, $I_o/C$. A thyristor can be turned on falsely by a fast-rising forward voltage, so this **reapplied dv/dt** must stay below the rating. That puts a second lower limit on C:

$$\frac{dv}{dt} = \frac{I_o}{C} \le \left(\frac{dv}{dt}\right)_{max} \;\Rightarrow\; C \ge \frac{I_o}{(dv/dt)_{max}}$$

```example Worked example 4: smallest capacitor for a dv/dt limit
:::given
A chopper from 100 V with main thyristor $T_M$ at duty ratio 0.8 (much larger than the commutation interval), commutating capacitor $C_1$, output filter $L_0$ and an 8 Ω load; ripple in $L_0$ negligible. The maximum allowable reapplied dv/dt on $T_M$ is 50 V/µs.
:::find
The theoretical minimum $C_1$.
:::idea The capacitor also slows the return of the voltage.
:::step Load current
$V_o = 0.8 \times 100 = 80$ V, $I_o = 80/8 = 10$ A (steady, because of $L_0$)
:::step Rate of rise across $T_M$
$I_o/C_1$
:::step Limit
$C_1 = 10/(50\times10^6)$
:::answer
$C_1 = 0.2$ **µF**.
:::more **A flood gate must not open too quickly,** or the lock behind springs open again.

**Wrong turns**
- 12.5 A (100/8): switch thinking with 100 V.
- 0.8 · 10.
- 50 V/s.

**Why does fast rising voltage fire an SCR?** Its middle junction is a small capacitor: i = C_j dv/dt acts like a gate current ✓ first chapter.

**Turn-off time** with 0.2 µF: 0.2 · 100/10 = 2 µs: far too short! So the dv/dt condition alone is not the real limit: for t_q = 20 µs one needs 2 µF; then dv/dt = 5 V/µs. "Theoretical minimum" in the text says just this.

**At light load** dv/dt is smaller: harmless.

**Snubber** R-C does the same job for ordinary SCRs.

**Units:** A/(V/µs) = µF: 10/50 = 0.2 ✓.
:::remember **dv/dt = I/C.**
```

## Minimum on time and peak thyristor currents
<!-- exam: gate -->

**Minimum on time.** After M is fired, the capacitor needs half an L-C cycle to swing its charge round (stage 1). If A is fired before that, C is not cocked and M will not turn off. So

$$T_{on,min} = \pi\sqrt{LC}$$

**Peak current in M.** During that half cycle M carries the load current **plus** the ringing current. A capacitor charged to $V_s$ ringing with L gives a sine current of peak $V_s/\sqrt{L/C} = V_s\sqrt{C/L}$ (all the capacitor's energy $\tfrac12CV_s^2$ is in the inductor at the peak, $\tfrac12LI_p^2$). So

$$i_{M,max} = I_o + V_s\sqrt{\frac CL}$$

**Peak current in A.** A carries only the load current while C recharges: $i_{A,max} = I_o$.

```formula
$$T_{on,min} = \pi\sqrt{LC} \qquad I_p = V_s\sqrt{\frac CL} \qquad i_{M,max} = I_o + I_p \qquad i_{A,max} = I_o$$
- $\sqrt{L/C}$ is the **characteristic impedance** of the L-C pair.
```

```example Worked example 5: minimum on time of the main thyristor
:::given
A voltage-commutated chopper at 1 kHz drives a dc motor from 250 V. Commutating capacitor 1 µF, ringing inductor 2 mH; load current constant at 10 A.
:::find
The minimum time (µs) for which the SCR M should be on.
:::idea Before the next turn-off the capacitor must have turned its charge round, half a swing.
:::step The capacitor must swing its charge round first
half an L-C cycle
:::step Time
$\pi\sqrt{2\times10^{-3} \times 1\times10^{-6}} = \pi \times 44.7$ µs
:::answer
**140 µs.** (280 µs is the full cycle.)
:::more **A swing must reach the other side before you can use its push.**

**Wrong turns**
- 280: full.
- 70: quarter: C is just empty.
- √LC = 44.7.
- 10 A worked in.

**What happens if M is turned off too early?** The capacitor is not yet ready reversed: the next commutation fails: M conducts on: the motor gets full 250 V: runaway: only the fuse helps.

**Smallest duty:** 0.14 at 1 kHz: output cannot be brought below about 47 V (example 8): so such choppers cannot start a motor softly: the frequency is lowered for starting.

**Shorter?** Smaller L: 0.5 mH: 70 µs; but the ring current doubles: 250√(1/500) = 11.2 A. A compromise.

**In your head:** √(2 × 10⁻⁹) = 44.7 × 10⁻⁶ ✓: √20 = 4.47.
:::remember **t_on,min = π√(LC).**
```

```example Worked example 6: peak currents of the main and auxiliary thyristors
:::given
A voltage-commutated chopper from 200 V at 500 Hz: capacitor 0.1 µF, ringing inductor 1 mH with its diode, maximum load current 10 A.
:::find
The maximum currents through the main (M) and auxiliary (A) thyristors.
:::idea The main SCR carries load and ringing current together.
:::step Ringing peak
$I_p = 200\sqrt{0.1\times10^{-6}/10^{-3}} = 200 \times 0.01 = 2$ A
:::step Main thyristor
$10 + 2 = 12$ A
:::step Auxiliary thyristor
only the load current while C recharges: 10 A
:::answer
$i_{M,max} = 12$ **A** and $i_{A,max} = 10$ **A**.
:::more **On the bridge two streams walk together,** on the side path only one.

**Wrong turns**
- 2 A or 10 A for M.
- 12 A for A too.
- √(L/C) = 100 taken as factor: 20,000: it is an impedance: V/100 = 2 ✓: second way: surge impedance 100 Ω.

**When is M's peak?** A quarter of the ringing after firing: 15.7 µs.

**Design:** ring current should be below the load current; C from t_q, then L from the wished peak: L ≥ C(V/I)²: 0.1 µ · 400 = 40 µH at least for 10 A.

**Turn-off time here:** 0.1 · 200/10 = 2 µs: too small in practice: numbers of a school example.

**A's mean current is tiny:** 10 A for 4 µs of 2000: so it may be a small thyristor.

**The diode in the ring** stops the swing after half a cycle: else the charge would come back.
:::remember **I_M = I + V√(C/L); I_A = I.**
```

```example Worked example 7: peak current with a larger capacitor
:::given
A chopper from 200 V: main thyristor S1, auxiliary S2, commutating capacitor 2 µF, commutating inductor 200 µH, load current 20 A, duty ratio 0.5.
:::find
The peak current through S1.
:::idea A larger C rings harder.
:::step Ringing peak
$200\sqrt{2\times10^{-6}/200\times10^{-6}} = 200 \times 0.1 = 20$ A
:::step Add the load current
$20 + 20$
:::answer
**40 A.** (The duty ratio does not enter.)
:::more **Same bridge, larger second stream.**

**Wrong turns**
- 20 · 0.5.
- C in nF.
- 0.1 · 20.

**Surge impedance:** √(200/2) = 10 Ω: 200/10 = 20 A ✓.

**Compare the last one:** C 20 times, L ⅕: peak √100 = 10 times: 2 → 20 ✓.

**Turn-off time:** 2 · 200/20 = 20 µs. **Ring half cycle:** π · 20 = 62.8 µs.

**A full set of answers** for any such circuit: t_c = CV/I; I_p = V√(C/L); t_on,min = π√(LC); V_o,min; dv/dt = I/C: 10 V/µs. If you can fill this table from the same data, the topic is finished.

**Doubling the peak rating** of S1 just for the commutation: money: the reason why current sources (class E) or later GTOs were welcome.

**di/dt at firing:** V/L = 1 A/µs: fine (limit 50 to 100).
:::remember **I_p = V√(C/L).**
```

## Output voltage with the commutation interval
<!-- exam: gate -->

During stage 4 the load is fed through the capacitor, so the load voltage is $V_s + v_C$. When A fires, $v_C = +V_s$ (in the series-aiding direction), so the load jumps to $2V_s$, then falls in a straight line to 0 as the capacitor recharges from $+V_s$ to $-V_s$. That takes $2t_c = 2CV_s/I_o$ (look again at the second graph).

This triangle adds to the output. Its area is $\tfrac12 \times 2V_s \times 2t_c = 2V_st_c$. So the average output is

$$V_o = \frac{V_sT_{on} + 2V_st_c}{T} = \frac{V_s(T_{on} + 2t_c)}{T}$$

That is why a voltage-commutated chopper can **never** give an output near zero: even with the shortest on time there is $V_s(T_{on,min} + 2t_c)/T$.

```formula
$$V_o = \frac{V_s\,(T_{on} + 2t_c)}{T} \qquad 2t_c = \frac{2CV_s}{I_o}$$
- Peak load voltage $= 2V_s$ (just after A fires).
- Smallest possible output: $V_s(\pi\sqrt{LC} + 2CV_s/I_o)f$.
```

```example Worked example 8: output voltage at the minimum on time
:::given
The chopper of Worked example 5 (250 V, 1 kHz, 1 µF, 2 mH, 10 A), with M on for its minimum time.
:::find
The average output voltage.
:::idea Even at the shortest pulse some voltage gets through, also while the capacitor recharges.
:::step On interval
140 µs at 250 V: area $250 \times 140\times10^{-6} = 35$ mV·s
:::step Commutation interval
$2t_c = 2 \times 10^{-6} \times 250/10 = 50$ µs; the load voltage falls from 500 V to 0: area $\tfrac12 \times 500 \times 50\times10^{-6} = 12.5$ mV·s
:::step Average over 1 ms
$(35 + 12.5)\times10^{-3}/10^{-3}$
:::answer
**47.5 V.** (35 V forgets the commutation interval.)
:::more **A tap that cannot be shut faster than its own spring allows:** a minimum always runs.

**Wrong turns**
- 35.
- 250 · (0.14 + 0.05) = 47.5 ✓ surprisingly the same: since the triangle of height 500 has the same area as a rectangle of 250: short formula.
- Triangle of 250: 41.25.

**Why 500 V at the start?** C (250 V) stands in series with the source.

**General output:** V_o = V_s · D + 2CV_s² f/I: the second part grows at small load: at 5 A: 12.5 → 25 V ✓. So light load raises the voltage.

**Lower minimum:** lower f: at 200 Hz 9.5 V; but then more current ripple.

**The motor feels** spikes of 500 V: its insulation and commutator suffer: a weakness of voltage commutation.

**Units:** 250 V · 190 µs/1000 µs ✓.
:::remember **V_o = V·f·(t_on + 2CV/I).**
```

## Current commutation
<!-- exam: gate -->

In a current-commutated chopper the capacitor is never put straight across the main thyristor. Instead it rings with an inductor through the auxiliary thyristor, and the ring current is then steered **backwards through the main thyristor**:

1. M is on and carries the load current $I_o$. C is charged (to about $V_s$).
2. **Aux is fired.** C rings with L through Aux for **half a cycle**, $\pi\sqrt{LC}$. Its charge is reversed, Aux's current falls to zero and Aux goes off. M is not touched yet.
3. **The second half cycle** has nowhere to go but backwards through M (and a diode). M's current is $I_o - I_p\sin\omega t$, where $\omega = 1/\sqrt{LC}$ and $I_p = V_C\sqrt{C/L}$.
4. As soon as the ring current exceeds $I_o$, M's current is zero and **M turns off**. The extra current flows through the diode, whose small forward drop holds M reverse biased.
5. M stays off-biased while the ring current is above $I_o$, so the turn-off time is the time the sine spends above $I_o$.

```formula
$$\omega = \frac1{\sqrt{LC}} \qquad I_p = V_C\sqrt{\frac CL} \qquad t_c = \frac{\pi - 2\sin^{-1}(I_o/I_p)}{\omega}$$
- Commutation needs $I_p > I_o$ (in practice $I_p \approx 1.5\,I_o$ or more).
- M turns off a little after the first half cycle: at $\pi\sqrt{LC} + \dfrac{\sin^{-1}(I_o/I_p)}{\omega}$ from the firing of Aux.
- Gentle turn-off and no voltage spike on the load: the reasons it is preferred.
```

```example Worked example 9: when the main thyristor turns off
:::given
A current-commutated chopper from 230 V: capacitor 10 µF, inductor 25.28 µH, load current constant at 10 A. $Th_M$ is on; $Th_{AUX}$ is triggered at $t = 0$.
:::find
The interval in which $Th_M$ turns off.
:::idea The ring current first runs the wrong way for it; only in its second half does it eat up the load current.
:::step Ringing
$\sqrt{LC} = \sqrt{25.28\times10^{-6} \times 10\times10^{-6}} = 15.9$ µs; half cycle $= \pi \times 15.9 = 50$ µs
:::step Ring current peak
$I_p = 230\sqrt{10/25.28} = 230 \times 0.629 = 145$ A
:::step First half cycle (0 to 50 µs)
the current goes through $Th_{AUX}$ and reverses the capacitor; $Th_M$ still carries 10 A
:::step Second half cycle
the current flows back through $Th_M$; $Th_M$'s current $10 - 145\sin\omega t'$ reaches zero after $t' = 15.9 \times \sin^{-1}(10/145) = 1.1$ µs
:::answer
At about 51 µs, so **between 50 µs and 75 µs**.
:::more **A boomerang:** first it flies away, only on the return does it hit.

**Wrong turns**
- 0 to 25 µs: "commutation acts at once".
- 25 to 50.
- Exactly 50.

**Turn-off of Th_M:** at 51 µs; then the diode across it carries the rest of the ring current for the time until this falls to 10 A again: 50 − 2 · 1.1 = 47.8 µs: this is the turn-off time offered: large and nearly independent of the load ✓ the strength of this method.

**x = I_p/I_o = 14.5** here: usual designs take 1.5 to 3: 145 A is wasteful: C = 10 µF is far too large.

**What if I_o > I_p?** sin⁻¹ of more than 1: no commutation: chopper "fails to turn off" at overload.

**Formulas:** t_c = [π − 2 sin⁻¹(1/x)]√(LC); C = xI_ot_c/(V(π − 2 sin⁻¹(1/x))).

**The odd 25.28 µH** is chosen to give just 50 µs: sign that times are asked.
:::remember **After T/2 + a bit more.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks thyristor choppers only as basics: why a dc chopper needs **forced** commutation (no natural current zero on dc), the two kinds (voltage and current commutation), and that the circuit turn-off time must exceed the device's $t_q$. The step-up chopper question with "conduction time of the thyristor" (AEGCL 2023) is really a boost ratio question (see *Step-up (boost) chopper*).

```remember
- dc has no current zero: a thyristor chopper needs forced commutation.
- $t_c > t_q$ for successful commutation.
- Current commutation: gentle turn-off, no load voltage spike.
```

### What GATE asks
<!-- exam: gate -->

GATE gives the voltage-commutated chopper with numbers and asks one result:
- turn-off time $CV_s/I_o$ (use the capacitor's own initial voltage);
- smallest $C$ from $t_q$ or from the reapplied dv/dt, $I_o/C$;
- minimum on time $\pi\sqrt{LC}$;
- peak currents $I_o + V_s\sqrt{C/L}$ in M and $I_o$ in A;
- output voltage $V_s(T_{on} + 2t_c)/T$;
- in current commutation, when the main thyristor turns off (just after the first half cycle of the ring).

```remember
- Capacitor with a constant current: a straight line, slope $I/C$.
- L-C ring: half period $\pi\sqrt{LC}$, peak $V\sqrt{C/L}$.
```
