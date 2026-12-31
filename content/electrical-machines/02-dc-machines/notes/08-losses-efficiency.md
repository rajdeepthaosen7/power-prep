## Where does the power go?

No machine gives out all the power you put in. Some is always lost as **heat**, and the heat is what limits how much a machine can carry. A machine is rated not by how much power it *could* convert, but by how much it can convert without its insulation getting too hot.

In a DC machine the losses come from three places: the **copper** (windings), the **iron** (armature core) and the **moving parts** (bearings, air).

![The family tree of losses in a DC machine, sorted into variable and constant losses](fig:em2-loss-tree)

## The losses one by one

**1. Copper losses (electrical losses).** Current flowing through any resistance makes heat, $I^2R$.

- Armature copper loss: $I_a^2R_a$. It depends on the **square of the load current**, so it is a **variable loss**. Double the load and it becomes four times bigger.
- Shunt field copper loss: $I_{sh}^2R_{sh} = VI_{sh}$. The field current hardly changes, so this is **constant**.
- Series field copper loss: $I_{se}^2R_{se}$ (varies with load).
- Brush contact loss: $V_{brush}\times I_a$ (about 2 V × $I_a$). It grows in step with the current, not with its square.

**2. Iron (core) losses.** The armature core turns inside the field, so each piece of its iron is magnetised first one way, then the other, as it passes N and S poles (Chapter 1). The frequency of this reversal is $f = PN/120$, the same as the conductor emf (topic 1).

- **Hysteresis loss:** energy lost every time the iron's magnetism is reversed, equal to the area of the B-H loop per cycle. $P_h = k_h B_{max}^{1.6}f\,\times$ volume (Steinmetz's rule). Reduced by using **silicon steel** (thin hysteresis loop).
- **Eddy-current loss:** the changing flux induces little circulating currents inside the iron itself, like whirlpools in a stream. $P_e = k_e B_{max}^2f^2t^2\,\times$ volume, where $t$ is the lamination thickness. Reduced by **laminating** the core: thin sheets, insulated from each other, cut the whirlpools short.

At a fixed flux, $f$ goes with speed. So **hysteresis loss goes with $N$, eddy loss with $N^2$**.

**3. Mechanical losses.** Friction in the bearings and at the brushes, and **windage** (the air the armature has to push aside as it spins). They depend on speed only.

Iron and mechanical losses together are called **stray losses** or **rotational losses**. At constant speed and flux they hardly change with load.

```definition
- **Constant losses** $W_c$ (watts): losses that do not change with load. Iron loss + mechanical loss + shunt field copper loss.
- **Variable losses**: losses that change with load. Mainly armature copper loss $I_a^2R_a$ (and series field loss, brush loss).
```

```example Worked example 1: iron loss at a new speed
At $\given{1000\ \text{rpm}}$, a DC machine's hysteresis loss is $\given{300\ \text{W}}$ and its eddy-current loss is $\given{200\ \text{W}}$. Find the iron loss at $\given{1500\ \text{rpm}}$ with the same flux.
:::given $N_1 = 1000$ rpm, $P_{h1} = 300$ W, $P_{e1} = 200$ W, $N_2 = 1500$ rpm
:::find total iron loss at 1500 rpm
:::idea The armature iron sees more reversals per second at higher speed.
:::step Speed ratio (frequency goes with speed).
$1500 \div 1000 = 1.5$
:::step Hysteresis goes with $f$.
$300 \times 1.5 = 450$ W
:::step Eddy goes with $f^2$.
$1.5^2 = 2.25$
$200 \times 2.25 = 450$ W
:::step Add.
$450 + 450 = 900$ W
:::answer $\ans{900\ \text{W}}$, up from 500 W. A 50 % rise in speed almost doubles the iron loss, because the eddy part grows with the square.
:::more **Rubbing and stirring:** rubbing costs the same per stroke, stirring costs more the faster one stirs.

**Wrong turns**
- 500 × 1.5 or 500 × 2.25.
- Flux also changed: at constant **voltage** a higher speed means less flux: then: hysteresis B^1.6·f, eddy B²f²: other result.

**Backwards (the usual exam form):** iron loss 500 W at 1000 rpm, 900 at 1500: find the parts: W/N = a + bN: 0.5 = a + 1000b; 0.6 = a + 1500b: b = 0.0002, a = 0.3: 300 and 200 ✓. Draw W/f against f: a straight line: intercept = hysteresis.

**With thinner sheets** (half): eddy loss ¼, hysteresis unchanged.

**With silicon steel:** both fall.

**Where is it?** Mostly in the armature teeth: highest B, full frequency.

**Friction and wind:** friction ∝ N, wind ∝ N³: a fan on the shaft takes 3.4 times as much at 1.5 × speed: often forgotten in design.
:::remember **Hysteresis ∝ N, eddy ∝ N².**
```

