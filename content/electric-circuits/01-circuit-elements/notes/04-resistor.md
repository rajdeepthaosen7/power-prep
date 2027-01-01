## Ohm's law

Push water through a long, narrow pipe and the pipe "fights back": you need more pressure to get the same flow. A **resistor** does the same to charge. It opposes the flow of current, and the energy spent in pushing the charge through it turns into heat.

Why heat? In a metal, the free electrons are pushed along by the voltage, but they keep bumping into the vibrating atoms of the metal. Each bump passes some of their energy to the atoms, which vibrate harder: the metal gets hot. Because of these bumps the charge does not speed up without limit; it settles at a steady drift speed. A bigger push (voltage) gives a proportionally bigger drift speed, so a proportionally bigger current. This is what Georg Ohm found by experiment: for a metal at a fixed temperature, the current is proportional to the voltage.

```definition
**Ohm's law** (passive sign convention):
$$v = R\,i \qquad\text{or}\qquad i = G\,v,\quad G = \frac{1}{R}$$
- $R$ = **resistance**, unit ohm (Ω). $1\ \Omega = 1$ V/A.
- $G$ = **conductance**, unit siemens (S). (Old name: mho, ℧.) It says how **easily** current flows.
```

Ohm's law is a law of **experiment**, not a law of nature like conservation of charge. It holds for metals at constant temperature. It fails for a diode, a gas discharge or a hot lamp filament (lesson 3 called these non-linear).

On a graph of $v$ against $i$, a linear resistor is a straight line through the origin with **slope $R$**. A steeper line is a bigger resistance. Two extreme cases are worth naming:

```remember
- **Short circuit:** $R = 0$. Voltage across it is 0 whatever the current. (A perfect wire.)
- **Open circuit:** $R = \infty$ (or $G = 0$). Current through it is 0 whatever the voltage. (A cut wire.)
```

## What decides the resistance

A resistor's value comes from three things: its **length**, its **thickness** and its **material**. We can find how each one acts by building wires from identical pieces, with no new law at all.

Take one piece of wire, length $l$ and cross-section area $A$. Call its resistance $R$.

- **Two pieces end to end** (length $2l$): the current must go through the first piece and then the second. That is **series**, so the resistances add: $R + R = 2R$. Double the length, double the resistance.
- **Two pieces side by side** (area $2A$): the current now has two equal paths. That is **parallel**: each path carries half the current for the same voltage, so the resistance is $R/2$. Double the area, half the resistance.

![Two equal pieces end to end make 2R (series); two side by side make R/2 (parallel). So R grows with length and falls with area](fig:c1-wire-rl)

So $R$ goes up in step with $l$ and down in step with $A$. The number that turns "$l/A$" into ohms depends only on the material. It is called the **resistivity** $\rho$:

```formula
$$R = \rho\,\frac{l}{A}$$
- $l$ = length (m), $A$ = area of cross-section (m²), $\rho$ = **resistivity** (Ω·m), a property of the material.
- Longer wire ⇒ more resistance. Thicker wire ⇒ less resistance.
- Copper $\rho \approx 1.7\times10^{-8}$ Ω·m (good conductor). Nichrome (heater wire) $\approx 10^{-6}$ Ω·m. Insulators $10^{10}$ to $10^{16}$ Ω·m.
```

The meaning of $\rho$: it is the resistance of a cube of the material 1 m long with 1 m² cross-section, since then $R = \rho\times1/1 = \rho$.

```example Length of heater wire
:::given
Nichrome wire, $\given{\rho = 10^{-6}\ \Omega\text{m}}$, diameter $\given{d = 0.5\ \text{mm}}$. We want $\given{R = 20\ \Omega}$.
:::find
The length $l$ needed.
:::idea A long thin wire resists more. Material and thickness are given, so the only thing left to choose is the length.
:::step Area of a circle $= \pi d^2/4$; $d = 0.5\times10^{-3}$ m, so $d^2$
$0.25\times10^{-6}$ m²
:::step Multiply by $\pi$
$3.1416\times0.25\times10^{-6} = 0.7854\times10^{-6}$
:::step Divide by 4
$A = 0.1963\times10^{-6}$ m²
:::step Rearrange $R = \rho l/A$ to $l = RA/\rho$
$l = \dfrac{20\times0.1963\times10^{-6}}{10^{-6}}$
:::step The $10^{-6}$ cancels
$l = 20\times0.1963 = 3.93$ m
:::answer
$\ans{l \approx 3.9\ \text{m}}$. Sense check: nichrome has about 60 times the resistivity of copper, which is why a few metres of thin wire already give 20 Ω.
:::more **Work with mm² instead:** nichrome: $\rho = 1\ \Omega\,\text{mm}^2/\text{m}$: a wire of 1 mm² has 1 Ω per metre. Ours has $0.196$ mm², so $1/0.196 = 5.1\ \Omega$ per metre. For 20 Ω: $20/5.1 = 3.9$ m ✓. No powers of ten at all. ($10^{-6}\ \Omega$m and $1\ \Omega\,$mm²/m are the same number.)

**Wrong turns**
- Diameter used as radius: area four times too large: 15.7 m.
- $d$ not changed to metres.

**Change one thing:** twice the diameter: four times the area: the wire must be 4 times as long for the same 20 Ω.

**Why a coil in the heater?** 3.9 m of wire do not fit into a small stove, so they are wound up. And on 230 V: $230^2/20 = 2645$ W: a strong heater.
:::remember **R = ρl/A. Diameter in metres first.**
```

