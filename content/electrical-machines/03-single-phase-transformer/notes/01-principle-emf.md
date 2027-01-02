## What a transformer is for

Power is generated at about 11 to 25 kV, sent over long lines at 132, 220 or 400 kV, and used in homes at 230 V. Why change it so many times? Because power $P = VI$. For the same power, a **higher voltage** means a **smaller current**, and a smaller current means much less $I^2R$ loss in the line (double the voltage, half the current, one quarter of the loss). So we step the voltage **up** for sending and **down** for using. The machine that does this is the **transformer**.

```definition
**Transformer:** a **static** machine (no moving parts) that transfers AC power from one circuit to another by **mutual induction**, at the **same frequency**, usually changing the voltage up or down.
```

Chapter 1 ("The transformer: principle", "EMF equation", "Core losses", "The ideal transformer") already built the idea in full. This lesson first **recaps** it in a few pictures, so that this chapter stands on its own. Then it goes on to the one new idea that the rest of the chapter leans on: **the core flux is fixed by V/f**, and what happens when the voltage or the frequency changes.

## What it is made of

![Core-type and shell-type transformers: the laminated iron core, the two windings, and the path of the flux](fig:em3-construction)

A transformer has just three main parts:

1. **The core.** A closed path of iron for the flux. It is built from thin sheets called **laminations** (about 0.35 to 0.5 mm thick), insulated from each other by varnish or oxide. The sheets are made of **cold-rolled grain-oriented (CRGO) silicon steel**.
   - Silicon steel has a thin hysteresis loop → low **hysteresis** loss.
   - Thin insulated sheets break up the paths of eddy currents → low **eddy-current** loss.
2. **The primary winding** ($N_1$ turns): connected to the supply.
3. **The secondary winding** ($N_2$ turns): connected to the load.

The two windings are **not connected electrically**. The only link between them is the **magnetic flux** in the core. Think of two people on opposite banks of a river who never touch, but pass work across with a rope on a pulley: the rope (the flux) carries the work from one side to the other.

### Core type and shell type
<!-- gate: skip -->

Look at the figure.

- **Core type (a):** the windings surround the core. The core is a simple rectangle with one window; the windings are placed on the two side limbs (in practice half of each winding sits on each limb, LV inside, HV outside, to cut leakage). Simple to build and easy to repair. Used for **high voltage** transformers.
- **Shell type (b):** the core surrounds the windings. Both windings sit on the **central** limb; the flux splits and returns through the two outer limbs, so each outer limb carries half the flux (and can be half as wide). Better mechanical strength and less leakage. Used for **low voltage, high current** transformers.

```remember
- Core: **laminated CRGO silicon steel**. Silicon → less hysteresis loss. Laminations → less eddy-current loss.
- **Core type:** windings surround the core; one magnetic path. **Shell type:** core surrounds the windings; two parallel magnetic paths, central limb twice as wide.
- The **LV winding is placed next to the core** (inside) and the HV winding outside it, because the LV winding needs less insulation from the earthed core.
```

### Why ratings are in kVA, not kW

What limits a transformer is **heat**. The losses that heat it are the **copper loss** (it depends on the **current**, as $I^2R$) and the **iron loss** (it depends on the **voltage**, which fixes the flux). Neither depends on the power factor of the load. A load of 100 A at 0.5 pf heats the windings exactly as much as 100 A at unity pf, even though it gets only half the useful power. So the safe limit is set by **volts × amps**, i.e. **VA**, whatever the power factor. That is why a transformer is rated in **kVA** (or MVA), not in kW. The power factor is decided by the customer's load, not by the transformer.

### Other parts you may be asked about
<!-- gate: skip -->

- **Transformer oil:** cools the windings (carries heat to the tank walls and radiators) and insulates them.
- **Conservator:** a small drum on top of the tank. The oil expands and contracts with temperature; the conservator takes up the change so the main tank stays full.
- **Breather:** connected to the conservator. Air entering it passes through **silica gel**, which removes moisture, so the oil stays dry.
- **Buchholz relay:** a gas-actuated relay in the pipe between the tank and the conservator. A slow internal fault produces gas, which collects in it and gives an **alarm**; a severe fault gives a surge of oil that **trips** the breaker. Used only on oil-filled transformers with a conservator (usually above about 500 kVA).

