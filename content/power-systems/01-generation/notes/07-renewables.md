## Renewable and non-renewable sources

A source is **renewable** if nature refills it as fast as we use it: **solar, wind, hydro, geothermal, tidal, wave, biomass**. Most of these are the sun's energy in disguise: the sun heats the air (wind), lifts the water (hydro) and grows the plants (biomass).

A source is **non-renewable** if there is a fixed stock in the earth that will run out: **coal, oil, natural gas** and **nuclear fuel** (uranium, thorium).

```watchout
Nuclear is *clean* (no CO₂ while running) but it is **not renewable**. Geothermal (heat from inside the earth) **is** renewable.
```

## Solar photovoltaic (PV) power

### How a solar cell works

A solar cell is a large **p-n junction** (diode) of silicon. When light (photons) falls on it, each photon with enough energy frees an electron and leaves a hole. The junction has a built-in electric field, like a slope at the boundary. Freed electrons roll down the slope to the n side and holes to the p side. If an external load is connected, the electrons go round the outside circuit to get back: a current flows. This **light-generated current** $I_L$ is proportional to the light falling on the cell, because each photon frees (at most) one electron: twice the light, twice the freed electrons.

### The equivalent circuit

![Equivalent circuit of a PV cell: light-generated current source, diode, shunt resistance and series resistance](fig:c-ps1-pv-circuit)

Each part of the circuit stands for something real in the cell:

- **Current source $I_L$:** the light-generated (photo) current.
- **Diode:** the p-n junction itself. The cell's own voltage pushes the junction forward, so part of $I_L$ leaks back through it: $I_D = I_0\left(e^{V/V_T}-1\right)$.
- **$I_0$, the reverse saturation current,** is produced by heat (thermally generated carriers). It flows even when there is no light at all, so it is called the **dark current**.
- **Shunt resistance $R_{sh}$:** leakage paths across the junction (edges, defects).
- **Series resistance $R_s$:** resistance of the silicon, contacts and wires.

Kirchhoff's current law at the top node: the light current splits three ways, into the diode, into $R_{sh}$, and out to the load.

```formula
$$I = I_L - I_D - I_{sh}$$
```

**For more power** we want:

- $I_L$ **as large as possible** (more light, better cell);
- $R_s$ **as small as possible**: the whole output current flows through $R_s$, so any resistance there wastes $I^2R_s$ and drops voltage before it reaches the terminals;
- $R_{sh}$ **as large as possible**: $R_{sh}$ is a leak sitting right across the cell; a small $R_{sh}$ lets current go round inside the cell instead of out to the load. A large $R_{sh}$ is a well-sealed leak.

An ideal cell has $R_s = 0$ and $R_{sh} = \infty$.

### The I-V curve and the key numbers

![I-V curve of a solar cell, with the maximum power point](fig:c-ps1-pv-iv)

- **Short-circuit current $I_{sc}$:** current with the output shorted ($V = 0$). With no voltage, the diode takes nothing, so almost all of $I_L$ comes out: $I_{sc} \approx I_L$.
- **Open-circuit voltage $V_{oc}$:** voltage with no load ($I = 0$). All of $I_L$ now goes back through the diode, and the voltage rises until the diode takes it all. A silicon diode conducts strongly at about 0.6 V, so $V_{oc}$ is about **0.5–0.6 V** for one silicon cell.
- **Maximum power point (MPP):** the point $(V_{mp}, I_{mp})$ where $V\times I$ is largest: the biggest rectangle that fits under the curve. At the short-circuit end the voltage is zero and at the open-circuit end the current is zero, so the power is zero at both ends and largest at the "knee" in between. Inverters use **MPPT** (maximum power point tracking) to keep the panel there.

**Why the output falls when the cell gets hot:** heat makes more thermal carriers, so the dark current $I_0$ rises steeply. A bigger diode leak means the voltage at which the diode swallows all of $I_L$ is lower: $V_{oc}$ falls (roughly 2 mV per °C per cell). The current hardly changes, so the power falls. Panels give more on a cold, sunny day than on a hot one.

```formula
**Fill factor:**
$$FF = \frac{V_{mp}\,I_{mp}}{V_{oc}\,I_{sc}} \qquad\Rightarrow\qquad P_{max} = FF\times V_{oc}\times I_{sc}$$
```

