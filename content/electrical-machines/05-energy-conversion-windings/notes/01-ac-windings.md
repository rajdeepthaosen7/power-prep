## Why windings deserve their own topic

Every AC machine you will study, the alternator and the induction motor alike, has a **three-phase winding** lying in slots on the inside of its stator. How those coils are laid out decides two things that matter a lot:

1. **How much emf** you get from a given flux.
2. **How clean** that emf is. A good winding gives a smooth sine wave. A badly laid-out winding gives a voltage full of **harmonics** (extra waves at 3, 5, 7… times the supply frequency). Harmonics heat motors and transformers and disturb nearby telephone lines.

The same winding, fed with three-phase currents, also makes the famous **rotating magnetic field** that turns every induction motor and synchronous motor.

This topic builds all of it from one simple idea: **emfs that are not in step add up as arrows (phasors), not as plain numbers.** From that one idea we will get the pitch factor, the distribution factor, the emf equation and the rotating field.

## Electrical and mechanical degrees

Take a single conductor on the stator and let a 2-pole rotor turn once under it. First the N pole sweeps past, then the S pole. The emf in the conductor goes up through a positive half-cycle and then down through a negative half-cycle. **One N–S pair gives one full cycle of emf.**

Now use a 4-pole rotor. In one turn, two N–S pairs sweep past, so the conductor sees **two** cycles. A 6-pole rotor gives three cycles per turn. The conductor does not care how far the rotor has turned in the real world. It only counts how many poles have gone past.

So we measure angles in two ways:

```definition
- **Mechanical degrees** $\theta_m$: the real angle you would measure with a protractor. One full turn = 360° mechanical.
- **Electrical degrees** $\theta_e$: the angle as the emf "sees" it. **One pair of poles = 360° electrical** (one cycle). One pole = 180° electrical.
- **Pole pitch**: the distance from the centre of one pole to the centre of the next. It is always **180° electrical**.
```

![Electrical and mechanical degrees](fig:em5-angles)

**Deriving the link.** A machine with $P$ poles has $P/2$ pole pairs. One turn (360° mechanical) passes $P/2$ pairs, so it is $\frac{P}{2} \times 360°$ electrical. Every mechanical degree is therefore worth $P/2$ electrical degrees.

**Deriving the frequency.** Let the rotor turn at $N$ revolutions per minute (rpm). Each turn gives $P/2$ cycles. The rotor makes $N/60$ turns each second. So the cycles per second are

$$f = \frac{P}{2} \times \frac{N}{60} = \frac{PN}{120}$$

```formula
$$\fx{\theta_e = \frac{P}{2}\,\theta_m}$$
$$\fx{f = \frac{PN}{120}}\quad(f \text{ in Hz},\ N\ \text{in rpm},\ P = \text{number of poles})$$
**Pole pitch** = 180° electrical = the number of slots per pole.
```

Every angle in winding design (coil pitch, slot angle, short-pitch angle) is measured in **electrical** degrees. Keep that in mind: it is the most common slip in this topic.

```example Worked example 1: a motor–generator set to change frequency
A factory needs $\given{60\ \text{Hz}}$ power for imported equipment, but the grid is $\given{50\ \text{Hz}}$. A synchronous motor on the grid drives a synchronous generator on the same shaft. Choose the smallest pole numbers for each.
:::given $f_m = 50$ Hz (motor), $f_g = 60$ Hz (generator), one shaft, so one speed
:::find $P_m$ and $P_g$
:::idea Both machines sit on one shaft, so one speed. The higher frequency needs more poles.
:::step Same speed: $\fx{N = 120f/P}$ for both, so $120f_m/P_m = 120f_g/P_g$. Cancel 120 and rearrange.
$P_g/P_m = f_g/f_m$
:::step Put in the numbers
$60 \div 50 = 6/5$
:::step Pole numbers must be even. The smallest even pair in the ratio 6 : 5 is 12 : 10. Motor speed with 10 poles
$120 \times 50 = 6000$
$6000 \div 10 = 600$ rpm
:::step Generator frequency with 12 poles at 600 rpm, $\fx{f = PN/120}$
$12 \times 600 = 7200$
$7200 \div 120 = 60$ Hz ✓
:::answer $\ans{\text{Motor 10 poles, generator 12 poles (both at 600 rpm)}}$. Sense check: to get a **higher** frequency at the same speed, the generator needs **more** poles than the motor.
:::more **Two gears on one shaft:** the shaft turns once, but the wheel with more teeth gives more clicks. The clicks are the cycles, the teeth the pole pairs.

**Wrong turns**
- 5 and 6 poles: poles come in pairs, N and S.
- Motor 12, generator 10: turned round: gives 41.7 Hz.
- "Any generator at 3600 rpm": the 50 Hz motor cannot run at 3600.

**What else would fit?** 20 : 24 at 300 rpm, 30 : 36 at 200. Always multiples of 10 : 12. So the highest possible speed is 600 rpm: also asked in this form ✓.

**From 50 to 25 Hz (old railways):** 2 : 1, so 4 : 2 at 1500 rpm: much easier.

**From 50 to 16⅔ Hz:** 3 : 1: 6 : 2 at 1000 rpm.

**With an induction motor as drive** the speed would be a little low, 582 rpm, and the output 58.2 Hz. Therefore a synchronous motor.

**Today:** a converter with IGBTs does it without moving parts, but the big old sets have one good side: their heavy rotor keeps the frequency steady for a second when the grid stumbles.
:::remember **Poles in the ratio of the frequencies, both even.**
```

## Poles, slots and the slot angle

The stator has $S$ slots spread evenly round its inside. Each slot is a groove that holds coil sides. Picture the stator cut open and laid flat, like unrolling a cylinder of paper.

![A stator laid flat: 18 slots under one pair of poles, grouped into phase belts](fig:em5-slots)