### Conductor resistance and insulation resistance of a cable
<!-- gate: skip -->

A cable has two very different resistances, and they behave in **opposite** ways with length.

1. **Conductor resistance:** along the length of the copper core. Cut the cable into thin slices along its length. The load current goes through slice after slice: they are in **series**, so this resistance **increases** with length (just like the "end to end" wire above).
2. **Insulation resistance:** a tiny leakage current goes from the core to the sheath, **across** the insulation (outwards, radially). Every slice of the cable has its own leakage path, and all these paths connect the same two conductors (core and sheath): they are side by side, i.e. in **parallel**. A longer cable has **more parallel paths**, so **less** insulation resistance: $R_{ins}$ falls as $1/l$.

![Along a cable the core current passes slices in series, while the leakage goes across the insulation from every slice in parallel](fig:c1-cable-insulation)

```formula
When two cables are joined end to end:
- conductor resistances **add** (series): $R_c = R_{c1} + R_{c2}$
- insulation resistances combine **in parallel**: $R_{ins} = \dfrac{R_{i1}R_{i2}}{R_{i1}+R_{i2}}$
```

```example Two cables joined
:::given
Cable 1: conductor $\given{0.4\ \Omega}$, insulation $\given{300\ \text{M}\Omega}$. Cable 2: conductor $\given{0.6\ \Omega}$, insulation $\given{600\ \text{M}\Omega}$.
:::find
The conductor and insulation resistance of the joined cable.
:::idea The current runs **along** both conductors, one after the other: series. The leak runs **across** the insulation, at both cables side by side: parallel.
:::step Conductor: series
$R_c = 0.4 + 0.6 = 1.0\ \Omega$
:::step Insulation: parallel, product
$300\times600 = 180\,000$
:::step Sum
$300 + 600 = 900$
:::step Product over sum
$R_{ins} = 180\,000\div900 = 200$ MΩ
:::answer
$\ans{R_c = 1.0\ \Omega,\ R_{ins} = 200\ \text{M}\Omega}$. Sense check: the joined cable is longer, so its conductor resistance is more than either, and its insulation resistance is **less** than either ✓.
:::more **Why opposite?** Follow the two paths. The useful current goes **along** the copper: first through cable 1, then through cable 2: one after the other. The leak goes from the copper **outwards** through the insulation to the sheath: it can do so in cable 1 **or** in cable 2: side by side. Twice the length: twice as many places to leak: less resistance.

**Wrong turns**
- Adding the insulation: 900 MΩ. The main trap of this chapter in APSC-type papers.
- Conductor in parallel: 0.24 Ω.

**Per kilometre:** 1 km of cable has 400 MΩ insulation; what have 4 km? $400/4 = 100$ MΩ, not 1600. The unit is therefore "MΩ·km", not "MΩ per km".

**A quick check of size:** the parallel value must lie below the smaller one (300) ✓ and above half of it (150) ✓.
:::remember **Longer cable: conductor R up, insulation R down.**
```

## Resistance changes with temperature

### What happens, in plain words

Heat a copper wire and its resistance goes up: the atoms vibrate harder, so the electrons bump into them more often. Measure it at a few temperatures and plot $R$ against $T$: over the normal working range the points lie on a **straight line**. So the resistance rises by the **same number of ohms for every 1 °C**.

Look at one copper coil:

| Temperature | 20 °C | 30 °C | 40 °C | 70 °C |
|---|---|---|---|---|
| Resistance | 10.0 Ω | 10.4 Ω | 10.8 Ω | 12.0 Ω |

Every 1 °C adds **0.04 Ω**. That is the whole idea. Everything below just writes it as a formula.

![R against T for the coil: a straight line rising 0.04 ohm per degree; extended downwards it reaches zero at -230 degrees C](fig:c1-rt-line)

### The temperature coefficient α

We do not quote "0.04 Ω per °C", because that depends on the size of the coil: a coil of 100 Ω of the same copper would rise 0.4 Ω per °C. Instead we compare the rise with the resistance at a chosen starting (reference) temperature. This gives a number that depends only on the material:

```definition
**Temperature coefficient of resistance** at a reference temperature $T_{ref}$:
$$\alpha_{ref} = \frac{\text{rise in resistance per °C}}{\text{resistance at } T_{ref}} \qquad (\text{unit: per °C})$$
```

For the coil above, with 20 °C as reference: $\alpha_{20} = \dfrac{0.04}{10} = 0.004$ /°C. In words: **each 1 °C rise adds 0.4 % of the 20 °C resistance**.

Now the formula follows directly. From $T_{ref}$ to $T$ the rise is $(T - T_{ref})$ degrees. Each degree adds $\alpha_{ref}R_{ref}$ ohms. So