The bottom line $V_{oc}I_{sc}$ is the area of the rectangle drawn to the two ends of the curve, a power the cell can never reach. The top line is the largest rectangle that really fits under the curve. So the fill factor shows how "square" the I-V curve is. Good silicon cells have $FF \approx 0.7$–$0.85$. A big $R_s$ or a small $R_{sh}$ rounds off the knee and lowers it.

**Efficiency** $= P_{max}/(\text{irradiance}\times\text{area})$; commercial panels are about 18–22 %.

### Cells in series and parallel

- Cells in **series** add their **voltages** (same current), like batteries placed end to end in a torch.
- Cells in **parallel** add their **currents** (same voltage), like more taps filling one tank.

One cell gives only about 0.5 V, far too little to be useful. So a **module** (panel) is usually 36, 60 or 72 cells in series; many modules make an **array**.

```example A 36-cell module
:::given
36 cells in series. Each cell: $V_{oc} = 0.6$ V, $I_{sc} = 5$ A. Fill factor = 0.75. $V_{mp} = 0.8\,V_{oc}$.
:::find
Module $V_{oc}$, $I_{sc}$, maximum power and $I_{mp}$.
:::idea Cells in a row add their voltage like torch batteries; the current stays. The curve is not a full rectangle, hence the fill factor.
:::step Series cells add voltage, keep current
V_oc = 36 × 0.6 = 21.6 V; I_sc = 5 A
:::step Maximum power
P_max = FF × V_oc × I_sc = 0.75 × 21.6 × 5 = 81 W
:::step Current at the maximum power point
I_mp = P_max / V_mp = FF × I_sc / (V_mp/V_oc) = 0.75 × 5 / 0.8
:::answer
$V_{oc} = 21.6$ V, $I_{sc} = 5$ A, $P_{max} =$ **81 W**, $I_{mp} = 4.69$ A. Note that the number of cells cancels out of $I_{mp}$: $0.75/0.8 = 15/16$, and $5 \times 15/16 = 4.69$.
:::more **Torches in a row:** 36 small cells of 0.6 V: enough to charge a 12 V battery, even when it is hot (each degree takes 0.3 to 0.4%).

**Wrong turns**
- Current × 36: that is for parallel.
- Power = 21.6 × 5 = 108 W: both never appear together: fill factor.

**At the working point:** 17.3 V × 4.69 A = 81 ✓.

**One cell in the shade:** the whole string is blocked: like a kink in a hose. Therefore bypass diodes across each group of 18 or 20 cells.

**A house with 3 kW:** 37 such modules (today 6 to 8 large ones of 400 to 500 W).

**Efficiency:** area 0.5 m² in 1000 W/m²: $81/500 = 16\%$.

**Daily energy:** 81 W × about 5 sun hours: 0.4 kWh: one fan for a day.
:::remember **P_max = FF·V_oc·I_sc.**
```

## Wind power

### Power in the wind

Air of density $\rho$ moving at speed $V$ through an area $A$ carries kinetic energy. Count one second:

1. The air that passes in one second fills a cylinder of cross-section $A$ and length $V$ (it moves $V$ metres in that second). Its volume is $AV$ and its mass is $\rho A V$.
2. Each kilogram carries kinetic energy $\tfrac12V^2$.
3. So the energy per second (power) is $\rho AV\times\tfrac12V^2$.

```formula
$$P = \tfrac12\,\rho\,A\,V^3$$
With $A = \pi D^2/4$ for a rotor of diameter $D$:
- $P \propto V^3$: **double the wind speed → 8 times the power**;
- $P \propto D^2$: double the rotor diameter → 4 times the power.
```

The cube is the key fact: one $V$ comes from "more air arrives each second", and $V^2$ from "each kilogram carries more energy". That is why wind farms are placed with such care: a site with 20 % more wind speed gives $1.2^3 \approx 1.7$ times the energy.

