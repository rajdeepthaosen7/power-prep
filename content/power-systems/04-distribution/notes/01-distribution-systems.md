## The last mile

Transmission lines bring power at 132 kV or 400 kV to a substation near a town. From there, **distribution** takes it the last few kilometres to every house, shop and factory. This part of the system is huge (it has far more wire than transmission) and it is where most of the losses and most of the complaints about voltage happen. So the questions here are practical: how is the network arranged, why is each level at the voltage it is, and how do we keep the voltage good at the far end?

## Feeder, distributor and service mains

Picture a tree. The trunk carries everything, the branches carry less, and the leaves take what they need.

![Feeder, distributor and service mains, drawn as a tree](fig:c-ps4-tree)

```definition
- **Feeder:** carries power from the substation to an area. **No consumer is tapped from it**, so the current is the same all along. It is sized for **current-carrying capacity** (heating).
- **Distributor:** runs along the street with consumers tapped off along its length. Its current changes from point to point. It is sized for **voltage drop**: the consumer at the end must still get a voltage within the legal limit (about ±6 %).
- **Service mains:** the short cable from the distributor into a consumer's premises.
```

**Why the two are sized differently.** Ask, for each one, "who suffers if the voltage at its far end is low?"

- At the far end of a **feeder** there is no consumer, only a distribution transformer or a distributor's feeding point. If the voltage there sags a little, the transformer's tap changer or the substation's voltage control puts it right. So voltage drop does not decide the feeder's size. What can hurt a feeder is **heat**: it carries the full current of the whole area along its whole length, and $I^2R$ heating is what limits it.
- Along a **distributor** there are consumers at every point, and nobody can adjust the voltage at each house. The last house gets whatever is left after every drop on the way. So the distributor must be thick enough that this last house stays within about 6 %. Its current is not even the same all along, so "carrying capacity" is not the tight limit; **voltage drop** is.

The pair "feeder → current, distributor → voltage drop" is asked very often, and now you know the reason behind it rather than just the pair.

## Voltage levels, and why 400 V and 230 V go together

```remember
- **Primary distribution:** 11 kV (sometimes 33 kV), 3-phase, 3-wire.
- **Secondary distribution:** **400/230 V, 3-phase, 4-wire**. 400 V between lines for motors, 230 V line to neutral for lights and fans.
```

Where do the two numbers come from? A star-connected transformer secondary has three windings, each with one end joined at the **neutral**. Each winding gives 230 V, and the three voltages are 120° apart. The voltage between two line wires is the gap between the tips of two of these 230 V arrows.

![Phase voltages 230 V, 120° apart; the voltage between two tips is 400 V](fig:c-ps4-400-230)

Join the tips of two arrows that are 120° apart. Drop a perpendicular from the neutral onto that line: it splits the line into two equal halves, each opposite a 60° angle, so each half is $230 \sin 60° = 230 \times \frac{\sqrt{3}}{2}$.

```formula
$$\fx{V_{line} = 2 \times 230 \times \frac{\sqrt{3}}{2} = \sqrt{3} \times 230 \approx 400\ \text{V}}$$
In any balanced star: line voltage $= \sqrt{3} \times$ phase voltage.
```

**Why a 4th wire?** A house needs only one phase and a return path. The neutral is that return path, so houses are spread across the three phases, each between one line and the neutral. If the three phases were loaded exactly equally, the three return currents (equal in size, 120° apart) would add up to zero and the neutral would carry nothing, just as the three 230 V arrows above add up to zero. Real streets are never exactly balanced, so the neutral carries the small **difference** current. That is why it can be thinner than the line wires (often half the size), but it can never be left out.

## Why distribute at 11 kV at all? Loss goes as one over voltage squared

For the same power, a higher voltage needs a smaller current. Loss in the wire is $I^2R$, so halving the current cuts the loss to a quarter.

```formula
For the same power $P$ over the same wire (resistance $R$), at power factor $\cos\phi$:
$$I = \frac{P}{\sqrt{3}\,V\cos\phi}\quad\Rightarrow\quad \fx{P_{loss} = 3I^2R = \frac{P^2 R}{V^2\cos^2\phi}}$$
So the loss is proportional to $1/V^2$ (and also to $1/\cos^2\phi$, which is why a poor power factor is so costly).
```

