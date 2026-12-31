## Why the cost of each unit is not fixed

A power station costs a lot of money to build, and that money has to be paid back every year whether the plant runs or not. On top of that, fuel is burnt only when energy is produced. So the cost of one unit (kWh) depends on **how much the plant is used**. A taxi has the same problem: the loan on the car is paid every month even on days it sits in the garage, while petrol is spent only on the trips. The more trips, the cheaper each trip. This topic shows the same thing for a power station.

## The costs of a power station

### 1. Fixed costs (capital costs)

Money spent once to build the station: land, buildings, machines, lines. Every year we must pay:

- **interest** on the capital (the money was borrowed, or could have earned interest elsewhere),
- **depreciation** (the fall in value of the plant as it wears out; money kept aside to replace it),
- taxes and insurance.

These depend on the **size of the plant** (its kW capacity), not on the energy produced.

### 2. Semi-fixed costs

Costs that depend on the **maximum demand** (the size of plant and network that must be kept ready), for example part of the staff salaries, maintenance of the network, interest on the distribution system.

### 3. Running (operating) costs

Costs that depend on the **energy (kWh) generated**: fuel, lubricating oil, cooling water, wages of operating staff, repairs from wear.

```remember
**Fixed + semi-fixed costs are independent of the energy generated; together they are called the standing charges (standing costs).** Running costs depend on the kWh produced.
```

So the annual cost can be written in the **three-part form**:

```formula
$$\text{Annual cost} = a + b\times(\text{kW of maximum demand}) + c\times(\text{kWh generated})$$
$a$ = fixed sum, $b$ = cost per kW of plant kept ready, $c$ = running cost per kWh.
```

## Cost per unit and the load factor

Let the fixed annual cost be $F$ (₹/year), the maximum demand $P_m$ (kW) and the running cost $c$ (₹/kWh).

1. **Energy in a year.** From the definition of load factor (average load = LF × MD), the energy is
$$E = P_m\times LF\times8760\ \text{kWh}$$
2. **Share the fixed cost over these units.** Each unit carries $F/E$ of the fixed cost.
3. **Add the fuel cost of that unit,** $c$.

```formula
$$\text{cost per kWh} = \frac{F}{P_m\times LF\times8760} + c$$
The first term (fixed cost per unit) is **inversely proportional to the load factor**; the second term does not depend on it.
```

![Cost per kWh against load factor: the fixed part falls as 1/LF, the running part stays the same](fig:c-ps1-cost-lf)

The curve flattens out at high load factor: going from 0.2 to 0.4 halves the fixed part per unit and saves a lot; going from 0.8 to 1.0 saves much less, because the fixed part per unit is already small.

```example Cost per unit at two load factors
:::given
Maximum demand 100 MW, fixed cost ₹87.6 crore per year, running cost ₹3 per kWh.
:::find
Cost per kWh at load factor 0.5 and at 0.8.
:::idea The fixed cost is like a rent: the more units share it, the less each one pays.
:::step Units a year at load factor LF
100 000 kW × 8760 h × LF = 87.6 × 10⁷ × LF kWh
:::step Fixed cost per unit
87.6 × 10⁷ / (87.6 × 10⁷ × LF) = 1/LF rupees
:::step At LF = 0.5 and LF = 0.8
1/0.5 + 3 = 2 + 3 = 5; 1/0.8 + 3 = 1.25 + 3 = 4.25
:::answer
**₹5 per kWh** at LF 0.5 and **₹4.25 per kWh** at LF 0.8: the higher load factor saves 75 paise on every unit. Tip: in the exam, write the energy as $P_m \times 8760 \times LF$ and look for such cancellations before multiplying.
:::more **A taxi with fixed rent:** 500 rupees a day for the car plus 5 per km. With 100 km each km costs 10, with 50 km 15.

**Wrong turns**
- Fixed cost divided by the units at full load, without LF.
- Crore: 87.6 × 10⁷ rupees.

**At LF = 1:** 4 rupees: the lowest possible. At 0.25: 7 rupees.

**The numbers are made to fit:** 100 MW × 8760 h = 87.6 crore units at LF 1: so 1 rupee: whenever you see 87.6 or 43.8, look for 8760.

**Who pays for a bad load factor?** Everybody. That is why there are tariffs which make night power cheaper, and why pumped storage is built.

**A quick formula:** cost = $\dfrac{A}{LF} + B$: a hyperbola: the first improvements help most: from 0.3 to 0.4 saves 83 paise, from 0.8 to 0.9 only 14.
:::remember **Cost per unit = fixed/units + running.**
```

So, as said in *Load curves and load factors*: **high load factor and high diversity factor both give cheaper energy.**

## Depreciation

