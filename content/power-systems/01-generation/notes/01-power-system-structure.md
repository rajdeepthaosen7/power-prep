## What is a power system?

A **power system** is the whole network that makes electrical energy and brings it to our homes, shops and factories. Think of it like the water supply of a town: a big source (the dam), big pipes across the country, and small pipes to every house. It has three main parts:

1. **Generation:** power stations turn some natural energy (coal, falling water, uranium, sunlight, wind) into electrical energy.
2. **Transmission:** high-voltage lines carry this energy over long distances, from the power stations to the load areas.
3. **Distribution:** lower-voltage networks spread the energy to every consumer.

![The chain from the power station to the consumer, with typical Indian voltages](fig:c-ps1-structure)

So the **main function of a power system** is to **convert energy** from a natural form into electrical form and **transmit (deliver) it to the consumers**, with the **highest possible efficiency**, at a steady voltage and frequency, at low cost and without interruption.

```remember
Generating stations + transmission system + distribution network = the three main parts of a power system. A question listing these three wants "all three".
```

In Assam, these three jobs are even done by three separate companies: **APGCL** generates, **AEGCL** transmits (the grid company) and **APDCL** distributes. These are exactly the three companies of your exam.

## Why do we transmit at high voltage?

Let us not just learn "high voltage is better". Let us see **why**, step by step.

**Step 1: the power we must send is fixed.** A town needs, say, 100 MW. The line must carry that power whatever voltage we choose. For a three-phase line

$$P = \sqrt3\,V_L I_L\cos\phi$$

**Step 2: so the current depends on the voltage.** Keep $P$ and $\cos\phi$ fixed and solve for the current:

$$I_L = \frac{P}{\sqrt3\,V_L\cos\phi} \quad\Rightarrow\quad I \propto \frac{1}{V}$$

Double the voltage and the same power needs only half the current. It is like carrying 100 litres of water: you can make 100 trips with a 1-litre mug, or 10 trips with a 10-litre bucket. "Voltage" is the size of the bucket; "current" is the number of trips.

**Step 3: the loss depends on the square of the current.** The wire has resistance $R$, and the heat lost in it is $I^2R$ (per phase, $3I^2R$ for three phases). Put in step 2:

$$\text{line loss} = 3I^2R \propto \frac{1}{V^2}$$

```formula
For the same power, power factor and conductor:
$$I \propto \frac{1}{V}, \qquad \text{line loss} \propto \frac{1}{V^2}$$
```

### Why the conductor also gets lighter

Now turn the question round. Suppose we allow a fixed loss (say 2 % of the power). How thick must the wire be?

- Resistance of one wire: $R = \dfrac{\rho l}{A}$ (longer wire → more resistance; thicker wire → less).
- Loss $= 3I^2\dfrac{\rho l}{A}$. Keep the loss and the length fixed: $A \propto I^2$.
- But $I \propto 1/V$, so $A \propto \dfrac{1}{V^2}$.

The volume (and so the weight and cost) of copper or aluminium is $A \times l$, so for a fixed length:

```formula
For the same power, the same loss and the same length:
$$\text{conductor area (and volume)} \propto \frac{1}{V^2}$$
```

Double the voltage and you need only **one quarter** of the metal. That is a huge saving on a 300 km line.

### The other gains, and the price we pay

- Less current also means a smaller voltage drop $IZ$, so the voltage at the far end stays nearer its proper value (better regulation).
- The price: more insulation (bigger insulator strings), taller towers (more clearance from the ground), costlier transformers and circuit breakers.

