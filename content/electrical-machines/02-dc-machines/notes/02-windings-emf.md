## Joining hundreds of conductors

In topic 1 one conductor gave us 4 V. A useful machine needs 220 V or 440 V, and it must also carry tens or hundreds of amperes. So the armature has many conductors, and we must decide **how to join them**.

Think of torch cells. Join cells **in series** and the voltage adds up. Join groups of cells **in parallel** and the current is shared, so the battery can give more current. An armature does exactly the same with its conductors:

- Conductors are joined **in series** into long chains, so their emfs add up.
- Several such chains are connected **in parallel** between the brushes, so they share the current.

Each chain from the + brush to the − brush is called a **parallel path**.

```definition
**Number of parallel paths** (symbol $A$, some books use $a$ or $2a$): the number of separate routes through the armature winding from the + brush to the − brush.

- The **brush voltage** equals the emf of **one** path (paths in parallel all have the same voltage, like cells in parallel).
- The **armature current** $I_a$ (amperes) is shared equally by the paths, so each conductor carries $I_c = I_a / A$.
```

```example Worked example 1: current in each conductor
A $\given{6}$-pole lap-wound generator (we will see in a moment that a lap winding has as many paths as poles) delivers $\given{I_a = 90\ \text{A}}$ at $\given{750\ \text{rpm}}$. Find the current in one conductor, and how often it reverses.
:::given $P = 6$, lap, $I_a = 90$ A, $N = 750$ rpm
:::find the conductor current $\find{I_c}$ and its frequency $\find{f}$
:::idea The current splits over the parallel paths, as many as poles in a lap winding.
:::step Parallel paths for a lap winding. $\fx{A = P}$
$A = 6$
:::step Share the current between the paths. $\fx{I_c = I_a/A}$
$I_c = 90 \div 6 = 15$ A
:::step Frequency of reversal (topic 1). $\fx{f = PN/120}$
$6 \times 750 = 4500$
$4500 \div 120 = 37.5$ Hz
:::answer $\ans{I_c = 15\ \text{A}}$, reversing $\ans{37.5}$ times a second. So each conductor only needs to be thick enough for 15 A, not 90 A.
:::more **Six counters in a shop:** 90 customers, 15 at each.

**Wrong turns**
- A = 2 for lap: the opposite.
- 90 A in each.
- Shunt field current forgotten if only the load current is given: I_a = I_L + I_sh first.

**In wave:** 45 A per bar at three times the voltage.

**Memory help:** **L**ap: **l**ow voltage, **l**arge current. Wave: 2 always, whatever P.

**Multiplex windings:** duplex lap: A = 2P = 12; triplex: 18; duplex wave: A = 4: "simplex" is meant if nothing is said. This small word is a GATE trap.

**Brushes:** lap needs as many as poles; wave needs only 2, but often has P of them, to share the current.

**For the designer:** a slot with 6 bars carries 6 × 15 = 90 A in total: heat per slot: "electric loading".
:::remember **Lap: A = P. Wave: A = 2.**
```

![The current in one conductor: +Ic in one path, −Ic in the next, with a quick reversal under each brush](fig:em2-conductor-current)

The current in a conductor is not a sine wave. It is $+I_c$ for the whole time the conductor is in one path, then it flips to $-I_c$ when the conductor passes a brush and joins the next path. The flip happens in the short time while the brush shorts that coil. That flip is called **commutation**, and it is the subject of topic 3.

## Coils, pole pitch and coil span

A few words you will meet in every question:

```definition
- **Conductor:** one straight active length lying in a slot. Symbol for the total: $Z$.
- **Turn:** two conductors joined at the back end. So **1 turn = 2 conductors**.
- **Coil:** one or more turns whose two sides lie in two slots. A coil of $T$ turns has $2T$ conductors.
- **Pole pitch:** the distance round the armature from the centre of one pole to the centre of the next, usually counted in slots: slots ÷ poles.
- **Coil span (coil pitch):** how far apart the two sides of a coil are. **Full-pitched** coil: span = pole pitch.
- **Number of commutator segments = number of coils** (each coil has two ends, and each segment joins the end of one coil to the start of the next).
```

