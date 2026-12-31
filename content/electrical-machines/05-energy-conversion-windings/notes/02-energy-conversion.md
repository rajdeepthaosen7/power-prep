## The one idea behind every machine

A DC motor, a transformer, an alternator and a relay look nothing alike. But every one of them converts energy the same way: through a **magnetic field** that sits between an electrical circuit and a mechanical (or another electrical) system. Energy flows in from one side, is stored for a moment in the field, and flows out the other side. The field is like the water tank between a pump and a tap: water (energy) comes in from one pipe, waits in the tank, and leaves by the other.

This topic gives the single rule behind all of them: **the force or torque always acts to increase the inductance**, that is, to make the magnetic path easier. We will not just state it. We will get it from energy, step by step, and then use it to explain relays, reluctance motors, the alignment torque of two magnets and the extra $\sin2\delta$ term of a salient-pole machine.

## The energy balance

Split any electromechanical device into three parts: the electrical side, the coupling magnetic field in the middle, and the mechanical side. Each part wastes a little: copper loss in the winding, core loss in the iron, friction and windage on the shaft. Take those losses out to the sides. What is left in the middle is a perfect, lossless field.

![Energy flows from the electrical side, through the coupling field, to the mechanical side](fig:em5-energy-flow)

```formula
$$\text{Electrical energy in} = \text{mechanical energy out} + \text{increase in stored field energy} + \text{losses}$$
For the lossless middle part, over a small time $dt$:
$$\fx{dW_e = dW_f + dW_m}$$
```

Now give each piece a formula.

- **Electrical energy in, $dW_e$.** Let $\lambda$ be the **flux linkage** of the coil (flux × turns, in weber-turns, Wb-t; for a coil with inductance $L$, $\lambda = Li$). By Faraday's law the voltage across the field part of the coil is $e = d\lambda/dt$. The energy that flows in during $dt$ is power × time: $dW_e = e\,i\,dt = \dfrac{d\lambda}{dt}\,i\,dt = i\,d\lambda$.
- **Mechanical energy out, $dW_m$.** If the moving part (a plunger, an armature) moves a small distance $dx$ under a force $F$, the work is $F\,dx$. For a rotor turning through $d\theta$ under torque $T$, it is $T\,d\theta$.
- **Field energy, $dW_f$.** Whatever is left over.

So for a moving part:

$$F\,dx = i\,d\lambda - dW_f$$

This one line is the whole of energy conversion. Everything else in this topic is reading it carefully.

## Field energy and co-energy

**Field energy.** Hold the moving part still ($dx = 0$). Then no mechanical work is done, so every joule that flows in is stored: $dW_f = i\,d\lambda$. Adding up all the small pieces as the flux linkage rises from 0 to $\lambda$:

$$W_f = \int_0^{\lambda} i\,d\lambda$$

On a graph of $\lambda$ (up) against $i$ (across), this is the area between the curve and the **λ-axis**.

**Co-energy.** The other area, between the curve and the **i-axis**, is called the **co-energy**: $W_f' = \int_0^{i}\lambda\,di$. It is not a separate store of energy; it is a handy quantity for working out forces. The two areas together fill the rectangle $\lambda \times i$.

![The λ–i graph: field energy and co-energy (a), and the work done when the gap closes at constant current (b)](fig:em5-lambda-i)

```definition
- **Field energy** $W_f = \displaystyle\int_0^{\lambda} i\,d\lambda$: area between the λ–i curve and the λ-axis (J).
- **Co-energy** $W_f' = \displaystyle\int_0^{i} \lambda\,di$: area between the λ–i curve and the i-axis (J).
- Together: $\fx{W_f + W_f' = \lambda\,i}$.
- **Linear** system ($\lambda = Li$, no saturation): the two areas are equal triangles, $W_f = W_f' = \frac12 Li^2 = \dfrac{\lambda^2}{2L}$.
- **Saturating** iron: the curve bends towards the i-axis, so **co-energy > energy**.
```

## Force from energy and co-energy