## Power flow: generator and motor

The order in which the losses are taken out depends on which way the power flows.

![Generator power flow: mechanical input, minus rotational losses, gives EIa; minus copper losses, gives the electrical output VIL](fig:em2-gen-power-flow)

In a **generator**, mechanical power $T\omega$ comes in at the shaft. First the rotational losses (iron, friction, windage) are taken out; what is left is converted to electrical form, $EI_a$. Then the copper losses are taken out; what is left reaches the terminals, $VI_L$.

![Motor power flow: electrical input, minus copper losses, gives EbIa; minus rotational losses, gives the shaft output](fig:em2-power-flow)

A **motor** goes the other way: copper losses first, then rotational losses.

## Efficiency

```formula
$$\eta = \frac{\text{output}}{\text{input}} = \frac{\text{output}}{\text{output} + \text{losses}} = \frac{\text{input} - \text{losses}}{\text{input}}$$
Generator: output $= VI_L$ (electrical). Motor: input $= VI_L$ (electrical), output = shaft power.
```

Use the second form for a generator (you know the output) and the third for a motor (you know the input). That way you never have to find the hard-to-measure mechanical quantity.

```example Worked example 2: efficiency of a shunt generator
A $\given{220\ \text{V}}$ shunt generator supplies $\given{100\ \text{A}}$. $R_a = \given{0.05\ \Omega}$, $R_{sh} = \given{110\ \Omega}$. Iron and mechanical losses are $\given{800\ \text{W}}$. Find the efficiency.
:::given $V = 220$ V, $I_L = 100$ A, $R_a = 0.05\ \Omega$, $R_{sh} = 110\ \Omega$, stray loss $= 800$ W
:::find $\find{\eta}$
:::idea List the losses one by one: armature, field, the rest. Then output over output plus losses.
:::step Output.
$220 \times 100 = 22{,}000$ W
:::step Field current.
$220 \div 110 = 2$ A
:::step Armature current. $\fx{I_a = I_L + I_{sh}}$
$100 + 2 = 102$ A
:::step Armature copper loss.
$102^2 = 10{,}404$
$10{,}404 \times 0.05 = 520.2$ W
:::step Field copper loss.
$220 \times 2 = 440$ W
:::step Total losses.
$520.2 + 440 + 800 = 1760.2$ W
:::step Efficiency. $\fx{\eta = \text{output}/(\text{output} + \text{losses})}$
$22{,}000 + 1760.2 = 23{,}760.2$
$22{,}000 \div 23{,}760.2 = 0.926$
:::answer $\ans{\eta \approx 92.6\ \%}$
:::more **A shop's yearly account:** sales, costs, what is left.

**Wrong turns**
- Armature loss with 100 A: 500.
- η = (out − losses)/out: 92.0: for a motor with input below.
- Field loss forgotten: it is a real loss.

**Input at the shaft:** 23.76 kW: driving torque at 1000 rpm: 227 N·m.

**At half load** (50 A): output 11 kW; I_a = 52: 135 W; + 440 + 800 = 1375: 88.9%: constant part weighs more.

**Where is the peak?** Constant losses 1240 W = I_a² · 0.05: 157 A: above rated load: the armature is generously built, or it is meant for overload.

**Three efficiencies:** mechanical = E·I_a/shaft; electrical = VI/E·I_a; total = product. E = 225.1 V: developed 22.96 kW: mechanical 96.6%, electrical 95.8%: product 92.6 ✓.

**Brush loss:** 2 V × 102 A = 204 W, if given.
:::remember **η = out/(out + losses).** The armature carries I_L + I_sh.
```

## When is efficiency the highest?

Think about it like this. At very light load, the constant losses are large compared with the tiny output, so efficiency is poor. At very heavy load, the copper loss grows with $I^2$ and becomes very large, so efficiency falls again. In between there is a best point.

![Losses and efficiency against load: efficiency peaks where the rising copper-loss curve crosses the flat constant-loss line](fig:em2-eff-curve)

### Deriving the condition

Take a generator delivering current $I$ at voltage $V$. To keep it simple, take $I_a \approx I$ (the field current is small). Then

$$\eta = \frac{VI}{VI + W_c + I^2R_a}$$

**Step 1. Divide top and bottom by $I$.**