![The armature surface unrolled flat: 12 slots, 4 poles, pole pitch 3 slots, and one full-pitched coil](fig:em2-pole-pitch)

Why make the coil span equal to the pole pitch? Look at the picture. When one coil side is under the middle of a N pole, the other is under the middle of the next S pole. Under N the emf points one way along the conductor; under S it points the other way. Going round the loop, out along one side and back along the other, the two emfs therefore **add**. If the span were much shorter, both sides could sit under the same pole at times, and their emfs would cancel. A **short-pitched** coil (span a little less than the pole pitch) loses only a little emf and saves copper in the end connections, so it is also used.

## Two ways to join the coils: lap and wave

Once we have coils, we must join them one after another through the commutator. There are two classic patterns.

![Lap: each coil ends where the next coil, lying beside it, begins. Wave: each coil ends under the next pair of poles](fig:em2-lap-wave)

### Lap winding

In a lap winding, the end of coil 1 goes to segment 2, and coil 2 **starts at segment 2 and lies just beside coil 1**, under the same pair of poles. Coil 3 lies beside coil 2, and so on. The winding goes forward a little, "laps" back over itself, and works its way slowly round the armature.

**Why does a lap winding have $A = P$ paths?** Follow the chain from one brush. Because each coil lies just beside the previous one, the chain stays under **one pole** for a long time: it picks up all the coils under that pole, one after another, all with emf in the same direction. Then the chain reaches the neutral zone, where the emf of the coils changes direction. A brush must sit exactly there, because beyond that point the emfs would start to cancel. So **every pole has its own group of coils, with a brush at each end of the group**. With $P$ poles there are $P$ groups and $P$ brushes (alternately + and −), and the $P$ groups are joined in parallel through the brushes.