Three numbers describe the layout. Each comes from plain counting:

1. **Slots per pole** $= S/P$. One pole is 180° electrical, and that many slots share it.
2. **Slot angle** $\beta$: the electrical angle between two neighbouring slots. 180° is shared by $S/P$ slots, so $\beta = 180° \div (S/P) = \dfrac{180°\,P}{S}$.
3. **Slots per pole per phase** $m$: under each pole, the slots are shared equally by the three phases. So $m = \dfrac{S}{P \times 3}$. The $m$ neighbouring slots of one phase form a **phase belt** (one coloured group in the picture).

In the picture, $S = 18$ for one pole pair, so 9 slots per pole, $\beta = 180° / 9 = 20°$, and $m = 9/3 = 3$. The belts go A, C′, B, A′, C, B′. (A′ means "phase A, current coming back the other way": it sits one pole pitch after A.) The three phases start 120° apart: A starts at slot 1, B at slot 7 (6 slots × 20° = 120° later), C at slot 13 (240° later).

```formula
$$\text{slots per pole} = \frac{S}{P}, \qquad \fx{\beta = \frac{180°}{S/P} = \frac{180°\,P}{S}}, \qquad \fx{m = \frac{S}{3P}}\ \ (\text{3 phases})$$
```

```example Worked example 2: reading a 24-slot, 4-pole stator
A three-phase stator has $\given{24\ \text{slots}}$ and $\given{4\ \text{poles}}$. Find the slots per pole, the slot angle and the slots per pole per phase.
:::given $S = 24$, $P = 4$, 3 phases
:::find slots per pole, $\beta$, $m$
:::idea One pole pitch is 180° electrical. Divide it among the slots, and the slots among the three phases.
:::step Slots per pole $= S/P$
$24 \div 4 = 6$
:::step Slot angle $\fx{\beta = 180° / (\text{slots per pole})}$
$180 \div 6 = 30°$ electrical
:::step Check the other way: mechanical angle between slots
$360 \div 24 = 15°$ mechanical
:::step Turn it into electrical: $\fx{\theta_e = (P/2)\theta_m}$
$2 \times 15 = 30°$ ✓
:::step Slots per pole per phase $\fx{m = \text{slots per pole} / 3}$
$6 \div 3 = 2$
:::answer $\ans{6 \text{ slots per pole},\ \beta = 30°,\ m = 2}$. The two-way check (30° both ways) shows the slot angle really is an electrical angle.
:::more **A cake for four guests, with 24 candles.**

**Wrong turns**
- β = 360/24 = 15°: mechanical.
- m = 24/3 = 8: that is slots per phase; over 4 poles: 2 ✓.
- "Slots per pole" and "per pole pair" mixed: 12.

**What one can read off now**
- Full pitch: 6 slots: coil from slot 1 to 7.
- Phase belt: 2 slots = 60° ✓ always 60° for three phases.
- Phase B starts 120° = 4 slots later: slot 5; C in slot 9.
- k_d = sin 30°/(2 sin 15°) = 0.966.
- Order in the slots: A A C′ C′ B B A′ A′ C C B′ B′.

**Change one thing:** the same 24 slots with 2 poles: 12 per pole, 15° electrical, m = 4. With 8 poles: 3 per pole, 60°, m = 1: "concentrated": k_d = 1.

**If m is no whole number** (e.g. 27 slots, 4 poles: 2.25): fractional-slot winding: used in large slow machines, since it smooths the wave.
:::remember **β = 180°/(slots per pole). m = slots/(poles · 3).**
```

## The emf of one conductor and one coil

Let the rotor's flux in the air gap be spread round the gap like a sine wave (the orange wave in the slot picture). Call the total flux leaving one pole $\phi$ (in webers, Wb), the **flux per pole**. A typical value is 0.02 to 0.1 Wb.

**One conductor.** As the rotor makes one turn, the conductor is passed by all $P$ poles, so it "cuts" a total flux of $P\phi$. One turn takes $60/N$ seconds. By Faraday's law, the average emf is the flux cut divided by the time taken:

$$E_{avg,\ \text{conductor}} = \frac{P\phi}{60/N} = \frac{P\phi N}{60}$$

Now put in the speed from $f = PN/120$, that is $N = 120f/P$:

$$E_{avg,\ \text{conductor}} = \frac{P\phi}{60} \times \frac{120f}{P} = 2f\phi$$

The pole number has cancelled out. Each conductor gives an average emf of $2f\phi$ whatever the machine.

**One turn.** A turn has two conductors (two **coil sides**). If they are exactly one pole pitch apart, one sits under the middle of N while the other sits under the middle of S. Their emfs are equal and, going round the loop, they **add**. Average emf per turn $= 2 \times 2f\phi = 4f\phi$.

**From average to rms.** The emf is a sine wave. For a sine wave, rms = 0.707 × peak and average (over half a cycle) = 0.637 × peak, so rms ÷ average $= 0.707/0.637 = 1.11$. This ratio is called the **form factor**. So the rms emf per turn is $1.11 \times 4f\phi = 4.44f\phi$.

With $T$ turns all in series and all in step, the rms emf is $4.44\,f\,\phi\,T$. (This is the same 4.44 as in the transformer emf equation, $4.44 = 2\pi/\sqrt2$. Both machines are just flux changing through turns.)

That result assumes two perfect things: every coil spans exactly a pole pitch (**full pitch**), and all turns of a phase sit in one slot pair (**concentrated**). Real windings break both on purpose. The next two sections find out what each costs.

## Pitch factor: short pitching

![Full-pitched and short-pitched coils](fig:em5-pitch)

A **full-pitched** coil has its two sides exactly **one pole pitch (180° electrical)** apart. When one side is under the middle of a north pole, the other is under the middle of a south pole.