$$R_T = R_{ref} + \alpha_{ref}R_{ref}(T - T_{ref})$$

Take $R_{ref}$ out as a common factor:

```formula
$$R_T = R_{ref}\,[\,1 + \alpha_{ref}\,(T - T_{ref})\,]$$
$R_T$ = resistance at temperature $T$; $R_{ref}$ = resistance at the reference $T_{ref}$; $\alpha_{ref}$ = coefficient **at that reference**.
```

Check with the table: $R_{70} = 10[1 + 0.004 \times 50] = 10 \times 1.2 = 12$ Ω ✓.

The sign of $\alpha$:

```remember
- Metals: $\alpha > 0$ (copper ≈ 0.0039 /°C at 20 °C, i.e. $1/\alpha_0 \approx 234.5$).
- Carbon, semiconductors, electrolytes, insulators: $\alpha < 0$ (resistance **falls** when hot).
- Alloys like manganin and constantan: $\alpha \approx 0$. That is why standard resistors are made from them: **high resistivity** (a small coil gives a big resistance) and **very low temperature coefficient** (the value stays fixed).
```

### The coefficient depends on the reference temperature

The rise per °C (0.04 Ω for our coil) is fixed. But $\alpha$ divides it by the resistance **at the reference**, and that resistance is different at different references:

- reference 20 °C: $\alpha_{20} = 0.04/10 = 0.004$ /°C
- reference 70 °C: $\alpha_{70} = 0.04/12 = 0.00333$ /°C

Same coil, same straight line, two different $\alpha$s. A higher reference temperature means a bigger resistance underneath, so a **smaller** $\alpha$. So $\alpha$ is always stated **at** a temperature: $\alpha_0$ at 0 °C, $\alpha_{20}$ at 20 °C, and so on. When an exam gives two readings and asks for "the temperature coefficient" without naming a reference, give $\alpha_0$ (at 0 °C).

### The no-calculator trick: the "zero point" of the line
<!-- gate: skip -->

Extend the straight line downwards. Our coil loses 0.04 Ω per °C going down, so from 10 Ω at 20 °C it reaches **zero** after $10/0.04 = 250$ degrees, i.e. at $20 - 250 = -230$ °C. Call this temperature $-T_z$ (here $T_z = 230$). (Real copper does not truly reach zero there; the straight line is only a handy picture.)

Now look at $\alpha$ again. $\alpha_{ref}$ = (rise per °C) ÷ (resistance at ref). And the resistance at ref = (rise per °C) × (number of degrees from the zero point up to ref) $= (\text{rise per °C})\times(T_{ref} + T_z)$. The "rise per °C" cancels:

$$\alpha_{ref} = \frac{1}{T_{ref} + T_z}$$

Check: $1/\alpha_{20} = 20 + 230 = 250$ ⇒ $\alpha_{20} = 0.004$ ✓; $1/\alpha_{70} = 70 + 230 = 300$ ⇒ $\alpha_{70} = 0.00333$ ✓.

So **$1/\alpha$ simply goes up by 1 for every 1 °C you move the reference up**:

```formula
$$\frac{1}{\alpha_{T_1}} = \frac{1}{\alpha_0} + T_1 \qquad\text{(same as the textbook form } \alpha_{T_1} = \frac{\alpha_0}{1 + \alpha_0T_1}\text{)}$$
$1/\alpha$ at any reference = the number of degrees between that reference and the zero point of the line. For copper, $1/\alpha_0 \approx 234.5$.
```

### Hot and cold resistance of a lamp

A lamp filament (tungsten) runs at about 2500 °C. Its hot resistance is roughly 10–15 times its cold (room-temperature) resistance. This is why a lamp draws a big current for an instant when switched on, and why lamps usually fail at the moment of switching on.

- The rating "60 W, 240 V" tells us the **hot** resistance, because the rating is what happens when the lamp is glowing: $R_{hot} = V^2/P$ (derived below under *Ratings*).
- If you know the cold resistance and $\alpha$, you can find the filament temperature from $R_T = R_{ref}[1 + \alpha_{ref}(T - T_{ref})]$.