So a very high voltage is worth it only when the line is **long** and the **power is large**. A rough thumb rule (Still's formula, used for a first guess) says the economical voltage rises with both length and power.

```example Loss when the voltage is doubled
:::given
A line carries 100 MW at 220 kV with a loss of 4 MW. The same power is now sent at 440 kV on the same line.
:::find
The new loss.
:::idea Twice the voltage needs half the current, and heat goes with the current squared.
:::step Current halves, loss goes as current squared
loss ∝ 1/V², so new loss = 4 × (220/440)² = 4 × (1/2)²
:::answer
New loss = 4 × 1/4 = **1 MW**.
:::more **In amperes** (three-phase, pf 1): 262 A at 220 kV, 131 A at 440 kV. Half the current, a quarter of the heat ✓.

**Wrong turns**
- "Twice the voltage, half the loss": 2 MW: the square is forgotten.
- "$P = V^2/R$, so the loss grows": V in this formula would be the drop **along** the line, not the voltage of the line.

**In per cent:** from 4% to 1% of the power sent.

**The same thing as a gift:** with the old loss of 4 MW one could now send twice the power: 200 MW. And for stability the limit $\dfrac{EV}{X}$ is even four times as high. So higher voltage helps in three ways: loss, conductor, stability.

**And the price?** Towers, insulators, transformers, corona. For each distance there is a best voltage: about 1 kV per km is an old rule of thumb.
:::remember **Loss ∝ 1/V².**
```

```example A 10 % rise in voltage
:::given
The voltage of a line is raised by 10 %; the power sent is the same.
:::find
By how much does the loss fall?
:::idea The same rule with a small step: 1.1 squared is 1.21.
:::step Use loss ∝ 1/V²
new loss / old loss = 1 / 1.1² = 1 / 1.21 ≈ 0.83
:::answer
The loss falls to about 0.83 of its old value, about **17 % less**. A small rise in voltage gives a bigger fall in loss, because of the square.
:::more **Quick for small changes:** +1% voltage: −2% loss. +10%: about −20%, exactly −17%: for larger steps calculate exactly.

**Wrong turns**
- 21% less: $1.21$ taken as the saving. The new loss is 1/1.21.
- 10% less.

**The other direction:** voltage 10% lower: $\dfrac{1}{0.81} = 1.23$: 23% more loss. So a badly kept line voltage costs money every hour: one reason for tap changers and capacitors.

**Only for loads of constant power** (motors, most electronics). A heater or an old lamp takes **more** power at higher voltage: there the current rises too.

**In India** the losses in distribution are above 15% (technical and theft): raising 415 V lines to 11 kV near to the houses ("HVDS") uses exactly this square.
:::remember **1/1.21 = 0.83: 17 % less.**
```

```example Conductor needed at double voltage
:::given
A line is to be rebuilt to carry the same power, with the same loss and length, at twice the voltage.
:::find
The conductor area needed, as a fraction of the old one.
:::idea Half the current may meet four times the resistance for the same loss. So a quarter of the metal.
:::step Area ∝ 1/V²
new area / old area = (1/2)² = 1/4
:::answer
**One quarter** of the old area (and of the old weight of metal).
:::more **Step by step:** half the current: with the same wire a quarter of the loss. But the old loss is allowed: so R may be four times as large: a quarter of the area ✓.

**Wrong turns**
- Half: thinking of the current density: that would be with equal A/mm². Read what is kept the same: here the **loss**.
- 1/16.

**Both cases side by side**

| kept the same | area at double V |
|---|---|
| loss (efficiency) | ¼ |
| current density | ½ |

**With other systems** (same highest voltage to earth): dc needs less copper than ac, as its peak is not √2 higher: a favourite table in APSC-type papers.

**Weight too:** the towers get lighter, but must be higher and with longer insulators.
:::remember **Area ∝ 1/V².**
```

## Voltage levels used in India

| Part | Typical voltages |
|---|---|
| Generation (alternator terminals) | 11 kV to about 25 kV (11, 13.8, 15.75, 21 kV are common) |
| Transmission | 765 kV, 400 kV, 220 kV (and ±500 kV, ±800 kV HVDC) |
| Sub-transmission | 132 kV, 66 kV, 33 kV |
| Primary distribution | 11 kV (also 33 kV) |
| Secondary distribution | 415 V three-phase, 230 V single-phase |

The frequency is **50 Hz** all over India.

**Why is the generator voltage so low (only 11 to 25 kV)?** The voltage of an alternator is made inside its slots. Higher voltage needs thicker insulation in the slots, which leaves less room for copper and makes the machine bigger and costlier. So the alternator makes a "comfortable" voltage, and a **step-up transformer** (which is cheap to insulate, because it sits in oil) raises it for transmission.

**Why come down in steps?** Each consumer needs a safe, low voltage, but a 400 kV line cannot go into a town street. So the voltage is lowered stage by stage: big lines to a city, smaller lines to an area, then a street, then a house. Each step is a **substation**.

A **substation** changes the voltage from one level to another (step-up at the power station, step-down near the loads) and also holds the switchgear and protection.

## The grid: why we interconnect

In the early days every city had its own power station. Today the power stations and loads of a whole region (even the whole country) are joined by transmission lines into one **interconnected system** called the **grid**. India's five regional grids were joined step by step; since the end of 2013 the whole country runs as **one national grid at one frequency** ("One Nation, One Grid, One Frequency").

The biggest gain is easy to see in a picture. Offices use most power at noon, homes in the evening. Each area alone needs a plant big enough for its own peak. Joined together, the two peaks do not come at the same time, so the combined peak is much less than the sum of the two peaks.

![Two areas peak at different times, so the whole area's peak is less than the sum of the separate peaks](fig:c-ps1-diversity)

**Advantages of a large interconnected grid** (each with its reason):

1. **Less reserve capacity is needed.** Each station must keep spare capacity in case its biggest machine breaks down. Alone, every station keeps its own spare. Joined, they can lean on each other, just as neighbours share one spare ladder instead of each buying one. So the total spare capacity can be smaller.
2. **Diversity of loads.** As the picture shows, peak demands of different areas come at different times. So the maximum demand of the whole grid is less than the sum of the separate maximum demands. A **smaller total installed capacity can meet the same demand** (or the same installed capacity can meet a **higher** demand).
3. **Economy (cheapest plants run most).** The most efficient, lowest-cost plants can be run at full load all the time and their energy sent wherever needed. Costly plants run only for the peak.
4. **Better co-ordination of hydro, thermal, nuclear and renewable plants.** For example, hydro power in the rainy season can be used to save coal; surplus solar at noon can be sent to other regions. This also saves (conserves) energy.
5. **Better frequency control.** The frequency falls when the load is more than the generation, because the missing energy is taken from the spinning rotors, which slow down. A large grid has a huge total rotating mass (inertia), like a heavy flywheel. A sudden load change in one place then changes the frequency only a little, and many generators share the correction.
6. **Higher reliability.** If one plant or line fails, power comes through other routes, like traffic taking another road when one is closed.

**Disadvantages:** a big fault can spread across the system (cascade tripping, blackouts like July 2012 in North India); fault currents (fault levels) become higher, because every machine in the grid feeds into a fault, so circuit breakers must be stronger; operation needs central co-ordination (load despatch centres).

```watchout
"Same total installed capacity can meet **lower** demands" is the wrong way round. Interconnection lets the same capacity meet **higher** demand. Read such statements slowly.
```

## Reliability, reserve and quality: three words that get mixed up

- **Reliability:** the ability of the power system to supply all the demand **without failure over long periods of time**. Interconnection, a grid and redundant (extra) lines are what make a system reliable.
- **Reserve generating capacity:** the spare generating capacity kept above the maximum demand. It is one of the *means* of reliability, not the name of the ability itself.
- **Power quality:** how "clean" the supply is at any instant: steady voltage, steady 50 Hz, a pure sine wave (no harmonics), no flicker.

A simple way to keep them apart: reliability asks "**is** the power there?"; quality asks "**how good** is it while it is there?"; reserve is one of the tools used to keep it there.

```example Naming the ability
:::given
"The ability to serve all demands without failure over long periods, due to interconnection and line redundancy, is called …"
:::find
The correct word.
:::idea Look at the key words: "without failure", "long time". Can I rely on it?
:::step It is about supply without failure over a long time
That is the definition of reliability, not reserve (a tool) and not quality (how clean the supply is).
:::answer
**Reliability.**
:::more **Four words that are mixed up**

| word | question |
|---|---|
| adequacy | is there enough capacity? |
| security | does it survive a sudden fault? |
| reliability | does it work without break over the years? |
| quality | is voltage and frequency clean? |

**Wrong turns**
- "Reserve": a means to reach it, not the ability itself.
- "Stability": staying in step after a disturbance.

**How is it measured?** SAIFI: how often is a customer without supply per year. SAIDI: how many minutes. LOLP: probability that load cannot be met.

**What makes a system reliable?** Two lines instead of one (n − 1 rule), rings, spinning reserve, interconnection with neighbours, good protection.

**In questions of definition** underline the key words; they are nearly always taken word for word from a textbook.
:::remember **Security = survives a sudden fault. Reliability = over the years.**
```

## Summary of this topic

- Power system = generation + transmission + distribution.
- Main function: convert energy to electrical form and transmit it to consumers with maximum efficiency.
- For the same power: $I \propto 1/V$, so line loss $\propto 1/V^2$, and for the same loss the conductor volume $\propto 1/V^2$.
- Generators make 11 to 25 kV (slot insulation limits it); transformers step it up and down.
- Grid advantages: less reserve, diversity (less installed capacity for the same demand), economy, hydro-thermal-nuclear-renewable co-ordination, better frequency control, reliability. Drawback: higher fault levels, faults can spread.
- Reliability = supply without failure over long periods.

## How the exam asks it

```remember
- Higher transmission voltage: same power with less current, so line loss ($I^2R$) and conductor weight both fall as $1/V^2$.
- Grid interconnection: less reserve needed, cheaper plants run first, better reliability.
- Reliability = keeps supplying; reserve = spare capacity; quality = steady voltage and frequency.
```

**Typical GATE-style question:** *"If the transmission voltage is doubled for the same power and loss, the conductor area needed becomes…"* **One quarter.**
