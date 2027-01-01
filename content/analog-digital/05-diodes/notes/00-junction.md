## The idea: a door that opens one way

Water in a pipe can run both ways. Put a flap valve in it and it runs only one way. A diode is this flap valve for current. But it has no moving part. It is one single crystal of silicon. How can a crystal know the direction?

The answer is in how it is made. We need three small steps.

## Step 1: two kinds of silicon

A pure silicon atom has 4 outer electrons and shares them with 4 neighbours. All electrons are busy. So pure silicon conducts badly.

- Put in a few atoms with **5** outer electrons (phosphorus). Four are used, the fifth has nothing to do and walks about. This is **n-type**: it has free **electrons**.
- Put in a few atoms with **3** outer electrons (boron). One place in the bond is empty: a **hole**. A neighbour's electron can jump into it, and then the hole is at the neighbour. So the hole walks, like an empty seat in a row when people move up one by one. This is **p-type**.

Both pieces are electrically neutral as a whole. In n-type an electron that leaves its phosphorus atom leaves a **fixed + ion** behind. In p-type a filled hole makes the boron atom a **fixed − ion**. Remember these ions: they build the door.

## Step 2: join them, and a wall appears

Now let one crystal be p on the left and n on the right. On the right there are many electrons, on the left few. So electrons wander to the left, as a smell spreads in a room (**diffusion**). There they fall into holes.

But each electron that leaves the n side leaves a + ion behind, and each filled hole gives a − ion on the p side. So near the border there are soon only ions and no free charges: the **depletion layer**. And the ions have a field, from + (n side) to − (p side). This field pushes further electrons **back**.

So diffusion builds its own wall, and stops when the wall is high enough. For silicon this wall is about **0.7 V**, for germanium about **0.3 V**.

![The junction: free charges have met and vanished at the border; fixed ions stay and form a wall](fig:ad5-junction)

```example Worked example 1: can you measure the wall?
A voltmeter is joined to a diode lying on the table. The wall inside is 0.7 V. What does the meter show?
:::given a diode with nothing connected but a voltmeter
:::find the reading
:::idea If it showed 0.7 V, it would drive a current for ever, from nothing.
:::step At each metal contact there is another small step of voltage, the other way round.
the sum around the loop is 0
:::answer $\ans{0\ \text{V}}$
:::more **A dam between two lakes that stand at rest:** the dam is high, yet no water flows, and you cannot drive a mill with it.

**Wrong turns**
- 0.7 V: then a diode would be a free battery: against the law of energy.
- 0.3 V for germanium.
- −0.7.

**Where does the rest come from?** The contacts metal to p and metal to n have their own steps, together just as large as the wall. If all is equally warm: sum 0 ✓.

**If one side is heated:** a small voltage does appear: thermocouple. If **light** falls in: solar cell: about 0.6 V: now energy comes from outside ✓.

**What is the wall good for then?** It decides where the forward current sets in, and how wide the layer is.

**Size:** V_T ln(N_AN_D/n_i²): with 10¹⁶ and 10¹⁶: 0.026 · ln(10³²/2.25 × 10²⁰) = 0.70 V ✓.

**Warmer:** the wall falls (about 2 mV per degree), as the forward voltage does.
:::remember **The wall is real, but it is no battery.**
```

## Step 3: push from outside

**Forward bias (+ on p):** the battery works **against** the wall. The wall gets lower, and suddenly many electrons and holes get over it. Current flows.

**Reverse bias (+ on n):** the battery **adds** to the wall. It pulls the free charges further from the border, so the depletion layer gets **wider**. Nobody gets over. Only a tiny current is left: pairs that heat creates inside the layer. It is the **saturation current** $I_S$. It is called so because it does not grow with the voltage: heat makes only so many pairs each second. It about **doubles for every 10 °C**.

![The curve of a diode: nothing, then a steep rise](fig:ad5-curve)

