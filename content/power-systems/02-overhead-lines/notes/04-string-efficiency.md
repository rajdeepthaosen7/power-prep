## Why the voltage is not shared equally

If a string of identical discs were alone in space, each disc would take an equal share of the voltage, like identical resistors in series. But the string hangs right next to a big earthed steel tower, and that changes everything.

Each disc is two metal parts with porcelain between them, so it acts like a capacitor $C$ (its **self capacitance**). Each metal link between two discs is also a piece of metal near the earthed tower, so it has a small capacitance $C_1$ to the tower (the **shunt capacitance**). Let $m = \dfrac{C_1}{C}$; on real towers $m$ is about 0.1.

![Equivalent circuit of a three-disc string: self capacitance C for each disc and shunt capacitance mC from each link to the tower](fig:c-ps2-string)

### Following the current

On AC, a capacitor passes a current $I = \omega C V$. Charging current enters the string from the live conductor at the bottom and flows up towards the earthed cross-arm. On the way, at every link, some of it **leaks off sideways** to the tower through the shunt capacitance.

Think of a hose with small holes along it. The section nearest the tap carries all the water: the water for the end of the hose **plus** all the water that will leak out of the holes. Here the "tap" is the line conductor, so the disc **nearest the line** carries the most current. A capacitor with more current through it has more voltage across it ($V = I/\omega C$). So the line-end disc is the most stressed.

### Working it out for three discs

Number the discs from the cross-arm (top, disc 1) down to the line (disc 3). The cross-arm is at earth, so link 1 is at voltage $V_1$ above earth, and link 2 is at $V_1 + V_2$.

**At link 1:** the current through disc 2 (coming up) splits into the current through disc 1 and the current through the shunt to the tower:

$$\omega C V_2 = \omega C V_1 + \omega (mC) V_1 \quad\Rightarrow\quad V_2 = V_1(1 + m)$$

**At link 2:** the current through disc 3 splits into disc 2's current and the shunt current at link 2, which sees $V_1 + V_2$ to earth:

$$\omega C V_3 = \omega C V_2 + \omega (mC)(V_1 + V_2)$$
$$V_3 = V_1(1+m) + m\,V_1(2 + m) = V_1(1 + 3m + m^2)$$

Each step down the string adds another leak, so each disc carries a little more than the one above it.

```formula
Numbering from the cross-arm (top) down to the line:
- 2 discs: $V_2 = V_1(1 + m)$; $V = V_1 + V_2 = V_1(2 + m)$.
- 3 discs: $V_2 = V_1(1 + m)$, $V_3 = V_1(1 + 3m + m^2)$.
- **String efficiency** $\eta = \dfrac{\text{voltage across the whole string}}{n \times \text{voltage across the disc nearest the line}} \times 100\% = \dfrac{V}{n\,V_n} \times 100\%$.
- Here $V$ is the voltage of the conductor to earth: the **phase voltage** $V_L/\sqrt3$ for a three-phase line.
```

**What the efficiency means.** A string of $n$ discs could safely hold $n$ times the voltage one disc can hold, **if** they shared equally. But the line-end disc reaches its limit first. String efficiency says what fraction of that ideal you actually get. At 80% efficiency, a third of a disc's worth of porcelain in a 3-disc string is doing nothing useful.

```example Worked example 1: two-disc string, m = 1
Two identical discs, each of capacitance $C$, form a string. The link to earth capacitance is also $C$. Find the string efficiency.
:::given $\given{n = 2},\ \given{m = 1}$
:::find $\eta$
:::idea Some current leaks to the tower at each joint, so the disc near the line carries most.
:::step Upper disc voltage $V_1$; lower disc.
$V_2 = V_1(1 + m) = 2V_1$
:::step Total.
$V = V_1 + 2V_1 = 3V_1$
:::step Efficiency.
$\eta = \dfrac{3V_1}{2 \times 2V_1} = \dfrac{3}{4}$
:::answer $\ans{\eta = 75\%}$
:::more **Porters in a row handing up buckets, each spilling some:** the lowest one, next to the line, handles the most water.

**Wrong turns**
- 50%: V₁/V₂.
- 100%: discs are the same, so equal shares: the leak to the tower is forgotten.
- n·V₁ in the denominator: 150%: the largest voltage must stand there.

**What does 75% mean?** Two discs of 11 kV do not hold 22 but only 16.5 kV: the lower one reaches its 11 first.

**m = 1 is not real** (0.1 to 0.2 is): chosen for easy numbers.

**Formula for two discs:** $\eta = \dfrac{2 + m}{2(1 + m)}$: m = 0.2: 91.7%.

**How is it improved?** Longer arms (m smaller), guard ring round the lowest discs, grading. And: more discs: **lower** efficiency, though more total strength. That last sentence is a favourite trap.

**With dc:** no capacitive leak: 100% (only the resistances count).
:::remember **Lowest disc: most. η = V/(n·V_lowest).**
```