![Ring picture. Lap: each pole's group of coils is one path, so A = P. Wave: each path runs under every pole, so A = 2](fig:em2-ring-paths)

```formula
$$\text{Lap winding (simplex): } A = P$$
```

With many paths in parallel, each path has only a few conductors in series (lower voltage), and the total current is shared by many paths (higher current).

**Equaliser rings.** In a real machine the poles are never exactly equal (air gaps differ a little, bearings wear). In a lap winding each path lies under **one** pole, so a slightly stronger pole gives its path a slightly higher emf. The paths are in parallel, so this difference drives a **circulating current** round the paths, through the brushes, even at no load. It heats the winding and causes sparking. **Equaliser rings** are low-resistance copper rings that join points of the winding that should be at the same potential, so the circulating current flows through the rings instead of through the brushes.

### Wave winding

In a wave winding, the end of coil 1 is carried **forward** to segment about two pole pitches away, where coil 2 starts, lying under the **next pair of poles**. From there it goes on to the next pair, and so on, right round the armature like a wave.

**Why does a wave winding have only $A = 2$ paths?** On each trip round the armature, the chain passes under **every** pole: N, S, N, S, ... Each coil it picks up adds its emf in the same sense, because each one is placed under the same kind of pole position as the last. So the chain does not stop at the next brush. It keeps collecting coils from all the poles until it has collected **half of all the coils**. Then it meets the other brush. The other half of the coils forms the second path, running the other way. This is true whatever the number of poles.

```formula
$$\text{Wave winding (simplex): } A = 2\quad\text{(always, for any number of poles)}$$
```

With only two paths, each path has many conductors in series (higher voltage), and the current is shared by only two paths (lower current). No equaliser rings are needed: each path passes under **all** the poles, so a strong or weak pole affects both paths equally, and their emfs stay equal.

A wave winding needs only **two brushes**, whatever the number of poles (more can be fitted, up to $P$, to share the current and shorten the commutator). A lap winding needs as many brushes as poles.

![Lap and wave windings drawn as parallel paths of emfs: same 12 conductors, different grouping](fig:em2-paths)

### The commutator pitch, and why some wave windings need a dummy coil
<!-- gate: skip -->

The **commutator pitch** $y_c$ is how many segments the winding moves forward from the start of one coil to the start of the next.

- **Lap:** the next coil is just beside, so $y_c = \pm 1$ (+1 going forward, "progressive"; −1 going back, "retrogressive").
- **Wave:** one trip round the armature passes $P/2$ pairs of poles, so it uses $P/2$ coils and moves $(P/2)\times y_c$ segments. If it came back to exactly the segment it started from, the winding would close on itself after one trip and miss all the other coils. So after one trip it must land **one segment ahead or one segment behind** its start: $(P/2)\,y_c = C \pm 1$, where $C$ is the number of segments.

```formula
$$\text{Lap: } y_c = \pm1 \qquad\qquad \text{Wave: } y_c = \frac{C \pm 1}{P/2}\ \ (\text{must be a whole number})$$
$C$ = number of commutator segments (= number of coils).
```

```example Worked example 2: can this armature be wave-wound?
A $\given{4}$-pole armature has (a) $\given{21}$ coils, (b) $\given{20}$ coils. Find the wave-winding commutator pitch.
:::given $P = 4$, so $P/2 = 2$; (a) $C = 21$, (b) $C = 20$
:::find $\find{y_c}$
:::idea The wave must come back **beside** its start, not on it. So one coil more or less must be divisible by the pole pairs.
:::step (a) Try $C + 1$. $\fx{y_c = (C \pm 1)/(P/2)}$
$(21 + 1) \div 2 = 11$
:::step (a) Try $C - 1$.
$(21 - 1) \div 2 = 10$
:::step (b) Try both.
$(20 + 1) \div 2 = 10.5$; $(20 - 1) \div 2 = 9.5$
:::answer (a) $\ans{y_c = 11 \text{ or } 10}$: fine. (b) no whole number: a 20-coil armature cannot be wave-wound with all its coils. Designers then leave one coil unconnected, a **dummy coil**, kept only for mechanical balance, and wind the other 19.
:::more **A round walk that must end one house beside the start,** so that the next round visits new houses.

**Wrong turns**
- Choosing (20)/2 = 10: then it closes on itself after 2 coils: useless.
- P instead of P/2.
- "+1 always": both signs are allowed: progressive and retrogressive.

**Which numbers of coils suit 4 poles?** All odd ones. For 6 poles: C ± 1 divisible by 3: 20, 22, 23, 25, but not 21, 24. For lap any number is fine: a small advantage of lap.

**Why not always lap, then?** Lap in small machines needs many thin wires in series paths, and needs **equaliser rings**, as the parallel paths under different poles never have quite the same emf (gap not even). Wave does not need them: each path runs under **all** poles: an elegant property often asked.

**Resultant pitch:** in wave y = y_b + y_f, nearly two pole pitches.
:::remember **y_c = (C ± 1)/(P/2) must be whole.**
```

```formula
| | Lap (simplex) | Wave (simplex) |
|---|---|---|
| Parallel paths $A$ | $P$ | 2 |
| Brushes needed | $P$ | 2 (can be $P$) |
| Current per conductor | $I_a/P$ | $I_a/2$ |
| Suits | **large current, low voltage** | **high voltage, small current** |
| Equaliser rings | needed | not needed |
| Commutator pitch | $\pm1$ | $(C \pm 1)/(P/2)$; may need a dummy coil |
```

```remember
- **Lap → current** (many paths). **Wave → voltage** (two long paths).
- Duplex windings double the paths: duplex lap $A = 2P$, duplex wave $A = 4$. In general: lap $A = mP$, wave $A = 2m$, where $m$ = multiplicity (simplex 1, duplex 2, ...).
- For a **2-pole** machine, lap and wave both give $A = 2$.
```

## Deriving the emf equation

Now let us find the brush voltage $E$ from the machine's data. We build it the way you would work it out on paper. First the symbols:

```definition
- $P$ = number of poles (e.g. 4)
- $\phi$ = flux per pole, in weber (Wb). The flux that comes out of one pole face into the armature, e.g. 0.01 Wb = 10 mWb.
- $Z$ = total number of armature conductors (e.g. 720)
- $N$ = speed in revolutions per minute (rpm, e.g. 1250)
- $A$ = number of parallel paths (2 for wave, $P$ for lap)
```

![Left: in one revolution a conductor passes under all P poles and cuts P × Φ webers. Right: the five steps to E](fig:em2-emf-derive)

**Step 1. Flux cut by one conductor in one revolution.** In one turn the conductor passes under all $P$ poles, and under each it cuts that pole's whole flux $\phi$. Total flux cut $= P\phi$ webers.

**Step 2. Time taken for one revolution.** $N$ revolutions take 60 seconds, so one revolution takes $60/N$ seconds.

**Step 3. Average emf in one conductor.** By Faraday's law, emf = flux cut ÷ time taken:

$$e_{avg} = \frac{P\phi}{60/N} = \frac{P\phi N}{60}$$

(Dividing by a fraction is multiplying by its upside-down: $P\phi \times N/60$.)

**Step 4. Conductors in series in one path.** The $Z$ conductors are shared equally among $A$ paths, so each path has $Z/A$ conductors in series.

**Step 5. Brush emf = emf of one path** = emf per conductor × conductors in one path:

```formula
$$E = \frac{P\phi N}{60}\times\frac{Z}{A} = \fx{\frac{P\,\phi\,Z\,N}{60\,A}}\ \text{volts}$$
```

Why is the **average** emf the right one, when the emf of each conductor rises and falls? Because a path contains conductors at every position under the poles at the same moment. Some are at the pole centre, some near the tips. Their sum stays almost constant, and it equals (number of conductors) × (average emf per conductor). That is the many-coils smoothing we saw in topic 1.

For a given machine, $P$, $Z$ and $A$ never change. So the emf depends only on the flux and the speed:

```formula
$$E \propto \phi N$$
In SI form, with $\omega = \dfrac{2\pi N}{60}$ rad/s: $\quad E = K\phi\omega,\quad K = \dfrac{PZ}{2\pi A}$
```

Where does the SI form come from? Put $N = \dfrac{60\,\omega}{2\pi}$ into the equation: $E = \dfrac{P\phi Z}{60A}\times\dfrac{60\,\omega}{2\pi} = \dfrac{PZ}{2\pi A}\,\phi\,\omega$. The 60s cancel. This form is the one you will use most in the motor topics: **emf is proportional to flux and speed.** Double the speed, double the emf. Halve the flux, halve the emf.

```example Worked example 3: flux per pole
A $\given{4}$-pole generator has a **wave**-wound armature with $\given{45}$ slots and $\given{16}$ conductors in each slot. The emf is $\given{300\ \text{V}}$ at $\given{1250\ \text{rpm}}$. Find the flux per pole.
:::given $P = 4$, wave, 45 slots × 16 conductors, $E = 300$ V, $N = 1250$ rpm
:::find the flux per pole $\find{\phi}$
:::idea Volts of one path: conductors in it × what each gives. Turn the equation round for the flux.
:::step Total conductors.
$Z = 45 \times 16 = 720$
:::step Paths for a wave winding.
$A = 2$
:::step Turn the emf equation round. $\fx{\phi = \dfrac{60\,A\,E}{P\,Z\,N}}$
$60 \times 2 = 120$ (top line)
$120 \times 300 = 36{,}000$
:::step Bottom, part 1.
$P \times Z = 4 \times 720 = 2880$
:::step Bottom, part 2.
$2880 \times 1250 = 3{,}600{,}000$
:::step Divide.
$36{,}000 \div 3{,}600{,}000 = 0.01$ Wb
:::answer $\ans{\phi = 0.01\ \text{Wb} = 10\ \text{mWb}}$. Check with the SI form: $K = PZ/(2\pi A) = 2880/12.57 = 229.2$; $\omega = 2\pi \times 1250/60 = 130.9$ rad/s; $E = 229.2 \times 0.01 \times 130.9 = 300$ V ✓.
:::more **From the total to the single:** 300 V stand on 360 bars in series: 0.833 V each, on average.

**Wrong turns**
- A = P = 4: 0.02 Wb: "lap" read.
- Z = 45: slots.
- "Conductors" and "turns" exchanged: 2 bars = 1 turn. If "16 coil sides with 2 turns" is given: 32 bars.
- Coils and segments: C = Z/(2 × turns per coil).

**By one bar:** in one round it cuts P·φ = 0.04 Wb; 20.83 rounds a second: 0.833 V ✓ × 360 = 300 V: with this thought nobody needs the formula by heart.

**Is 10 mWb plausible?** Pole area at 0.8 T: 125 cm²: a pole face of 11 × 11 cm: a machine of a few kilowatts ✓.

**Change one thing:** the same with 1500 rpm: 360 V. With flux 12 mWb: 360 V too.

**Coil count** at one turn per coil: 360: for wave with 4 poles it must be odd: a real designer would take 359.
:::remember **E = φZN/60 · P/A.**
```

```example Worked example 4: how many conductors?
A $\given{6}$-pole **lap**-wound generator must give $\given{240\ \text{V}}$ at $\given{600\ \text{rpm}}$ with a flux of $\given{0.02\ \text{Wb}}$ per pole. How many armature conductors does it need?
:::given $P = 6$, lap, $E = 240$ V, $N = 600$ rpm, $\phi = 0.02$ Wb
:::find $\find{Z}$
:::idea In lap P and A cancel, which makes it easy.
:::step Paths for lap.
$A = P = 6$
:::step Turn the equation round. $\fx{Z = \dfrac{60\,A\,E}{P\,\phi\,N}}$
$60 \times 6 = 360$ (top line)
$360 \times 240 = 86{,}400$
:::step Bottom.
$6 \times 0.02 = 0.12$
$0.12 \times 600 = 72$
:::step Divide.
$86{,}400 \div 72 = 1200$
:::answer $\ans{Z = 1200\ \text{conductors}}$ (600 turns). Notice that for a lap winding $A = P$, so $P$ and $A$ cancel: $E = \phi ZN/60$. Check: $0.02 \times 1200 \times 600 / 60 = 240$ V ✓.
:::more **Each team pulls alone:** in lap each path has Z/P bars and lies under one pole pair: the number of poles drops out.

**Wrong turns**
- Z = 400: A = 2 (wave): the other answer.
- Turns instead of conductors: 600.
- Rounding down: always up: a little more voltage can be reduced by the field, a little less not.

**Per path:** 1200/6 = 200 bars in series: 1.2 V each. Check: 6 × 0.02 × 10 rounds = 1.2 ✓.

**Slots:** say 60 slots with 20 bars each; 600 turns, with 5 turns per coil: 120 coils = 120 segments: voltage between neighbours: 240 V over 120/6 = 20 segments: 12 V: allowed up to about 15 to 20 V: beyond this there is danger of a flash round the commutator.

**In wave** the same Z would give 720 V over 120/2 = 60 segments: again 12 V: the segments per path are three times as many: it fits.

**P = 6 is still needed** for the frequency: 30 Hz.
:::remember **Lap: E = φZN/60.**
```

```example Worked example 5: lap instead of wave
A $\given{4}$-pole machine gives $\given{200\ \text{V}}$ when its armature is wave-wound. The same conductors are now lap-connected, with the same flux and speed. Find the new emf.
:::given $P = 4$; wave $E = 200$ V; same $Z$, $\phi$, $N$
:::find the emf with a lap winding
:::idea The same conductors in twice as many paths: each path is only half as long, so half the voltage.
:::step Paths before and after.
$A = 2$ (wave); $A = P = 4$ (lap)
:::step Emf is proportional to $1/A$. Ratio of new to old:
$2 \div 4 = 0.5$
:::step New emf.
$200 \times 0.5 = 100$ V
:::answer $\ans{100\ \text{V}}$. More paths means fewer conductors per path, so less voltage; but twice as many paths can carry twice the current, so the **power stays the same**. The copper is the same, so the power must be too.
:::more **The same people in 2 long or 4 short queues.**

**Wrong turns**
- 400 V.
- "Z changes": the bars stay.
- Power doubled.

**Resistance goes with it:** one path half as long, twice as many: R_a becomes ¼. Armature drop at doubled current: ½: again the same 1 or 2% ✓. And copper loss: (2I)² · R/4 = the same ✓.

**For P poles:** ratio 2/P: with 6 poles 200 V → 66.7 V.

**Typical question:** "A 6-pole lap machine gives 120 V. Re-connected as wave?" 360 V, with a third of the current.

**When which?** Up to about 400 A and high voltage: wave. Welding generators, plating, large machines: lap.

**Compare batteries:** 4 cells in series or 2 × 2: volts and amperes change, energy does not: the winding is only an arrangement of cells.
:::remember **Wave: volts. Lap: amperes. Power equal.**
```

```example Worked example 6: using E ∝ φN
A generator gives $\given{220\ \text{V}}$ at $\given{1000\ \text{rpm}}$. Find the emf at $\given{1200\ \text{rpm}}$ if the flux is reduced by $\given{10\%}$.
:::given $E_1 = 220$ V, $N_1 = 1000$ rpm, $N_2 = 1200$ rpm, $\phi_2 = 0.9\,\phi_1$
:::find $\find{E_2}$
:::idea Nothing else changes in the machine: only flux and speed. So multiply by both ratios.
:::step Speed ratio.
$1200 \div 1000 = 1.2$
:::step Flux ratio.
$0.9$
:::step Multiply the old emf by both ratios. $\fx{E_2 = E_1 \times \dfrac{N_2}{N_1} \times \dfrac{\phi_2}{\phi_1}}$
$220 \times 1.2 = 264$
$264 \times 0.9 = 237.6$ V
:::answer $\ans{E_2 = 237.6\ \text{V}}$. Sense check: speed up 20 %, flux down 10 %, so a net rise of about 8 % ($1.2 \times 0.9 = 1.08$) ✓.
:::more **A dynamo on a bicycle:** faster pedalling: brighter lamp; weaker magnet: darker.

**Wrong turns**
- 220 × (1 + 0.2 − 0.1) = 242: percentages may not be added.
- 220 × 1.2/0.9: flux on the wrong side: that would be the **speed** needed.

**Which speed would give 220 V with 90% flux?** 1000/0.9 = 1111 rpm.

**Self-excited?** Careful: in a shunt generator the flux itself depends on V: raise the speed by 20% and V rises by **more** than 20% (as long as the iron is not full). The simple proportion only holds if the flux is given or separately excited.

**With load:** first E = V + I_aR_a, then the ratios, then back to V. Never scale V directly.

**The same for motors:** N ∝ E_b/φ: one law, two readings: half of all dc-machine questions are this law plus a drop.
:::remember **E ∝ φN.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Simplex lap: $A = P$. Simplex wave: $A = 2$, whatever the poles.
- Lap for **high current, low voltage**; wave for **high voltage, low current**.
- **Equaliser rings** are used in **lap** windings, to stop circulating currents through the brushes.
- A wave winding needs only **2 brushes**; a wave winding may need a **dummy coil**.
- Number of commutator segments = number of coils. 1 turn = 2 conductors.
- $E = \dfrac{P\phi ZN}{60A}$; for one machine $E \propto \phi N$; SI form $E = K\phi\omega$, $K = PZ/(2\pi A)$.
- Changing a winding from wave to lap ($P$ poles) divides the voltage by $P/2$ and multiplies the current rating by $P/2$; power unchanged.
- Current in each conductor $= I_a/A$.
```

```watchout
- Wave winding always has $A = 2$; do not put $A = P$ for a wave winding.
- With $\omega$ in rad/s there is no "60" in the formula; with $N$ in rpm there is.
- $Z$ is the number of **conductors**, not turns or coils. One turn = 2 conductors; a coil of $T$ turns = $2T$ conductors.
- For a 2-pole machine, lap and wave both give $A = 2$.
```

**Typical GATE-style question:** *"A 6-pole lap-wound armature has 960 conductors and a flux of 25 mWb per pole. Its emf at 500 rpm is…"* Lap, so $A = P$ and $E = \phi ZN/60 = 0.025 \times 960 \times 500/60 =$ **200 V**.
