## The story of this chapter

Put two coils close together and they start "talking" to each other. Send a changing current through one coil, and a voltage appears across the other coil, even though no wire joins them. That is how a transformer, a phone charger, a wireless charging pad and an induction cooker all work.

The link between the two coils is **magnetic flux**. This lesson answers four questions, one by one:

1. How do we measure how strongly two coils are linked? (Mutual inductance $M$ and the coupling coefficient $k$.)
2. What voltage does one coil make in the other, and with which sign? (The dot convention.)
3. What happens when we join coupled coils in series or in parallel? (The $L_1 + L_2 \pm 2M$ results.)
4. How do we solve a circuit that contains coupled coils? (Energy, the T-equivalent and mesh analysis.)

## First, one coil alone: self-inductance

Let us recall what one coil does, because everything else is built on it.

A coil has $N$ turns of wire. A current $i$ through it makes a magnetic **flux** $\phi$ (unit: weber, Wb) through the coil. Every turn is threaded by this flux, so the total "amount of flux caught by the coil" is $N\phi$. This is called the **flux linkage** $\lambda$ (unit: weber-turn).

```definition
**Flux linkage** $\lambda = N\phi$ (Wb-turn): flux through the coil × number of turns.
**Self-inductance** $L = \dfrac{\lambda}{i} = \dfrac{N\phi}{i}$ (henry, H): flux linkage made per ampere of the coil's own current.
```

By Faraday's law, when the flux linkage changes, a voltage is induced: $v = \dfrac{d\lambda}{dt}$. Since $\lambda = Li$,

$$v = L\frac{di}{dt}.$$

So a coil reacts only to a **change** of current. A 10 mH coil whose current rises at 100 A/s has $v = 0.01 \times 100 = 1$ V across it. A steady DC current gives no voltage at all.

Think of a heavy flywheel: it does not mind spinning steadily, it only resists being speeded up or slowed down. A coil is the flywheel of electricity.

## Two coils: the flux is shared

Now put a second coil near the first. Coil 1 has $N_1$ turns and carries $i_1$. Coil 2 has $N_2$ turns and is left open, so $i_2 = 0$.

The flux made by coil 1 is $\phi_1$. Look at where it goes:

- One part, $\phi_{11}$, loops round coil 1 only and never reaches coil 2. This is the **leakage flux**.
- The other part, $\phi_{21}$, goes on through coil 2 as well. This is the **mutual flux**. (Read $\phi_{21}$ as "flux in coil **2** due to coil **1**".)

![Coil 1 carries i1. Its flux splits: the orange leakage loop goes round coil 1 only; the blue mutual loops pass through coil 1 and also through the open coil 2, where they induce v2](fig:ec9-flux-sharing)

So $\phi_1 = \phi_{11} + \phi_{21}$, just like water from a tap where part spills on the floor and part reaches the bucket.

Coil 2 catches the mutual flux in all of its $N_2$ turns, so its flux linkage is $\lambda_{21} = N_2\phi_{21}$. When $i_1$ changes, $\phi_{21}$ changes, and coil 2 gets a voltage $v_2 = \dfrac{d\lambda_{21}}{dt}$. We define a constant for this link in exactly the same way as we defined $L$:

```definition
**Mutual inductance** of coil 2 with respect to coil 1:
$$M_{21} = \frac{N_2\,\phi_{21}}{i_1} \quad\text{(henry)}$$
= flux linkage made **in coil 2** per ampere **in coil 1**. Then the voltage induced in coil 2 is
$$v_2 = M_{21}\frac{di_1}{dt}.$$
```

In the same way, a current $i_2$ in coil 2 sends some flux $\phi_{12}$ through coil 1, and $M_{12} = N_1\phi_{12}/i_2$.

A surprising fact: **$M_{12} = M_{21}$ always**, even if the coils are of very different sizes. We will prove it from energy later in this lesson. So we simply write $M$.

```example Mutual inductance from flux
:::given Coil 2 has $\given{N_2 = 200}$ turns. A current $\given{i_1 = 2\ \text{A}}$ in coil 1 sends $\given{\phi_{21} = 0.5\ \text{mWb}}$ through coil 2. Coil 1's total flux is $\given{\phi_1 = 0.8\ \text{mWb}}$.
:::find $\find{M}$, and the fraction of coil 1's flux that reaches coil 2
:::idea M tells how much flux linkage coil 2 gets for each ampere in coil 1. Count: turns × flux that really arrives ÷ current.
:::step Flux linkage of coil 2: $\lambda_{21} = N_2\phi_{21}$
$200 \times 0.5\times10^{-3} = 0.1$ Wb-turn
:::step $M = \lambda_{21}/i_1$
$0.1 / 2 = 0.05$ H
:::step Fraction reaching coil 2: $\phi_{21}/\phi_1$
$0.5/0.8 = 0.625$
:::answer $\ans{M = 50\ \text{mH}}$; 62.5 % of coil 1's flux reaches coil 2. Sense check: if coil 1's current changes at 10 A/s, coil 2 gets $0.05 \times 10 = 0.5$ V without any wire joining them.
:::more **A singer and a listener next door:** M says how much of the song is heard for each breath.

**Wrong turns**
- φ₁ = 0.8 mWb used: M = 80 mH: only the flux that **arrives** counts.
- N₁ in place of N₂.
- 0.625 given as k: it is only the share from coil 1's side (k₁).

**k is the mean of two shares:** k = √(k₁k₂), where k₂ is the share of coil 2's flux that reaches coil 1. For coils of similar shape both are equal, then k = 0.625.

**The same M from the other side:** M₁₂ = M₂₁, always, even when a small coil sits inside a large one. So choose the direction in which the flux is easy: current in the long coil, flux through the short one.

**Change one thing**
- N₂ doubled: M doubled.
- Current doubled: flux doubled, M the same: M belongs to the shape, not to the current.
- Iron core in place of air: M hundreds of times larger, until it saturates.

**Where it is met:** a phone on its charging plate: two flat coils, k about 0.5; a transformer: k = 0.98 and more.
:::remember **M = N₂φ₂₁/i₁.**
```

