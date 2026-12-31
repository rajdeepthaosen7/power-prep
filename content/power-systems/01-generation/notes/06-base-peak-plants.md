## Splitting the load curve

Look at a daily load curve. Some part of the load is present **all 24 hours**; above it, some load comes only for a few hours.

![The load curve split by a horizontal line: below it is base load, above it is peak load](fig:c-ps1-base-peak)

- **Base load:** the part below the line, present round the clock, almost constant.
- **Peak load:** the part above the line, present only during some hours (morning and evening peaks).

Different kinds of plants are used for the two parts. The choice depends on **cost** and **how quickly a plant can start and change its output**.

## Why two kinds of plant? The cost reasoning

Every plant has two kinds of cost:

- a **fixed** yearly cost for each kW built (interest on the money borrowed, depreciation, staff): paid whether the plant runs or not;
- a **running** cost for each kWh made (mainly fuel): paid only while it runs.

So for 1 kW of a plant that runs $h$ hours in a year:

```formula
$$\text{yearly cost of 1 kW} = \underbrace{a}_{\text{fixed, ₹/kW per year}} + \underbrace{b\,h}_{\text{running, ₹/kWh} \times \text{hours}}$$
A straight line against hours: it starts at $a$ and rises with slope $b$.
```

Now compare two plants. A coal plant costs a lot to build (big $a$) but its fuel is cheap (small $b$). A gas turbine is cheap to build (small $a$) but its fuel is costly (big $b$). Draw both lines:

![Yearly cost of 1 kW against hours run: the lines cross; below the crossing gas is cheaper, above it coal is cheaper](fig:c-ps1-screening)

- For a load that is needed only a few hours a year, the gas line is lower: **cheap to build wins**, because you hardly pay for fuel anyway.
- For a load needed most of the year, the coal line is lower: **cheap to run wins**, because the fuel bill keeps adding up hour after hour.

It is the same choice you make between hiring a taxi and buying a car. For a trip once a month, hire (low fixed cost, high cost per km). For driving every day, buy (high fixed cost, low cost per km).

These lines are called **screening curves**. The crossing point tells the number of hours above which the "base" plant becomes the cheaper one. Read this against the load duration curve: the strip of load that is needed for more hours than the crossing should come from the base plant; the strip needed for fewer hours, from the peak plant.

```example Where gas and coal cross
:::given
Coal plant: fixed ₹6000 per kW per year, fuel ₹0.5 per kWh. Gas turbine: fixed ₹2000 per kW per year, fuel ₹1.8 per kWh.
:::find
The yearly running hours above which coal is cheaper.
:::idea Dear to buy and cheap to run, or cheap to buy and dear to run? It depends on how many hours.
:::step Write each yearly cost of 1 kW
coal = 6000 + 0.5h; gas = 2000 + 1.8h
:::step Set them equal
6000 + 0.5h = 2000 + 1.8h → 4000 = 1.3h
:::answer
$h \approx$ **3100 hours** a year. Load needed for more than about 3100 hours a year (about 8.5 hours a day) is cheaper from coal; peaks needed for less than that are cheaper from the gas turbine.
:::more **Season ticket or single tickets?** The season ticket (coal) costs much at once, but each ride is cheap. It pays from a certain number of rides.

**Wrong turns**
- $\dfrac{4000}{2.3}$: running costs added instead of subtracted.
- Reading the result the wrong way: test with extremes: h = 0: gas is cheaper (2000); h = 8760: coal 10 380, gas 17 768: coal ✓.

**Exactly:** $4000/1.3 = 3077$ h.

**How does one use it?** Mark 3077 h on the load **duration** curve: the load that lasts longer is given to coal, the peak above to gas. If the load at 3077 h is 700 MW of a peak of 1000: build 700 MW coal, 300 MW gas.

**At this point both cost** 7540 rupees per kW and year.
:::remember **h = difference in fixed cost/difference in running cost.**
```

## What a base load plant needs

A base load plant runs **all the time, at nearly full load**. So:

- its **running (fuel) cost must be low**, because it produces a huge number of units;
- a **high capital cost is acceptable**, because it is spread over many units (high load factor);
- it need **not** start quickly or follow load changes.

**Base load plants:** **nuclear**, large **coal (steam)** plants, **run-of-river hydro** (no storage, so the water must be used as it comes, or it simply flows away), combined-cycle gas plants.

## What a peak load plant needs

A peak load plant runs only a few hours a day. So:

- it must **start quickly** and **change its output fast**, because the peak comes in quickly (everyone switches on lights at dusk);
- its **capital cost must be low**, because it produces few units (low load factor);
- a high running cost is acceptable, because it runs only a few hours.

**Peak load plants:** **gas turbine**, **diesel**, **pumped storage**, **storage (reservoir) hydro**, run-of-river hydro **with pondage** (for part of the peak).

