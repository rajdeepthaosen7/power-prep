## Main parts of an overhead line

An overhead line carries power on **bare** conductors held high in the air. Why bare? Because air is a free insulator. Wrapping hundreds of kilometres of wire in plastic rated for 400 kV would cost far more than simply holding the wire far away from everything else. So the whole design of an overhead line is about three jobs: carry the current, hold the wire up, and keep it away from the earthed tower.

1. **Conductors:** carry the current (usually ACSR).
2. **Supports:** poles or towers that hold the conductors up.
3. **Insulators:** fixed to the supports; they hold the conductors and keep them insulated from the earthed support.
4. **Cross-arms:** carry the insulators on the support.
5. **Earth (ground) wire:** a steel wire at the top of the tower. Lightning strikes the highest thing around, so this wire takes the strike and leads it to earth through the tower, instead of letting it hit a phase conductor.
6. **Others:** lightning arresters, vibration dampers, fuses and isolating switches, phase plates, danger plates.

## Conductor materials

```definition
A good line conductor should have **high conductivity**, **high tensile strength** (so it can hang across long spans), **low weight per metre**, **low cost** and should not rust or corrode.
```

These wishes pull against each other. The best conductor (silver, then copper) is heavy and costly. The strongest wire (steel) conducts poorly. No single metal wins, which is why the winner, ACSR, is two metals working together.

```formula
| Material | Good points | Weak points | Use |
|---|---|---|---|
| Copper (hard-drawn) | highest conductivity, strong, long life | costly, heavy | short spans, old lines; mostly replaced |
| Aluminium | cheap, light (about 1/3 of copper's density) | conductivity about 60% of copper, low tensile strength, so more sag | low-voltage distribution |
| **ACSR** (aluminium conductor, steel reinforced) | steel core gives strength; aluminium outer strands carry the current; larger diameter means less corona | slightly heavier than all-aluminium | almost all transmission lines |
| AAAC (all-aluminium alloy) | lighter, strong, no steel to rust | costlier than ACSR | coastal and polluted areas |
| Galvanised steel | very strong, cheap | poor conductivity | earth wire, stay wire, very long river spans |
```

### Why aluminium beats copper on a line, even though copper conducts better

Take two wires with the **same resistance per kilometre**. Resistance is $R = \rho l / A$, so for equal $R$ and equal length, the area must be in the ratio of the resistivities:

$$\frac{A_\text{Al}}{A_\text{Cu}} = \frac{\rho_\text{Al}}{\rho_\text{Cu}} \approx \frac{2.8}{1.7} \approx 1.65$$

The aluminium wire must be about 1.65 times thicker in area. Now weigh them. Mass = density × area × length, and aluminium's density (2.7 g/cm³) is about 0.3 of copper's (8.9 g/cm³):

$$\frac{m_\text{Al}}{m_\text{Cu}} \approx 1.65 \times 0.30 \approx 0.5$$

So for the same job, aluminium is **half the weight**. Lighter wire means lighter towers, and aluminium is also cheaper per kilogram. And the thicker aluminium wire has a bonus: a larger diameter means a weaker electric field at its surface, so **less corona** (lesson 5 shows why).

```example Same resistance, how much lighter?
:::given
A copper line needs a conductor of 100 mm² area. Take $\rho_\text{Al}/\rho_\text{Cu} = 1.6$ and density ratio 2.7 / 8.9.
:::find
Area and relative weight of an aluminium conductor with the same resistance.
:::idea Aluminium conducts worse but is so light that it still wins.
:::step Same R means area in the ratio of resistivity
$A_\text{Al} = 1.6 \times 100 = 160$ mm²
:::step Weight ratio = area ratio × density ratio
$1.6 \times 2.7 / 8.9 = 1.6 \times 0.303 = 0.49$
:::answer
Aluminium needs **160 mm²** but weighs only **about half** as much as the copper conductor.
:::more **A thick straw of light wood against a thin stick of iron:** same strength of flow, half the weight to carry.

**Wrong turns**
- Weight 0.303: the area ratio forgotten.
- 1.6/0.303 = 5.3: the densities turned round: aluminium is the light one (2.7).

**Diameter:** $\sqrt{1.6} = 1.26$ times thicker. This helps against corona: a second gift.

**So why was copper ever used?** Smaller diameter: less wind and ice load, stronger, better joints. Aluminium alone is weak, therefore a steel core: ACSR: aluminium carries the current, steel carries the pull.

**Prices:** a kilogram of aluminium costs about a third of copper, and one needs half the kilograms: roughly a sixth of the price for the same resistance.

**In cables** weight matters less and space more: there copper is still found.

**Exam lines:** "for equal resistance, Al has 1.6 times the area, 1.26 times the diameter, half the weight."
:::remember **Al: 1.6 × area, half the weight.**
```