```example Filament temperature
:::given
A lamp is rated $\given{60\ \text{W}, 240\ \text{V}}$. Its resistance at 20 °C is $\given{80\ \Omega}$ and $\given{\alpha_{20} = 5\times10^{-3}}$ /°C.
:::find
The filament temperature when it glows.
:::idea The rating belongs to the glowing lamp, so it gives the **hot** resistance. How many times the cold one is it? The rise tells the temperature.
:::step Hot resistance from the rating: $R_{hot} = V^2/P$; $240^2$
$57\,600$
:::step Divide by 60
$R_{hot} = 57\,600\div60 = 960\ \Omega$
:::step Put it in $R_T = R_{20}[1 + \alpha_{20}(T - 20)]$
$960 = 80\,[1 + 0.005(T - 20)]$
:::step Divide both sides by 80
$12 = 1 + 0.005(T - 20)$
:::step Take 1 to the left
$11 = 0.005(T - 20)$
:::step Divide by 0.005 (same as multiplying by 200)
$T - 20 = 11\times200 = 2200$
:::step Add 20
$T = 2220$ °C
:::answer
$\ans{T \approx 2220\ ^\circ\text{C}}$. Sense check: the resistance became 12 times, i.e. it **rose by 11 times** $R_{20}$. Each °C adds 0.5 % $= 1/200$ of $R_{20}$, so we need $11\times200 = 2200$ °C of rise ✓.
:::more **What happens when you switch on?** The cold lamp has 80 Ω: $240/80 = 3$ A. When hot only $240/960 = 0.25$ A. So for a few milliseconds the current is 12 times as large. That is why old lamps mostly die at the moment of switching on.

**Wrong turns**
- Taking 80 Ω for the rating: $240^2/80 = 720$ W: no.
- $T = 2200$ °C: that is the **rise**; add the 20 °C of the room.
- Using $\alpha$ with 0 °C: this one is given for 20 °C, so count from 20.

**In one line:** ratio 12, minus 1 = 11, divided by $\alpha$: $11/0.005 = 2200$, plus 20.

**Is it reasonable?** Tungsten melts at about 3400 °C ✓, glows white at 2200 to 2700 ✓. Copper would have melted long ago (1085 °C).
:::remember **Rated values are hot values.** That is why a lamp takes a rush of current when switched on.
```

```example Temperature coefficient from two readings
:::given
A resistor reads $\given{50\ \Omega}$ at 25 °C and $\given{57.2\ \Omega}$ at 70 °C.
:::find
Its temperature coefficient (a) at 25 °C, (b) at 0 °C.
:::idea Resistance rises by the same number of ohms for each degree: a straight line. α only says which **part** of the starting resistance that is, so it depends on where you start.
:::step Temperature rise
$70 - 25 = 45$ °C
:::step Resistance rise
$57.2 - 50 = 7.2\ \Omega$
:::step Rise per °C (no calculator: $7.2/45 = 72/450 = 8/50$)
$7.2\div45 = 0.16\ \Omega$ per °C
:::step (a) Divide by the resistance at 25 °C
$\alpha_{25} = 0.16\div50 = 0.0032 = \dfrac{1}{312.5}$ /°C
:::step (b) Resistance at 0 °C: go down 25 degrees, each removes 0.16 Ω
$R_0 = 50 - 25\times0.16 = 50 - 4 = 46\ \Omega$
:::step Divide the same rise per °C by $R_0$
$\alpha_0 = 0.16\div46 = \dfrac{16}{4600} = \dfrac{1}{287.5}$ /°C
:::step Check with the trick $1/\alpha_{25} = 1/\alpha_0 + 25$
$287.5 + 25 = 312.5$ ✓
:::answer
$\ans{\alpha_{25} = 0.0032\ /^\circ\text{C},\ \alpha_0 = 1/287.5 \approx 0.00348\ /^\circ\text{C}}$.
Why they differ: both use the same 0.16 Ω per °C, but (a) divides by 50 Ω and (b) by 46 Ω. A smaller resistance underneath gives a bigger $\alpha$, so $\alpha_0 > \alpha_{25}$.
Second check: $R_{70} = 46[1 + 70/287.5] = 46 + 46\times70/287.5 = 46 + 11.2 = 57.2\ \Omega$ ✓.
:::more **A straight line, two starting points.** Think of a plant that grows 2 cm a day. If it is 50 cm high, that is 4% a day; when it was 40 cm, it was 5% a day. The growth is the same; the **percentage** depends on the base. So it is with α.

**Wrong turns**
- $\alpha_0 = \dfrac{57.2 - 50}{57.2\times45}$: divided by the wrong end.
- Thinking that α is a fixed number of the material: the temperature must be told: α₀ or α₂₀.

**The fast way with ratios:** let the line run down until R = 0: that happens at $-287.5$ °C here. Then R is proportional to $(T + 287.5)$: $\dfrac{R_{70}}{R_{25}} = \dfrac{357.5}{312.5} = 1.144$ ✓ (57.2/50). For copper this number is **234.5**: used for the temperature rise of transformer windings.
:::remember **Same ohms per degree, different base.**
```

**The same answer by the formula only (the way most books show it).** Write both readings with 0 °C as reference: $50 = R_0(1 + 25\alpha_0)$ and $57.2 = R_0(1 + 70\alpha_0)$. Divide the second by the first ($R_0$ cancels): $\dfrac{57.2}{50} = \dfrac{1 + 70\alpha_0}{1 + 25\alpha_0}$. Cross-multiply: $57.2 + 1430\,\alpha_0 = 50 + 3500\,\alpha_0$ (since $57.2\times25 = 1430$ and $50\times70 = 3500$). Collect: $7.2 = 2070\,\alpha_0$, so $\alpha_0 = 7.2/2070 = 1/287.5$. Both ways agree; the "ohms per °C first" way is quicker and safer in the exam.

### Resistance from field and current density

Some questions describe what happens **inside** the conductor instead of giving $V$ and $I$. Three quantities appear there.

