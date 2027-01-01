## Three phases, two ways to transform them

Power is generated, sent and used in **three phases**. A three-phase supply is simply three single-phase voltages of the same size, 120° apart: phase A, then B one-third of a cycle later, then C. To step all three up or down we have two choices:

1. a **bank of three single-phase transformers**, one per phase; or
2. one **three-phase transformer**: a single core with three limbs, one phase wound on each limb.

How can one core do the job of three? Follow the picture below from left to right.

![Three single-phase cores (a), their return limbs merged into one shared limb (b), and the three-limb core that is left when the shared limb is removed (c)](fig:em4-bank-vs-core)

- **(a)** Each single-phase core has a wound limb and a **return limb**. The flux of phase A ($\Phi_A$, in webers) goes up the wound limb and comes back down the return limb. The same for B and C.
- **(b)** Now push the three cores together so that their three return limbs become **one shared limb**. That shared limb would carry $\Phi_A + \Phi_B + \Phi_C$.
- But the three fluxes are made by three balanced voltages, so they are three equal sine waves 120° apart. Three such waves **add to zero at every instant** (when one is at its positive peak, the other two are each at minus half). So the shared limb carries **no flux at all**. It does nothing, so we throw it away.
- **(c)** What is left is three wound limbs joined by a top and a bottom yoke. Each limb's flux returns through the **other two** limbs. This is the three-limb, core-type, three-phase transformer.

It is like three friends who each walk to the shop and back. If at every moment one walks out exactly as the other two walk back, they never need a separate path home.

```remember
- A **three-phase unit** is cheaper, lighter and smaller (about 15 % less iron) and has a little less loss. But if one phase fails, the **whole unit** must be taken out.
- A **bank of three single-phase units** costs more, but one spare single-phase unit can replace any failed phase. It is used where transport is difficult or reliability matters most.
- In a three-limb core-type three-phase transformer, the three fluxes add to zero at every instant (like balanced currents), so **no return limb** is needed.
- The middle limb's flux path is a little shorter than the outer limbs' paths, so the middle phase draws slightly **less** magnetising current. This small unbalance at no load is normal.
```

## Star and delta: the two ways to join three windings

Each side (HV and LV) has three windings, and they can be joined in **star (Y)** or **delta (Δ)**.

![Star and delta connections](fig:em4-star-delta)

```definition
- **Phase voltage** $V_{ph}$ and **phase current** $I_{ph}$: the voltage across **one winding** and the current **in one winding**.
- **Line voltage** $V_L$ and **line current** $I_L$: the voltage **between two line wires** and the current **in one line wire**.
- **Star (Y):** one end of each winding is joined at the **neutral** point N; the other ends go to the lines.
- **Delta (Δ):** the windings are joined end to end in a closed triangle; the lines leave from the three corners.
```

Here is the key point for transformers: **each winding sees only its own phase values.** A winding does not know how its neighbours are connected. The turns ratio fixes the ratio of **phase** voltages; the line voltages follow from how the windings are joined. So we need the link between phase and line values, and we get it from phasors.

### Star: line voltage, derived

In a star, the line current flows straight into one winding, so $I_L = I_{ph}$ at once. The voltage takes a little more work.

The line voltage between lines A and B is the voltage from A to N plus the voltage from N to B:
$$V_{AB} = V_A - V_B = V_A + (-V_B)$$
where $V_A$, $V_B$, $V_C$ are the phase (line-to-neutral) voltages, each of size $V$ (volts).

![Phasor construction of a star line voltage (a) and of a delta line current (b)](fig:em4-star-delta-phasors)

Draw it, panel (a):
1. $V_A$ points up. $V_B$ is 120° behind it.
2. Turn $V_B$ round to get $-V_B$. Reversing a phasor turns it through 180°, so $-V_B$ is only **60°** away from $V_A$.
3. Add $V_A$ and $-V_B$ head to tail. Two equal phasors 60° apart make a sum that points exactly **between** them, 30° from each.
4. The length of the sum: each of the two equal sides contributes $V\cos 30°$ along the middle direction, so
$$|V_{AB}| = 2V\cos 30° = 2V \times \frac{\sqrt3}{2} = \sqrt3\,V$$

So in a star the line voltage is $\sqrt3$ times the phase voltage, and it is **30° ahead** of the phase voltage of the first line named ($V_{AB}$ leads $V_A$).

### Delta: line current, derived

In a delta each winding sits directly between two lines, so $V_L = V_{ph}$ at once. Now the current needs the work. At corner A, the current $I_{AB}$ of winding AB leaves and the current $I_{CA}$ of winding CA arrives. Kirchhoff's current law at that corner gives the line current
$$I_A = I_{AB} - I_{CA}$$
This is the same shape of sum as before (panel b): two equal phasors 60° apart, so $|I_A| = \sqrt3\,I_{ph}$, and $I_A$ is **30° behind** $I_{AB}$.

### Power is the same both ways

In either connection the total power is three times the power of one winding: $S = 3V_{ph}I_{ph}$.
- Star: $V_{ph} = V_L/\sqrt3$ and $I_{ph} = I_L$, so $S = 3 \times \dfrac{V_L}{\sqrt3} \times I_L = \sqrt3\,V_LI_L$.
- Delta: $V_{ph} = V_L$ and $I_{ph} = I_L/\sqrt3$, so $S = 3 \times V_L \times \dfrac{I_L}{\sqrt3} = \sqrt3\,V_LI_L$.

```formula
- **Star:** $V_L = \sqrt3\,V_{ph}$ (line voltage 30° ahead), $I_L = I_{ph}$
- **Delta:** $V_L = V_{ph}$, $I_L = \sqrt3\,I_{ph}$ (line current 30° behind)
- Both: $S = 3V_{ph}I_{ph} = \sqrt3\,V_LI_L$
- Turns ratio $a = N_1/N_2 = V_{ph1}/V_{ph2}$ (always **phase** voltages)
```