### ACSR: two metals, each doing what it is good at

![ACSR cross-section: steel strands in the centre (grey), aluminium strands around them (blue)](fig:c-ps2-acsr)

Aluminium alone is weak; a long span of it would stretch and sag too much. So we put a few **steel** strands in the middle to take the pull, and wrap **aluminium** strands around them to carry the current. Why is the steel inside and not outside?

- **Current crowds to the outside of a conductor at 50 Hz** (skin effect). The outer layers carry most of the current, so the good conductor must sit there.
- Steel conducts poorly and is magnetic. Placed outside, it would carry current badly and heat up. Inside, it carries almost no current and just does the mechanical work.
- The aluminium on the outside also covers the steel and protects it from rain.

Think of a rope with a strong nylon core and a soft cotton cover: the core takes the load, the cover does the work you touch.

### Why stranded, and the $3n^2 - 3n + 1$ rule

A solid rod 30 mm thick would be stiff, impossible to wind on a drum, and would crack where it bends in the wind. Many thin wires twisted together bend easily, just as a rope bends where a rod would not.

Now count the strands. Round wires of equal size pack around a centre wire like coins around a coin: exactly **6** fit in the first ring. Each new ring is one wire-width bigger in radius, so its circumference has room for 6 more wires than the ring inside it. So the layers hold

$$1,\ 6,\ 12,\ 18,\ \dots \qquad \text{layer } k \text{ (for } k \ge 2) \text{ holds } 6(k-1)$$

Add them up for $n$ layers:

$$N = 1 + 6(1 + 2 + \dots + (n-1)) = 1 + 6\cdot\frac{(n-1)n}{2} = 3n^2 - 3n + 1$$

```formula
Strands in a conductor of $n$ layers (centre wire = layer 1):
$$N = 3n^2 - 3n + 1 \qquad\Rightarrow\qquad 7,\ 19,\ 37,\ 61, \dots$$
Overall diameter $D = (2n - 1)\,d$, where $d$ is the diameter of one strand.
```

The diameter rule comes from the same picture: going straight across the centre you pass through the centre wire once and through each outer layer twice, so $1 + 2(n-1) = 2n - 1$ strand widths.

```example Strands and diameter of a 3-layer conductor
:::given
A stranded conductor has 3 layers (including the centre), each strand 3 mm in diameter.
:::find
Number of strands and overall diameter.
:::idea Each layer has six strands more than the one inside.
:::step Count: 1 + 6 + 12
$N = 3(3)^2 - 3(3) + 1 = 27 - 9 + 1 = 19$
:::step Diameter: (2n − 1) strand widths
$D = (2 \times 3 - 1) \times 3 = 15$ mm
:::answer
**19 strands**, overall diameter **15 mm**.
:::more **Coins on a table:** put one coin down: just six fit round it, then twelve round these. Try it once and you never forget the 6.

**Wrong turns**
- 1 + 6 + 6 = 13: the second ring has twice six.
- D = 3 × 3 = 9 mm: the centre counts one width, each further layer **two** (left and right).
- n counted without the centre: some books say "2 layers over the centre": then N = 3n(n + 1) + 1: n = 2: 19 ✓. Read which one is meant.

**Table**

| layers | strands | D |
|---|---|---|
| 2 | 7 | 3d |
| 3 | 19 | 5d |
| 4 | 37 | 7d |
| 5 | 61 | 9d |

**ACSR "30/7":** 30 aluminium + 7 steel = 37 ✓.

**Why strands at all?** A solid thick rod would break when the wind shakes it. The strands are twisted, each layer in the other direction, so they are 1 to 2% longer than the line: the resistance is that much higher.
:::remember **N = 3n² − 3n + 1: 1, 7, 19, 37. D = (2n − 1)d.**
```

