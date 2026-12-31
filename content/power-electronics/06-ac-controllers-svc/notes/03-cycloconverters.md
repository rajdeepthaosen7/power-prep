An ac voltage controller changes the voltage but keeps the frequency. Sometimes we need a **different frequency**: a huge cement-mill motor must turn very slowly, so it needs ac at only a few hertz. One way is to rectify the 50 Hz supply to dc and then invert the dc to the new frequency (two converters with a dc link, Chapters 3 and 5). A **cycloconverter** does it in **one stage**: it builds the new, lower-frequency wave directly out of pieces of the supply wave. This note shows how, starting from the simplest single-phase circuit.

## What a cycloconverter does
<!-- exam: apsc -->

```definition
A **cycloconverter** (also called a **frequency changer**) converts ac at one frequency **directly** into ac at another (usually **lower**) frequency, with **no dc link** in between.
- Its thyristors are turned off by the supply itself (line commutation), like those of a controlled rectifier.
- Uses: very large, slow ac motor drives (cement and ball mills, rolling mills, mine winders, ship propulsion), and constant-frequency supplies fed from a variable-speed generator.
```

| Converter | Input | Output | Changes |
|---|---|---|---|
| Rectifier | ac | dc | ac to dc |
| Inverter | dc | ac | dc to ac (any frequency) |
| Chopper | dc | dc | the dc level |
| Ac voltage controller | ac | ac | the rms voltage only (same frequency) |
| **Cycloconverter** | ac | ac | the **frequency** (and the voltage), in one stage |

```example Worked example 1: naming the direct frequency changer
:::given
Thyristor circuits that directly convert polyphase ac voltage from one frequency to another frequency.
:::find
Their name.
:::idea From AC straight to AC of a lower frequency, with no DC between.
:::step Direct means
ac in, ac out, no dc link in between
:::step Which converter changes the frequency in one stage?
not an ac voltage controller (same frequency), not a rectifier or inverter (each has dc on one side)
:::answer
**Cycloconverters.**
:::more **A direct flight without a stop at the DC airport.**

**Wrong turns**
- "Inverter": needs DC.
- "Dual converter": AC to DC of both signs: it is its building block ✓.
- "Matrix converter": also direct, but with transistors: read "thyristor".

**Limits:** output up to about one third of the input frequency: 16 Hz from 50 ✓: above it the wave is too coarse. Step-up only with forced commutation.

**Input pf:** always lagging and poor ✓: since α swings around 90°.

**Where?** Ball mills in cement works, ship drives, railway 16⅔ Hz ✓.

**Compared with rectifier + inverter:** one stage, natural commutation, but many thyristors and low frequency.

**Power flow:** both ways ✓: four quadrants.

**Name in old books:** "frequency changer", "direct AC-AC".
:::remember **Cycloconverter.**
```

## The single-phase midpoint cycloconverter

**How it is connected.** A transformer has a **centre-tapped** secondary: two equal halves, with the load connected between the centre tap and the thyristors. There are two groups of thyristors:
- the **positive group (P)**: T1 from the top end and T2 from the bottom end, both pointing **towards** the load. This group is a full-wave midpoint rectifier: it can only push current **out** into the load, so it makes the output **positive**.
- the **negative group (N)**: T3 and T4, the same two ends but pointing **away from** the load. This group can only pull current back, so it makes the output **negative**.

![Single-phase midpoint cycloconverter: a centre-tapped transformer; the positive group T1, T2 points towards the load and the negative group T3, T4 points away from it; the load sits between the thyristors and the centre tap](fig:pe6-cyclo-ckt)

**How it works, for one-third of the supply frequency** (take a resistive load and fire at $\alpha = 0$ to keep it simple):
- **Half cycles 1, 2, 3 of the supply:** only the P group gets gate pulses. In half cycle 1 the top end is positive, so T1 conducts; in half cycle 2 the bottom end is positive, so T2 conducts; in half cycle 3, T1 again. Each time the load gets a **positive** half sine (like a full-wave rectifier).
- **Half cycles 4, 5, 6:** now only the N group gets pulses. T3 and T4 conduct in turn and the load gets three **negative** half sines.
- Then it repeats.

