## When the three phases are not equal

In topic 1 every phase of the load was the same, so we could solve one phase and copy the answer to the other two. Real loads are often not like that. In a housing colony, one phase may feed a street full of air conditioners while another feeds a few lights. The supply is still balanced (the generator makes three equal voltages, 120° apart), but the **load is unbalanced**: the three impedances $Z_A$, $Z_B$, $Z_C$ are not equal.

Then the neat $\sqrt3$ shortcuts break, and "solve one phase" no longer works. What still works is the plain old toolkit of Chapters 2 and 3: **Kirchhoff's laws, applied to each phase**. This lesson shows how, case by case.

![A balanced star source feeding an unbalanced star load; the neutral wire between N and N' may be present (4-wire) or absent (3-wire)](fig:ec11-star-star)

Look at the picture. The source star point is N. The load star point is N'. Everything depends on **one question: is there a neutral wire joining N and N'?**

## Unbalanced star with a neutral wire (four-wire)

The neutral wire is like a fat water pipe joining the bottoms of three tanks: it holds both points at the **same level**. With N' tied to N, the voltage across each load phase is exactly the source phase voltage, whatever the loads are. So each phase is a separate little circuit:

$$I_A = \frac{V_{AN}}{Z_A}, \qquad I_B = \frac{V_{BN}}{Z_B}, \qquad I_C = \frac{V_{CN}}{Z_C}$$

The three currents are no longer equal, so they no longer add to zero. KCL at N' says the difference must go somewhere, and it goes **back along the neutral wire**:

```formula
**Unbalanced star, four-wire:**
$$I_A = \frac{V_{AN}}{Z_A},\quad I_B = \frac{V_{BN}}{Z_B},\quad I_C = \frac{V_{CN}}{Z_C}, \qquad I_N = I_A + I_B + I_C \ \ (\text{as phasors})$$
Each phase works on its own; the neutral carries the phasor sum (often called $I_N = I_R + I_Y + I_B$).
```

**Add as phasors, not as numbers.** The neutral current is the gap left when you put the three current arrows head to tail. For a balanced load the arrows close a triangle and the gap is zero. For an unbalanced load a gap is left, and that gap is $I_N$.

![Three unequal current arrows put head to tail do not close; the gap, drawn in green, is the neutral current](fig:ec11-neutral-current)

```example Neutral current of a four-wire load
:::given
Phase voltage $\given{230\ \text{V}}$, sequence ABC, resistive loads $\given{Z_A = 23\ \Omega}$, $\given{Z_B = 46\ \Omega}$, $\given{Z_C = 23\ \Omega}$, with neutral.
:::find
The three line currents and the neutral current.
:::idea With a neutral each phase lives alone with its own 230 V. What the three do not cancel among themselves flows back in the neutral.
:::step $I_A = 230\angle0^\circ/23$
$10\angle0^\circ = 10 + j0$ A
:::step $I_B = 230\angle-120^\circ/46$
$5\angle-120^\circ = 5(-0.5 - j0.866) = -2.5 - j4.33$ A
:::step $I_C = 230\angle120^\circ/23$
$10\angle120^\circ = 10(-0.5 + j0.866) = -5 + j8.66$ A
:::step Add the real parts
$10 - 2.5 - 5 = 2.5$
:::step Add the $j$ parts
$0 - 4.33 + 8.66 = 4.33$
:::step $I_N = 2.5 + j4.33$; size $\sqrt{2.5^2 + 4.33^2} = \sqrt{6.25 + 18.75}$
$\sqrt{25} = 5$ A
:::step Angle $\tan^{-1}(4.33/2.5)$
$60^\circ$
:::answer
$I_A = 10$ A, $I_B = 5$ A, $I_C = 10$ A, and $\ans{I_N = 5\angle60^\circ\ \text{A}}$.
Sense check: if phase B also took 10 A, the load would be balanced and $I_N = 0$. Phase B is "short" by 5 A, and the neutral carries exactly 5 A, pointing opposite to the missing 5 A ($-5\angle-120^\circ = 5\angle60^\circ$) ✓. Adding plain numbers ($10 + 5 + 10 = 25$ A) is the classic mistake.
:::remember **I_N = sum as arrows.**
```

Notice: with the neutral present, a fault in one phase (an open circuit, say) only kills that phase. The other two keep their normal 230 V. That is why house supplies are always four-wire.

## Unbalanced star without a neutral (three-wire): the neutral shift

Now take the neutral wire away. The load star point N' is no longer held to N. It is **free to float**, like a knot tied in three rubber bands pulled by three people: it settles wherever the pulls balance. The load star point settles where the three load currents add to zero, because KCL at N' now reads

$$I_A + I_B + I_C = 0 \qquad (\text{nothing can leave N' except along the three lines})$$

The voltage between the two star points, $V_{N'N}$, is called the **neutral shift voltage** (or neutral displacement). Let us find it.

### Deriving the neutral shift (Millman's theorem)

Write each load voltage as "source phase voltage minus the shift". Going from A through the load to N', and comparing with N:

$$V_{AN'} = V_{AN} - V_{N'N}$$

and the same for B and C. It helps to use the **admittance** $Y = 1/Z$ (unit siemens, S; for example $Z = 10\ \Omega$ gives $Y = 0.1$ S), because then current = voltage × admittance with no division. The three load currents are

$$I_A = (V_{AN} - V_{N'N})Y_A, \quad I_B = (V_{BN} - V_{N'N})Y_B, \quad I_C = (V_{CN} - V_{N'N})Y_C$$

Put them into KCL at N' ($I_A + I_B + I_C = 0$):

$$V_{AN}Y_A + V_{BN}Y_B + V_{CN}Y_C - V_{N'N}(Y_A + Y_B + Y_C) = 0$$

Move the last term to the other side and divide:

```formula
**Neutral shift voltage (three-wire star load, no neutral):**
$$V_{N'N} = \frac{V_{AN}Y_A + V_{BN}Y_B + V_{CN}Y_C}{Y_A + Y_B + Y_C}$$
Then each load voltage is $V_{AN'} = V_{AN} - V_{N'N}$ (and the same for B, C), and $I_A = V_{AN'}Y_A$, and so on.
This is **Millman's theorem**: the voltage of a common point is the admittance-weighted average of the voltages feeding it.
```

**What the formula says in words.** $V_{N'N}$ is a weighted average of the three source phase voltages. The weights are the admittances. A **heavy** phase (small $Z$, big $Y$) has a big weight, so it **pulls the star point towards itself**. Pulled closer, that heavy phase gets **less** voltage, and the light phases get **more**. This is why, when a neutral breaks in a building, lights on lightly loaded phases suddenly glow too brightly and may burn out.

**Check with a balanced load.** All $Y$ equal: the top becomes $Y(V_{AN} + V_{BN} + V_{CN}) = Y\times0 = 0$. No shift, as expected.

![Without a neutral the load star point N' moves away from N, towards the heavy phase A: phase A gets 75 V, phases B and C get 114.6 V each](fig:ec11-neutral-shift)

```example Neutral shift with one heavy phase
:::given
Phase voltage $\given{100\ \text{V}}$, sequence ABC, no neutral. Resistive load $\given{Z_A = 10\ \Omega}$, $\given{Z_B = Z_C = 20\ \Omega}$.
:::find
$\find{V_{N'N}}$ and the voltage across each load phase.
:::idea Without a neutral the star point is pulled towards the heavy phase. So the heavy one gets too little voltage and the light ones too much.
:::step Admittances $Y = 1/Z$
$Y_A = 0.1$ S, $Y_B = Y_C = 0.05$ S
:::step Top, phase A: $100\angle0^\circ\times0.1$
$10$
:::step Top, phases B and C together: $0.05\times100(1\angle-120^\circ + 1\angle120^\circ)$
$5\times(-0.5 - 0.5) = -5$ (the $j$ parts cancel)
:::step Whole top
$10 - 5 = 5$
:::step Bottom: $0.1 + 0.05 + 0.05$
$0.2$ S
:::step $V_{N'N} = 5/0.2$
$25\angle0^\circ$ V
:::step $V_{AN'} = 100 - 25$
$75$ V
:::step $V_{BN'} = 100\angle-120^\circ - 25 = (-50 - j86.6) - 25$
$-75 - j86.6$
:::step Size: $\sqrt{75^2 + 86.6^2} = \sqrt{5625 + 7500}$
$\sqrt{13125} = 114.6$ V
:::answer
$\ans{V_{N'N} = 25\ \text{V}}$; the heavy phase A gets $\ans{75\ \text{V}}$, phases B and C get $\ans{114.6\ \text{V}}$ each (C by the same working with $+j86.6$).
Sense check by KCL: $I_A = 75/10 = 7.5$ A; $I_B = (-75 - j86.6)/20 = -3.75 - j4.33$; $I_C = -3.75 + j4.33$. Sum: $7.5 - 3.75 - 3.75 = 0$ and $-4.33 + 4.33 = 0$ ✓.
:::remember **Broken neutral: light phases burn out.**
```

### A special case: one phase open, no neutral

If phase C opens, $Z_C = \infty$, so $Y_C = 0$. Now no current can flow in C, so $Z_A$ and $Z_B$ are simply **in series across the line voltage** $V_{AB}$. That is the quickest way to think about it.

![With phase C open and Z_A = Z_B, the star point N' slides to the middle of line AB: each load gets 86.6 V, and the open gap in phase C sees 150 V](fig:ec11-open-phase)

```example One phase open, no neutral
:::given
Phase voltage $\given{100\ \text{V}}$ (ABC); $\given{Z_A = Z_B = 10\ \Omega}$; $\given{Z_C = \infty}$ (phase C open); no neutral.
:::find
The voltage across $Z_A$, and the voltage across the open gap in phase C.
:::idea With one phase gone the other two are simply in a row across the line voltage.
:::step With C open, $Z_A$ and $Z_B$ are in series across the line voltage
$|V_{AB}| = \sqrt3\times100 = 173.2$ V
:::step Equal impedances share it equally
$173.2/2 = 86.6$ V each
:::step The same by Millman: $V_{N'N} = \dfrac{0.1(100 + 100\angle-120^\circ)}{0.1 + 0.1}$
$\dfrac{100 + (-50 - j86.6)}{2} = 25 - j43.3$ V
:::step $V_{AN'} = 100 - (25 - j43.3) = 75 + j43.3$; size $\sqrt{5625 + 1875}$
$\sqrt{7500} = 86.6$ V ✓
:::step Gap in C: $V_{CN'} = (-50 + j86.6) - (25 - j43.3)$
$-75 + j129.9$
:::step Size $\sqrt{75^2 + 129.9^2} = \sqrt{5625 + 16875}$
$\sqrt{22500} = 150$ V
:::answer
$\ans{86.6\ \text{V}}$ across $Z_A$ (not 100 V: the star point has shifted to the middle of line AB). The open gap sees $\ans{150\ \text{V}}$, which is $1.5$ times the phase voltage.
With a neutral, $Z_A$ would still get its full 100 V.
:::remember **Each gets half of V_L: 86.6%.**
```

### When is there no shift even though the load is unbalanced?

$V_{N'N} = 0$ whenever the **top** of Millman's formula is zero:

$$V_{AN}Y_A + V_{BN}Y_B + V_{CN}Y_C = 0$$

In words: the three currents that would flow if N' sat at N must already add to zero. A balanced load is one way, but special unequal loads can do it too. Then you could join N to N' and no current would flow in the wire.

```example Choosing Z_C for zero neutral shift
:::given
Supply phase voltage $V$ (ABC). $\given{Z_A = 20\ \Omega}$, $\given{Z_B = 40\angle60^\circ\ \Omega}$, no neutral.
:::find
$\find{Z_C}$ so that $V_{N'N} = 0$.
:::idea The star point stays put if the three currents already add to zero with the full voltages. So demand that and find the last one.
:::step Take $V_{AN} = V\angle0^\circ$. $Y_A = 1/20$
$0.05$ S, so $V_{AN}Y_A = 0.05V$
:::step $Y_B = 1/(40\angle60^\circ)$
$0.025\angle-60^\circ$ S
:::step $V_{BN}Y_B$: multiply sizes, add angles $-120^\circ + (-60^\circ)$
$0.025V\angle-180^\circ = -0.025V$
:::step First two terms together
$0.05V - 0.025V = 0.025V$
:::step Need the third term to cancel this
$V_{CN}Y_C = -0.025V = 0.025V\angle180^\circ$
:::step $V_{CN} = V\angle120^\circ$, so $Y_C = 0.025\angle(180^\circ - 120^\circ)$
$Y_C = 0.025\angle60^\circ$ S
:::step $Z_C = 1/Y_C$
$40\angle-60^\circ\ \Omega$
:::answer
$\ans{Z_C = 40\angle-60^\circ\ \Omega}$ (a capacitive load).
Trap: guessing $Z_C = Z_B$. Equal $Z_B$ and $Z_C$ with a different $Z_A$ always shifts the neutral.
:::remember **Choose Y_C so that ΣVY = 0.** The size alone is not enough, the angle too.
```

## Unbalanced delta load

A delta has no star point, so there is **nothing to shift**. Each load still sits straight across two lines and gets the full line voltage, whatever the other two loads are. So:

1. Phase currents directly: $I_{AB} = V_{AB}/Z_{AB}$, $I_{BC} = V_{BC}/Z_{BC}$, $I_{CA} = V_{CA}/Z_{CA}$.
2. Line currents by KCL at each corner, exactly as in topic 1: $I_A = I_{AB} - I_{CA}$, $I_B = I_{BC} - I_{AB}$, $I_C = I_{CA} - I_{BC}$.
3. The line currents are now unequal and the $\sqrt3$ rule fails, but they **still add to zero** (three wires, KCL), so this check always works.
4. Power: add the three phase powers, $I_{AB}^2R_{AB} + I_{BC}^2R_{BC} + I_{CA}^2R_{CA}$.

![The delta load again: each phase current comes from its own line voltage, and each line current is a difference of two phase currents](fig:ec11-delta-circuit)

```example An open-delta load
:::given
Line voltage $\given{100\ \text{V}}$, sequence ABC: $V_{AB} = 100\angle0^\circ$, $V_{BC} = 100\angle-120^\circ$, $V_{CA} = 100\angle120^\circ$. Loads $\given{Z_{AB} = Z_{BC} = 10\ \Omega}$; side CA is **open**.
:::find
The three line currents.
:::idea Find the current in each side with its own line voltage. A line carries the difference of the two sides that meet there.
:::step $I_{AB} = 100\angle0^\circ/10$
$10 + j0$ A
:::step $I_{BC} = 100\angle-120^\circ/10$
$10\angle-120^\circ = -5 - j8.66$ A
:::step Side CA open
$I_{CA} = 0$
:::step $I_A = I_{AB} - I_{CA}$
$10$ A
:::step $I_B = I_{BC} - I_{AB} = (-5 - j8.66) - 10$
$-15 - j8.66$; size $\sqrt{225 + 75} = \sqrt{300} = 17.32$ A
:::step $I_C = I_{CA} - I_{BC} = 0 - (-5 - j8.66)$
$5 + j8.66$; size 10 A
:::answer
$\ans{I_A = 10\ \text{A}}$, $\ans{I_B = 17.3\ \text{A}}$, $\ans{I_C = 10\ \text{A}}$. Line B feeds both loads, so it carries the most.
Sense check: $10 + (-15 - j8.66) + (5 + j8.66) = 0$ ✓ (KCL).
:::remember **Line at the common corner: √3 times.**
```

For an unbalanced load, the **two-wattmeter method still gives the total power** (Blondel's proof in topic 1 never assumed balance). But the formula $\tan\phi = \sqrt3(W_1 - W_2)/(W_1 + W_2)$ is meaningless here, because the three phases do not share one angle $\phi$.

## Phase-sequence indicators

Before connecting a motor, or before joining two supplies, an electrician must know the sequence. A **phase-sequence indicator** tells it. There are two kinds.

**1. Rotating type.** A tiny three-phase induction motor: three coils feed a rotating field that drags a light disc round. The disc turns one way for ABC and the other way for ACB. It works on the same rotating-field idea as any induction motor.

**2. Static type (two lamps and a capacitor).** This one is a neat use of the neutral shift. Connect a star of three branches with **no neutral**: a capacitor $C$ on line A, and two identical lamps (resistance $R$ each) on lines B and C. Choose $C$ so that its reactance $X_C = 1/(\omega C)$ equals $R$.

![Static phase-sequence indicator: a capacitor on A and lamps on B and C, star point floating; the star point moves towards C, so the lamp on B glows brightly and the lamp on C is dim](fig:ec11-seq-indicator)

**Why one lamp is brighter.** The load is unbalanced (one branch is a capacitor), so the floating star point shifts. Where to? Millman tells us. In units of $V_{ph}$, with $V_{AN} = 1\angle0^\circ$:
- the capacitor's admittance is $Y_A = j\omega C = j/X_C = j/R$ (a capacitor's current leads its voltage by 90°, hence the $j$);
- each lamp: $Y_B = Y_C = 1/R$.

$$V_{N'N} = \frac{j\cdot1 + 1\angle-120^\circ + 1\angle120^\circ}{j + 1 + 1} = \frac{j - 1}{2 + j}$$

(The $1/R$ cancels from top and bottom, and $1\angle-120^\circ + 1\angle120^\circ = -1$.) To divide, multiply top and bottom by $2 - j$:

$$\frac{(-1 + j)(2 - j)}{(2 + j)(2 - j)} = \frac{-2 + j + 2j - j^2}{4 + 1} = \frac{-2 + 3j + 1}{5} = -0.2 + j0.6$$

The star point moves up and to the left, **towards corner C**. So the lamp on C gets a small voltage, and the lamp on B a big one.

```example Lamp voltages in the static indicator
:::given
$\given{V_{ph} = 100\ \text{V}}$, sequence ABC; capacitor on A with $X_C = R$; lamps of resistance $R$ on B and C. So $V_{N'N} = 100(-0.2 + j0.6) = -20 + j60$ V.
:::find
The voltage across each lamp.
:::idea The capacitor pushes the star point to one side, so one lamp gets much and the other little. Which one, tells the order of the phases.
:::step $V_{BN} = 100\angle-120^\circ$
$-50 - j86.6$
:::step $V_{BN'} = V_{BN} - V_{N'N} = (-50 - j86.6) - (-20 + j60)$
$-30 - j146.6$
:::step Size $\sqrt{30^2 + 146.6^2} = \sqrt{900 + 21492}$
$\sqrt{22392} = 149.6$ V
:::step $V_{CN} = 100\angle120^\circ$
$-50 + j86.6$
:::step $V_{CN'} = (-50 + j86.6) - (-20 + j60)$
$-30 + j26.6$
:::step Size $\sqrt{900 + 708}$
$\sqrt{1608} = 40.1$ V
:::answer
Lamp on B: $\ans{149.6\ \text{V}}$ (bright). Lamp on C: $\ans{40.1\ \text{V}}$ (dim). Ratio about 3.7 : 1, easy to see.
**Rule:** with the capacitor on A, the **bright lamp is on the phase that comes next after A**. If B is bright, the sequence is ABC; if C is bright, it is ACB.
:::remember **Capacitor on A: bright lamp is B.**
```

## Polyphase systems in general

Three is not the only number of phases. Rectifier transformers often use **six** phases; old supplies sometimes used **two**. An $n$-phase balanced system has $n$ equal voltages spread evenly round the circle, **$360^\circ/n$** apart.

**Line voltage of an $n$-phase star.** The line voltage between two neighbouring phases is the difference of two arrows of length $V_{ph}$ that are $360^\circ/n$ apart. In a picture it is the **chord** joining their tips. Cut that isosceles triangle in half: each half is a right-angled triangle with hypotenuse $V_{ph}$ and half-angle $180^\circ/n$, so half the chord is $V_{ph}\sin(180^\circ/n)$.

![Line voltage of an n-phase star is the chord between neighbouring phasor tips: √3 times the phase voltage for 3 phases, equal to it for 6 phases](fig:ec11-n-phase)

```formula
**$n$-phase balanced star:**
$$\text{phase spacing} = \frac{360^\circ}{n}, \qquad V_L = 2V_{ph}\sin\frac{180^\circ}{n}$$
Check: $n = 3$ gives $2\sin60^\circ = \sqrt3$ ✓. $n = 6$ gives $2\sin30^\circ = 1$, so $V_L = V_{ph}$.
**Exception, two-phase:** the two voltages are **90°** apart (not 180°).
```

```example A six-phase star
:::given
Six-phase balanced star, $\given{V_{ph} = 100\ \text{V}}$.
:::find
The voltage between neighbouring lines.
:::idea The more phases, the nearer the neighbours. At 60° apart, tip, tip and centre make an equal-sided triangle.
:::step Spacing $360^\circ/6$
$60^\circ$
:::step $V_L = 2\times100\times\sin(180^\circ/6) = 200\sin30^\circ$
$200\times0.5 = 100$ V
:::answer
$\ans{V_L = 100\ \text{V}}$, the same as the phase voltage. Sense check: neighbouring tips and the centre form an equilateral triangle (60° at the centre, two equal sides), so all three sides are equal ✓.
:::remember **V_L = 2V sin(180°/n).**
```

### Why two-phase uses 90°, not 180°

If we used the rule $360^\circ/2 = 180^\circ$, the two voltages would be exact opposites, $+v$ and $-v$. That is just one single-phase voltage with a centre tap: it cannot make a rotating field, and its power still pulses. So the **two-phase system is taken as half of a four-phase system**: two voltages **90° apart**.

$$v_a = V_m\sin\omega t, \qquad v_b = V_m\sin(\omega t - 90^\circ) \ \text{ or } \ V_m\cos\omega t \ (\text{the other sequence})$$

![Two-phase system: two equal waves 90 degrees apart; in a three-wire system the common wire carries the phasor sum, √2 times one phase current](fig:ec11-two-phase)

```definition
A **balanced two-phase** system has two voltages (or currents) of **equal size**, **90° apart**, for example $I_m\sin\omega t$ and $I_m\cos\omega t$.
A **two-phase three-wire** system shares one wire as a common return for both phases.
```

**Power is constant here too.** For a balanced two-phase load at unity pf, $p = V_mI_m\sin^2\omega t + V_mI_m\cos^2\omega t = V_mI_m(\sin^2\omega t + \cos^2\omega t) = V_mI_m$, a constant. (With a load angle the same thing happens: the two pulsing parts are 180° apart at double frequency and cancel.) So two-phase, like three-phase, gives smooth power.

**The common wire of a three-wire system** carries both phase currents together. They are equal and 90° apart, so their phasor sum is the diagonal of a square: $\sqrt2I$. In the same way, the voltage between the two outer wires is $\sqrt2V_{ph}$.

```example Total power of a two-phase system
:::given
Phase a: $v_a = 100\sin\omega t$ V, $i_a = 4\sin\omega t$ A. Phase b: $v_b = 100\cos\omega t$ V, $i_b = 4\cos\omega t$ A.
:::find
The total instantaneous power from source to load.
:::idea Sine squared and cosine squared fill each other's gaps.
:::step $p = v_ai_a + v_bi_b$
$400\sin^2\omega t + 400\cos^2\omega t$
:::step Take 400 out
$400(\sin^2\omega t + \cos^2\omega t)$
:::step $\sin^2 + \cos^2 = 1$
$400$ W
:::answer
$\ans{p = 400\ \text{W}}$, **constant**. Each phase alone pulses between 0 and 400 W; together they never move.
Trap: looking at one phase only ($400\sin^2\omega t$) and calling that the answer.
:::remember **Two phases at 90°: constant power too.**
```

```example When are two-phase currents balanced?
:::given
$i_1 = I_m\sin(\omega t - 20^\circ)$ and $i_2 = I_m\cos(\omega t - \phi_2)$.
:::find
$\phi_2$ for a balanced two-phase set.
:::idea Bring both to sine first; a cosine is a sine 90° earlier. Then the gap between them must be exactly 90°.
:::step Write $i_2$ as a sine: $\cos\theta = \sin(\theta + 90^\circ)$
$i_2 = I_m\sin(\omega t - \phi_2 + 90^\circ)$
:::step Phase of $i_2$ minus phase of $i_1$
$(-\phi_2 + 90^\circ) - (-20^\circ) = 110^\circ - \phi_2$
:::step Balanced two-phase needs exactly 90°
$110^\circ - \phi_2 = 90^\circ$
:::step So
$\phi_2 = 20^\circ$
:::answer
$\ans{\phi_2 = 20^\circ}$, the same angle as in $i_1$. In general $I_m\sin(\omega t - \phi_1)$ and $I_m\cos(\omega t - \phi_2)$ are balanced when $\phi_1 = \phi_2$.
Trap: thinking "balanced" means 120° apart. That is for three-phase.
:::remember **Compare only like with like.**
```

```example Current in the common wire
:::given
Balanced two-phase three-wire system, each phase current $\given{10\ \text{A}}$.
:::find
The current in the common wire.
:::idea Two equal currents at right angles: the diagonal of a square.
:::step Two equal currents 90° apart: sum $= \sqrt{10^2 + 10^2}$
$\sqrt{200}$
:::step Work it out
$14.14$ A
:::answer
$\ans{14.1\ \text{A}}$ ($\sqrt2$ times a phase current), so the common wire must be thicker than the other two.
:::remember **Common wire: √2 · I.**
```

## How many wattmeters? (Blondel's theorem)

In topic 1 we proved that two meters measure the power of any 3-wire load. The same trick works for any number of wires. Pick one wire as the common point for all pressure coils. Its current is minus the sum of all the others (KCL), so when you write the total power, the common wire's term drops out, exactly as $i_C$ did before. One meter is left for each of the other wires.

```formula
**Blondel's theorem:** the total power of a system with $n$ wires (any load, balanced or not) is measured by **$n - 1$ wattmeters**, each with its current coil in one wire and its pressure coil from that wire to a common wire.
```

| System | Wattmeters needed |
|---|---|
| 3-phase, 4-wire (any load) | 3 |
| 3-phase, 3-wire (any load) | 2 (two-wattmeter method) |
| Balanced 3-phase (neutral or a star point available) | 1 (reading × 3) |

For a balanced load, one meter between a line and the neutral reads one phase's power, so the total is 3 times the reading. If there is no neutral, an **artificial star** of three equal resistors gives a star point to connect the pressure coil to.

```example Minimum number of meters
:::given
A three-phase, four-wire, unbalanced load.
:::find
The minimum number of wattmeters to measure its total power.
:::idea The last wire serves as the common point for all meters, so one less than the wires is enough.
:::step Count the wires
$n = 4$
:::step Blondel: $n - 1$
$4 - 1 = 3$
:::answer
$\ans{3}$ wattmeters. Two are not enough here: with a neutral, $i_A + i_B + i_C$ is not zero (it equals $i_N$), so the $i_C$ term no longer drops out.
:::remember **Blondel: wires − 1.**
```

## How the exam asks it

```remember
- Unbalanced star **with** neutral: each phase is separate, $I_A = V_{AN}/Z_A$; $I_N = I_A + I_B + I_C$ as **phasors**.
- Unbalanced star **without** neutral: the star point shifts. $V_{N'N} = \dfrac{\sum V_{kN}Y_k}{\sum Y_k}$ (Millman). Load voltage $V_{AN'} = V_{AN} - V_{N'N}$.
- The heavy phase (small $Z$) pulls N' towards itself and gets **less** voltage; the light phases get **more**.
- One phase open, no neutral, other two equal: each gets $\sqrt3V_{ph}/2 = 0.866V_{ph}$; the open gap sees $1.5V_{ph}$.
- No shift when $\sum V_{kN}Y_k = 0$ (balanced load, or special unequal loads).
- Unbalanced delta: each phase gets its line voltage; line currents by KCL; they still add to zero.
- Static sequence indicator (C on A, lamps on B, C, $X_C = R$): the lamp on the phase **after** A is bright (1.5 $V_{ph}$), the other dim (0.4 $V_{ph}$).
- $n$-phase: spacing $360^\circ/n$, $V_L = 2V_{ph}\sin(180^\circ/n)$. **Two-phase: 90° apart**; balanced two-phase power is constant; the common wire carries $\sqrt2I$.
- Wattmeters needed $=$ wires $- 1$ (Blondel): 3 for 3-phase 4-wire, 2 for 3-phase 3-wire. A **balanced** load needs only 1 (line to neutral, or to an artificial star), reading × 3.
```

```watchout
- Add neutral currents as **phasors**, never as plain numbers.
- The $\tan\phi$ formula of the two-wattmeter method needs a **balanced** load; $P = W_1 + W_2$ does not.
- "Balanced two-phase" means **90°** apart, not 120° or 180°.
```

**Typical GATE-style question:** To measure power in a three-phase four-wire unbalanced system, the minimum number of wattmeters is (A) 1 (B) 2 (C) 3 (D) 4. Answer: (C), by Blondel's theorem ($4 - 1 = 3$).