A **short-pitched (chorded)** coil spans **less** than 180°. It is short by an angle $\alpha$ (the **short-pitch angle**), so its span is $180° - \alpha$. Why would anyone do this? Two reasons: the end connections become shorter (less copper), and, as we will see, the harmonics drop sharply.

**Deriving the pitch factor.** Let each coil side have an rms emf $E$.

- In a full-pitch coil the two side emfs, taken round the loop, are exactly in step. The coil emf is $E + E = 2E$.
- In a short-pitch coil, side 2 reaches its pole centre $\alpha$ degrees earlier than it would in a full-pitch coil. So, taken round the loop, the two emfs are $\alpha$ apart in time. They add as two arrows of length $E$ with an angle $\alpha$ between them.

![The two coil-side emfs added as phasors: full pitch, short pitch, and the 5th harmonic](fig:em5-pitch-phasor)

Look at panel (b). Two equal arrows, tip to tail, make an isosceles triangle. The sum arrow makes an angle $\alpha/2$ with each of them. Drop each arrow onto the direction of the sum: each gives $E\cos(\alpha/2)$. So

$$E_{coil} = 2E\cos\frac{\alpha}{2}$$

The **pitch factor** is the fraction of the full-pitch emf that we keep:

$$k_p = \frac{\text{phasor sum}}{\text{plain sum}} = \frac{2E\cos(\alpha/2)}{2E} = \cos\frac{\alpha}{2}$$

### Why short pitching kills a chosen harmonic

The flux wave is not a perfect sine wave. It also has small **space harmonics**: a 5th harmonic is a ripple with 5 crests where the main wave has one. Because it has 5 times as many crests over the same distance, every **distance** on the stator is 5 times bigger in its electrical angle. So the same short pitch $\alpha$ is $5\alpha$ for the 5th harmonic, and $n\alpha$ for the $n$-th.

The two side emfs of the $n$-th harmonic are therefore $n\alpha$ apart, and the same triangle gives

$$k_{pn} = \cos\frac{n\alpha}{2}$$

To remove the $n$-th harmonic completely, make its two arrows point in opposite directions, so they cancel (panel c): $n\alpha = 180°$, which means $\cos(n\alpha/2) = \cos 90° = 0$. So $\alpha = 180°/n$.

The beauty is this: a short pitch that turns the 5th-harmonic arrows a full 180° turns the fundamental arrows only 36°, and $\cos 18° = 0.951$. The harmonic dies; the fundamental loses only 5 %.

```formula
$$\fx{k_p = \cos\frac{\alpha}{2}}, \qquad k_{pn} = \cos\frac{n\alpha}{2}\ \ \text{(for the }n\text{-th harmonic)}$$
Full pitch: $\alpha = 0$, $k_p = 1$. Coil span $= 180° - \alpha$.
To **remove** the $n$-th harmonic completely: $\cos\dfrac{n\alpha}{2} = 0$, so $\fx{\alpha = \dfrac{180°}{n}}$.
```

**Which harmonic do designers attack?** Not the 3rd. In a star-connected machine, the 3rd harmonics of the three phases are all in step (3 × 120° = 360°), so they cancel in every line voltage anyway. Removing the 3rd by pitching would need $\alpha = 60°$ and cost 13 % of the fundamental ($\cos 30° = 0.866$) for nothing. So designers aim between the **5th and 7th**, which is why the **5/6 pitch** (α = 30°) is so popular.

```example Worked example 3: removing the 7th harmonic
An alternator's coils are to be short-pitched so that the 7th-harmonic emf is zero. Find the short-pitch angle, the coil span and the fundamental pitch factor.
:::given remove $n = 7$
:::find $\alpha$, coil span, $k_{p1}$
:::idea Shorten the coil just so much that the harmonic's two sides cancel each other.
:::step $\fx{\alpha = 180°/n}$
$180 \div 7 = 25.7°$
:::step Coil span $= 180° - \alpha$
$180 - 25.7 = 154.3°$ electrical
:::step Fundamental: $\fx{k_p = \cos(\alpha/2)}$. Half the angle first
$25.7 \div 2 = 12.86°$
$\cos 12.86° = 0.975$
:::answer $\ans{\alpha = 25.7°,\ \text{span} = 154.3°,\ k_p = 0.975}$. Sense check: a smaller short pitch than for the 5th (36°), so the fundamental loses even less (2.5 %).
:::more **Scissors that cut off exactly one wave length of the unwanted ripple.**

**Wrong turns**
- Span = 25.7°.
- α = 180/7 used as pitch factor cos 25.7° = 0.90: half angle forgotten.
- 7 taken as "seventh part of 360".

**Why zero?** k_p7 = cos(7 · 25.7°/2) = cos 90° = 0 ✓. In words: over a span of 6/7 of a pole the 7th wave has exactly three full lengths; both coil sides see the same value and cancel.

**Span as a fraction:** 6/7. For the 5th: 4/5. For the 3rd: 2/3: (n − 1)/n ✓ easiest memory.

**Can one build it?** Only if the slots per pole are a multiple of 7. With 9 slots per pole one takes 8/9 (20°), or 7/9 (40°). So the real choice is limited.

**What of the 5th here?** cos(64.3°) = 0.434: also lowered.

**Why is the 3rd not chosen?** In a star winding it cancels in the line voltage by itself.

**Second gain:** shorter end turns: less copper, less loss.
:::remember **α = 180°/n.** Little loss for the fundamental.
```