## How tight is the link: the coupling coefficient k

Two coils on one iron core share almost all their flux. Two coils far apart in air share very little. We want one number, between 0 and 1, that says how tight the link is.

Let $k_1 = \phi_{21}/\phi_1$ be the fraction of coil 1's flux that reaches coil 2, and $k_2 = \phi_{12}/\phi_2$ the fraction of coil 2's flux that reaches coil 1. A part can never be bigger than the whole, so $k_1 \le 1$ and $k_2 \le 1$.

Now multiply the two mutual inductances. Step by step:

1. $M_{21} = \dfrac{N_2\phi_{21}}{i_1} = \dfrac{N_2 k_1\phi_1}{i_1}$ and $M_{12} = \dfrac{N_1\phi_{12}}{i_2} = \dfrac{N_1 k_2\phi_2}{i_2}$.
2. Multiply: $M_{21}M_{12} = k_1k_2\cdot\dfrac{N_1\phi_1}{i_1}\cdot\dfrac{N_2\phi_2}{i_2}$.
3. But $\dfrac{N_1\phi_1}{i_1} = L_1$ and $\dfrac{N_2\phi_2}{i_2} = L_2$. And $M_{21}M_{12} = M^2$. So $M^2 = k_1k_2L_1L_2$.
4. Take the square root and call $k = \sqrt{k_1k_2}$:

```formula
$$M = k\sqrt{L_1L_2}, \qquad k = \frac{M}{\sqrt{L_1L_2}}, \qquad 0 \le k \le 1$$
$k$ = **coefficient of coupling** (the fraction of flux that links both coils). Since $k \le 1$: $\;M \le \sqrt{L_1L_2}$.
```

$k$ is at most 1 because each of $k_1$, $k_2$ is a fraction of a whole. ($k = 1$ means no leakage at all.) A second, deeper proof from energy comes later.

```remember
- $k = 1$: **perfect coupling**, every line of flux links both coils (the ideal transformer of lesson 2).
- $k$ above about 0.5: **tightly coupled**. Iron-cored power transformers: $k \approx 0.95$ to $0.99+$.
- $k$ below about 0.5: **loosely coupled**. Air-cored coils: $k$ is much less than 1.
- $k = 0$: no coupling (coils far apart, or at right angles to each other).
```

```example M from k (the classic one-mark question)
:::given $\given{L_1 = 4\ \text{mH}},\ \given{L_2 = 9\ \text{mH}},\ \given{k = 0.5}$
:::find $\find{M}$
:::idea The most possible is the root of the product. k is the part that is really shared.
:::step $L_1L_2$
$4 \times 9 = 36\ \text{mH}^2$
:::step $\sqrt{L_1L_2}$
$\sqrt{36} = 6$ mH
:::step $M = k\sqrt{L_1L_2}$
$0.5 \times 6 = 3$ mH
:::answer $\ans{M = 3\ \text{mH}}$. Sense check: $M$ is less than $\sqrt{L_1L_2} = 6$ mH, as it must be.
:::more **Two friends can share at most what both have.**

**Wrong turns**
- 0.5 · 36 = 18: root forgotten.
- 0.5 · (4 + 9)/2 = 3.25: ordinary mean instead of the root of the product.
- 12: divided by k.

**Pick numbers that are squares:** 4 and 9, 1 and 4, 2 and 8 (4): GATE and APSC do so nearly always. If the root is ugly, read the data again.

**Why the root?** L₁ ~ N₁², L₂ ~ N₂², M ~ N₁N₂: so M² = L₁L₂ for full coupling ✓.

**Table for this pair**

| k | M | aiding | opposing |
|---|---|---|---|
| 0 | 0 | 13 | 13 |
| 0.5 | 3 | 19 | 7 |
| 1 | 6 | 25 | 1 |

At k = 1 opposing: (3 − 2)² = 1: √L₁ and √L₂ subtract: not zero, since the coils are unequal ✓. With equal coils it would be exactly 0: a coil wound "forth and back": used for wire resistors without inductance.
:::remember **M = k√(L₁L₂).**
```

```example k from measured values
:::given $\given{L_1 = 0.2\ \text{H}},\ \given{L_2 = 0.8\ \text{H}},\ \given{M = 0.3\ \text{H}}$
:::find $\find{k}$
:::idea Turn the same formula round: M over the best possible M.
:::step $L_1L_2$
$0.2 \times 0.8 = 0.16$
:::step Square root
$\sqrt{0.16} = 0.4$ H
:::step $k = M/\sqrt{L_1L_2}$
$0.3/0.4 = 0.75$
:::answer $\ans{k = 0.75}$, a tightly coupled pair. If someone claimed $M = 0.5$ H for these coils, you would know at once it is impossible ($0.5 > 0.4$).
:::more **What part of the possible friendship is really there?**

**Wrong turns**
- 0.3/0.16 = 1.9: no root: above 1: an alarm.
- 0.3/0.5 = 0.6: mean of the L's.
- 0.09/0.16 = 0.5625: that is k².

**What is k² good for?** It appears in all energy and short-circuit questions: L seen with a shorted secondary = L₁(1 − k²) = 0.2 · 0.4375 = 87.5 mH. So k can be **measured** with one meter: open: L₁; shorted: L₁(1 − k²).

**Leakage part:** 1 − k² = 44%.

**Which k where?**

| | k |
|---|---|
| radio IF coils | 0.01 to 0.05 |
| wireless charger | 0.3 to 0.6 |
| air coils side by side | 0.1 to 0.3 |
| power transformer | 0.98 to 0.998 |

**Impossible data:** M > √(L₁L₂) would give a negative stored energy for some currents: a machine that makes energy from nothing ✓ that is the proof of k ≤ 1.
:::remember **k > 1: impossible, check the numbers.**
```

## The two voltage equations

Now let both coils carry current. Coil 1 has its own flux (from $i_1$) and also receives flux from coil 2 (from $i_2$). So its voltage has two parts: a **self** part and a **mutual** part.

