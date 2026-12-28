## Where the iron wastes energy

When the flux in iron keeps changing (as in every AC machine and transformer), the iron heats up. This heat is energy taken from the supply and wasted. It is called the **core loss** or **iron loss**, and it has two parts:

```remember
**Core (iron) loss = hysteresis loss + eddy current loss**

$P_i = P_h + P_e$

In a transformer the core flux is almost the same at every load (topic *EMF equation*), so the core loss is a **constant loss**: it does not change with the load current. (The copper loss, $I^2R$ in the windings, is the variable loss.)
```

The two parts have quite different causes. Hysteresis loss comes from **turning the domains** round and back (the iron's "friction"). Eddy loss comes from **currents induced in the iron itself**, because iron conducts electricity. In this topic we derive the formula for each, see why each one depends on flux density, frequency and thickness the way it does, and learn how to separate the two by experiment.

## 1. Hysteresis loss

Every time the iron is taken round its hysteresis loop, its domains are turned one way and then back again. This "molecular friction" turns energy into heat. The energy lost in one cycle is the **area of the hysteresis loop**.

![The hysteresis loops of a soft and a hard material: the loop area is lost every cycle](fig:em1-hysteresis)

### Why the loop area is the energy lost

Take a ring of iron with mean length $l$ and cross-section $A$ (volume $A\,l$), wound with $N$ turns. At some instant the current is $i$ and the flux density is $B$.

1. The flux is $\phi = BA$, so the coil's EMF is $e = N\dfrac{d\phi}{dt} = NA\dfrac{dB}{dt}$.
2. Ampere's law gives $Hl = Ni$, so the current is $i = \dfrac{Hl}{N}$.
3. To push this current against the EMF, the supply delivers power $e \times i$. In a short time $dt$ it delivers energy:

$dW = e\,i\,dt = NA\dfrac{dB}{dt} \times \dfrac{Hl}{N} \times dt = (A\,l) \times H\,dB$

4. So the energy put into each cubic metre when B changes by a small $dB$ is $H\,dB$: a thin strip of width $dB$ and length $H$ on the B-H graph.

![Energy into the iron: the strips H × dB add up to the loop area](fig:em1-loop-energy)

Now go round the loop. On the rising branch (B going up) the supply puts in the area between that branch and the B-axis. On the falling branch the iron gives back the area between **that** branch and the B-axis, which is smaller because, for the same B, the falling branch has a smaller H (it lies to the left of the rising branch). The difference, kept as heat, is the area **inside** the loop. Over one full cycle:

$$\text{energy lost per m}^3\text{ per cycle} = \oint H\,dB = \text{loop area}$$

```remember
**Loop area → energy, by the units of the axes:**

- Axes **B (T) and H (A/m):** loop area is in T × A/m = **joule per m³ per cycle**. Multiply by the core volume (m³) and by the frequency (cycles per second) to get watts.
- Axes **Φ (Wb) and MMF (AT):** loop area is in Wb × AT = **joule per cycle for the whole core**. Multiply only by the frequency.

**Reading a loop drawn on graph paper:** area in cm² × (value of 1 cm on one axis) × (value of 1 cm on the other axis).
```

The second line follows from the same working: $\Phi = BA$ and MMF $= Hl$, so $\Phi \times \text{MMF} = (BH) \times (A\,l)$, the energy for the whole volume.

```example Worked example 1: loss from a B-H loop
A hysteresis loop drawn for a sample of steel has an area of $\given{40\ \text{cm}^2}$. The scales are $\given{1\ \text{cm} = 0.1\ \text{T}}$ and $\given{1\ \text{cm} = 50\ \text{A/m}}$. The core volume is $\given{0.005\ \text{m}^3}$ and the frequency $\given{50\ \text{Hz}}$. Find the hysteresis loss.
:::given area $= 40\ \text{cm}^2$; 1 cm = 0.1 T; 1 cm = 50 A/m; $V = 0.005\ \text{m}^3$; $f = 50\ \text{Hz}$
:::find hysteresis loss $P_h$ in watts
:::idea A square centimetre of the graph is worth so many tesla times so many A/m: that is joules per m³.
:::step Value of 1 cm² of the graph.
$1\ \text{cm}^2 = 0.1\ \text{T} \times 50\ \text{A/m} = 5\ \text{J/m}^3$
:::step Energy per m³ per cycle (the loop area).
$40 \times 5 = 200\ \text{J/m}^3\ \text{per cycle}$
:::step Energy per cycle for the whole core.
$200 \times 0.005 = 1\ \text{J per cycle}$
:::step Power: cycles per second × energy per cycle.
$P_h = 1 \times 50 = 50\ \text{W}$
:::answer $\ans{P_h = 50\ \text{W}}$
:::remember **B-H loop: J per m³ and cycle.**
```

```example Worked example 2: loss from a Φ-MMF loop
The hysteresis loop of a core is drawn with $\given{1\ \text{cm} = 5\ \text{AT}}$ and $\given{1\ \text{cm} = 20\ \text{mWb}}$. Its area is $\given{4\ \text{cm}^2}$. Find the hysteresis loss at $\given{50\ \text{Hz}}$.
:::given area $= 4\ \text{cm}^2$; 1 cm = 5 AT; 1 cm = 20 mWb; $f = 50\ \text{Hz}$
:::find hysteresis loss $P_h$
:::idea If the axes are flux and ampere-turns, the size of the core is already in them.
:::step Value of 1 cm² of the graph.
$20\ \text{mWb} = 0.02\ \text{Wb}$
$1\ \text{cm}^2 = 5\ \text{AT} \times 0.02\ \text{Wb} = 0.1\ \text{J}$
:::step Energy per cycle (whole core, because the axes are Φ and MMF).
$4 \times 0.1 = 0.4\ \text{J per cycle}$
:::step Power.
$P_h = 0.4 \times 50 = 20\ \text{W}$
:::answer $\ans{P_h = 20\ \text{W}}$
:::remember **Φ-mmf loop: J per cycle for the whole core. No volume.**
```

```example Worked example 3: energy lost per hour, given mass and density
An iron specimen of mass $\given{60\ \text{kg}}$ (density $\given{7500\ \text{kg/m}^3}$) is taken through a hysteresis loop of area $\given{300\ \text{J/m}^3}$ at $\given{50\ \text{Hz}}$. Find the energy lost in one hour.
:::given $m = 60\ \text{kg}$, density $= 7500\ \text{kg/m}^3$, loop $= 300\ \text{J/m}^3$, $f = 50\ \text{Hz}$
:::find energy lost per hour
:::idea Mass over density gives the volume, then loss per cycle, then count the cycles of an hour.
:::step Volume = mass ÷ density.
$V = 60 \div 7500 = 0.008\ \text{m}^3$
:::step Energy per cycle.
$300 \times 0.008 = 2.4\ \text{J}$
:::step Cycles in one hour.
$1\ \text{h} = 3600\ \text{s}$
$50 \times 3600 = 180\,000\ \text{cycles}$
:::step Energy per hour.
$2.4 \times 180\,000 = 432\,000\ \text{J}$
:::answer $\ans{4.32 \times 10^{5}\ \text{J}}$ per hour (that is 120 W).
:::remember **50 Hz: 180 000 cycles in an hour.**
```

### Steinmetz's formula

Drawing a loop for every flux density is slow. Steinmetz found by experiment how the hysteresis loss depends on the peak flux density.

```formula
$$\fx{P_h = \eta\,B_m^{1.6}\,f\,V} \quad \text{watt}$$

- $\eta$ = Steinmetz hysteresis coefficient (depends on the material), $B_m$ = peak flux density (T), $f$ = frequency (Hz), $V$ = volume of the core (m³).
- The power 1.6 is Steinmetz's value; for modern steels it lies between about 1.5 and 2.5.
- **At a fixed $B_m$, the hysteresis loss is directly proportional to frequency** (the same loop, traced $f$ times a second).
```

Read the formula as: (loop area per m³ $= \eta B_m^{1.6}$) × (volume) × (cycles per second). A bigger peak flux density means a taller, wider loop, so a bigger area; the area grows a little faster than $B_m$ itself, hence the power 1.6.

```example Hysteresis loss from Steinmetz's formula
A core of volume $\given{0.006\ \text{m}^3}$ has a Steinmetz coefficient $\eta = \given{300}$ (SI units). Find the hysteresis loss at $\given{50\ \text{Hz}}$ for $B_m = \given{1.2\ \text{T}}$, and say how it changes if $B_m$ rises to $\given{1.4\ \text{T}}$.
:::given $V = 0.006\ \text{m}^3$, $\eta = 300$, $f = 50\ \text{Hz}$, $B_m = 1.2\ \text{T}$, then $1.4\ \text{T}$
:::find $P_h$ at 1.2 T, and the change at 1.4 T
:::idea The loop grows faster than B, but slower than B². Steinmetz found 1.6 by measuring.
:::step $1.2^{1.6}$ (use a calculator, or logs).
$1.2^{1.6} = 1.339$
:::step $\fx{P_h = \eta B_m^{1.6} f V}$
$300 \times 1.339 = 401.7$
$401.7 \times 50 = 20\,085$
$20\,085 \times 0.006 = 120.5\ \text{W}$
:::step At 1.4 T only $B_m$ changes, so the loss goes as $(1.4/1.2)^{1.6}$.
$1.4 \div 1.2 = 1.1667$
$1.1667^{1.6} = 1.280$
$P_h = 120.5 \times 1.28 = 154\ \text{W}$
:::answer $\ans{P_h \approx 120\ \text{W at 1.2 T};\ \approx 154\ \text{W at 1.4 T}}$
**Sense check:** 17 % more flux density gives 28 % more hysteresis loss: more than in proportion, less than the square. ✓
:::remember **P_h = ηB^1.6 f V.**
```

**To reduce hysteresis loss:** use a material with a narrow loop (silicon steel, CRGO) and do not work it at too high a flux density.

## 2. Eddy current loss

The alternating flux induces EMFs not only in the windings but in the iron itself (iron is a conductor). In a solid core these EMFs drive currents round closed paths inside the iron, like whirlpools ("eddies"). They heat the core: $I^2R$ loss in the iron.

```formula
$$\fx{P_e = K_e\,B_m^{2}\,f^{2}\,t^{2}\,V} \quad \text{watt}$$

- $t$ = thickness of each lamination (m); $K_e$ depends on the resistivity of the iron (the higher the resistivity, the smaller $K_e$).
- Eddy loss goes as the **square** of the flux density, the **square** of the frequency and the **square** of the lamination thickness.
```

### Deriving the eddy loss of one lamination

Why squares? Let us derive the formula; each square will then have a plain reason.

![One lamination seen end-on: an eddy loop at distance x from the centre](fig:em1-eddy-path)

Take one lamination of thickness $t$, height $h$ (much bigger than $t$) and length $L$ along the flux. Its resistivity is $\rho$ (ohm metre). The flux density is $B = B_m\sin\omega t$, along the sheet (into the page in the picture).

1. **A loop.** Think of an eddy path as a thin rectangle in the cross-section: it runs up the sheet at a distance $x$ on one side of the centre line, across the end, and down at $x$ on the other side. Its width is $2x$ and its height $h$, so it encloses an area of $2xh$.
2. **Its EMF.** The flux through it is $B \times 2xh$. By Faraday's law its peak EMF is $\omega B_m (2xh)$, and its rms EMF is $E = \dfrac{\omega B_m\,2xh}{\sqrt2}$. **The EMF grows with $x$**: loops near the centre enclose almost no flux.
3. **Its resistance.** Give the path a small width $dx$. Its length is about $2h$ (up one side and down the other; the short ends are ignored because $h$ is much bigger than $t$). The current crosses an area $L \times dx$. So $R = \dfrac{\rho \times 2h}{L\,dx}$.
4. **Its loss.** $dP = \dfrac{E^2}{R}$:

$dP = \dfrac{\omega^2 B_m^2 \times 4x^2h^2}{2} \times \dfrac{L\,dx}{2\rho h} = \dfrac{\omega^2 B_m^2\,h\,L}{\rho}\,x^2\,dx$

5. **Add all the loops** from the centre ($x = 0$) to the surface ($x = t/2$). The sum of $x^2\,dx$ over that range is $\dfrac{(t/2)^3}{3} = \dfrac{t^3}{24}$:

$P = \dfrac{\omega^2 B_m^2\,h\,L}{\rho} \times \dfrac{t^3}{24}$

6. **Per cubic metre.** The volume of the sheet is $t\,h\,L$. Dividing, and putting $\omega = 2\pi f$ so $\omega^2 = 4\pi^2 f^2$:

$\dfrac{P}{\text{volume}} = \dfrac{4\pi^2 f^2 B_m^2 t^2}{24\rho} = \dfrac{\pi^2 f^2 B_m^2 t^2}{6\rho}$

So the textbook formula is exact, with $K_e = \dfrac{\pi^2}{6\rho}$.

```remember
**Where each square comes from:**

- **$B_m^2$ and $f^2$:** the eddy EMF is proportional to $B_m f$ (Faraday), and the loss is EMF²/R.
- **$t^2$:** a thicker sheet has loops that are wider (bigger EMF) **and** the loss per m³ is an average of $x^2$ across the thickness. Halve the thickness: the largest loop has half the EMF and a quarter of the loss per m³.
- **$1/\rho$:** a higher resistivity lets less current flow for the same EMF.

The derivation assumes the eddy currents are too weak to change the flux inside the sheet (no "skin effect"). That holds for thin laminations at power frequency.
```

```example Eddy loss of a silicon-steel lamination
A core is built of laminations $\given{0.35\ \text{mm}}$ thick, of silicon steel with resistivity $\given{0.5 \times 10^{-6}\ \Omega\,\text{m}}$. It works at $B_m = \given{1.2\ \text{T}}$, $\given{50\ \text{Hz}}$. Find the eddy loss per cubic metre, and the loss if the sheets were $\given{0.5\ \text{mm}}$ thick.
:::given $t = 0.35\ \text{mm}$, $\rho = 0.5 \times 10^{-6}\ \Omega\,\text{m}$, $B_m = 1.2\ \text{T}$, $f = 50\ \text{Hz}$
:::find eddy loss per m³ for 0.35 mm and for 0.5 mm sheets
:::idea Eddy currents are small short circuits inside each sheet. A thinner sheet has less voltage and less room for them.
:::step Top of the formula, $\pi^2 f^2 B_m^2 t^2$, one factor at a time.
$\pi^2 = 9.870$
$f^2 = 2500$, so $9.870 \times 2500 = 24\,674$
$B_m^2 = 1.44$, so $24\,674 \times 1.44 = 35\,531$
$t = 0.35 \times 10^{-3}$, so $t^2 = 0.1225 \times 10^{-6}$
$35\,531 \times 0.1225 \times 10^{-6} = 4.353 \times 10^{-3}$
:::step Bottom: $6\rho$.
$6 \times 0.5 \times 10^{-6} = 3 \times 10^{-6}$
:::step Divide. $\fx{P_e/V = \pi^2 f^2 B_m^2 t^2 \div (6\rho)}$
$4.353 \times 10^{-3} \div (3 \times 10^{-6}) = 1451\ \text{W/m}^3$
:::step Thicker sheets: the loss goes as $t^2$.
$(0.5 \div 0.35)^2 = 1.4286^2 = 2.04$
$1451 \times 2.04 = 2961\ \text{W/m}^3$
:::answer $\ans{\text{about}\ 1450\ \text{W/m}^3\ \text{at 0.35 mm};\ \text{about}\ 2960\ \text{W/m}^3\ \text{at 0.5 mm}}$
**Sense check:** steel has a density of about 7650 kg/m³, so 1450 W/m³ is about 0.19 W/kg, a fraction of the total loss figure (around 1 W/kg) quoted for transformer steel. Real cores also lose more than this simple theory gives. ✓
:::remember **P_e ∝ B²f²t²/ρ.**
```

```remember
**How to reduce eddy current loss:**

1. **Laminate the core:** thin sheets (0.35 to 0.5 mm) insulated from each other by varnish. Halving the thickness cuts the eddy loss to a quarter.
2. **Raise the resistivity of the iron:** add silicon (silicon steel).
3. At high frequency use **ferrites** (ceramic, very high resistivity) or powdered-iron cores.

A **solid** core gives the **largest** eddy loss.

**Eddy currents are not always bad.** They are used for induction heating and furnaces, for braking the disc of an energy meter, and for damping the pointer of measuring instruments.
```

Why not make the sheets extremely thin? Each sheet has a coat of insulation, and below about 0.25 mm the insulation and the gaps take up too much of the core (lower "stacking factor"), the sheets become costly to roll and handle, and the saving in eddy loss is small because the hysteresis loss is untouched.

## How the core loss changes with voltage and frequency

From the EMF equation, $B_m \propto \dfrac{V}{f}$. Put this into the two formulas, one step at a time.

**Hysteresis loss** (using $B_m^{1.6}$):

$P_h \propto B_m^{1.6} f = \left(\dfrac{V}{f}\right)^{1.6} f = V^{1.6} f^{-0.6}$

**Eddy current loss:**

$P_e \propto B_m^{2} f^{2} = \left(\dfrac{V}{f}\right)^{2} f^{2} = \dfrac{V^2}{f^2} \times f^2 = V^{2}$

Why is the eddy loss independent of frequency at constant voltage? Raise f: the flux density falls in the same ratio (lower $B_m$), so the induced eddy EMF, proportional to $B_m f$, stays the same. The eddy EMF is really just "volts per turn" of a one-turn loop in the iron, and volts per turn is fixed by the supply voltage.

```remember
**Eddy current loss depends only on the voltage, not on the frequency:** $P_e \propto V^2$.

| What changes | $B_m$ | Hysteresis loss $P_h$ | Eddy loss $P_e$ |
|---|---|---|---|
| $V$ and $f$ change together (V/f constant) | constant | $\propto f$ | $\propto f^2$ |
| $V$ changes, $f$ fixed | $\propto V$ | $\propto V^{1.6}$ | $\propto V^2$ |
| $f$ changes, $V$ fixed | $\propto 1/f$ | $\propto f^{-0.6}$ (rises as $f$ falls) | **unchanged** |
```

![At constant V/f: hysteresis loss grows as f, eddy loss as f²](fig:em1-loss-vs-f)

```example Worked example 4: eddy loss at a higher voltage
A transformer has an eddy current loss of $\given{80\ \text{W}}$ at $\given{200\ \text{V}}$, 50 Hz. Find the eddy current loss at $\given{250\ \text{V}}$, 50 Hz.
:::given $P_{e1} = 80\ \text{W}$ at $V_1 = 200\ \text{V}$; $V_2 = 250\ \text{V}$; same frequency
:::find $P_{e2}$
:::idea At the same frequency more voltage means more flux, and the loss goes with its square.
:::step Eddy loss goes as $V^2$. Find the voltage ratio.
$V_2 \div V_1 = 250 \div 200 = 1.25$
:::step Square it.
$1.25^2 = 1.5625$
:::step Multiply the old loss.
$P_{e2} = 80 \times 1.5625 = 125\ \text{W}$
:::answer $\ans{P_{e2} = 125\ \text{W}}$
:::remember **P_e ∝ V².**
```

```example Worked example 5: V and f both raised by 20 %
For a transformer, the supply voltage and frequency are both raised by $\given{20\ \%}$. By what percentage do the hysteresis and eddy current losses change?
:::given $V$ and $f$ both × 1.2
:::find % change in $P_h$ and in $P_e$
:::idea V/f is unchanged, so the flux too. Only the number of cycles grows.
:::step $B_m \propto V/f$, and V/f is unchanged.
$B_m$ stays the same
:::step Hysteresis loss at fixed $B_m$ goes as $f$.
$P_h$ becomes $1.2$ times: a rise of 20 %
:::step Eddy loss at fixed $B_m$ goes as $f^2$.
$1.2^2 = 1.44$: a rise of 44 %
:::answer $\ans{P_h\ \text{up}\ 20\,\%,\ P_e\ \text{up}\ 44\,\%}$
:::remember **Fixed B: hysteresis f, eddy f².**
```

```example Lower frequency at the same voltage
At $\given{400\ \text{V}}$, $\given{50\ \text{Hz}}$ a transformer has $P_h = \given{200\ \text{W}}$ and $P_e = \given{100\ \text{W}}$. Find the core loss at $\given{400\ \text{V}}$, $\given{40\ \text{Hz}}$ (Steinmetz power 1.6).
:::given $P_h = 200\ \text{W}$, $P_e = 100\ \text{W}$ at 400 V, 50 Hz; new: 400 V, 40 Hz
:::find the new $P_h$, $P_e$ and total
:::idea The same voltage at lower frequency needs more flux: hysteresis goes up. Eddy does not notice, as B·f stays.
:::step Eddy loss at the same voltage does not change.
$P_e = 100\ \text{W}$
:::step Hysteresis goes as $f^{-0.6}$ at fixed V.
$f_2 \div f_1 = 40 \div 50 = 0.8$
$0.8^{-0.6} = 1.143$
$P_h = 200 \times 1.143 = 228.7\ \text{W}$
:::step Total.
$228.7 + 100 = 328.7\ \text{W}$
:::answer $\ans{P_h \approx 229\ \text{W},\ P_e = 100\ \text{W},\ P_i \approx 329\ \text{W}}$
**Sense check:** lower frequency at full voltage means more flux density (25 % more), so the loss goes up, and the core runs closer to saturation. ✓
:::remember **Fixed V: eddy constant, hysteresis f^−0.6.**
```

## Separating the two losses

The total core loss can be measured (open-circuit test). To split it into its two parts, measure it at **two frequencies, keeping V/f constant** (so $B_m$ is the same in both tests). Then

$P_i = A f + B f^2$, where $A f$ is the hysteresis part and $B f^2$ the eddy part.

(Here $A$ and $B$ are just two constants of the core for that flux density, not an area and a flux density.)

Divide by $f$: $\dfrac{P_i}{f} = A + B f$. This is a straight line when $P_i/f$ is plotted against $f$: the line cuts the axis at $A$, and its slope is $B$.

```example Worked example 6: separating hysteresis and eddy loss
At constant V/f, a transformer's core loss is $\given{1000\ \text{W}}$ at $\given{50\ \text{Hz}}$ and $\given{350\ \text{W}}$ at $\given{25\ \text{Hz}}$. Find the hysteresis and eddy current losses at 50 Hz.
:::given $P_i = 1000\ \text{W}$ at 50 Hz; $P_i = 350\ \text{W}$ at 25 Hz; V/f constant
:::find $P_h$ and $P_e$ at 50 Hz
:::idea Divide each loss by its frequency: hysteresis gives a fixed part, eddy one that grows with f. Two tests, two unknowns.
:::step Write $P_i / f = A + B f$ for each test.
$1000 \div 50 = 20$, so $20 = A + 50B$
$350 \div 25 = 14$, so $14 = A + 25B$
:::step Subtract the second from the first.
$20 - 14 = 50B - 25B$
$6 = 25B$
$B = 6 \div 25 = 0.24$
:::step Find A.
$A = 14 - 25 \times 0.24$
$25 \times 0.24 = 6$
$A = 14 - 6 = 8$
:::step Losses at 50 Hz.
$P_h = A f = 8 \times 50 = 400\ \text{W}$
$P_e = B f^2 = 0.24 \times 2500 = 600\ \text{W}$
:::answer $\ans{P_h = 400\ \text{W},\ P_e = 600\ \text{W}}$ at 50 Hz.
**Sense check:** $400 + 600 = 1000$ W ✓. At 25 Hz: $8 \times 25 + 0.24 \times 625 = 200 + 150 = 350$ W ✓.
:::remember **P/f = A + Bf.**
```

```watchout
The method works only if $B_m$ is the same in both tests, i.e. **V/f is kept constant**. Check this first in every question (for example 230 V at 50 Hz and 138 V at 30 Hz both give 4.6 V/Hz). If V/f is not constant, first scale the losses for the change in $B_m$.
```

![Separating hysteresis and eddy loss with a test at two frequencies](fig:em1-loss-separation)

## Summary of this topic

- Core loss = hysteresis + eddy; a constant loss in a transformer.
- Hysteresis: energy per m³ per cycle $= \oint H\,dB$ = loop area; $P_h = \eta B_m^{1.6} f V$; reduce with narrow-loop steel.
- Eddy: $P_e = K_e B_m^2 f^2 t^2 V$, derived with $K_e = \pi^2/(6\rho)$; reduce with thin insulated laminations, silicon (higher resistivity), ferrites at high frequency.
- $B_m \propto V/f$, so $P_e \propto V^2$ (independent of $f$); at constant V/f: $P_h \propto f$, $P_e \propto f^2$.
- Separation: two tests at constant V/f; $P_i/f = A + Bf$.

## How the exam asks it

```remember
At constant voltage, eddy loss does **not** depend on frequency; hysteresis loss falls as frequency rises. At constant V/f: $P_h \propto f$, $P_e \propto f^2$.
```

```watchout
- B-H loop area is per **cubic metre**: multiply by volume and frequency. Φ-MMF loop area is for the **whole core**: multiply by frequency only.
- Laminating changes $t$, so it changes only the **eddy** loss.
```

**Typical GATE-style question:** *"At constant applied voltage, the eddy current loss of a transformer core with frequency is…"* **Independent of frequency.**