```example Worked example 4: the popular 5/6 pitch
A coil spans $\given{5/6}$ of a pole pitch. Find the pitch factors for the fundamental, 5th and 7th harmonics.
:::given span $= 5/6 \times 180° = 150°$, so $\alpha = 180° - 150° = 30°$
:::find $k_{p1}$, $k_{p5}$, $k_{p7}$
:::idea A short pitch hits each harmonic n times as hard in angle. 5/6 weakens the 5th and the 7th together.
:::step Fundamental: $\cos(30/2)$
$\cos15° = 0.966$
:::step 5th: $\cos(5 \times 30/2)$
$5 \times 30 = 150$, $150 \div 2 = 75$
$\cos75° = 0.259$
:::step 7th: $\cos(7 \times 30/2)$
$7 \times 30 = 210$, $210 \div 2 = 105$
$\cos105° = -0.259$ (size 0.259; the minus only means the 7th comes out reversed)
:::answer $\ans{0.966,\ 0.259,\ 0.259}$. Both the 5th and the 7th drop to about a quarter, for only a 3.4 % loss of fundamental. That is why 5/6 pitch is so common.
:::more **A compromise between two noisy neighbours:** neither is silenced, both are quiet.

**Wrong turns**
- α = 5/6 · 180 = 150: that is the span.
- 5th: cos 15° · 5.
- −0.259 as a mistake: the sign only turns the harmonic.

**Second way with the span:** k_pn = sin(n · 150°/2): n = 1: sin 75° = 0.966 ✓; n = 5: sin 375° = sin 15° = 0.259 ✓.

**What comes out in volts?** If the field has 10% of 5th: phase emf 10% · 0.259/0.966 = 2.7% (before the distribution factor); with distribution 0.2 more: below 0.6%: practically a sine.

**3rd here:** cos 45° = 0.707: hardly touched: needs the star.

**11th and 13th:** cos 165° = −0.966, cos 195°: not weakened at all: "slot harmonics": they survive each short pitch by a whole number of slots. Cure: skewed slots or fractional m.

**5/6 is possible** if slots per pole are 6, 12, 18: 10 of 12 slots: most common design.
:::remember **k_pn = cos(nα/2), 5/6: α = 30°.**
```

```remember
**Short pitching:** shorter end connections (**saves copper**), **reduces harmonics** (better waveform), but slightly **reduces the fundamental emf**.
```

```watchout
- A coil can also be too **long**. A coil that spans **two** pole pitches (360° electrical) has both sides under poles of the **same** polarity at every instant. Its two side emfs cancel round the loop: $\alpha = -180°$, $k_p = \cos 90° = 0$. Always count the poles of the field first, then compare the coil span with one pole pitch.
- The minus sign of a pitch factor (like $\cos105°$) only flips the harmonic; for its **size** use the magnitude.
```

## Distribution factor: spreading the coils

A phase does not put all its turns into one slot pair. It spreads them over $m$ neighbouring slots under each pole (one phase belt). Why? A single huge slot would waste space and run hot; small slots spread round the stator use the iron and copper evenly.

But neighbouring slots are $\beta$ apart. So the coil in slot 2 reaches its peak $\beta$ later than the coil in slot 1, the coil in slot 3 another $\beta$ later, and so on. Their emfs are **not in step**, so again they add as arrows.

**Deriving the distribution factor.** Let each coil have an emf $E_c$. Draw the $m$ arrows tip to tail, each turned $\beta$ from the one before. They curve round like the steps of a spiral staircase seen from above. A set of equal arrows, each turned by the same angle, always has its corners on a **circle**. Call its centre O and its radius $r$.

![The coil emfs added as phasors: they lie on a circle, so the sum is a chord of it](fig:em5-distribution)

Now use one fact of geometry: **a chord that is seen from the centre at angle $a$ has length $2r\sin(a/2)$** (split it into two right-angled triangles, each with angle $a/2$ at O and hypotenuse $r$).

1. Each coil arrow is a chord seen at angle $\beta$ from O: $\;E_c = 2r\sin(\beta/2)$.
2. The sum arrow $E_R$ runs from the first tail to the last tip. It is a chord seen at angle $m\beta$: $\;E_R = 2r\sin(m\beta/2)$.
3. If the coils were all in one slot, their emfs would simply add: plain sum $= mE_c = 2mr\sin(\beta/2)$.

The **distribution factor** is the fraction we keep:

$$k_d = \frac{E_R}{mE_c} = \frac{2r\sin(m\beta/2)}{2mr\sin(\beta/2)} = \frac{\sin(m\beta/2)}{m\sin(\beta/2)}$$

The radius $r$ cancels, as it should: only the angles matter.

For the $n$-th harmonic, every angle is again $n$ times bigger (the same reason as for pitch), so $\beta$ becomes $n\beta$.

```formula
$$\fx{k_d = \frac{\sin(m\beta/2)}{m\,\sin(\beta/2)}}$$
$m$ = slots per pole per phase, $\beta$ = slot angle $= \dfrac{180°}{\text{slots per pole}}$.
For the $n$-th harmonic: $k_{dn} = \dfrac{\sin(nm\beta/2)}{m\sin(n\beta/2)}$.
Concentrated winding ($m = 1$): $k_d = 1$.
```

**Two quick checks of the formula.**
- $m = 1$: $k_d = \sin(\beta/2)/\sin(\beta/2) = 1$. One slot per phase per pole, nothing to spread, nothing lost ✓.
- For a three-phase belt, $m\beta = 60°$ always (one belt is a third of 180°). So the top of the fundamental formula is always $\sin 30° = 0.5$. As $m$ grows, $k_d$ falls only slowly, towards $0.5 \div (\pi/6) = 0.955$. Spreading costs at most about 4.5 % of the fundamental.

