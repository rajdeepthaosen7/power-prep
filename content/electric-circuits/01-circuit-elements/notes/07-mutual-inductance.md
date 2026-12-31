## Mutual inductance (M): the fourth passive element

The syllabus lists "R, L, C, **M** elements". The first three are single parts with two ends. The fourth, $M$, is different: it is not a part you can hold. It is a **link between two coils** that sit close together. This lesson is a first look: what $M$ is, where it comes from, how strong it can be, how the dots on a circuit diagram tell its sign, and what happens when two coupled coils are joined in series. Chapter 9 (coupled circuits and transformers) goes much deeper.

Before you start, remember two things from the inductor lesson:

- A current $i$ in a coil of $N$ turns makes a magnetic flux $\phi$. The **flux linkage** is $\lambda = N\phi$, and for a coil in air (or iron that is not saturated) $\lambda = Li$.
- **Faraday's law:** when the flux linkage of a coil changes, a voltage $v = d\lambda/dt$ appears across it.

Mutual inductance is nothing more than these two facts applied to **two** coils at once.

## Flux that one coil makes and another coil catches

Put coil 2 near coil 1 and pass a current $i_1$ through coil 1. Coil 1 makes flux. Most of it loops back around coil 1 itself, but **part of it also passes through the turns of coil 2**. Coil 2 has no current of its own and no wire joins it to coil 1, yet it is threaded by some of coil 1's flux.

![Two coils side by side. Some of the flux made by coil 1 (green, dashed) also passes through coil 2; the rest (grey, dotted) links coil 1 only and is called leakage flux.](fig:c1-mutual-flux)

Give the pieces names:

- $\phi_{21}$ = the part of coil 1's flux that also passes through coil 2 (read "flux in 2 due to 1"). This is the **mutual flux**.
- The rest of coil 1's flux links coil 1 only. It is the **leakage flux** of coil 1.

Think of two neighbours under one big umbrella-shaped tree. The tree belongs to the first garden, but some of its shade falls over the fence into the second garden. When the tree grows or is cut, the shade in the second garden changes too, even though nothing joins the two gardens except the shade.

### From shared flux to a voltage in coil 2

Coil 2 has $N_2$ turns, and each of them is threaded by $\phi_{21}$. So the flux linkage of coil 2 caused by coil 1 is

$$\lambda_{21} = N_2\,\phi_{21}$$

Double $i_1$ and every flux made by coil 1 doubles, so $\phi_{21}$ doubles and $\lambda_{21}$ doubles. So $\lambda_{21}$ is **proportional to** $i_1$. Write the constant of proportion as $M_{21}$:

$$\lambda_{21} = M_{21}\, i_1$$

Now apply Faraday's law to coil 2. Its voltage is the rate of change of its flux linkage:

$$v_2 = \frac{d\lambda_{21}}{dt} = \frac{d(M_{21}\,i_1)}{dt} = M_{21}\,\frac{di_1}{dt}$$

The same reasoning with the roles swapped gives $v_1 = M_{12}\,di_2/dt$. It can be shown (from the energy stored in the pair, which must be the same whichever current is set up first) that $M_{12} = M_{21}$. So one number $M$ describes the link in **both** directions.

```definition
**Mutual inductance** $M$ (unit **henry**, H): the flux linkage of one coil per ampere of current in the other coil.
$$M = \frac{\lambda_{21}}{i_1} = \frac{\lambda_{12}}{i_2}$$
The same $M$ works both ways: coil 1 acting on coil 2, and coil 2 acting on coil 1.
```

```formula
$$v_2 = M\,\frac{di_1}{dt} \qquad\qquad v_1 = M\,\frac{di_2}{dt}$$
A **changing** current in one coil induces a voltage in the other coil, with no wire between them. The sign (+ or −) comes from the dots, explained below.
```

Three things follow at once, the same way they did for a single inductor:

