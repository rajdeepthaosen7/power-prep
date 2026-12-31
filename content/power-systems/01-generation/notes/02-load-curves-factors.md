## Why loads matter to a power station

Electrical energy cannot be stored in large amounts. So a power station must produce, **at every moment**, exactly what the consumers are using. But the consumers' demand keeps changing: low at night, high in the evening.

Here is the problem in one line: the **size** (and so the cost) of the plant is fixed by the **highest** demand, but the **money earned** comes from the **energy** sold. A plant built for 100 MW that runs at 100 MW only for one hour a day and at 30 MW the rest of the time earns little for its size. It is like a restaurant with 100 seats that is full only at dinner time: the rent is paid for 100 seats all day.

The "factors" in this topic simply measure **how well the plant is used**. They decide the cost of each unit of electricity.

## The words we need

**Connected load:** the sum of the ratings (in kW) of all the equipment connected by a consumer. A house with ten 60 W lamps, a 1 kW heater and a 2 kW geyser has a connected load of $0.6 + 1 + 2 = 3.6$ kW.

**Maximum demand (MD):** the greatest load actually drawn at any time during a given period (day, month, year). Nobody switches on every lamp, the heater and the geyser all at once, so the maximum demand is **less than** the connected load.

**Average load:** the steady load that would give the same energy in the same time. If the load went up and down all day but gave 2400 kWh, a steady 100 kW for 24 hours would give the same 2400 kWh. So the average load is 100 kW.

```formula
$$\text{Average load} = \frac{\text{energy (kWh) in a period}}{\text{hours in the period}}$$
- Daily average load = units in the day ÷ 24
- Annual average load = units in the year ÷ 8760 (= 365 × 24)
```

## The load curve and the load duration curve

A **load curve** is a graph of load (kW or MW) against time, usually over 24 hours.

![A daily load curve: the highest point is the maximum demand; the dashed line is the average load](fig:c-ps1-load-curve)

From the load curve we read:

- the **maximum demand** (highest point),
- the **energy** used in the day = **area under the curve** (kWh),
- the **average load** = area ÷ 24,
- the hours of peak load, which decide the plants needed (see *Base load and peak load plants*).

**Why is energy the area?** Energy = power × time. In a thin slice of time $\Delta t$ the load is nearly steady at $P$, so the energy in that slice is $P\,\Delta t$: a thin rectangle of height $P$ and width $\Delta t$. Adding all the thin rectangles gives the area under the curve. In the same way, the **average load** is the height of a rectangle 24 hours wide with the **same area**: flatten the hills into the valleys and the level you get is the average (the dashed line).

A **load duration curve** is made from the same data by arranging the loads in **decreasing order**, the largest first. The time axis now shows "for how many hours the load was at least this much". It is the same set of rectangles, only re-arranged, so the area under it is still the same energy.

![Load duration curve: the same loads arranged from largest to smallest](fig:c-ps1-load-duration)

The load duration curve is useful for choosing plants. Read it sideways: the bottom strip (25 MW here) is needed for all 24 hours, so a plant that likes to run all the time should supply it; the top strip is needed for only a few hours, so a plant that is cheap to build should supply it.

## The factors, one by one, with the reason behind each

The picture below shows all four quantities for one station as bars. Every factor is just the ratio of two of these bars.

![Connected load, plant capacity, maximum demand and average load as bars; each factor is a ratio of two bars](fig:c-ps1-factors)

### 1. Demand factor

```formula
$$\text{Demand factor} = \frac{\text{maximum demand}}{\text{connected load}} \qquad (\le 1)$$
```

**Why ≤ 1?** The maximum demand can at most equal the connected load (if everything were ON together). In practice it is less. A low demand factor tells the supplier: "this consumer has a lot of equipment but never uses it all together", so the supply can be planned for less.

```example Demand factor of a factory
:::given
Connected load = 400 kW; maximum demand = 300 kW.
:::find
Demand factor.
:::idea One never switches on everything at once. How much of it at most?
:::step MD ÷ connected load
300 / 400
:::answer
Demand factor = **0.75**.
:::more **At home:** if you switch on all that you have: geyser, iron, fan, lights, fridge: perhaps 6 kW. In reality never more than 3 at the same time: demand factor 0.5.

**Wrong turns**
- Above 1: turned round.
- Mixing with the load factor: that has **average** on top.

**Typical values:** house 0.5 to 0.7, hotel 0.3 to 0.5, factory 0.6 to 0.8, cinema nearly 1.

**What is it for?** The feeder and the transformer are chosen for the maximum demand (300 kW), not for the sum of all name plates (400): this saves money.

**In kVA:** at pf 0.8: 375 kVA: the transformer: 400 kVA.

**The order of size:** average ≤ maximum demand ≤ connected load. So load factor and demand factor are both at most 1; only the diversity factor is above.
:::remember **Demand factor = MD/connected load, below 1.**
```

