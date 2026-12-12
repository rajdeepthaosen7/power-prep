## Three phases, two ways to transform them

Power is generated, sent and used in **three phases**. To step it up or down we have two choices:

1. a **bank of three single-phase transformers**, one per phase; or
2. one **three-phase transformer**: a single core with three limbs, one phase wound on each limb.

```remember
- A **three-phase unit** is cheaper, lighter and smaller (about 15 % less iron) and has a little less loss. But if one phase fails, the **whole unit** must be taken out.
- A **bank of three single-phase units** costs more, but one spare single-phase unit can replace any failed phase. It is used where transport is difficult or reliability matters most.
- In a three-limb core-type three-phase transformer, the three fluxes add to zero at every instant (like balanced currents), so **no return limb** is needed.
```

## Star and delta: the two ways to join three windings

Each side (HV and LV) can be connected in **star (Y)** or **delta (Δ)**. You met these in Circuits ("Three-phase circuits"). Here is the key point for transformers: **each winding sees only its phase values**. The turns ratio relates **phase** voltages; the line voltages then follow from how the windings are joined.

![Star and delta connections](fig:em4-star-delta)

```formula
- **Star:** $V_L = \sqrt3\,V_{ph}$, $I_L = I_{ph}$
- **Delta:** $V_L = V_{ph}$, $I_L = \sqrt3\,I_{ph}$
- Turns ratio $a = N_1/N_2 = V_{ph1}/V_{ph2}$
```

Why choose one or the other?

- **Star** puts only $V_L/\sqrt3$ across each winding, so fewer turns and **less insulation**. Good for **high voltage**. It also gives a **neutral** point, which can be earthed and can supply single-phase loads (four-wire supply).
- **Delta** carries only $I_L/\sqrt3$ in each winding, so **thinner** conductors. Good for **large currents** (low voltage). It also provides a closed loop in which **third-harmonic** currents can circulate (see below).

## The four basic connections

```formula
| Connection (HV–LV) | Line voltage ratio $V_{L1}/V_{L2}$ | Phase shift | Typical use |
|---|---|---|---|
| Y–Y | $a$ | 0° | rare; trouble with 3rd harmonics and unbalance |
| Δ–Δ | $a$ | 0° | LV, high current; can run as **open delta** if one unit fails |
| Y–Δ | $\sqrt3\,a$ | 30° | **step-down** at the receiving end of a line |
| Δ–Y | $a/\sqrt3$ | 30° | **step-up** at power stations; **distribution** (gives a neutral for 4-wire supply) |
```

```example Worked example 1: line voltage of a Δ–Y bank
Three single-phase transformers, each $\given{11\ \text{kV}/400\ \text{V}}$, are connected **Δ–Y**. The primary line voltage is $\given{11\ \text{kV}}$. Find the secondary line voltage.
:::given each unit 11 kV / 400 V; HV in delta, LV in star; $V_{L1} = 11$ kV
:::find $V_{L2}$
:::step HV side is delta, so each winding gets the full line voltage.
$V_{ph1} = 11$ kV
:::step Each unit steps 11 kV down to 400 V.
$V_{ph2} = 400$ V
:::step LV side is star. $\fx{V_L = \sqrt3\,V_{ph}}$
$1.732 \times 400 = 693$ V
:::answer $\ans{V_{L2} \approx 693\ \text{V}}$ line to line (400 V line to neutral)
```

## Why some connections shift the phase by 30°

Look at panel (a) of the next figure. In a star, the **line** voltage $V_{AB} = V_A - V_B$ is **30° away** from the **phase** voltage $V_A$.

![The 30° shift and the clock notation](fig:em4-clock)

Now think of a Y–Δ transformer.

- On the **star** side, the line voltage is the difference of two phase voltages, so it is 30° away from a winding's voltage.
- On the **delta** side, the line voltage **is** a winding's (phase) voltage.
- The voltages of two windings on the same limb are in phase (or opposite).