![Input (dashed) and output (blue): three positive humps from the P group, then three negative humps from the N group; the output completes one cycle in three input cycles, so it is a 50/3 = 16.7 Hz wave](fig:pe6-cyclo)

So the output goes positive for three supply half cycles and negative for the next three: **one output cycle takes three input cycles**. With 50 Hz in, the output is $50/3 = 16.7$ Hz. Choose a different number of humps per output half cycle and you get a different frequency.

```formula
Step-down cycloconverter: if each output half cycle is made of $n$ supply half cycles, then
output period $= n \times$ (supply period), so $f_o = \dfrac{f_s}{n}$.
```

**Why the thyristors turn off by themselves.** In each hump the thyristor's current falls to zero at the end of the supply half cycle (with a resistive load), and the next thyristor takes over from the other half of the winding. The supply does the switching off, exactly as in a rectifier. That is why the common cycloconverter is a **step-down** one ($f_o < f_s$). A step-up cycloconverter ($f_o > f_s$) would need to switch thyristors off in the middle of a supply half cycle, so it needs forced commutation; it is rarely used.

```example Worked example 2: output frequency from the number of humps
:::given
A single-phase midpoint cycloconverter on a 50 Hz supply passes 4 positive half cycles, then 4 negative half cycles, again and again.
:::find
The output frequency.
:::idea Count the supply humps in one output wave.
:::step One output cycle
$4 + 4 = 8$ supply half cycles $= 4$ supply cycles
:::step Time
$4 \times 20$ ms $= 80$ ms
:::answer
$f_o = 1/0.08 = $ **12.5 Hz** ($= 50/4$).
:::more **Four steps to the right, four to the left:** the dance takes eight beats.

**Wrong turns**
- 50/8 = 6.25: 8 half cycles are 4 whole ✓.
- 200 Hz.
- 100/4 = 25.

**General:** n humps per half: f/n ✓ (humps come 100 times a second in a full-wave circuit: 100/(2n)).

**Fine:** 3: 16.7 Hz: old railway frequency ✓; 2: 25; 5: 10.

**With equal firing angles** the output is a rough block; with changing angles nearly a sine ✓: next example.

**Three-phase input:** more humps: finer: up to f/3 with good shape.

**V/f:** at 12.5 Hz a motor wants a quarter of the voltage: α larger ✓.

**Dead time** between P and N group: else a short through both.

**Midpoint type:** 4 thyristors; bridge type: 8.
:::remember **f_o = f/(humps per output half).**
```

## Making a smooth output: varying the firing angle

The square-humped output above is a poor sine. Real cycloconverters do better by **phase control**: each group is a controlled rectifier (Chapter 3), and its average output is
$$V_{avg} = V_{d0}\cos\alpha$$
where $V_{d0}$ is the group's average output at $\alpha = 0$.

So if the firing angle is changed **during** the output cycle, the average output can be made to follow a sine:
- near the zero of the wanted output, fire at $\alpha$ close to $90°$ (average close to 0);
- near its positive peak, fire the P group early (small $\alpha$, large average);
- for the negative half, the N group does the same with the opposite sign.

To make the output $v_o = rV_{d0}\sin\omega_ot$ (where $r \le 1$ sets the output voltage), choose $\alpha$ at each moment so that
$$\cos\alpha = r\sin\omega_ot$$
This is called **cosine-wave crossing** control.

Two more facts follow from this picture:
- **The output frequency must stay well below the input frequency.** The output is built from pieces of the supply wave; if the output cycle contains only a few pieces, it cannot look like a sine. A 6-pulse (three-phase bridge) cycloconverter is normally used up to about **one third to one half** of the supply frequency (about 16 to 25 Hz from 50 Hz).
- **The input power factor is poor and always lagging.** Every thyristor is phase controlled, and a firing delay $\alpha$ always makes the supply current lag (as in a controlled rectifier). At low output voltage $\alpha$ stays near $90°$ most of the time, so the power factor is very low.

**Changing from the P group to the N group.** If both groups conducted at once, they would short the transformer. Either the control waits until the load current is zero and only then fires the other group (a short dead time, the **non-circulating-current** mode), or a reactor is placed between the two groups so that a small current may circulate between them (the **circulating-current** mode). This is the same idea as the dual converter of Chapter 3.

