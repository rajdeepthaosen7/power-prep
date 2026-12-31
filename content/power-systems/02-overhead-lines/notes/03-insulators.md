## What an insulator must do

The tower is earthed. The insulator holds the live conductor on the tower and stops current leaking to earth. So it has two jobs at once: a **mechanical** job (hold up hundreds of kilograms of wire in wind and ice) and an **electrical** job (stand between full line voltage and earth without letting current through). Each wish in the list below comes from one of those two jobs.

```definition
A good insulator should have:
- **high mechanical strength** (to carry the conductor's weight and tension, wind and ice);
- **high dielectric strength** and **high insulation resistance** (so it does not leak or puncture);
- a non-porous surface, free from cracks and impurities, so that moisture and gases cannot enter;
- **puncture strength much higher than flashover voltage**, so that if the voltage is too high, the arc flashes **over** the surface through air (the insulator survives) instead of **punching through** the material (the insulator is destroyed). Safety factor = puncture strength ÷ flashover voltage, about 10 for pin insulators.
```

## Flashover and puncture: choosing how it fails

![Flashover is an arc through the air round the outside; puncture is a breakdown through the body of the insulator](fig:c-ps2-flashover)

Sooner or later a lightning surge or a switching surge will be more than any insulator can hold. Something will break down. We cannot stop that, but we can **choose where** it happens.

- **Flashover:** the arc jumps through the **air** round the outside. Air heals itself: once the surge passes and the breaker clears the arc, the air is as good as new. The insulator may get a scorch mark but keeps working.
- **Puncture:** the arc drills **through** the porcelain or glass. A solid does not heal. The insulator now has a conducting path inside it and must be replaced.

So the insulator is shaped so that the air path breaks down long before the solid does. It is the same idea as a fuse: build in a weak point, and put it where failure is cheap.

```formula
$$\text{Safety factor} = \frac{\text{puncture strength}}{\text{flashover voltage}} \qquad (\approx 10 \text{ for pin insulators})$$
```

### Which surge decides the insulation: lightning or switching?

The insulation must stand two kinds of surge, and they grow in different ways.

- A **lightning** surge comes from outside. Its size depends on the current of the stroke and on the earthing of the tower. The cloud does not know whether it hits a 132 kV line or a 765 kV line, so this surge does **not** grow with the line voltage.
- A **switching** surge is made by the system itself, when a breaker opens or closes a long line. It is about 2.5 to 3 times the peak phase voltage, so it **grows with the line voltage**.

Put numbers on the second one, with 2.5 times: a 132 kV line has a peak phase voltage of 108 kV and a surge of about 270 kV. A 765 kV line has 625 kV and a surge of about 1,560 kV. So up to about 220 kV lightning is the harder test. At **EHV (400 kV and above)** the switching surge takes over.

```remember
Insulation of an EHV line (400 kV and above) is decided by **switching over-voltages**; at lower voltages by **lightning**.
```

```example Safety factor of a pin insulator
:::given
A pin insulator flashes over at 80 kV. Its body punctures at 800 kV.
:::find
Safety factor.
:::idea It is better if the spark goes outside over the surface than through the body. The body must hold much longer.
:::step Puncture ÷ flashover
800 / 80
:::answer
Safety factor = **10**. A surge would have to be ten times above the flashover level before it damaged the insulator itself.
:::more **A dam with an overflow:** at high water it should run over the top, not break through the wall. A flashover is over in a moment, and the insulator is as good as before. A puncture is a hole for ever.

**Wrong turns**
- 0.1: turned round.
- Safety factor against the **working** voltage: another number: flashover ÷ working voltage (80/19 ≈ 4 for a 33 kV line).

**Which insulator where?**

| type | used |
|---|---|
| pin | up to 33 kV |
| suspension | above 33 kV: discs of 11 kV |
| strain | dead ends, corners, river crossings |
| shackle | low voltage |
| stay | in the guy wire |

**Why the skirts?** They keep dry places in the rain and make the creepage path long: about 25 mm for each kV in dirty air. The wet flashover voltage is lower than the dry one.

**Glass or porcelain?** A broken glass disc falls to pieces and is seen from the ground.
:::remember **Safety factor = puncture/flashover.**
```

## Why sheds, and why insulators fear moisture

A clean dry insulator surface hardly conducts at all. But rain mixed with dust, salt or smoke leaves a thin **wet film** that does conduct. Current creeps along this film from the live end to the earthed end. If the creeping path is short, this leakage grows into a flashover at normal voltage.

The **sheds** (petticoats, rain-sheds, flanged discs) fix this in two ways:

1. They make the surface path wind in and out, so the **creepage distance** is several times the straight distance.
2. The **underside of each shed stays dry**, like the underside of an umbrella in rain. A dry band breaks the wet path.

**Heat makes it worse.** An insulator has very few free charges to carry current. Heat gives more of them enough energy to break free, so the resistance **falls as temperature rises**: a **negative temperature coefficient**. That can run away: leakage heats the insulator, heat lowers its resistance, which lets more leakage through, which heats it more.

```remember
- **Flashover**: an arc through the air along the outside of the insulator. **Puncture**: breakdown through the body of the insulator.
- Insulating materials have a **negative temperature coefficient of resistance**: their resistance falls as they get hot. Moisture also lowers their resistance.
- The sheds (petticoats, rain-sheds, flanged discs) **increase the creepage distance** (the path along the surface), so leakage and flashover in rain are less.
```

## Insulator materials

