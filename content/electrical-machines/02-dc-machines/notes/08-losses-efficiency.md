## Where does the power go?

No machine gives out all the power you put in. Some is always lost as **heat**, and the heat is what limits how much a machine can carry. In a DC machine the losses come from three places: the **copper** (windings), the **iron** (armature core) and the **moving parts** (bearings, air).

## The losses one by one

**1. Copper losses (electrical losses).** Current flowing through any resistance makes heat, $I^2R$.

- Armature copper loss: $I_a^2R_a$. It depends on the **square of the load current**, so it is a **variable loss**.
- Shunt field copper loss: $I_{sh}^2R_{sh} = VI_{sh}$. The field current hardly changes, so this is **constant**.
- Series field copper loss: $I_{se}^2R_{se}$ (varies with load).
- Brush contact loss: $V_{brush}\times I_a$ (about 2 V × $I_a$).

**2. Iron (core) losses.** The armature core turns inside the field, so its iron is magnetised first one way, then the other (Chapter 1).

- **Hysteresis loss:** energy lost every time the iron's magnetism is reversed. $P_h \propto B_{max}^{1.6}f$. Reduced by using **silicon steel** (thin hysteresis loop).
- **Eddy-current loss:** the changing flux induces little circulating currents inside the iron itself. $P_e \propto B_{max}^2f^2t^2$, where $t$ is the lamination thickness. Reduced by **laminating** the core.

Here $f = PN/120$ is the frequency at which the armature iron is magnetised.

**3. Mechanical losses.** Friction in the bearings and at the brushes, and **windage** (the air the armature has to push aside as it spins).

Iron and mechanical losses together are called **stray losses** or **rotational losses**. At constant speed and flux they hardly change with load.

```definition
- **Constant losses** $W_c$: losses that do not change with load. Iron loss + mechanical loss + shunt field copper loss.
- **Variable losses**: losses that change with load. Mainly armature copper loss $I_a^2R_a$ (and series field loss).
```

## Efficiency

```formula
$$\eta = \frac{\text{output}}{\text{input}} = \frac{\text{output}}{\text{output} + \text{losses}} = \frac{\text{input} - \text{losses}}{\text{input}}$$
Generator: output $= VI_L$ (electrical). Motor: input $= VI_L$ (electrical), output = shaft power.
```

Use the second form for a generator (you know the output) and the third for a motor (you know the input). That way you never have to find the hard-to-measure mechanical quantity.

## When is efficiency the highest?

Think about it like this. At very light load, the constant losses are large compared with the tiny output, so efficiency is poor. At very heavy load, the copper loss grows with $I^2$ and becomes very large, so efficiency falls again. In between there is a best point. Calculus (or just the shape of the curve) shows it comes when the two kinds of losses are **equal**.

```formula
**Maximum efficiency** occurs when **variable loss = constant loss**:
$$I_a^2R_a = W_c\qquad\Rightarrow\qquad I_a = \sqrt{\frac{W_c}{R_a}}$$
```

This same rule appears for transformers (copper loss = iron loss). Learn it once.

```example Worked example 1: efficiency of a shunt generator
A $\given{220\ \text{V}}$ shunt generator supplies $\given{100\ \text{A}}$. $R_a = \given{0.05\ \Omega}$, $R_{sh} = \given{110\ \Omega}$. Iron and mechanical losses are $\given{800\ \text{W}}$. Find the efficiency.
:::given $V = 220$ V, $I_L = 100$ A, $R_a = 0.05\ \Omega$, $R_{sh} = 110\ \Omega$, stray loss $= 800$ W
:::find $\eta$
:::step Output.
$220 \times 100 = 22{,}000$ W
:::step Field current.
$220 \div 110 = 2$ A
:::step Armature current. $\fx{I_a = I_L + I_{sh}}$
$100 + 2 = 102$ A
:::step Armature copper loss.
$102^2 \times 0.05 = 520.2$ W
:::step Field copper loss.
$220 \times 2 = 440$ W
:::step Total losses.
$520.2 + 440 + 800 = 1760.2$ W
:::step Efficiency. $\fx{\eta = \text{output}/(\text{output} + \text{losses})}$
$22{,}000 \div 23{,}760.2 = 0.926$
:::answer $\ans{\eta \approx 92.6\ \%}$
```

```example Worked example 2: load for maximum efficiency
A DC machine has $R_a = \given{0.1\ \Omega}$ and constant losses of $\given{640\ \text{W}}$. At what armature current is its efficiency the highest?
:::given $R_a = 0.1\ \Omega$, $W_c = 640$ W
:::find $I_a$ for maximum efficiency
:::step Set copper loss equal to constant loss. $\fx{I_a^2R_a = W_c}$
$I_a^2 \times 0.1 = 640$
:::step Divide.
$I_a^2 = 6400$
:::step Square root.
$I_a = 80$ A
:::answer $\ans{I_a = 80\ \text{A}}$
```

## Testing: how efficiency is found without loading the machine

Loading a big machine fully, just to measure its efficiency, wastes a lot of power and needs a huge load. So we use smarter tests.

### Swinburne's test (no-load test)

Run the machine as a **motor on no load** at rated voltage and rated speed. Measure the input current.

- At no load the output is zero, so **all the input goes into losses**.
- The armature current is small, so its copper loss is tiny. Subtract it, and what is left is the **constant loss** $W_c$ (iron + mechanical + field).
- Now the efficiency at **any** load can be **calculated**: add the $I_a^2R_a$ for that load to $W_c$.

```remember
**Swinburne's test:**
- Runs the machine as a motor on **no load**. Very little power is needed: **cheap and convenient**.
- Gives the **constant losses**, from which efficiency at any load is calculated.
- Only for machines whose **flux is practically constant**: **shunt and compound** machines. **Not possible for series machines** (they cannot be run on no load, they would race).
- Weakness: it ignores the change of iron loss with load (armature reaction) and gives no check on temperature rise or commutation at full load.
```

### Hopkinson's test (back-to-back, regenerative test)

Take **two identical** DC machines and couple their shafts. Connect them electrically so that one runs as a **motor** and drives the other as a **generator**, and the generator's output is fed **back** to the motor. The supply only has to make up the **losses** of the two machines.

```remember
**Hopkinson's test:**
- Needs **two identical** shunt machines, mechanically coupled.
- Both run at **full load**, but the supply gives only the **losses**: a full-load test at very low power cost.
- Gives the efficiency **at full load**, and shows temperature rise and commutation under real load.
- Weakness: needs two identical machines.
```

Other tests: the **field test** is used for two identical **series** motors (like traction motors), and the **retardation (running-down) test** finds the stray losses from how fast a machine slows down when the supply is switched off.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Constant losses = iron + mechanical + shunt field copper. Variable losses = armature copper ($I_a^2R_a$).
- **Maximum efficiency** when variable (copper) loss = constant loss.
- Hysteresis loss ∝ $f$; reduced by silicon steel. Eddy loss ∝ $f^2t^2$; reduced by laminations.
- **Swinburne's test**: no-load test, finds constant losses; **not for series machines**.
- **Hopkinson's test**: two identical machines back to back; full-load test at low cost.
- Field test: two identical series motors. Retardation test: stray losses.
```

```watchout
- Shunt field loss is a **constant** loss, not a variable one.
- Swinburne's test cannot be done on a **series** motor.
- In a shunt generator, use $I_a = I_L + I_{sh}$ for the copper loss.
```
