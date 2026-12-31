## Why carry power as DC at all?

Almost the whole world makes and uses AC. Yet the longest links (thousands of kilometres over land) and the long sea cables often carry DC. This looks strange, because we have to convert AC to DC at one end and back again at the other. So DC must be fixing some problem that AC cannot escape. There are two such problems, and both grow with distance.

**Problem 1: reactance limits how much AC power a line can carry.** From the power-angle chapter, the power sent over a line of reactance $X$ is

$$P = \frac{V_1V_2}{X}\sin\delta$$

The line's reactance grows with its length ($X = \omega L \times$ length). Double the length and, for the same $\delta$, you get half the power. You cannot simply push $\delta$ up either, because near 90° the machines at the two ends lose step (stability limit). So a very long AC line can carry less and less. A DC line has no reactance at steady state, because $\omega = 0$ and $X = \omega L = 0$. Only the resistance is left, and there is no angle $\delta$ to worry about.

**Problem 2: capacitance draws a charging current.** Each kilometre of line or cable is a small capacitor between the conductor and earth. With AC, the voltage keeps reversing, so this capacitor is charged and discharged 50 times a second. The current that does this, $I_c = \omega C V$, flows even when the load takes nothing. It heats the conductor and uses up its rating. With DC the capacitor charges once when the line is switched on. After that the voltage does not change, so $I = C\,dV/dt = 0$.

```example Charging current of a long AC cable
A 132 kV, three-phase cable has $\given{C = 0.3\ \mu\text{F/km}}$ per phase. Find the charging current per kilometre, and for a 100 km run.
:::given $V_L = 132$ kV, $C = 0.3\ \mu$F/km, $f = 50$ Hz
:::find $I_c$ per km and for 100 km
:::idea AC must fill and empty the cable 100 times a second; DC fills it once.
:::step Phase voltage
$V_{ph} = 132/\sqrt3 = 76.2$ kV
:::step Charging current per km, $I_c = \omega C V_{ph}$
$314.16 \times 0.3\times10^{-6} \times 76\,200 = 7.18$ A/km
:::step For 100 km
$7.18 \times 100 = 718$ A
:::answer $\ans{I_c \approx 718\ \text{A}}$ for 100 km. A cable of this size may be rated for about this much, so a 100 km AC cable is full of charging current before it delivers anything. As DC, the same cable carries no charging current at all.
:::more **A long rubber hose** that must be blown up and emptied 100 times a second: at some length all breath is used for this.

**Wrong turns**
- 132 kV used: 1244 A.
- Line-to-line C.
- 0.3 µF for the whole length.

**MVAr:** √3 · 132 · 718 = 164 MVAr ✓: 1.64 per km.

**Critical length:** where charging current = rating: 718 A: 100 km ✓; for 220 to 400 kV: 40 to 60 km.

**Help:** reactors at both ends: doubles the length ✓; under the sea in the middle impossible: hence DC.

**At a partial load:** P-current and charging at right angles: at 60 km: 431 A charging: left √(718² − 431²) = 574 A = 80% ✓.

**Overhead lines:** C thirty times smaller: 300 to 800 km.

**Other reasons for DC under water:** two cables instead of three, no skin effect.
:::remember **Long cable → DC.**
```

Think of a long garden hose made of stretchy rubber. If you push water back and forth through it (AC), much of your effort goes into swelling and shrinking the hose walls, and little water comes out of the far end. If you push steadily (DC), the walls swell once and then every bit of push moves water.

The price of DC is the pair of expensive **converter stations**, one at each end. So DC wins only beyond a certain distance, the **break-even distance**, explained below.

## HVDC link

```definition
**HVDC transmission:** AC is converted to DC at the sending end (**rectifier**), sent over a DC line or cable, and converted back to AC at the receiving end (**inverter**). Generation and distribution remain **AC**.
```

![An HVDC link between two AC grids](fig:c-ps17-hvdc)

Because the DC line does not care about frequency or phase angle, the two AC grids at the ends do not need to be in step. They can even run at different frequencies (for example 50 Hz and 60 Hz). Such grids are called **asynchronous**, and an HVDC link is the usual way to join them.