$$v_1 = L_1\frac{di_1}{dt} \pm M\frac{di_2}{dt}, \qquad v_2 = L_2\frac{di_2}{dt} \pm M\frac{di_1}{dt}$$

The mutual part is **+** when the flux from the other coil **helps** this coil's own flux (they point the same way through the coil), and **−** when it **fights** it. In AC steady state (phasors, $\frac{d}{dt} \to j\omega$):

$$V_1 = j\omega L_1 I_1 \pm j\omega M I_2, \qquad V_2 = j\omega L_2 I_2 \pm j\omega M I_1$$

$\omega M$ is called the **mutual reactance** (ohms), just as $\omega L$ is the self-reactance.

So everything depends on one question: **do the two fluxes help or fight?** That depends on how each coil is wound round the core. A circuit diagram does not show the core or the winding direction. We need a short mark that carries this information. That mark is the **dot**.

## The dot convention

### What a dot means

One end of each coil gets a dot. The dots are placed so that:

```definition
**Dot convention:** currents **entering** the dotted ends of both coils make fluxes that **add** (help each other) in the core.
Equivalent statement: a current entering the dotted end of one coil induces a voltage in the other coil that is **positive at its dotted end**.
```

The two statements say the same thing. "Dotted ends go positive together": when the flux in the core increases, both dotted ends rise in voltage at the same moment, like two children on the same side of a seesaw who always go up together.

### How to find the dots from the winding

Suppose you are given a drawing of the core and the windings. Use the **right-hand grip rule**: curl the fingers of your right hand along the current in the turns; your thumb points along the flux.

1. Pick one end of coil 1 (say A) and put a dot on it.
2. Imagine current entering A. Use the grip rule to find the direction of the flux it makes in the core. Follow that flux round the core.
3. Now look at coil 2. Find which of its ends current must enter to make flux in the **same** direction round the core. Put the second dot there.

![Finding the dots. In (a) coil 2 is wound like coil 1, but since the flux goes up the left limb and down the right limb, the second dot lands on the bottom end D. In (b) coil 2 is wound the other way and the dot is on the top end C](fig:ec9-dot-winding)

Notice the trap in picture (a). Both coils look wound "the same way", yet the dots are at opposite ends (A at the top, D at the bottom). The reason is that the flux goes **up** one limb and **down** the other, because it travels round the core in a loop. Always follow the flux round the core; never judge by looks.

**Dots from a test (when you cannot see the winding).** Connect a battery through a switch to coil 1, with the + side of the battery on end A. Put a DC voltmeter across coil 2. At the moment the switch closes, $i_1$ rises into A. The end of coil 2 that kicks **positive** is A's partner, so it gets the dot.

### The sign rule for writing equations

For each coil we take the voltage $v$ with **+ at the end where its current enters** (the usual passive sign convention, as for a resistor). Then:

```remember
- Current **entering** the dotted end of one coil makes a mutual voltage that is **positive at the dotted end** of the other coil.
- Both currents enter dots, or both leave dots → mutual term is **+M** (same sign as the self term).
- One current enters a dot and the other leaves a dot (enters the undotted end) → mutual term is **−M**.
```

![The sign rule. (a) Both currents enter dotted ends: the mutual terms are +M. (b) The dot of coil 2 is at the bottom, so i2 enters the undotted end: the mutual terms are −M](fig:ec9-sign-rule)

**Why the rule works.** If both currents enter dots, their fluxes add (that is what the dots mean). More flux through coil 1 means more flux linkage, so coil 1's voltage gets an **extra** $M\,di_2/dt$. If one current enters at the undotted end, its flux opposes, the flux linkage of coil 1 is **reduced**, and the term is subtracted.

**Important:** coil 2 can have a voltage even when its own current is zero. With coil 2 open, $i_2 = 0$, so $v_2 = \pm M\,di_1/dt$ only. That is how you measure $M$ in a laboratory, and how a transformer gives an output with nothing connected.

```example Voltage on an open coil
:::given $\given{M = 0.1\ \text{H}}$. $\given{i_1 = 2\sin 100t}$ A enters the dotted end of coil 1. Coil 2 is open.
:::find $\find{v_2}$, taken + at the dotted end of coil 2
:::idea Coil 2 carries no current, so it has only what comes over from coil 1: M times the change there.
:::step Coil 2 is open, so its self term is zero
$v_2 = M\,\dfrac{di_1}{dt}$ (+ sign: $i_1$ enters the dot, so the dotted end of coil 2 is positive)
:::step Differentiate $i_1$
$\dfrac{di_1}{dt} = 2 \times 100\cos 100t = 200\cos 100t$ A/s
:::step Multiply by $M$
$v_2 = 0.1 \times 200\cos 100t = 20\cos 100t$ V
:::answer $\ans{v_2 = 20\cos 100t\ \text{V}}$. Check with phasors: $\omega M = 100 \times 0.1 = 10\ \Omega$; $|V_2| = \omega M|I_1| = 10 \times 2 = 20$ V ✓. The voltage leads the current by 90°, as for any inductive voltage.
:::more **A tap on one drum makes the other sound,** though nobody touches it.

**Wrong turns**
- 20 sin 100t: not differentiated.
- 0.2 sin: M · i.
- L₂ di₂/dt searched for: coil 2 carries nothing.
- Minus sign: only if v₂ is measured + at the undotted end.

**The sign in one picture:** both dots have the same polarity at each moment, when only one coil is driven ✓.

**Coil 1's own voltage** is L₁ · 200 cos 100t: with L₁ = 0.4 H: 80 V: ratio v₂/v₁ = M/L₁ = ¼: only for full coupling is this N₂/N₁.

**At t = 0:** the current is zero, but its change is greatest: 20 V. At the peak of the current: 0 V.

**With dc:** nothing: except at switching on and off: this is how a car's ignition coil makes 20 kV from 12 V.

**How are dots found in the lab?** Battery on coil 1, a dc voltmeter on coil 2: at switching on it kicks positive if its + lies at the dot.
:::remember **Current into the dot: plus at the other dot.**
```