1. **Only a changing current couples.** A steady (DC) current in coil 1 gives $di_1/dt = 0$, so $v_2 = 0$. This is why a transformer does not work on steady DC.
2. **The voltage depends on the slope** of $i_1$, not on its size.
3. When both coils carry current, each coil has **two** voltage terms: its own self-induced part and the part from the other coil:
$$v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}, \qquad v_2 = L_2\frac{di_2}{dt} \pm M\frac{di_1}{dt}$$

```example Voltage in the second coil from a ramp
:::given
Two coils have $\given{M = 0.2\ \text{H}}$. The current in coil 1 rises in a straight line from 0 to $\given{5\ \text{A}}$ in $\given{0.1\ \text{s}}$, then stays at 5 A. Coil 2 is open (no current).
:::find
The voltage across coil 2 during and after the rise.
:::idea Coil 2 feels only the **change** of the flux from coil 1. While the current climbs there is a voltage; when it stays, nothing.
:::step Slope of $i_1$ during the rise
$\dfrac{di_1}{dt} = \dfrac{5}{0.1} = 50$ A/s
:::step $v_2 = M\,di_1/dt$
$v_2 = 0.2\times50 = 10$ V
:::step After the rise, $i_1$ is flat
$v_2 = 0.2\times0 = 0$
:::answer
$\ans{10\ \text{V while } i_1 \text{ rises, 0 V after}}$. A steady 5 A in coil 1 gives nothing in coil 2, which is exactly what the formula says: only change couples.
:::more **Two neighbours:** coil 1 makes the field, coil 2 stands in it. Coil 2 does not feel how strong the field is, only whether it **changes**. So a transformer does not work on DC.

**Wrong turns**
- $v_2 = M\,i_1 = 1$ V: that is the flux linkage (1 Wb).
- 10 V also after the rise.

**Check by area:** $10\ \text{V}\times0.1\ \text{s} = 1$ V·s $= M\times5 = 1$ ✓.

**Change one thing:** the 5 A are cut off in 1 ms: $0.2\times5000 = 1000$ V in coil 2, for a moment. This is the ignition coil of a car. And with current transformers: never open the secondary.

**Which end is +?** The dots tell: current rising into the dot of coil 1: + at the dot of coil 2.
:::remember **v₂ = M · slope of i₁.**
```

```example A sine current in coil 1
:::given
$\given{i_1 = 2\sin 100t}$ A flows in coil 1. $\given{M = 50\ \text{mH}}$. Coil 2 is open.
:::find
$v_2(t)$, taking the + sign.
:::idea A sine changes all the time, so coil 2 always has a voltage, largest where the current crosses zero.
:::step Differentiate $i_1$
$\dfrac{di_1}{dt} = 2\times100\cos100t = 200\cos100t$ A/s
:::step Multiply by $M = 0.05$ H
$v_2 = 0.05\times200\cos100t$
:::step Simplify
$v_2 = 10\cos100t$ V
:::answer
$\ans{v_2 = 10\cos100t\ \text{V}}$, a sine of the same frequency, shifted by a quarter cycle. Check the size: $\omega M I_m = 100\times0.05\times2 = 10$ ✓.
:::more **The same with reactance:** $X_M = \omega M = 100\times0.05 = 5\ \Omega$; $5\times2 = 10$ V ✓.

**Wrong turns**
- $10\sin100t$: the quarter turn forgotten.
- 50 put in for M instead of 0.05: 10 000 V.
- Adding a term with $L_2$: coil 2 is open, $i_2 = 0$, so it adds nothing.

**With a load on coil 2** a current flows there, and two things happen: $v_2$ gets the term $L_2\,di_2/dt$, and coil 1 feels coil 2. That makes a transformer.

**Change one thing:** ten times the frequency: 100 V. So high frequency transformers can be small: with the same coils they give more voltage: the reason why phone chargers became so light.
:::remember **ωMI_m, a quarter turn ahead.**
```

## How strong is the coupling?

$M$ cannot be any size we like. It is limited by the two self-inductances, because a coil cannot hand over more flux than it makes. Here is the reasoning.

![Coils far apart share no flux (k close to 0); coils side by side share part of it (k between 0 and 1); coils on one iron core share almost all of it (k close to 1).](fig:c1-coupling-k)