The plant loses value every year as it wears out. Money must be set aside so that a new plant can be bought when this one is worn out. Two common ways:

### Straight-line method

The same amount every year, with no interest counted. The total loss in value is (first cost − salvage value), spread equally over the life.

```formula
$$\text{Annual depreciation} = \frac{\text{first cost} - \text{salvage value}}{\text{useful life (years)}}$$
```

### Sinking fund method, and where its formula comes from

A fixed amount $A$ is put in a bank every year, and it earns compound interest at rate $r$. At the end of $n$ years the fund must equal $(P - S)$, the first cost minus the salvage value.

- The deposit made at the end of year 1 earns interest for $n-1$ years and grows to $A(1+r)^{n-1}$.
- The deposit of year 2 grows to $A(1+r)^{n-2}$, and so on.
- The last deposit earns nothing: it is just $A$.

Add them up (a geometric series):

$$A\left[1 + (1+r) + \dots + (1+r)^{n-1}\right] = A\,\frac{(1+r)^n - 1}{r} = P - S$$

```formula
**Sinking fund:**
$$A = (P - S)\,\frac{r}{(1+r)^n - 1}$$
```

The yearly amount is **smaller** than in the straight-line method, because the interest does part of the saving for you.

```example Straight line and sinking fund
:::given
A plant costs ₹50 crore, will last 25 years and will be sold for ₹5 crore as scrap. Interest 10 % a year.
:::find
Yearly depreciation by both methods.
:::idea Straight line: put aside the same sum. Sinking fund: the sum grows with interest, so less is enough.
:::step Straight line
(50 − 5) / 25 = 45 / 25 = 1.8 crore a year
:::step Sinking fund: growth factor
$(1.1)^{25} \approx 10.83$, so $(1.1)^{25} - 1 \approx 9.83$
:::step Sinking fund: yearly deposit
A = 45 × 0.1 / 9.83 ≈ 0.46 crore a year
:::answer
Straight line: **₹1.8 crore** a year. Sinking fund: about **₹0.46 crore** a year, because 25 years of compound interest make up the rest.
:::more **A piggy bank with interest:** 0.46 crore each year for 25 years are only 11.5 crore of your own money; the other 33.5 are interest.

**Wrong turns**
- 50 instead of 45: the scrap value comes back.
- 25 deposits without interest = straight line.

**Value after 10 years:** straight line: 50 − 18 = 32. Sinking fund: saved: $0.46\times\dfrac{1.1^{10} - 1}{0.1} = 7.3$: value 42.7: in the early years the plant loses little on paper, later more.

**A third way:** diminishing value: each year the same **percentage**: $1 - \left(\frac{5}{50}\right)^{1/25} = 8.8\%$: 4.4 crore in the first year, then less and less: near to reality for machines.

**Comparison in exams:** first-year depreciation: diminishing > straight line > sinking fund.
:::remember **A = (P − S)·i/((1 + i)ⁿ − 1).**
```

## Tariffs: how consumers are charged

A **tariff** is the rate (method) by which consumers pay for electricity. A good tariff should:

- recover all the costs (fixed and running) plus a fair profit;
- be fair to different classes of consumers;
- **encourage a high load factor** (use more off-peak) and a **high power factor**;
- be simple to understand.

The best tariffs simply copy the **shape of the cost**: the supplier has a cost for the **plant kept ready** (set by your maximum demand) and a cost for the **fuel burnt** (set by your kWh). A tariff that charges for both sends each consumer the true bill for what they cause.

### Types of tariff

1. **Simple tariff:** one fixed rate per kWh for all units. Easy, but does not reflect the fixed cost: a consumer with a huge peak and few units pays too little for the plant kept ready for him.
2. **Flat-rate tariff:** different fixed rates per kWh for different types of consumers (e.g. lighting load and power load).
3. **Block-rate tariff:** the first block of units at one rate, the next block at another rate, and so on. (Indian domestic tariffs use rising blocks to save energy; for industry, falling blocks once encouraged more use.)
4. **Two-part tariff:** a charge on the **maximum demand (₹ per kW)** + a charge on the **energy (₹ per kWh)**. The first part recovers the fixed cost, the second the running cost. It matches the two kinds of cost exactly. Industrial consumers pay this way.
5. **Maximum demand tariff:** like two-part, with the maximum demand actually measured by a maximum-demand meter.
6. **Power factor tariff:** penalises low power factor: the demand is charged in **kVA** instead of kW, or there is a sliding scale (discount above a target pf, extra charge below it).
7. **Three-part tariff:** fixed charge (₹ per month) + ₹ per kW of MD + ₹ per kWh. This is the three-part annual cost turned into a bill.
8. **Time-of-day (ToD) tariff:** higher rate in peak hours, lower rate in off-peak hours. Running a washing machine at 2 pm instead of 7 pm becomes cheaper for the consumer, and it moves load out of the evening peak, so the supplier's maximum demand falls and the load factor improves.