Why choose one or the other?

- **Star** puts only $V_L/\sqrt3$ across each winding, so fewer turns and **less insulation**. Good for **high voltage**. It also gives a **neutral** point, which can be earthed and can supply single-phase loads (four-wire supply).
- **Delta** carries only $I_L/\sqrt3$ in each winding, so **thinner** conductors. Good for **large currents** (low voltage). It also provides a closed loop in which **third-harmonic** currents can circulate (see below).

```example Worked example 1: what one winding sees
A 3-phase transformer has an $\given{11\ \text{kV}}$ star-connected HV side and a $\given{415\ \text{V}}$ delta-connected LV side. At full load the HV line current is $\given{26\ \text{A}}$ and the LV line current is $\given{690\ \text{A}}$. Find the voltage across, and the current in, one HV winding and one LV winding.
:::given HV: star, $V_L = 11$ kV, $I_L = 26$ A. LV: delta, $V_L = 415$ V, $I_L = 690$ A
:::find $V_{ph}$ and $I_{ph}$ on each side
:::idea Ask what a single winding feels. In star it stands between line and neutral, in delta between two lines.
:::step HV star: winding voltage. $\fx{V_{ph} = V_L/\sqrt3}$
$11000 \div 1.732 = 6351$ V
:::step HV star: winding current equals line current.
$I_{ph} = 26$ A
:::step LV delta: winding voltage equals line voltage.
$V_{ph} = 415$ V
:::step LV delta: winding current. $\fx{I_{ph} = I_L/\sqrt3}$
$690 \div 1.732 = 398$ A
:::step Check the power of one HV winding.
$6351 \times 26 = 165{,}100$ VA
:::step Check the power of one LV winding.
$415 \times 398 = 165{,}200$ VA
:::answer HV winding: $\ans{6.35\ \text{kV},\ 26\ \text{A}}$. LV winding: $\ans{415\ \text{V},\ 398\ \text{A}}$.
Sense check: both windings on a limb handle the same VA (about 165 kVA each, so about 495 kVA in all), as they must.
:::more **Look through the eyes of one winding:** it knows nothing of star or delta, only its own volts and amperes.

**Wrong turns**
- HV winding 11 kV.
- LV winding 690 A.
- √3 on both quantities of one side: star: only the voltage; delta: only the current.

**Rating:** 3 × 165 = 495 kVA ✓ = √3 × 11 × 26.

**Turns ratio:** 6351/415 = 15.3, while the line ratio is 26.5.

**Why star on the high side?** Only 58% of the voltage per winding: less insulation, fewer turns; and a neutral to earth. **Delta on the low side:** only 58% of the current per winding, and third harmonics can circle inside.

**If the LV were star:** 240 V, 690 A: thicker wire, fewer turns.

**In service** in India: 11 kV delta/433 V star (Dyn11): the LV **needs** the neutral for single-phase customers: so there the reverse is used.
:::remember **Star: V/√3, I full. Delta: V full, I/√3.**
```

## The four basic connections

Now combine the two sides. Let the per-phase turns ratio be $a = V_{ph1}/V_{ph2}$, where side 1 is HV and side 2 is LV. For each connection, write each line voltage in terms of its phase voltage and divide:

- **Y–Y:** $\dfrac{V_{L1}}{V_{L2}} = \dfrac{\sqrt3\,V_{ph1}}{\sqrt3\,V_{ph2}} = a$
- **Δ–Δ:** $\dfrac{V_{L1}}{V_{L2}} = \dfrac{V_{ph1}}{V_{ph2}} = a$
- **Y–Δ:** $\dfrac{V_{L1}}{V_{L2}} = \dfrac{\sqrt3\,V_{ph1}}{V_{ph2}} = \sqrt3\,a$
- **Δ–Y:** $\dfrac{V_{L1}}{V_{L2}} = \dfrac{V_{ph1}}{\sqrt3\,V_{ph2}} = \dfrac{a}{\sqrt3}$

```formula
| Connection (HV–LV) | Line voltage ratio $V_{L1}/V_{L2}$ | Phase shift | Typical use |
|---|---|---|---|
| Y–Y | $a$ | 0° | rare; trouble with 3rd harmonics and unbalance |
| Δ–Δ | $a$ | 0° | LV, high current; can run as **open delta** if one unit fails |
| Y–Δ | $\sqrt3\,a$ | 30° | **step-down** at the receiving end of a line |
| Δ–Y | $a/\sqrt3$ | 30° | **step-up** at power stations; **distribution** (gives a neutral for 4-wire supply) |
```

Why these uses?
- **Δ–Y step-up at a power station:** the HV side is star, so each winding has only $1/\sqrt3$ of the line voltage (less insulation where insulation is costly), and the star point can be earthed. The generator side is delta, which takes care of third harmonics.
- **Y–Δ step-down at the receiving end:** the same idea turned round; star on the HV line side, delta on the LV side.
- **Dyn11 distribution transformer:** delta on the 11 kV side, star with neutral on the 415 V side, so houses get 240 V between a line and neutral and factories get 415 V between lines.