```example Worked example 2: three-disc string on a 33 kV line
A three-disc string with $m = 0.1$ hangs on a 33 kV three-phase line. Find the voltage across each disc and the string efficiency.
:::given $\given{n = 3},\ \given{m = 0.1},\ \given{V_L = 33\ \text{kV}}$
:::find $V_1, V_2, V_3$, $\eta$
:::idea Write each disc in terms of the top one, add them, divide.
:::step Phase voltage.
$V = 33/\sqrt3 = 19.05\ \text{kV}$
:::step Disc voltages in terms of $V_1$.
$V_2 = 1.1V_1,\ V_3 = (1 + 0.3 + 0.01)V_1 = 1.31V_1$
:::step Add: $V = 3.41V_1$.
$V_1 = 19.05/3.41 = 5.59\ \text{kV}$, $V_2 = 6.15\ \text{kV}$, $V_3 = 7.32\ \text{kV}$
:::step Efficiency.
$\eta = \dfrac{19.05}{3 \times 7.32} = 0.867$
:::answer $\ans{\eta \approx 86.7\%}$
:::more **Start with 1 for the top disc** and go down: 1, 1.1, 1.31: sum 3.41. The real kV come only at the end.

**Wrong turns**
- V = 33 kV: line voltage: all results too large by 1.73 (the efficiency would still be right!).
- $V_3 = V_1(1 + m)^2 = 1.21$: the leak at link 2 depends on V₁ + V₂.
- $1 + 3m$ without $m^2$.

**Where does the 3m come from?** $I_3 = I_2 + mC\omega(V_1 + V_2)$: $V_3 = 1.1 + 0.1\times2.1 = 1.31$ ✓: with numbers it is easier than with letters, and it works for any number of discs: $V_4 = 1.31 + 0.1\times3.41 = 1.651$.

**Four discs:** sum 5.061: η = 5.061/(4 × 1.651) = 76.6%: lower ✓.

**In shares:** 29%, 32%, 38%.

**GATE's reverse form:** disc voltages given, find m: $\dfrac{V_2}{V_1} - 1 = 0.1$.
:::remember **V₂ = (1 + m)V₁, V₃ = (1 + 3m + m²)V₁.** Phase voltage!
```

![Voltage across each disc of the 33 kV string: the line-end disc takes 7.32 kV against an equal share of 6.35 kV](fig:c-ps2-disc-share)

The picture shows the cost: an equal share would be 6.35 kV each, but the line-end disc carries 7.32 kV, about 15% more. It is the disc that would flash over first.

**Why more discs means lower efficiency.** Every extra disc adds another link, and so another leak. The current reaching the line-end disc grows with every link above it, so the line-end disc gets a bigger and bigger share. One disc has no links at all, so it is 100% efficient. On **DC**, capacitors pass no steady current; the voltage divides by the discs' leakage resistance, which has no sideways path of the same kind, so the efficiency is nearly 100%.

## Improving the string efficiency

There are three ways, and each one attacks the shunt current.

**1. Longer cross-arms.** Move the string further from the tower and $C_1$ (and so $m$) gets smaller: less leaks off. But a longer arm means a heavier, costlier tower, so $m$ cannot go much below about 0.1.

**2. Capacitance grading.** If the lower discs must carry more current, give them **more capacitance**, so the larger current still makes the same voltage. For equal voltage $V$ on every disc, link $k$ sits at $kV$, so KCL at link $k$ gives

$$C_{k+1} V = C_k V + mC\,(kV) \quad\Rightarrow\quad C_{k+1} = C_k + k\,mC$$

So $C_1 = C$, $C_2 = C(1 + m)$, $C_3 = C(1 + 3m)$, and so on. The **largest capacitance goes next to the line**. The catch: every disc in the string is a different size, so spares are awkward to stock.

