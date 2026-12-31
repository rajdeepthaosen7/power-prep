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