```example Worked example 2: line voltage of a Δ–Y bank
Three single-phase transformers, each $\given{11\ \text{kV}/400\ \text{V}}$, are connected **Δ–Y**. The primary line voltage is $\given{11\ \text{kV}}$. Find the secondary line voltage.
:::given each unit 11 kV / 400 V; HV in delta, LV in star; $V_{L1} = 11$ kV
:::find $V_{L2}$
:::idea Delta gives each winding the full line voltage. On the star side two windings stand between two lines.
:::step HV side is delta, so each winding gets the full line voltage.
$V_{ph1} = 11$ kV
:::step Each unit steps 11 kV down to 400 V.
$V_{ph2} = 400$ V
:::step LV side is star. $\fx{V_L = \sqrt3\,V_{ph}}$
$1.732 \times 400 = 693$ V
:::answer $\ans{V_{L2} \approx 693\ \text{V}}$ line to line (400 V line to neutral)
:::more **From three single flats to a common house:** the outside sees other numbers than the rooms.

**Wrong turns**
- 400.
- 231: divided.
- 693 also line to neutral.

**The four connections with the same units** (11 kV line in):

| primary-secondary | LV line voltage |
|---|---|
| Δ-Δ | 400 |
| Δ-Y | 693 |
| Y-Y | 400 (if 19 kV in) |
| Y-Δ | 231 |

For Y-Δ at 11 kV each winding gets only 6.35 kV: 231 V.

**To get 415 V line** in Δ-Y one orders units of 11,000/240 V.

**Phase shift:** the 693 V line voltages stand 30° from the 11 kV ones.

**Currents:** load of 100 A on the LV line: LV winding 100, HV winding 3.64, HV line 6.3 A.

**Power check:** √3 × 693 × 100 = 120 kVA = √3 × 11,000 × 6.3 ✓: always do it: finds each wrong √3.
:::remember **Δ–Y: line ratio × √3.**
```

```example Worked example 3: the turns ratio of a Y–Δ transformer
A Y–Δ transformer steps $\given{33\ \text{kV}}$ (line) down to $\given{6.6\ \text{kV}}$ (line). Find the turns ratio of each phase.
:::given HV star, $V_{L1} = 33$ kV; LV delta, $V_{L2} = 6.6$ kV
:::find $a = N_1/N_2$
:::idea Turns belong to windings, so compare **winding** voltages, not line voltages.
:::step HV winding voltage (star). $\fx{V_{ph} = V_L/\sqrt3}$
$33000 \div 1.732 = 19{,}053$ V
:::step LV winding voltage (delta).
$V_{ph2} = 6600$ V
:::step Turns ratio = ratio of **winding** voltages.
$19053 \div 6600 = 2.887$
:::answer $\ans{a \approx 2.89}$, not $33/6.6 = 5$. Check: line ratio $= \sqrt3\,a = 1.732 \times 2.887 = 5$ ✓.
:::more **Compare rooms with rooms,** not the room with the house front.

**Wrong turns**
- 5.
- 8.66: multiplied.
- 5/3.

**In turns:** say LV 1000: HV 2887.

**The reverse Δ-Y of the same line voltages:** 33,000/3811 = 8.66 ✓ here the 8.66 is right: same line ratio, but three times more turns on the HV: reason to choose star for HV.

**Which √3?** Say aloud: "star winding: line ÷ √3": apply only to the star side.

**Referring impedances:** use line voltages squared (V_L ratio²) if you think per phase of an equivalent star: 25; with the winding ratio 8.33 you get the delta winding's value: 3 times: Z_Y = Z_Δ/3 ✓.

**In pu:** all these troubles disappear: neither √3 nor connection: only the 30° shift stays.
:::remember **Y–Δ: a = line ratio/√3.**
```

```example Worked example 4: ratio of winding currents in a Δ–Y transformer
A Δ–Y transformer is rated $\given{66\ \text{kV}/11\ \text{kV}}$ (line voltages). Find the ratio of the current in a delta winding to the current in a star winding.
:::given HV delta 66 kV; LV star 11 kV
:::find $I_{ph,\Delta} : I_{ph,Y}$
:::idea Again per winding: what voltage does each see? Current goes the other way.
:::step Delta winding voltage.
$66$ kV
:::step Star winding voltage.
$11 \div 1.732 = 6.351$ kV
:::step Per-phase turns ratio.
$66 \div 6.351 = 10.39$
:::step One unit: the high-voltage winding carries the low current, in the inverse ratio.
$I_{ph,\Delta} : I_{ph,Y} = 1 : 10.39$
:::answer $\ans{1 : 6\sqrt3 \approx 1 : 10.4}$. (The **line** currents are in the ratio $1 : 6$; the extra $\sqrt3$ comes from the delta.)
:::more **High voltage, thin wire; low voltage, thick wire:** per winding.

**Wrong turns**
- 1 : 6: lines.
- 1 : 6/√3 = 3.46: √3 at the wrong end.
- 10.4 : 1.

**With 10 MVA:** delta winding 3.33 MVA/66 = 50.5 A; star winding 525 A ✓ ratio 10.4. Lines: 87.5 and 525 ✓ 1 : 6.

**MCQ options** are 1 : 6, 1 : 6√3, 6√3 : 1, 1 : 2√3: draw the two windings and write volts at them: ten seconds.

**Differential protection** has to take care: CTs on a Δ-Y transformer were connected Y-Δ to repair both the √3 and the 30°: today done by software.

**Ampere-turns** of each limb balance: N_Δ·50.5 = N_Y·525 ✓.

**Unbalanced load** (one phase only): the delta winding of that phase alone carries it: lines A and B of the primary.
:::remember **66 against 11/√3.** Line currents are 1 : 6.
```

## Why some connections shift the phase by 30°

One fact does all the work here: **two windings on the same limb link the same flux, so their voltages are exactly in phase** (or exactly opposite, if one is wound or joined the other way round). Phase shifts can only come from how the windings are **joined**, never from inside one limb.

Now think of a Y–Δ transformer.

- On the **star** side, the line voltage is the difference of two phase voltages. We just proved it is **30°** away from a winding's voltage.
- On the **delta** side, the line voltage **is** a winding's voltage.
- The LV winding's voltage is in phase with the HV winding's voltage on the same limb.

