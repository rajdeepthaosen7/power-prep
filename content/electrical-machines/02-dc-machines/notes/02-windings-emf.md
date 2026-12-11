## Joining hundreds of conductors

In topic 1 one conductor gave us 4 V. A useful machine needs 220 V or 440 V, and it must also carry tens or hundreds of amperes. So the armature has many conductors, and we must decide **how to join them**.

Think of torch cells. Join cells **in series** and the voltage adds up. Join groups of cells **in parallel** and the current is shared, so the battery can give more current. An armature does exactly the same with its conductors:

- Conductors are joined **in series** into long chains, so their emfs add up.
- Several such chains are connected **in parallel** between the brushes, so they share the current.

Each chain from the + brush to the − brush is called a **parallel path**.

```definition
**Number of parallel paths** (symbol $A$, some books use $a$ or $2a$): the number of separate routes through the armature winding from the + brush to the − brush.

- The **brush voltage** equals the emf of **one** path (paths in parallel all have the same voltage).
- The **armature current** $I_a$ is shared equally by the paths, so each conductor carries $I_c = I_a / A$.

**Example:** $I_a = 40$ A and $A = 4$ give $10$ A in every conductor.
```

A few more words you will meet:

```definition
- **Coil:** one or more turns of wire whose two sides lie in two slots about one **pole pitch** apart. A coil with one turn has 2 conductors.
- **Pole pitch:** the distance round the armature from the centre of one pole to the centre of the next, often counted in slots: slots ÷ poles.
- **Full-pitched coil:** coil span = pole pitch. Then when one coil side is under the middle of a N pole, the other is under the middle of the next S pole, and their emfs add fully.
- **Number of commutator segments = number of coils.**
```

## Two ways to join the coils: lap and wave

![Lap and wave windings drawn as parallel paths of emfs](fig:em2-paths)

### Lap winding

In a lap winding, the end of one coil is joined (through the commutator) to the start of the **next coil lying beside it**, under the same pair of poles. The winding goes forward a little, "laps" back over itself, and works its way slowly round the armature.

Because of this, the coils under **each pair of poles** form their own groups, and the winding splits into as many parallel paths as there are poles:

```formula
$$\text{Lap winding (simplex): } A = P$$
```

With many paths in parallel, each path has only a few conductors in series (lower voltage), and the total current is shared by many paths (higher current).

Lap windings need **equaliser rings**. In a real machine the poles are never exactly equal, so the paths have slightly different emfs. Their difference makes circulating currents flow through the brushes, causing sparking. Equaliser rings are low-resistance copper rings that join points of the winding that should be at equal potential, so the circulating current flows through the rings instead of the brushes.

### Wave winding

In a wave winding, the end of one coil is carried **forward** to a coil under the **next pair of poles**, and from there to the next pair, and so on, right round the armature like a wave, before it comes back near its start.

Each trip round the armature passes under every pole. Whatever the number of poles, the winding ends up with only two paths:

```formula
$$\text{Wave winding (simplex): } A = 2\quad\text{(always, for any number of poles)}$$
```

With only two paths, each path has many conductors in series (higher voltage), and the current is shared by only two paths (lower current). No equaliser rings are needed, because each path passes under all the poles, so unequal poles affect both paths equally.

A wave winding needs only **two brushes**, whatever the number of poles (more can be fitted to share the current). A lap winding needs as many brushes as poles.

```formula
| | Lap (simplex) | Wave (simplex) |
|---|---|---|
| Parallel paths $A$ | $P$ | 2 |
| Brushes needed | $P$ | 2 (can be $P$) |
| Current per conductor | $I_a/P$ | $I_a/2$ |
| Suits | **large current, low voltage** | **high voltage, small current** |
| Equaliser rings | needed | not needed |
```

```remember
- **Lap → current** (many paths). **Wave → voltage** (two long paths).
- Duplex windings double the paths: duplex lap $A = 2P$, duplex wave $A = 4$. In general: lap $A = mP$, wave $A = 2m$, where $m$ = multiplicity (simplex 1, duplex 2, ...).
```

```example Worked example 1: current in each conductor
A $\given{4}$-pole lap-wound motor draws $\given{I_a = 40\ \text{A}}$ at $\given{600\ \text{rpm}}$. Find the current in one conductor, and how often it reverses.
:::given $P = 4$, lap, $I_a = 40$ A, $N = 600$ rpm
:::find the conductor current $I_c$ and its frequency $f$
:::step Parallel paths for a lap winding. $\fx{A = P}$
$A = 4$
:::step Share the current between the paths. $\fx{I_c = I_a/A}$
$I_c = 40 \div 4 = 10$ A
:::step Frequency of reversal. $\fx{f = PN/120}$
$4 \times 600 = 2400$
$2400 \div 120 = 20$ Hz
:::answer $\ans{I_c = 10\ \text{A}}$, reversing $\ans{20}$ times a second (+10 A for 25 ms, then −10 A for 25 ms). It is a nearly square wave; the sloped parts are the short commutation periods (topic 3).
```

## Deriving the emf equation

Now let us find the brush voltage $E$ from the machine's data. We build it the way you would work it out on paper.

```definition
- $P$ = number of poles
- $\phi$ = flux per pole (weber, Wb)
- $Z$ = total number of armature conductors
- $N$ = speed (revolutions per minute, rpm)
- $A$ = number of parallel paths
```