```definition
- **Electric field** $E$ (V/m): how much voltage drops **per metre** along the conductor. A 2 m wire with 10 V across it has $E = 10/2 = 5$ V/m. So $V = E\,l$.
- **Current density** $J$ (A/m²): how much current flows **through each square metre** of the cross-section. A wire of area $2\ \text{mm}^2 = 2\times10^{-6}$ m² carrying 4 A has $J = 4/(2\times10^{-6}) = 2\times10^6$ A/m². So $I = J\,A$.
- **Conductivity** $\sigma$ (S/m): how easily the material lets current flow; $\sigma = 1/\rho$. Copper: $\sigma \approx 5.8\times10^7$ S/m.
```

**Ohm's law at a point.** A stronger field pushes more current through each square metre, and a better conductor carries more. So $J = \sigma E$. This is just Ohm's law written for one tiny cube of the material.

![A conductor of length l and area A: E = V/l along it, J = I/A through it, and J = sigma E inside](fig:c1-field-density)

Now divide $V$ by $I$, one step at a time:

1. $R = \dfrac{V}{I} = \dfrac{E\,l}{J\,A}$
2. Put $J = \sigma E$: $R = \dfrac{E\,l}{\sigma E\,A}$
3. $E$ cancels: $R = \dfrac{l}{\sigma A}$
4. Since $\sigma = 1/\rho$: $R = \rho\,\dfrac{l}{A}$: the same formula we built from pieces of wire.

```formula
$$J = \sigma E, \qquad R = \frac{E\,l}{J\,A} = \frac{l}{\sigma A} = \rho\frac{l}{A}$$
```

```example Field and density
:::given
A wire $\given{4\ \text{m}}$ long and $\given{1\ \text{mm}^2}$ in area has $\given{2\ \text{V}}$ across it and carries $\given{10\ \text{A}}$.
:::find
$E$, $J$, $\sigma$ and $\rho$; check $R$.
:::idea E is how steeply the voltage falls along the wire, J how crowded the current is. Their ratio is the material alone, whatever the size of the wire.
:::step $E = V/l$
$2\div4 = 0.5$ V/m
:::step $J = I/A$, with $A = 10^{-6}$ m²
$10\div10^{-6} = 10^7$ A/m²
:::step $\sigma = J/E$
$10^7\div0.5 = 2\times10^7$ S/m
:::step $\rho = 1/\sigma$
$1\div(2\times10^7) = 5\times10^{-8}\ \Omega$m
:::step Check: $V/I$
$2\div10 = 0.2\ \Omega$
:::step Check: $\rho l/A = 5\times10^{-8}\times4\div10^{-6}$
$20\times10^{-8}\div10^{-6} = 0.2\ \Omega$ ✓
:::answer
$\ans{E = 0.5\ \text{V/m},\ J = 10^7\ \text{A/m}^2,\ \sigma = 2\times10^7\ \text{S/m},\ \rho = 5\times10^{-8}\ \Omega\text{m}}$.
:::more **Why two forms of one law?** $V = IR$ speaks of a certain piece of wire. $J = \sigma E$ speaks of one **point** in the material. The physicist likes the second, the electrician the first; $R = \rho l/A$ is the bridge between them.

**Wrong turns**
- 1 mm² = $10^{-3}$ m²: no: $10^{-3}\times10^{-3} = 10^{-6}$.
- $\sigma = E/J$: that is ρ.

**Is it copper?** Copper: $1.7\times10^{-8}$. Ours $5\times10^{-8}$: about three times: more like tungsten or brass.

**Is 10 A/mm² much?** House wires carry about 5 A/mm² or less; 10 A/mm² gets warm. A transformer winding: 2 to 3.

**Change one thing:** twice the length at the same voltage: E halves, J halves, I halves; σ and ρ do not move: they belong to the material.
:::remember **J = σE is Ohm's law without length and area.**
```

## Power in a resistor

Start from $p = vi$ (lesson 2) and use Ohm's law to replace one of the two:

- put $v = iR$: $\;p = (iR)\,i = i^2R$
- put $i = v/R$: $\;p = v\,(v/R) = v^2/R$

```formula
$$p = v\,i = i^2R = \frac{v^2}{R}$$
All three forms give the same answer. Choose the one that uses what you know:
- same **current** (series) ⇒ use $i^2R$ ⇒ power grows with $R$
- same **voltage** (parallel) ⇒ use $v^2/R$ ⇒ power falls as $R$ grows
```

Since $i^2 \ge 0$ and $R > 0$, $i^2R \ge 0$ always: **a resistor always absorbs** power. It can never deliver.

### Ratings of lamps and heaters

A rating "$P_r$ watts, $V_r$ volts" means: **at $V_r$ the device takes $P_r$**. Put this into $P = V^2/R$ and solve for $R$:

```formula
$$R = \frac{V_r^2}{P_r}$$
Unless told otherwise, take this resistance as constant (ignore its change with temperature).
**Lower** wattage rating (same voltage) ⇒ **higher** resistance.
```

A 40 W, 230 V lamp has $R = 52\,900/40 = 1322$ Ω; a 100 W, 230 V lamp has $R = 52\,900/100 = 529$ Ω. The "weaker" lamp has the bigger resistance: it lets less current through at the same voltage.