```example Worked example 3: the firing angle at the output peak
:::given
Each group of a cycloconverter gives $V_{d0} = 300$ V average at $\alpha = 0$. The wanted output has a peak of 150 V.
:::find
The firing angle at the output peak, and at the output's zero crossing.
:::idea The firing angle moves so that the average follows a sine.
:::step Ratio
$r = 150/300 = 0.5$
:::step At the peak
$\cos\alpha = 0.5 \times 1 = 0.5$, so $\alpha = 60°$
:::step At the zero crossing
$\cos\alpha = 0$, so $\alpha = 90°$
:::answer
**60° at the peak, 90° at the zero.** Between them $\alpha$ moves smoothly, following $\cos\alpha = 0.5\sin\omega_ot$.
:::more **A lift driver who follows a drawn curve:** at each moment he picks the angle that gives the wanted height.

**Wrong turns**
- 30°: sine taken.
- 0° at the peak: only for r = 1.
- 180° at zero.

**At 30° of the output (half height):** cos α = 0.25: 75.5° ✓.
**Negative half:** α from 90 to 120° for the P group; N group: 180° − α ✓: sum 180: as in the dual converter.

**Why is α = 90° zero?** Average V_d0 cos α ✓.

**Input side pays:** at zero output full reactive current: pf about r · 0.84: here 0.42 ✓: low output voltage, low pf.

**rms fundamental:** 150/√2 = 106 V.

**Formula with m pulses:** V_o,rms = V_ph (m/π) sin(π/m) · r ✓: peak = V_d0 r.

**Cosine wave crossing** method: the classical way to make these angles.
:::remember **cos α = r sin ω_ot. Zero output: 90°.**
```

### Three-phase cycloconverters
<!-- exam: gate -->

A three-phase motor needs three output phases. Each output phase needs its own **pair** of groups (P and N), that is its own dual converter.
- With three-pulse (half-wave) groups: each group has 3 thyristors, so one output phase needs $3 + 3 = 6$, and three phases need $3 \times 6 = 18$ thyristors.
- With six-pulse (bridge) groups: each group has 6 thyristors, one output phase needs 12, and three phases need **36** thyristors.

That large number of thyristors, plus the poor input power factor, is why cycloconverters are used only where nothing else does the job: very large, very slow drives.

```example Worked example 4: counting thyristors
:::given
A three-phase to three-phase cycloconverter made of six-pulse bridge groups.
:::find
The number of thyristors.
:::idea Each output phase needs a plus group and a minus group.
:::step One group
a three-phase bridge: 6 thyristors
:::step One output phase
P group + N group: $6 + 6 = 12$
:::step Three output phases
$3 \times 12 = 36$
:::answer
**36 thyristors** (18 with three-pulse groups).
:::more **Six in a team, two teams per street, three streets.**

**Wrong turns**
- 18: only one group each.
- 12.
- 6 · 3 · 3.

**List to know**

| circuit | thyristors |
|---|---|
| 1-phase to 1-phase, bridge | 8 |
| 1-phase to 1-phase, midpoint | 4 |
| 3-phase to 1-phase, 3-pulse | 6 |
| 3-phase to 3-phase, 3-pulse | 18 |
| 3-phase to 3-phase, 6-pulse | 36 |

✓.

**Why the 36-type?** Smoother; output frequency higher; but needs insulated load phases or separate transformer windings ✓ (six-wire motor).

**How many conduct at once?** 2 per phase: 6.

**Circulating current type:** both groups always on, with a reactor between: smoother zero crossing; blocking type: only one group at a time ✓.

**Matrix converter:** 9 two-way switches.
:::remember **6 × 2 × 3 = 36; three-pulse: 18.**
```

## Where cycloconverters are used

A cycloconverter is the natural choice when the motor is **very large** and turns **very slowly**:
- It needs no dc link (no big capacitor or inductor), and no forced commutation: the thyristors are turned off by the supply, so they can be big, cheap, rugged thyristors.
- It can pass power in **both directions**, so the motor can brake and reverse (the P and N groups act like a dual converter).
- Its weakness, the low output frequency limit, does not matter for a mill that needs only a few hertz.

So cement and ball mills, rolling mills, mine winders and ship propellers (gearless, low-speed, several megawatts) use cycloconverter-fed ac motors.