### Why the curve is an exponential

In a crowd of electrons most have little energy and few have much. The share that has enough energy to climb a wall falls exponentially with its height (this is Boltzmann's law, the same that makes air thin with height). So if the outside voltage lowers the wall by $V$, the number of climbers grows by the factor $e^{V/V_T}$. At $V = 0$ the stream over the wall and the small stream back are equal, both $I_S$. The net current is therefore

```formula
$$I = I_S\left(e^{V/\eta V_T} - 1\right)$$
$$V_T = \frac{kT}{q} \approx 26\ \text{mV at 300 K}$$
$\eta$ is between 1 and 2 (ideality factor).
```

Read three things from it.

1. **Forward:** the 1 is soon tiny. For ten times the current you need $\eta V_T\ln10 = 60$ mV more ($\eta = 1$). That is why the voltage looks nearly fixed at 0.7 V.
2. **Reverse:** the exponential dies. $I = -I_S$.
3. **In between:** for small reverse voltage the current has not yet reached $-I_S$. It goes there as a capacitor charges: 63 % at one $\eta V_T$, 86 % at two, 95 % at three.

```example Worked example 2: between zero and saturation (GATE 2020)
A diode with $\eta = 15/13$, $V_T = 26$ mV carries $I_1$ at $-0.03$ V. At which voltage is the current $1.5I_1$?
:::given $\given{\eta V_T = \tfrac{15}{13}\times26 = 30\ \text{mV}},\ \given{V_1 = -30\ \text{mV}}$
:::find $V_2$
:::idea Reverse currents: $1 - e^{-x}$ parts of $I_S$, with $x$ = voltage over 30 mV.
:::step First point: $x = 1$.
$1 - e^{-1} = 0.632$
:::step Second point is 1.5 times this.
$1 - e^{-x} = 0.948$
:::step Solve.
$e^{-x} = 0.052,\ x = 2.96\approx3$
:::answer $\ans{V_2 = -3\times0.03 = -0.09\ \text{V}}$
:::more **A room filling with people through a door:** at first quickly, then it is full: saturated.

**Wrong turns**
- Linear: −0.045 V.
- V_T = 26 mV without η: x other.
- Forward formula without the "−1": in this region the 1 counts most.
- 1.5 · (−0.03).

**Exact:** e^(−x) = 1 − 1.5 · 0.632 = 0.0518: x = 2.96: −88.8 mV: "−0.09" ✓.

**Signs:** I = I_S(e^(V/ηV_T) − 1): both negative: ratio positive ✓.

**The RC twin:** charging curve 63, 86, 95% ✓: the same mathematics.

**Largest possible ratio:** 1/0.632 = 1.58: for 1.6 there would be no answer! A good check: 1.5 is just possible.

**When is a diode "in saturation"?** From about −0.1 V on: the reverse current no longer depends on the voltage, only on temperature: doubles each 10 °C.

**The strange 15/13** is chosen to give 30 mV: a sign to look for easy numbers.
:::remember **63, 86, 95 %: one, two, three steps, as in an RC circuit.**
```

```example Worked example 3: ten times the current
A silicon diode ($\eta = 1$) has 0.65 V at 1 mA. What has it at 100 mA?
:::given $\given{0.65\ \text{V at}\ 1\ \text{mA}}$
:::find $V$ at 100 mA
:::idea 60 mV for each factor of 10.
:::step 100 is two factors of ten.
$2\times60 = 120$ mV
:::answer $\ans{V = 0.77\ \text{V}}$
:::more **A volume knob in decibels:** equal turns, equal factors.

**Wrong turns**
- 65 V or 6.5 V: proportional.
- 0.65 + 0.06 = 0.71: one decade.
- 26 · 2 = 52 mV: natural log mixed with the decade.

**Exactly:** 26 mV · ln 100 = 119.7 mV ✓ 0.77.

**Table for the same diode**

| I | V |
|---|---|
| 1 µA | 0.47 |
| 1 mA | 0.65 |
| 10 mA | 0.71 |
| 100 mA | 0.77 |
| 1 A | 0.83 |

So "0.7 V" is a fair word for all ordinary currents ✓.

**With η = 2:** 120 mV per decade.

**In reality at 1 A** the ohmic part (0.1 Ω: 0.1 V) is added.

**Two diodes with different currents:** difference 60 mV per decade **at 27 °C**, proportional to absolute temperature: electronic thermometers are built on it.

**Logarithmic amplifier:** a diode in the feedback of an op-amp ✓ next chapter.
:::remember **Hundred times the current, only 0.12 V more.**
```

## Warm diodes, and small wiggles

**Heat.** A warm diode needs **less** voltage for the same current: about **2 mV less for each °C**. The reason is $I_S$: it grows so fast with heat that less push is needed. (This makes a diode a cheap thermometer.)

**Dynamic resistance.** Let a small ac ride on a dc current $I$. What resistance does the ac see? It is the slope of the curve. Differentiate:

$$\frac{dI}{dV} = \frac{I_S}{\eta V_T}e^{V/\eta V_T} \approx \frac{I}{\eta V_T}$$

```formula
$$r_d = \frac{\eta V_T}{I} \qquad (26\ \Omega\ \text{at 1 mA})$$
```

So more current means a steeper curve and a smaller resistance. You will meet the same $r = 26\ \text{mV}/I$ again in the transistor.

```example Worked example 4: dynamic resistance
A diode with $\eta = 1$ carries 2 mA. A small ac of 5 mV is added. How large is the ac current?
:::given $\given{I = 2\ \text{mA}},\ \given{v = 5\ \text{mV}}$
:::find $i$
:::idea Slope first, then Ohm.
:::step Resistance.
$26/2 = 13\ \Omega$
:::step Current.
$5/13$ mA
:::answer $\ans{i = 0.38\ \text{mA}}$
:::more **A hill road:** for a small step you may take the slope as straight.

**Wrong turns**
- R = 0.65/2 mA = 325 Ω: dc resistance.
- 26/2 = 13 kΩ.
- 26 · 2.

**Is 5 mV small?** Compared with 26 mV: yes, roughly (error 2 to 10%).

**At other currents:** 0.1 mA: 260 Ω; 1 mA: 26; 10 mA: 2.6 Ω: a resistor steered by a current: used for volume control.

**Whole current:** between 1.62 and 2.38 mA.

**η = 2:** 26 Ω, 0.19 mA.

**Where does the formula come from?** dI/dV = I/(ηV_T) ✓ the derivative of an exponential is itself.

**For the transistor:** r_e = 26 mV/I_E, g_m = I_C/26 mV: the same number carries the whole amplifier chapter ✓.

**Two resistances of a diode:** dc: line to the origin; ac: slope at the point: always smaller.
:::remember **r = 26 mV over the dc current.**
```

## The reason behind each result

```remember
- **Depletion layer:** electrons and holes met and vanished. Only fixed ions are left.
- **0.7 V:** the height of the wall the ions build in silicon.
- **Forward: narrower layer. Reverse: wider layer.** The battery works against the wall or with it.
- **Exponential:** the share of electrons with enough energy.
- **$I_S$ does not grow with voltage:** heat makes only so many pairs.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Cut-in voltage: Si 0.7 V, Ge 0.3 V. $V_T$ = 26 mV.
- Reverse saturation current doubles for each 10 °C rise.
- Depletion layer grows in reverse bias.
```

### What GATE asks

```remember
- Diode equation at small voltages.
- Dynamic resistance, 60 mV for each decade.
```

**Typical GATE-style question:** When the reverse voltage across a p-n junction is increased, the depletion layer (A) becomes narrower (B) becomes wider (C) stays the same (D) disappears. Answer: (B)