```example Grading a three-disc string
:::given
A three-disc string with $m = 0.1$; the top disc has capacitance $C$.
:::find
Capacitances of discs 2 and 3 for equal voltage on all three.
:::idea Give the lower discs more capacitance, just as much as leaks away above them.
:::step Link 1 is at V: disc 2 must also carry the leak there
$C_2 = C + 0.1C \times 1 = 1.1C$
:::step Link 2 is at 2V
$C_3 = 1.1C + 0.1C \times 2 = 1.3C$
:::answer
$C_2 = $ **1.1 C**, $C_3 = $ **1.3 C**. Then every disc takes exactly one third of the voltage: 100% efficiency.
:::more **Thicker porters below:** whoever has to carry more gets broader shoulders.

**Wrong turns**
- 1.1 and 1.2: the leak at link 2 is twice as large (2V).
- 1.21, 1.31: these are voltages of the ungraded string.
- m related to $C_2$: it always means the first C.

**Pattern:** $C_n = C\left[1 + m\dfrac{n(n - 1)}{2}\right]$: 1; 1.1; 1.3; 1.6; 2.0.

**Why does nobody build it so?** Every disc would be different: a store with five kinds, and a wrong one in the wrong place spoils all. So only for very high voltages: standard discs, with larger ones near the line. The usual cure is the **guard ring**: a metal ring at the line end gives each joint the current it loses to the tower.

**Condition for the ring:** disc p of n: $C_x = \dfrac{p\,C_e}{n - p}$: sometimes asked in State exams.

**All equal:** at 19.05 kV: 6.35 kV each instead of 7.32.
:::remember **Each step: + m·C × number of discs above.**
```

**3. Static shielding with a guard ring.** A metal ring round the bottom of the string, connected to the **line conductor**. The ring has its own capacitance to each link. Through these, the ring feeds each link exactly the charging current that the link leaks to the tower. The discs then no longer have to carry the leaks, so they all carry the same current and share the voltage equally. It is like a second pipe that tops up each hole in the hose from outside, so the hose itself carries a steady flow. The ring also spreads the field at the line end, which reduces corona there.

```remember
- **Longer cross-arms**: the string is farther from the tower, so $C_1$ and $m$ are smaller. (Limited by cost and tower strength; $m$ is usually about 0.1.)
- **Capacitance grading**: discs of different capacitance, the **largest capacitance next to the line**, so each disc gets nearly the same voltage. Rule: $C_{k+1} = C_k + k\,mC$.
- **Static shielding with a guard ring**: a metal ring connected to the line conductor round the bottom of the string. Its capacitance to each link supplies the shunt charging current, making the voltage nearly equal.
- String efficiency **falls as the number of discs increases**. One disc gives 100%. With DC the voltage divides by leakage resistance, not capacitance, so efficiency is nearly 100%.
- If $m = 0$ (no shunt capacitance) the efficiency is 100%.
```

```watchout
- The highest voltage is across the disc **nearest the line conductor**, not nearest the cross-arm.
- For a three-phase line use the **phase** voltage $V_L/\sqrt3$ for the voltage across the string.
- In grading, the **largest** capacitance goes next to the **line**.
- At link 2 the shunt sees $V_1 + V_2$ (its height above earth), not just $V_2$. Forgetting this gives $V_3 = V_1(1+m)^2$, which is wrong.
```

## Summary of this topic

- Shunt capacitance to the tower leaks charging current at every link, so lower discs carry more current and more voltage.
- KCL at each link: $V_2 = V_1(1 + m)$, $V_3 = V_1(1 + 3m + m^2)$.
- $\eta = \dfrac{V}{nV_n}$; drops as $n$ rises; 100% for one disc, for $m = 0$, and nearly so on DC.
- Improve by longer cross-arms (smaller $m$), capacitance grading ($C_{k+1} = C_k + kmC$), guard ring (supplies the leaks).

## How the exam asks it

```remember
- Shunt capacitance to the tower makes the disc **nearest the line** take the most voltage.
- String efficiency = string voltage ÷ ($n$ × voltage across the line-end disc).
- Improve it with a longer cross-arm, capacitance grading, or a **guard ring** (static shielding).
- Efficiency falls as the number of discs rises.
```

**Typical GATE-style question:** *"In a suspension string, the disc with the highest voltage across it is…"* **The one nearest the line conductor.**