## Coupled coils in series

Join the two coils one after the other, so the **same current $i$** flows through both. There are two ways to join them.

**Series aiding:** the current enters both dotted ends.

1. Coil 1: self part $L_1\,di/dt$. The current in coil 2 also enters a dot, so the mutual part is $+M\,di/dt$. So $v_1 = (L_1 + M)\,di/dt$.
2. Coil 2: in the same way, $v_2 = (L_2 + M)\,di/dt$.
3. Total: $v = v_1 + v_2 = (L_1 + L_2 + 2M)\,di/dt$.

**Series opposing:** the current enters the dot of one coil and leaves by the dot of the other. Every mutual term changes sign, so $v = (L_1 + L_2 - 2M)\,di/dt$.

Why **2M** and not just $M$? Because the link works **both ways**: coil 1 gets $M$ from coil 2, and coil 2 gets $M$ from coil 1. Two links, two $M$s.

![Series aiding (current enters both dots: the fluxes add) and series opposing (enters one dot, leaves the other: the fluxes oppose)](fig:ec9-dots)

```formula
Series **aiding** (current enters both dots): $\;L_{aid} = L_1 + L_2 + 2M$
Series **opposing**: $\;L_{opp} = L_1 + L_2 - 2M$
Subtract the two: $L_{aid} - L_{opp} = 4M$, so
$$M = \frac{L_{aid} - L_{opp}}{4}$$
Add the two: $L_{aid} + L_{opp} = 2(L_1 + L_2)$.
```

This gives the standard way to **measure $M$**: measure the total inductance with the coils joined one way, then reverse the connections of one coil and measure again.

Can $L_{opp}$ ever be negative? No. Using $M \le \sqrt{L_1L_2}$: $L_1 + L_2 - 2M \ge L_1 + L_2 - 2\sqrt{L_1L_2} = (\sqrt{L_1} - \sqrt{L_2})^2 \ge 0$. A real pair of coils always has a positive total inductance.

```example Measuring M (GATE 2014)
:::given Two identical coupled coils in series measure $\given{380\ \mu\text{H}}$ one way and $\given{240\ \mu\text{H}}$ the other way.
:::find $\find{M}$, and $k$
:::idea One way M helps (+2M), the other way it hinders (−2M). The gap between the two readings is 4M.
:::step The bigger value is the aiding connection; the difference is $4M$
$380 - 240 = 140\ \mu$H
:::step $M = 140/4$
$35\ \mu$H
:::step Sum $= 2(L_1 + L_2)$
$380 + 240 = 620$, so $L_1 + L_2 = 310\ \mu$H
:::step Identical coils, so each coil
$L = 310/2 = 155\ \mu$H
:::step $k = M/\sqrt{L_1L_2} = M/L$ (equal coils)
$35/155 = 0.23$
:::answer $\ans{M = 35\ \mu\text{H}}$, $k \approx 0.23$ (loosely coupled). Trap: dividing the difference by 2 gives 70 µH, which is wrong.
:::more **Two men in one boat:** once they row together, once against each other: the difference shows the strength of the second one, fourfold.

**Wrong turns**
- 70: ÷ 2.
- 140.
- L = 310: sum of both coils.
- k = 35/310.

**In formulas:** (L₁ + L₂ + 2M) − (L₁ + L₂ − 2M) = 4M ✓: each connection contains M twice, since each coil feels the other.

**For three figures out of two readings** the word "identical" is needed; without it only L₁ + L₂ is known.

**Which connection is which?** The larger one is aiding: current enters both dots.

**Smallest possible reading:** never negative: 240 > 0 ✓: gives M ≤ (L₁ + L₂)/2.

**In the lab** this is the standard method: an LCR meter, two readings, one minute. The coils must not be moved between the readings: M depends on the distance.

**With reactances:** at 50 Hz: X = 0.119 and 0.075 Ω: difference ÷ 4ω.
:::remember **M = difference ÷ 4.**
```

```example Both connections from k
:::given $\given{L_1 = 6\ \text{mH}},\ \given{L_2 = 4\ \text{mH}},\ \given{k = 0.5}$
:::find $\find{L_{aid}}$ and $\find{L_{opp}}$
:::idea First M from k, then add or subtract it twice.
:::step $\sqrt{L_1L_2}$
$\sqrt{24} = 4.90$ mH
:::step $M = k\sqrt{L_1L_2}$
$0.5 \times 4.90 = 2.45$ mH
:::step $2M$
$2 \times 2.45 = 4.90$ mH
:::step $L_{aid} = L_1 + L_2 + 2M$
$6 + 4 + 4.90 = 14.9$ mH
:::step $L_{opp} = L_1 + L_2 - 2M$
$6 + 4 - 4.90 = 5.10$ mH
:::answer $\ans{L_{aid} = 14.9\ \text{mH},\ L_{opp} = 5.1\ \text{mH}}$. Check: $(14.9 - 5.1)/4 = 2.45$ mH $= M$ ✓.
:::more **The same pair, once as friends and once as rivals.**

**Wrong turns**
- M added once: 12.45.
- k · (6 + 4)/2 = 2.5: near, but by luck.
- 5.1 rejected "since smaller than one coil": allowed.

**Can the opposing value fall below the smaller coil?** Yes, here 5.10 > 4; for k = 0.9: M = 4.41: 1.18 mH ✓.

**Energy at 2 A:** aiding ½ · 14.9 · 4 = 29.8 mJ; opposing 10.2.

**An old use, the variometer:** one coil turned inside the other: k goes from +0.5 to −0.5, L smoothly from 14.9 to 5.1 mH: tuning without a variable capacitor.

**With three coils** in one line: L = ΣL ± 2ΣM for each pair ✓: three pairs: a frequent MSQ: draw a table of the pairs and write + if both currents enter the dots (or both leave), else −.

**Check by the mean:** (14.9 + 5.1)/2 = 10 = L₁ + L₂ ✓.
:::remember **Check: (aid − opp)/4 = M.**
```

