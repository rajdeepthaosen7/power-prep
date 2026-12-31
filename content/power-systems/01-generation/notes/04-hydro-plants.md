## The idea in one line

Water stored at a height has **potential energy**. In a hydroelectric (hydel) plant the water falls through a pipe, spins a **water turbine**, and the turbine drives the alternator. No fuel is burnt: the sun lifts the water for free (it evaporates the sea and drops it as rain on the hills), and we collect the energy on its way back down.

![Hydro plant: the path of water from the reservoir to the tail race](fig:c-ps1-hydro)

## How much power? (the one formula of this topic)

Let $Q$ = flow of water (discharge) in m³/s and $H$ = head (the height through which the water falls) in m.

![Side view of a hydro plant: the head H is the height from the reservoir level to the tail race level](fig:c-ps1-penstock)

**Building the formula.** Lifting a mass $m$ through a height $H$ stores energy $mgH$. When it falls back it gives this energy out. Now count one second:

1. In one second, a volume $Q$ m³ of water passes through the turbine.
2. Its mass is $\rho Q$ kg (water: $\rho = 1000$ kg/m³, so 1 m³ = 1000 kg).
3. This mass falls through $H$ metres, so the energy given in one second is $\rho Q \cdot g \cdot H$ joules.
4. Energy per second is power.

```formula
$$P = \rho\,g\,Q\,H \ \text{watts}$$
With $\rho = 1000$ kg/m³ and $g = 9.81$ m/s²:
$$P = 9.81\,Q\,H \ \text{kW}, \qquad P_e = 9.81\,Q\,H\,\eta \ \text{kW}$$
where $\eta$ is the overall efficiency (turbine × generator, about 0.8–0.9).
```

(The "1000" of $\rho$ turns watts into kilowatts, which is why the kW formula has just 9.81.)

```remember
The output of a hydro plant depends on **head, discharge and efficiency**. Not on the dam type or the catchment directly.
```

```example Output of a plant
:::given
$Q = 100$ m³/s, $H = 50$ m, $\eta = 0.8$.
:::find
Electrical output.
:::idea Falling water: how many tonnes per second, from how high, times g, less the losses.
:::step P = 9.81 Q H η
9.81 × 100 × 50 × 0.8 = 9.81 × 4000
:::answer
$P_e = 39\,240$ kW ≈ **39 MW**. Without a calculator: take g ≈ 10 to get 40 000 kW, then take off 2 % (9.81 is about 2 % less than 10): about 39 000 kW.
:::more **In words:** each second 100 tonnes of water fall 50 m: $100\,000\times9.81\times50 = 49$ million joules: 49 MW; 80% of it: 39 ✓.

**Wrong turns**
- η forgotten: 49 MW.
- Units: with Q in m³/s and H in m the formula gives **kW** (since 1 m³ = 1000 kg is already in the 9.81).
- Dividing by 0.8.

**In horsepower:** $\dfrac{1000\,QH\eta}{75} = 53\,300$ hp: the older form in APSC papers (735.5 W/hp).

**Energy a day:** $39.24\times24 = 942$ MWh, if the river gives 100 m³/s all day.

**The Kopili plant** on the Assam-Meghalaya border works just so: much rain, a good head. The head is worth as much as the water: twice the head = twice the power: so one looks for steep valleys.
:::remember **P = 9.81·Q·H·η in kW.**
```