**Why charge in kVA?** The current drawn is set by the kVA, not the kW ($I = \text{kVA}/(\sqrt3 V)$). Generators, transformers and cables must be sized for that current. A consumer with a poor power factor draws more current for the same kW, so the supplier must keep bigger equipment ready for him. Charging per kVA makes him pay for it, and makes it worth his while to fit capacitors.

```example A two-part tariff bill
:::given
Tariff: ₹200 per kW of maximum demand per month + ₹5 per kWh. A consumer has MD 10 kW and uses 1500 kWh in the month.
:::find
The bill and the average cost per unit; and the bill if the same units are used with an MD of only 5 kW.
:::idea You pay for the size of the pipe and for the water. A small peak makes the pipe cheaper.
:::step Demand part + energy part
200 × 10 + 5 × 1500 = 2000 + 7500 = 9500
:::step Average cost per unit
9500 / 1500 ≈ 6.33
:::step Same units, smaller peak
200 × 5 + 5 × 1500 = 1000 + 7500 = 8500
:::answer
Bill **₹9500** (about ₹6.33 a unit). Spreading the same use more evenly (higher load factor, MD 5 kW) cuts it to **₹8500**.
:::more **Where does each part come from?** The first pays the station and the lines that are kept ready for your peak; the second the coal.

**Wrong turns**
- 200 × 1500: kW and kWh exchanged.
- Yearly and monthly charge mixed: look at the words "per annum".

**Load factor:** $\dfrac{1500}{10\times720} = 0.21$; with 5 kW: 0.42. Average price: 6.33 → 5.67: a better load factor = cheaper units: just the sense of this tariff.

**When is a two-part tariff better than 7 rupees flat?** $2000 + 5x < 7x$: from 1000 units on.

**Household trick:** do not run geyser, iron and pump at the same time.

**The full family:** flat rate, block, two-part, maximum demand, power factor (kVA), time of day, three-part (a + b·kW + c·kWh).
:::remember **Bill = a·kW + b·kWh.**
```

```example Why kVA charging pushes up the power factor
:::given
A load takes 80 kW. The demand charge is per kVA.
:::find
The kVA demand at pf 0.8 and at pf 1.0.
:::idea At a poor pf one needs more kVA for the same kW, and pays for them.
:::step kVA = kW / pf
80 / 0.8 = 100 kVA; 80 / 1.0 = 80 kVA
:::answer
Raising the pf from 0.8 to 1 cuts the demand part of the bill by **20 %**.
:::more **The half-empty lorry:** you pay for the lorry (kVA), not for the goods (kW). At pf 0.8 a fifth of the lorry is filled with air.

**Wrong turns**
- 80 × 0.8 = 64.
- "25% less": from 100 to 80 is 20%; from 80 to 100 would be 25%.

**How is it done?** Capacitors: from pf 0.8 to 1: Q = 60 kVAr; to 0.95 only $80(0.75 - 0.329) = 33.7$ kVAr: kVA = 84.2. The last step from 0.95 to 1 needs 26 kVAr for a gain of only 4 kVA: not worth it: the **most economical** pf lies at about 0.95.

**Formula for it:** $\cos\phi = \sqrt{1 - (y/x)^2}$, y = yearly cost per kVAr, x = demand charge per kVA: often asked in APSC-type papers.

**Losses in the works' own cables** fall too: by $1 - 0.8^2 = 36\%$.
:::remember **kVA = kW/pf.**
```

## Summary of this topic

- Fixed (interest, depreciation, taxes) and semi-fixed costs are independent of energy: **standing charges**. Running costs (fuel) depend on energy.
- Cost per kWh = fixed cost ÷ ($P_m\times LF\times8760$) + running cost: falls as 1/LF as the load factor rises.
- Straight-line depreciation = (cost − salvage) ÷ life. Sinking fund $A = (P-S)\,r/[(1+r)^n-1]$: smaller, because interest helps.
- Tariffs: simple, flat, block, **two-part (₹/kW + ₹/kWh)**, maximum demand, power factor (kVA), three-part, time-of-day. The best tariffs copy the shape of the supplier's cost.

## How the exam asks it

```remember
- Annual cost = fixed cost (interest, depreciation) + running cost (fuel). Higher load factor spreads the fixed cost, so cost per unit falls.
- Two-part tariff: a charge per kW of maximum demand plus a charge per kWh.
- Straight line depreciation: equal amount each year; sinking fund: equal deposits that earn interest.
```

**Typical GATE-style question:** *"A two-part tariff charges consumers on…"* **Maximum demand (kW) and energy used (kWh).**