```example Worked example 5: the drive for a low-speed, high-power, reversible load
:::given
The choices: voltage source inverter-fed ac drives, current source inverter-fed ac drives, dual converter-fed dc drives, cycloconverter-fed ac drives.
:::find
The most suitable for low-speed, high-power, reversible operation.
:::idea It is good just where others are weak: slow, strong, both directions.
:::step Low speed
needs a low output frequency: a cycloconverter's natural range
:::step High power
thyristors with natural commutation are the largest, cheapest switches; no dc link to build
:::step Reversible
the P and N groups give both directions of current and power
:::answer
**Cycloconverter-fed ac drives.** (A dual converter-fed dc drive is also reversible, but a dc motor of many megawatts needs a commutator, which limits its size and speed.)
:::more **A slow ox for the heavy plough:** the racehorse would only slip.

**Wrong turns**
- VSI: good all-rounder, but at megawatts and 5 Hz in the old days no switches ✓.
- CSI: torque pulses at low speed.
- dc drive: commutator limits power and speed.

**Example:** cement mill: 15 rpm, 6 MW, 5 Hz, without gear: "ring motor" ✓.

**Reversible** because each group can carry both signs and power can flow back.

**High-speed, large power** (compressor, 6000 rpm): load-commutated CSI with synchronous motor ✓: the pair question.

**Traction today:** VSI with IGBT.

**Slow for a cycloconverter means:** below 16 Hz ✓.

**Weak point:** pf and harmonics: filters.

**Exam habit:** underline the three adjectives; each kills options.
:::remember **Mills, ship drives.**
```

```example Worked example 6: what a four-quadrant chopper cannot be
:::given
A four-quadrant chopper (an H-bridge of four switches fed from dc).
:::find
Which of these it cannot work as: a one-quadrant chopper, a cycloconverter, an inverter, a bidirectional rectifier.
:::idea A cycloconverter needs AC at the input, but a chopper is fed with DC.
:::step One-quadrant chopper
use only one switch and one diode of the bridge: yes
:::step Inverter
switch the diagonal pairs alternately and the load gets ac: yes (it is the full-bridge inverter of Chapter 5)
:::step Bidirectional rectifier
with an ac source on the bridge side, the same bridge passes power from ac to dc and back: yes (the grid-connected converter of Chapter 5)
:::step Cycloconverter
needs an **ac input** and gives ac at a new frequency with no dc link; a chopper works from a dc input
:::answer
**A cycloconverter.**
:::more **A tool that needs its raw material:** a mill without grain.

**Wrong turns**
- Inverter: it **is** one ✓.
- Rectifier: with the DC side as output, power back: active rectifier ✓.
- One-quadrant: use of a part.

**The same H-bridge under five names:** chopper, dc drive, inverter, active rectifier, UPS ✓: name follows from the control and the direction.

**Four quadrants:** V ±, I ± ✓: motor forward, brake forward, motor backward, brake backward.

**A cycloconverter needs switches that block both ways:** IGBT with diode blocks only one direction ✓: second reason.

**One thought ahead:** two H-bridges back to back with a capacitor between: AC → DC → AC: frequency changer, but not direct.

**Word "cannot":** look for the one exception.
:::remember **Look at the input first.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the definition and the use:
- "converts ac of one frequency directly to ac of another frequency": a **cycloconverter**;
- low-speed, high-power, reversible drives: **cycloconverter-fed ac drives**;
- which converter is ac to ac (ac voltage controller: same frequency; cycloconverter: new frequency).

```remember
- Cycloconverter: ac to ac, new (usually lower) frequency, one stage, no dc link, line commutated.
- Step-down output: $f_o = f_s/n$; practical limit about $f_s/3$ to $f_s/2$.
- Poor, lagging input power factor; many thyristors (18 or 36 for three phase).
```

### What GATE asks
<!-- exam: gate -->

GATE has asked only the name (1994) and the TRIAC's use in a cycloconverter (1996). Textbook questions: the output frequency from the firing pattern, the number of thyristors, and why the output frequency is limited.

```watchout
- A cycloconverter changes the **frequency**; an ac voltage controller does not.
- "Step-up" cycloconverters need forced commutation; the usual (step-down) one does not.
```