### 2. Load factor (the most important one)

```formula
$$\text{Load factor} = \frac{\text{average load}}{\text{maximum demand}} \qquad (\le 1)$$
Multiply top and bottom by the hours $T$:
$$\text{Load factor} = \frac{\text{energy in } T}{\text{maximum demand}\times T}$$
So **annual load factor** $= \dfrac{\text{units generated per year}}{\text{MD}\times 8760}$.
```

**What it means:** the bottom line, MD × T, is the energy we **could** have sent if the load had stayed at its peak all the time. The top line is the energy we **actually** sent. So the load factor says "what fraction of the peak-sized supply was really used".

**Why ≤ 1?** The average of a set of values can never be more than the largest of them. It equals 1 only when the load is flat (always at its maximum). A low load factor means a sharp peak with long idle hours, exactly the restaurant that is full only at dinner.

```example Load factor from two levels
:::given
A consumer takes 300 kW for 8 hours and 100 kW for the other 16 hours of the day.
:::find
Daily load factor.
:::idea How full was the road on average, compared with its busiest hour?
:::step Energy = sum of power × time
300 × 8 + 100 × 16 = 2400 + 1600 = 4000 kWh
:::step Average load = energy ÷ 24
4000 / 24 = 166.7 kW
:::step Load factor = average ÷ maximum
166.7 / 300 = 0.556
:::answer
Load factor ≈ **0.56**. Without a calculator: 4000 / (300 × 24) = 4000 / 7200 = 5/9 ≈ 0.56.
:::more **In fractions of the day:** 8 h = ⅓, 16 h = ⅔. Average = $\frac13\times300 + \frac23\times100 = 166.7$ ✓: no 24 needed.

**Wrong turns**
- $(300 + 100)/2 = 200$: times are not equal.
- Dividing by 8 h.

**What would raise it?** Move work into the night: with 166.7 kW all day: factor 1. Same energy, but the station, the lines and the bill (demand charge) are much smaller.

**Compare:** houses 0.1 to 0.3, small shops 0.25, heavy industry 0.8. A country as a whole: about 0.75 to 0.8.

**Why does everybody want a high one?** Machines cost the same whether they run or stand. The fuller the day, the cheaper each unit: that is the whole idea of this chapter.
:::remember **LF = energy/(MD × hours).**
```

```example Equal times at each level (a shortcut)
:::given
Load = 2 units for half the day and 1 unit for the other half.
:::find
Load factor.
:::idea With equal times the average is just the middle.
:::step Equal times, so the average is the plain average of the levels
average = (2 + 1) / 2 = 1.5 units; maximum = 2 units
:::answer
Load factor = 1.5 / 2 = **0.75**. This shortcut works only when the load stays at each level for **equal** times.
:::more **When is the shortcut right?** Only if each level lasts equally long. With 2 for 6 h and 1 for 18 h: average 1.25: factor 0.625, not 0.75.

**Wrong turns**
- $\frac12$: smaller ÷ larger.
- $\frac{1}{1.5}$: average over minimum.

**With three equal parts** (say 8 h shifts) 60, 40, 20: average 40, factor $\frac23$ ✓.

**For a straight-line rise** from 1 to 2: average also 1.5: 0.75. For any shape: average = area ÷ time.

**Units do not matter:** kW, MW or "per unit": they cancel. So you can count squares of the diagram: with area 36 squares in a box of 48: 0.75: many exam questions give a drawn curve: count squares.
:::remember **Only for equal times!**
```

```watchout
The load factor uses **kW (real power)**. A power factor given in the question (for example "1000 kW at 0.8 lag") does **not** enter the load factor. It is a distractor.
```

### 3. Diversity factor

The maximum demands of different consumers do not occur at the same time (the offices and homes picture in *What is a power system?*). So

```formula
$$\text{Diversity factor} = \frac{\text{sum of the individual maximum demands}}{\text{maximum demand of the whole group (station)}} \qquad (\ge 1)$$
```