```example Worked example 1: the same 100 kW at 400 V and at 11 kV
A load of $\given{100\ \text{kW}}$ at unity power factor is to be carried over the same 3-phase line, first at $\given{400\ \text{V}}$ and then at $\given{11\ \text{kV}}$. Compare the line currents and the losses.
:::given $P = 100$ kW, unity pf, same wire both times
:::find current in each case, and how many times larger the loss is at 400 V
:::idea The same power at a high voltage needs little current, and the loss goes with its square.
:::step Current at 400 V, from $\fx{I = P / (\sqrt{3} V)}$
$100000 \div (1.732 \times 400) = 144.3$ A
:::step Current at 11 kV
$100000 \div (1.732 \times 11000) = 5.25$ A
:::step Loss goes as current squared, so the ratio is $(144.3 / 5.25)^2 = (11000/400)^2$
$27.5^2 \approx 756$
:::answer $\ans{144\ \text{A against}\ 5.25\ \text{A; the loss at 400 V is about 756 times larger}}$
:::more **One big lorry against 27 small carts:** each cart wears the road.

**Wrong turns**
- 27.5 times: the current ratio, not squared.
- $P/V$ without √3: 250 A: single-phase. The ratio of losses is still right.
- "Resistance is $V^2/P$, so the loss grows with V".

**What is the loss really?** With 1 km of 50 mm² aluminium (0.6 Ω per phase): at 400 V: $3\times144.3^2\times0.6 = 37.5$ kW: more than a third of the power; the drop would be 150 V of 400: impossible. At 11 kV: 50 W.

**So how long may a 400 V line be?** About 300 to 500 m. Therefore a small transformer stands at every corner: high-voltage distribution (HVDS): the shorter the 400 V part, the less loss and theft.

**Where are India's losses?** About 4% in transmission, 11 to 15% in distribution (AT&C): the low-voltage end is the weak one: just what this example shows.
:::remember **Loss ∝ 1/V². So bring 11 kV close to the houses.**
```

That is the whole reason for the layout: carry power at 11 kV for kilometres, and step down to 400/230 V only in the last few hundred metres, close to the consumers.

## How the network is laid out

![Radial and ring main systems](fig:c-ps4-schemes)

**Radial system.** Each distributor is fed from one end only, like the branches of a tree. It is the simplest and cheapest. But it has two weaknesses, and both follow from "one path only":

- A fault anywhere cuts off **every consumer beyond it**, because there is no other way for power to reach them.
- The consumer at the far end sees the **lowest and most fluctuating voltage**. Every section between that consumer and the substation carries current for other people too, and the voltage at the far end is the supply voltage minus the drop in **all** those sections. When anyone upstream switches on a load, that drop changes, so the far-end voltage moves even though the far-end consumer did nothing.

**Ring main.** The distributors form a closed loop, so every consumer is fed from **two sides**. If one section fails, it is isolated and the supply comes round the other way. The voltage is also steadier, because each load's current now splits between two paths, so each path carries less and drops less. It costs a little more (extra cable to close the loop, and more switches).

**Interconnected (mesh) system.** A ring fed from more than one substation. The most reliable and the most expensive; used in big cities.

| Scheme | Reliability | Voltage at the far end | Cost |
|---|---|---|---|
| Radial | lowest | poor, fluctuates | cheapest |
| Ring main | high | better | moderate |
| Interconnected | highest | best | highest |

## AC or DC distribution?

AC is used almost everywhere for one reason: a **transformer** can raise or lower its voltage cheaply, and the example above shows how much that is worth. DC distribution survives where DC is needed anyway: electric traction, electrolysis, battery charging and, more and more, data centres and solar systems.

## Distribution transformers: built for all-day efficiency

A distribution transformer has two kinds of loss, and they behave very differently:

- **Core loss** ($P_i$, hysteresis and eddy currents in the iron) depends on the voltage and the frequency. Both stay fixed, so this loss is **the same at every load**, and it goes on all 24 hours, even at night when nobody draws anything.
- **Copper loss** is $I^2R$ in the windings. At a fraction $x$ of full load the current is $x$ times full-load current, so the copper loss is $x^2 P_{cu}$, where $P_{cu}$ is the full-load copper loss.

**Where is the efficiency highest?** At load fraction $x$ (with full-load rating $S$ and power factor $\cos\phi$):

$$\eta = \frac{xS\cos\phi}{xS\cos\phi + P_i + x^2 P_{cu}}$$

Divide top and bottom by $x$. The efficiency is highest when the bottom's extra part, $\dfrac{P_i}{x} + xP_{cu}$, is smallest. The first term falls as $x$ grows and the second rises, so the smallest total is where the slope is zero:

$$-\frac{P_i}{x^2} + P_{cu} = 0 \quad\Rightarrow\quad x^2 P_{cu} = P_i$$

```formula
Maximum efficiency occurs when **copper loss = core loss**:
$$\fx{x^2 P_{cu} = P_i \quad\Rightarrow\quad x = \sqrt{\frac{P_i}{P_{cu}}}}$$
```

![Core loss stays flat; copper loss grows as load squared; they cross at the best-efficiency load](fig:c-ps4-losses-load)

