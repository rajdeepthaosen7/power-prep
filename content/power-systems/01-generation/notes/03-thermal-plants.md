## The idea in one line

A steam (thermal) power station burns coal to boil water, and the high-pressure steam spins a **turbine**, which drives the **alternator**. It is a giant pressure cooker whose whistle, instead of blowing off, pushes on the blades of a wheel. Most of India's electricity still comes from coal plants, so this is the plant you must know best.

![Steam power plant: the water–steam loop, and the path of the flue gas](fig:c-ps1-thermal)

## The water–steam cycle (Rankine cycle) step by step

The working fluid (water/steam) goes round a **closed loop**:

1. **Feed pump:** pumps water from the condenser into the boiler at **high pressure**. *The pressure of the whole cycle is developed by the feed pump.*
2. **Boiler:** heats the high-pressure water until it becomes steam (at constant pressure).
3. **Superheater:** heats the steam further, **above its saturation temperature**, so it is completely dry.
4. **Turbine:** the steam expands from high pressure to a very low pressure and its heat energy becomes mechanical work.
5. **Condenser:** the exhaust steam is cooled by cooling water and turns back to water. This water goes back to the feed pump. The loop is complete.

```remember
Pump → raises **pressure**; boiler → makes **steam**; superheater → raises **temperature** of steam; turbine → gives **work**; condenser → turns steam back to **water** at low pressure.
```

### Why pump water, and not steam?

Why not just compress the exhaust steam and send it back to the boiler? Because squeezing a gas takes a great deal of work, while pushing a liquid takes very little. One kilogram of steam at the condenser fills a room-sized volume; one kilogram of water fills a one-litre bottle. Work to raise pressure is (volume) × (pressure rise), so pumping the tiny volume of water costs perhaps 1 % of what the turbine gives. That is the whole trick of the steam cycle: **expand a big volume (steam) to get work, then shrink it back to a small volume (water) by cooling, which costs no work, and pump the small volume**.

### Why does the condenser throw away so much heat?

To turn steam back into water we must take away its **latent heat** (about 2300 kJ for every kg). This heat cannot be avoided: without condensing, we would have to compress steam, which, as we just saw, would eat up the turbine's work. And the condenser is cold (about 40 °C), so this heat is at too low a temperature to do useful work. It goes into the cooling water and then into the air at the cooling tower.

That is why **the biggest loss in a steam plant is in the condenser**, about half of all the heat in the coal.

![Where 100 units of coal heat go in a steam power station](fig:c-ps1-heat-flow)

### Why does a vacuum in the condenser give more work?

Water boils at 100 °C at normal air pressure, but at a lower temperature when the pressure is lower (that is why food cooks slowly in the hills). Cooling water at about 30 °C can condense steam at about 40 °C, and at 40 °C the steam pressure is only about **0.07 bar**, a strong vacuum.

The turbine's work comes from the steam falling from the boiler pressure to the exhaust pressure. Just as water falling from a greater height gives more energy, steam that can expand down to 0.07 bar instead of 1 bar gives noticeably more work from the same steam. So the condenser does two jobs: it **lowers the back pressure** (more work) and it **recovers the pure water** for re-use.

## The main parts and what each one does

### Coal handling and the furnace

Coal is crushed and ground to fine powder (**pulverised**) in mills and blown into the furnace with air. A fine powder has a huge surface area touching the air, so it burns quickly and completely, like a gas. (A log burns slowly; sawdust blown into a flame burns in a flash.)

### Boiler

Modern big stations use **water-tube boilers** (water inside the tubes, hot gases outside). A thin tube can hold very high pressure safely, just as a narrow pipe is harder to burst than a big drum, so water-tube boilers work at very high pressure. In **fire-tube boilers** the hot gases go inside the tubes and the water is in a big shell; they are small and low-pressure.

**Requirements of a good boiler (exam list):**

- it should give the **maximum steam with the minimum fuel**;
- it must be capable of **quick starting and loading** (to follow changes of load);
- it should have **no joints exposed to flames** (joints weaken in the fire);
- it must **burn the fuel efficiently** (exam lists also say: capable of burning low-ash coal efficiently);
- low first cost, little attention while running, all parts easy to reach for inspection and cleaning, light weight, small floor space.

### Superheater

Raises the steam temperature above saturation. Superheated (dry) steam:

- gives more work per kg of steam. The reason is the same as for any heat engine: heat taken in at a **higher temperature** can be turned into work more completely (the best possible efficiency is $1 - T_{\text{cold}}/T_{\text{hot}}$, with temperatures in kelvin);
- does not condense inside the turbine too early, so the blades are not eroded by water drops, which hit the fast-moving blades like sand-blasting.

In **modern high-pressure utility boilers**, the latent heat of water becomes small at high pressure, so a large part of the heat goes into superheating. **More than 40 % of the total heat absorbed in making steam is taken up in the superheaters.**