```example Worked example 5: winding factor of a 36-slot, 4-pole winding
A 3-phase, $\given{4\text{-pole}}$, $\given{36\text{-slot}}$ winding has its coils short-pitched by $\given{one\ slot}$. Find $k_d$, $k_p$ and $k_w$.
:::given 36 slots, 4 poles, 3 phases, short by 1 slot
:::find $k_d$, $k_p$, $k_w$
:::idea The coils of one phase do not lie in one slot and do not span a full pole. So their emfs are not quite in step, and a little is lost.
:::step Slots per pole
$36 \div 4 = 9$
:::step Slot angle $\fx{\beta = 180°/\text{slots per pole}}$
$180 \div 9 = 20°$
:::step Slots per pole per phase
$m = 9 \div 3 = 3$
:::step Top of $k_d$: $\sin(m\beta/2)$
$3 \times 20 = 60$, $60 \div 2 = 30$
$\sin30° = 0.5$
:::step Bottom of $k_d$: $m\sin(\beta/2)$
$20 \div 2 = 10$, $\sin10° = 0.1736$
$3 \times 0.1736 = 0.521$
:::step Divide
$0.5 \div 0.521 = 0.960$
:::step Short by one slot: $\alpha = \beta = 20°$. $\fx{k_p = \cos(\alpha/2)}$
$\cos10° = 0.985$
:::step $\fx{k_w = k_p k_d}$
$0.985 \times 0.960 = 0.945$
:::answer $\ans{k_d = 0.960,\ k_p = 0.985,\ k_w = 0.945}$. Sense check: both factors are a little below 1, so the winding keeps about 94 % of the "perfect" emf.
:::more **Three singers a little out of step:** together 2.88 times as loud as one, not 3.

**Wrong turns**
- β = 360/36 = 10°.
- m β/2 in the denominator too.
- Calculator in radian.
- k_p = cos 20°.
- k_w = 0.96 + 0.985.

**Second way for k_d, by arrows:** three arrows at −20°, 0°, 20°: sum 1 + 2 cos 20° = 2.879; ÷ 3 = 0.960 ✓. For m = 2: cos(β/2). Quicker than the formula for small m.

**Limit:** many slots: k_d → 3/π = 0.955. So for three phases it always lies between 0.955 and 1: a result of 0.8 is wrong.

**Single-phase machine** filling all slots (180° spread): 2/π = 0.637: that is why single-phase machines leave a third of the slots empty: (120°): 0.827.

**Change one thing:** short by 2 slots: k_p = cos 20° = 0.940; k_w = 0.902.

**This result (0.945)** comes back in example 7: do such factors once and carefully.
:::remember **k_w = k_p · k_d.**
```

```example Worked example 6: distribution factor for the 5th harmonic
For the same winding ($\given{m = 3}$, $\given{\beta = 20°}$), find the 5th-harmonic distribution factor.
:::given $m = 3$, $\beta = 20°$, $n = 5$
:::find $k_{d5}$
:::idea A small slot angle for the fundamental is five times as large for the 5th harmonic. Its three arrows nearly cancel.
:::step Top: $\sin(nm\beta/2)$
$5 \times 3 \times 20 = 300$, $300 \div 2 = 150$
$\sin150° = 0.5$
:::step Bottom: $m\sin(n\beta/2)$
$5 \times 20 = 100$, $100 \div 2 = 50$
$3 \times \sin50° = 3 \times 0.766 = 2.298$
:::step Divide
$0.5 \div 2.298 = 0.218$
:::answer $\ans{k_{d5} \approx 0.22}$, against $0.96$ for the fundamental. Distribution, too, cuts harmonics far more than the fundamental.
:::more **Marching in step:** the slow drum hides the little delays; the fast drum shows them.

**Wrong turns**
- n only above or only below.
- sin 150° taken as −0.5.
- k_d1 raised to the 5th power.

**By arrows:** angle between arrows 100°: 1 + 2 cos 100° = 0.653; ÷ 3 = 0.218 ✓.

**Together with the short pitch (20°):** k_p5 = cos 50° = 0.643: k_w5 = 0.14. The fundamental 0.945. A 5th of 20% in the flux wave leaves 20 · 0.14/0.945 = 3%.

**The 7th:** 1 + 2 cos 140° = −0.532: 0.177.

**The slot harmonics:** n = 2S/P ± 1 = 17 and 19: angle 340° = −20°: k_d = 0.96: fully there! ✓ no winding trick helps.

**Why do we care?** Harmonics in the voltage heat motors, disturb telephones, and in the motor's own field the 5th and 7th make crawling: chapter 6.

**GATE takes** the fundamental mostly; the harmonic as the 2-mark version: only write n into each angle.
:::remember **k_dn: put n in front of every β.**
```

```watchout
- Always work in **electrical** degrees. A one-slot short pitch on a 36-slot, 4-pole machine is $20°$ electrical, not $10°$ mechanical.
- $m$ is slots per pole **per phase**, not slots per pole.
- $k_d$ and $k_p$ are both less than 1, so $k_w$ is always below either of them.
```

## The emf equation and the winding factor

Now put the three pieces together.

1. A perfect winding (full pitch, concentrated) gives $4.44\,f\,\phi\,T_{ph}$ per phase, as derived above.
2. Short pitching keeps only the fraction $k_p$ of each coil's emf.
3. Spreading the coils keeps only the fraction $k_d$ of the belt's emf.

Both cuts act together, so they multiply. Their product is the **winding factor** $k_w$.

```formula
$$\fx{E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w}, \qquad \fx{k_w = k_p \times k_d}$$
$E_{ph}$ = rms emf per phase (V); $f$ = frequency (Hz); $\phi$ = flux per pole (Wb); $T_{ph}$ = turns per phase in series (some books write $N_{ph}$); $k_p$ = pitch factor, $k_d$ = distribution factor.
Turns = conductors ÷ 2. For the $n$-th harmonic: $E_n = 4.44\,(nf)\,\phi_n\,T_{ph}\,k_{pn}k_{dn}$.
```

Real windings give up a few per cent of emf ($k_w \approx 0.9$ to $0.96$) in return for a much cleaner waveform.