So the HV line voltage is 30° away from the HV winding voltage, which is in phase with the LV winding voltage, which **is** the LV line voltage. The two **line** voltages end up **30° apart**. Panel (a) of the next figure shows the 30° gap in a star.

In Y–Y and Δ–Δ both sides are built the same way, so whatever happens on one side happens on the other: no shift (0°), or 180° if one side's connections are all reversed.

```remember
- **Y–Δ** and **Δ–Y** give a **30° shift** between HV and LV line voltages.
- **Y–Y** and **Δ–Δ** give **0°** (or **180°**).
- A 30° shift is impossible with Y–Y or Δ–Δ alone.
```

## Vector groups and the clock notation

![The 30° shift and the clock notation](fig:em4-clock)

The phase shift is written like the hands of a clock (panel b). The **HV voltage** is the minute hand, fixed at **12**. The **LV voltage** is the hour hand. A clock has 12 hours in 360°, so **each hour is 30°**.

Why does "clockwise" mean "lagging"? Phasors rotate **anticlockwise** as time goes on. A phasor that sits further **clockwise** reaches each position **later**, so it is **behind**. So:
- LV at **1 o'clock**: 30° clockwise of 12, so LV **lags** HV by 30°.
- LV at **11 o'clock**: 30° anticlockwise of 12, so LV **leads** HV by 30°.
- LV at **6 o'clock**: 180°.

The standard compares the HV and LV **line-to-neutral** voltages ($V_A$ with $V_a$; on a delta side, use the centre of the triangle as a virtual neutral). Comparing the line voltages $V_{AB}$ and $V_{ab}$ gives the same answer, because star-to-line conversion turns both sets by the same 30°.

```definition
**Vector group** (IS / IEC): a capital letter for the HV connection, a small letter for the LV connection, and the **clock number**. **n** or **N** means the neutral is brought out.
- **Group I (0°):** Yy0, Dd0, Dz0
- **Group II (180°):** Yy6, Dd6, Dz6
- **Group III (−30°, LV lags):** Yd1, Dy1, Yz1
- **Group IV (+30°, LV leads):** Yd11, Dy11, Yz11
```

(The letter **z** is a **zigzag** winding: each LV phase is split into two halves on two different limbs. It also gives 0° or ±30°, and its star point copes well with unbalanced load.)

Here are the six groups you meet most, each with the HV drawn at 12 and the LV drawn where its clock number puts it:

![The six common vector groups: Yy0, Dd0, Yd1, Yd11, Dy1 and Dy11, with the LV phasor diagram turned to its clock position](fig:em4-vector-groups)

```remember
- **Dyn11** is the standard **distribution transformer**: delta HV, star LV with neutral, LV leads HV by 30°.
- Only transformers of the **same vector group** can be paralleled (groups III and IV can be paralleled with each other only after relabelling the phases).
```

## Finding the clock number from a winding diagram

Exams draw the windings and their connections and ask for the vector group. You do not need to remember any diagram. Use the "same limb, same phase" fact and draw.

```formula
**Method: winding diagram → clock number**
1. Pair the windings: HV and LV windings on the **same limb** have voltages **in phase**, dotted (or same-numbered) end to dotted end.
2. Draw the HV side as a phasor diagram with terminal A at 12 o'clock (a star as three spokes, a delta as a triangle with its corners at A, B, C).
3. Draw each LV winding's voltage **parallel** to its partner HV winding's voltage.
4. Join the LV arrows **exactly as the LV windings are joined** (a star from one common point; a delta head to tail round the triangle).
5. Find where terminal a sits (from the real or virtual neutral) and read its clock position. Each 30° clockwise from 12 is one hour.
```

Let us do it for a delta–star transformer, one step per panel.

![Building the phasor diagram of a delta–star transformer from its windings, giving Dy11](fig:em4-dy11-build)

- **(a)** Limb 1 carries HV winding A1A2 and LV winding a1a2 (red). Limb 2 carries B1B2 and b1b2 (orange); limb 3, C1C2 and c1c2 (blue). Same colour, same limb, same phase.
- **(b)** The HV delta: winding A1A2 is joined between lines A and B, with A1 at A. So its voltage is $V_{AB}$. Likewise B1B2 gives $V_{BC}$ and C1C2 gives $V_{CA}$. Draw the triangle with A at the top.
- **(c)** The LV star: the ends a2, b2, c2 are joined to make the neutral, and a1, b1, c1 go out to the lines. Spoke "a" is the voltage of a1a2, so it is drawn **parallel to the red side**, $V_{AB}$. The red side points from B up to A: that is 30° anticlockwise of the 12 o'clock line. So "a" sits at **11 o'clock**.

The LV leads the HV by 30°: this is **Dy11**. If instead winding A1A2 had been joined between lines A and **C**, spoke "a" would come out parallel to $V_{AC}$, at **1 o'clock**, giving **Dy1**.