**Why ≥ 1?** The group's load at any moment is the sum of everyone's load at that moment. At the group's peak moment, each consumer is drawing **at most** their own peak, and usually less (someone has already finished, someone has not started). So the group peak is at most the sum of the separate peaks. It equals the sum only if everyone peaks at exactly the same moment, giving a diversity factor of exactly 1.

```example Diversity of three consumers
:::given
Three consumers have maximum demands of 50, 40 and 30 kW. The maximum demand of the three together (at the feeder) is 80 kW.
:::find
Diversity factor.
:::idea The three do not peak at the same time. So the sum of the peaks is more than the peak of the sum.
:::step Sum of individual MDs ÷ group MD
(50 + 40 + 30) / 80 = 120 / 80
:::answer
Diversity factor = **1.5**.
:::more **Rush hour at different times:** the mill peaks at 11, the houses at 19, the water works at night. The road for all together need not be as wide as the sum.

**Wrong turns**
- $\frac{80}{120} = 0.67$: that is its inverse, the **coincidence** factor.
- Dividing by the number of consumers.

**Can it be below 1?** Never: the group peak cannot exceed the sum of the single peaks. Equal to 1: all peak together.

**What does it bring?** 80 kW of plant serve 120 kW of customers: 40 kW saved. Interconnecting regions brings the same: when it is evening in Assam (sunset one hour earlier), Gujarat still has sun: the peaks shift: "One nation, one grid" lives from this.

**Between levels:** consumers in one street about 3, between feeders 1.3 to 1.5.
:::remember **Diversity factor = ΣMD/MD of the group, above 1.**
```

A higher diversity factor means the station needs a **smaller** capacity to serve the same consumers. Domestic lighting loads (all peak at night) have low diversity; a mix of domestic, commercial, industrial and agricultural loads has high diversity.

### 4. Plant capacity factor

```formula
$$\text{Plant capacity factor} = \frac{\text{average load}}{\text{rated capacity of the plant}} = \frac{\text{actual energy produced}}{\text{capacity}\times\text{hours}}$$
```

**Why is it ≤ the load factor?** Both have the same top line (average load). The load factor divides by the maximum demand; the capacity factor divides by the plant capacity. A plant is always built at least as big as the maximum demand (it must meet the peak), and usually bigger (it keeps a reserve). Dividing by a bigger number gives a smaller result. They are equal only if the plant capacity equals the maximum demand (no reserve at all).

### 5. Utilisation factor

```formula
$$\text{Utilisation factor} = \frac{\text{maximum demand}}{\text{rated capacity}} \qquad (\le 1)$$
```

It tells how much of the plant's size was ever needed, even at the peak.

### Why capacity factor = load factor × utilisation factor

Write the capacity factor and slip the maximum demand in, on top and below (multiplying by MD/MD changes nothing):

$$\frac{\text{average}}{\text{capacity}} = \frac{\text{average}}{\text{MD}}\times\frac{\text{MD}}{\text{capacity}}$$

The first fraction is the load factor, the second is the utilisation factor.

```formula
$$\text{capacity factor} = \text{load factor} \times \text{utilisation factor}$$
```

### 6. Reserve capacity

```formula
$$\text{Reserve capacity} = \text{plant capacity} - \text{maximum demand}$$
```

This is the spare kept for breakdowns, repairs and growth of load.

### 7. Plant use factor

```formula
$$\text{Plant use factor} = \frac{\text{actual energy produced}}{\text{capacity}\times\text{hours the plant actually ran}}$$
```

It is like the capacity factor, but only the running hours count. A peak plant that runs 1000 hours a year at full load has a tiny capacity factor (1000/8760) but a use factor of 1: when it runs, it runs well.

