## What corona is

Air is normally an insulator. But air always holds a few stray free electrons (made by cosmic rays and natural radioactivity). In a strong electric field, such an electron speeds up between collisions with air molecules. If the field is strong enough, it hits a molecule hard enough to knock out another electron. Now there are two, then four, then eight: an **avalanche**. The air in that region becomes **ionised** and partly conducting.

In ordinary air this needs a field of about **30 kV/cm peak, or 21.1 kV/cm rms** (at 25 °C and normal pressure). The field is strongest right at the surface of a conductor, so that is where it happens first. When the surface field goes above this value, a thin layer of air round the conductor breaks down. This is **corona**.

```remember
Signs of corona:
- a faint **violet glow** round the conductors (seen at night);
- a **hissing** (buzzing) sound;
- smell of **ozone**;
- **power loss**, and a non-sinusoidal charging current (rich in third harmonics);
- **radio and TV interference** (radio influence voltage, RIV), and interference with nearby telephone lines.
```

Each sign comes from the avalanches. The glow is light given off when knocked-about molecules settle down. The hiss is the sound of millions of tiny sparks. Ozone ($O_3$) forms when oxygen molecules are split and rejoin in threes. The loss is the energy spent accelerating the electrons. And each tiny spark is a small burst of current that sends out radio noise.

## Where the surface field comes from

![The field falls as 1/x away from the conductor; only the thin layer of air where it is above about 30 kV/cm peak breaks down](fig:c-ps2-field)

Let each conductor carry a charge $q$ per metre. By Gauss's law, the field at distance $x$ from the centre of a long round wire spreads over a cylinder of area $2\pi x$ per metre:

$$E(x) = \frac{q}{2\pi\varepsilon_0\,x}$$