## Coupled coils in parallel

Now join the two coils side by side. The **same voltage $v$** is across both, and the total current splits: $i = i_1 + i_2$.

![Coupled coils in parallel: aiding (dots at the same end) and opposing (dots at opposite ends)](fig:ec9-parallel)

**Parallel aiding** (both dots at the top, both currents enter the dots):

1. Coil 1: $\;v = L_1\dfrac{di_1}{dt} + M\dfrac{di_2}{dt}$
2. Coil 2: $\;v = M\dfrac{di_1}{dt} + L_2\dfrac{di_2}{dt}$
3. These are two equations in two unknowns, $\dfrac{di_1}{dt}$ and $\dfrac{di_2}{dt}$. Solve them (multiply (1) by $L_2$, (2) by $M$, and subtract):
$$\frac{di_1}{dt} = \frac{(L_2 - M)\,v}{L_1L_2 - M^2}, \qquad \frac{di_2}{dt} = \frac{(L_1 - M)\,v}{L_1L_2 - M^2}$$
4. Add them to get the total: $\;\dfrac{di}{dt} = \dfrac{(L_1 + L_2 - 2M)\,v}{L_1L_2 - M^2}$
5. The equivalent inductance is $L = v \big/ \dfrac{di}{dt}$. Flip the fraction.

**Parallel opposing** (dots at opposite ends): every $M$ becomes $-M$. $M^2$ does not change, and $-2M$ becomes $+2M$.

```formula
Parallel **aiding**: $\;L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 - 2M}$
Parallel **opposing**: $\;L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 + 2M}$
```

**Check the formula with special cases** (a good habit in the exam):
- $M = 0$ (no coupling): $L = \dfrac{L_1L_2}{L_1 + L_2}$, the ordinary "product over sum" for two inductors in parallel ✓.
- Two identical coils, $L_1 = L_2 = L_0$, aiding: $L = \dfrac{L_0^2 - M^2}{2(L_0 - M)} = \dfrac{(L_0 - M)(L_0 + M)}{2(L_0 - M)} = \dfrac{L_0 + M}{2}$. With $M = 0$ this is $L_0/2$ ✓. With perfect coupling ($M = L_0$) it is $L_0$: two identical, perfectly coupled coils side by side behave like one coil made of thicker wire. Makes sense.
- Identical coils, opposing: $L = \dfrac{L_0 - M}{2}$.

```example Parallel coils
:::given $\given{L_1 = 6\ \text{mH}},\ \given{L_2 = 4\ \text{mH}},\ \given{M = 2\ \text{mH}}$
:::find $\find{L}$ for parallel aiding and parallel opposing
:::idea Side by side each coil also feels the other's current. If they help, each opposes change more, so the total is larger.
:::step Top: $L_1L_2 - M^2$
$6\times4 - 2\times2 = 24 - 4 = 20\ \text{mH}^2$
:::step Bottom, aiding: $L_1 + L_2 - 2M$
$6 + 4 - 4 = 6$ mH
:::step $L_{aiding}$
$20/6 = 3.33$ mH
:::step Bottom, opposing: $L_1 + L_2 + 2M$
$6 + 4 + 4 = 14$ mH
:::step $L_{opposing}$
$20/14 = 1.43$ mH
:::answer $\ans{3.33\ \text{mH (aiding)},\ 1.43\ \text{mH (opposing)}}$. Compare with no coupling: $24/10 = 2.4$ mH. Aiding raises it, opposing lowers it, just as in series ✓.
:::more **Two doors side by side whose hinges are connected:** pushing one also moves the other.

**Wrong turns**
- 24/10 only.
- Signs in the bottom exchanged: −2M belongs to **aiding** here: in series it was +2M. Easy to mix.
- Top without −M².

**Limit check:** two equal coils with k = 1 aiding: L₁ = L₂ = M: 0/0: think: it is just one coil with thicker wire: L ✓. Opposing: 0 ✓.

**Derivation in two lines:** V = L₁a + Mb = Ma + L₂b (a, b = the rates of change): solve: a + b = V(L₁ + L₂ − 2M)/(L₁L₂ − M²) ✓.

**With the T picture:** (4 ∥ 2) + 2 = 1.333 + 2 = 3.333 ✓ (L₁ − M = 4, L₂ − M = 2, M = 2): no formula necessary.

**How are the currents shared?** Inversely to L − M: 2 mH arm takes twice: 1 : 2.

**In transformers in parallel** with wrong dots: the denominator story in practice: a huge circulating current: always check polarity before connecting.
:::remember **(L₁L₂ − M²)/(L₁ + L₂ ∓ 2M).**
```

## Energy stored in coupled coils

A single coil carrying current $I$ stores $W = \frac12LI^2$ in its magnetic field. What do two coupled coils store? Let us **build up the currents in two stages** and add the energy we put in at each stage. (Energy put in = $\int v\,i\,dt$.)

**Stage 1.** Raise $i_1$ from 0 to $I_1$, keeping $i_2 = 0$.
- Coil 1 takes $\frac12L_1I_1^2$ (just as a single coil).
- Coil 2 gets a mutual voltage, but its current is zero, so power into it is $v_2 \times 0 = 0$. No energy.

**Stage 2.** Hold $i_1 = I_1$ steady and raise $i_2$ from 0 to $I_2$ (both entering dots).
- Coil 2 takes $\frac12L_2I_2^2$.
- Coil 1: its current is steady, so no self voltage. But now it has a mutual voltage $M_{12}\,di_2/dt$, and it carries $I_1$. So it takes power $I_1 \cdot M_{12}\dfrac{di_2}{dt}$. Over the whole stage this adds up to $\displaystyle\int_0^{I_2} M_{12}I_1\,di_2 = M_{12}I_1I_2$.

Total: $W = \frac12L_1I_1^2 + \frac12L_2I_2^2 + M_{12}I_1I_2$.