Now the design choice makes sense. A distribution transformer is fully loaded for only a few evening hours and lightly loaded the rest of the day. If it had a large core loss, it would waste that all day and all night. So it is built with a **small core loss**, smaller than its full-load copper loss. With $P_i = 1$ kW and $P_{cu} = 2$ kW, maximum efficiency comes at $x = \sqrt{1/2} \approx 0.71$, roughly three-quarter load, which is where the transformer actually spends its busy hours. A **power** transformer in a generating station, which runs near full load all the time, is designed the other way, with its maximum efficiency close to full load.

Because the load changes through the day, a single efficiency figure at one load means little. The figure of merit is the **all-day efficiency**:

```definition
**All-day efficiency** = energy output in 24 hours ÷ energy input in 24 hours (both in kWh).
```

```example Worked example 2: all-day efficiency (exam type)
A $\given{100\ \text{kVA}}$ distribution transformer has core loss $\given{1\ \text{kW}}$ and full-load copper loss $\given{2\ \text{kW}}$. In a day it supplies full load at unity pf for $\given{6\ \text{h}}$ and half load at unity pf for $\given{10\ \text{h}}$, and no load for the rest. Find the all-day efficiency.
:::given 100 kVA, $P_i = 1$ kW, $P_{cu,fl} = 2$ kW
:::find $\eta_{\text{all-day}}$
:::idea Count energy for the whole day: the iron works 24 hours, the copper only when loaded.
:::step Output energy
$100 \times 6 + 50 \times 10 = 1100$ kWh
:::step Core loss runs all 24 hours, loaded or not
$1 \times 24 = 24$ kWh
:::step Copper loss goes as (load)²: full load $2 \times 6$, half load $2 \times 0.25 \times 10$
$12 + 5 = 17$ kWh
:::step $\fx{\eta = \text{out} / (\text{out} + \text{losses})}$
$1100 \div (1100 + 24 + 17) = 1100 \div 1141$
:::answer $\ans{\eta_{\text{all-day}} \approx 96.4\ \%}$
:::more **A shop with rent and wages:** the rent (iron) runs day and night, the wages (copper) only for working hours.

**Wrong turns**
- Core loss only for 16 hours.
- Copper loss at half load: ½ instead of ¼: 22 kWh: 96.0%.
- Mean of the efficiencies at each load.

**Ordinary efficiency at full load:** 100/103 = 97.1%; at half load 50/51.5 = 97.1%: the same: because the best point lies between: $x = \sqrt{1/2} = 0.71$.

**All-day is always lower** than the ordinary one: hours without load give only loss.

**Design:** a distribution transformer is lightly loaded most of the time: so small **iron** loss: best efficiency at about 50 to 60% load. A power transformer in a station runs near full load: best at 80 to 100%.

**With power factor 0.8:** output × 0.8, losses the same (load in kVA): $\dfrac{880}{921} = 95.5\%$: usual next question.

**In money:** 41 kWh a day: about 1 lakh rupees a year for each such transformer.
:::remember **Copper: x² × hours.**
```

Notice that the core loss (24 kWh) is bigger than the copper loss (17 kWh) over the day, even though the core loss is only half the full-load copper loss. That is the "all day" effect, and it is exactly why designers keep the core loss small.

## The reason behind each result

- **Feeder sized for current:** no consumer on it, so its end voltage can be corrected; only heating limits it.
- **Distributor sized for voltage drop:** the last consumer gets what is left and nobody can correct it.
- **400 = √3 × 230:** two 230 V phases 120° apart; the gap between their tips is $2 \times 230 \sin 60°$.
- **Neutral can be thin:** balanced return currents cancel; it carries only the imbalance.
- **High-voltage distribution:** loss $\propto 1/V^2$; 11 kV instead of 400 V cuts loss about 756 times.
- **Radial far end fluctuates:** it carries the drop of every section upstream, and other people's loads change that drop.
- **Best efficiency at copper loss = core loss:** minimising $P_i/x + xP_{cu}$.
- **Small core loss for distribution transformers:** core loss runs 24 hours; full load lasts only a few.

## How the exam asks it

```remember
- Feeder: sized for **current**; distributor: sized for **voltage drop**.
- Secondary distribution: **3-phase, 4-wire, 400/230 V**; line voltage $= \sqrt{3} \times$ phase voltage.
- Line loss $\propto 1/V^2$ and $\propto 1/\cos^2\phi$ for the same power.
- Ring main is more reliable than radial; radial is the cheapest.
- Maximum transformer efficiency when **copper loss = core loss**, at $x = \sqrt{P_i/P_{cu}}$.
- Distribution transformers: **core loss less than full-load copper loss**; judged by **all-day efficiency**.
```

```watchout
In all-day efficiency, the core loss is counted for **all 24 hours**, including the hours at no load. Copper loss is counted only for the loaded hours, and scaled by (load fraction)².
```

**Typical GATE-style question:** *"The main criterion for choosing the size of a distributor in a radial system is…"* **Voltage drop.**