### Lamps in series

In series both lamps carry the same current, so use $p = i^2R$: the lamp with the **higher resistance**, i.e. the **lower** wattage rating, gets more power and **glows brighter**. Also, the total resistance is larger than either lamp's, so the current is smaller than either lamp's rated current, and the total power drawn is **less** than either rating.

In parallel each lamp gets its rated voltage, so each gives its rated power: the higher-wattage lamp is brighter, as you would expect.

![Two lamps in series: the 25 W lamp (bigger R) gets 16 W and the 100 W lamp only 4 W. In parallel each gets its rated power](fig:c1-lamps-series)

```example Two lamps in series
:::given
A $\given{25\ \text{W}, 230\ \text{V}}$ lamp and a $\given{100\ \text{W}, 230\ \text{V}}$ lamp in series across 230 V.
:::find
The power in each lamp, and which glows brighter.
:::idea In series both lamps have the **same current**, so the larger resistance gets the larger share of heat. The 25 W lamp has the larger resistance.
:::step $230^2$
$52\,900$
:::step $R_1 = 52\,900\div25$
$2116\ \Omega$
:::step $R_2 = 52\,900\div100$
$529\ \Omega$
:::step Ratio of resistances
$2116\div529 = 4$
:::step Same current, so the 230 V splits in the ratio 4 : 1; one share $= 230\div5$
$46$ V
:::step Voltages
$V_1 = 4\times46 = 184$ V, $V_2 = 46$ V
:::step $P_1 = V_1^2/R_1 = 184^2\div2116 = 33\,856\div2116$
$16$ W
:::step $P_2 = V_2^2/R_2 = 46^2\div529 = 2116\div529$
$4$ W
:::answer
$\ans{P_{25\text{ W lamp}} = 16\ \text{W},\ P_{100\text{ W lamp}} = 4\ \text{W}}$: the **25 W lamp glows brighter**. Total $= 20$ W, less than either rating ✓.
:::more **A story to keep:** two porters carry on the same path (series = same current). The one with the narrower door (larger R) has more trouble: more heat. So the "weak" 25 W lamp shines, the "strong" 100 W lamp hardly glows.

**The fast way:** in series the powers go like the resistances, and those go like 1/rating: $P_{25} : P_{100} = 100 : 25 = 4 : 1$. Total: $\dfrac{25\times100}{25 + 100} = 20$ W. So 16 and 4 ✓: ten seconds, no 230² at all.

**Wrong turns**
- "100 W is brighter, of course": true only in parallel.
- Adding: 125 W.

**A warning:** the 25 W lamp gets 184 V here, less than 230: fine. On a 400 V supply it would get 320 V and burn out. So lamps of different power in series on a higher voltage are dangerous for the small one.
:::remember **Series: the weaker lamp is brighter. Parallel (at home): the stronger.**
```

```example How many heaters in series?
:::given
Heaters rated $\given{120\ \text{W}, 240\ \text{V}}$, and one heater rated $\given{40\ \text{W}, 240\ \text{V}}$, all on a 240 V supply.
:::find
How many 120 W heaters in series take the same total power as one 40 W heater.
:::idea Same voltage and same total power means the same total resistance. So count how many small resistances make one big one.
:::step Same supply voltage and same power ⇒ same total resistance (since $P = V^2/R$). One 40 W heater: $240^2\div40$
$57\,600\div40 = 1440\ \Omega$
:::step Each 120 W heater: $57\,600\div120$
$480\ \Omega$
:::step Series resistances add: $n\times480 = 1440$
$n = 1440\div480 = 3$
:::answer
$\ans{n = 3}$. Sense check: three in series share 240 V, 80 V each; each then takes $(1/3)^2 = 1/9$ of 120 W $= 13.3$ W; three of them $= 40$ W ✓.
:::more **With powers alone:** n equal heaters in series take $\dfrac1n$ of the power of one: each additional one makes the current smaller. $\dfrac{120}{n} = 40$: n = 3 ✓. No resistance needed.

**Wrong turns**
- "More heaters, more heat": true in parallel (n × 120 W), wrong in series.
- $n = 40/120$: a third of a heater.

**Why only 1/9 for each?** Each gets a third of the voltage, and power goes with the **square**: $\frac19\times120 = 13.3$ W. Three of them: 40 ✓.

**Switches of a room heater:** with two equal elements one gets three steps: series (½ P), one alone (P), both parallel (2P): ratio 1 : 2 : 4. Exactly this is behind the "low, medium, high" switch, and a favourite exam question.
:::remember **At fixed V, P ∝ 1/R.**
```

### Power when the current changes with time

The formula $p = i^2R$ works at **every instant**, whatever the shape of the current. If $i = I_m\sin\omega t$ ($I_m$ = peak current, $\omega$ = angular frequency in rad/s):

$$v = R I_m \sin\omega t, \qquad p = v\,i = R I_m^2 \sin^2\omega t$$

Now use $\sin^2 x = \tfrac12(1 - \cos2x)$:

$$p = \tfrac12 RI_m^2 - \tfrac12 RI_m^2\cos 2\omega t$$