**Proof that $M_{12} = M_{21}$.** Do it in the other order (first $i_2$, then $i_1$). The same steps give $W = \frac12L_1I_1^2 + \frac12L_2I_2^2 + M_{21}I_1I_2$. But the stored energy depends only on the final state of the magnetic field (the final currents), not on the order in which we got there, just as the water in a tank depends only on its level, not on which tap filled it first. So the two totals are equal, and $M_{12} = M_{21} = M$.

If one current enters a dotted end and the other enters an undotted end, the fluxes oppose and the mutual energy is subtracted.

```formula
$$W = \frac12L_1i_1^2 + \frac12L_2i_2^2 \pm M\,i_1i_2$$
+ when both currents enter (or both leave) the dots; − otherwise.
Since $W$ can never be negative, $M \le \sqrt{L_1L_2}$, that is $k \le 1$.
```

### Why k can never exceed 1: the energy proof

Coils are passive: they can only give back energy they were given. So $W \ge 0$ for **every** pair of currents. Take the worst case, the minus sign:

$$W = \frac12L_1i_1^2 + \frac12L_2i_2^2 - M\,i_1i_2$$

Add and subtract $\sqrt{L_1L_2}\,i_1i_2$ to make a perfect square:

$$W = \frac12\left(\sqrt{L_1}\,i_1 - \sqrt{L_2}\,i_2\right)^2 + \left(\sqrt{L_1L_2} - M\right)i_1i_2$$

(Check: the square opens up to $\frac12L_1i_1^2 + \frac12L_2i_2^2 - \sqrt{L_1L_2}\,i_1i_2$, and the second term adds back $\sqrt{L_1L_2}\,i_1i_2 - Mi_1i_2$. ✓)

Now choose the currents so that the square is zero: $\sqrt{L_1}\,i_1 = \sqrt{L_2}\,i_2$, both positive. Then only the second term is left, and $i_1i_2$ is positive. For $W \ge 0$ we need

$$\sqrt{L_1L_2} - M \ge 0 \quad\Rightarrow\quad M \le \sqrt{L_1L_2} \quad\Rightarrow\quad k \le 1.$$

If $M$ were bigger than $\sqrt{L_1L_2}$, we could pick currents that make the stored energy negative: the coils would hand out energy that nobody put in. That is impossible, so $k \le 1$ always. This is why the GATE answer to "M satisfies…" is $M \le \sqrt{L_1L_2}$.

```example Stored energy
:::given $\given{L_1 = 0.4\ \text{H}},\ \given{L_2 = 0.9\ \text{H}},\ \given{M = 0.3\ \text{H}}$; $\given{i_1 = 5\ \text{A}}$, $\given{i_2 = 2\ \text{A}}$
:::find $\find{W}$ when both currents enter the dots, and when one enters the undotted end
:::idea Each coil stores its own energy, and together they store M·i₁·i₂ more or less, as their fluxes help or fight.
:::step $\frac12L_1i_1^2$
$0.5 \times 0.4 \times 25 = 5$ J
:::step $\frac12L_2i_2^2$
$0.5 \times 0.9 \times 4 = 1.8$ J
:::step $M\,i_1i_2$
$0.3 \times 5 \times 2 = 3$ J
:::step Aiding: add all three
$5 + 1.8 + 3 = 9.8$ J
:::step Opposing: subtract the mutual part
$5 + 1.8 - 3 = 3.8$ J
:::answer $\ans{9.8\ \text{J aiding},\ 3.8\ \text{J opposing}}$. Check $k$: $\sqrt{0.4\times0.9} = \sqrt{0.36} = 0.6$, so $k = 0.3/0.6 = 0.5 \le 1$, and the opposing energy stays positive ✓.
:::more **A common savings account:** besides the two own amounts there is one that belongs to both.

**Wrong turns**
- ½M i₁i₂: the ½ is wrong here: M appears twice in building up, ½ + ½.
- ½ · (total L) · (total i)²: currents of different coils do not add.
- 3 J counted for each coil.

**Why no ½?** Bring up i₁ first: 5 J. Then i₂: 1.8 J for itself, and while it grows it induces M di₂/dt in coil 1, where the full 5 A already flow: M i₁i₂ ✓.

**Smallest energy:** for given i₁ choose i₂ = −M i₁/L₂ = −1.67 A: 5 − 1.25 = 3.75 J = ½L₁(1 − k²)i₁² ✓: the shorted-secondary value again.

**Never negative** as long as k ≤ 1 ✓.

**Force between the coils:** F = i₁i₂ dM/dx: coils with aiding fluxes pull each other: that is the electrodynamic instrument and the maglev train.

**Units:** H · A² = J ✓.
:::remember **½L₁i₁² + ½L₂i₂² ± Mi₁i₂.**
```

## The T-equivalent: removing the coupling

Coupling makes circuit equations awkward, because the voltage of one coil depends on the current of another. When the two coils **share a common terminal** (for example, both lower ends are joined), we can replace them with three plain, uncoupled inductors in a T shape.

![Two coupled coils with a common bottom wire (left) behave exactly like the T of three plain inductors L1 − M, L2 − M and M (right)](fig:ec9-t-equiv)

**Derivation.** Take the dots at the top (away from the common wire), with $i_1$ and $i_2$ both entering the dots and returning through the common wire.

1. Write the two equations: $\;v_1 = L_1\dfrac{di_1}{dt} + M\dfrac{di_2}{dt}$, $\;v_2 = M\dfrac{di_1}{dt} + L_2\dfrac{di_2}{dt}$.
2. In the first, split $L_1$ as $(L_1 - M) + M$:
$$v_1 = (L_1 - M)\frac{di_1}{dt} + M\frac{di_1}{dt} + M\frac{di_2}{dt} = (L_1 - M)\frac{di_1}{dt} + M\frac{d(i_1 + i_2)}{dt}$$
3. Do the same in the second:
$$v_2 = (L_2 - M)\frac{di_2}{dt} + M\frac{d(i_1 + i_2)}{dt}$$
4. Read these as a circuit. $v_1$ = drop in an inductor $(L_1 - M)$ carrying $i_1$, plus drop in an inductor $M$ carrying $(i_1 + i_2)$. $v_2$ = drop in $(L_2 - M)$ carrying $i_2$, plus the **same** drop in $M$. That is exactly a T: two series arms and one shared middle arm carrying $i_1 + i_2$.