```example Water needed for 100 MW
:::given
Output 100 MW, head 200 m, efficiency 90 %.
:::find
Discharge $Q$.
:::idea The same formula, turned round. A high head needs little water.
:::step Turn the formula round
Q = P / (9.81 H η) = 100 000 / (9.81 × 200 × 0.9)
:::step Bottom line
9.81 × 180 ≈ 1766
:::answer
$Q \approx 100\,000 / 1766 \approx$ **57 m³/s**.
:::more **A swimming pool every minute:** 57 m³ are 57 tonnes a second: nearly 1.4 Olympic pools a minute.

**Wrong turns**
- MW not changed to kW: 0.057.
- × 0.9 instead of ÷: the losses mean **more** water.

**In the head:** $\dfrac{100\,000}{10\times200\times0.9} = 55.6$; plus 2%: 56.7 ✓.

**With 20 m of head:** 570 m³/s: a big river: that is why low-head plants need huge machines and Kaplan turbines, and high-head ones only a pipe and Pelton wheels.

**How long does a lake last?** 10 million m³: $\dfrac{10^7}{57} = 175\,000$ s = 49 hours at full power: = 4.9 GWh.

**In catchment questions:** water per year = area × rain × runoff factor; divide by $3.15\times10^7$ s for the average Q.
:::remember **Q = P/(9.81·H·η).**
```

```watchout
Questions sometimes give extra data such as the **area of the reservoir** or the catchment. The *power* needs only $Q$ and $H$ (and $\eta$). The reservoir area matters for how long the water lasts (energy stored), not for the power.
```

## The parts of a hydro plant

- **Catchment area:** the whole area whose rain flows into the river at the dam.
- **Reservoir and dam:** store water and create the head. A **spillway** lets extra flood water pass safely over or around the dam, so the dam is never over-topped.
- **Intake / head works:** with gates and trash racks (screens to stop logs and debris from reaching the turbine).
- **Penstock:** the large pipe that brings water from the reservoir (or the forebay) down to the turbine.
- **Surge tank:** an open, tall tank on the pipeline just before the penstock (explained below).
- **Turbine and alternator** in the power house.
- **Draft tube:** a widening pipe from the outlet of a reaction turbine down to the tail race (explained below).
- **Tail race:** the channel that takes the used water back to the river.

### Why the surge tank? (water hammer)

A long pipe full of water is like a long, heavy train moving at speed. Suppose the load suddenly falls and the turbine gates close quickly. The water column must stop. Stopping a huge moving mass in a short time needs a huge force (force = change of momentum ÷ time). That force appears as a sudden, very high **pressure rise** at the gate end of the pipe: the bang you hear when a tap is shut quickly at home, but on the scale of thousands of tonnes. This is **water hammer**, and it can burst the penstock.

The surge tank gives the moving water somewhere to go. When the gates close, the water simply rises up the open tank and slows down gently, like a train running up a slope instead of hitting a wall. When the load suddenly rises and the turbine wants more water at once, the tank supplies it from its own store while the long column speeds up.

### Why the draft tube?

The water leaving a reaction turbine still moves fast, and that kinetic energy would be wasted. The draft tube **widens** downward. A wider pipe means slower water (the same flow through a bigger area), and slowing the water turns its kinetic energy back into pressure, which creates a **suction** just below the runner. Two gains:

1. Some of the leaving kinetic energy is recovered.
2. The turbine can be placed a few metres **above** the tail race (dry and easy to reach) **without losing that height** of head, because the suction "pulls" the water down the last few metres.

## Types of hydro plants

### By the head

![Which turbine suits which head, with the specific speed of each](fig:c-ps1-turbine-heads)

| Head | Typical range | Turbine |
|---|---|---|
| Low head | below about 30 m | Kaplan (propeller) |
| Medium head | about 30 m to 300 m | Francis |
| High head | above about 300 m | Pelton wheel |

(Books give slightly different limits. What matters is the order: Kaplan for low head, Francis for medium, Pelton for high.)

**Why does a low head need a big flow?** From $P = 9.81QH\eta$, to get the same power from a small $H$ you must pass a large $Q$. So low-head plants are big, wide river plants; high-head plants in the mountains use a thin stream falling a long way.

### By the storage of water