```example Worked example 7: the emf of an alternator
A 3-phase, $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$, star-connected alternator has $\given{36\ \text{slots}}$ with $\given{8\ \text{conductors per slot}}$, coils short-pitched by one slot. The flux per pole is $\given{0.025\ \text{Wb}}$. Find the phase and line emf.
:::given $P = 4$, $f = 50$ Hz, $S = 36$, 8 conductors/slot, $\phi = 0.025$ Wb, star
:::find $E_{ph}$, $E_{line}$
:::idea A transformer's emf formula, with two losses for short and spread coils. Count: conductors → turns → turns per phase.
:::step Winding factor (same winding as worked example 5)
$k_w = 0.945$
:::step Total conductors
$36 \times 8 = 288$
:::step Conductors per phase
$288 \div 3 = 96$
:::step Turns per phase (two conductors make one turn)
$T_{ph} = 96 \div 2 = 48$
:::step $\fx{E_{ph} = 4.44 f\phi T_{ph} k_w}$, one product at a time
$4.44 \times 50 = 222$
$222 \times 0.025 = 5.55$
$5.55 \times 48 = 266.4$
$266.4 \times 0.945 = 251.7$ V
:::step Star connection: line emf $= \sqrt3 \times$ phase emf
$1.732 \times 251.7 = 435.9$ V
:::answer $\ans{E_{ph} \approx 252\ \text{V},\ E_{line} \approx 436\ \text{V}}$. Sense check: without the winding factor it would be 266 V; the winding keeps about 94.5 % of it.
:::more **A chain of small shops, each with its own little loss.**

**Wrong turns**
- T = 288 or 96: conductors taken as turns: 503 V.
- k_w forgotten: 266 V: 5% high.
- √3 for delta.
- Divided by 2 for "4 poles, 2 parallel paths": only when it is said.

**Where does 4.44 come from?** One conductor cuts 2φ in each half cycle: mean emf 2fφ; per turn 4fφ; form factor 1.11: 4.44 ✓.

**Speed inside:** f = PN/120: at 1500 rpm. At 1200 rpm E falls to 201 V.

**Backward:** wanted 11 kV line: E_ph = 6351: T = 6351/(4.44 · 50 · 0.025 · 0.945) = 1211 turns: for so many turns the slots are too few: so a big machine has a larger flux.

**With a flux wave that has harmonics:** E = √(E₁² + E₃² + E₅²) per phase; in the line without the 3rd.

**Typical data given instead:** "sinusoidal B, peak 0.9 T, D and L": first the flux per pole = average B × pole area πDL/P, and the average is 2/π × peak. Together φ = 2B·D·L/P.
:::remember **E_ph = 4.44 f φ T k_w. Star: × √3.**
```

## The rotating magnetic field of a three-phase winding

So far the rotor's field made emf in the stator winding. Now turn it round: feed the stator winding with three-phase **currents**. The three phase windings stay still. Their currents only go up and down. Yet together they make a field that **spins** round the air gap at a steady speed. This is the heart of every induction motor and synchronous motor.

**Setting up the symbols.**
- $\theta$: a position round the air gap, in **electrical** degrees, measured from the axis of phase A.
- $\omega = 2\pi f$: the angular frequency of the supply (rad/s). $\omega t$ is the time angle.
- $F_m$: the peak mmf (ampere-turns) that one phase makes on its own axis when its current is at its peak.
- The three phase axes are **120° apart in space**, and the three currents are **120° apart in time**: $i_A \propto \cos\omega t$, $i_B \propto \cos(\omega t - 120°)$, $i_C \propto \cos(\omega t - 240°)$.

**Step 1: one phase alone makes a pulsating field.** A distributed phase winding sets up an mmf that is (nearly) a sine wave round the gap, with its crest on the phase axis. Its height follows the current:

$$F_A(\theta, t) = F_m\cos\omega t\,\cos\theta$$

This hump never moves. It only grows, shrinks, flips and grows again, like a guitar string vibrating in place. The same holds for B and C, on their own axes:

$$F_B = F_m\cos(\omega t - 120°)\cos(\theta - 120°), \qquad F_C = F_m\cos(\omega t - 240°)\cos(\theta - 240°)$$

**Step 2: split each pulsating wave into two moving waves.** Use the identity $\cos a\cos b = \frac12\cos(a - b) + \frac12\cos(a + b)$:

$$F_A = \tfrac12 F_m\cos(\theta - \omega t) + \tfrac12 F_m\cos(\theta + \omega t)$$
$$F_B = \tfrac12 F_m\cos(\theta - \omega t) + \tfrac12 F_m\cos(\theta + \omega t - 240°)$$
$$F_C = \tfrac12 F_m\cos(\theta - \omega t) + \tfrac12 F_m\cos(\theta + \omega t - 480°)$$

What is $\cos(\theta - \omega t)$? Its crest is where $\theta - \omega t = 0$, that is at $\theta = \omega t$. As time runs, the crest slides **forward** round the gap. It is a wave that **travels** forward. In the same way $\cos(\theta + \omega t)$ travels **backward**. So each pulsating field is really two half-size waves running in opposite directions, like two equal crowds walking opposite ways round a stadium.

**Step 3: add the three phases.**
- The **forward** halves are identical in all three phases (the 120° shifts in space and in time cancel each other). They add up: $3 \times \frac12 F_m = \frac32 F_m$.
- The **backward** halves are $\cos(x)$, $\cos(x - 240°)$ and $\cos(x - 480°) = \cos(x - 120°)$, with $x = \theta + \omega t$. Three equal waves 120° apart add to **zero**, just as three equal pulls 120° apart on a ring leave it still.

```formula
$$\fx{F(\theta, t) = \frac32\,F_m\cos(\theta - \omega t)}$$
A field of **constant size** $1.5F_m$ that rotates.
Its speed, the **synchronous speed** ($f$ = supply frequency, $P$ = poles):
$$\fx{N_s = \frac{120f}{P}}\ \text{rpm}$$
```