## Why a DC line needs fewer conductors

A line's insulators and air clearances must withstand the **highest** voltage that ever appears, which for AC is the peak. But AC power is worked out with the rms value, which is only $0.707$ of the peak. So AC insulation is built for a voltage the line reaches only for an instant in each half-cycle. DC sits at its peak all the time, so every volt of insulation is used all the time.

![AC insulation is built for the peak but works at rms; DC uses the peak all the time](fig:c-ps17-peak)

Compare one conductor of each kind, with the same insulation (peak $V_{pk}$) and the same current $I$ (set by heating):

| | Working voltage | Power per conductor |
|---|---|---|
| AC (unity pf) | $0.707\,V_{pk}$ | $0.707\,V_{pk}I$ |
| DC | $V_{pk}$ | $V_{pk}I$ |

A three-phase AC line uses **3** conductors and carries $3 \times 0.707\,V_{pk}I = 2.12\,V_{pk}I$. A bipolar DC line uses **2** conductors (one at $+V_{pk}$, one at $-V_{pk}$) and carries $2\,V_{pk}I$. So DC carries about $2/2.12 = 94\%$ of the power with **one third fewer conductors**, lighter towers and a narrower strip of land.

There is one more saving. With DC the current spreads evenly across the conductor, because skin effect needs a changing current. So the whole cross-section is used and the resistance is the plain DC value.

## Break-even distance

Total cost of a link = cost of the end stations + (cost per km of line) × distance.

- **AC:** cheap ends (just transformers and switchgear), but a costly line (3 conductors, bigger towers, and series or shunt compensation every few hundred km).
- **DC:** very costly ends (converters, filters, reactive power sources), but a cheaper line.

Plot both against distance and you get two straight lines. AC starts lower but climbs faster, so they cross. The crossing point is the break-even distance. Beyond it, DC is cheaper.

![Total cost of AC and DC links: the lines cross at the break-even distance](fig:c-ps17-breakeven)

```example Finding the break-even distance
To see the idea with round, made-up figures: an AC link costs $\given{200 + 1.0\,d}$ crore and a DC link costs $\given{600 + 0.5\,d}$ crore, where $d$ is in km. Find the break-even distance.
:::given AC: $200 + 1.0d$; DC: $600 + 0.5d$ (crore, $d$ in km)
:::find $d$ where the costs are equal
:::idea AC: cheap ends, dear line. DC: dear ends, cheap line. At some length they meet.
:::step Set the costs equal
$200 + 1.0d = 600 + 0.5d$
:::step Solve
$0.5d = 400 \Rightarrow d = 800$ km
:::answer $\ans{d = 800\ \text{km}}$. Below it AC is cheaper, above it DC is cheaper.
:::more **Taxi or own car?** One has a price per ride, the other a price per kilometre.

**Wrong turns**
- 800/1.5 = 533: slopes added.
- 400.
- Losses forgotten: they move it to shorter ✓.

**At 800 km:** both 1000 crore ✓.

**1200 km:** 1400 against 1200: DC saves 200.

**Real values:** overhead 600 to 800 km; cable 50 km ✓ MCQ.

**What costs at the ends?** Converter stations: valves, filters, transformers: 400 crore more here. **What is saved per km?** Two conductors instead of three, slimmer towers, narrower path ✓.

**Where DC is used at 0 km:** back-to-back: joins two grids of different frequency or rhythm ✓: India: Vindhyachal, Bhadrawati.

**In India long ones:** Rihand-Dadri, Talcher-Kolar, Biswanath Chariali (Assam)-Agra ±800 kV multi-terminal ✓: worth knowing for APSC.
:::remember **Set both costs equal.**
```

```remember
**Break-even distance:** about **500–800 km** for overhead lines, but only about **30–50 km** for cables, because a cable's huge capacitance makes AC cables hopeless much sooner.
```

## Types of DC links