Let coil 1 (current $i_1$) make total flux $\phi_{11}$, and let a fraction $k_1$ of it pass through coil 2. Let coil 2 (current $i_2$) make total flux $\phi_{22}$, and let a fraction $k_2$ of it pass through coil 1. Each fraction lies between 0 and 1. Write the four inductances from their meanings:

- Self-inductance of coil 1: $L_1 = \dfrac{N_1\phi_{11}}{i_1}$; of coil 2: $L_2 = \dfrac{N_2\phi_{22}}{i_2}$.
- Mutual, coil 1 on coil 2: $M = \dfrac{N_2\,k_1\phi_{11}}{i_1}$.
- Mutual, coil 2 on coil 1: $M = \dfrac{N_1\,k_2\phi_{22}}{i_2}$.

Multiply the two expressions for $M$ together and regroup:

$$M\times M = k_1k_2\cdot\frac{N_1\phi_{11}}{i_1}\cdot\frac{N_2\phi_{22}}{i_2} = k_1k_2\,L_1L_2$$

Take the square root and call $k = \sqrt{k_1k_2}$:

$$M = k\sqrt{L_1L_2}$$

Since $k_1 \le 1$ and $k_2 \le 1$, their product is at most 1, so $k$ is at most 1.

```formula
$$M = k\sqrt{L_1L_2}, \qquad 0 \le k \le 1$$
$k$ = **coefficient of coupling** = the share of flux the two coils have in common.
- $k = 0$: no shared flux, $M = 0$ (coils far apart, or at right angles).
- $k = 1$: perfect coupling, every line of flux links both coils. This gives the **largest possible** $M$: $M_{max} = \sqrt{L_1L_2}$.
```

Rearranged, the same formula finds $k$ when $M$ is known: $k = M/\sqrt{L_1L_2}$.

How close to 1 can $k$ get? Coils wound one over the other on a closed iron core (a power transformer) reach $k$ of about 0.99 or more, because iron carries flux far more easily than air and very little flux escapes. Air-cored coils placed side by side may have $k$ of 0.1 to 0.5.

```watchout
The formula has the **product** $L_1L_2$ under a square root: the geometric mean. Not the sum $L_1 + L_2$, not the difference, and not the product without the root. If $M$ in an answer comes out larger than $\sqrt{L_1L_2}$, then $k > 1$, which is impossible: go back and check.
```

```example Largest possible mutual inductance
:::given
$\given{L_1 = 16\ \text{mH}}$, $\given{L_2 = 25\ \text{mH}}$.
:::find
The largest possible $M$, and $M$ when $k = 0.6$.
:::idea If every line of one coil passed through the other, M would be the root of the product. k says which part really does.
:::step Largest $M$ needs $k = 1$
$M_{max} = \sqrt{16\times25}$
:::step Take the roots one by one
$M_{max} = 4\times5 = 20$ mH
:::step With $k = 0.6$
$M = 0.6\times20 = 12$ mH
:::answer
$\ans{M_{max} = 20\ \text{mH};\ M = 12\ \text{mH at } k = 0.6}$. Sense check: 20 mH lies between 16 and 25 mH, as a geometric mean must.
:::more **Why the root of the product?** $L_1 \sim N_1^2$, $L_2 \sim N_2^2$, but $M \sim N_1N_2$. So $M^2$ belongs to $L_1L_2$ ✓.

**Wrong turns**
- Average: $(16 + 25)/2 = 20.5$ mH: near, but wrong. The geometric mean is always a little less than the average.
- $k = 0.6$ under the root: $\sqrt{0.6}$.

**The energy view:** if M were larger than 20 mH, one could choose currents so that the stored energy is negative: impossible. So this limit is a law of nature, not of the workshop.

**Real values:** transformer with iron core: k = 0.98 to 0.998. Coils in air: 0.1 to 0.5. An induction motor lies between: the air gap costs coupling.
:::remember **M = k√(L₁L₂). Take the roots singly.**
```