1. **Run-of-river plant without pondage:** uses the river flow as it comes; no storage. Output depends on the day's flow. When the river is low, output falls. Useful as **base load** in the season of good flow.
2. **Run-of-river plant with pondage:** a small **pond** behind a weir stores water for a few hours or days. Water saved during low-load hours is used during peak hours. **Pondage increases the firm capacity** of the plant, and the plant can take part of the peak load.
3. **Storage (reservoir) plant:** a big reservoir stores water from the rainy season for the whole year. Output can be controlled, so these plants are excellent for following load and for **peaks**.
4. **Pumped storage plant:** has an upper and a lower reservoir. During off-peak hours (cheap surplus power at night or solar noon) the machines **pump** water up; during **peak** hours the water runs back down to generate. It is a giant battery and a typical **peak load** plant. It loses about a quarter of the energy in the round trip, but it buys cheap night power and sells costly peak power, so it pays.

**Firm capacity** = the power that the plant can supply **at all times**, even in the driest period. It is fixed by the minimum river flow. Pondage or storage raises it, because water saved from the good hours can top up the bad hours.

## Water turbines

### Impulse and reaction turbines

- **Impulse turbine (Pelton wheel):** all the head is turned into a high-speed **jet** of water in a nozzle. The jet strikes buckets on the wheel in open air at **atmospheric pressure**. The runner is not full of water. Used for **high head, low flow**.
- **Reaction turbine (Francis, Kaplan):** the runner is **completely filled with (embedded in) water** inside a closed casing. The water pressure drops as it passes through the runner, and this **pressure drop** (plus the change of velocity) drives the runner. A draft tube is used. Used for **medium and low heads, large flows**.

**Why Pelton for high head?** A falling body gains speed $v = \sqrt{2gH}$. At 400 m head the jet leaves the nozzle at about $\sqrt{2\times9.81\times400} \approx 89$ m/s. A thin, very fast jet hitting cups is a simple, efficient way to use it. At a low head the jet would be slow, and to get any power you would need a huge flow, far too much for a few nozzles; you would rather let the water flow through the whole runner, which is what a reaction turbine does.

```watchout
"Reaction turbines are used for high head and low flow" is **false**. High head–low flow is Pelton (impulse). Reaction turbines (Francis, Kaplan) suit lower heads and larger flows.
```

### Kaplan turbine

