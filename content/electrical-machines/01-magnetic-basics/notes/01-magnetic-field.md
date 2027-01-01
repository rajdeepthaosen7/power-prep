## Why machines start with magnetism

Every machine in this subject (transformer, DC machine, induction motor, alternator) works with **magnetism**. Three plain facts run all of them:

1. **A current makes a magnetic field.** (This lesson and the next two.)
2. **A changing magnetic field makes a voltage.** (Lesson 4. This is how a transformer and a generator work.)
3. **A magnetic field pushes on a current.** (Lesson 5. This is how a motor works.)

These three facts are the whole of Electrical Machines. So before any machine, we must be clear about the magnetic words: field, flux, flux density, magnetising force and permeability. Each of them answers one simple question:

| Word | The question it answers |
|---|---|
| Flux, Φ | How much magnetism is there in total? |
| Flux density, B | How crowded is it, per square metre? |
| Magnetising force, H | How hard is the coil pushing, per metre of path? |
| Permeability, μ | How easily does the material let the flux through? |

We build them one at a time, starting from what you can see with iron filings.

## The magnetic field and field lines

Bring a bar magnet near some iron filings and tap the paper. The filings arrange themselves in curved lines from one end of the magnet to the other. The space around the magnet where this force acts is called the **magnetic field**. The curved lines we see are called **magnetic lines of force** (or **field lines**). A small compass placed anywhere on a line points along it; the direction of the line is the way the compass's North end points.

![A bar magnet and its field lines: they leave N, curve round and enter S, and return inside the magnet from S to N](fig:em1-bar-magnet-lines)

Look at the picture and four properties follow, with nothing to memorise:

- Outside the magnet the lines go from the N-pole to the S-pole. Inside the magnet they carry on from S back to N. So **every line is a closed loop**; it has no start and no end. (This is why, in the next lesson, flux will "go round" an iron ring like current round a circuit.)
- **Two lines never cross.** At a crossing point a compass would have to point two ways at once, which is impossible.
- Near the poles the lines are **crowded**: the field is **strong** there. Far away they **spread out**: the field is **weak**. So the crowding of lines is a picture of the strength.
- Lines prefer to pass through iron rather than air. Iron is "easier" for them, as we will measure below with permeability.

```remember
Properties of magnetic lines of force:

1. Outside a magnet they go from the N-pole to the S-pole; inside the magnet they go from S back to N. So each line is a **closed loop**.
2. Two lines never cross each other.
3. Where lines are crowded, the field is strong; where they are spread out, the field is weak.
4. Lines prefer to pass through iron rather than air (iron is "easier" for them, as we will see).
```

### A current also makes a field