$$\eta = \frac{V}{V + \dfrac{W_c}{I} + IR_a}$$

**Step 2.** The top is fixed. So $\eta$ is largest when the bottom is smallest, which means when $\dfrac{W_c}{I} + IR_a$ is smallest. The first term falls as $I$ rises; the second rises. Their sum has a lowest point.

**Step 3. Differentiate and set to zero.**

$$\frac{d}{dI}\left(\frac{W_c}{I} + IR_a\right) = -\frac{W_c}{I^2} + R_a = 0$$

**Step 4. Rearrange.** $R_a = W_c/I^2$, so

$$I^2R_a = W_c$$

The variable (copper) loss equals the constant loss.

```formula
**Maximum efficiency** occurs when **variable loss = constant loss**:
$$I_a^2R_a = W_c\qquad\Rightarrow\qquad I_a = \sqrt{\frac{W_c}{R_a}}$$
```

This same rule appears for transformers (copper loss = iron loss). Learn it once. Machines are usually designed so that this happens a little below full load, where they spend most of their time.

```example Worked example 3: load for maximum efficiency
A $\given{220\ \text{V}}$ DC generator has $R_a = \given{0.1\ \Omega}$ and constant losses of $\given{640\ \text{W}}$. At what armature current is its efficiency the highest, and what is that efficiency? (Take $I_L \approx I_a$.)
:::given $V = 220$ V, $R_a = 0.1\ \Omega$, $W_c = 640$ W
:::find $\find{I_a}$ for maximum efficiency, and $\find{\eta_{max}}$
:::idea Losses that stay and losses that grow with I². The best point is where both are equal.
:::step Set copper loss equal to constant loss. $\fx{I_a^2R_a = W_c}$
$I_a^2 \times 0.1 = 640$
:::step Divide.
$I_a^2 = 640 \div 0.1 = 6400$
:::step Square root.
$I_a = 80$ A
:::step Output at this current.
$220 \times 80 = 17{,}600$ W
:::step Losses: twice the constant loss.
$2 \times 640 = 1280$ W
:::step Efficiency.
$17{,}600 + 1280 = 18{,}880$
$17{,}600 \div 18{,}880 = 0.932$
:::answer $\ans{I_a = 80\ \text{A},\ \eta_{max} \approx 93.2\ \%}$
:::more **Rent and material costs:** the cost per piece is lowest where both are equal.

**Wrong turns**
- I = 6400.
- Constant loss only once in the efficiency.
- 640/0.1/220.

**Why equal?** Losses per ampere: W_c/I + I·R: the sum of x and c/x is smallest when both are equal ✓. The same mathematics for a transformer (iron = copper), a cable cross-section (Kelvin's law), order quantities in a store.

**Flat top:** at 40 A: 8.8 kW, losses 800: 91.7%; at 120 A: 26.4, losses 2080: 92.7%: hardly less than 93.2%: so it need not be hit exactly.

**With brush drop** (∝ I): it has no influence on the place of the maximum: only on the height.

**Load as a fraction of full load:** $x = \sqrt{\dfrac{W_c}{W_{cu,FL}}}$: with full-load current 100 A: 0.8.

**Designers** put the maximum where the machine runs most of the day.
:::remember **I_a²R_a = constant losses.**
```

## Testing: how efficiency is found without loading the machine

Loading a big machine fully, just to measure its efficiency, wastes a lot of power and needs a huge load. So we use smarter tests.

### Swinburne's test (no-load test)

Run the machine as a **motor on no load** at rated voltage and rated speed (set with the field rheostat). Measure the total input current $I_0$.