Read it: a steady part $\tfrac12RI_m^2$ plus a part that swings at **twice** the frequency and averages to zero.

![For a sine current, the power i squared R pulses between 0 and R Im squared at twice the frequency, with average half R Im squared](fig:c1-sin-power)

```formula
For $i = I_m\sin\omega t$ in $R$: $\;p = RI_m^2\sin^2\omega t$, never negative, pulsing between 0 and $RI_m^2$ at **twice** the supply frequency, with **average** $\tfrac12 RI_m^2$.
(This is the RMS idea of the AC power chapter.)
```

```example Voltage and power for a sine current
:::given
$\given{i = 3\sin 100t}$ A in a $\given{4\ \Omega}$ resistor.
:::find
$v(t)$, $p(t)$ and the average power.
:::idea A resistor follows the current at each moment: voltage has the same shape. Power is a square, so it is never negative and has two humps in each cycle.
:::step $v = Ri$
$v = 4\times3\sin100t = 12\sin100t$ V
:::step $p = vi$
$p = 12\times3\sin^2 100t = 36\sin^2100t$ W
:::step Average of $\sin^2$ is $\tfrac12$
$P_{avg} = 36\times\tfrac12 = 18$ W
:::answer
$\ans{v = 12\sin100t\ \text{V},\ p = 36\sin^2 100t\ \text{W},\ P_{avg} = 18\ \text{W}}$. The power repeats at $200$ rad/s, twice the current's 100 rad/s.
:::more **Why twice the frequency?** $\sin^2x = \dfrac{1 - \cos2x}{2}$. In one full cycle the current has two humps: one forward, one backward. Both heat. So the power comes in 2 waves per cycle: $p = 18 - 18\cos200t$: around the average 18.

**With RMS:** $I = \dfrac{3}{\sqrt2}$, so $I^2R = \dfrac92\times4 = 18$ W ✓.

**Wrong turns**
- $9\times4 = 36$ W: used the peak value as if it were DC: that is the **largest** power, not the average.
- Average of the current is zero, so "no power": the heat does not ask for the direction.

**A lamp at 50 Hz** flickers 100 times a second: too fast for the eye; but a turning fan may seem to stand still under a tube light: the stroboscopic effect.
:::remember **Average of sin² is ½.**
```

## Resistors in series and in parallel

You will study network reduction fully in Chapter 2. Here is what you need now, with the reason.

- **Series** (same current $i$): the voltages add, $v = iR_1 + iR_2 + \dots = i(R_1 + R_2 + \dots)$. So the whole string acts as one resistor:
- **Parallel** (same voltage $v$): the currents add, $i = v/R_1 + v/R_2 + \dots = v(1/R_1 + 1/R_2 + \dots)$. So conductances add.

```formula
- Series: $R_{eq} = R_1 + R_2 + \dots$
- Parallel: $\dfrac{1}{R_{eq}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dots$ (i.e. $G_{eq} = G_1 + G_2 + \dots$); for two, $R_{eq} = \dfrac{R_1R_2}{R_1+R_2}$ (product over sum).
```

## Non-linear resistors

A non-linear resistor has a curved v–i rule, for example $V = kI^2$, or a resistance that depends on its own current, $R = a + bI$. Its ratio $V/I$ changes from point to point, so **Ohm's law with one fixed $R$ cannot be used**. But two facts are still true: the element obeys its own rule, and the rest of the circuit obeys its own rule. The actual current is the one value that satisfies **both** at once.

### Non-linear resistors: how to solve

1. Write the equation of the **rest of the circuit**. For a source $E$ with internal resistance $r$, the terminal voltage is $V = E - Ir$ (the **load line**, lesson 8).
2. Put the non-linear rule into it.
3. Solve the equation (often a quadratic).
4. **Throw away the impossible root**: a passive element must have $V$ and $I$ of the same sign (it absorbs power), and the current cannot exceed what the circuit can drive ($E/r$).

**Graphical way:** draw the load line $V = E - Ir$ and the element's curve on the same axes; the crossing point is the answer. This works even when the curve has no formula (only a measured graph).

![The source's load line V = 6 - I and the element's curve V = 2I squared cross at I = 1.5 A, V = 4.5 V](fig:c1-nonlinear-loadline)