```formula
**T-equivalent** (dots at the same ends, common terminal at the other ends):
series arms $\;L_1 - M\;$ and $\;L_2 - M$, shunt arm $\;M$.
If one dot is moved to the other end: replace $M$ by $-M$, giving arms $L_1 + M$, $L_2 + M$ and a shunt of $-M$.
```

A "negative inductance" ($-M$, or $L_1 - M$ when $M > L_1$) cannot be bought in a shop, but it is perfectly fine **on paper**: the T is only a calculating tool, and the totals always come out right.

**Shorted secondary: a useful result.** Short coil 2 ($v_2 = 0$) and find the inductance seen at coil 1. From the second equation, $0 = M\,di_1/dt + L_2\,di_2/dt$, so $di_2/dt = -(M/L_2)\,di_1/dt$. Put this into the first:
$$v_1 = L_1\frac{di_1}{dt} - \frac{M^2}{L_2}\frac{di_1}{dt} \quad\Rightarrow\quad L_{in} = L_1 - \frac{M^2}{L_2} = L_1(1 - k^2)$$
(using $M^2 = k^2L_1L_2$). With perfect coupling ($k = 1$) a shorted secondary kills the inductance completely. The part that remains, $L_1(1 - k^2)$, is due to the leakage flux.

```example Shorted secondary, two ways
:::given $\given{L_1 = 10\ \text{mH}},\ \given{L_2 = 6\ \text{mH}},\ \given{M = 4\ \text{mH}}$, dots at the same ends, coil 2 shorted.
:::find $\find{L_{in}}$ seen at coil 1
:::idea Replace the pair by three plain coils in a T. Then a short at the end is just a parallel pair.
:::step T arms: $L_1 - M$, $L_2 - M$, shunt $M$
$10 - 4 = 6$ mH, $\;6 - 4 = 2$ mH, $\;4$ mH
:::step Shorting coil 2 puts the 2 mH arm in parallel with the 4 mH shunt
$\dfrac{2\times4}{2 + 4} = \dfrac{8}{6} = 1.333$ mH
:::step Add the 6 mH series arm
$6 + 1.333 = 7.333$ mH
:::step Second way: $L_1 - M^2/L_2$
$10 - 16/6 = 10 - 2.667 = 7.333$ mH
:::answer $\ans{L_{in} = 7.33\ \text{mH}}$ both ways ✓. Third check: $k^2 = 16/60 = 0.267$, and $10\times(1 - 0.267) = 7.33$ mH ✓.
:::more **A quiet neighbour who pushes back:** the shorted coil makes the first one feel smaller.

**Wrong turns**
- 10: "nothing connected to coil 1".
- 10 − 4 = 6: one arm only.
- 6 + 2 + 4 = 12.
- Dots opposite: M → −4: arms 14, 10, −4: (10 ∥ −4) = −6.67: 7.33 ✓ the same: the dots do not matter for a short.

**Meaning:** this is the leakage inductance of a transformer, measured in the short-circuit test: small for good coupling: with k = 0.99: 2% of L₁.

**With coil 2 open:** 10 mH. So open/short ratio gives k² = 1 − 7.33/10 ✓ the simplest measurement of k.

**With a resistor instead of the short:** something between, plus a real part: next lesson's reflected impedance.

**Why does T work?** Because the three coils give the same two equations as the pair. A negative arm (if M > L₂) is only arithmetic, no real coil.

**At 50 Hz:** 2.3 Ω instead of 3.14.
:::remember **Shorted: L₁(1 − k²).**
```

## Mesh analysis with coupled coils

This is how the exam tests everything together. The method is ordinary mesh analysis with **one extra term** for each coupled coil.

```remember
**Steps for mesh analysis with coupled coils**
1. Draw the mesh currents (all clockwise is easiest).
2. For each coupled coil, find the current **through the coil** and its direction (a mesh current, or a difference of two).
3. In each coil write the self drop $j\omega L\,I_{coil}$ as usual.
4. Add the mutual drop $\pm j\omega M\,I_{other\ coil}$: **+** if both coil currents enter (or both leave) their dots, **−** otherwise.
5. Write KVL round each mesh and solve.
```

A safe way to get the signs right: **replace the coupling by controlled voltage sources.** In series with each coil, draw a source of value $j\omega M \times$ (current in the other coil). Its + end is at the **dotted** end if the other current **enters** its dot, and at the **undotted** end if the other current leaves its dot. After that, the coils are plain inductors and you just walk round each mesh.

![(a) A circuit with two coupled coils in separate meshes. (b) The same circuit with each mutual voltage drawn as a controlled voltage source, so no coupling is left](fig:ec9-mesh)