**Step 4: the speed.** The crest sits at $\theta = \omega t$. In one cycle of the supply, $\omega t$ goes through 360°, so the crest moves 360° **electrical**, that is, one pole pair. A pole pair is $2/P$ of the way round the machine. So in one second the field makes $f \times \frac{2}{P}$ revolutions, and in one minute $60 \times \frac{2f}{P} = \frac{120f}{P}$. This is the same $f = PN/120$ we derived at the start, read backwards: the field turns exactly as fast as a rotor would have to turn to generate frequency $f$.

**Seeing it in pictures.** Take three instants and add the phase mmfs as arrows along their axes. Each arrow's length is its current (a negative current means the arrow points backwards along its axis).

![Adding the three phase mmfs at ωt = 0°, 60° and 120°: the sum keeps its length and turns with ωt](fig:em5-rmf-steps)

- At $\omega t = 0°$: $i_A = 1$, $i_B = i_C = -\frac12$. The sum points along axis A, length 1.5.
- At $\omega t = 60°$: the sum points 60° further round, still length 1.5.
- At $\omega t = 120°$: it points along axis B.

The same story as waves in space: each phase wave only grows and shrinks in place, but their sum is a wave of fixed height whose crest moves along with $\omega t$.

![The three phase mmf waves and their sum at ωt = 0° and ωt = 60°](fig:em5-rmf-wave)

```example Worked example 8: the field at one instant
For a balanced 3-phase winding, find the size and direction of the resultant mmf at $\given{\omega t = 90°}$, in terms of $F_m$.
:::given $\omega t = 90°$; axes A at 0°, B at 120°, C at 240°
:::find size and direction of the resultant
:::idea Three coils, three currents at one instant. Draw three arrows and add them: always 1.5 times one, and it has turned.
:::step Currents (per unit): $i_A = \cos 90°$
$i_A = 0$
:::step $i_B = \cos(90° - 120°) = \cos(-30°)$
$i_B = 0.866$
:::step $i_C = \cos(90° - 240°) = \cos(-150°)$
$i_C = -0.866$
:::step Phase C is negative, so its arrow points opposite to 240°, that is along 60°. Now add the arrows: B is 0.866 along 120°, C is 0.866 along 60°. Horizontal parts
$0.866\cos120° + 0.866\cos60° = -0.433 + 0.433 = 0$
:::step Vertical parts
$0.866\sin120° + 0.866\sin60° = 0.75 + 0.75 = 1.5$
:::answer $\ans{1.5F_m \text{ along } 90°}$. Sense check: the field points along $\theta = \omega t = 90°$ and has the same size, $1.5F_m$, as at every other instant ✓.
:::more **Three friends pull a ring with ropes, each getting stronger and weaker in turn:** the ring goes round in a circle.

**Wrong turns**
- 0.866 + 0.866 = 1.73: added without direction.
- C drawn at 240° with a negative value forgotten: then the sum is 0.866 at 180°.
- "F_m along A".

**Second way:** rule: the crest lies on the axis of the phase whose current is at its peak at that moment, and it has turned as far as ωt: 90° ✓. At 0°: on A.

**Always 1.5:** for q phases: q/2. With two phases at 90°: 1.0.

**Change one thing**
- Two currents exchanged: turns the other way.
- One phase open: the two others carry equal and opposite current: field only beats: "single phasing": motor hums and does not start.
- All three currents equal and in phase (zero sequence): sum zero: 1 + 1 + 1 at 120° ✓ no field.

**A GATE classic:** at the moment i_A = I_m, i_B = i_C = −I_m/2: 1.5 F_m along A.
:::remember **1.5 F_m, turning with ωt.**
```

```example Worked example 9: how fast does the field turn?
A 3-phase, $\given{6\text{-pole}}$ motor is fed at $\given{60\ \text{Hz}}$. Find the synchronous speed, and the angle the field turns through in $\given{1\ \text{ms}}$, in mechanical and electrical degrees.
:::given $P = 6$, $f = 60$ Hz, $t = 0.001$ s
:::find $N_s$; angle turned in 1 ms
:::idea Per cycle the field moves on by one pole pair. Three pole pairs: a third of a turn.
:::step $\fx{N_s = 120f/P}$
$120 \times 60 = 7200$
$7200 \div 6 = 1200$ rpm
:::step Revolutions per second
$1200 \div 60 = 20$ rev/s
:::step Mechanical degrees per second
$20 \times 360 = 7200°$/s
:::step In 1 ms
$7200 \times 0.001 = 7.2°$ mechanical
:::step Electrical: $\fx{\theta_e = (P/2)\theta_m}$
$3 \times 7.2 = 21.6°$ electrical
:::answer $\ans{N_s = 1200\ \text{rpm};\ 7.2° \text{ mechanical} = 21.6° \text{ electrical in 1 ms}}$. Sense check: $\omega t = 360 \times 60 \times 0.001 = 21.6°$, and the crest moves exactly with $\omega t$ ✓.
:::more **A big clock whose hand must pass three pairs of marks for one cycle-turn.**

**Wrong turns**
- 60 · 60/3 = 1200 ✓, but 120 · 60/3 = 2400: poles and pairs mixed.
- 7.2° called electrical.
- 50 Hz by habit: 1000 rpm.

**Second way:** in electrical degrees every machine is the same: 360° per cycle: 1 ms of 16.67 ms = 21.6° ✓; mechanical = that ÷ 3.

**Speed at the bore:** diameter 0.3 m: 0.3 · π · 20 = 18.8 m/s.

**In a linear motor** the same field runs straight: v = 2 · pole pitch · f: with 10 cm pitch and 60 Hz 12 m/s: metro trains, magnetic levitation.

**When harmonics exist:** the 5th runs at N_s/5 backward, the 7th at N_s/7 forward.

**An observer on the rotor** (slip 4%) sees only 0.86° electrical per ms.

**Question often added:** how long for one full turn? 50 ms.
:::remember **N_s = 120f/P. Electrical = pole pairs × mechanical.**
```