A **reheater** heats the steam again after it has passed the high-pressure part of the turbine. This also improves efficiency and keeps the steam dry in the last stages.

### Economiser

The hot **flue gases** (the gases left after burning) still carry a lot of heat. The economiser uses them to **heat the feed water** before it enters the boiler. *The feed water coming to the economiser is heated by the flue gases.* Heat that would have gone up the chimney is caught and put back, so less coal is burnt: hence the name "economy".

### Air preheater

After the economiser, the flue gases heat the **air** going into the furnace. Cold air would first have to be warmed up by the flame itself, cooling the flame; hot air lets the coal burn better and saves more fuel.

### Electrostatic precipitator (ESP)

Indian coal has a lot of ash. Fine ash ("fly ash") is carried by the flue gases. Before the gases go up the chimney, the ESP gives the dust particles an electric charge and collects them on plates of the opposite charge, the way a rubbed balloon picks up bits of paper. *The electrostatic precipitator collects the dust (ash) particles from the flue gases.*

### Draught system and chimney

Fans move the air and gases: the **forced draught (FD) fan** pushes air into the furnace and the **induced draught (ID) fan** pulls the flue gases out and sends them up the **chimney**.

### Condenser and cooling tower

The condenser keeps a **vacuum** at the turbine exhaust (see above). The cooling water that takes heat from the condenser is cooled in a **cooling tower** (or taken from a river).

### Ash handling, water treatment

Bottom ash and fly ash are removed and disposed of. Feed water is treated to remove salts, which would form scale in the boiler tubes. Scale is a poor conductor of heat, so the tube metal gets too hot and may burst.

## Efficiency, heat rate and coal consumption

- **Thermal efficiency** (heat → mechanical work at the turbine shaft): about 30–40 %. Most of the heat is lost in the condenser.
- **Electrical (generator) efficiency:** about 95–98 %.
- **Overall efficiency** = thermal efficiency × electrical efficiency (energy passes through both stages one after the other, so the fractions multiply).

### Where does 860 come from?

$$1\ \text{kWh} = 1000\ \text{W}\times3600\ \text{s} = 3\,600\,000\ \text{J} = 3600\ \text{kJ}$$

One kilocalorie is the heat that warms 1 kg of water by 1 °C, which is 4.186 kJ. So

```formula
$$1\ \text{kWh} = 3600\ \text{kJ} = \frac{3600}{4.186}\ \text{kcal} \approx 860\ \text{kcal}$$
```

### Coal needed per hour

In one hour a station of $P$ kW sends out $P$ kWh. That is $860P$ kcal of electrical energy. With overall efficiency $\eta$, the coal must supply $860P/\eta$ kcal of heat. Each kg of coal gives CV kcal (its calorific value). So:

```formula
$$\text{coal (kg/h)} = \frac{P\ (\text{kW})\times 860}{\eta_{\text{overall}}\times\text{calorific value (kcal/kg)}}$$
**Heat rate** = heat input per kWh $= 860/\eta$ kcal/kWh (or $3600/\eta$ kJ/kWh). A lower heat rate means a better plant.
```

```example Coal burnt per hour
:::given
A 50 MW station has an overall efficiency of 25 % and burns coal of calorific value 5000 kcal/kg.
:::find
Coal burnt per hour, and the heat rate.
:::idea One unit is worth 860 kcal. At 25 % the boiler needs four times as much.
:::step Heat needed per hour
50 000 kW × 860 / 0.25 = 43 000 000 / 0.25 = 172 000 000 kcal/h
:::step Divide by the heat in each kg of coal
172 000 000 / 5000 = 34 400 kg/h
:::step Heat rate = 860 / η
860 / 0.25 = 3440 kcal/kWh
:::answer
About **34.4 tonnes of coal per hour**; heat rate **3440 kcal/kWh**. Without a calculator: 860/0.25 = 3440 and 50 000/5000 = 10, so 3440 × 10 = 34 400 kg.
:::more **Feel the size:** 34 tonnes an hour: two lorries each hour, 825 t a day: a third of a goods train. Kilogram per unit: $34\,400/50\,000 = 0.69$ kg/kWh: Indian coal: 0.6 to 0.7 ✓.

**Wrong turns**
- × 0.25 instead of ÷: the plant would then give more than it takes.
- 860 kcal per kWh forgotten or 3600 used (that is kJ).

**With kJ:** 3600/0.25 = 14 400 kJ/kWh; coal 20 900 kJ/kg: 0.69 kg ✓.

**A modern plant** (supercritical, 40%): heat rate 2150: 0.43 kg/kWh: nearly 40% less coal for the same light. That is why old small units are closed.

**CO₂:** about 1 kg per kWh from coal; from gas half of it.

**Where do the 75% go?** Most into the cooling water; some up the chimney.
:::remember **Heat rate = 860/η; coal = heat/calorific value.**
```