**Step 1. Flux cut by one conductor in one revolution.** In one turn the conductor passes under all $P$ poles, and under each it cuts that pole's flux $\phi$. Total flux cut $= P\phi$ webers.

**Step 2. Time taken for one revolution.** $N$ revolutions take 60 seconds, so one revolution takes $60/N$ seconds.

**Step 3. Average emf in one conductor.** By Faraday's law, emf = flux cut ÷ time:

$$e_{avg} = \frac{P\phi}{60/N} = \frac{P\phi N}{60}$$

**Step 4. Conductors in series in one path.** The $Z$ conductors are shared equally among $A$ paths, so each path has $Z/A$ conductors in series.

**Step 5. Brush emf = emf of one path** = emf per conductor × conductors in one path:

```formula
$$E = \frac{P\phi N}{60}\times\frac{Z}{A} = \fx{\frac{P\,\phi\,Z\,N}{60\,A}}\ \text{volts}$$
```

For a given machine, $P$, $Z$ and $A$ never change. So the emf depends only on the flux and the speed:

```formula
$$E \propto \phi N$$
In SI form, with $\omega = \dfrac{2\pi N}{60}$ rad/s: $\quad E = K\phi\omega,\quad K = \dfrac{PZ}{2\pi A}$
```

This last form is the one you will use most in this chapter: **emf is proportional to flux and speed.** Double the speed, double the emf. Halve the flux, halve the emf.

```example Worked example 2: flux per pole (APSC 2023 question)
A $\given{4}$-pole dynamo has a **wave**-wound armature with $\given{51}$ slots and $\given{20}$ conductors in each slot. The emf is $\given{357\ \text{V}}$ at $\given{8500\ \text{rpm}}$. Find the flux per pole.
:::given $P = 4$, wave, 51 slots × 20 conductors, $E = 357$ V, $N = 8500$ rpm
:::find the flux per pole $\phi$
:::step Total conductors.
$Z = 51 \times 20 = 1020$
:::step Paths for a wave winding.
$A = 2$
:::step Turn the emf equation round. $\fx{\phi = \dfrac{60\,A\,E}{P\,Z\,N}}$
top: $60 \times 2 \times 357 = 42{,}840$
:::step Bottom, part 1.
$P \times Z = 4 \times 1020 = 4080$
:::step Bottom, part 2.
$4080 \times 8500 = 34{,}680{,}000$
:::step Divide.
$42{,}840 \div 34{,}680{,}000 = 0.001235$ Wb
:::answer $\ans{\phi \approx 1.24\ \text{mWb}}$. Sense check without a calculator: $4.3\times10^4 \div 3.5\times10^7 \approx 1.2\times10^{-3}$ ✓.
```

```example Worked example 3: lap instead of wave
A $\given{4}$-pole machine gives $\given{200\ \text{V}}$ when its armature is wave-wound. The same conductors are now lap-connected, with the same flux and speed. Find the new emf.
:::given $P = 4$; wave $E = 200$ V; same $Z$, $\phi$, $N$
:::find the emf with a lap winding
:::step Paths before and after.
wave: $A = 2$; lap: $A = P = 4$
:::step Emf is proportional to $1/A$. Ratio of new to old:
$2 \div 4 = 0.5$
:::step New emf.
$200 \times 0.5 = 100$ V
:::answer $\ans{100\ \text{V}}$. More paths means fewer conductors per path, so less voltage; but twice as many paths can carry twice the current, so the **power stays the same**.
```

```example Worked example 4: using E ∝ φN
A generator gives $\given{220\ \text{V}}$ at $\given{1000\ \text{rpm}}$. Find the emf at $\given{1200\ \text{rpm}}$ if the flux is reduced by $\given{10\%}$.
:::given $E_1 = 220$ V, $N_1 = 1000$ rpm, $N_2 = 1200$ rpm, $\phi_2 = 0.9\,\phi_1$
:::find $E_2$
:::step Speed ratio.
$1200 \div 1000 = 1.2$
:::step Flux ratio.
$0.9$
:::step Multiply the old emf by both ratios. $\fx{E_2 = E_1 \times \dfrac{N_2}{N_1} \times \dfrac{\phi_2}{\phi_1}}$
$220 \times 1.2 = 264$
$264 \times 0.9 = 237.6$ V
:::answer $\ans{E_2 = 237.6\ \text{V}}$. Sense check: speed up 20 %, flux down 10 %, so a net rise of about 8 % ✓.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Simplex lap: $A = P$. Simplex wave: $A = 2$, whatever the poles.
- Lap for **high current, low voltage**; wave for **high voltage, low current**.
- **Equaliser rings** are used in **lap** windings, to stop circulating currents through the brushes.
- A wave winding needs only **2 brushes**.
- Number of commutator segments = number of coils.
- $E = \dfrac{P\phi ZN}{60A}$; for one machine $E \propto \phi N$.
- Changing a winding from wave to lap (P poles) divides the voltage by $P/2$ and multiplies the current rating by $P/2$; power unchanged.
- Current in each conductor $= I_a/A$.
```

```watchout
- Wave winding always has $A = 2$; do not put $A = P$ for a wave winding.
- With $\omega$ in rad/s there is no "60" in the formula; with $N$ in rpm there is.
- $Z$ is the number of **conductors**, not turns or coils. One turn = 2 conductors; a coil of $T$ turns = $2T$ conductors.
- For a 2-pole machine, lap and wave both give $A = 2$.
```
