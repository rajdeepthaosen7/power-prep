## Insulation resistance of a single-core cable

No insulation is perfect. A tiny **leakage** current always finds its way from the core to the earthed sheath. Which way does it go? Not along the cable, but straight **outwards**, from the core through the insulation to the sheath all round, because that is the shortest path between the two metals.

![Leakage flows radially outwards; one thin ring of insulation at radius x is a path of length dx and area 2πx l](fig:c-ps3-leak-rings)

The insulation is not a simple block, because the path gets wider as it goes out. So cut it into thin rings, like the rings of an onion. One ring at radius $x$ and thickness $dx$:

- the current crosses it, so its **length** (in the direction of the current) is $dx$;
- the current passes through its whole curved surface, so its **area** is the circumference times the cable length: $2\pi x\,l$.

With $R = \rho \times \text{length}/\text{area}$, one ring has resistance $dR = \dfrac{\rho\,dx}{2\pi x l}$. The current goes through every ring one after another, so the rings are **in series**: add them all from the core ($x = r$) to the sheath ($x = R$):

$$R_\text{ins} = \int_r^R \frac{\rho\,dx}{2\pi l\,x} = \frac{\rho}{2\pi l}\ln\frac{R}{r}$$

The $1/x$ tells a story: the inner rings are narrow, so they give most of the resistance; the outer rings are wide and add little. That is why the answer grows only as the **log** of the thickness. Doubling the insulation thickness does not double the resistance.

```formula
- $R_{\text{ins}} = \dfrac{\rho}{2\pi l}\ln\dfrac{R}{r}$
  - $\rho$ = resistivity of the insulation (Ω·m), $l$ = length, $r$ = core radius, $R$ = inner radius of the sheath ($R = r + t$, $t$ = insulation thickness).
- $R_{\text{ins}} \propto \dfrac{1}{l}$: **doubling the length halves the insulation resistance**, because a longer cable has more parallel leakage paths.
- Conductor resistance is the opposite: $R_{\text{cond}} = \dfrac{\rho_c l}{A}$ rises with length.
```

```example Worked example 1: insulation resistance
A single-core cable has a conductor diameter of 1 cm and insulation 0.4 cm thick. Resistivity of the insulation $5 \times 10^{12}$ Ω·m. Find the insulation resistance of 2 km. Take $\ln 1.8 = 0.588$.
:::given $\given{r = 0.5\ \text{cm}},\ \given{R = 0.9\ \text{cm}},\ \given{\rho = 5 \times 10^{12}\ \Omega\text{m}},\ \given{l = 2000\ \text{m}}$
:::find $R_{\text{ins}}$
:::idea The leak goes outward through the insulation. A longer cable has more places to leak.
:::step Ratio of radii.
$\dfrac{R}{r} = \dfrac{0.9}{0.5} = 1.8,\ \ln 1.8 = 0.588$
:::step $\dfrac{\rho}{2\pi l} = \dfrac{5 \times 10^{12}}{2\pi \times 2000}$.
$= \dfrac{5 \times 10^{12}}{12\,566} = 3.98 \times 10^{8}\ \Omega$
:::step Multiply.
$3.98 \times 10^{8} \times 0.588 = 2.34 \times 10^{8}\ \Omega$
:::answer $\ans{R_{\text{ins}} \approx 234\ \text{M}\Omega}$
:::more **A long hose with tiny pores:** twice the length, twice the pores: twice the leak: half the resistance.

**Wrong turns**
- R = 0.5 + 0.4 with 1 cm as the **radius**: 1.4/1: read diameter and radius carefully.
- $R \propto l$: 936 MΩ for 4 km: conductor thinking. Right: 117 MΩ.
- log₁₀.

**Where does ln come from?** Thin tubes one round the other: $dR = \dfrac{\rho\,dx}{2\pi xl}$: the inner tubes are narrow and count most.

**Ratio questions** (very common): "20 km has 50 MΩ, how much has 5 km?" 200 MΩ. "Conductor diameter and thickness changed": compare the ln.

**Test in the field:** a megger with 1 or 5 kV; good: some hundred MΩ per km. Wet insulation: a few MΩ. It also falls strongly with temperature: about half for each 10 °C: so note the temperature with each reading.
:::remember **R = ρ/(2πl)·ln(R/r). Longer: less.**
```

**Why longer means less resistance.** A longer cable gives the leakage current a longer strip of insulation to cross, side by side. It is like a leaky pipe: a pipe twice as long has twice as many places to leak, so twice the leakage at the same pressure. Twice the current at the same voltage means half the resistance. The conductor is the opposite, because there the current has to travel along the whole length.

## Cables joined together

![Two cables end to end: their conductor resistances are in series along the core, but their insulation resistances are in parallel, each leaking to the sheath](fig:c-ps3-ins-parallel)

```remember
- Two cables joined **in series** (end to end): their **conductor** resistances add, but their **insulation** resistances are in **parallel** (each cable leaks to its own sheath, side by side).
- So for cables of the same type: insulation resistance of a 10 km cable = $\tfrac{1}{10}$ of that of a 1 km cable.
```