![Swinburne's test: the machine runs as a motor with nothing on its shaft; the input is almost all constant loss](fig:em2-swinburne)

**The reasoning, step by step.**

1. At no load the output is zero, so **all the input $VI_0$ goes into losses**.
2. The field takes $I_{sh} = V/R_{sh}$; the armature takes the rest, $I_{a0} = I_0 - I_{sh}$.
3. The armature current is small, so its copper loss $I_{a0}^2R_a$ is tiny. Subtract it, and what is left is the **constant loss**:

$$W_c = VI_0 - I_{a0}^2R_a$$

(This $W_c$ includes the shunt field loss $VI_{sh}$, because $I_{sh}$ is part of $I_0$.)

4. Now the efficiency at **any** load can be **calculated**: add the $I_a^2R_a$ for that load to $W_c$.

```formula
**Swinburne:** $W_c = VI_0 - (I_0 - I_{sh})^2R_a$
At line current $I$:
Motor: $I_a = I - I_{sh}$, $\;\eta = \dfrac{VI - W_c - I_a^2R_a}{VI}$
Generator: $I_a = I + I_{sh}$, $\;\eta = \dfrac{VI}{VI + W_c + I_a^2R_a}$
```

```example Worked example 4: Swinburne's test
A $\given{250\ \text{V}}$ shunt machine takes $\given{4\ \text{A}}$ on no load at rated speed. $R_{sh} = \given{250\ \Omega}$, $R_a = \given{0.5\ \Omega}$. Find its efficiency when the line current is $\given{40\ \text{A}}$, (a) as a motor, (b) as a generator.
:::given $V = 250$ V, $I_0 = 4$ A, $R_{sh} = 250\ \Omega$, $R_a = 0.5\ \Omega$, $I = 40$ A
:::find $\find{\eta}$ as motor and as generator
:::idea Run it empty and what goes in is the constant loss (after a small copper part). Then calculate any load.
:::step Field current.
$250 \div 250 = 1$ A
:::step No-load armature current.
$4 - 1 = 3$ A
:::step No-load input.
$250 \times 4 = 1000$ W
:::step No-load armature copper loss.
$3^2 \times 0.5 = 4.5$ W
:::step Constant loss. $\fx{W_c = VI_0 - I_{a0}^2R_a}$
$1000 - 4.5 = 995.5$ W
:::step (a) Motor: armature current and copper loss.
$40 - 1 = 39$ A
$39^2 = 1521$; $1521 \times 0.5 = 760.5$ W
:::step (a) Input and efficiency.
$250 \times 40 = 10{,}000$ W
$995.5 + 760.5 = 1756$ W
$(10{,}000 - 1756) \div 10{,}000 = 0.824$
:::step (b) Generator: armature current and copper loss.
$40 + 1 = 41$ A
$41^2 = 1681$; $1681 \times 0.5 = 840.5$ W
:::step (b) Output and efficiency.
$995.5 + 840.5 = 1836$ W
$10{,}000 \div (10{,}000 + 1836) = 10{,}000 \div 11{,}836 = 0.845$
:::answer Motor $\ans{\eta \approx 82.4\ \%}$; generator $\ans{\eta \approx 84.5\ \%}$. The same machine at the same line current is a little more efficient as a generator here, because its losses are counted against a fixed output instead of a fixed input.
:::more **Weigh the empty cart, then calculate the full one.**

**Wrong turns**
- Input 1000 W as constant loss without the 4.5 W (small mistake) or field loss added again: the 250 W of the field are already **in** W_c!
- Generator: 10,000 as input.
- Armature current 40 in both.

**Good and bad of the test:** little power, one machine, any load can be calculated. But: heating and commutation at full load are not seen, stray load losses and field distortion left out: the result is a bit too good. Not possible for a series motor (no load: it runs away): **Field's test** there.

**Correct names:** Swinburne = no-load test; Hopkinson = back to back; brake test = directly, only small machines; retardation = running down.

**At which load is it best?** I_a = √(995.5/0.5) = 44.6 A: near 40 ✓.

**If warm:** R_a rises by some 20%: use the warm value: 0.5 is meant warm here.
:::remember **Swinburne: no loading needed.** Motor I − I_sh, generator I + I_sh.
```

```remember
**Swinburne's test:**
- Runs the machine as a motor on **no load**. Very little power is needed: **cheap and convenient**.
- Gives the **constant losses**, from which efficiency at any load is calculated.
- Only for machines whose **flux is practically constant**: **shunt and compound** machines. **Not possible for series machines** (they cannot be run on no load, they would race).
- Weakness: it ignores the change of iron loss with load (armature reaction) and gives no check on temperature rise or commutation at full load.
```

### Hopkinson's test (back-to-back, regenerative test)

Take **two identical** DC machines and couple their shafts. Connect them electrically so that one runs as a **motor** and drives the other as a **generator**, and the generator's output is fed **back** to the motor. The supply only has to make up the **losses** of the two machines.

![Hopkinson's test: motor M drives generator G; G's output goes back to M, so the supply gives only the losses](fig:em2-hopkinson)

**Deriving the efficiency.** Let the supply give $I_1$ and the generator give $I_2$. Both join to feed the motor, so the motor's input is $V(I_1 + I_2)$. The generator's output is $VI_2$. (Field currents are neglected here.)

1. Motor output = $\eta \times$ motor input $= \eta\,V(I_1 + I_2)$.
2. This motor output is the generator's input. Generator output = $\eta \times$ that $= \eta^2\,V(I_1 + I_2)$.
3. But the generator output is also $VI_2$. So $\eta^2 V(I_1 + I_2) = VI_2$.
4. Cancel $V$ and take the square root.

```formula
$$\eta = \sqrt{\frac{I_2}{I_1 + I_2}}$$
$I_1$ = current from the supply (losses only), $I_2$ = generator output current. Assumes both machines have the same efficiency.
```

```example Worked example 5: Hopkinson's test
In a Hopkinson's test on two identical shunt machines at $\given{230\ \text{V}}$, the generator delivers $\given{60\ \text{A}}$ and the supply gives $\given{12\ \text{A}}$. Neglecting field currents, find the efficiency of each machine.
:::given $V = 230$ V, $I_2 = 60$ A, $I_1 = 12$ A
:::find $\find{\eta}$
:::idea The generator feeds the motor, and the motor turns the generator. The supply only covers the losses.
:::step Motor input current.
$60 + 12 = 72$ A
:::step Ratio. $\fx{I_2/(I_1 + I_2)}$
$60 \div 72 = 0.8333$
:::step Square root.
$\sqrt{0.8333} = 0.9129$
:::answer $\ans{\eta \approx 91.3\ \%}$ each. The supply gave only $230 \times 12 = 2.76$ kW, while the machines were running at about $230 \times 72 = 16.6$ kW: a full-load test for the cost of the losses.
:::more **Two people on a seesaw push each other:** only the friction has to be paid from outside.

**Wrong turns**
- 12/60 = 20% loss: per **pair**: about 8.7% each.
- √ forgotten: 83.3%: the efficiency of both together.
- $\dfrac{60}{72}$ with currents exchanged.

**What does the root assume?** Both efficiencies equal. In truth the motor carries more current (72 A), the generator more flux: so better: subtract copper losses from 2.76 kW and share the rest equally: with R_a = 0.1: 518 + 360 = 878 W; rest 1882: 941 each: motor: (16,560 − 518 − 941)/16,560 = 91.2%; generator 13,800/(13,800 + 360 + 941) = 91.4%: nearly the same ✓.

**Which one has the stronger field?** The generator: its emf must be above the bus: turning the field knob decides who drives whom.

**Advantage:** full load, full heating for hours, at 17% of the power.

**Same idea:** Sumpner's test with two transformers.
:::remember **η = √(I₂/(I₁ + I₂)).**
```

```remember
**Hopkinson's test:**
- Needs **two identical** shunt machines, mechanically coupled.
- Both run at **full load**, but the supply gives only the **losses**: a full-load test at very low power cost.
- Gives the efficiency **at full load**, and shows temperature rise and commutation under real load.
- Weakness: needs two identical machines.
```

### Other tests

- **Field test:** used for two identical **series** motors (like traction motors), which cannot be tested on no load. The two are coupled, and their series fields are joined in the same circuit so both have the same flux; one runs as a motor and loads the other as a generator, whose output goes into a resistor.
- **Retardation (running-down) test:** run the machine a little above rated speed, switch off the supply, and time how fast it slows down. The rotational losses are what slow it: loss $= J\omega\,\dfrac{d\omega}{dt}$, where $J$ is the moment of inertia (kg·m²). It finds the **stray losses**.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Constant losses = iron + mechanical + shunt field copper. Variable losses = armature copper ($I_a^2R_a$).
- **Maximum efficiency** when variable (copper) loss = constant loss: $I_a = \sqrt{W_c/R_a}$.
- Hysteresis loss goes with $f$ (and $B^{1.6}$); reduced by silicon steel. Eddy loss goes with $f^2t^2$ (and $B^2$); reduced by laminations.
- **Swinburne's test**: no-load test, finds constant losses; **not for series machines**.
- **Hopkinson's test**: two identical machines back to back; full-load test at low cost; $\eta = \sqrt{I_2/(I_1 + I_2)}$.
- Field test: two identical series motors. Retardation test: stray losses.
```

```watchout
- Shunt field loss is a **constant** loss, not a variable one.
- Swinburne's test cannot be done on a **series** motor.
- In a shunt generator, use $I_a = I_L + I_{sh}$ for the copper loss; in a shunt motor, $I_a = I_L - I_{sh}$.
- In Swinburne's test, the no-load armature current is $I_0 - I_{sh}$, not $I_0$.
```

**Typical GATE-style question:** *"A DC shunt generator has armature resistance 0.25 Ω and constant losses of 900 W. Its efficiency is maximum at an armature current of…"* $I_a = \sqrt{900/0.25} = \sqrt{3600} =$ **60 A**.