The voltage of a conductor to neutral, for two or three conductors spaced $d$ apart (the same result as chapter 5's capacitance), is

$$V = \frac{q}{2\pi\varepsilon_0}\ln\frac{d}{r} \quad\Rightarrow\quad \frac{q}{2\pi\varepsilon_0} = \frac{V}{\ln(d/r)}$$

Put this into $E(x)$:

$$E(x) = \frac{V}{x\,\ln(d/r)}$$

The field is largest where $x$ is smallest, at the surface $x = r$:

$$g_\text{surface} = \frac{V}{r\ln(d/r)}$$

Corona starts when this reaches $g_0$, the breakdown strength of air. Setting $g_\text{surface} = g_0$ and solving for $V$ gives the **critical disruptive voltage**:

$$V_d = g_0\, r\ln\frac{d}{r}$$

This explains at once why a **thin wire** gets corona more easily. Its charge sits on a small surface, so the field there is concentrated, just as pressing with a pin point hurts where a thumb does not.

### Two correction factors

**Rough surface, $m_0$.** A stranded conductor is not a smooth cylinder. Each strand is a small curve of radius much less than $r$, and on top of each strand the field is pushed higher than on a smooth surface of radius $r$. Dirt and scratches are tiny points that do the same. So corona starts at a lower voltage. The factor $m_0$ (1 for a polished wire, about 0.8 to 0.87 for stranded) scales $V_d$ down.

**Thin air, $\delta$.** In thinner air, molecules are further apart, so an electron runs further between collisions and picks up more energy from the same field. It ionises more easily. So the breakdown strength is proportional to the air density. By the gas law, density is proportional to pressure ÷ absolute temperature. Measure it relative to 76 cm of mercury and 25 °C (298 K):

$$\delta = \frac{b}{76}\times\frac{298}{273 + t} = \frac{3.92\,b}{273 + t}$$

## Critical voltages

```formula
- **Critical disruptive voltage** (corona just starts; no glow yet): $V_d = m_0\,g_0\,\delta\,r\ln\dfrac{d}{r}$ kV (rms, to neutral)
  - $g_0 = 21.1$ kV/cm rms (breakdown strength of air), $r$ = conductor radius (cm), $d$ = spacing (cm);
  - $m_0$ = irregularity factor: 1 for a polished smooth wire, about 0.8–0.87 for stranded conductors;
  - $\delta$ = air density factor $= \dfrac{3.92\,b}{273 + t}$ ($b$ = pressure in cm of mercury, $t$ in °C); $\delta = 1$ at 25 °C and 76 cm.
- **Visual critical voltage** (the glow appears): $V_v = m_v\,g_0\,\delta\,r\left(1 + \dfrac{0.3}{\sqrt{\delta r}}\right)\ln\dfrac{d}{r}$, a little higher than $V_d$.
- **Peek's formula** for the power loss (fair weather):
  $$P = \frac{242.2}{\delta}(f + 25)\sqrt{\frac{r}{d}}\,(V - V_d)^2 \times 10^{-5}\ \text{kW/km/phase}$$
  So the loss is proportional to $(f + 25)$ and to $(V - V_d)^2$.
```

**Why the glow needs a higher voltage.** At $V_d$ only the air touching the surface is at breakdown, and that layer is too thin to see. To get a visible glow, the field must stay above $g_0$ for some distance out into the air, so the surface field must be a bit higher than $g_0$. The extra factor $(1 + 0.3/\sqrt{\delta r})$ is bigger for a thin wire, because the field near a thin wire falls off faster with distance, so it needs more extra push to keep the field high over that distance.

**Where Peek's formula comes from.** F. W. Peek found it by measurement on test lines, not from theory, but its shape makes sense. Below $V_d$ there is no ionised layer and no loss. Above it, both the thickness of the ionised layer and the current flowing through it grow with the excess voltage $(V - V_d)$, so the power (excess × current) grows roughly as its square. Loss also happens every half cycle, so more cycles per second means more loss, which is the $(f + 25)$ factor.

![Corona loss is zero up to Vd and then rises as the square of the excess voltage](fig:c-ps2-corona-loss)

```example Worked example 1: corona loss at another frequency
A line has a corona loss of 1 kW/km per phase at 50 Hz. Find the loss at 60 Hz, all else the same.
:::given $\given{P_{50} = 1\ \text{kW/km/phase}}$
:::find $P_{60}$
:::idea Each half cycle the air glows a little. More cycles, more loss, and the 25 is from Peek's tests.
:::step Peek: loss $\propto (f + 25)$.
$\dfrac{P_{60}}{P_{50}} = \dfrac{60 + 25}{50 + 25} = \dfrac{85}{75}$
:::step Multiply.
$P_{60} = 1 \times 1.133$
:::answer $\ans{P_{60} \approx 1.13\ \text{kW/km per phase}}$
:::more **Why +25 and not only f?** Even at f = 0 (dc) there is a loss: 25/75 = a third. So dc lines have much less corona loss: exam sentence.

**Wrong turns**
- 1.2: loss ∝ f.
- 1.44: ∝ f² (that is eddy current loss in iron).

**The whole formula:** $P = 242.2\,\dfrac{f + 25}{\delta}\sqrt{\dfrac rd}\,(V_{ph} - V_d)^2\times10^{-5}$ kW/km per phase. What to take from it: the loss grows with the square of the voltage **above** $V_d$: below it there is none.

**Change one thing:** $V_{ph} = 1.1V_d$ → $1.2V_d$: (0.2/0.1)²: four times.

**For three phases:** × 3; line of 100 km: 300 kW → 340 kW.

**In rain** the loss may be ten times higher: you hear the line hum and crackle.

**Good side of corona:** it dampens lightning surges, since a surge loses its energy in the glow.
:::remember **P ∝ (f + 25).**
```

```example Worked example 2: critical disruptive voltage
A three-phase line has conductors of radius 1 cm placed 100 cm apart (equilateral). Take $m_0 = 0.9$, $\delta = 1$ and $\ln 100 = 4.6$. Find the critical disruptive line voltage.
:::given $\given{r = 1\ \text{cm}},\ \given{d = 100\ \text{cm}},\ \given{m_0 = 0.9},\ \given{\delta = 1}$
:::find $V_d$ (line value)
:::idea The field is strongest at the wire's skin. When it breaks the air there, corona starts.
:::step Phase value.
$V_d = 0.9 \times 21.1 \times 1 \times 1 \times \ln 100 = 18.99 \times 4.6 \approx 87.4\ \text{kV}$
:::step Line value $= \sqrt3 \times$ phase value.
$\sqrt3 \times 87.4 \approx 151\ \text{kV}$
:::answer $\ans{V_{d,\text{line}} \approx 151\ \text{kV}}$
:::more **Why ln(d/r)?** The field at the skin is $\dfrac{V}{r\ln(d/r)}$. Set it equal to 21.1 kV/cm (rms; 30 is the peak) and solve for V ✓.

**Wrong turns**
- 30 instead of 21.1: gives the peak: ÷ √2.
- Line and phase mixed: Peek's formula gives the phase value.
- log₁₀ instead of ln: 2.3 times too small.
- d and r in different units: only the ratio matters in the ln, but the r in front must be in cm.

**Does this line suit 132 kV?** 151 > 132: yes, with 14% reserve. For 220 kV: no: thicker wires or bundles.

**Visual corona** (the glow you can see) starts later: $V_v = V_d\left(1 + \dfrac{0.3}{\sqrt{\delta r}}\right)$ = 1.3 times (with its own surface factor).

**$m_0$:** smooth 1, stranded 0.8 to 0.9, dirty or weathered less. New lines often hum in the first months, until grease and burrs are gone.
:::remember **V_d = 21.1·m₀δ·r·ln(d/r), phase rms, r in cm.**
```

```example Worked example 3: the same line in the hills
The line of example 2 is built at a hill site where the pressure is 65 cm of mercury and the temperature is 15 °C.
:::given $\given{b = 65\ \text{cm}},\ \given{t = 15\ ^\circ\text{C}}$
:::find $\delta$ and the new $V_d$ (line value)
:::idea Up in the hills the air is thinner and breaks sooner.
:::step Air density factor.
$\delta = \dfrac{3.92 \times 65}{273 + 15} = \dfrac{254.8}{288} = 0.885$
:::step $V_d$ is proportional to $\delta$.
$151 \times 0.885 \approx 134\ \text{kV}$
:::answer $\ans{\delta \approx 0.885}$, so corona now starts at about $\ans{134\ \text{kV}}$ instead of 151 kV. Thin air is why hill lines need fatter conductors.
:::more **Mountain air:** in thin air electrons fly farther before they hit something: they collect more energy and break the air sooner.

**Wrong turns**
- 1/δ: 171 kV: "less air, less trouble".
- Temperature in °C alone in the denominator.
- 76 cm and 25 °C: $\delta = \dfrac{3.92\times76}{298} = 1.0$ ✓: this is the reference.

**How high is 65 cm?** About 1300 m above the sea. A town at 700 m has about 70 cm: δ ≈ 0.93.

**What does it mean for a 132 kV line?** 134 kV: just on the edge: on a hot day (35 °C: δ = 0.827: 125 kV) it would glow. So thicker conductors there, about r = 1.2 cm.

**In practice** all insulation in air suffers in the same way: switchgear for more than 1000 m above the sea needs longer distances: "altitude correction". The same with motors: thin air cools less: derating.
:::remember **δ = 3.92b/(273 + t); V_d ∝ δ.**
```

## How big should the conductor be?

![For a fixed spacing d, Vd is proportional to r ln(d/r), which is largest at r = d/e](fig:c-ps2-vd-max)

For a fixed spacing, $V_d \propto r\ln(d/r)$. Make $r$ bigger and two things happen: $r$ itself grows (good, the charge spreads over a bigger surface), but $\ln(d/r)$ shrinks (the conductors are getting closer to touching each other). Find where they balance by setting the slope to zero:

$$\frac{d}{dr}\left[r\ln\frac{d}{r}\right] = \ln\frac{d}{r} - 1 = 0 \quad\Rightarrow\quad r = \frac{d}{e}$$

In real lines $r$ is a centimetre or two and $d$ is several metres, so $r \ll d/e$. We are always far up the rising side of the curve, where **a bigger radius always helps**.

```example Worked example 4: doubling the radius
:::given
Spacing 100 cm. Compare $r = 0.5$ cm with $r = 1$ cm ($\ln 200 = 5.30$, $\ln 100 = 4.61$).
:::find
How much $V_d$ rises.
:::idea A thick wire has a gentle curve and so a weaker field at its skin.
:::step $r \ln(d/r)$ for the thin wire
$0.5 \times 5.30 = 2.65$
:::step $r \ln(d/r)$ for the thick wire
$1 \times 4.61 = 4.61$
:::step Ratio
4.61 / 2.65 = 1.74
:::answer
Doubling the radius raises the corona starting voltage by about **74%**. This is why EHV lines use thick ACSR, hollow conductors and bundles.
:::more **A needle and a football:** from a needle the charge jumps off easily, from a ball not.

**Wrong turns**
- Twice: r forgotten in the ln.
- 13% less: only the ln looked at: 4.61/5.30.

**Spacing instead?** From 100 to 200 cm with r = 0.5: ln 400 = 5.99 instead of 5.30: +13% only. So more distance helps little, more radius much: compare 74% with 13%: an exam question on "best way to reduce corona".

**Why not a solid thick wire?** Radius × 2 = 4 times the metal: too dear. So: ACSR (steel core and filler make it thick), hollow conductors, and best **bundles**: two to four wires at 30 to 45 cm act like one of 5 to 15 cm radius. A bundle also lowers the reactance and raises the load limit: three gains at once.

**In India:** 220 kV single, 400 kV twin or quad, 765 kV four to six.
:::remember **V_d ∝ r ln(d/r). So bundles.**
```

```remember
- For a fixed spacing $d$, $V_d \propto r\ln(d/r)$. It is largest when $\ln(d/r) = 1$, i.e. **$r = d/e$**.
```

## Factors that affect corona

```formula
| Factor | Effect |
|---|---|
| **Line voltage** | the main cause; no corona below $V_d$, and loss rises as $(V - V_d)^2$ |
| **Conductor size** | larger radius → lower surface gradient → less corona |
| **Spacing** | larger spacing → less corona (but only through $\ln(d/r)$) |
| **Surface condition** | rough, dirty or stranded surface (low $m_0$) → more corona |
| **Atmosphere** | low air density (hills, high temperature) → more corona; rain, fog, snow, smoke → more corona |
| **Frequency and waveform** | loss rises with frequency $(f + 25)$; peaky waveforms raise it |
| **Position** | in a flat (horizontal) arrangement the **middle conductor** has the highest gradient and the most corona |
```

Each row follows from $g = V/(r\ln(d/r))$ and the avalanche picture:

- **Spacing** helps only weakly, because it sits inside a logarithm: doubling $d$ from 100 to 200 cm only raises $\ln(d/r)$ from 4.6 to 5.3.
- **Rain** puts water drops on the wire. Each drop is a little point that pushes the local field up, so corona starts lower.
- **The middle conductor** of a flat line has close neighbours on **both** sides; an outer conductor has one close neighbour and one far away. The middle one therefore holds more charge for the same voltage, so its surface field is higher.
- **The load current** does not matter at all. Corona is caused by the **electric** field, which comes from the voltage (charge). Current flowing along the wire makes a magnetic field, which does not ionise air.

```remember
- The **current** in the conductor (the load) does **not** affect corona; corona depends on **voltage**, not current.
- The **length** of the conductor does not change whether corona starts (it only scales the total loss).
- **Height** above ground has a small effect (it changes the field slightly).
```

## Good and bad effects

```remember
- **Bad**: power loss; ozone corrodes the conductor; radio/TV and telephone interference; non-sinusoidal current and voltage drop.
- **Good**: corona makes the air around the conductor conduct, which increases the effective conductor size and lowers the stress between conductors; it **attenuates (reduces) lightning and switching surges** travelling along the line, acting like a safety valve.
```

**Why corona tames surges.** A lightning surge pushes the voltage far above $V_d$. Corona then bursts out round the conductor and, by Peek's formula, the loss grows as the square of that excess, so it soaks energy out of the top of the surge fastest. The ionised sheath also makes the conductor act fatter, which raises its capacitance and slows the steep front of the wave. Like a pressure-relief valve on a boiler, it does nothing at normal pressure and opens only when the pressure is too high.

## Ways to reduce corona

![One conductor of radius r against a four-conductor bundle, which behaves like one conductor of much larger radius](fig:c-ps2-bundle)

```remember
- Use **larger-diameter conductors**: ACSR, hollow conductors (more radius for the same metal).
- Use **bundled conductors**: two, three or four sub-conductors per phase. The bundle behaves like one conductor of much larger radius.
- Increase the **spacing** between conductors (limited by tower cost).
- Keep the surfaces **smooth**; avoid sharp points on hardware; fit **corona (grading) rings** at the line end of insulator strings.
```

**Why a bundle works.** The phase's charge is shared among the sub-conductors, so each carries only a part of it. Seen from a few metres away, the group acts like one big conductor whose radius is close to the size of the bundle itself (tens of centimetres, not one or two). That big "effective radius" lowers the field at every sub-conductor's surface. It costs much less than one solid conductor that thick would.

```formula
| Advantages of bundled conductors |
|---|
| lower surface voltage gradient → **less corona loss and less radio interference** |
| **lower inductive reactance, higher capacitance** (larger GMR) |
| **lower surge impedance** → higher surge impedance loading, more power can be sent |
| **more current-carrying capacity** than one conductor of the same total area (less skin effect, better cooling) |
```

```watchout
- Bundling **reduces** the voltage gradient; an option saying "increased voltage gradient" is not an advantage.
- Corona loss is **more** in hilly areas (thin air), not less.
- Rain **increases** corona loss.
- Bundled conductors are used mainly to **reduce corona**, not to reduce sag or increase mechanical strength.
- $g_0 = 30$ kV/cm is the **peak** value; in the formula with rms voltages use **21.1 kV/cm** (= 30/√2).
```

## Summary of this topic

- Corona = avalanche ionisation of air near a conductor when the surface field exceeds about 21.1 kV/cm rms.
- Gauss: $E = V/(x\ln(d/r))$, largest at the surface, so $V_d = m_0g_0\delta r\ln(d/r)$.
- $\delta \propto$ pressure ÷ absolute temperature: thin air ionises more easily.
- $V_d$ is largest at $r = d/e$; real lines are far below that, so a bigger radius always helps.
- Loss $\propto (f + 25)(V - V_d)^2$ (Peek, by measurement).
- More corona: higher voltage, thinner conductor, rough surface, thin or wet air, middle conductor.
- Remedies: bigger diameter, hollow, bundled conductors, more spacing, smooth hardware.

## How the exam asks it

```remember
- Corona: air around the conductor ionises, giving a violet glow, hissing, ozone and loss.
- Disruptive critical voltage $V_c = m_0 g_0 \delta r \ln(d/r)$; visual critical voltage is higher.
- Peek's loss $\propto (f + 25)\sqrt{r/d}\,(V - V_c)^2$.
- Reduce corona with a **larger diameter** or **bundled conductors**; more in bad weather and at high altitude (low air density).
```

**Typical GATE-style question:** *"Bundled conductors are used in EHV lines mainly to…"* **Reduce corona** (and line reactance).