```remember
- In **ACSR** the **inner (core) strands are steel** and the **outer strands are aluminium**. Current flows mostly in the aluminium, because of skin effect and because steel conducts poorly.
- For the same resistance, an aluminium conductor has a **larger diameter** than copper but about **half the weight**. The larger diameter lowers the surface voltage gradient, so there is **less corona**.
- Strands with $n$ layers: $3n^2 - 3n + 1$ (7, 19, 37, 61); diameter $(2n-1)d$.
- A **hollow conductor** has a larger radius for the same metal, so it has less corona, and the metal sits where the current is (less skin effect).
```

## Line supports

```formula
| Support | Used for |
|---|---|
| Wooden poles | low-voltage lines, short spans (40–50 m); cheap but rot |
| Steel tubular / rail poles | distribution lines in towns |
| RCC (reinforced concrete) poles | 11 kV and LT lines; long life, heavy |
| **Steel lattice towers** | all high-voltage transmission (66 kV and above), long spans (200–400 m) |
```

**Why lattice towers for high voltage?** High voltage needs the wire high above the ground and far from the tower body, so the support must be tall and wide. A solid steel column that tall would be very heavy. A lattice of angle-iron members gives the same stiffness with a fraction of the steel, the same reason a bridge truss is made of triangles. Fewer, taller towers also allow long spans (300 m or more), so fewer insulators and foundations per kilometre.

**Why not one huge span with no towers?** The sag (lesson 2) grows as the **square** of the span. Double the span and the wire droops four times as far, so the tower would need to be much taller. Somewhere there is a cheapest span; for most lines it lands at a few hundred metres.

```remember
- A support must be strong, light, cheap, long-lasting and easy to reach for line work.
- **Vibration dampers** (Stockbridge dampers) are fixed near the clamps. A steady light wind sheds little whirls off the wire that make it shake up and down many times a second ("aeolian" vibration). Each shake bends the strands at the clamp, and thousands of bends a day break them by fatigue, like bending a paper clip back and forth. The damper's swinging weights soak up that energy.
- **Spacing** between conductors must be enough to avoid flashover when conductors swing in the wind; it grows with voltage.
- Higher voltage needs taller towers (more ground clearance), more insulator discs and wider spacing.
```

```watchout
- In ACSR it is the **steel** that is in the **centre**, not the aluminium.
- Aluminium is not chosen for higher conductivity (copper is better); it is chosen because, for the same resistance, it is about half the weight and cheaper, and its larger diameter reduces corona.
- In $3n^2 - 3n + 1$, the centre wire counts as layer 1. A conductor described as "two layers around a centre wire" has $n = 3$.
```

## Summary of this topic

- Line = conductors + supports + insulators + cross-arms + earth wire. Bare wire, because air is the cheapest insulator.
- Same resistance: aluminium is 1.6 times the area but half the weight of copper.
- ACSR: steel core for strength, aluminium outside where the current flows.
- Strands $3n^2 - 3n + 1$, because each layer holds 6 more than the one inside.
- Steel lattice towers for transmission; wooden, steel or RCC poles for distribution.
- Larger diameter (aluminium, ACSR, hollow) means less corona.

## How the exam asks it

```remember
- ACSR: aluminium carries the current, the steel core gives strength. Most used for transmission.
- Supports: wooden and RCC poles for low voltage; steel towers for high voltage.
- Strand count: 7, 19, 37, 61 for 2, 3, 4, 5 layers.
```

**Typical GATE-style question:** *"In an ACSR conductor, the steel core is there to…"* **Give mechanical strength.**