```example Mesh analysis, step by step
:::given The circuit in (a): $\given{V_s = 10\angle0^\circ\ \text{V}}$, $\given{R_1 = 2\ \Omega}$, $\given{\omega L_1 = 5\ \Omega}$, $\given{\omega L_2 = 8\ \Omega}$, $\given{\omega M = 4\ \Omega}$, $\given{R_2 = 8\ \Omega}$; both dots at the top; mesh currents $I_1$, $I_2$ clockwise.
:::find $\find{I_1}$, $\find{I_2}$, the power in $R_2$
:::idea Two loops, tied only by the flux. Write KVL for each, with ±jωM for the voltage from the other loop; the dots give the sign.
:::step Directions: $I_1$ flows down through coil 1, entering its dot. $I_2$ flows up through coil 2, so it leaves its dot
one enters, one leaves → mutual terms are $-j4$
:::step KVL, mesh 1: source = drops in $R_1$ and coil 1
$10 = 2I_1 + j5I_1 - j4I_2$
:::step KVL, mesh 2: drops in coil 2 and $R_2$ add to zero
$0 = j8I_2 - j4I_1 + 8I_2$
:::step Mesh 2 gives $I_2$ in terms of $I_1$
$I_2 = \dfrac{j4}{8 + j8}\,I_1$
:::step Multiply top and bottom by $(8 - j8)$: top
$j4(8 - j8) = j32 - j^2 32 = 32 + j32$
:::step Bottom
$(8 + j8)(8 - j8) = 64 + 64 = 128$
:::step So
$I_2 = \dfrac{32 + j32}{128}I_1 = (0.25 + j0.25)\,I_1$
:::step Put this into mesh 1: the mutual part
$j4 \times (0.25 + j0.25) = j1 + j^2 1 = -1 + j1$
:::step Mesh 1 becomes
$10 = (2 + j5)I_1 - (-1 + j1)I_1 = (3 + j4)I_1$
:::step $I_1 = 10/(3 + j4)$; multiply by $(3 - j4)/(3 - j4)$
$I_1 = \dfrac{10(3 - j4)}{25} = 1.2 - j1.6$ A
:::step Size and angle of $I_1$
$\sqrt{1.44 + 2.56} = 2$ A, at $-53.13^\circ$
:::step $I_2 = (0.25 + j0.25)(1.2 - j1.6)$
$0.3 - j0.4 + j0.3 - j^2 0.4 = 0.7 - j0.1$ A
:::step $|I_2|^2$
$0.49 + 0.01 = 0.5$
:::step Power in $R_2$
$0.5 \times 8 = 4$ W
:::answer $\ans{I_1 = 2\angle{-53.1^\circ}\ \text{A},\ I_2 = 0.707\angle{-8.1^\circ}\ \text{A},\ P_{R_2} = 4\ \text{W}}$.
Power check: the source gives $\text{Re}(V_sI_1^*) = 10 \times 1.2 = 12$ W. $R_1$ takes $|I_1|^2R_1 = 4\times2 = 8$ W and $R_2$ takes 4 W: $8 + 4 = 12$ W ✓. The coupled coils take no real power; they only pass it across.
:::more **Two rooms with one drum between them:** each has its own rules (KVL), only the drum's sound passes.

**Wrong turns**
- + j4 in both equations: fits other current directions: then I₂ only changes its sign, the powers stay ✓.
- One + and one −: always wrong: the two mutual terms are equal.
- j4 · j4 = +16.

**Quick way by reflection:** Z = 2 + j5 + 16/(8 + j8) = 2 + j5 + (1 − j1) = 3 + j4 = 5∠53.1° ✓: I₁ = 2∠−53.1° A; |I₂| = 4 · 2/11.31 = 0.707 A; P in R₂ = 0.5 · 8 = 4 W; in R₁ = 8 W; source: 10 · 2 · 0.6 = 12 W ✓.

**So for two loops:** reflection takes one minute, the matrix three. For three loops or a common wire: matrix.

**What the reflected part says:** 1 Ω: the power that crosses: 2² · 1 = 4 W ✓; −j1: an inductive secondary appears capacitive.

**Direction check:** power leaves coil 1 and arrives in R₂; the pair itself keeps nothing.

**With ωM = 8:** 64/(8 + j8) = 4 − j4: total 6 + j1: more power crosses: not always so: there is a best M.
:::remember **One in, one out of the dot: −jωM.**
```

Two things to notice in this example:

- The source sees $3 + j4\ \Omega$. Of this, $2 + j5$ is the primary's own impedance, and the extra $1 - j1$ came across from the secondary through $M$. This "reflected impedance" is the main idea of the linear transformer in lesson 2.
- If the dot of coil 2 were moved to the bottom, both mutual terms would become $+j4$. Then $I_2 = -(0.25 + j0.25)I_1$: the same size, opposite sign. $I_1$ and the input impedance would not change at all, because the mutual terms enter as $(j\omega M)^2$. **The dots change the phase of the secondary current, not the input impedance**, when the coils share no branch.

## How the exam asks it

```remember
- $M = \dfrac{N_2\phi_{21}}{i_1}$; $M_{12} = M_{21}$ (proved from energy).
- $M = k\sqrt{L_1L_2}$, $0 \le k \le 1$; so $M \le \sqrt{L_1L_2}$. $k$ = fraction of flux that links both coils.
- Mutual voltage: $v_2 = \pm M\,di_1/dt$; current into a dot makes the other dotted end positive.
- Both currents enter (or leave) dots → $+M$; otherwise $-M$.
- Series: $L_1 + L_2 \pm 2M$; $M = (L_{aid} - L_{opp})/4$.
- Parallel aiding: $L = \dfrac{L_1L_2 - M^2}{L_1 + L_2 - 2M}$; opposing: $+2M$ in the bottom.
- Energy $= \tfrac12L_1i_1^2 + \tfrac12L_2i_2^2 \pm Mi_1i_2$; $W \ge 0$ gives $k \le 1$.
- T-equivalent (dots at the same ends): arms $L_1 - M$, $L_2 - M$, shunt $M$.
- Shorted secondary: $L_{in} = L_1 - M^2/L_2 = L_1(1 - k^2)$.
```

```watchout
- $M = (L_{aid} - L_{opp})/4$, not $/2$: the difference is $4M$.
- The second dot is found by following the flux **round the core**; coils that "look the same" on opposite limbs get dots at opposite ends.
- In series, the mutual term is $2M$, not $M$: each coil feels the other.
- In the parallel formulas, $M^2$ in the top never changes sign; only the $\mp 2M$ in the bottom does.
- An open coil still has a voltage: $v_2 = M\,di_1/dt$ even though $i_2 = 0$.
- $M$ can never be more than $\sqrt{L_1L_2}$. If a question's numbers give $k > 1$, they are wrong (or you mixed up mH and H).
```

**Typical GATE-style question:** Two coils of 4 mH and 9 mH have k = 0.5. The mutual inductance is (A) 3 mH (B) 6 mH (C) 1.5 mH (D) 6.5 mH. Answer: (A), $0.5\sqrt{36} = 0.5 \times 6 = 3$ mH.