- **Monopolar:** one conductor (usually at negative polarity, which gives less corona), with the return current through earth or sea. Cheapest, but the earth current can corrode buried pipes and cables.
- **Bipolar:** two conductors, one $+$ and one $-$, with the converters' midpoints earthed. This is the most common. Normally the two currents are equal and nothing flows in the earth. If one pole fails, the other keeps running alone with earth return, so the link still carries half its power.
- **Homopolar:** two conductors of the **same** polarity (usually negative) with earth return. The earth carries the sum of both currents, which is why it is rarely used.
- **Back-to-back:** rectifier and inverter in the same building, with no line at all. It is used only to join two AC grids that are not in step or that run at different frequencies.

## The line-commutated converter (LCC)

The classic HVDC converter is a **six-pulse bridge** of thyristors: six valves connected to the three AC phases. At every instant the bridge connects the DC output to the pair of phases with the largest line voltage. So the output is made of the tops of the six line-voltage waves, one after another, six humps per cycle.

A thyristor turns on only when it is fired, and it turns off by itself when its current falls to zero. If each thyristor is fired as soon as it can conduct ($\alpha = 0$), the output follows the very tops of the line voltages. If firing is **delayed** by an angle $\alpha$, each hump starts later and the output slides down the falling side of each wave, so its average drops.

![Six-pulse bridge output: delaying the firing by α lowers the average DC voltage](fig:c-ps17-bridge)

### Where 1.35 $V_L$ cos α comes from

Each hump lasts $60°$ ($\pi/3$), and during it the output is a line voltage, of peak $\sqrt2 V_L$. Measure the angle $\theta$ from the peak of that line voltage, so it is $\sqrt2V_L\cos\theta$. With no delay the hump runs from $\theta = -30°$ to $+30°$, centred on the peak. A delay of $\alpha$ shifts it to $-30° + \alpha$ to $30° + \alpha$. The average over one hump is

$$V_d = \frac{1}{\pi/3}\int_{-\pi/6+\alpha}^{\pi/6+\alpha} \sqrt2 V_L\cos\theta\,d\theta = \frac{3\sqrt2 V_L}{\pi}\Big[\sin(\tfrac{\pi}{6}+\alpha) - \sin(-\tfrac{\pi}{6}+\alpha)\Big]$$

Using $\sin(A+B) - \sin(-A+B) = 2\cos B\sin A$ with $A = \pi/6$:

$$V_d = \frac{3\sqrt2 V_L}{\pi}\times 2\cos\alpha \times \tfrac12 = \frac{3\sqrt2}{\pi}V_L\cos\alpha = 1.35\,V_L\cos\alpha$$

So the firing angle acts like a volume knob: $\cos\alpha$ sets what fraction of the full $1.35V_L$ comes out.

### Why the voltage drops further under load (overlap)

The AC side has leakage inductance $L_c$ in the converter transformer. When the current has to move from one thyristor to the next, an inductor will not let its current change instantly. So for a short angle $\mu$ (the **overlap angle**) two thyristors conduct together, and the output sits halfway between the two line voltages. A bit of each hump is shaved off.

How much? During one change-over the current in the incoming phase rises from $0$ to $I_d$. The voltage that drives this is $L_c\,di/dt$, so the area lost (in volt-radians) is

$$\int v\,d\theta = \omega L_c \int di = \omega L_c I_d$$

There are 6 such change-overs in each cycle of $2\pi$ radians, so the average lost voltage is $\dfrac{6\,\omega L_cI_d}{2\pi} = \dfrac{3}{\pi}\omega L_c I_d$. Putting it all together:

```formula
**Six-pulse bridge (rectifier):**
$$V_d = 1.35V_L\cos\alpha - \frac{3}{\pi}\omega L_cI_d = 1.35V_L\cos\alpha - \frac{3}{\pi}X_cI_d$$
- $1.35 = 3\sqrt2/\pi$; $V_L$ = rms line voltage on the valve side.
- The drop $\frac{3}{\pi}X_cI_d$ looks like a resistance, but it uses no power. It is lost area under the wave.
- Rectifier: $\alpha$ small (5–20°) → $V_d$ positive.
- Inverter: $\alpha$ beyond 90° → $V_d$ negative.
```