```example A square-law resistor on a real source
:::given
A $\given{6\ \text{V}}$ source with internal resistance $\given{1\ \Omega}$ feeds a non-linear resistor with $\given{V = 2I^2}$.
:::find
The current, the voltage and the power in the resistor.
:::idea The source has its rule, the resistor has its own. The true answer must obey both: the point where the two lines cross.
:::step Rest of the circuit (load line)
$V = 6 - I\times1$
:::step Same $V$ in both rules
$6 - I = 2I^2$
:::step Bring everything to one side
$2I^2 + I - 6 = 0$
:::step Quadratic formula: $I = \dfrac{-1 \pm \sqrt{1 + 4\times2\times6}}{2\times2}$
$I = \dfrac{-1 \pm \sqrt{49}}{4} = \dfrac{-1 \pm 7}{4}$
:::step The two roots
$I = 6/4 = 1.5$ A or $I = -8/4 = -2$ A
:::step Reject $-2$ A: then $V = 2\times4 = +8$ V with $I < 0$, so $p = VI < 0$ (a passive element would be giving power)
keep $I = 1.5$ A
:::step $V = 2\times1.5^2$
$2\times2.25 = 4.5$ V
:::step Power $= VI$
$4.5\times1.5 = 6.75$ W
:::answer
$\ans{I = 1.5\ \text{A},\ V = 4.5\ \text{V},\ P = 6.75\ \text{W}}$. Check on the load line: $6 - 1.5 = 4.5$ ✓.
:::more **Without the quadratic:** try values in both rules.

| I | source: 6 − I | element: 2I² |
|---|---|---|
| 1 | 5 | 2 |
| 2 | 4 | 8 |
| 1.5 | **4.5** | **4.5** |

With four options in an exam this is the quickest way.

**Wrong turns**
- Forgetting the inner 1 Ω: $2I^2 = 6$: 1.73 A.
- Taking −2 A because "it also solves the equation". It would mean that the resistor pushes energy out: impossible.

**Resistance at this point:** static $4.5/1.5 = 3\ \Omega$; dynamic $dV/dI = 4I = 6\ \Omega$: twice as much, as always for a square law.

**Energy check:** source: $6\times1.5 = 9$ W; inside $1.5^2\times1 = 2.25$; element 6.75: sum 9 ✓.
:::remember **Two roots? Keep the one where the passive part takes power.**
```

```example A resistance that depends on its current
:::given
A resistor has $\given{R = (10 + I)\ \Omega}$, where $I$ is its current in amperes. It is connected to an ideal $\given{24\ \text{V}}$ source.
:::find
The current.
:::idea R changes with I, so put R = 10 + I into V = IR and solve. A quadratic gives two answers; only one makes sense.
:::step $V = IR$
$24 = I(10 + I)$
:::step Open the bracket and bring to one side
$I^2 + 10I - 24 = 0$
:::step Factorise: two numbers with product $-24$ and sum $10$ are $12$ and $-2$
$(I + 12)(I - 2) = 0$
:::step Roots
$I = 2$ A or $I = -12$ A
:::step Reject $-12$ A (it would make $R = 10 - 12 = -2\ \Omega$, impossible)
$I = 2$ A
:::answer
$\ans{I = 2\ \text{A}}$. Check: $R = 12\ \Omega$, and $2\times12 = 24$ V ✓.
:::more **Guess and check:** 24 = I × (10 + I). Try 2: $2\times12 = 24$ ✓. Finished in five seconds; always try small whole numbers before the formula.

**What sort of resistor is it?** One whose resistance grows with the current: like a lamp filament, which gets hot.

**Wrong turns**
- $I = 24/10 = 2.4$ A: this treats R as fixed at 10 Ω.
- Then "correcting" once: $24/12.4 = 1.94$, again: $24/11.94 = 2.01$ …: this comes nearer and nearer to 2. It is no mistake at all but a good method if no formula is at hand: calculate, correct, repeat (**iteration**). Load flow studies in power systems do nothing else, with thousands of unknowns.

**Power:** $24\times2 = 48$ W.
:::remember **A negative resistance: throw it away.**
```

## Summary of this lesson

```formula
| Idea | Formula / fact |
|---|---|
| Ohm's law | $v = Ri$, $G = 1/R$ |
| Resistance | $R = \rho l/A$; $J = \sigma E$, $\sigma = 1/\rho$ |
| Temperature | $R_T = R_{ref}[1 + \alpha_{ref}(T - T_{ref})]$; $1/\alpha_T = 1/\alpha_0 + T$; metals $\alpha > 0$ |
| Power | $p = i^2R = v^2/R \ge 0$ (always absorbs) |
| Rated device | $R = V_r^2/P_r$; lower watts ⇒ higher R |
| Series lamps | lower-watt lamp glows brighter; total power < each rating |
| Cable | conductor R adds in series; insulation R combines in parallel |
| Sine current | $p = RI_m^2\sin^2\omega t$, average $\tfrac12RI_m^2$, at twice the frequency |
| Non-linear | load line + element rule ⇒ solve; reject the impossible root |
```

## How the exam asks it

```remember
- Rated values give the **hot** resistance $V^2/P$.
- "Ohms per °C first", then divide by the resistance at the reference you want.
- Series ⇒ $i^2R$ (bigger R, more power); parallel ⇒ $v^2/R$ (smaller R, more power).
- Equal total power from the same supply ⇔ equal total resistance.
```

```watchout
- $\alpha$ must be used with the resistance **at its own reference** temperature.
- Insulation resistance **falls** with length; conductor resistance **rises**.
- For a non-linear element never write $I = E/(r + R)$ with a fixed $R$; solve with its own rule.
```

**Typical GATE-style question:** *Two bulbs, 100 W and 60 W, both rated 230 V, are connected in series across 230 V. The brighter one is (A) 100 W (B) 60 W (C) both equal (D) neither glows.* The 60 W bulb has the larger resistance ($V^2/P$), and in series both carry the same current, so it takes more power ($i^2R$). **Answer: (B).**