```example Power from a small turbine
:::given
Air density 1.2 kg/m³, swept area 100 m², wind speed 10 m/s, power coefficient of the turbine 0.4.
:::find
Power in the wind and power from the turbine.
:::idea The wind's energy comes from air mass and speed. A turbine may take only a part, never above 59 %.
:::step P = ½ρAV³
0.5 × 1.2 × 100 × 10³ = 0.5 × 1.2 × 100 × 1000 = 60 000 W
:::step Turbine takes Cp of it
0.4 × 60 kW
:::answer
Power in the wind = 60 kW; turbine output = **24 kW**.
:::more **Why the cube?** Twice the wind: twice as much air per second, and each kilogram has four times the energy: 8.

**Wrong turns**
- V² instead of V³.
- Taking the diameter for the area: A = πD²/4: 100 m² is D = 11.3 m.
- km/h: 36 km/h = 10 m/s.

**Why at most 59%?** If one took all the energy, the air would stand still behind the wheel and block the way. The best is to slow it down to a third: Betz: 16/27.

**Today's big ones:** D = 150 m, 12 m/s, Cp 0.42: $0.5\times1.2\times17\,670\times1728\times0.42 = 7.7$ MW.

**Tip speed ratio** about 7: the tips fly at 80 m/s.

**In electricity:** the generator is a DFIG or a PM synchronous machine with converter.
:::remember **P = ½ρAV³·C_p.**
```

```example 10 % more wind
:::given
Wind speed rises by 10 %.
:::find
Change in power.
:::idea Faster wind brings more air **and** each bit has more energy: the cube.
:::step Power ∝ V³
1.1³ = 1.331
:::answer
Power rises by about **33 %**.
:::more **Quick rule:** small change × 3: +10% → a bit more than 30 ✓. −10%: $0.729$: 27% less.

**Wrong turns**
- 10% or 21%.

**What follows from it?** The place decides. A site with 8 m/s gives $\left(\frac86\right)^3 = 2.4$ times as much as one with 6 m/s. That is why one builds high towers: the wind at 100 m is about 25 to 35% faster than at 20 m: twice the energy.

**And the average wind is not enough:** 5 m/s all day gives 125; half the day 10 and half 0: $\frac12\times1000 = 500$: four times as much with the same average! So one needs the distribution of the wind, not only its mean.

**Above the rated wind** (about 12 m/s) the blades are turned away: power stays constant; above 25 m/s: stop.
:::remember **+10 % wind = +33 % power.**
```

### The Betz limit, and why it is 16/27

Why can a turbine not take all the energy? If it did, the air behind it would stop dead. Stopped air would pile up and block the new air coming in, so no more air could pass, and the power would be zero. If the turbine takes nothing, the air passes untouched and again the power is zero. The best lies in between: slow the air **some**, but keep it moving.

Let the turbine slow the wind by a fraction $a$ at the rotor, so the air passes through the rotor at $V(1-a)$. A standard result of fluid flow says the slowing happens half before and half after the rotor, so far behind the turbine the air moves at $V(1-2a)$.

1. **Mass of air per second through the rotor:** $\rho A V(1-a)$.
2. **Kinetic energy each kilogram loses:** $\tfrac12V^2 - \tfrac12V^2(1-2a)^2 = \tfrac12V^2\left[1-(1-2a)^2\right] = \tfrac12V^2\cdot4a(1-a)$.
3. **Power taken:** multiply the two:
$$P = \rho A V(1-a)\times\tfrac12V^2\cdot4a(1-a) = \tfrac12\rho AV^3\times4a(1-a)^2$$

So the fraction taken, the **power coefficient**, is $C_p = 4a(1-a)^2$.

![Power coefficient against the slowing-down factor a: largest, 16/27, at a = 1/3](fig:c-ps1-betz)

**Find the best $a$:** the slope of $a(1-a)^2$ is $(1-a)^2 - 2a(1-a) = (1-a)(1-3a)$. It is zero at $a = 1/3$. Then

$$C_p = 4\cdot\frac13\cdot\left(\frac23\right)^2 = \frac43\cdot\frac49 = \frac{16}{27}$$

```formula
$$C_{p,\max} = \frac{16}{27} \approx 0.593 \quad (\text{Betz limit, } 59.3\,\%)$$
```

Real turbines reach about 0.4–0.5, because of friction, the wake behind the blades and the gaps between them.

### Tip speed ratio

```formula
$$\lambda = \frac{\text{speed of the blade tip}}{\text{wind speed}} = \frac{\omega R}{V}$$
```