```example Finding the coefficient of coupling
:::given
$\given{L_1 = 4\ \text{H}}$, $\given{L_2 = 9\ \text{H}}$, $\given{M = 3\ \text{H}}$.
:::find
$\find{k}$.
:::idea How much of the best possible coupling is there? M divided by its largest value.
:::step $k = M/\sqrt{L_1L_2}$
$k = \dfrac{3}{\sqrt{4\times9}}$
:::step Root
$\sqrt{36} = 6$
:::step Divide
$k = 3/6 = 0.5$
:::answer
$\ans{k = 0.5}$: half the possible coupling. $M = 3$ H is below $M_{max} = 6$ H, so it is possible.
:::more **In percent:** k = 0.5 means: only half of the possible linking is there; the other half of the field is **leakage**: lines that close without meeting the second coil.

**Wrong turns**
- $k = \dfrac{M}{L_1L_2} = \dfrac{3}{36}$: root forgotten.
- $k = \dfrac{3}{(4 + 9)/2}$: average.

**A quick alarm:** if a calculation gives k > 1, there is a mistake: most often H and mH mixed.

**How can k be raised?** Put the coils nearer, wind them over each other, give them an iron core. How can it be made zero? Place them at **right angles**: then no line of one passes through the other: this was used in old radios to keep coils apart.

**Leakage** in this pair: $L_1(1 - k^2) = 4\times0.75 = 3$ H seen from coil 1 with coil 2 shorted.
:::remember **k is between 0 and 1.**
```

## The dot convention

The **size** of the mutual voltage is $M\,di/dt$. Its **sign** depends on which way round each coil is wound, because that decides whether coil 1's flux enters coil 2 from the same side as coil 2's own flux or from the opposite side. A circuit diagram does not show the windings. Instead, it puts a **dot** on one end of each coil. The dots are placed so that one simple rule gives every sign.

![Left: dots at the same ends; current into the dot of coil 1 makes the dotted end of coil 2 positive. Right: the dot of coil 2 is at its other end, so the induced + moves there too.](fig:c1-dot-rule)

```remember
**Dot rule.** If current **enters** the dotted end of one coil (and is increasing), the voltage it induces in the other coil is **positive at the dotted end** of that coil.
- Current entering a dot is "matched" with + at the other dot.
- Current leaving by a dot (entering the undotted end) gives + at the **undotted** end of the other coil.
```

Why does this work? The two dotted ends are chosen so that **currents entering both dots make fluxes in the same direction** in the core. Then a current entering the dot of coil 1 acts on coil 2 just as coil 2's own current would if it entered at coil 2's dot. Coil 2's own current entering its dot makes its dotted end + (passive sign convention, $v = L\,di/dt$). So coil 1's current does the same.

A practical way to write the equations:

- Mark each coil's voltage with the passive sign convention (+ where its current enters).
- If **both** currents enter (or both leave) their dotted ends, the mutual terms are $+M\,di/dt$.
- If one enters at a dot and the other at an undotted end, the mutual terms are $-M\,di/dt$.

```example Writing the equations from the dots
:::given
Two coupled coils, $\given{L_1 = 2\ \text{H}}$, $\given{L_2 = 3\ \text{H}}$, $\given{M = 1\ \text{H}}$. $i_1$ enters the dotted end of coil 1. $i_2$ enters the **undotted** end of coil 2. Voltages are marked + where each current enters.
:::find
The equations for $v_1$ and $v_2$, and their values when $di_1/dt = 4$ A/s and $di_2/dt = 2$ A/s.
:::idea Dots tell whether the two coils help. Both currents in at dots: help, plus. One in, one out: they work against each other, minus.
:::step One current enters a dot, the other does not: mutual terms are negative
$v_1 = 2\dfrac{di_1}{dt} - 1\dfrac{di_2}{dt}$, $\quad v_2 = 3\dfrac{di_2}{dt} - 1\dfrac{di_1}{dt}$
:::step Put in the slopes for coil 1
$v_1 = 2\times4 - 1\times2 = 6$ V
:::step Put in the slopes for coil 2
$v_2 = 3\times2 - 1\times4 = 2$ V
:::answer
$\ans{v_1 = 6\ \text{V},\ v_2 = 2\ \text{V}}$. With both currents entering dots, the answers would have been $8 + 2 = 10$ V and $6 + 4 = 10$ V. The dots change the answer, so always read them first.
:::more **The dot rule in one sentence:** a rising current **into** a dot makes the **dotted** end of the other coil positive.

**Apply it here:** $i_1$ goes into the dot of coil 1: so in coil 2 the dotted end becomes +. But $v_2$ is marked + at the undotted end (where $i_2$ enters): so $-M\,di_1/dt$ ✓.

**Wrong turns**
- Turning the sign of the L terms too: self terms are always + when the current enters the + mark.
- One equation with +M, the other with −M: both always have the **same** sign.

**Quick test:** both into dots, or both out of dots: +M. Mixed: −M.

**Where you meet it:** in GATE nearly every coupled-coil question is decided by this sign. So mark dots and arrows with a coloured pen before you write anything.
:::remember **Same: +M. Different: −M.**
```