## How it works

Here is the whole working of a transformer as one chain of cause and effect. Read the boxes on the right of the picture from top to bottom.

![How a transformer works: the supply drives a small current, the current makes a flux in the core, and the same flux induces an emf in every turn of both windings](fig:em3-working-chain)

1. The AC supply drives a small current through the primary.
2. This current sets up an **alternating flux** $\phi = \phi_m\sin\omega t$ in the core. ($\phi$ = flux at any instant, in weber, Wb; $\phi_m$ = its **peak** value; $\omega = 2\pi f$, with $f$ the supply frequency in Hz. Chapter 1 writes the peak as $\Phi_m$; it is the same thing.)
3. The core guides almost all this flux through **both** windings. This is the **mutual flux**.
4. A changing flux induces an emf in every turn it links (Faraday's law): $e = -\dfrac{d\phi}{dt}$ per turn.
5. Every turn, on either winding, links the **same** flux, so every turn gets the **same voltage**. The winding with more turns simply adds up more of these equal turn-voltages, like a taller stack of identical cells in series.

```remember
- A transformer works **only on AC**. On **DC** the flux is constant, $d\phi/dt = 0$, so no emf is induced. With no back emf, only the small winding resistance limits the primary current, and the winding **burns**. Never connect a transformer to DC.
- The frequency of the secondary is the **same** as the primary. A transformer cannot change frequency (the same flux wave drives both windings).
- The induced emf **lags the flux by 90°**. With $\phi = \phi_m\sin\omega t$: $e = -N\omega\phi_m\cos\omega t = N\omega\phi_m\sin(\omega t - 90°)$.
```

## The EMF equation, step by step

Chapter 1 ("EMF equation") derives this in full. Here is the short version, so you can rebuild it in an exam in thirty seconds. Take one turn. The flux is $\phi = \phi_m\sin\omega t$.

1. The emf per turn is $-\dfrac{d\phi}{dt} = -\omega\phi_m\cos\omega t$.
2. Its **peak** value is $\omega\phi_m = 2\pi f\phi_m$.
3. For a sine wave, rms = peak ÷ $\sqrt2$. So rms emf per turn $= \dfrac{2\pi f\phi_m}{\sqrt2}$.
4. $\dfrac{2\pi}{\sqrt2} = \dfrac{6.2832}{1.4142} = 4.44$. So rms emf per turn $= 4.44f\phi_m$.
5. A winding of $N$ turns has $N$ such turns in series. Multiply by $N$.

```formula
$$E_1 = 4.44\,f\,N_1\,\phi_m\qquad E_2 = 4.44\,f\,N_2\,\phi_m\qquad \phi_m = B_m A_i$$
$f$ = frequency (Hz); $\phi_m$ = **peak** core flux (Wb); $B_m$ = peak flux density (T, i.e. Wb/m²); $A_i$ = net iron area (m²).
```

(Where does 4.44 come from in plain words? $4.44 = 4 \times 1.11$: the average emf per turn is $4f\phi_m$, and the rms of a sine wave is 1.11 times its average, the **form factor**. We will meet the "average" idea again below, because it is the key to the V/f rule.)

```example Worked example 1: number of turns
A $\given{230\ \text{V}}$, $\given{50\ \text{Hz}}$ primary is wound on a core of net area $\given{0.01\ \text{m}^2}$. The peak flux density is to be $\given{1.2\ \text{T}}$. How many turns are needed?
:::given $E_1 = 230$ V, $f = 50$ Hz, $A_i = 0.01$ m², $B_m = 1.2$ T
:::find $N_1$
:::idea Flux the iron can bear → volts per turn → turns.
:::step Peak flux. $\fx{\phi_m = B_mA_i}$
$1.2 \times 0.01 = 0.012$ Wb
:::step Volts per turn. $\fx{4.44f\phi_m}$
$4.44 \times 50 = 222$
$222 \times 0.012 = 2.664$ V per turn
:::step Turns. $\fx{N_1 = E_1/(4.44f\phi_m)}$
$230 \div 2.664 = 86.3$
:::answer $\ans{N_1 \approx 87\ \text{turns}}$. Round **up**: more turns means less flux for the same voltage, so the flux density stays within 1.2 T.
:::more **Each turn is a small cell of 2.66 V;** 87 of them in a row stand against the mains.

**Wrong turns**
- 86: rounding down: B = 1.204 T: slightly over.
- Peak voltage 325 in the formula: 4.44 already turns peak to rms.
- 2πf instead of 4.44f: 61 turns: B = 1.7 T.
- Gross area instead of net area (stacking factor 0.95).

**What if the core were twice as big?** 43 turns: less copper, more iron: the designer's choice.

**Large transformer:** 400 kV with 200 V per turn; small charger: 0.2 V per turn at 50 Hz: hundreds of turns; at 100 kHz only a few: why phone chargers got so small.

**Where does 4.44 come from?** 2π/√2: the peak of the emf is ωNφ_m, divided by √2.

**Secondary for 23 V:** 8.7 turns: 9: ratio not exact: small transformers never are.

**Square wave supply:** 4 in place of 4.44.
:::remember **Round turns up: less flux.**
```

## The transformation ratio

Divide $E_2$ by $E_1$. Everything cancels except the turns:

$$\frac{E_2}{E_1} = \frac{4.44\,f\,N_2\,\phi_m}{4.44\,f\,N_1\,\phi_m} = \frac{N_2}{N_1}$$

For the current ratio, use the fact that an ideal transformer passes the power straight through: power in = power out, $V_1I_1 = V_2I_2$. So $I_2/I_1 = V_1/V_2 = N_1/N_2$. (Chapter 1 gets the same answer from the ampere-turn balance $N_1I_1 = N_2I_2$.)

```formula
$$\frac{E_2}{E_1} = \frac{N_2}{N_1} = K\qquad(\text{voltage ratio = turns ratio})$$
$$\frac{I_2}{I_1} = \frac{N_1}{N_2} = \frac{1}{K}\qquad(\text{current ratio is the inverse})$$
$K$ = **transformation ratio**, secondary turns ÷ primary turns. (Some books use $a = N_1/N_2 = 1/K$; read which one a question means.)
```

```remember
- $K > 1$: **step-up** ($N_2 > N_1$). $K < 1$: **step-down**.
- The winding with **more turns** has **higher voltage** and **lower current**, so it uses **thinner** wire. The LV winding uses thick wire.
- **Volts per turn** is the same for both windings.
- The **ampere-turns** of the two windings balance: $N_1I_1 = N_2I_2$ (ideal).
```

```example Worked example 2: currents in a step-down transformer
A $\given{10\ \text{kVA}}$, $\given{2200/220\ \text{V}}$ transformer is at full load. Find the full-load currents and the turns ratio.
:::given $S = 10{,}000$ VA, $V_1 = 2200$ V, $V_2 = 220$ V
:::find $I_1$, $I_2$, $N_1/N_2$
:::idea The kVA are the same on both sides. High voltage, little current.
:::step HV current. $\fx{I_1 = S/V_1}$
$10{,}000 \div 2200 = 4.55$ A
:::step LV current. $\fx{I_2 = S/V_2}$
$10{,}000 \div 220 = 45.5$ A
:::step Turns ratio. $\fx{N_1/N_2 = V_1/V_2}$
$2200 \div 220 = 10$
:::answer $\ans{I_1 = 4.55\ \text{A},\ I_2 = 45.5\ \text{A},\ N_1:N_2 = 10:1}$. Ten times the voltage, one tenth the current. Sense check: $2200 \times 4.55 \approx 220 \times 45.5 \approx 10{,}000$ VA ✓.
:::more **A lever:** long arm, small force; short arm, great force: the work is the same.

**Wrong turns**
- 10 kVA × pf: the pf does not enter: rating in kVA.
- 45.5 A on the high side.
- N₁/N₂ = I₁/I₂: upside down.

**Why kVA and not kW?** Heat depends on current (copper) and voltage (iron), not on the angle between them.

**Wire thickness:** LV conductor has ten times the area, HV ten times the turns: copper volume equal in both ✓.

**Ampere-turns balance:** 4.55 × 10N = 45.5 × N ✓: this is the real law; the currents follow from it.

**Load for full current:** 220/45.5 = 4.84 Ω; seen from the HV side 484 Ω.

**Three-phase:** divide by √3V_L.

**At half load:** 2.27 and 22.7 A, voltage the same.

**Head rule:** LV side at 230 V: 4.35 A per kVA.
:::remember **I = S/V on each side.**
```

## Voltage and frequency: keep V/f constant

This is the new idea of this lesson, and it answers a whole family of exam questions. Turn the emf equation round:

$$\phi_m = \frac{E_1}{4.44\,f\,N_1} \approx \frac{V_1}{4.44\,f\,N_1}$$

(In a real transformer the supply voltage $V_1$ is almost equal to $E_1$: the drop inside the primary winding is only 1 to 2 %.) The turns $N_1$ are fixed when the transformer is built. So **the peak flux depends only on the ratio V/f**.

### Why the flux depends on V/f: the "area" picture

The formula is correct, but it does not show **why**. Here is the reason in plain words.

Faraday's law, turned round, says $\dfrac{d\phi}{dt} = \dfrac{v}{N}$. In words: **the voltage decides how fast the flux changes**. The voltage is like the rate at which a tap fills a tank. How much water ends up in the tank depends on **rate × time**. In the same way, how far the flux moves depends on **voltage × time**, which is the **area under the voltage curve**:

$$\text{change of flux} = \frac{1}{N}\times(\text{area under the } v\text{–}t \text{ curve})$$

Now follow one half cycle, when the voltage is positive. During it the flux climbs from $-\phi_m$ to $+\phi_m$, a change of $2\phi_m$.

![The area under one half cycle of voltage sets the flux swing. At half the frequency the half cycle lasts twice as long, so the same voltage gives twice the area and twice the flux; halving the voltage too brings the area back](fig:em3-vf-area)

- **(a) Normal: 230 V at 50 Hz.** A half cycle lasts 10 ms. The area under it gives the normal swing $\pm\phi_m$.
- **(b) 230 V at 25 Hz.** The peak voltage is the same, but each half cycle now lasts **20 ms**. The voltage keeps "pouring" flux in for twice as long, so the area doubles and the **flux doubles**.
- **(c) 115 V at 25 Hz.** Half the height, twice the length: the area is back to normal, and so is the flux.

So **V sets the rate, 1/f sets the time, and the flux is rate × time**. That is the whole meaning of "$\phi_m$ is proportional to $V/f$".

We can even get the 4.44 from this picture. The area under one half cycle of a sine wave of peak $V_m$ is $\dfrac{2V_m}{\omega}$ (a standard integral: $\int_0^{\pi/\omega}V_m\sin\omega t\,dt = \dfrac{2V_m}{\omega}$). So:

1. $2\phi_m = \dfrac{1}{N}\cdot\dfrac{2V_m}{\omega}$, which gives $\phi_m = \dfrac{V_m}{N\omega} = \dfrac{V_m}{2\pi fN}$.
2. Put $V_m = \sqrt2\,V$ (rms $V$): $\phi_m = \dfrac{\sqrt2\,V}{2\pi fN}$.
3. Turn it round: $V = \dfrac{2\pi}{\sqrt2}fN\phi_m = 4.44fN\phi_m$. The same equation, from the area picture.

```formula
$$\phi_m = \frac{V}{4.44\,f\,N}\qquad\Rightarrow\qquad \phi_m \text{ and } B_m \text{ are proportional to } \frac{V}{f}$$
The flux is fixed by the **supply** (its voltage and frequency) and by the turns. Not by the load, and not by the core material.
```

### What the core material decides: how much current

If the supply fixes the flux, what does the iron decide? It decides **how much magnetising current** is needed to make that flux. A transformer is designed so that, at rated V and f, the peak flux density (about 1.5 to 1.7 T for CRGO steel) sits **just below the knee** of the magnetisation curve. There the iron is still easy to magnetise.

![The magnetisation curve: at normal V/f the peak flux is just below the knee; 20 % more V/f pushes it into saturation, where the current needed grows much faster than the flux](fig:em3-vf-saturation)

Push V/f up by 20 % and the flux must rise by 20 %. But above the knee the curve is nearly flat: each extra bit of flux needs a big extra bit of current. So the **peak magnetising current may double or more**, it becomes very peaky (lesson 2), and the core heats up. This is why **V/f is the number to watch**, not V alone.

### Changing the voltage or the frequency: the full table

Now we can predict every case, one step at a time. First find what happens to $B_m$ (from V/f). Then use the core-loss laws of Chapter 1 ("Core losses"):

- hysteresis loss $P_h \propto f\,B_m^{1.6}$ (energy lost per cycle, times cycles per second);
- eddy-current loss $P_e \propto f^2B_m^2$ (the eddy voltage goes as $fB_m$, and the loss as voltage squared).

Put $B_m \propto V/f$ into the eddy law: $P_e \propto f^2\cdot\dfrac{V^2}{f^2} = V^2$. The frequency cancels! **Eddy loss depends only on the voltage.**

```formula
| What changes | $B_m$ | Magnetising current | Hysteresis loss $P_h$ | Eddy loss $P_e$ |
|---|---|---|---|---|
| $V$ and $f$ change together (V/f constant) | same | about the same | $\propto f$ | $\propto f^2$ |
| $f$ lowered, $V$ fixed | **rises** ($\propto 1/f$) | rises sharply (saturation) | rises ($\propto f^{-0.6}$) | **unchanged** ($\propto V^2$) |
| $f$ raised, $V$ fixed | falls | falls | falls | unchanged |
| $V$ raised, $f$ fixed | rises ($\propto V$) | rises sharply | $\propto V^{1.6}$ | $\propto V^2$ |

$$P_h \propto f B_m^{1.6}\qquad P_e \propto f^2 B_m^2\qquad B_m \propto V/f$$
```

Where does $f^{-0.6}$ come from? With $V$ fixed, $B_m \propto 1/f$, so $P_h \propto f\cdot(1/f)^{1.6} = f^{1-1.6} = f^{-0.6}$. Lower the frequency and the hysteresis loss **rises**, because the much larger $B_m$ outweighs the fewer cycles per second.

```watchout
- **Lower frequency at the same voltage increases the flux.** A 60 Hz transformer on a 50 Hz supply at full voltage runs at 20 % more flux. The other way round (a 50 Hz transformer on 60 Hz) is safe for the core.
- "Higher frequency means more core loss" is true only when V/f is kept constant. At fixed voltage, higher frequency means **less** flux and **less** hysteresis loss, with eddy loss unchanged.
```

```example Worked example 3: running at half frequency
The LV winding of a $\given{400/230\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer is to be fed at $\given{25\ \text{Hz}}$. What voltage should be applied to keep the magnetising current the same?
:::given $V_1 = 230$ V at $f_1 = 50$ Hz, $f_2 = 25$ Hz
:::find $V_2$ for the same flux
:::idea At half the frequency the voltage has twice the time to build up flux. So half the voltage is enough.
:::step Same magnetising current needs the same flux, so keep $V/f$ the same. $\fx{V_2 = V_1 \times f_2/f_1}$
$25 \div 50 = 0.5$
$230 \times 0.5 = 115$ V
:::answer $\ans{115\ \text{V}}$. This is case (c) of the area picture: half the height, twice the length.
:::more **Filling a glass from a tap:** twice the time, half the flow: the same water.

**Wrong turns**
- 230: flux doubles: huge current, burnt winding.
- 460: turned round.
- 400 V side taken: 200 V: that is right for **that** side.

**What power can it carry at 25 Hz?** Current limit is the same, voltage half: 50% kVA.

**Iron loss at the same B:** hysteresis half, eddy a quarter: cooler.

**At 100 Hz** 460 V would be allowed by the flux (insulation permitting): double the kVA: aircraft use 400 Hz: small and light.

**V/f constant** is the same rule as for speed control of induction motors ✓.

**DC:** f = 0: V = 0 allowed: a transformer on dc has only its winding resistance: it burns.

**At 230 V, 25 Hz** B = 2 × 1.2 = 2.4 T: not possible: the current rises until the resistance takes the voltage.
:::remember **Same flux = same V/f.**
```

```example Worked example 4: exciting from the other side
A $\given{400/200\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer is to be excited at $\given{30\ \text{Hz}}$ from its $\given{200\ \text{V}}$ side. For the same exciting current as normal, what voltage should be applied?
:::given 200 V side rated at 50 Hz; new $f = 30$ Hz
:::find applied voltage
:::idea Each winding has its own volts per hertz. Take the rating of the side that is fed.
:::step Use the rating of the side that is being fed: 200 V at 50 Hz. Its V/f is
$200 \div 50 = 4$ V per Hz
:::step Same flux, same exciting current: keep 4 V per Hz at the new frequency. $\fx{V = 4 \times 30}$
$4 \times 30 = 120$ V
:::answer $\ans{120\ \text{V}}$. Trap: using the 400 V rating of the other side (that gives 240 V and twice the normal flux in the core).
:::more **Each door has its own key:** the 200 V winding asks for its own volts per hertz.

**Wrong turns**
- 240.
- 200 × 50/30 = 333.
- 60 V: ½ of 120: ratio used without need.

**The exciting current from this side** is twice that from the 400 V side in amperes, the same in ampere-turns: "same exciting current as normal" means normal for this side.

**The other side then shows** 240 V.

**In per unit:** V = 0.6 pu, f = 0.6 pu: flux 1 pu ✓: with pu numbers one cannot take the wrong side: a good habit.

**In motor drives** with an output transformer the same: at 5 Hz only 10%: the boost at low speed threatens to saturate it.

**GATE style:** often with "for the same flux density, the voltage at 40 Hz?" one line of head arithmetic.

**Small correction:** the drop at the winding resistance is ignored.
:::remember **V/f of the fed side.**
```

```example Worked example 5: a 60 Hz transformer on a 50 Hz supply
A transformer designed for $\given{60\ \text{Hz}}$ works at $B_m = \given{1.4\ \text{T}}$ at rated voltage. It is connected to a $\given{50\ \text{Hz}}$ supply at the same voltage. Find the new peak flux density.
:::given $B_{m1} = 1.4$ T at 60 Hz; same $V$; new $f = 50$ Hz
:::find $B_{m2}$
:::idea Fewer cycles: each half cycle lasts longer and the flux climbs higher.
:::step $B_m$ goes as $V/f$; $V$ is the same, so $B_m$ goes as $1/f$. Ratio of the frequencies:
$60 \div 50 = 1.2$
:::step $\fx{B_{m2} = B_{m1} \times 1.2}$
$1.4 \times 1.2 = 1.68$ T
:::answer $\ans{B_m \approx 1.68\ \text{T}}$, a 20 % rise, past the knee of CRGO steel. The magnetising current and the core heating rise a lot. To run it safely, the voltage must be cut to $50/60$ of rated.
:::more **A guest from America in India:** the plug fits, but the rhythm is slower.

**Wrong turns**
- 1.17: ratio turned.
- "Same voltage, same flux".
- Voltage to be raised.

**Allowed voltage:** 83%: 230 → 192 V.

**The other way** (50 Hz unit on 60 Hz): flux 83%: safe; iron loss a bit less; reactance 20% more: regulation worse; kVA the same at the same voltage.

**Current effects:** magnetising current may grow five to ten times, as the curve is flat: noise, heat, third harmonic.

**Motors too:** a 60 Hz motor on 50 Hz: runs at 5/6 speed, flux 120%: overheats unless the voltage is cut.

**Modern devices** with switching power supplies do not care: they rectify first.

**How do we see it in the data sheet?** "50/60 Hz" means designed for 50.
:::remember **60 Hz unit on 50 Hz: 20 % more flux, saturates.**
```

```example Worked example 6: core loss at a new frequency
At $\given{230\ \text{V}}$, $\given{50\ \text{Hz}}$ a transformer has hysteresis loss $\given{200\ \text{W}}$ and eddy loss $\given{100\ \text{W}}$. Find the core loss at $\given{230\ \text{V}}$, $\given{60\ \text{Hz}}$ (Steinmetz exponent 1.6).
:::given $P_h = 200$ W, $P_e = 100$ W at 50 Hz; $V$ unchanged; new $f = 60$ Hz
:::find new $P_h + P_e$
:::idea Eddy loss only asks for the voltage. Hysteresis goes down, as higher frequency means less flux.
:::step Eddy loss depends on $V$ only, and $V$ is unchanged.
$P_e = 100$ W
:::step Hysteresis: $P_h$ goes as $f^{-0.6}$ at fixed $V$. Frequency ratio:
$60 \div 50 = 1.2$
:::step $1.2^{0.6}$ by logs: $\ln 1.2 = 0.182$
$0.6 \times 0.182 = 0.109$
$e^{0.109} = 1.116$
:::step $f^{-0.6}$ means divide by it. $\fx{P_h = 200 \div 1.116}$
$200 \div 1.116 = 179$ W
:::step Add the two.
$179 + 100 = 279$ W
:::answer $\ans{\text{about } 279\ \text{W}}$ (it was 300 W). Sense check: at fixed voltage a higher frequency means less flux, so the core loss should fall a little, not rise ✓.
:::more **Two workers in the iron:** one minds only the voltage, the other also the time.

**Wrong turns**
- P_h ∝ f: at constant **flux**: 240.
- P_e ∝ f²: 144: total 384: that would be with V/f constant (276 V).
- 1.2^1.6.

**Formulas at given V:** P_e ∝ V²; P_h ∝ V^1.6·f^(−0.6).

**Exponent 2 instead of 1.6:** P_h ∝ V²/f: 167: total 267.

**To separate them in a test:** keep V/f constant, change f: P/f = a + bf: straight line ✓ as in the dc machine.

**At 253 V, 50 Hz** (+10%): P_e 121, P_h 233: 354: +18%.

**Why does the eddy loss not care for f?** The eddy emf is a copy of the voltage per turn ✓.

**Practical:** higher harmonics in the voltage raise the losses only a little; harmonics in the **current** hurt the copper (skin effect).
:::remember **Fixed V: P_e same, P_h ∝ f^−0.6.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Transformer: static, AC only, **same frequency**, works by **mutual induction**.
- Core: laminated CRGO silicon steel (silicon → less hysteresis; laminations → less eddy loss).
- Rated in **kVA** because the losses depend on V and I, not on power factor.
- $E = 4.44fN\phi_m$; $\phi_m$ is proportional to $V/f$. The flux is fixed by the supply, not by the load.
- $E_2/E_1 = N_2/N_1 = K$; $I_2/I_1 = N_1/N_2$.
- The emf **lags the flux by 90°**.
- On DC: no emf, primary burns.
- Core type for HV; shell type for LV, high current.
- Buchholz relay → gas from internal faults; breather → silica gel to dry the incoming air; conservator → room for oil expansion.
- Same V/f → same flux → same magnetising current. Lower $f$ at the same $V$ → more flux → saturation.
- Eddy loss $\propto V^2$ only (frequency cancels). Hysteresis loss at fixed $V$ $\propto f^{-0.6}$.
```

```watchout
- 4.44 already includes the rms conversion; use the **peak** flux $\phi_m$.
- The current ratio is the **inverse** of the turns ratio.
- Lower frequency at the same voltage **increases** the flux.
- When one side is excited, use **that side's** rated voltage to find the V/f to keep.
```

**Typical GATE-style question:** *"A 50 Hz transformer is run at 40 Hz with the voltage unchanged. Its eddy-current loss will…"* Eddy loss depends on $V^2$ only, so it stays **the same**, even though the flux density rises by $50/40 = 1.25$ times.