Go back to the one line, $F\,dx = i\,d\lambda - dW_f$, and imagine the part moving in two different ways.

**Way 1: a very fast move (λ stays constant).** If the part snaps shut very quickly, the flux has no time to change, so $d\lambda = 0$. No electrical energy comes in. The work must then come **out of the field's own store**:

$$F\,dx = -dW_f \quad\Rightarrow\quad F = -\frac{\partial W_f}{\partial x}\Big|_{\lambda\ \text{constant}}$$

Like a stretched spring: it does work by giving up its own stored energy.

**Way 2: a slow move (i stays constant).** If the part moves slowly, the supply holds the current steady. Use the co-energy, $W_f' = \lambda i - W_f$. A small change of it is $dW_f' = \lambda\,di + i\,d\lambda - dW_f$. With $di = 0$ this becomes $dW_f' = i\,d\lambda - dW_f$, which is exactly $F\,dx$. So

$$F = +\frac{\partial W_f'}{\partial x}\Big|_{i\ \text{constant}}$$

Picture (b) shows Way 2 for a linear coil. The gap closes, $L$ grows, and the operating point climbs straight up from **a** to **b** at the same current.
- Electrical energy in $= i(\lambda_b - \lambda_a)$: a strip between the λ-axis and the line a–b.
- Field energy goes from triangle O-a (to the λ-axis) to the bigger triangle O-b. Its rise is **half** the rectangle.
- The other half, the triangle O-a-b, is the mechanical work. It is also exactly the gain in co-energy.

This is the **half-and-half rule** for a linear system moving at constant current: half the electrical energy that comes in is stored, half is turned into work.

For a small move, both ways give the **same** force, because the force depends only on where the part is and how much current flows, not on how fast it moves.

```formula
From the field energy $W_f$ or the co-energy $W_f'$:
$$F = -\frac{\partial W_f}{\partial x}\Big|_{\lambda\ \text{constant}} = +\frac{\partial W_f'}{\partial x}\Big|_{i\ \text{constant}}$$
For rotation, replace $F$ by torque $T$ (N·m) and $x$ by angle $\theta$ (rad).
```

```example Worked example 1: where the energy goes when a plunger moves
A coil carries a steady $\given{2\ \text{A}}$. As its plunger moves in by $\given{1\ \text{cm}}$, the inductance rises from $\given{0.2\ \text{H}}$ to $\given{0.3\ \text{H}}$. Find the electrical energy in, the rise in stored energy, the work done and the average force.
:::given $i = 2$ A (constant), $L_a = 0.2$ H, $L_b = 0.3$ H, $\Delta x = 0.01$ m
:::find $\Delta W_e$, $\Delta W_f$, $W_m$, $F$
:::idea At steady current the supply pays twice: once for the work and once to fill the field. Half and half.
:::step Flux linkage before, $\fx{\lambda = Li}$
$0.2 \times 2 = 0.4$ Wb-t
:::step Flux linkage after
$0.3 \times 2 = 0.6$ Wb-t
:::step Electrical energy in, $\fx{i\,\Delta\lambda}$
$0.6 - 0.4 = 0.2$
$2 \times 0.2 = 0.4$ J
:::step Stored energy before, $\fx{\frac12 Li^2}$
$0.5 \times 0.2 \times 4 = 0.4$ J
:::step Stored energy after
$0.5 \times 0.3 \times 4 = 0.6$ J
:::step Rise in stored energy
$0.6 - 0.4 = 0.2$ J
:::step Work done = energy in − rise in store
$0.4 - 0.2 = 0.2$ J
:::step Average force = work ÷ distance
$0.2 \div 0.01 = 20$ N
:::answer $\ans{0.4\ \text{J in};\ 0.2\ \text{J stored};\ 0.2\ \text{J of work};\ F = 20\ \text{N}}$. Sense check: exactly half and half, as the half-and-half rule says ✓.
:::more **A father pays two bills with one note:** half goes to the work, half into the savings box.

**Wrong turns**
- Work = rise of stored energy, "since energy comes from the field": right in size, wrong in sign: the field's energy goes **up**, not down.
- F = 0.2/1.
- Energy in = ½.

**Second way:** F = ½i² dL/dx = ½ · 4 · 10 = 20 N ✓ (0.1 H per 0.01 m = 10 H/m).

**If instead the flux were constant** (quick movement, or coil shorted): no electrical energy comes in; the work is taken from the field: F = −dW_f/dx at constant λ. The force at the same moment is the same: it cannot know what you will do later.

**Fifty-fifty** holds only for straight (linear) iron. With saturation: areas between the curves: "co-energy" larger than energy, work = change of co-energy.

**What closes a relay so quickly?** The gap falls, L rises, the pull rises further: ends with a click. Therefore it holds with a much smaller current than it needs to pull in.
:::remember **Constant i: work = ½ of the energy taken in.**
```

## Force and torque from inductance

For a linear magnetic system, the co-energy is $W_f' = \frac12 L(x)\,i^2$, where $L$ changes with the position $x$ of the moving part. Hold $i$ constant and differentiate with respect to $x$:

$$F = \frac{\partial}{\partial x}\left(\tfrac12 L i^2\right) = \tfrac12 i^2\frac{dL}{dx}$$

Check it with Way 1. $W_f = \lambda^2/(2L)$. Holding $\lambda$ constant, $\dfrac{\partial W_f}{\partial x} = -\dfrac{\lambda^2}{2L^2}\dfrac{dL}{dx}$. So $F = +\dfrac{\lambda^2}{2L^2}\dfrac{dL}{dx}$, and since $\lambda/L = i$, this is $\frac12 i^2\,dL/dx$ again ✓.

```formula
For a linear magnetic system with inductance $L(x)$ or $L(\theta)$, both ways give the same simple result:
$$\fx{F = \frac12 i^2\frac{dL}{dx}}, \qquad \fx{T = \frac12 i^2\frac{dL}{d\theta}}$$
```

Read the formula in words: **the force or torque is in the direction that increases $L$.** A piece of iron near a coil is pulled to where the inductance is largest, which is where the flux has the easiest path (lowest reluctance). Think of flux lines as stretched rubber bands: they always try to shorten, so they drag the iron into the gap.

The current can be AC or DC: $i^2$ is never negative, so the pull is always the same way. With AC the pull pulses at twice the supply frequency, and its average uses the rms current ($\text{average of } i^2 = I_{rms}^2$). That is why an AC relay hums but still holds.

```example Worked example 2: force on a plunger
The inductance of a solenoid rises with plunger position as $\given{L = 0.2 + 2x}$ H ($x$ in metres). Find the force when the coil carries $\given{3\ \text{A}}$.
:::given $dL/dx = 2$ H/m, $i = 3$ A
:::find $F$
:::idea The plunger moves where L grows. How fast L grows tells how strong the pull is.
:::step $\fx{F = \frac12 i^2\, dL/dx}$. Square the current
$3 \times 3 = 9$
:::step Multiply
$\frac12 \times 9 \times 2 = 9$ N
:::answer $\ans{9\ \text{N}}$, pulling the plunger further in (towards higher $L$). Sense check: the answer does not depend on $x$, because $L$ rises at the same rate everywhere.
:::more **A slide with the same slope everywhere:** the push down it does not depend on where you sit.

**Wrong turns**
- L itself put in: ½ · 9 · 0.2.
- ½ lost: 18 N.
- i not squared.
- 2 mH: unit.

**ac current:** with 3 A rms the average pull is 9 N too, beating between 0 and 18 N at 100 Hz: chatter; cured by the copper shading ring.

**Direction:** always toward larger L, whichever way the current flows (i²): a solenoid never pushes.

**A real plunger:** L = N²µ₀A/(gap): dL/dx grows as 1/gap²: weak far away, violent near the end.

**Pull of a surface directly:** F = B²A/(2µ₀): at 1 T: 40 N on each cm²: 4 bar. A lifting magnet question in one line; it follows from the same energy thought.

**Change one thing:** 6 A: 36 N.
:::remember **F = ½i² dL/dx.**
```

## Reluctance torque: why a salient piece of iron turns to align

Put a bar of soft iron on a pivot between the poles of an electromagnet. The bar has no coil and no magnetism of its own. Yet when you switch on the current, it swings round and lines up with the poles. Why?

![Singly excited (one coil, iron rotor) and doubly excited (coils on both) systems](fig:em5-singly-doubly)

Let $\theta$ be the angle between the bar's long axis and the stator axis (panel a).

- At $\theta = 0$ the bar lies along the flux path. The air gaps are short, the reluctance is lowest, and the inductance is largest. Call it $L_d$ (d for **direct axis**).
- At $\theta = 90°$ the bar lies across the path. The flux must cross long air gaps, the reluctance is highest, and the inductance is smallest. Call it $L_q$ (q for **quadrature axis**).
- The bar looks exactly the same after half a turn, so $L$ repeats every 180°: it goes through **two** cycles per turn. The simplest curve that does this is a $\cos2\theta$ wave about the average:

$$L(\theta) = \frac{L_d + L_q}{2} + \frac{L_d - L_q}{2}\cos2\theta$$

Now use $T = \frac12 i^2\,dL/d\theta$. The derivative of $\cos2\theta$ is $-2\sin2\theta$:

$$T = \frac12 i^2 \times \frac{L_d - L_q}{2} \times (-2\sin2\theta) = -\frac12 i^2 (L_d - L_q)\sin2\theta$$

![Inductance and reluctance torque against rotor angle](fig:em5-reluctance)

What the result tells us:

- **Sign.** For $\theta$ between 0 and 90°, $T$ is negative: it pulls $\theta$ back towards 0. The bar turns to line up. That is "the torque acts to increase $L$".
- **Zero torque** at $\theta = 0$ (lined up, stable, like a ball at the bottom of a bowl) and at $\theta = 90°$ (across, unstable, like a ball balanced on top).
- **Largest torque** at $\theta = 45°$, where $\sin2\theta = 1$.
- **Needs saliency.** If the rotor were a round cylinder, $L_d = L_q$ and the torque is zero for every angle. A round piece of iron has no "easy direction" to turn to.

This pull is called **reluctance torque**.

```formula
$$L(\theta) = \frac{L_d + L_q}{2} + \frac{L_d - L_q}{2}\cos2\theta$$
$$\fx{T = -\frac12 i^2\,(L_d - L_q)\sin2\theta}$$
Largest at $\theta = 45°$: $T_{max} = \frac12 i^2 (L_d - L_q)$. Zero if $L_d = L_q$ (round rotor).
```

```remember
- This pull is **reluctance torque**: it needs a varying reluctance (a **salient**, non-round shape) and works even with only one winding.
- A relay, a solenoid, a lifting magnet and a **reluctance motor** all work on this alone.
- It varies as $\sin2\theta$ because a salient rotor repeats itself every 180°.
```

```example Worked example 3: reluctance torque from an inductance curve
A coil carries $\given{2\ \text{A}}$. The inductance of the magnetic system varies as $\given{L(\theta) = 0.1 + 0.05\cos2\theta}$ H. Find the torque at $\given{\theta = 45°}$.
:::given $i = 2$ A, $L = 0.1 + 0.05\cos2\theta$
:::find $T$ at $45°$
:::idea A piece of iron wants to lie where the inductance is greatest.
:::step Differentiate: $\fx{dL/d\theta = -0.1\sin2\theta}$. At $45°$, $2\theta = 90°$
$-0.1\sin90° = -0.1$ H/rad
:::step $\fx{T = \frac12 i^2\, dL/d\theta}$. Square the current
$2 \times 2 = 4$
:::step Multiply
$\frac12 \times 4 \times (-0.1) = -0.2$ N·m
:::answer $\ans{T = -0.2\ \text{N·m}}$. The minus sign means it pulls $\theta$ **back towards 0°**, where $L$ is largest. Sense check with the formula: $L_d = 0.15$, $L_q = 0.05$, $\frac12 \times 4 \times 0.1 = 0.2$ ✓.
:::more **A compass of plain iron:** no poles of its own, yet it lines up.

**Wrong turns**
- −0.05 sin 2θ: inner derivative 2 forgotten.
- 2θ put into degrees and then derivative in degrees.
- "Torque largest at 0, where L is largest": there it is zero: flat top of L.

**Positions**

| θ | L | T |
|---|---|---|
| 0° | 0.15 | 0, stable |
| 45° | 0.10 | −0.2 (largest) |
| 90° | 0.05 | 0, unstable |
| 135° | 0.10 | +0.2 |

**Twice per turn the same:** 2θ: iron does not know north from south: a period of 180° ✓.

**If it is to turn steadily** the current must run in step with it: P_s/ω: reluctance motor in clocks; speed synchronous.

**In the salient synchronous machine** this is the second term with sin 2δ: the same physics.

**Stepper motors:** switch the coils one after another, and the iron steps along.
:::remember **T = ½i² dL/dθ. Minus = back to 0°.**
```

```example Worked example 4: the largest pull of a reluctance motor
A salient iron rotor has $\given{L_d = 0.5\ \text{H}}$ and $\given{L_q = 0.2\ \text{H}}$. The stator coil carries $\given{3\ \text{A}}$ (DC, or AC of 3 A rms). Find the largest reluctance torque and the angle where it occurs.
:::given $L_d = 0.5$ H, $L_q = 0.2$ H, $i = 3$ A
:::find $T_{max}$ and its angle
:::idea The more the iron's long and short way differ, the harder the pull to line up. Strongest halfway, at 45°.
:::step Saliency difference
$0.5 - 0.2 = 0.3$ H
:::step Square the current
$3 \times 3 = 9$
:::step $\fx{T_{max} = \frac12 i^2 (L_d - L_q)}$
$0.5 \times 9 = 4.5$
$4.5 \times 0.3 = 1.35$ N·m
:::answer $\ans{T_{max} = 1.35\ \text{N·m at } \theta = 45°}$. With 3 A rms AC the **average** torque is the same 1.35 N·m, because the average of $i^2$ is $I_{rms}^2$.
:::more **A door with a spring that pulls hardest at half open.**

**Wrong turns**
- ½ · 9 · (0.5 + 0.2).
- ¼ · I_m²: with peak 4.24 A: ¼ · 18 · 0.3 = 1.35 ✓ same thing; but ½ · 18 is double.
- 90° as the best angle: that is for two coils.

**With turning rotor and ac:** the average torque at synchronous speed: ⅛ I_m²(L_d − L_q) sin 2δ: only half of the value here, since the pull changes its sign during the turn and only the part in step remains. If the question says "running at synchronous speed", use the ⅛.

**How to make it stronger?** L_d/L_q large: flux barriers cut into the rotor: ratios up to 10: modern "synchronous reluctance" motors with IE4 efficiency: no copper in the rotor, no magnets.

**Weak side:** poor power factor, about 0.7, because it magnetises only from the stator.

**Power at 1500 rpm** of this toy: 157 · 1.35 = 212 W at most.
:::remember **T_max = ½i²(L_d − L_q).**
```

## Singly and doubly excited systems

```definition
- **Singly excited system** (one winding: relay, solenoid, reluctance motor): only reluctance torque, so it **needs saliency**.
- **Doubly excited system** (two windings, one on the stator and one on the rotor: DC, synchronous and induction machines): alignment torque, plus reluctance torque if the iron is salient.
```

A singly excited system has nothing but the iron's shape to work with. Panel (b) of the picture adds a second coil on the rotor. Now the rotor is a magnet of its own, and two magnets try to line up even if the iron is perfectly round, just as two compass needles swing to point along each other.

## Two windings: alignment torque

Most real machines have two windings, one on the stator and one on the rotor, with self-inductances $L_1$, $L_2$ and mutual inductance $M$ (the flux linkage in one coil per ampere in the other). All three may change with the rotor angle $\theta$.

**The co-energy of two coils.** Build up the currents one at a time.
1. Raise $i_1$ from 0 with $i_2 = 0$: coil 1 alone stores $\frac12 L_1 i_1^2$.
2. Hold $i_1$ and raise $i_2$: coil 2 stores $\frac12 L_2 i_2^2$. But as $i_2$ rises, it induces an emf $M\,di_2/dt$ in coil 1, and the supply must keep pushing $i_1$ against it. That costs $i_1 \times M \times i_2$ more.

For a linear system the co-energy equals this stored energy:

$$W_f' = \tfrac12 L_1 i_1^2 + \tfrac12 L_2 i_2^2 + M i_1 i_2$$

Differentiate with respect to $\theta$, holding both currents constant (Way 2):

```formula
$$T = \frac12 i_1^2\frac{dL_1}{d\theta} + \frac12 i_2^2\frac{dL_2}{d\theta} + i_1 i_2\frac{dM}{d\theta}$$
- The first two terms are **reluctance torques**; they vanish if the iron is round (no saliency).
- The last term is the **alignment (mutual) torque**: two magnets trying to line up. It is the main torque in DC, synchronous and induction machines.
```

**Why the alignment torque goes as $\sin\delta$.** The two coils link the most flux when their axes line up and none when they are at right angles, and the link reverses when one is turned round. So $M = M_0\cos\delta$, where $\delta$ is the angle between the two coil axes and $M_0$ is the largest mutual inductance. Then

$$T = i_1 i_2\frac{dM}{d\delta} = -i_1 i_2 M_0\sin\delta$$

The minus sign again means "back towards line-up". In machine language each coil's current sets its own field, so the size of the torque is

```formula
$$T = k\,\phi_s\,\phi_r\sin\delta$$
$\phi_s$, $\phi_r$ = stator and rotor field fluxes; $\delta$ = angle between the stator and rotor fields; $k$ = a constant of the machine.
Largest at $\delta = 90°$; zero when the fields line up ($\delta = 0$).
```

**Salient and doubly excited together.** A salient-pole synchronous machine has both effects: the alignment part ($\sin\delta$) and the reluctance part, which repeats every 180° and so goes as $\sin2\delta$.

![Torque against load angle: alignment part, reluctance part and their sum](fig:em5-torque-angle)

This is exactly why a salient-pole synchronous machine has an extra $\sin2\delta$ term in its power equation, and a cylindrical (round-rotor) one does not. The extra term pushes the peak of the total torque to an angle **below 90°**.

```example Worked example 5: alignment torque of two coils
A stator coil carries $\given{10\ \text{A}}$ and a round rotor coil carries $\given{5\ \text{A}}$. Their mutual inductance is $\given{M = 0.08\cos\theta}$ H. Find the torque at $\given{\theta = 60°}$ and the largest torque.
:::given $i_1 = 10$ A, $i_2 = 5$ A, $M_0 = 0.08$ H, round rotor so $L_1$, $L_2$ constant
:::find $T$ at $60°$; $T_{max}$
:::idea Two coils behave like two magnets: they turn until they face the same way.
:::step Round rotor: the reluctance terms are zero. Only $\fx{T = i_1 i_2\,dM/d\theta}$ is left. Differentiate
$dM/d\theta = -0.08\sin\theta$
:::step At $60°$, $\sin60° = 0.866$
$-0.08 \times 0.866 = -0.0693$ H/rad
:::step Product of the currents
$10 \times 5 = 50$
:::step Torque
$50 \times (-0.0693) = -3.46$ N·m
:::step Largest torque at $\theta = 90°$, where $\sin\theta = 1$
$50 \times 0.08 = 4$ N·m
:::answer $\ans{T = -3.46\ \text{N·m at } 60°;\ T_{max} = 4\ \text{N·m at } 90°}$. The minus sign pulls the rotor coil back towards line-up with the stator coil.
:::more **Two magnets on a table:** they fight hardest at right angles.

**Wrong turns**
- ½ · i₁i₂: the ½ belongs to the self terms.
- cos 60° used: 2 N·m: derivative forgotten.
- 0° for the largest torque.

**With salient rotor:** T = ½i₁² dL₁/dθ + ½i₂² dL₂/dθ + i₁i₂ dM/dθ: here the first two vanish.

**All ordinary motors live from this term:** dc motor: the commutator **keeps** the angle at 90°: always best torque: T = kφI. Synchronous motor: angle δ. Induction motor: i₂ comes by induction.

**Stable place:** 0°; at 180° balance, but tipping.

**Sign:** if one current is reversed: +3.46: wants to turn to 180°.

**Moving-coil instrument:** radial field makes dM/dθ constant: T proportional to i: an even scale ✓ measurements chapter.

**With ac in both** (same frequency, phase γ): average T = I₁I₂ cos γ dM/dθ: the wattmeter!
:::remember **T = i₁i₂ dM/dθ, largest at 90°.**
```

## How steady torque is made

Two magnetic fields produce torque by trying to line up. For the torque to be **steady**, the two fields must keep a **fixed angle** $\delta$ between them, which means they must be **stationary relative to each other**.

Why? Suppose the rotor field turns a little faster than the stator field. Then $\delta$ keeps growing: 0°, 90°, 180°, 270°, 360°… and $\sin\delta$ goes positive, then negative, then positive. The torque pushes forward, then backward, and its average is **zero**. A horse that pulls the cart forward for one minute and backward for the next gets nowhere.

```remember
Every machine keeps its two fields locked together, each in its own way:
- **DC machine:** the commutator keeps the armature field fixed at **90°** to the main field (maximum torque per ampere).
- **Synchronous machine:** the rotor field turns at **synchronous speed**, exactly with the stator's rotating field (the 1.5 $F_m$ field of the previous lesson).
- **Induction machine:** rotor currents at slip frequency make a rotor field that turns at $sN_s$ relative to the rotor. The rotor itself turns at $(1-s)N_s$, so the rotor field turns at $sN_s + (1-s)N_s = N_s$ **in space**, again locked to the stator field.
If the two fields turn at different speeds, the torque averages **zero**: that is why a synchronous motor is not self-starting.
```

Here $s$ is the **slip**: how far the rotor falls behind the field, as a fraction of $N_s$ (for example $s = 0.04$ means the rotor turns 4 % slower than the field).

## Generated emf in a rotating coil

Energy conversion works both ways. The same coil that feels a torque also has an emf induced in it when it turns.

Let a coil of $N$ turns turn at angular speed $\omega$ (rad/s) in a field whose largest flux through the coil is $\phi_m$. At time $t$ the coil has turned through $\omega t$, and the flux through it is $\phi_m\cos\omega t$. So the flux linkage is $\lambda = N\phi_m\cos\omega t$, and the emf is

$$e = -\frac{d\lambda}{dt} = N\phi_m\omega\sin\omega t$$

Its peak is $N\phi_m\omega$, and its rms value is the peak ÷ $\sqrt2$: $\dfrac{2\pi f N\phi_m}{\sqrt2} = 4.44\,f\,N\phi_m$, the same 4.44 as in the previous lesson.

**In a DC machine** the commutator turns this AC into DC. The average emf follows from the flux cut. Each armature conductor cuts $P\phi$ webers per revolution and makes $N/60$ revolutions per second (here $N$ is the speed in rpm), so its average emf is $P\phi N/60$. The $Z$ armature conductors are split into $A$ parallel paths, so $Z/A$ of them are in series in each path:

$$E = \frac{P\phi N}{60} \times \frac{Z}{A} = \frac{\phi Z N P}{60A}$$

```formula
A coil of $N$ turns rotating at $\omega$ in a flux $\phi_m$ gives
$$e = N\phi_m\omega\sin\omega t, \qquad E_{rms} = 4.44 f N\phi_m$$
In a DC machine the commutator rectifies this: $\fx{E = \dfrac{\phi ZNP}{60A}}$ ($Z$ = armature conductors, $A$ = parallel paths, $N$ in rpm).
```

```example Worked example 6: emf of a DC generator
A $\given{4\text{-pole}}$, lap-wound DC generator ($\given{A = 4}$) has $\given{480}$ armature conductors and a flux of $\given{0.025\ \text{Wb}}$ per pole. Find the emf at $\given{1000\ \text{rpm}}$.
:::given $P = 4$, $A = 4$, $Z = 480$, $\phi = 0.025$ Wb, $N = 1000$ rpm
:::find $E$
:::idea The DC machine's emf again: each conductor cuts P·φ in every turn.
:::step Top of $\fx{E = \phi ZNP/(60A)}$, one product at a time
$0.025 \times 480 = 12$
$12 \times 1000 = 12\,000$
$12\,000 \times 4 = 48\,000$
:::step Bottom
$60 \times 4 = 240$
:::step Divide
$48\,000 \div 240 = 200$ V
:::answer $\ans{E = 200\ \text{V}}$. Sense check: each conductor gives $P\phi N/60 = 4 \times 0.025 \times 1000 \div 60 = 1.67$ V, and $480 \div 4 = 120$ conductors in series give $120 \times 1.67 = 200$ V ✓.
:::more **120 little cells in one row, four rows side by side.**

**Wrong turns**
- A = 2: that is wave: 400 V.
- 60 forgotten.
- T instead of Z: 240 turns.

**Wave winding with the same conductors:** 400 V, but half the current: same power: only another way to connect.

**Constant K:** E = Kφω: K = PZ/(2πA) = 76.4: φω = 0.025 · 104.7 = 2.618: 200 ✓. The same K gives torque: T = 76.4 · 0.025 · I_a = 1.91 I_a: E I_a = Tω ✓.

**Change one thing:** speed 1200: 240 V; flux 0.02: 160 V.

**Why dc?** Inside it is ac at 33.3 Hz (f = PN/120); the commutator turns it over.

**Compare with an ac winding** of the same conductors: 4.44 · f · φ · T is the same law in other clothes: all emf formulas say "flux cut per second".

**As motor:** at 200 V supply the no-load speed is just 1000 rpm.
:::remember **E = φZNP/(60A). Lap: A = P.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Energy balance (lossless): $dW_e = dW_f + dW_m$, with $dW_e = i\,d\lambda$.
- $W_f = \int i\,d\lambda$, $W_f' = \int\lambda\,di$, $W_f + W_f' = \lambda i$; equal ($\frac12 Li^2$) when linear.
- $F = -\partial W_f/\partial x$ (λ constant) $= +\partial W_f'/\partial x$ (i constant).
- $T = \frac12 i^2\,dL/d\theta$; $F = \frac12 i^2\,dL/dx$.
- Force and torque always act to **increase inductance** (reduce reluctance).
- Moving at constant current (linear): half the electrical input is stored, half becomes work.
- Reluctance torque $= -\frac12 i^2(L_d - L_q)\sin2\theta$: needs **saliency**; works with one winding (relay, reluctance motor).
- With two windings, the main torque is $i_1i_2\,dM/d\theta$ (alignment torque), varying as $\sin\delta$.
- Steady torque needs stator and rotor fields **stationary relative to each other**.
- $T = k\phi_s\phi_r\sin\delta$; salient pole adds a $\sin2\delta$ term.
```

```watchout
- In $T = \frac12 i^2\,dL/d\theta$ the angle must be in **radians** when you differentiate.
- A round (cylindrical) rotor with one winding gives **no** torque at all: no saliency, no second winding.
- With AC, use the **rms** current for the average force or torque, not the peak.
```

**Typical GATE-style question:** *"In a singly excited electromechanical system, the developed torque tends to…"* The answer is: move the rotor to the position of **maximum inductance (minimum reluctance)**.