```formula
| Material | Points to remember |
|---|---|
| **Porcelain** | most common; made of clay, quartz and feldspar, glazed to shed water; mechanically strong; dielectric strength about 60 kV/cm |
| **Toughened glass** | cheaper, higher dielectric strength (about 140 kV/cm), transparent so cracks are seen easily; moisture condenses on it more |
| **Polymer (composite)** | fibreglass rod with silicone-rubber sheds; very light, water-repellent, good in pollution; used more and more on new lines |
```

**Why toughened glass is easy to inspect.** Toughened glass is made with its outer skin squeezed tight and its inside pulled. When it is damaged, that locked-in stress is released all at once and the whole shell shatters. A lineman on the ground sees the gap in the string straight away. A crack in porcelain, by contrast, can hide inside the body until it fails.

## Types of insulators

![Pin insulator with the conductor on top, and a suspension string of discs with the conductor hanging below](fig:c-ps2-insulators)

```formula
| Type | How it is used | Voltage |
|---|---|---|
| **Pin type** | fixed on a steel pin on the cross-arm; conductor tied in the groove on top | up to about 33 kV (becomes too big and costly above this) |
| **Suspension type** | a **string of discs** hung from the cross-arm; conductor at the bottom end | above 33 kV; about one disc per 11 kV |
| **Strain type** | a suspension string turned horizontal, to take the full pull of the conductor | dead ends, sharp turns (angle towers), road and river crossings |
| **Shackle type** | small spool mounted on a bolt, horizontal or vertical | low-voltage distribution lines, service lines |
| **Post type** | rigid column bolted on a base | substations, bus bars |
```

### Why pin insulators stop at about 33 kV

A higher voltage needs a longer flashover path and thicker porcelain. A pin insulator is **one piece**, so it simply has to grow. That causes three problems together:

1. **Making it.** Porcelain is baked. A very thick piece cools unevenly in the kiln and gets hidden cracks and air pockets inside, which are exactly the flaws that cause puncture.
2. **Holding it.** The pin is a cantilever. A taller, heavier insulator with the conductor on top puts a big bending load on the pin.
3. **Replacing it.** If one big piece fails, the whole costly piece goes.

The suspension string avoids all three. Every disc is the **same small standard unit** (good for about 11 kV), easy to make flaw-free. For more voltage, add more discs, like adding carriages to a train. A damaged disc is replaced alone, the string can swing and so is not bent, and the conductor hangs **below** the cross-arm, which leaves the earth wire on top a better position to shield it from lightning.

```example How many discs for a 132 kV line?
:::given
A 132 kV three-phase line; each disc is good for about 11 kV.
:::find
A rough number of discs per string.
:::idea The string hangs between a phase and earth, so phase voltage. Then a few for safety.
:::step A string sits between one phase and the earthed tower, so it sees the phase voltage
$132 / \sqrt{3} = 76.2$ kV
:::step Divide by the rating of one disc
76.2 / 11 = 6.9, so 7 discs
:::step Add margin: the discs do not share the voltage equally (lesson 4), and one disc may fail
7 + 2 = 9
:::answer
About **9 discs**, which is what 132 kV strings in India commonly use. The same reasoning gives 13 to 14 discs at 220 kV and 23 to 24 at 400 kV.
:::more **A rope ladder with rungs:** each rung takes about 11 kV.

**Wrong turns**
- 132/11 = 12: line voltage: the string hangs from the earthed tower.
- 7 without a reserve.

**A fast rule:** line voltage ÷ 11 ÷ 1.73 + 1 to 3. For 220 kV: 11.5 + 2 = 13 to 14 ✓; 400 kV: 21 + 2 = 23 ✓.

**From the road:** count the discs of a line and you know its voltage: 3 = 33 kV, 5 to 6 = 66 kV, 9 = 132, 14 = 220, 23 = 400. Try it on your next journey: an easy way to impress an interviewer.

**What really decides?** Not the normal voltage but surges by lightning and switching, and dirt with fog near the sea.

**Strain strings** have one or two discs more than hanging ones, since they carry the whole pull and are changed with more trouble.
:::remember **132 kV: 76 kV/11 ≈ 7, + 2 = 9.**
```

```remember
- Advantages of suspension insulators over pin insulators: each disc is designed for about 11 kV, so any voltage is covered by adding discs; a damaged disc is replaced alone; the string swings and takes up stresses; the conductor hangs lower, which helps lightning protection by the earth wire.
- Where the line is **dead-ended**, takes a **sharp turn**, or crosses a river or road, there is a big pull on the insulator: use **strain** insulators.
```

```watchout
- Strain insulators are not the same as shackle insulators. Shackles are small LT insulators; strain insulators are high-voltage strings that take the line pull.
- Sheds **increase** creepage distance; they do not decrease it.
- A string sees the **phase** voltage (line voltage ÷ √3), not the line voltage, because it sits between one conductor and the earthed tower.
```

## Summary of this topic

- Puncture strength ≫ flashover voltage, so failure is a harmless flashover through self-healing air.
- Sheds lengthen the creepage path and keep a dry band under each shed.
- Insulators have a negative temperature coefficient: hot and wet means more leakage.
- Porcelain (most common), toughened glass (shatters, so faults are easy to see), polymer.
- Pin (≤ 33 kV, one piece gets too big), suspension (> 33 kV, ~11 kV per disc, add discs), strain (dead ends, turns, crossings), shackle (LT), post (substations).

## How the exam asks it

```remember
- Pin insulator: up to about 33 kV. Suspension (disc) string: above 33 kV, one disc per about 11 kV. Strain insulators at dead ends and sharp turns.
- Porcelain is the most used material; toughened glass shows faults easily (shatters).
```

**Typical GATE-style question:** *"Pin insulators are not used above about…"* **33 kV.**
