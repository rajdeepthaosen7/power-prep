## Why the voltage is not shared equally

Each disc of a suspension string is like a capacitor $C$ (its **self capacitance**). Each metal link between two discs also has a small capacitance $C_1$ to the earthed tower (the **shunt capacitance**). Let $m = \dfrac{C_1}{C}$.

![Equivalent circuit of a three-disc string: self capacitance C for each disc and shunt capacitance mC from each link to the tower](fig:c-ps2-string)

The charging current of the shunt capacitors also has to flow through the discs below them. So the disc **nearest the line conductor** carries the largest current and has the **largest voltage** across it; the disc nearest the cross-arm has the smallest.

```formula
Numbering from the cross-arm (top) down to the line:
- 2 discs: $V_2 = V_1(1 + m)$; $V = V_1 + V_2 = V_1(2 + m)$.
- 3 discs: $V_2 = V_1(1 + m)$, $V_3 = V_1(1 + 3m + m^2)$.
- **String efficiency** $\eta = \dfrac{\text{voltage across the whole string}}{n \times \text{voltage across the disc nearest the line}} \times 100\% = \dfrac{V}{n\,V_n} \times 100\%$.
- Here $V$ is the voltage of the conductor to earth: the **phase voltage** $V_L/\sqrt3$ for a three-phase line.
```

```example Worked example 1: two-disc string, m = 1
Two identical discs, each of capacitance $C$, form a string. The link to earth capacitance is also $C$. Find the string efficiency.
:::given $\given{n = 2},\ \given{m = 1}$
:::find $\eta$
:::step Upper disc voltage $V_1$; lower disc.
$V_2 = V_1(1 + m) = 2V_1$
:::step Total.
$V = V_1 + 2V_1 = 3V_1$
:::step Efficiency.
$\eta = \dfrac{3V_1}{2 \times 2V_1} = \dfrac{3}{4}$
:::answer $\ans{\eta = 75\%}$
```

```example Worked example 2: three-disc string on a 33 kV line
A three-disc string with $m = 0.1$ hangs on a 33 kV three-phase line. Find the voltage across each disc and the string efficiency.
:::given $\given{n = 3},\ \given{m = 0.1},\ \given{V_L = 33\ \text{kV}}$
:::find $V_1, V_2, V_3$, $\eta$
:::step Phase voltage.
$V = 33/\sqrt3 = 19.05\ \text{kV}$
:::step Disc voltages in terms of $V_1$.
$V_2 = 1.1V_1,\ V_3 = (1 + 0.3 + 0.01)V_1 = 1.31V_1$
:::step Add: $V = 3.41V_1$.
$V_1 = 19.05/3.41 = 5.59\ \text{kV}$, $V_2 = 6.15\ \text{kV}$, $V_3 = 7.32\ \text{kV}$
:::step Efficiency.
$\eta = \dfrac{19.05}{3 \times 7.32} = 0.867$
:::answer $\ans{\eta \approx 86.7\%}$
```

## Improving the string efficiency

```remember
- **Longer cross-arms**: the string is farther from the tower, so $C_1$ and $m$ are smaller. (Limited by cost and tower strength; $m$ is usually about 0.1.)
- **Capacitance grading**: discs of different capacitance, the **largest capacitance next to the line**, so each disc gets nearly the same voltage.
- **Static shielding with a guard ring**: a metal ring connected to the line conductor round the bottom of the string. Its capacitance to each link supplies the shunt charging current, making the voltage nearly equal.
- String efficiency **falls as the number of discs increases**. One disc gives 100%. With DC the voltage divides by leakage resistance, not capacitance, so efficiency is nearly 100%.
- If $m = 0$ (no shunt capacitance) the efficiency is 100%.
```

```watchout
- The highest voltage is across the disc **nearest the line conductor**, not nearest the cross-arm.
- For a three-phase line use the **phase** voltage $V_L/\sqrt3$ for the voltage across the string.
- In grading, the **largest** capacitance goes next to the **line**.
```

## Summary of this topic

- $m = C_{\text{shunt}}/C_{\text{self}}$; $V_2 = V_1(1 + m)$, $V_3 = V_1(1 + 3m + m^2)$.
- $\eta = \dfrac{V}{nV_n}$; drops as $n$ rises; 100% for one disc or $m = 0$.
- Improve by longer cross-arms, capacitance grading, guard ring.

## How the exam asks it

```remember
- Shunt capacitance to the tower makes the disc **nearest the line** take the most voltage.
- String efficiency = string voltage ÷ ($n$ × voltage across the line-end disc).
- Improve it with a longer cross-arm, capacitance grading, or a **guard ring** (static shielding).
- Efficiency falls as the number of discs rises.
```

**Typical GATE-style question:** *"In a suspension string, the disc with the highest voltage across it is…"* **The one nearest the line conductor.**