The **tip speed (tip speed ratio) is the single most important design parameter** of a wind turbine: the power coefficient $C_p$ depends on it, and each rotor design gives its best $C_p$ at one particular tip speed ratio.

**Why is there a best speed?** If the rotor turns too slowly, much of the wind slips through the gaps between the blades untouched. If it turns too fast, the spinning blades look to the wind like a solid disc, and the air spills around the rotor instead of through it. In between, the blades meet just the right amount of air. Modern three-blade turbines work best at $\lambda \approx 6$–$8$; the controller changes the rotor speed to keep near this value.

### Lift type and drag type turbines

- **Lift type** (modern horizontal-axis propeller turbines, Darrieus): blades work like aircraft wings. The wind flowing past the curved blade pushes it **sideways**, so the blade can move much **faster than the wind** (tips at 6–8 times the wind speed). **High speed, low torque**, high efficiency: used for electricity.
- **Drag type** (Savonius, cup anemometer, old multi-blade water-pumping windmills): the wind simply pushes the blades, like a hand pushing a door. A blade being pushed can never move faster than the wind pushing it (it would run away from the push). So they have **low speed and high (starting) torque**: good for water pumping, poor for generators, which want speed.

### Speeds on the power curve

![Power curve of a wind turbine: nothing below cut-in, rising as the cube up to rated, held flat, then stopped at cut-out](fig:c-ps1-wind-curve)

- **Cut-in speed:** the turbine starts producing power (about 3–4 m/s). Below this, the wind has too little power (remember $V^3$) to beat friction.
- **Rated speed:** the turbine reaches its rated power. Above this, the blades are turned (pitched) to spill the extra wind, so the generator is not overloaded.
- **Cut-out (furling) speed:** the turbine is stopped to save it from damage (about 25 m/s).

## Other renewable sources (one-liners)

- **Tidal:** uses the rise and fall of the sea. Fully **predictable** (tides follow the moon), but possible only at a few coastal sites and output varies over the day.
- **Geothermal:** heat from hot rocks under the ground makes steam. Runs steadily round the clock (very high capacity factor), so it is the **most reliable** of these renewables, but only in special places.
- **Biomass:** burning plant and animal waste (bagasse in sugar mills, rice husk); can be run like a small steam plant.
- **Wave, ocean thermal (OTEC):** still small.

## Reliability of renewable sources

| Source | Can we predict it? | Reliability |
|---|---|---|
| Geothermal | steady all the time | highest |
| Tidal | yes, exactly (tide tables) | high, but varies in a known way |
| Solar | mostly (day/night known; clouds vary) | medium |
| **Wind** | **hard to predict**; may stop for days | **least reliable** |

Wind is the least reliable for a double reason: it is hard to forecast, and because power goes as $V^3$, a small error in the forecast wind speed becomes a big error in power.

## Summary of this topic

- Nuclear is not renewable; geothermal is.
- PV cell: $I_L$ source, diode, $R_{sh}$, $R_s$. More power: $I_L$ max, $R_s$ small (whole current flows in it), $R_{sh}$ large (it is a leak). Dark current = reverse saturation current (flows without light). Heat raises $I_0$ and lowers $V_{oc}$.
- $FF = V_{mp}I_{mp}/(V_{oc}I_{sc})$; series cells add voltage, parallel add current.
- Wind: $P = \tfrac12\rho AV^3$ (mass $\rho AV$ per second × $\tfrac12V^2$ each). $C_p = 4a(1-a)^2$, best at $a = 1/3$: Betz limit 16/27 = 59.3 %. Tip speed ratio is the key design parameter; drag type = low speed, high torque.
- Wind is the least reliable (least predictable) renewable source.

## How the exam asks it

```remember
- PV cell: open-circuit voltage about 0.6 V; output falls as temperature rises; MPPT keeps it at the knee of the I-V curve.
- Wind power $P = \tfrac12\rho A v^3 C_p$; Betz limit $C_p \le 16/27 \approx 0.593$.
- Double the wind speed and the power becomes 8 times.
```

**Typical GATE-style question:** *"The maximum fraction of wind power a turbine can extract (Betz limit) is…"* **16/27, about 59.3 %.**