```example Worked example 5: reading a star–delta diagram
The HV windings $A_1A_2$, $B_1B_2$, $C_1C_2$ are in star (ends $A_2$, $B_2$, $C_2$ joined; lines from $A_1$, $B_1$, $C_1$). The LV windings $a_1a_2$, $b_1b_2$, $c_1c_2$ sit on the same limbs as $A$, $B$, $C$ (ends numbered 1 have the same polarity). They are in delta with **$a_1$ joined to $b_2$, $b_1$ to $c_2$, $c_1$ to $a_2$**, and the LV lines leave from $a_1$, $b_1$, $c_1$. Find the vector group.
:::given HV star; LV delta with $a_1$–$b_2$, $b_1$–$c_2$, $c_1$–$a_2$
:::find clock number
:::idea Windings on the same limb point the same way. Follow the wire: which winding, and which end up, lies between line a and b?
:::step Same limb, same phase: each LV winding voltage (from end 2 to end 1) is in phase with its HV phase voltage.
$V_{a_1a_2} \parallel V_A, \quad V_{b_1b_2} \parallel V_B, \quad V_{c_1c_2} \parallel V_C$
:::step Line a is terminal $a_1$, which is joined to $b_2$. Line b is terminal $b_1$. So between line a and line b lies winding $b_1b_2$, read from $b_2$ to $b_1$.
$V_{ab} = V_{b_2} - V_{b_1} = -V_{b_1b_2}$
:::step So the LV line voltage is along $-V_B$.
$-V_B$ is $V_B$ turned by 180°
:::step $V_B$ is 120° behind $V_A$, so $-V_B$ is 60° **ahead** of $V_A$.
$-120° + 180° = +60°$
:::step On the HV star, the line voltage $V_{AB}$ is 30° ahead of $V_A$.
$V_{AB}$ at $+30°$
:::step Compare $V_{ab}$ with $V_{AB}$.
$60° - 30° = 30°$ ahead
:::answer $\ans{\text{Yd11}}$: the LV leads the HV by 30°.
Sense check: join the delta the other way round ($a_1$ to $c_2$, $b_1$ to $a_2$, $c_1$ to $b_2$) and $V_{ab}$ becomes $V_{a_1a_2}$, along $V_A$, which is 30° behind $V_{AB}$: Yd1.
:::more **The hour hand tells how far the LV vector is behind the HV vector:** each hour 30°.

**Wrong turns**
- 11 instead of 1: decided by a₁-b₂ or a₁-c₂.
- Star of the LV neutral drawn into the delta at the wrong place.

**Way with numbers:** V_ab = −V_b(winding): direction of −V_B; V_AB = V_A − V_B at 30°; V_A = 0°, V_B = −120°: −V_B = 60°. HV line 30°, LV line 60°: LV **leads** by 30°: 11 o'clock: Yd11.

**Check with your example's answer** ✓ and with the other joining (a₁-c₂): V_ab = V_a(winding): 0° against 30°: lags: Yd1.

**Memory:** "a₁ to b₂" → 11; "a₁ to c₂" → 1.

**Shift by naming:** renaming the LV terminals cyclicly moves by 4 hours: 11 → 3 → 7; reversing all ends by 6.

**Groups with the same shift** or ±4 hours can be made parallel after re-labelling: 1 with 5 and 9; not with 11, except by exchanging two phases on both sides.
:::remember **30° ahead = 11 o'clock, 30° behind = 1 o'clock.**
```

### Negative sequence turns the other way

So far the phases came in the order A, B, C (**positive sequence**: $V_B$ lags $V_A$ by 120°). Faults and unbalanced loads also create a **negative-sequence** set, in the order A, C, B: now $V_B$ **leads** $V_A$ by 120°.

Repeat the star construction with $V_B$ 120° **ahead**. $-V_B$ is again 60° from $V_A$, but now on the **other** side, so $V_{AB} = V_A - V_B$ comes out 30° **behind** $V_A$. Everything else in the transformer (which windings share a limb) is unchanged. So:

```remember
A star–delta (or delta–star) transformer that shifts **positive-sequence** voltages by $+30°$ shifts **negative-sequence** voltages by $-30°$ (the same size, the other way). Zero-sequence (three in-step) currents cannot pass through it from the lines of one side to the lines of the other: on the delta side they can only circulate inside the delta (see the third-harmonic section). The shift is always 30°, never 60°.
```

## The third-harmonic problem in star–star

From "EMF equation of a transformer" (Chapter 1) and "Transformer on no load" (Chapter 3): to make a **sinusoidal** flux in a saturating iron core, the magnetising current must be **peaky**, and a peaky wave contains a strong **3rd harmonic** (a sine wave at 3 × 50 = 150 Hz).

Here is the twist for three phases. Write the third harmonic of each phase current:
- phase A: $\sin 3\omega t$
- phase B (120° later): $\sin 3(\omega t - 120°) = \sin(3\omega t - 360°) = \sin 3\omega t$
- phase C (240° later): $\sin 3(\omega t - 240°) = \sin(3\omega t - 720°) = \sin 3\omega t$

All three are the **same wave**. The third harmonics of the three phases are **in phase** with each other. They do not add to zero the way the fundamentals do; they behave like three identical currents pushed the same way at the same time (a **zero-sequence** current).

![Fundamentals 120° apart but third harmonics in step, and where in-step currents can flow in a star with isolated neutral, a delta, and a star with earthed neutral](fig:em4-third-harmonic)

Where can three in-step currents go?

- **Delta winding (ii):** they simply **circulate** round the closed delta, like water going round a ring main. The magnetising current gets its third harmonic, the flux stays sinusoidal, and all is well.
- **Star with earthed neutral (iii):** the three in-step currents return together through the neutral wire (three times the current of one phase).
- **Star with isolated neutral (i):** at every instant all three try to flow **into** the neutral point together, and there is no way out. Kirchhoff's current law at N forbids it. So **no third-harmonic current can flow**.

### What goes wrong in a Y–Y transformer with isolated neutral

Follow the chain of cause and effect:
1. The magnetising current cannot have its third harmonic, so it stays nearly sinusoidal.
2. A sinusoidal current in a saturating core gives a **flat-topped flux**, and a flat-topped flux contains a third harmonic of its own.
3. A third-harmonic flux induces a **third-harmonic voltage** (150 Hz) in every winding. The **phase** voltages become **peaky**, and their peaks rise, stressing the insulation.
4. The three third-harmonic phase voltages are in step, so they **cancel in the line voltages**: $V_{A3} - V_{B3} = 0$. The line voltages stay sinusoidal, but the neutral point swings up and down at 150 Hz against earth. This is the **oscillating neutral**.

