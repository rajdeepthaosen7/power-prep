A three-phase motor has three lines, so the first idea is three wattmeters. But most motors have only three wires and no neutral. Where would the other end of each pressure coil go? While solving that small problem, engineers found something better: two meters are enough, whatever the load. And the two readings tell you the power factor as a gift.

## How many wattmeters?

Join the free ends of all three pressure coils to **any** common point. The three readings still add up to the total power, whatever that point's voltage is (we prove it below). So choose the point cleverly: put it **on one of the lines**. The wattmeter in that line now has both ends of its PC on the same wire. Its voltage is zero, so it reads zero, and you can put it back in the cupboard.

The same trick saves one meter in any system. That is **Blondel's theorem**.

```definition
**Blondel's theorem:** in a system of $n$ wires, the total power can be measured with **$n - 1$** wattmeters. Each has its CC in one line; all PCs end on the line that has no CC.
```

```remember
| System | Wattmeters (balanced or not) |
|---|---|
| 1-phase, 2-wire | 1 |
| 3-phase, **3-wire** | **2** |
| 3-phase, **4-wire** (unbalanced) | **3** |

If the load is known to be **balanced**, one wattmeter on one phase is enough: multiply by 3.
```

## Two-wattmeter method: why the sum is the total power

![Two wattmeters on a three-wire load](fig:me3-two-circuit)

Meter 1 has the current $i_R$ and the voltage $v_R - v_B$. Meter 2 has the current $i_Y$ and the voltage $v_Y - v_B$. Add them:

$$W_1 + W_2 = i_R(v_R - v_B) + i_Y(v_Y - v_B) = i_Rv_R + i_Yv_Y - v_B(i_R + i_Y)$$

With only three wires, whatever goes in must come out: $i_R + i_Y + i_B = 0$, so $-(i_R + i_Y) = i_B$. Put that in:

$$W_1 + W_2 = v_Ri_R + v_Yi_Y + v_Bi_B = \text{total power}$$

We never said the load was balanced, or star, or even that the voltages were equal. So the method is right for **any** three-wire load, balanced or unbalanced.

## Readings for a balanced load

Now make the load balanced, and see what each meter shows. Each wattmeter reads (its voltage) × (its current) × cos(angle between them), so we only need two angles. Take the picture slowly.

![Where the 30° comes from](fig:me3-two-phasor)

1. Each line current lags its **own phase voltage** by $\phi$. So $I_R$ is $\phi$ behind $V_R$.
2. But meter 1's voltage is $V_{RB} = V_R - V_B$, and that is $30°$ behind $V_R$. So the angle between $V_{RB}$ and $I_R$ is $30° - \phi$.
3. Meter 2's voltage is $V_{YB} = V_Y - V_B$, and that is $30°$ **ahead** of $V_Y$. $I_Y$ is $\phi$ behind $V_Y$. So the angle is $30° + \phi$.

The two 30° angles are just the angles between line and phase voltages. One helps and one hurts, and that is why the two readings differ.

```formula
$$W_1 = V_LI_L\cos(30^\circ - \phi), \qquad W_2 = V_LI_L\cos(30^\circ + \phi)$$
$$W_1 + W_2 = \sqrt3V_LI_L\cos\phi = P, \qquad W_1 - W_2 = V_LI_L\sin\phi$$
$$\tan\phi = \sqrt3\,\frac{W_1 - W_2}{W_1 + W_2}, \qquad Q = \sqrt3\,(W_1 - W_2)$$
```

(Expand the two cosines and add: the $\sin$ parts cancel and $2\cos30° = \sqrt3$ is left. Subtract: the $\cos$ parts cancel and $2\sin30° = 1$ is left.)

```example The two readings from V, I and the angle
A balanced load takes 20 A at 415 V (line values) with a power factor angle of 30° lagging. What do the two wattmeters read?
:::given $\given{V_L = 415}$ V, $\given{I_L = 20}$ A, $\given{\phi = 30°}$
:::find $W_1$ and $W_2$
:::idea One meter sees the angle 30° smaller, the other 30° larger.
:::step Multiply volts and amperes.
$415 \times 20 = 8300$
:::step First angle: $30° - 30° = 0°$.
$W_1 = 8300 \times \cos0° = 8300$ W
:::step Second angle: $30° + 30° = 60°$.
$W_2 = 8300 \times \cos60° = 4150$ W
:::answer $\ans{8300\ \text{W and } 4150\ \text{W}}$
One is exactly twice the other. Keep this in mind for the next section.
:::more **Two people carry a plank on a slope:** the lower one carries more.

**Wrong turns**
- Phase voltage 240 V.
- W₁ = 8300 × cos 30° for both: that is only at pf 1.
- Sum = 3 × something: total 12,450 W ✓ = √3 × 415 × 20 × 0.866.

**Table by heart**

| φ | pf | W₂/W₁ |
|---|---|---|
| 0° | 1 | 1 |
| 30° | 0.866 | ½ |
| 60° | 0.5 | 0 |
| 90° | 0 | −1 |

**Which one is larger?** With a lagging load the one in the leading phase of the pair; for leading load they exchange: so from two readings one cannot tell lead from lag without knowing the phase order.

**Why do two meters suffice?** Three wires: i₁ + i₂ + i₃ = 0: one wire is the return for the others (Blondel: n − 1 meters): works for unbalanced loads as well; only the pf formula needs balance.
:::remember **V_L I_L cos(30° ∓ φ). φ = 30°: 2 to 1.**
```

## How the readings change with power factor

Start at pf 1 and slowly make the load more inductive. Watch the two curves.