## Two coupled coils in series

Join the two coils end to end so that one current $i$ flows through both. Each coil now carries $i$, so each coil's voltage has its own self term and a mutual term driven by the **same** current $i$.

![Top: i enters both dotted ends, the fluxes add, L_eq = L1 + L2 + 2M. Bottom: i enters one dot and leaves by the other, the fluxes fight, L_eq = L1 + L2 − 2M.](fig:c1-series-aid-opp)

**Series aiding.** The current enters both coils at their dots (or leaves both at their dots). By the dot rule, every mutual term is +:

$$v = \underbrace{L_1\frac{di}{dt} + M\frac{di}{dt}}_{\text{coil 1}} + \underbrace{L_2\frac{di}{dt} + M\frac{di}{dt}}_{\text{coil 2}} = (L_1 + L_2 + 2M)\frac{di}{dt}$$

This has the form $v = L_{eq}\,di/dt$, so $L_{eq} = L_1 + L_2 + 2M$. The $M$ appears **twice**: once because coil 2 acts on coil 1, and once because coil 1 acts on coil 2.

**Series opposing.** The current enters one coil at its dot and the other at its undotted end. Both mutual terms change sign:

$$v = \left(L_1 - M\right)\frac{di}{dt} + \left(L_2 - M\right)\frac{di}{dt} = (L_1 + L_2 - 2M)\frac{di}{dt}$$

```formula
$$L_{aid} = L_1 + L_2 + 2M \qquad\qquad L_{opp} = L_1 + L_2 - 2M$$
**Aiding:** current enters both dots (or leaves both). **Opposing:** current enters one dot and leaves by the other.
```

### Measuring M with two readings

Join the coils one way and measure the total inductance; then reverse one coil and measure again. Subtract the two formulas: $L_{aid} - L_{opp} = 4M$. Add them: $L_{aid} + L_{opp} = 2(L_1 + L_2)$.

```formula
$$M = \frac{L_{aid} - L_{opp}}{4} \qquad\qquad L_1 + L_2 = \frac{L_{aid} + L_{opp}}{2}$$
The larger reading is always the aiding one.
```

Why must $L_{opp}$ never be negative? Use $M \le \sqrt{L_1L_2}$:

$$L_1 + L_2 - 2M \;\ge\; L_1 + L_2 - 2\sqrt{L_1L_2} = \left(\sqrt{L_1} - \sqrt{L_2}\right)^2 \;\ge\; 0$$

So the opposing connection can be small, but never below zero. It reaches zero only for two **equal** coils with **perfect** coupling: their fluxes cancel exactly. This is how "non-inductive" wire-wound resistors are made: the wire is folded back on itself so the two halves oppose.