So the two **line** voltages end up **30° apart**. In Y–Y and Δ–Δ both sides are built the same way, so there is no shift (0°, or 180° if one side's connections are reversed).

```remember
- **Y–Δ** and **Δ–Y** give a **30° shift** between HV and LV line voltages.
- **Y–Y** and **Δ–Δ** give **0°** (or **180°**).
- A 30° shift is impossible with Y–Y or Δ–Δ alone.
```

## Vector groups and the clock notation

The phase shift is written like the hands of a clock (panel b). The **HV line voltage** is the minute hand, fixed at **12**. The **LV line voltage** is the hour hand. Each hour is **30°**. Clockwise means **lagging** (phasors rotate anticlockwise, so a phasor further clockwise is behind).

```definition
**Vector group** (IS / IEC): a capital letter for the HV connection, a small letter for the LV connection, and the **clock number**. **n** or **N** means the neutral is brought out.
- **Group I (0°):** Yy0, Dd0, Dz0
- **Group II (180°):** Yy6, Dd6, Dz6
- **Group III (−30°, LV lags):** Yd1, Dy1, Yz1
- **Group IV (+30°, LV leads):** Yd11, Dy11, Yz11
```

```remember
- **Dyn11** is the standard **distribution transformer**: delta HV, star LV with neutral, LV leads HV by 30°.
- Only transformers of the **same vector group** can be paralleled (groups III and IV can be paralleled with each other only after relabelling the phases).
```

## The third-harmonic problem in star–star

Topic "Transformer on no load" (Chapter 3) showed that the magnetising current is rich in the **3rd harmonic**. Here is the twist for three phases: the third harmonics of the three phases are **in phase** with each other. (Each phase is shifted by 120°; the third harmonic is shifted by $3 \times 120° = 360°$, i.e. not at all.) So they behave like a **zero-sequence** current.

- In a **delta** winding, these in-phase currents simply **circulate** round the closed delta. The magnetising current gets its third harmonic, the flux stays sinusoidal, and all is well.
- In a **Y–Y** transformer with an **isolated neutral**, they have **no path** (they would all have to flow into the neutral point at once). So the magnetising current cannot be peaky, and instead the **flux** becomes flat-topped, carrying a third harmonic. This induces a **third-harmonic voltage** in each phase: the phase voltages become **peaky** and the neutral point **oscillates**. It is worst in a **bank of single-phase units** and **shell-type** cores, where the third-harmonic flux has an easy iron path.

```remember
**Cures for the Y–Y problem:**
1. Earth the **primary neutral** (gives the third-harmonic current a path through the supply neutral).
2. Add a **tertiary (stabilising) winding** connected in **delta**: the third-harmonic current circulates in it.
Delta on either side solves the problem by itself.
```

### Three-winding transformers and the tertiary

A transformer with a **third** winding (the **tertiary**) is a three-winding transformer. The tertiary, usually in **delta**, is used:

- to suppress third harmonics in a Y–Y transformer (**stabilising winding**);
- to reduce the zero-sequence impedance, so that earth faults and unbalanced loads are handled better;
- to supply a local auxiliary load or connect a synchronous condenser / capacitor bank at a third voltage;
- to interconnect three systems at different voltages.

## Open-delta (V–V) connection

![Delta–delta and open delta](fig:em4-open-delta)

If one unit of a Δ–Δ bank fails, take it out. The other two still form a closed path for the **line voltages** and can go on supplying a balanced three-phase load. This is the **open-delta** or **V–V** connection. But it cannot carry the full load.

Why $1/\sqrt3$? In a full delta, each winding carries $I_L/\sqrt3$. In open delta, each of the two remaining windings carries the full **line** current $I_L$. With each winding limited to its rated current $I_{ph}$:

- Δ–Δ: $S = \sqrt3\,V_LI_L = \sqrt3\,V(\sqrt3\,I_{ph}) = 3VI_{ph}$
- V–V: $S = \sqrt3\,V_LI_L = \sqrt3\,VI_{ph}$

```formula
$$\frac{\text{V–V capacity}}{\Delta\text{–}\Delta\ \text{capacity}} = \frac{\sqrt3}{3} = \frac{1}{\sqrt3} = 57.7\ \%$$
$$\text{Utilisation of the two units} = \frac{\sqrt3\,VI}{2VI} = \frac{\sqrt3}{2} = 86.6\ \%$$
```

```example Worked example 2: open-delta capacity
A Δ–Δ bank of three $\given{100\ \text{kVA}}$ transformers loses one unit. How much load can the remaining V–V bank supply?
:::given three units of 100 kVA; one removed
:::find V–V capacity
:::step Full bank capacity.
$3 \times 100 = 300$ kVA
:::step V–V is $1/\sqrt3$ of it. $\fx{S_{VV} = S_{\Delta\Delta}/\sqrt3}$
$300 \div 1.732 = 173.2$ kVA
:::answer $\ans{173.2\ \text{kVA}}$, not 200 kVA. (Equivalently $\sqrt3 \times 100 = 173.2$.)
```

## Scott (T) connection: three phases to two

Two single-phase transformers: a **main** transformer, centre-tapped on its primary, and a **teaser** transformer whose primary has $\frac{\sqrt3}{2}$ (86.6 %) of the main's turns, connected from the centre tap to the third line. Their secondaries give **two voltages 90° apart**: a **two-phase** supply. Used for electric **furnaces** and **traction** (to load all three phases evenly from two single-phase loads).

## How the exam asks it

```remember
**One-liners that keep coming:**
- Y–Δ and Δ–Y give a **30° shift**; Y–Y and Δ–Δ give 0° or 180°.
- **Δ–Y**: step-up at generating stations; **Dyn11** for distribution (neutral for 4-wire supply).
- **Y–Δ**: step-down at the receiving end.
- Clock notation: HV at 12; each hour = 30°; **Dy11** → LV leads by 30°; **Dy1** → LV lags by 30°.
- Y–Y with isolated neutral → **third-harmonic** voltages; cure with a **delta tertiary** or an earthed neutral.
- Open delta: **57.7 %** of Δ–Δ capacity; **86.6 %** utilisation.
- **Scott connection**: 3-phase to 2-phase; teaser has **86.6 %** of the main's turns.
```

```watchout
- The turns ratio fixes **phase** voltages. Convert to line voltage only at the end.
- Open-delta capacity is $1/\sqrt3$ of the full bank, **not** two-thirds.
```