```example DC voltage of a rectifier bridge
A six-pulse rectifier is fed at $\given{V_L = 110\ \text{kV}}$, fires at $\given{\alpha = 15°}$, has commutating reactance $\given{X_c = 5\ \Omega}$ and carries $\given{I_d = 2\ \text{kA}}$. Find the DC output voltage and power.
:::given $V_L = 110$ kV, $\alpha = 15°$, $X_c = 5\ \Omega$, $I_d = 2$ kA
:::find $V_d$ and $P_d$
:::idea The bridge gives 1.35 of the line voltage, less for firing late, less for the overlap.
:::step No-load voltage at this α, $1.35V_L\cos\alpha$
$1.35 \times 110 \times 0.9659 = 143.4$ kV
:::step Overlap drop, $\frac{3}{\pi}X_cI_d$
$0.955 \times 5 \times 2000 = 9549$ V $= 9.55$ kV
:::step DC voltage
$143.4 - 9.55 = 133.9$ kV
:::step DC power
$133.9 \times 2 = 267.8$ MW
:::answer $\ans{V_d \approx 133.9\ \text{kV}, \; P_d \approx 268\ \text{MW}}$
:::more **A gate opened a little late, and a crowd that needs time to change sides.**

**Wrong turns**
- 2.7 · 110 = 297 with line voltage: 1.35 for line, 2.34 for phase ✓.
- Overlap drop 5 · 2 = 10 with other factor: 3/π = 0.955 ✓.
- cos 15 forgotten.

**Overlap angle:** cos(α + μ) = cos α − 2X I/(√2 V_L) = 0.9659 − 0.1286 = 0.837: α + μ = 33.1°: μ = 18° ✓ next part.

**pf** ≈ ½(cos α + cos(α + μ)) = 0.90 ✓: Q about 128 MVAr: half of P: filters and capacitors deliver.

**The drop is no loss** ✓: "commutating resistance" makes no heat.

**12-pulse:** two in series: 268 kV.

**Inverter side:** V_d = 1.35V cos γ − drop, γ at least 15° ✓.

**Line R = 4 Ω:** other end 8 kV lower.

**Control:** rectifier holds the current, inverter the voltage.
:::remember **V_d = 1.35V_L cos α − 3X_cI_d/π.**
```

### The inverter: same bridge, α beyond 90°

For $\alpha$ between $90°$ and $180°$, $\cos\alpha$ is negative, so $V_d$ is negative. The current still flows the same way (thyristors only pass one way), so $P = V_dI_d$ is negative: power flows **from** the DC side **into** the AC grid. The same bridge has become an inverter just by firing it later.

The inverter cannot go all the way to $180°$. After its current stops, a thyristor needs a short time with reverse voltage across it to regain its blocking power. The angle left for this is the **extinction angle** $\gamma = 180° - \alpha - \mu$, and it is kept at about 15–18°. If $\gamma$ is too small, the valve fails to switch off, two valves short the bridge, and the inverter suffers a **commutation failure**. That is why inverters are usually run on **constant extinction angle** control, written as $V_d = 1.35V_L\cos\gamma - \frac{3}{\pi}X_cI_d$.

The other end, the rectifier, usually runs on **constant current** control. Between them, one end sets the voltage and the other sets the current, so the link's power is fully controlled.

### Reversing the power

Thyristors pass current only one way, so $I_d$ can never reverse. To send power the other way, each end changes its firing angle: the old rectifier goes beyond 90° and the old inverter comes below 90°. This flips the **polarity of the DC voltage**, while the current keeps its direction.

![To reverse power, the DC voltage polarity flips; the current keeps its direction](fig:c-ps17-reversal)

```watchout
To reverse power on an LCC link, you reverse the **voltage**, not the current. Many students write "reverse the current", which is impossible with thyristors. (Newer voltage-source converters do the opposite: they keep the voltage polarity and reverse the current.)
```

## Why converters need reactive power