```example Two readings give M
:::given
Two coils give $\given{500\ \text{mH}}$ when joined one way and $\given{300\ \text{mH}}$ when one coil is reversed.
:::find
$M$ and $L_1 + L_2$.
:::idea Turning one coil round changes +2M into −2M: the reading falls by 4M. So a quarter of the difference is M.
:::step The larger reading is aiding
$L_{aid} = 500$ mH, $L_{opp} = 300$ mH
:::step $M = (L_{aid} - L_{opp})/4$
$M = (500 - 300)/4 = 200/4 = 50$ mH
:::step $L_1 + L_2 = (L_{aid} + L_{opp})/2$
$L_1 + L_2 = 800/2 = 400$ mH
:::answer
$\ans{M = 50\ \text{mH},\ L_1 + L_2 = 400\ \text{mH}}$. Check: $400 + 100 = 500$ ✓ and $400 - 100 = 300$ ✓.
:::more **Two measurements, two unknowns:** S = $L_1 + L_2$: 500 = S + 2M, 300 = S − 2M. Add: 2S = 800. Subtract: 4M = 200 ✓.

**Wrong turns**
- Dividing by 2: M = 100: then $400 + 200 = 600$ ✗.
- Taking the average as one coil: 400 is the sum of both.

**In a laboratory:** this is how M is really measured: with an L-meter, once in this way, once with one coil turned round. It also tells the dots: the connection with the **larger** reading has the dots "in the same direction".

**What about k?** Not possible from these two readings alone: one needs $L_1$ and $L_2$ singly. If they are equal: 200 each: $k = 50/200 = 0.25$.
:::remember **M = (big − small)/4.**
```

```example From k to both series values
:::given
$\given{L_1 = 4\ \text{H}}$, $\given{L_2 = 9\ \text{H}}$, $\given{k = 0.5}$.
:::find
$M$, $L_{aid}$ and $L_{opp}$.
:::idea First M from k, then add or take away **twice** M: each coil gets it from the other.
:::step $M = k\sqrt{L_1L_2}$
$M = 0.5\times\sqrt{36} = 0.5\times6 = 3$ H
:::step Aiding
$L_{aid} = 4 + 9 + 2\times3 = 19$ H
:::step Opposing
$L_{opp} = 4 + 9 - 2\times3 = 7$ H
:::answer
$\ans{M = 3\ \text{H},\ L_{aid} = 19\ \text{H},\ L_{opp} = 7\ \text{H}}$. Check with the two-reading formula: $(19 - 7)/4 = 3$ ✓.
:::more **Why twice M?** Coil 1 gets a voltage from coil 2, and coil 2 gets one from coil 1: both $M\,di/dt$, as the current is the same: together 2M.

**Wrong turns**
- $\pm M$: 16 and 10.
- $M = k(L_1 + L_2)$: no: root of the product.

**The smallest possible value:** opposing with k = 1: $4 + 9 - 12 = 1 = (3 - 2)^2$: never negative ✓. With two **equal** coils and k = 1: zero: the fields wipe each other out: that is how a wire-wound resistor is made without inductance (bifilar winding).

**Energy with 2 A:** aiding: $\frac12\times19\times4 = 38$ J; opposing: 14 J. The field really is stronger in the first case.
:::remember **L₁ + L₂ ± 2M.**
```

```example Reading the dots on a series pair
:::given
A $\given{3\ \text{H}}$ coil and a $\given{5\ \text{H}}$ coil are in series with $\given{M = 1.5\ \text{H}}$. The current enters the 3 H coil at its dot, and enters the 5 H coil at its **undotted** end.
:::find
$L_{eq}$ between the two outer ends.
:::idea Walk along the current. Into a dot at the first coil, out of a dot at the second: they fight.
:::step Entering one dot, leaving by the other: opposing
$L_{eq} = L_1 + L_2 - 2M$
:::step Put in numbers
$L_{eq} = 3 + 5 - 2\times1.5$
:::step Simplify
$L_{eq} = 8 - 3 = 5$ H
:::answer
$\ans{L_{eq} = 5\ \text{H}}$. The two common slips: missing the dot gives 11 H (aiding); forgetting the 2 gives 6.5 H.
:::more **Walk with the current and say aloud:** "in at a dot … in at a plain end". Different: opposing. "Dot, dot" or "plain, plain": aiding. No formula, just this sentence.

**Wrong turns**
- Looking at the drawing (left or right) and not at the current.
- 11 H and 6.5 H, as said above.

**Through voltages:** $v = 3i' - 1.5i' + 5i' - 1.5i' = 5i'$ ✓: each coil loses 1.5.

**Change one thing:** turn the 5 H coil round: 11 H. The difference $11 - 5 = 6 = 4M$ ✓.

**Is M possible at all?** Largest: $\sqrt{15} = 3.87$; 1.5 is below ✓: k = 0.39.
:::remember **In at both dots or out at both: aiding.**
```