Put a compass near a wire carrying direct current: the needle turns. (This was Oersted's discovery in 1820.) Move the compass round the wire and you find that the field lines are **circles round the wire**.

![(a) The field of a straight wire: circles round it. (b) A coil: the circles of all the turns add up inside it, so the coil behaves like a bar magnet](fig:em1-wire-coil-field)

**Direction for a straight wire (right-hand thumb rule):** hold the wire in your right hand with the thumb along the current. Your fingers curl the way the field lines go round. In picture (a) the current comes out of the page (shown by a dot, like the tip of an arrow coming at you), so the lines go anticlockwise. A current going into the page is shown by a cross (the tail feathers of an arrow going away).

**Now wind the wire into a coil.** Look at picture (b): inside the coil, the circles of every turn point the **same way**, so they add up to a strong, straight field. Outside, the lines spread and come back round. The coil now behaves exactly like a bar magnet with a North end and a South end. This is how every machine makes its magnetism: **with current in a coil**. More turns, or more current, gives a stronger magnet; switch off the current and the magnet is gone. That control is why machines use coils, not permanent magnets, for most of their fields.

**Direction for a coil (right-hand grip rule):** hold the coil in your right hand with the fingers curled in the direction of the current. Your thumb points to the N-pole of the coil.

```example Which end is North?
A coil lies along a table, from left to right. Looking at its right-hand end, you see the current going round **anticlockwise**. Which end of the coil is its N-pole?
:::given current anticlockwise as seen from the right-hand end
:::find the N-pole
:::idea Curl the fingers of the right hand the way the current runs round the coil. The thumb shows where the lines come out: that end is North.
:::step Curl the fingers of the right hand the way the current goes, as seen from the right-hand end.
anticlockwise as seen from the right-hand end
:::step For fingers curling anticlockwise in front of you, the thumb points towards you.
thumb points out of the right-hand end
:::step The thumb points to North.
N-pole = right-hand end
:::answer $\ans{\text{The right-hand end is North.}}$
**Sense check:** look at a N-pole from outside and the current always goes anticlockwise; look at a S-pole and it goes clockwise. ✓
:::more **A second help:** write the letters N and S on the end of the coil and put arrows on their tips. The arrows of the **N** run anticlockwise, those of the **S** clockwise. So you need not even use your hand.

**Wrong turns**
- Using the left hand: gives the opposite pole. (The left hand is for motor **force**.)
- Looking from the other end without turning the direction: anticlockwise from the right **is** clockwise from the left. So the left end is S ✓: both views agree.

**What if you turn round the current?** N and S change places. That is what happens 100 times a second in a coil on AC.

**Where you meet it:** the field poles of a dc machine: neighbouring coils are wound in opposite sense, so that N, S, N, S follow each other. If one coil is joined the wrong way, the machine gives far too little voltage.
:::remember **Seen from outside: anticlockwise = N, clockwise = S.**
```

## Magnetic flux, Φ

The field lines are a picture. To calculate, we need a number for "how much field" passes through a surface, for example through the cross-section of a transformer core.

```definition
**Magnetic flux** (symbol **Φ**, read "phi") is the total amount of magnetic field passing through a surface. Think of it as "the total number of lines of force".

**Unit:** weber (Wb). Smaller units: 1 mWb = $10^{-3}$ Wb, 1 µWb = $10^{-6}$ Wb.

**Typical size:** the core of a small 1 kVA transformer carries about 1 to 2 mWb.
```

Flux in a magnetic path plays the same part as **current** in an electric circuit: it is the thing that "flows" round the path. (Strictly, nothing moves; the flux is only set up. But the arithmetic is the same, as the next lesson shows.)

## Flux density, B

The same flux can be spread over a big area or squeezed into a small one. Think of a crowd leaving a stadium: the same 1000 people pass through a wide gate comfortably, but through a narrow gate they are packed tight. What matters for the iron (how hard it is working, how close it is to its limit) is how **crowded** the flux is: the flux **per unit area**.

![The same flux passes a big window and a small one; in the small window the lines are four times as crowded](fig:em1-flux-density)

```definition
**Flux density** (symbol **B**) is the flux passing through one square metre of area, taken at right angles to the flux.

**Unit:** tesla (T). 1 T = 1 Wb/m².

**Typical values:** the Earth's field is about 0.00005 T (50 µT). The iron core of a power transformer works at about 1 to 1.7 T.
```

Since B is "flux per square metre", the flux through an area $A$ (at right angles to the lines) is B times the area. Turned round, that gives the formula:

```formula
$$\fx{B = \dfrac{\Phi}{A}}$$

- $B$ = flux density, in tesla (T)
- $\Phi$ = flux, in weber (Wb)
- $A$ = area at right angles to the flux, in square metre (m²)
```

Why "at right angles"? Hold a hoop in a stream of lines. Facing the lines, it catches the most; turned edge-on, it catches none. If the area is tilted, use only the part of it that faces the lines. In cores, the area is always taken straight across the core, at right angles to the flux, so $B = \Phi/A$ applies directly.

```watchout
Areas in questions are often given in cm² or mm². Change them to m² first.

- 1 cm = 0.01 m, so 1 cm² = 0.01 m × 0.01 m = **$10^{-4}$ m²**
- 1 mm = 0.001 m, so 1 mm² = 0.001 m × 0.001 m = **$10^{-6}$ m²**

Using $10^{-2}$ for cm² (a common slip) makes the answer 100 times wrong.
```

```example Worked example 1: flux density in a core
A transformer core has a cross-section of $\given{40\ \text{cm}^2}$ and carries a flux of $\given{5\ \text{mWb}}$. Find the flux density in the core.
:::given $A = 40\ \text{cm}^2$, $\Phi = 5\ \text{mWb}$
:::find flux density $B$
:::idea Flux is how many lines in all, flux density how closely they are packed. So divide by the area, in m².
:::step Change both values to SI units.
$A = 40\ \text{cm}^2 = 40 \times 10^{-4}\ \text{m}^2$
$\Phi = 5\ \text{mWb} = 5 \times 10^{-3}\ \text{Wb}$
:::step Divide the flux by the area. $\fx{B = \Phi \div A}$
$B = (5 \times 10^{-3}) \div (40 \times 10^{-4})$
$= (5 \div 40) \times 10^{-3+4}$
$5 \div 40 = 0.125$
$= 0.125 \times 10^{1}$
$= 1.25\ \text{T}$
:::answer $\ans{B = 1.25\ \text{T}}$
**Sense check:** 1.25 T is inside the normal working range of transformer iron (1 to 1.7 T). ✓
:::more **In easy units:** mWb per cm² × 10 = T: $\frac{5}{40} = 0.125$; × 10 = 1.25 ✓. Worth remembering: it saves the powers of ten in each such question.

**Wrong turns**
- cm² → m² with $10^{-2}$: 0.0125 T: a hundred times too small. **Square** the hundred.
- Multiplying flux and area.

**Feel the number:** the earth's field: 0.00005 T. A fridge magnet: 0.01 T. Iron in a transformer: 1.2 to 1.7 T. The strongest iron: about 2 T. So if you get 12 T for a machine, look for the mistake.

**Change one thing:** the same flux in a core of 20 cm²: 2.5 T: impossible for iron: it would be full long before. So the area of the core is chosen from the flux: that is the first step of every design.
:::remember **1 cm² = 10⁻⁴ m². Iron works at 1 to 1.7 T.**
```

```example Flux from the flux density (turned round)
A core of cross-section $\given{12\ \text{cm} \times 10\ \text{cm}}$ is to work at $\given{B = 1.5\ \text{T}}$. What flux does it carry?
:::given $A = 12\ \text{cm} \times 10\ \text{cm}$, $B = 1.5\ \text{T}$
:::find flux $\Phi$
:::idea The same turned round: so many lines per square metre, times the square metres.
:::step Area in cm².
$A = 12 \times 10 = 120\ \text{cm}^2$
:::step Area in m² (× $10^{-4}$).
$A = 120 \times 10^{-4} = 0.012\ \text{m}^2$
:::step Flux = flux density × area. $\fx{\Phi = B A}$
$\Phi = 1.5 \times 0.012$
$= 0.018\ \text{Wb}$
:::answer $\ans{\Phi = 18\ \text{mWb}}$
**Sense check:** a big power-transformer core (about 10 cm × 12 cm) carries tens of milliwebers; a small 1 kVA core carries 1 to 2 mWb. ✓
:::more **In easy units:** 1.5 T = 0.15 mWb per cm²; × 120 = 18 mWb ✓.

**Wrong turns**
- $\Phi = A/B$.
- Taking the outer size of the core: between the sheets there is varnish: only about 90 to 95% is iron (**stacking factor**). With 0.9: 16.2 mWb. In questions: "gross area" must be multiplied by it, "net area" not.

**What does this flux do?** At 50 Hz it gives $4.44\times50\times0.018 = 4$ V in each turn. So for 11 000 V: 2750 turns. In this way one number leads to the next: B → Φ → volts per turn → turns.

**Change one thing:** at 1.0 T instead of 1.5: the core must be 1.5 times larger for the same flux: more iron, longer turns, more copper. So designers go as near to the knee as they dare.
:::remember **Φ = B · A.**
```

## Magnetising force (field intensity), H

What **makes** the flux? The current in the coil. But how much push does a coil really give?

**First, the turns.** A coil of $N$ turns carrying $I$ amperes is, for the iron, the same as one single turn carrying $N \times I$ amperes: the iron only "feels" the total current going round it. So 500 turns of 2 A push exactly as hard as 1000 turns of 1 A. The product $NI$ is the total push, measured in **ampere-turns** (AT).

**Second, the length of the path.** The flux has to go all the way round its path. A long path is like a long rope to pull: the same pull, spread over a longer length, gives less pull on each metre. So the push **per metre of path** is the total push divided by the length of the path.

![A coil of N turns on an iron ring: the push NI is spread over the whole mean path of length l](fig:em1-h-ring)

```definition
**Magnetising force** or **magnetic field intensity** (symbol **H**) is the ampere-turns per metre length of the magnetic path.

**Unit:** ampere-turn per metre (AT/m), usually written simply as A/m (a "turn" has no unit).
```

```formula
For a coil wound uniformly on a ring (or on any closed path of one material):

$$\fx{H = \dfrac{N\,I}{l}}$$

- $N$ = number of turns, $I$ = current in ampere (A)
- $l$ = mean length of the magnetic path, in metre (m). For a ring of mean radius $r$: $l = 2\pi r$.
```

Why the **mean** length? Flux near the inner edge of the ring has a shorter trip than flux near the outer edge. For a ring that is thin compared with its radius, the middle (mean) circle is a fair average for all of them. (The exact reason that $H \times l = NI$ is Ampere's law, which we meet properly in the next lesson.)

```example H in a ring
A coil of $\given{100}$ turns carries $\given{2\ \text{A}}$. It is wound on a ring whose mean length is $\given{0.5\ \text{m}}$. Find H. What would H be if the same coil were wound on a ring of mean length 1 m?
:::given $N = 100$, $I = 2\ \text{A}$, $l = 0.5\ \text{m}$
:::find $H$, and $H$ on a 1 m ring
:::idea The coil's push, 200 ampere-turns, is spread over the whole ring. A longer ring gets less push on each metre.
:::step Total push of the coil. $\fx{NI}$
$NI = 100 \times 2 = 200\ \text{AT}$
:::step Spread it over the path. $\fx{H = NI \div l}$
$H = 200 \div 0.5$
$= 400\ \text{A/m}$
:::step On a 1 m ring the same 200 AT is spread over twice the length.
$H = 200 \div 1 = 200\ \text{A/m}$
:::answer $\ans{H = 400\ \text{A/m}}$ on the 0.5 m ring, $\ans{200\ \text{A/m}}$ on the 1 m ring.
**Sense check:** same coil, path twice as long, half the push per metre. ✓
:::more **Butter on bread:** 200 AT are the butter, the ring is the bread. A longer slice gets a thinner layer.

**Wrong turns**
- Multiplying by the length: 100: the units help: ampere (turns) **per metre**.
- Using the inner or outer circumference: take the **mean** one.
- Including $\mu_r$: H does not ask for the material. Wood or iron: 400 A/m.

**What does the material decide?** Only B: in wood $4\pi\times10^{-7}\times400 = 0.0005$ T, in good iron more than 1 T.

**H and E:** in electricity: 12 V over a wire of 0.5 m: 24 V/m. The same thought: push per metre. And B is like the current density J: the answer of the material. This parallel carries you through the whole chapter: mmf ↔ emf, flux ↔ current, reluctance ↔ resistance.
:::remember **H = NI/l.**
```

Think of the difference between H and B like this: **H is the cause** (how hard the coil is pushing, per metre), **B is the effect** (how much flux per m² actually appears). H depends only on the coil and the length of the path; it does not care what the ring is made of. B depends on H **and** on the material. The link between them is the next idea.

## Permeability, μ

Put the same coil, with the same current (so the same H), first on a wooden ring and then on an iron ring. Measure the flux. The iron ring carries hundreds or thousands of times more.

![The same coil and the same H on a wooden ring and on an iron ring: the iron carries about 2000 times the flux](fig:em1-iron-vs-air)

The iron "lets the flux through" far more easily, the way a wide, smooth pipe lets water through more easily than a narrow, rough one. This property is called **permeability**. Measured with care, B grows in step with H (at least while the iron is not near its limit), so the ratio $B/H$ is a property of the material.

```definition
**Permeability** (symbol **μ**, read "mew") tells how much flux density a material gives for each unit of magnetising force: $B = \mu H$.

**Unit:** henry per metre (H/m).

**Permeability of free space (air, vacuum):** $\mu_0 = 4\pi \times 10^{-7}$ H/m $\approx 12.566 \times 10^{-7}$ H/m. This is a fixed number; learn it.
```

Why such an odd number as $4\pi \times 10^{-7}$? It comes from the way the ampere was defined (by the force between two wires), not from any special property of air. So you cannot derive it; you simply use it. Notice how small it is: in air, even a strong H of 1000 A/m gives only $12.566 \times 10^{-7} \times 1000 \approx 0.00126$ T.

Comparing every material with air is the easiest way to talk about it:

```definition
**Relative permeability** (symbol **μr**) is how many times better a material is than air:

$\mu_r = \dfrac{\mu}{\mu_0}$, so $\mu = \mu_0 \mu_r$.

It is a pure number (no unit). Air: $\mu_r = 1$. Silicon steel in a transformer: a few thousand.
```

```formula
$$\fx{B = \mu_0\,\mu_r\,H}$$
```

```example Worked example 2: flux density in an iron ring
An iron ring has a mean length of $\given{60\ \text{cm}}$. A coil of $\given{300}$ turns on it carries $\given{0.5\ \text{A}}$. The relative permeability of the iron is $\given{2000}$. Find H and B.
:::given $l = 60\ \text{cm}$, $N = 300$, $I = 0.5\ \text{A}$, $\mu_r = 2000$
:::find $H$ and $B$
:::idea First the push per metre (H), which does not ask for the material. Then the material answers with B.
:::step Change the length to metre.
$l = 60\ \text{cm} = 60 \div 100 = 0.6\ \text{m}$
:::step Find the ampere-turns. $\fx{NI}$
$NI = 300 \times 0.5 = 150\ \text{AT}$
:::step Find H. $\fx{H = NI \div l}$
$H = 150 \div 0.6$
$= 1500 \div 6$
$= 250\ \text{A/m}$
:::step Find the permeability of this iron. $\fx{\mu = \mu_0 \mu_r}$
$4\pi = 4 \times 3.1416 = 12.566$
$\mu = 12.566 \times 10^{-7} \times 2000$
$= 25\,132 \times 10^{-7}$
$= 2.5132 \times 10^{-3}\ \text{H/m}$
:::step Find B. $\fx{B = \mu H}$
$B = 2.5132 \times 10^{-3} \times 250$
$2.5132 \times 250 = 628.3$
$B = 628.3 \times 10^{-3}$
$= 0.628\ \text{T}$
:::answer $\ans{H = 250\ \text{A/m}}$ and $\ans{B \approx 0.63\ \text{T}}$
**Sense check:** with air instead of iron ($\mu_r = 1$) the same coil would give only $0.628 \div 2000 = 0.000314$ T. Iron multiplies the flux 2000 times. That is exactly why every machine has an iron core.
:::more **Order without thinking:** NI → H → B → Φ. Each step needs only one new thing: length, material, area.

**Wrong turns**
- 60 cm not changed: H = 2.5.
- Forgetting $\mu_0$: B = 500 000 T.
- Taking $\mu_r$ in the calculation of H.

**Without a calculator:** $\mu_0\approx1.257\times10^{-6}$: $1.257\times2000 = 2514$, × 250 = 628 500: → 0.63 T ✓.

**Change one thing:** double the current: H = 500: B = 1.26 T, if $\mu_r$ stays at 2000. Double again: 2.5 T? No: the iron is full at about 1.8 T, $\mu_r$ falls. So the straight-line formula has a limit: the B-H curve in the next lessons.

**Flux:** with 5 cm²: $0.628\times5\times10^{-4} = 0.31$ mWb.
:::remember **H is the cause, B the effect: B = μ₀μᵣH.**
```

```example Finding μr from a measurement
A sample of steel gives $\given{B = 1.2\ \text{T}}$ when $\given{H = 600\ \text{A/m}}$. Find its permeability and its relative permeability.
:::given $B = 1.2\ \text{T}$, $H = 600\ \text{A/m}$
:::find $\mu$ and $\mu_r$
:::idea How good is this iron compared with air? Take what it gives, divide by what air would give for the same H.
:::step Permeability is B per unit H. $\fx{\mu = B \div H}$
$\mu = 1.2 \div 600$
$= 0.002\ \text{H/m}$
:::step Compare with air. $\fx{\mu_r = \mu \div \mu_0}$
$\mu_r = 0.002 \div (12.566 \times 10^{-7})$
$= (0.002 \div 12.566) \times 10^{7}$
$0.002 \div 12.566 = 0.0001592$
$= 0.0001592 \times 10^{7}$
$= 1592$
:::answer $\ans{\mu = 2 \times 10^{-3}\ \text{H/m}}$, $\ans{\mu_r \approx 1590}$
**Sense check:** a relative permeability in the low thousands is just what transformer steel has. ✓
:::more **In one step:** air would give $4\pi\times10^{-7}\times600 = 0.00075$ T. The steel gives 1.2 T: that is 1590 times as much ✓: this sentence **is** the meaning of $\mu_r$.

**Wrong turns**
- Giving 0.002 as $\mu_r$: this is µ with a unit (H/m); $\mu_r$ is a plain number.
- $H/B$.

**Typical values**

| material | $\mu_r$ |
|---|---|
| copper, wood, air | 1 |
| nickel | some hundreds |
| cast iron | 200 to 600 |
| transformer steel | 2000 to 8000 |
| mu-metal | up to 100 000 |

**A warning:** the number holds only at this point of the curve. The same steel at 1.7 T may have only 400. So data books give a **curve**, not a number.
:::remember **μᵣ = B/(μ₀H).**
```

## Kinds of magnetic materials
<!-- gate: skip -->

All materials respond a little to a magnetic field, because every atom has electrons going round in it, and moving charges are tiny currents. How the atoms respond sorts the materials into groups:

- **Diamagnetic:** the atoms have no magnetism of their own. An applied field slightly changes the motion of their electrons, and (by Lenz's law, lesson 4) the change **opposes** the applied field. So the material carries very slightly **less** flux than air would: $\mu_r$ just below 1.
- **Paramagnetic:** each atom is a tiny magnet, but heat keeps shaking them so they point every which way. A field lines up a very few of them, which **helps** a little: $\mu_r$ just above 1.
- **Ferromagnetic:** the atomic magnets are locked together in large groups (domains, lesson 3) that line up as whole blocks. The help is enormous: $\mu_r$ in the hundreds to many thousands.

| Kind | $\mu_r$ | Susceptibility $\chi = \mu_r - 1$ | Examples |
|---|---|---|---|
| **Diamagnetic** | slightly **less** than 1 | small and **negative** | copper, silver, bismuth, water |
| **Paramagnetic** | slightly **more** than 1 | small and **positive** | aluminium, platinum, air |
| **Ferromagnetic** | very large (hundreds to many thousands) | very large and positive | iron, nickel, cobalt and their alloys |
| **Ferrimagnetic (ferrites)** | large | large and positive | ferrites (iron oxide mixed with other metal oxides) |

```definition
**Magnetic susceptibility** (symbol **χ**, read "kai") tells how much a material is magnetised by a field, compared with free space: $\chi = \mu_r - 1$, so $\mu_r = 1 + \chi$.

It is the "extra" that the material adds on top of free space: zero for vacuum, a tiny minus for diamagnetic, a tiny plus for paramagnetic, a huge plus for ferromagnetic.
```

```example From susceptibility to μr
Aluminium has a susceptibility of $\given{\chi = 2.1 \times 10^{-5}}$. Find its relative permeability. Is it worth using as a core?
:::given $\chi = 2.1 \times 10^{-5}$
:::find $\mu_r$
:::idea Susceptibility says how much **more** than air. So just add 1.
:::step Write χ as a decimal.
$2.1 \times 10^{-5} = 0.000021$
:::step Add 1. $\fx{\mu_r = 1 + \chi}$
$\mu_r = 1 + 0.000021$
$= 1.000021$
:::answer $\ans{\mu_r = 1.000021}$: aluminium is "almost air" magnetically, so it is useless as a core.
**Sense check:** χ is small and positive, so aluminium is paramagnetic, just as the table says. ✓
:::more **In words:** aluminium is 0.002% better than air. A coil with an aluminium core gives no more flux than an empty one.

**Wrong turns**
- Taking χ itself as $\mu_r$: that would be nearly no flux at all.
- Counting zeros badly: $10^{-5}$ of 2.1: four zeros after the point.

**The three families**

| | χ | $\mu_r$ | example |
|---|---|---|---|
| diamagnetic | small, minus | a little below 1 | copper, bismuth, water |
| paramagnetic | small, plus | a little above 1 | aluminium, air |
| ferromagnetic | very large | hundreds to thousands | iron, nickel, cobalt |

**Why do we still use aluminium** in rotors of induction motors? Not for the flux, but as conductor: its **resistivity** is low. Two different properties: do not mix them.
:::remember **μᵣ = 1 + χ.**
```

```remember
- **Ferromagnetic properties are found almost only in iron, nickel and cobalt** (and their alloys). These are the materials used for machine cores.
- **Curie temperature:** if a ferromagnetic material is heated above a certain temperature (about 770 °C for iron), it loses its ferromagnetism and behaves like a **paramagnetic** material.
- **Ferrites** have very high electrical **resistivity** (they are ceramics). Little current can circulate inside them, so they are used as cores at **high frequency** (SMPS transformers, radio coils), where an iron core would heat up.
- The susceptibility of diamagnetic materials is small and negative; that of paramagnetic materials is small and positive; that of free space (air, vacuum) is zero ($\mu_r = 1$ exactly).
```

## Why machine cores are made of iron
<!-- gate: skip -->

1. **Large flux from a small current.** Iron's $\mu_r$ is in the thousands, so a modest current gives a flux density of about 1 T or more. With air, the same flux would need thousands of times more ampere-turns (the example below puts numbers on it).
2. **The flux stays where we want it.** Flux prefers iron to air, so the iron core guides it from one winding to the other (in a transformer) or across the air gap (in a motor), like a pipe guiding water.
3. **Choke coils** (inductors for AC) use iron cores for the same reason: large flux densities can be produced in iron, so a large inductance is obtained in a small size.

```example How much current would air need?
A coil of $\given{500}$ turns on a ring of mean length $\given{0.4\ \text{m}}$ must produce $\given{B = 1\ \text{T}}$. Find the current needed (a) with an iron ring of $\given{\mu_r = 4000}$, (b) with a wooden ring.
:::given $N = 500$, $l = 0.4\ \text{m}$, $B = 1\ \text{T}$; $\mu_r = 4000$ or $1$
:::find the current $I$ in each case
:::idea Iron is about 4000 times more willing than wood. So wood needs 4000 times the current. That is why machines are made of iron.
:::step Permeability of the iron. $\fx{\mu = \mu_0 \mu_r}$
$\mu = 12.566 \times 10^{-7} \times 4000 = 5.026 \times 10^{-3}\ \text{H/m}$
:::step H needed with iron. $\fx{H = B \div \mu}$
$H = 1 \div (5.026 \times 10^{-3}) = 199\ \text{A/m}$
:::step Ampere-turns for the whole ring. $\fx{NI = H l}$
$H l = 199 \times 0.4 = 79.6\ \text{AT}$
:::step Current with iron.
$I = 79.6 \div 500 = 0.16\ \text{A}$
:::step H needed with wood ($\mu_r = 1$).
$H = 1 \div (12.566 \times 10^{-7}) = 7.96 \times 10^{5}\ \text{A/m}$
:::step Ampere-turns and current with wood.
$H l = 7.96 \times 10^{5} \times 0.4 = 3.18 \times 10^{5}\ \text{AT}$
$I = 3.18 \times 10^{5} \div 500 = 637\ \text{A}$
:::answer $\ans{(a)\ 0.16\ \text{A}}$; $\ans{(b)\ \text{about}\ 640\ \text{A}}$
**Sense check:** the ratio $637 \div 0.16 \approx 4000 = \mu_r$. 640 A would melt an ordinary coil: without iron, practical machines are impossible. ✓
:::more **One sum instead of two:** calculate wood first (all easy numbers), then divide by 4000 for iron.

**Wrong turns**
- Forgetting the length (0.4 m): 0.4 A.
- "Wood is an insulator, so there is no field": for flux nothing is an insulator. There is no material that stops it: only better and worse roads.

**What does this mean for machines?** The rotor must turn, so an air gap is needed; one makes it as small as possible: 0.3 mm in small motors, some mm in large ones. Nearly all ampere-turns go there.

**When is air better?** When the core would be **full**, or losses at high frequency are too large: MRI magnets (3 T, superconducting coils), coils in radio circuits. And air never saturates: L stays the same at every current.
:::remember **NI = Bl/μ.**
```

## Summary of this topic

| Quantity | Symbol | Meaning | Unit |
|---|---|---|---|
| Flux | Φ | total magnetic field through an area | weber (Wb) |
| Flux density | B | flux per m², $B = \Phi / A$ | tesla (T) = Wb/m² |
| Magnetising force | H | ampere-turns per metre of path, $H = NI/l$ | A/m (AT/m) |
| Permeability | μ | flux density per unit H, $B = \mu H$ | H/m |
| Relative permeability | μr | $\mu / \mu_0$ | no unit |
| Permeability of free space | μ0 | $4\pi \times 10^{-7}$ | H/m |
| Susceptibility | χ | $\mu_r - 1$ | no unit |

The chain to remember, with its reason at each link: **current × turns** (the push) **÷ path length** gives **H**; **× permeability** (the material) gives **B**; **× area** gives **Φ**.

## How the exam asks it

```remember
Units and $\mu_0 = 4\pi\times10^{-7}$ H/m are asked directly. Ferromagnetic: $\mu_r$ very large; paramagnetic: slightly above 1; diamagnetic: slightly below 1 (χ small and negative). cm² to m²: × $10^{-4}$.
```

```watchout
- H does **not** depend on the core material; B does. Same coil and current on wood or on iron: the same H, a very different B.
- "Diamagnetic" means $\mu_r$ just **below** 1, not zero; such a material is still almost exactly like air.
```

**Typical GATE-style question:** *"The relative permeability of a diamagnetic material is…"* Slightly **less than 1**.