How bad it is depends on where the third-harmonic flux can go. Its three parts are in step, so they cannot return through the other limbs (all limbs push the same way).
- In a **three-limb core-type** unit it must return through the **air, oil and tank**, a high-reluctance path. So the third-harmonic flux, and the voltage, stay small. (The stray flux does heat the tank a little.)
- In a **bank of single-phase units**, a **shell-type** or a **five-limb** core, each phase has its own iron return path, so the third-harmonic flux is large and so is the voltage distortion.

```remember
**Cures for the Y–Y problem:**
1. Earth the **primary neutral** (gives the third-harmonic current a path through the supply neutral). Drawback: these 150 Hz currents in the neutral and earth can **interfere with nearby telephone lines**.
2. Add a **tertiary (stabilising) winding** connected in **delta**: the third-harmonic current circulates in it.
Delta on either side solves the problem by itself. In a Y–Δ transformer the third-harmonic EMFs drive a current round the delta, and that current supplies the missing third-harmonic ampere-turns, so the flux stays nearly sinusoidal.
```

### Three-winding transformers and the tertiary

A transformer with a **third** winding (the **tertiary**) is a three-winding transformer. The tertiary, usually in **delta**, is used:

- to suppress third harmonics in a Y–Y transformer (**stabilising winding**);
- to reduce the zero-sequence impedance, so that earth faults and unbalanced loads are handled better (the in-step zero-sequence currents can circulate in the delta);
- to supply a local auxiliary load or connect a synchronous condenser / capacitor bank at a third voltage;
- to interconnect three systems at different voltages.

A tertiary used only for stabilising is usually rated at about **one-third** of the main winding's kVA: it must carry the circulating third-harmonic current and the current of an earth fault, but no main load.

**The equivalent circuit.** With three windings, each pair has its own leakage. The neat way to model it is a **star** of three impedances, $Z_1$, $Z_2$, $Z_3$ (all referred to one side, or all in per unit on one base), one leg per winding.

![A three-winding transformer and its star equivalent circuit](fig:em4-three-winding)

We cannot measure $Z_1$, $Z_2$, $Z_3$ one at a time, but we can do three short-circuit tests, each between **two** windings with the third left open. With winding 3 open, no current flows in leg 3, so the test between 1 and 2 sees $Z_1$ and $Z_2$ in series:

$$Z_{12} = Z_1 + Z_2,\qquad Z_{13} = Z_1 + Z_3,\qquad Z_{23} = Z_2 + Z_3$$

Add the first two and subtract the third: $Z_{12} + Z_{13} - Z_{23} = 2Z_1$. The others follow the same way.

```formula
$$Z_1 = \tfrac12(Z_{12} + Z_{13} - Z_{23}),\quad Z_2 = \tfrac12(Z_{12} + Z_{23} - Z_{13}),\quad Z_3 = \tfrac12(Z_{13} + Z_{23} - Z_{12})$$
All three test values must first be put on the **same base** (same side, or same kVA base in per unit).
```

```example Worked example 6: star impedances of a three-winding transformer
Short-circuit tests on a three-winding transformer give, all on the same base, $\given{Z_{12} = 0.08}$, $\given{Z_{13} = 0.10}$ and $\given{Z_{23} = 0.06}$ pu. Find $Z_1$, $Z_2$, $Z_3$.
:::given $Z_{12} = 0.08$, $Z_{13} = 0.10$, $Z_{23} = 0.06$ pu
:::find $Z_1$, $Z_2$, $Z_3$
:::idea Each test measures two arms in series. Add the two that hold the arm, take off the one that does not, halve.
:::step $\fx{Z_1 = \tfrac12(Z_{12} + Z_{13} - Z_{23})}$
$0.08 + 0.10 - 0.06 = 0.12$
$0.12 \div 2 = 0.06$ pu
:::step $\fx{Z_2 = \tfrac12(Z_{12} + Z_{23} - Z_{13})}$
$0.08 + 0.06 - 0.10 = 0.04$
$0.04 \div 2 = 0.02$ pu
:::step $\fx{Z_3 = \tfrac12(Z_{13} + Z_{23} - Z_{12})}$
$0.10 + 0.06 - 0.08 = 0.08$
$0.08 \div 2 = 0.04$ pu
:::answer $\ans{Z_1 = 0.06,\ Z_2 = 0.02,\ Z_3 = 0.04\ \text{pu}}$. Check: $Z_1 + Z_2 = 0.08 = Z_{12}$ ✓. (In a real transformer one of the three can even come out slightly negative; that is normal for this model, not a mistake.)
:::more **Three friends step on the scales in pairs:** from three sums you get each one's weight.

**Wrong turns**
- Z₁ = ½(sum of all): 0.12.
- Tests on different bases not converted first: the usual trap: ratings of windings differ (e.g. tertiary 10 MVA): × S_new/S_old.
- Arms joined in delta.

**Half the total:** (0.08 + 0.10 + 0.06)/2 = 0.12: then subtract the opposite pair: Z₁ = 0.12 − 0.06 = 0.06; Z₂ = 0.12 − 0.10; Z₃ = 0.12 − 0.08 ✓ quickest.

**What does it mean?** Load on 2 and 3 disturb each other only by the drop in Z₁.

**Fault at 3** with source at 1: 1/(0.06 + 0.04) = 10 pu ✓ = 1/Z₁₃.

**Why a third winding?** Delta tertiary for third harmonics and earth-fault currents in Y-Y; feeding a reactor.

**The star point** is no real place: one cannot measure there.
:::remember **Z₁ = ½(Z₁₂ + Z₁₃ − Z₂₃).**
```