```example All factors together
:::given
A station of 125 MW capacity has a maximum demand of 100 MW and produces 438 000 MWh in a year.
:::find
Average load, load factor, capacity factor, utilisation factor and reserve.
:::idea All start from three numbers: average, maximum, capacity. Each factor is one of them over another.
:::step Average load = yearly energy ÷ 8760
438 000 / 8760 = 50 MW
:::step Load factor = average ÷ MD
50 / 100 = 0.5
:::step Capacity factor = average ÷ capacity
50 / 125 = 0.4
:::step Utilisation factor = MD ÷ capacity
100 / 125 = 0.8; check 0.5 × 0.8 = 0.4 ✓
:::step Reserve = capacity − MD
125 − 100 = 25 MW
:::answer
Average 50 MW, load factor **0.5**, capacity factor **0.4**, utilisation **0.8**, reserve **25 MW**. Tip: 8760 = 365 × 24 and 438 000 = 50 × 8760. Many exam numbers are built this way, so try dividing by 8760 in your head first.
:::more **Draw three heights:** capacity 125, highest load 100, average 50. Then every factor is one height over another:
- LF = 50/100 (average/peak)
- UF = 100/125 (peak/capacity)
- CF = 50/125 (average/capacity)

**Wrong turns**
- Taking the capacity for the load factor.
- MWh and kWh: 438 000 MWh = 438 million units.

**Reserve in per cent:** 25/125 = 20%.

**Plant use factor** (another word!): energy ÷ (capacity × hours **in operation**): if it ran only 7000 h: $\dfrac{438\,000}{125\times7000} = 0.5$.

**Which is better high?** All. A nuclear station: CF 0.8 to 0.9. Solar: 0.2, as the night cannot be changed. So comparing "1000 MW solar" with "1000 MW coal" without the capacity factor is comparing apples with pears.
:::remember **CF = LF × UF. A year = 8760 h.**
```

```example From feeders to the station
:::given
A station supplies four feeders with maximum demands 10, 8, 6 and 6 MW. The diversity factor is 1.5 and the annual load factor is 0.6.
:::find
The station's maximum demand and its annual energy.
:::idea The feeders do not peak together, so the station needs less than their sum.
:::step Station MD = sum of MDs ÷ diversity factor
(10 + 8 + 6 + 6) / 1.5 = 30 / 1.5 = 20 MW
:::step Energy = MD × load factor × 8760
20 × 0.6 × 8760 = 12 × 8760
:::answer
Station MD = **20 MW**; energy = **105 120 MWh** a year.
:::more **Downwards and upwards:** from the feeders to the station: **divide** by the diversity factor. From the station to the energy: peak → (× LF) → average → (× 8760) → year.

**Wrong turns**
- × 1.5: 45 MW: the station's peak can never be larger than the sum (30).
- Load factor applied to 30.

**Head sum:** $12\times8760 = 105\,120$ ✓.

**With losses of 5%** on the feeders: the station must give 21 MW.

**How big should it be built?** With 25% reserve: 25 MW: capacity factor $12/25 = 0.48$.

**Units and money:** 105 million units at 5 rupees: 52 crore a year: so with one factor in your hand you can estimate a power station's income: a nice practice for interviews.
:::remember **MD = ΣMD/DF; energy = MD × LF × 8760.**
```

## Why high load factor and high diversity mean cheap power

The cost of a station has two parts (see *Cost of generation and tariffs*):

- a **fixed** part (interest, depreciation) that depends on the **size** of the plant (its kW capacity), paid every year whether it runs or not, and
- a **running** part (fuel) that depends on the **energy** (kWh).

Now follow the money:

- A **high load factor** means more kWh are produced from the same plant. The fixed cost is the same, but it is shared by more units, so the cost per unit falls. (The restaurant that is full all day can charge less per meal.)
- A **high diversity factor** means a smaller maximum demand for the same consumers, so a smaller (cheaper) plant is enough. The fixed cost itself falls, and again the cost per unit falls.

```remember
For cheap energy, **both** the load factor and the diversity factor should be **high**.
```

## Summary of this topic

| Factor | Formula | Range | Why |
|---|---|---|---|
| Demand factor | MD ÷ connected load | ≤ 1 | never all ON together |
| Load factor | average load ÷ MD | ≤ 1 | average ≤ largest value |
| Diversity factor | Σ individual MDs ÷ MD of group | ≥ 1 | peaks come at different times |
| Capacity factor | average load ÷ plant capacity | ≤ load factor | capacity ≥ MD |
| Utilisation factor | MD ÷ plant capacity | ≤ 1 | plant built for at least the peak |

- Energy = area under the load curve; average load = energy ÷ hours.
- Capacity factor = load factor × utilisation factor.
- Power factor does not enter the load factor (kW basis).

## How the exam asks it

```remember
- Demand factor = MD ÷ connected load (≤ 1).
- Load factor = average load ÷ MD (≤ 1); annual: units ÷ (MD × 8760).
- Diversity factor = sum of individual MDs ÷ MD of the group (≥ 1).
- Plant capacity factor = average load ÷ rated capacity; = load factor × (MD ÷ capacity).
- Area under the load curve = energy; the load duration curve has the same area.
```

**Typical GATE-style question:** *"A plant of 100 MW maximum demand generates 438 GWh in a year. Its load factor is…"* $438000 / (100 \times 8760) =$ **0.5**.