An axial-flow reaction turbine (like a ship's propeller) with a **high degree of reaction** and **adjustable runner blades**. The blade angle changes with the load, so it keeps a good efficiency when the head and flow vary: like changing gear on a bicycle when the road changes. It is the right choice for **low and varying heads** with large flows.

### Francis turbine

A mixed-flow (radial-to-axial) reaction turbine for **medium heads**. The most widely used turbine in the world.

### Specific speed: where the formula comes from

Engineers want one number that says "what shape of turbine suits this job", whatever its size. That number is the specific speed. We can build it from two simple facts about turbines of the same shape (geometrically similar) but different sizes $D$:

1. **Speed.** The water's speed is set by the head: $v \propto \sqrt{H}$ (from $v = \sqrt{2gH}$). For the same shape, the blade tip must move at a fixed fraction of this speed. Tip speed $= \pi D N/60$, so $DN \propto \sqrt H$, giving
$$N \propto \frac{\sqrt H}{D}$$
2. **Power.** Flow = area × speed, so $Q \propto D^2\sqrt H$. Power $\propto QH$, so
$$P \propto D^2 H^{3/2}$$

Now remove the size $D$. From fact 2, $D \propto \dfrac{\sqrt P}{H^{3/4}}$. Put this in fact 1:

$$N \propto \sqrt H\cdot\frac{H^{3/4}}{\sqrt P} = \frac{H^{5/4}}{\sqrt P} \quad\Rightarrow\quad \frac{N\sqrt P}{H^{5/4}} = \text{constant for one shape}$$

That constant is the specific speed. It does not depend on the size, only on the **shape**, so it tells the turbine type.

```formula
$$N_s = \frac{N\sqrt{P}}{H^{5/4}}$$
$N$ in rpm, $P$ the output (metric hp or kW), $H$ the head in metres. ($5/4 = 1.25$.)
```

The **specific speed** is the speed of a geometrically similar turbine that would give 1 metric horsepower (or 1 kW) under 1 m head (put $P = 1$, $H = 1$ in the formula and $N_s = N$).

| Turbine | Specific speed (metric units, approx.) |
|---|---|
| Pelton | about 10–35 (one jet) |
| Francis | about 60–300 |
| Kaplan | about 300–1000 |

Low head → high specific speed (Kaplan); high head → low specific speed (Pelton). You can see this in the formula: $H$ is in the denominator, so a big head gives a small $N_s$.

```example Choosing the turbine
:::given
A turbine runs at 300 rpm, gives 1000 kW under a head of 16 m.
:::find
Its specific speed and type.
:::idea The specific speed tells the turbine's nature: few jets for high heads, a propeller for low ones.
:::step Head to the power 5/4
$16^{5/4} = (16^{1/4})^5 = 2^5 = 32$
:::step Put in the formula
N_s = 300 × √1000 / 32 ≈ 300 × 31.6 / 32 ≈ 296
:::answer
$N_s \approx$ **296**: at the top of the Francis range and close to Kaplan. With only 16 m of head, a **Kaplan** (or a fast Francis) suits it.
:::more **What does the number mean?** The speed of a small model turbine that gives 1 kW (or 1 hp) under 1 m of head. It tells the **shape**, not the size.

**Wrong turns**
- 16^{5/4} on the calculator as 16 × 5/4 = 20.
- Mixing metric horsepower and kW: values in hp are 1.17 times larger: look which table is meant.

**Table (kW units)**

| $N_s$ | type | head |
|---|---|---|
| 8 to 30 | Pelton, one jet | above 300 m |
| 40 to 60 | Pelton, more jets | |
| 60 to 300 | Francis | 30 to 300 m |
| 300 to 1000 | Kaplan | below 30 m |

**In life one looks first at the head:** 16 m → Kaplan. Its blades can be turned while running: good efficiency also at part load.

**Speed:** must be synchronous: 300 rpm → 20 poles at 50 Hz: salient poles.
:::remember **N_s = N√P/H^(5/4): Pelton < Francis < Kaplan.**
```

## Advantages and disadvantages of hydro plants

| Advantages | Disadvantages |
|---|---|
| No fuel: very low running cost | Very high capital cost (dam, tunnels) |
| Starts in minutes and picks up load quickly | Output depends on rainfall |
| Long life, simple, reliable | Usually far from the load: long lines needed |
| No smoke; also gives irrigation and flood control | Long construction time; land under water |

**Why does hydro start so fast?** There is nothing to heat. Open the gates and the water turns the wheel. A coal unit must warm hundreds of tonnes of steel slowly; a hydro unit can go from standstill to full load in a few minutes. That makes hydro the best plant for sudden peaks and for frequency control.

In Assam, for example, APGCL runs the Karbi Langpi hydro project in Karbi Anglong.

## Summary of this topic

- $P = \rho gQH$ comes from $mgH$ per second: $P = 9.81\,Q\,H\,\eta$ kW. Output depends on head, discharge and efficiency.
- Surge tank: gives the moving water column somewhere to go, so a sudden gate closing does not burst the penstock (water hammer). Draft tube: widening outlet of a reaction turbine; recovers kinetic energy and lets the turbine sit above the tail race.
- Pelton (impulse, high head, fast jet $\sqrt{2gH}$); Francis (reaction, medium head); Kaplan (reaction, low varying head, adjustable blades).
- $N_s = N\sqrt P / H^{5/4}$, from $N \propto \sqrt H/D$ and $P \propto D^2H^{3/2}$.
- Pondage increases firm capacity. Pumped storage = peak load plant.

## How the exam asks it

```remember
- $P = \rho g Q H \eta = 9.81\,QH\eta$ kW ($Q$ in m³/s, $H$ in m).
- Pelton: high head, impulse. Francis: medium head, reaction. Kaplan: low head, reaction, adjustable blades.
- Surge tank protects the penstock from **water hammer**.
- Pumped storage: pumps at night, generates at peak.
```

**Typical GATE-style question:** *"Which turbine suits a head of 400 m?"* **Pelton wheel.**