## Open-delta (V–V) connection

![Delta–delta and open delta](fig:em4-open-delta)

If one unit of a Δ–Δ bank fails, take it out. The other two still supply a **balanced** three-phase voltage. Why? Go round the triangle A → B → C → A: Kirchhoff's voltage law says $V_{AB} + V_{BC} + V_{CA} = 0$, so
$$V_{CA} = -(V_{AB} + V_{BC})$$
The two remaining units fix $V_{AB}$ and $V_{BC}$, and the third line voltage is fixed by them automatically. Three balanced voltages come out, even though only two windings are left. This is the **open-delta** or **V–V** connection. But it cannot carry the full load.

**Why $1/\sqrt3$?** In a full delta, each winding carries only $I_L/\sqrt3$. In open delta, line A is connected **only** to unit AB, so all of line A's current must flow through unit AB: each remaining unit carries the full **line** current $I_L$. With each winding limited to its rated current $I_{ph}$ and rated voltage $V$:

- Δ–Δ: $I_L = \sqrt3\,I_{ph}$, so $S = \sqrt3\,V_LI_L = \sqrt3\,V(\sqrt3\,I_{ph}) = 3VI_{ph}$
- V–V: $I_L = I_{ph}$, so $S = \sqrt3\,V_LI_L = \sqrt3\,VI_{ph}$

```formula
$$\frac{\text{V–V capacity}}{\Delta\text{–}\Delta\ \text{capacity}} = \frac{\sqrt3}{3} = \frac{1}{\sqrt3} = 57.7\ \%$$
$$\text{Utilisation of the two units} = \frac{\sqrt3\,VI}{2VI} = \frac{\sqrt3}{2} = 86.6\ \%$$
Each unit of a V–V bank carries $\dfrac{S}{\sqrt3}$ of a total load $S$.
```

**Why only 86.6 % of two units, not 100 %?** Look at the phasors. Even with a unity-power-factor load, each unit's current is **30° away from its own voltage**.