```example Worked example 2: two cables in series
Cable 1: conductor 0.7 Ω, insulation 600 MΩ. Cable 2: conductor 0.5 Ω, insulation 900 MΩ. They are joined in series. Find the ratio (insulation resistance)/(conductor resistance).
:::given $\given{R_{c1} = 0.7},\ \given{R_{c2} = 0.5},\ \given{R_{i1} = 600\ \text{M}\Omega},\ \given{R_{i2} = 900\ \text{M}\Omega}$
:::find ratio
:::idea End to end, conductors are in series, but the leak paths lie side by side.
:::step Conductors in series.
$R_c = 0.7 + 0.5 = 1.2\ \Omega$
:::step Insulation in parallel.
$R_i = \dfrac{600 \times 900}{600 + 900} = 360\ \text{M}\Omega$
:::step Ratio.
$\dfrac{360 \times 10^6}{1.2}$
:::answer $\ans{3 \times 10^{8}\ (= 300 \times 10^{6})}$
:::more **Two hoses joined end to end:** the water has one long way, but the pores of both leak.

**Wrong turns**
- 1500/1.2: both added.
- 750 MΩ: the mean.

**In conductance:** $\frac{1}{600} + \frac{1}{900} = \frac{5}{1800}$ → 360 ✓.

**What if the cables lie in parallel** (both ends joined)? Conductors: 0.7 ∥ 0.5 = 0.292 Ω; insulation: also parallel: 360 MΩ. So the insulation is **always** in parallel.

**What can one read from the cables?** Same type: R_c·R_i would be the same for each: 420 and 450: nearly.

**Capacitances** of joined cables: add as well (parallel to the sheath): the same thinking.

**Exam habit:** ask for each quantity "in which direction does the current flow?" Along the cable: series. Outwards: parallel. Then no formula has to be remembered.
:::remember **Conductor adds, insulation in parallel.**
```

## Measuring insulation resistance

**Why a megger, and why at high voltage.** Insulation resistance is hundreds of megohms. With an ordinary 1.5 V ohmmeter, the current would be a few nanoamperes, too small to read. A megger has its own generator giving 500 V to 5 kV, which pushes a readable current through the insulation. It also tests the insulation at a voltage closer to what it meets in service, so a weak spot shows up.

```remember
- Insulation resistance is measured with a **megger** (insulation tester), usually at 500 V, 1 kV or more.
- **Voltmeter method** on a d.c. two-wire system: a voltmeter is put between one core and earth. It is in parallel with that core's insulation resistance, so it changes the circuit; work it out as a simple potential divider.
- **Live network method**: each main is earthed in turn through a high resistance $r$ and a milliammeter. Two readings give two equations for the two insulation resistances.
```

```example Worked example 3: voltmeter on a d.c. system
A 1000 V d.c. supply has two single-core leads with insulation resistances to earth of 4 MΩ (positive) and 6 MΩ (negative). A voltmeter of 50 kΩ is connected between the positive core and earth. Find its reading.
:::given $\given{V = 1000\ \text{V}},\ \given{R_+ = 4\ \text{M}\Omega},\ \given{R_- = 6\ \text{M}\Omega},\ \given{R_V = 50\ \text{k}\Omega}$
:::find voltmeter reading
:::idea The voltmeter bridges the good insulation. Nearly all voltage then stands over the other one.
:::step Voltmeter in parallel with 4 MΩ.
$4\ \text{M} \parallel 50\ \text{k} = \dfrac{4000 \times 50}{4050}\ \text{k} = 49.4\ \text{k}\Omega$
:::step The circuit is: positive core → (49.4 kΩ) → earth → (6 MΩ) → negative core. Divider:
$V_V = 1000 \times \dfrac{49.4}{49.4 + 6000}$
:::answer $\ans{V_V \approx 8.2\ \text{V}}$
:::more **An honest person between two giants:** the small meter pulls the core down to nearly earth potential.

**Wrong turns**
- 400 V: the divider 4 : 6 without the meter: this is the true voltage **before** it is connected.
- 1000 V.
- The 6 MΩ in parallel as well: the far side is −.

**So the reading is not wrong,** it is the new state: the meter has changed the system.

**What is it good for?** From two readings (+ to earth, − to earth) one finds both insulation resistances: a classic test for dc supplies in substations (220 V battery): nobody has to switch off. Formulas: $R_+ = R_V\dfrac{V - V_1 - V_2}{V_2}$, $R_- = R_V\dfrac{V - V_1 - V_2}{V_1}$.

**Check:** $V_1 = 8.2$ (at +), $V_2 = 1000\times\dfrac{49.6}{49.6 + 4000} = 12.2$: $R_+ = 50\,\text k\times\dfrac{979.6}{12.2} = 4.0$ MΩ ✓.
:::remember **It is a simple divider: 49 kΩ against 6 MΩ.**
```

```watchout
- Insulation resistance falls as length rises ($\propto 1/l$); conductor resistance rises ($\propto l$).
- Use the **natural log** of $R/r$, and take $R$ = core radius + insulation thickness.
```

## Summary of this topic

- $R_{\text{ins}} = \dfrac{\rho}{2\pi l}\ln\dfrac{R}{r}$, inversely proportional to length.
- Leakage is radial: thin rings in series, each $\rho\,dx/(2\pi x l)$, give the log.
- Cables in series: conductor resistances add, insulation resistances are in parallel.
- Measured with a megger; voltmeter readings are worked out as a potential divider.

## How the exam asks it

```remember
- $R = \dfrac{\rho}{2\pi l}\ln\dfrac{R}{r}$: insulation resistance falls as the cable gets **longer**.
- Cables joined end to end: their insulation resistances are in **parallel**.
- Measured with a megger.
```

**Typical GATE-style question:** *"If the length of a cable is doubled, its insulation resistance…"* **Halves.**