```remember
Base load → low running cost, high capital cost OK, slow start OK. Peak load → quick start, low capital cost, high running cost OK.
```

## Plants that do not fit neatly

- **Wind farms and solar plants** run whenever the wind blows or the sun shines; nobody can schedule them. They are **neither base load nor peak load** plants by choice; they are **variable (intermittent)** sources. A list of "base load plants" never includes wind farms.
- **Storage hydro** can do both: in the rainy season (plenty of water) it may run as base load, since unused water would spill over the dam; in the dry season it saves water for the peaks.
- **Diesel** plants are base load only in a small isolated system with nothing else.

## Worked examples

```example Picking the base load plants
:::given
(i) nuclear, (ii) run-of-river, (iii) pumped storage, (iv) diesel.
:::find
Which are base load plants?
:::idea Base load means: runs always. So cheap fuel, and no liking for stops.
:::step Ask of each: is it cheap to run and does it like to run all the time?
Nuclear: lowest running cost, slow to change, yes. Run-of-river: water cannot be stored, use it as it comes, yes. Pumped storage: buys night power to sell at the peak, no. Diesel: costly fuel, no.
:::answer
**(i) and (ii).**
:::more **Two questions:** is its fuel (nearly) free? Can it be regulated quickly? Free and slow: base. Dear and quick: peak.

**Wrong turns**
- Pumped storage: "hydro is cheap": but it **uses** more energy than it gives back (75%): it is a store, no source.
- Run-of-river as peak plant: without a lake one cannot save the water.

**Why does nuclear like steady work?** Fuel cheap, plant dear; and xenon poisoning and heat stress make quick changes unpleasant.

**Storage hydro** can do both; it is mostly kept for the peak, since its water is limited, and starts in a minute or two.

**And sun and wind?** They come when they come: "must run": all others have to follow. So the old division into base and peak changes: today one asks for **flexible** plants and batteries.
:::remember **Nuclear, run-of-river, large coal. Peak: gas, diesel, storage.**
```

```example The classic peak plant
:::given
Nuclear, steam, hydro, gas turbine.
:::find
The plant most suitable for supplying peak loads.
:::idea A peak plant stands still for most of the year. So it must be cheap to build and quick to start.
:::step Look for low capital cost and a quick start
Nuclear and steam start slowly. Hydro starts fast but costs a lot to build. The gas turbine is cheapest to build and starts in minutes.
:::answer
The **gas turbine** is the textbook answer. (Storage hydro is also good, but among these, gas turbine fits best.)
:::more **The fire brigade:** it waits most of the time, but must be there in minutes. So: cheap to keep, quick to start; how much it burns is not so important, as it runs only some hundred hours a year.

**Wrong turns**
- "Hydro", because it starts quickly: right in life, but if both stand in the options, look at the wording: "low capital cost" → gas; "with reservoir" or "pumped storage" → hydro.
- Steam: from cold it needs 8 hours and more.

**Start times:** hydro 1 to 5 min, gas 5 to 20 min, diesel some minutes, steam hot 1 to 3 h, cold 8 to 12 h, nuclear a day.

**Economy:** at 500 h a year a gas turbine is cheapest although its unit costs twice as much as coal.

**Batteries** answer in milliseconds and begin to take over this work.
:::remember **Peak load: gas turbine.**
```

## Reserves

A large unit can trip at any moment. When it does, the lost power must be replaced within seconds, or the frequency falls (the missing energy is drawn from the spinning rotors, which slow down). So extra capacity is kept ready, in three levels of readiness:

- **Spinning reserve:** generators already running and synchronised but not fully loaded; they can take extra load **at once** (seconds), because their steam or water is already flowing.
- **Hot reserve:** units kept hot (boilers warm) but not running; they can be started fairly quickly.
- **Cold reserve:** units available but shut down; they need hours to start (the boiler must be warmed slowly).

## Summary of this topic

| | Base load plant | Peak load plant |
|---|---|---|
| Runs | 24 h, near full load | few hours |
| Running cost | must be low | can be high |
| Capital cost | can be high | must be low |
| Starting | slow is OK | must be quick |
| Examples | nuclear, coal, run-of-river, combined cycle | gas turbine, diesel, pumped storage, storage hydro |

- Yearly cost of 1 kW = fixed + running × hours: a straight line. Where the lines of two plants cross is the number of hours that separates "base" from "peak".

## How the exam asks it

```remember
- Base load: high capital cost, low running cost, runs all the time (nuclear, large thermal, run-of-river hydro).
- Peak load: low capital cost, quick start, high running cost (gas turbine, diesel, pumped storage, storage hydro).
- Hydro with storage can do either; pumped storage is a peak load plant.
```

**Typical GATE-style question:** *"Which of these is best as a peak load plant: nuclear, thermal, pumped storage?"* **Pumped storage.**