![In open delta each unit's current is 30° from its voltage, so each unit works at a power factor of 0.866 even on a unity-pf load](fig:em4-vv-phasor)

At unity pf, $I_A$ is in phase with the phase voltage $V_{AN}$, while unit AB has $V_{AB}$ across it, which is 30° ahead of $V_{AN}$ (the star result). So unit AB works at power factor $\cos 30° = 0.866$. Unit BC carries $-I_C$, which is 30° on the **other** side of $V_{BC}$. Each unit carries its full kVA but delivers only 86.6 % of it as real power. For a load at a lagging angle $\phi$, the two units work at $\cos(30° + \phi)$ and $\cos(30° - \phi)$: one gets worse, one gets better.

```example Worked example 7: open-delta capacity
A Δ–Δ bank of three $\given{100\ \text{kVA}}$ transformers loses one unit. How much load can the remaining V–V bank supply?
:::given three units of 100 kVA; one removed
:::find V–V capacity
:::idea Two units remain, but each now carries the full line current, which is √3 times what it was meant for.
:::step Full bank capacity.
$3 \times 100 = 300$ kVA
:::step V–V is $1/\sqrt3$ of it. $\fx{S_{VV} = S_{\Delta\Delta}/\sqrt3}$
$300 \div 1.732 = 173.2$ kVA
:::answer $\ans{173.2\ \text{kVA}}$, not 200 kVA. (Equivalently $\sqrt3 \times 100 = 173.2$.)
:::more **Two horses instead of three:** the coach still runs, but not with two thirds of the load.

**Wrong turns**
- 200.
- 150.
- "Each at 86.6 kVA": each is full: 100 kVA; only its useful part is 86.6 kW.

**Why?** Winding current = line current now: 100 kVA unit allows I_n: line capacity √3·V·I_n = 173; before it was √3·V·(√3 I_n) = 300 ✓.

**Use:** emergency after one unit fails; growing village: two now, the third later; motor starters with open-delta autotransformers; voltage measuring with two PTs.

**Weak point:** voltages at the load get slightly unequal.

**Percentages:** 57.7% of the old bank; 86.6% of what the two could do as single units.

**With Y-Δ:** open Y-open Δ: the same 57.7%, needs neutral current through the ground.

**Overload if the old load of 300 stays:** 173%: must be shed in minutes.
:::remember **57.7 % of the bank, not 66.7 %.**
```

```example Worked example 8: load on each unit in open delta
Three $\given{25\ \text{kVA}}$ single-phase units in Δ–Δ supply a $\given{30\ \text{kVA}}$, unity-pf load. One unit is removed. Find the kVA carried by each remaining unit and the power factor at which each works.
:::given unit rating 25 kVA; load 30 kVA at unity pf; V–V
:::find kVA and pf of each unit
:::idea Each unit has the line voltage and the line current, 30° apart.
:::step Each unit carries the full line current at the line voltage. $\fx{S_{unit} = V_LI_L = S/\sqrt3}$
$30 \div 1.732 = 17.32$ kVA
:::step Is it within rating?
$17.32 < 25$ ✓
:::step Each unit's current is 30° from its voltage at unity-pf load.
$\cos 30° = 0.866$
:::step Real power of each unit.
$17.32 \times 0.866 = 15.0$ kW
:::answer $\ans{17.32\ \text{kVA each, at pf 0.866}}$. Check: $15 + 15 = 30$ kW = the load ✓. The tempting answer $30/2 = 15$ kVA is wrong: the units also pass reactive kVA between them.
:::more **Two carriers, one leaning forward, one backward:** together straight.

**Wrong turns**
- 15 kVA each.
- pf 1.
- One leading and one lagging not mentioned: units at 0.866 **lagging** and 0.866 **leading** ✓.

**Before the fault:** each 10 kVA; now 17.32: +73%: asked: "increase in load of each unit": 73.2%.

**With a load of 0.866 lagging:** angles 30 ± 30: one at pf 1, the other at 0.5: 17.32 × 1 and 17.32 × 0.5 (kW): same as the two wattmeters! ✓ W = V_LI_L cos(30 ∓ φ): the picture is identical.

**Load limit:** 43.3 kVA (√3 × 25).

**Extra copper:** losses for the same load: before 3·(10)² = 300; now 2·(17.32)² = 600: double.

**Reactive exchange:** 8.66 kVAr go round between the two ✓: 17.32² = 15² + 8.66².
:::remember **Each unit S/√3, used at 86.6 %.**
```

```remember
An induction motor fed through an open-delta bank still gets **balanced** voltages, so it runs normally; it is not single-phased. But the bank can supply only 57.7 % of the old load (not 66.7 %, which would be "two out of three units").
```

## Scott (T) connection: three phases to two
<!-- gate: skip -->

Some loads want **two-phase** power: two voltages of equal size, 90° apart (old two-phase motors, some electric **furnaces** and **traction** supplies). Two single-phase loads fed from just two of the three lines would load the three-phase system unevenly. The **Scott connection** turns three phases into two with only **two** transformers and loads all three lines evenly.

![Scott connection: the main and teaser transformers joined in a T, and why their outputs are 90° apart](fig:em4-scott)

- The **main** transformer's primary ($N$ turns) is connected across lines B and C, and has a **centre tap** M.
- The **teaser** transformer's primary runs from line A to M.

Look at the phasor triangle (b). The three line voltages make an equilateral triangle of side $V_L$. M is the midpoint of BC, and the line from M to A is the **height** of the triangle, which is **at right angles** to BC. Its length is
$$V_{MA} = \sqrt{V_L^2 - \left(\tfrac{V_L}{2}\right)^2} = \sqrt{\tfrac34}\,V_L = \frac{\sqrt3}{2}\,V_L = 0.866\,V_L$$

So the teaser primary gets 0.866 of the voltage, at 90° to the main primary's voltage. To give it the **same volts per turn** as the main (so that equal secondaries give equal outputs), its primary needs $0.866\,N$ turns. The two secondaries, with equal turns, then give **two equal voltages 90° apart**.

```remember
**Scott connection:** 3-phase to 2-phase with two transformers. Main primary across two lines, centre-tapped; teaser primary from the third line to the centre tap with $\frac{\sqrt3}{2}$ = **86.6 %** of the main's turns. Used for electric furnaces and traction.
```

## Two more cases the exam likes

**One supply line fails on a Δ–Y transformer at no load.** Say line C is lost. Winding AB is still directly across the two healthy lines, so it gets its full voltage. Windings BC and CA are now **in series** with each other across the same two lines (through the dead terminal C). With magnetic symmetry they share that voltage **equally**, half each. So if the LV phases were 240 V each, they become **240 V, 120 V and 120 V**.

**A three-limb core-type transformer used on a single-phase supply.** With a single-phase supply the fluxes of all limbs are in phase (or opposite), and at the yokes they must still add to zero. The best you can do is drive flux **up one limb and down another**, with the third limb carrying nothing useful. So only **two** of the three phase windings (in series, adding) can be used, each at its rated voltage and current. The new rating is two-thirds of the three-phase rating, at twice the phase voltage.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Turns ratio = ratio of **phase** (winding) voltages. Star: $V_L = \sqrt3\,V_{ph}$; delta: $I_L = \sqrt3\,I_{ph}$.
- Line voltage ratios: Y–Y and Δ–Δ: $a$; Y–Δ: $\sqrt3\,a$; Δ–Y: $a/\sqrt3$.
- Y–Δ and Δ–Y give a **30° shift**; Y–Y and Δ–Δ give 0° or 180°.
- **Δ–Y**: step-up at generating stations; **Dyn11** for distribution (neutral for 4-wire supply).
- **Y–Δ**: step-down at the receiving end.
- Clock notation: HV at 12; each hour = 30°; **Dy11** → LV leads by 30°; **Dy1** → LV lags by 30°.
- Winding diagram: same limb = same phase; draw, then read the clock.
- Negative sequence is shifted the **opposite** way to positive sequence.
- Third harmonics of the three phases are **in phase** (zero sequence).
- Y–Y with isolated neutral → **third-harmonic** phase voltages, oscillating neutral; cure with a **delta tertiary** or an earthed neutral.
- Three-winding star impedances: $Z_1 = \frac12(Z_{12} + Z_{13} - Z_{23})$.
- Open delta: **57.7 %** of Δ–Δ capacity; **86.6 %** utilisation; each unit carries $S/\sqrt3$.
- **Scott connection**: 3-phase to 2-phase; teaser has **86.6 %** of the main's turns.
```

```watchout
- The turns ratio fixes **phase** voltages. Convert to line voltage only at the end.
- Open-delta capacity is $1/\sqrt3$ of the full bank, **not** two-thirds.
- Clockwise on the clock means **lagging**: Dy1 lags, Dy11 leads.
- The third harmonics do **not** show up in the line voltages of a Y–Y transformer; they show up in the **phase** voltages.
```

**Typical GATE-style question:** *"A Δ–Δ bank of three 50 kVA single-phase transformers loses one unit. The largest balanced load the remaining open-delta bank can carry is…"* Each unit now carries a full line current, so the bank gives $\sqrt3 \times 50 = 86.6$ kVA (57.7 % of 150 kVA), **not** 100 kVA.