### Three or more coils in series

With three or more coupled coils carrying the same current, add every self-inductance, then add $\pm 2M$ for **every pair** of coils that are coupled. Decide each sign from that pair's dots alone: + if the current enters both dots of that pair (or leaves both), − if it enters one and leaves by the other.

```example Three coupled coils in series
:::given
Coils of $\given{1}$, $\given{2}$ and $\given{3\ \text{H}}$ in series. $\given{M_{12} = 0.5\ \text{H}}$ (aiding), $\given{M_{23} = 0.5\ \text{H}}$ (opposing), $\given{M_{13} = 0.2\ \text{H}}$ (aiding).
:::find
$L_{eq}$.
:::idea Take the coils in pairs, as people shaking hands: each pair adds or takes 2M.
:::step Add the self-inductances
$1 + 2 + 3 = 6$ H
:::step Pair 1–2 aiding, pair 2–3 opposing
$+2\times0.5 - 2\times0.5 = 0$
:::step Pair 1–3 aiding
$+2\times0.2 = +0.4$ H
:::answer
$\ans{L_{eq} = 6.4\ \text{H}}$. Three pairs, three $2M$ terms, each with its own sign.
:::more **A table keeps order:**

| pair | sense | term |
|---|---|---|
| 1, 2 | aiding | +1.0 |
| 2, 3 | opposing | −1.0 |
| 1, 3 | aiding | +0.4 |

Sum +0.4 ✓.

**Wrong turns**
- Three times M instead of 2M per pair.
- Forgetting the pair 1 and 3, because they are not neighbours in the drawing.

**How many pairs?** n coils: $\dfrac{n(n-1)}{2}$: three for 3, six for 4: like handshakes.

**A closer look:** can it be that 1 helps 2, 1 helps 3, but 2 works against 3? With all coils on **one** core: no: then the signs would fit together. With several cores or odd positions: yes; the example is for practice of the signs. In a three-phase machine the pairs are all alike: $M = -\frac12$ of the self value.
:::remember **Three coils: three pairs.**
```

## Summary of this section

| Idea | Formula / fact |
|---|---|
| Mutual voltage | $v_2 = M\,di_1/dt$, $v_1 = M\,di_2/dt$ (same $M$ both ways) |
| DC | steady current couples nothing ($di/dt = 0$) |
| Coupling | $M = k\sqrt{L_1L_2}$, $0\le k\le1$; $M_{max} = \sqrt{L_1L_2}$ |
| Dot rule | current into a dot ⇒ induced voltage + at the other dot |
| Series | $L_1 + L_2 \pm 2M$ (+ aiding, − opposing) |
| Find M | $(L_{aid} - L_{opp})/4$ |
| Many coils | add $\pm 2M$ for every coupled pair |

```remember
- $M$ is a link between two coils made by **shared flux**; it acts only while current **changes**.
- $k$ is a fraction of shared flux, so $k \le 1$ and $M \le \sqrt{L_1L_2}$ (geometric mean, not the sum).
- Read the **dots** before writing any sign. The factor is **2M** in series, never just $M$.
```

## How the exam asks it

Questions on this first look are short: find $M_{max}$ or $k$ from $M = k\sqrt{L_1L_2}$, read the dots on two coils in series, or get $M$ from two series readings. The options are built from the usual slips: the sum or product instead of the root, $M$ instead of $2M$, and aiding instead of opposing.

**Typical GATE-style question:** Two coupled coils give 10 H in series aiding and 6 H in series opposing. The mutual inductance is (A) 1 H (B) 2 H (C) 4 H (D) 8 H. Answer: (A), $(10-6)/4$.