On the AC side, each phase current is a block that starts at the firing instant. Delaying firing by $\alpha$ delays the current by about $\alpha$ behind its voltage. Overlap delays it a little more. A current that lags its voltage means the converter draws **lagging reactive power**, just like an inductive load, and the power factor is about

$$\cos\phi \approx \cos\left(\alpha + \tfrac{\mu}{2}\right)$$

With typical angles the power factor is around 0.85–0.9, so $Q = P\tan\phi$ is about **50–60 % of the DC power**. This is true at both ends, inverter included. So both stations need capacitor banks (often part of the filters) or other reactive power sources, and both need a reasonably strong AC grid behind them.

## Harmonics, and why 12 pulses are better

The smoothing reactor on the DC side keeps $I_d$ almost constant, so the converter behaves as a **current source**. Each AC phase current is then a flat-topped block, on for $120°$ in each half-cycle, instead of a sine wave.

Breaking that block into sine waves (Fourier) gives the fundamental plus harmonics of order $6n \pm 1$, that is the 5th, 7th, 11th, 13th and so on, each about $1/h$ of the fundamental. So the 5th is about 20 % and the 7th about 14 %. The 3rd and other even harmonics are missing because of the block's symmetry and its $120°$ width.

On the DC side, the voltage has six humps per cycle, so its ripple has harmonics at $6n$ times the supply frequency: 300 Hz, 600 Hz and so on for a 50 Hz grid.

A **12-pulse** converter uses two six-pulse bridges in series on the DC side. One is fed through a star-star transformer and the other through a star-delta transformer, which shifts its voltages by $30°$. Seen from the AC grid, the 5th and 7th harmonic currents of the two bridges come out exactly opposite and cancel. The 11th and 13th come out in step and remain. So the AC side now has only $12n \pm 1$ (11th, 13th, 23rd, 25th...), and these are smaller and easier to filter. The current waveform looks like a staircase that hugs a sine wave.

![A six-pulse block current against the 12-pulse staircase, which is much closer to a sine wave](fig:c-ps17-harmonics)

```remember
- LCC = **current-source** converter: a large smoothing reactor keeps $I_d$ steady.
- **DC side:** voltage harmonics of order $6n$ (300, 600 Hz on a 50 Hz grid).
- **AC side:** current harmonics of order $6n \pm 1$ (5th, 7th, 11th, 13th...).
- **12-pulse** (Y–Y and Y–Δ bridges): cancels the 5th and 7th, leaving $12n \pm 1$.
- Rectifier usually on **constant current**, inverter on **constant extinction angle**.
```

## Why DC is hard to switch off

An AC breaker waits for the natural current zero that comes every half-cycle; the arc dies there and the breaker only has to stop it from striking again (see the circuit breakers chapter). A DC current never passes through zero. So a DC breaker must force the current to zero itself, for example by switching in a resonant circuit that drives a reverse current through the arc, and it must then soak up all the energy stored in the line inductance. This makes DC breakers large and costly. In an LCC link, a DC fault is usually cleared by the converters themselves: the rectifier is pushed into inverter mode, which drives the DC voltage negative and brings the current down quickly.

## Advantages and disadvantages in one place

```remember
**Advantages:**
- No reactance, so **no stability limit** on distance; can link **asynchronous** grids.
- No charging current, no skin effect, fewer conductors → **cheaper line and lower losses** over long distances.
- Long submarine and underground cables become possible.
- Fast, exact control of power flow; does not add to the fault level of the AC grids it joins.
**Disadvantages:**
- **Costly converter stations.**
- Converters **draw reactive power** (50–60 % of the DC power) and make **harmonics** (filters needed at both ends).
- DC circuit breaking is difficult (no current zero).
- **Break-even distance:** about 500–800 km overhead, 30–50 km for cables.
```

## FACTS: steering an AC line instead

Not every long line can be replaced by DC. **Flexible AC transmission systems (FACTS)** use power electronics to make an ordinary AC line behave better. The easiest way to understand all of them is through the same power equation:

$$P = \frac{V_1V_2}{X}\sin\delta$$

Each FACTS device grips one of the quantities in it.

- **TCSC (thyristor-controlled series capacitor):** a capacitor in series with the line cancels part of the line's inductive reactance, so $X$ falls and $P$ rises for the same $\delta$. Because it is thyristor-controlled, the amount of cancelling can be changed quickly.
- **SVC (static var compensator) and STATCOM:** connected in shunt at a bus, they supply or absorb reactive power to **hold the voltage** $V$ steady. A steady $V$ keeps $P$ up and stops voltage collapse. An SVC does this with thyristor-switched capacitors and reactors; a STATCOM uses a voltage-source converter and can still give its full current when the voltage is low.
- **UPFC (unified power flow controller):** a series part and a shunt part joined back to back, so it can change $V$, $X$ and $\delta$ (in effect) together. It is the most flexible, and the most costly.

```example How much more power a series capacitor gives
A line has $\given{X = 0.5\ \text{pu}}$, with $\given{V_1 = V_2 = 1\ \text{pu}}$ and $\given{\delta = 30°}$. A TCSC cancels 40 % of the reactance. Find the power before and after.
:::given $X = 0.5$ pu, $V_1 = V_2 = 1$ pu, $\delta = 30°$, 40 % compensation
:::find $P$ before and after
:::idea Take away part of X, and the same angle carries more.
:::step Before, $P = \frac{V_1V_2}{X}\sin\delta$
$\frac{1 \times 1}{0.5} \times 0.5 = 1.0$ pu
:::step New reactance
$X' = 0.5 \times (1 - 0.4) = 0.3$ pu
:::step After
$\frac{1}{0.3} \times 0.5 = 1.67$ pu
:::answer $\ans{P: 1.0 \to 1.67\ \text{pu}}$ at the same angle, so the line carries two-thirds more power with the same stability margin.
:::more **A road made shorter by a tunnel:** same steps, sooner there.

**Wrong turns**
- 1.4: + 40%.
- 0.2 pu: 40% left ✓.
- sin 30 changed.

**For the same 1.0 pu:** sin δ = 0.3: 17.5° ✓: other use: more stability instead of more power.

**P_max:** 2 → 3.33.

**Series against shunt**

| | does | best place |
|---|---|---|
| series C | cuts X: power, stability | long lines |
| shunt C | lifts voltage | load centre |
| shunt L | lowers voltage at night | line ends |

✓.

**Danger:** resonance below 50 Hz: f = 50√0.4 = 31.6 Hz ✓: with the turbine shaft: SSR: Mohave 1970: broken shaft. TCSC damps it ✓.

**In a fault:** bypass gap or varistor protects the capacitor.

**Usual degree** 30 to 70%; 100% never.

**UPFC:** changes V, X and δ all at once ✓.
:::remember **P ∝ 1/X: ÷ 0.6.**
```

```remember
**FACTS:** SVC and STATCOM (**shunt**, hold voltage), TCSC (**series**, cut $X$), UPFC (**both**). See the AC controllers and SVC chapter for details.
```

## How the exam asks it

```remember
- HVDC: no reactance limit, no charging current, no skin effect, fewer conductors, can link grids of **different frequencies** (asynchronous).
- $V_d = 1.35V_L\cos\alpha - \frac{3}{\pi}X_cI_d$; rectifier $\alpha < 90°$, inverter $\alpha > 90°$.
- Power reversal on an LCC link: reverse the **voltage polarity**, the current keeps its direction.
- Converters are costly, make **harmonics** ($6n \pm 1$ on the AC side, $6n$ on the DC side) and need **reactive power** (filters and capacitors at both ends).
- Break-even distance: about 500 to 800 km overhead, about 30 to 50 km for cables.
- Monopolar (earth return), bipolar (most common), homopolar.
- FACTS: SVC and STATCOM (shunt), TCSC (series), UPFC (both).
```

**Typical GATE-style question:** *"HVDC transmission is preferred over HVAC mainly for…"* **Long distances, submarine cables and linking asynchronous grids.**