```example Overall efficiency of a station
:::given
Boiler efficiency 85 %, turbine (thermal) efficiency 42 %, generator efficiency 97 %.
:::find
Overall efficiency.
:::idea Each stage passes on only its share.
:::step The stages are in a chain, so multiply
0.85 × 0.42 × 0.97 = 0.357 × 0.97 ≈ 0.346
:::answer
Overall efficiency ≈ **35 %**.
:::more **Three gates one after another:** each lets only a part pass: of 100 kg of coal 85 heat the steam, 36 turn the shaft, 35 light the lamp.

**Wrong turns**
- Average: 75%.
- Adding the losses: 15 + 58 + 3 = 76% → 24%: losses do not refer to the same whole.

**Which gate is worth improving?** The smallest: the turbine cycle: 42 → 45% gives +2.4 points in all. Generator 97 → 98: only +0.36.

**Why is the turbine so "bad"?** Carnot: between 540 °C (813 K) and 35 °C (308 K) at most 62% is possible, whatever one builds. The latent heat in the condenser must be thrown away.

**Net at the wires:** the station itself needs 6 to 8% (pumps, mills, fans): 34.6 × 0.93 = 32%. Exams call it auxiliary consumption.
:::remember **In a chain efficiencies multiply.**
```

## Supercritical plants

Above the **critical point of water** (about 221 bar and 374 °C) water turns to steam **without boiling**: there is no separate water and steam, no bubbles, it just gets thinner and thinner as it heats. A **supercritical** boiler works above this pressure. Since there is nothing to separate, it needs no steam drum (it is a "once-through" boiler).

**Why is it more efficient?** In an ordinary boiler a big part of the heat goes in at the boiling temperature (about 300 °C at normal boiler pressure). In a supercritical boiler the steam reaches 540–600 °C and more of the heat goes in at high temperature. Heat taken in at a higher average temperature turns into work more completely ($1 - T_{\text{cold}}/T_{\text{hot}}$ again).

Advantages:

- **higher efficiency** (about 40 % or more, against about 35 % for subcritical units), so **less coal per kWh**;
- so **less CO₂, SOx and NOx per kWh** and less ash;
- coal burns more completely; exam lists also add that low-grade coal can be used.

```watchout
Emissions are **reduced**, never "completely eliminated". An option saying NOx is completely eliminated is false.
```

India's new coal units are mostly supercritical (660 MW and 800 MW units) and ultra-supercritical.

## Choosing the site (in short)

Each point has a plain reason:

- Near the **coal supply** (pit-head plants) or a good rail link: a 500 MW plant burns about 7000 tonnes of coal a day, so carrying coal far is costly.
- Plenty of **water** for the condenser: half the coal's heat goes into the cooling water.
- Land for **ash disposal**: Indian coal can be 30–40 % ash.
- Away from towns (pollution) but not too far from the load (transmission cost).

## Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Cheaper to build than hydro or nuclear | Fuel (coal) cost is high and goes on all its life |
| Can be built near the load centre | Pollution (smoke, ash, CO₂) |
| Large unit sizes (500–800 MW) | Low efficiency (35–40 %) |
| Less space than hydro | Takes hours to start from cold: not good for sudden peaks |

**Why slow to start?** A boiler holds hundreds of tonnes of thick steel and water. Heating them too fast would crack the thick metal, because the hot inside would expand before the cool outside. So it is warmed slowly, over hours. Because a big coal unit is slow to start and cheap to run at full load, it is best used as a **base load** plant.

## Summary of this topic

- Feed pump builds the pressure; boiler makes steam; superheater raises its temperature; turbine gives work; condenser turns it back to water (keeps vacuum).
- Biggest loss: the condenser (latent heat at low temperature). We pump water, not steam, because pumping a liquid costs almost nothing.
- Economiser: flue gas heats feed water. Air preheater: flue gas heats air. ESP: removes dust (fly ash) from flue gas.
- 1 kWh = 3600 kJ = 860 kcal. Coal per hour $= P\times860/(\eta\times\text{CV})$; overall η = product of the stage efficiencies.
- Supercritical: above 221 bar, once-through, higher efficiency (heat taken in at higher temperature), lower emissions (not zero).

## How the exam asks it

```remember
- Rankine cycle: pump → boiler → turbine → condenser.
- Economiser heats feed water; air preheater heats combustion air (both use flue gas); superheater dries the steam.
- Condenser lowers back pressure, so the turbine gets more work.
- Overall efficiency is only about 30 to 40 %; heat rate = heat in ÷ kWh out.
```

**Typical GATE-style question:** *"In a thermal plant, the economiser uses the heat of the flue gases to heat…"* **The feed water.**
