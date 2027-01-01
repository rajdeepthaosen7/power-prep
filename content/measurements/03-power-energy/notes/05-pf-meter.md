So far we have needed a wattmeter to find power and some arithmetic to find the power factor. Two practical wishes are left. Can a pointer show the **power factor directly**? And if there is no wattmeter in the store, can we find the power with **three plain voltmeters**? Both answers are short, and both are nice pieces of thinking. The APSC syllabus names power factor measurement.

## The power factor meter
<!-- gate: skip -->

You could read a wattmeter, a voltmeter and an ammeter, and divide: $\cos\phi = \dfrac{W}{VI}$. But if the voltage changes while you read, the answer is wrong. A switchboard operator wants one needle that shows the pf and **nothing else**, whether the current is 10 A or 100 A.

That is hard for every meter we have built. In each one, more current pushes harder against a **spring**, so the angle changes with the current. The idea that solved it: **take the spring away**, and let two pushes fight each other. If both pushes grow with the current, the current cancels, and only the ratio is left.

![Power factor meter with crossed coils](fig:me3-pf-meter)

It is a dynamometer with **two** moving coils fixed at 90° to each other on one spindle.

- The **fixed coils** carry the load current $I$.
- **Coil A** is joined to the supply through a resistance $R$, so its current is **in step with $V$**. Its push goes with $I\cos\phi$.
- **Coil B** is joined through an inductance $L$, so its current is **90° behind $V$**. Its push goes with $I\cos(90° - \phi) = I\sin\phi$.
- The coils are connected so that the two pushes are **opposite**. There is no spring.

The strength of each push also depends on how the coil is turned: as the pair turns by $\theta$, A's push goes with $\sin\theta$ and B's with $\cos\theta$. The pair stops where the two are equal:

$$VI\cos\phi\,\sin\theta = VI\sin\phi\,\cos\theta \quad\Rightarrow\quad \tan\theta = \tan\phi \quad\Rightarrow\quad \theta = \phi$$

$V$ and $I$ have cancelled. **The needle turns through the phase angle itself**, and the scale is marked with its cosine: 1 in the middle, lagging on one side and leading on the other.

Two things follow from this story.

- With no spring, nothing brings the needle back. With the supply off, it stays **anywhere**.
- Coil B needs $\omega L = R$, so the meter is right only at **its own frequency**. The three-phase type gets its two different phases from the lines themselves and needs no $L$, so frequency does not matter much there.

```remember
**Power factor meter** (crossed-coil dynamometer): fixed coils carry the load current; two moving coils at 90°, one through **R**, one through **L**; **no control spring**. At balance the deflection equals the phase angle, $\theta = \phi$. When it is switched off the pointer can rest at any position.
```

A **synchroscope**, used before joining a generator to the bus-bars, is a close cousin: it shows the angle between two voltages, and its needle turns if their frequencies differ.

## The three-voltmeter method

Put a known resistance $R$ in series with the load, and take three voltages: $V_1$ across the whole, $V_2$ across $R$, and $V_3$ across the load.

![Three-voltmeter method: circuit and phasors](fig:me3-three-volt)

Why does this give the power? A resistor's voltage is always in step with its current. So $V_2$ **points along the current**: it is an ammeter and a direction sign in one. The load voltage $V_3$ leads it by $\phi$. The supply voltage $V_1$ is their sum. We know all three sides of a triangle, so we know its angles:

$$V_1^2 = V_2^2 + V_3^2 + 2V_2V_3\cos\phi$$

The current is $I = V_2/R$, and the load's power is $P = V_3I\cos\phi = \dfrac{V_2V_3\cos\phi}{R}$. The equation above already contains $2V_2V_3\cos\phi$, so just substitute.

```formula
$$P = \frac{V_1^2 - V_2^2 - V_3^2}{2R}, \qquad \cos\phi = \frac{V_1^2 - V_2^2 - V_3^2}{2V_2V_3}$$
($V_1$ supply, $V_2$ across the known $R$, $V_3$ across the load.)
```

```example Three voltmeters (GATE 2025)
An RL load is fed through a 2 Ω resistor. The voltmeters read 200 V (source), 9 V (resistor) and 199 V (load). Find the power taken by the load.
:::given $\given{V_1 = 200}$ V, $\given{V_2 = 9}$ V, $\given{V_3 = 199}$ V, $\given{R = 2\ \Omega}$
:::find $P$
:::idea Three voltages make a triangle, and its angle is the load's angle. No wattmeter is needed.
:::step Difference of the two big squares: $(a - b)(a + b)$.
$200^2 - 199^2 = 1 \times 399 = 399$
:::step Take away $V_2^2$.
$399 - 81 = 318$
:::step Divide by $2R = 4$.
$318/4 = 79.5$ W
:::answer $\ans{79.5\ \text{W}}$
The current is $9/2 = 4.5$ A, so the pf is $79.5/(199 \times 4.5) \approx 0.09$: a nearly pure inductor.
:::more **Three sides of a triangle tell its angles:** no protractor needed.

**Wrong turns**
- 200 − 199 = 1 V, "so 9 V does not fit": arrows!
- Division by R only: 159: the 2 comes from the cosine rule.
- P of source: load + resistor: 79.5 + 40.5 = 120 W ✓ a check: 200 × 4.5 × cos: pf 0.133.

**Where does it come from?** V₁² = V₂² + V₃² + 2V₂V₃cos φ and P = V₃·(V₂/R)·cos φ ✓: insert: done.

**How exact is it?** If V₃ were read as 198 instead of 199: 40000 − 81 − 39204 = 715: 178.8 W: **more than double**: so for very inductive loads the method is terribly sensitive: choose R so that V₂ ≈ V₃.

**Twin:** three ammeters: P = (I₁² − I₂² − I₃²)·R/2: resistor in parallel with the load: no loss of voltage.

**Where used?** In laboratories without a wattmeter and for small loads; never in practice today, but a classic in exams.
:::remember **P = (V₁² − V₂² − V₃²)/2R.** Use a² − b² = (a − b)(a + b).
```

The weak point shows in this example. The answer comes from the small difference of large squares, so a 1 V mistake in one reading ruins it. That is why the method is used only when no wattmeter is at hand. It works best when $V_2$ and $V_3$ are about equal.

The **three-ammeter method** is the same idea turned sideways: a known $R$ in **parallel** with the load, and $P = \dfrac{R}{2}\left(I_1^2 - I_2^2 - I_3^2\right)$, with $I_1$ the total, $I_2$ in $R$ and $I_3$ in the load.

## Measuring frequency
<!-- gate: skip -->

The pointer meter on a switchboard that shows 49.8 or 50.2 Hz often has no pointer at all.

- **Vibrating-reed meter.** A row of thin steel strips stands beside an electromagnet fed from the supply. Each strip has its own natural speed, like the strings of a harp, and the one that matches the supply shakes the most. You read the number under the blurred strip. The magnet pulls **twice** in every cycle, so a strip marked 50 Hz really swings 100 times a second.
- **Digital counter.** Count the cycles for exactly one second. (Chapter 5.)
- **Wien's bridge.** Balances at only one frequency. (Chapter 2.)

## How the exam asks it

- Power factor meter: crossed moving coils, one through R and one through L, no spring, $\theta = \phi$.
- Three voltmeters: $P = (V_1^2 - V_2^2 - V_3^2)/2R$.
- Frequency: vibrating reed, digital counter, Wien's bridge.

**Typical GATE-style question:** The control torque in a dynamometer power factor meter is provided by (A) a spring (B) gravity (C) eddy currents (D) no separate control device; the two crossed coils balance each other. Answer: (D)