**Reversing the field.** Swap any two supply lines, say B and C. Now B's current lags by 240° instead of 120°. Redo step 3: it is now the **backward** halves that line up and the forward halves that cancel. The field turns the other way. That is how every three-phase motor is reversed.

**Other numbers of phases.** The same reasoning works for $q$ phases spaced evenly: the forward halves add to $\frac{q}{2}F_m$ and the backward halves cancel.
- **Two-phase** (axes 90° apart, currents 90° apart): $F_m\cos\omega t\cos\theta + F_m\sin\omega t\sin\theta = F_m\cos(\theta - \omega t)$. A rotating field of size $F_m$.
- **Single phase**: one forward half and one backward half, each $\frac12F_m$, and nothing cancels the backward one. No net rotation: the field only pulses. That is why a plain single-phase induction motor is **not self-starting**.

```remember
- Balanced 3-phase winding + balanced 3-phase currents → field of constant size **1.5 $F_m$**, rotating at $N_s = 120f/P$.
- $q$-phase winding: size $\frac{q}{2}F_m$. Two-phase: $F_m$. Single-phase: pulsating, does not rotate.
- Swap any two lines → the field reverses.
- If the currents are unbalanced, the backward halves no longer cancel fully and the field becomes uneven (bigger in some directions than others).
```

## Constructional features and what they fix

The exam likes to match a feature to its machine and to the problem it solves. Each one makes sense once you see what it does.

![Damper bars in a salient pole, skewed rotor bars, and a compensating winding in a DC pole face](fig:em5-construction)

**Damper bars (synchronous machines).** Copper or brass bars are set into slots in the rotor pole faces and joined at both ends by rings, forming a small cage. At exactly synchronous speed the rotor and the rotating field move together, so the bars see no change of flux and carry no current: they do nothing. But if the rotor starts to swing back and forth about synchronous speed (**hunting**, like a car bouncing on soft springs), the field slips past the bars, currents are induced in them, and by Lenz's law these currents oppose the swinging. They act like a shock absorber. The same cage also lets a synchronous motor **start** as an induction motor.

**Skewed rotor slots (induction motors).** The rotor bars are slanted along the rotor, usually by about one slot pitch. Without skew, at some positions the rotor teeth line up with the stator teeth, the air-gap reluctance is lowest there, and the rotor tends to stick and refuse to start (**cogging**, or magnetic locking; the next lesson shows why iron pulls itself to the low-reluctance position). With skew, each bar is partly over a tooth and partly over a slot at every position, so the reluctance hardly changes as the rotor turns. Skewing also reduces **slot harmonics** and humming **noise**. The small cost: a slanted bar is like a coil spread evenly over the skew angle $\gamma$, so (by the distribution idea with very many very small steps) its emf falls by the **skew factor** $k_{sk} = \dfrac{\sin(\gamma/2)}{\gamma/2}$, with $\gamma$ in radians. For a skew of 20° (0.349 rad): $\sin10° \div 0.1745 = 0.1736 \div 0.1745 = 0.995$, a loss of only 0.5 %.

**Compensating winding (DC machines).** Conductors are placed in slots in the main pole faces and connected in series with the armature. Under each pole they carry current in the **opposite** direction to the armature conductors facing them. Their mmf cancels the armature's cross-magnetising mmf under the pole face, so the flux stays even and does not crowd to one tip (**armature reaction**). Because it is in series, it tracks the load automatically. It is used on large DC machines with heavy or suddenly changing loads, where uneven flux could cause flashover at the commutator.

**Interpoles (DC machines).** Small, narrow poles between the main poles, also in series with the armature. They act only in the zone where coils are being commutated, cancelling the reactance voltage there so that the current reverses cleanly: **sparkless commutation**.

```remember
| Feature | Machine | Problem reduced |
|---|---|---|
| **Damper bars** (in the pole faces) | synchronous | **hunting**; also start a synchronous motor |
| **Skewed rotor slots** | induction motor | **cogging (magnetic locking)**, slot harmonics, noise |
| **Compensating winding** (in the pole faces) | DC machine | **armature reaction** (flux distortion under the poles) |
| **Interpoles** | DC machine | sparking at the brushes (**commutation**) |
| **Short pitching, distributed winding** | AC machines | **harmonics** in the emf |
```

```watchout
Compensating winding and interpoles are **both** in series with the armature of a DC machine, so they are easy to mix up. The compensating winding sits **in the main pole faces** and fights armature reaction; interpoles sit **between** the main poles and help commutation.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $\theta_e = (P/2)\theta_m$; $f = PN/120$; pole pitch = 180° electrical.
- Slot angle $\beta = 180°P/S$; $m = S/(3P)$.
- $E = 4.44 f\phi T_{ph}k_w$, $k_w = k_pk_d$ (4.44 = 4 × form factor 1.11).
- $k_p = \cos(\alpha/2)$; remove the $n$-th harmonic with $\alpha = 180°/n$ (5th: 36°, 7th: 25.7°).
- 5/6 pitch: $k_{p1} = 0.966$, 5th and 7th cut to about 0.26.
- $k_d = \sin(m\beta/2)/(m\sin(\beta/2))$, $\beta = 180°/\text{slots per pole}$.
- Distributed winding and short chording: **better waveform, slightly lower emf**.
- 3-phase winding: rotating field of constant size $1.5F_m$ at $N_s = 120f/P$; swap two lines to reverse.
- Damper bars → hunting; skewing → cogging; compensating winding → armature reaction; interpoles → commutation.
```

**Typical GATE-style question:** *"Distributed winding and short chording in AC machines result in…"* The answer is a **reduction of harmonics and a slight reduction in the fundamental emf** (better waveform, lower emf).