![The two readings as the angle grows](fig:me3-twowatt)

- **pf 1** ($\phi = 0$): both angles are 30°. **Equal** readings.
- **pf 0.866** ($\phi = 30°$): angles 0° and 60°. One is **twice** the other.
- **pf 0.5** ($\phi = 60°$): the second angle is 90°. That meter reads **zero**.
- **below 0.5**: the second angle passes 90°, its cosine is negative, and the pointer tries to go backwards.
- **pf 0** ($\phi = 90°$): angles −60° and 120°. **Equal and opposite**, total zero.

```remember
Equal: pf **1**. Two to one: pf **0.866** ($\phi = 30° = \pi/6$ rad). One zero: pf **0.5**. One negative: pf **below 0.5**. Equal and opposite: pf **0**.
```

When a meter goes backwards, reverse one of its coils, read it, and count that reading as **negative**. If the meters show 4 kW and 3 kW, and the 3 kW came after reversing, the total is $4 - 3 = 1$ kW.

```example Readings 100 W and 250 W
:::given
$W_1 = 250$ W, $W_2 = 100$ W (balanced load).
:::find
Power factor.
:::idea The two readings only differ because of φ. So their difference over their sum tells the pf.
:::step Difference and sum
$\dfrac{250 - 100}{250 + 100} = \dfrac{150}{350} = 0.4286$
:::step Multiply by $\sqrt3$
$1.732\times0.4286 = 0.742$
:::step $\phi = \tan^{-1}0.742$
$36.6^\circ$
:::step $\cos36.6^\circ$
$0.803$
:::answer
pf = 0.803. (Total power 350 W.)
:::more **The quarrel compared with the sum:** the more they differ, the worse the pf.

**Wrong turns**
- √3 forgotten: 0.919.
- Sum over difference.
- 100/250 = 0.4 taken as the pf.

**By ratio r = W₂/W₁ = 0.4:** pf = (1 + r)/(2√(1 − r + r²)) = 1.4/(2 × 0.872) = 0.803 ✓: without angle: good for the calculator-poor.

**Estimate:** ratio ½ → 0.866, 0 → 0.5: 0.4 → about 0.8 ✓.

**If the 100 W was read after reversing a coil:** −100: tan φ = √3 × 350/150 = 4.04: pf 0.24; sum 150 W: the sentence "after reversing" changes all.

**Q:** √3 × 150 = 260 VAr; S = 436 VA ✓ 350/436 = 0.803.

**Lagging or leading?** Not decidable from these data: "0.803" only.

**In the laboratory** this is the test of an induction motor at no load: one reading negative as pf is below 0.5.
:::remember **tan φ = √3(W₁ − W₂)/(W₁ + W₂).**
```

```example Readings from power and pf
:::given
Balanced load: 5 kW at pf 0.707 ($\phi = 45^\circ$, $\tan\phi = 1$).
:::find
Each reading.
:::idea Sum and difference are known, so each is half of their sum and difference.
:::step Sum
$W_1 + W_2 = 5$ kW
:::step From $\tan\phi$: $W_1 - W_2 = (W_1 + W_2)\tan\phi/\sqrt3$
$5\times1/1.732 = 2.887$ kW
:::step Add the two equations and halve
$W_1 = (5 + 2.887)/2 = 3.94$ kW
:::step Subtract
$W_2 = 5 - 3.94 = 1.06$ kW
:::answer
3.94 kW and 1.06 kW.
:::more **Two numbers with known sum and difference:** a primary-school riddle.

**Wrong turns**
- 5 × 0.707 = 3.54 for one.
- Difference = 5 × √3.
- Both 2.5.

**By angles:** V_LI_L = 5/(1.732 × 0.707) = 4.083 kVA: cos 15° × 4.083 = 3.94 ✓; cos 75° × 4.083 = 1.06 ✓: second way: 45 ∓ 30.

**Ratio:** 0.268 = tan 15° = 2 − √3 ✓.

**With pf 0.707 leading:** the same numbers, exchanged.

**Border of zero:** φ = 60°: 5 and 0. Beyond: one negative.

**When the load doubles** at the same pf: both double: ratio tells pf, sum tells power: two independent messages: this is the beauty of the method.

**Q = √3 × 2.887 = 5** ✓ equal to P at 45°.

**One-wattmeter method:** read twice with a switch: only for constant balanced loads.
:::remember **pf 1: equal. pf 0.5: one shows zero.**
```

## Reactive power with one wattmeter

One more trick, asked by GATE. In a balanced system put the CC in line R and the PC between the **other two** lines, Y and B. The voltage $V_{YB}$ is at 90° to $V_R$, and it is $\sqrt3$ times as big as a phase voltage. So the angle to $I_R$ is $90° - \phi$, and $\cos(90° - \phi) = \sin\phi$. The wattmeter now shows **reactive** power.

```formula
CC in R, PC across Y and B: reading $= V_LI_L\sin\phi$. Total reactive power $Q = \sqrt3 \times$ reading.
```

## How the exam asks it

- $n$ wires: $n - 1$ wattmeters. Three-wire: 2, balanced or unbalanced. Four-wire: 3.
- $P = W_1 + W_2$; $\tan\phi = \sqrt3(W_1 - W_2)/(W_1 + W_2)$. Do not forget the $\sqrt3$.
- Equal, 2:1, one zero, equal and opposite: pf 1, 0.866, 0.5, 0.
- Reversed coil: subtract that reading.

**Typical GATE-style question:** In the two-wattmeter method on a balanced load, one wattmeter reads zero. The power factor is (A) 1 (B) 0.866 (C) 0.5 (D) 0. Answer: (C)
