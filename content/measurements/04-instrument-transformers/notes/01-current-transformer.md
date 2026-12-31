A 132 kV line carries 800 A. Put an ordinary ammeter in it and two things go wrong: the meter would have to be as thick as the line, and anyone who touched it would die. In chapter 1 we used a shunt for large currents. But a shunt is joined **to** the line, so it is at 132 kV as well. We need something that copies the current without touching the line. A transformer does exactly that: its two windings are joined only by flux.

## Why instrument transformers?

An **instrument transformer** hands the meter a small, safe copy, in the same shape and step, and keeps the high voltage on its own side. Two kinds are needed, one for each thing we measure.

```definition
- **Current transformer (CT):** brings a large current down to **5 A or 1 A**. Its primary is in **series** with the line.
- **Potential (voltage) transformer (PT or VT):** brings a high voltage down to **110 V**. Its primary is **across** the line.
```

There is a bonus. Every meter and relay can now be made for the same 5 A and 110 V, whatever the line is, and can sit in a control room far away. (A CT, like every transformer, does not pass dc.)

## Construction and working of a CT

![A bar-type current transformer](fig:me4-ct)

The primary needs very few turns. Often it is just **one**: the line itself passes through a ring core. This is the **bar type**. The secondary has many turns, and it feeds a very small impedance, such as an ammeter. Whatever is connected to the secondary is called the **burden**.

In a transformer the ampere-turns of the two windings (almost) balance:

```formula
$$N_1I_1 = N_2I_2 \ \Rightarrow\ \frac{I_1}{I_2} = \frac{N_2}{N_1}$$
**Nominal ratio** $K_n = \dfrac{\text{rated } I_1}{\text{rated } I_2}$ (100/5 = 20). Line current = reading × $K_n$.
```

```example Reading a CT-connected ammeter
:::given
100 : 5 A CT with a 5 A ammeter; ammeter reads 2.5 A.
:::find
Line current.
:::idea The CT makes the current 20 times smaller; so make the reading 20 times larger.
:::step $K_n = 100/5$
$20$
:::step $I_1 = 2.5\times20$
$50$ A
:::answer
**50 A.**
:::more **A model of a building, scale 1 : 20:** measure the model, multiply, and you know the house.

**Wrong turns**
- 2.5/20 = 0.125 A: divided. The line carries always more than the meter.
- 2.5 × 100 = 250 A.
- 2.5 A read as "half of 100 A"! That is right: half scale = half of 100 = 50 A: second way ✓.

**In practice** nobody multiplies: the ammeter's scale is printed 0 to 100 A with the note "CT 100/5".

**Why 5 A (or 1 A)?** One standard meter for all lines. With long leads 1 A is better: the loss I²R in the leads is 25 times less.

**Why never open?** The primary current is fixed by the line. Without the secondary's opposing ampere-turns all 100 A magnetise the core: it saturates, heats, and at each zero crossing the flux jumps: kilovolt peaks at the open terminals. To change the meter: **first** short the secondary.

**And a PT?** Just the reverse: never short it.

**Fuse in the CT secondary?** Never: a blown fuse is an open secondary. In a PT: yes.
:::remember **Line = reading × ratio.** Never open the secondary.
```

## A CT is different from a power transformer

Who decides the primary current? In a power transformer it is the **load on the secondary**: switch on more lamps and the primary takes more. In a CT it is the **line**. The factory at the end of the line takes 800 A, and those 800 A pass through the CT whether its secondary likes it or not. The little ammeter cannot change what a whole factory draws.

So the primary ampere-turns are **fixed from outside**. The secondary sends back almost the same ampere-turns in the opposite direction, and only a very small difference is left to magnetise the core. The flux stays small.

```remember
- The primary current of a CT is set by the **line (load) current**, not by the burden. Its primary mmf is **least affected by the secondary** of all transformers.
- Normally the secondary mmf cancels almost all of the primary mmf, so the core flux is small. The secondary works almost **short-circuited**.
```

## Never open the secondary of a CT

Now remove the ammeter without thinking. The secondary is open, so its current is zero, and it cancels nothing. But the line still forces its full ampere-turns through the core.

![What is left to magnetise the core](fig:me4-ct-open)

In a power transformer the primary current would simply drop. Here it cannot. **All** of the primary ampere-turns now magnetise the core. The flux shoots up until the iron **saturates**, and the many secondary turns turn this fast-changing flux into **thousands of volts** at the open ends.

```watchout
CT secondary open while the line carries current:
- a **very high voltage** appears at the secondary: danger to life and insulation;
- the core saturates and overheats, and it may stay magnetised, which spoils its accuracy.

So **short-circuit** the secondary with its shorting link **before** you remove a meter.
```

## Burden

A CT is a small thing and can feed only a small load. The limit is written as volt-amperes at rated secondary current.

$$\text{VA} = I_2^2\,Z_{\text{burden}}$$

```example CT output during a fault
:::given
5 A CT; total impedance of secondary winding, leads and burden $= 0.01$ Ω; fault current = 20 × rated.
:::find
VA output during the fault.
:::idea In a fault the secondary carries 20 times its rating too, and the VA go with the square.
:::step Secondary current $= 20\times5$
$100$ A
:::step $VA = I^2Z = 100^2\times0.01$
$100$ VA
:::answer
**100 VA.**
:::more **A small bridge on which suddenly 20 times the lorries stand.**

**Wrong turns**
- 5² × 0.01 = 0.25 VA: rated current: this is the normal burden.
- 20 × 0.25 = 5 VA: only the current scaled, not the square: 400 times.
- 100 × 0.01 = 1: that is the voltage: 1 V.

**Second way:** 0.25 × 20² = 100 ✓.

**What does the core say?** The secondary emf must rise from 0.05 V to 1 V. If the knee of the magnetising curve lies lower, the CT saturates and the relay sees too little current, just when it matters.

**Therefore two kinds**
- **Measuring CT:** shall saturate at about 5 times rated: protects the meters ("instrument security factor").
- **Protection CT:** e.g. 5P20: error below 5% up to 20 times rated: this example's 20.

**Change one thing:** 0.5 Ω of burden (long thin leads): 5000 VA in the fault: hopeless. So leads must be short and thick, or use 1 A secondaries.

**dc part of the fault current** makes it still worse: needs a core several times larger.
:::remember **VA = I²Z.**
```

## Errors of a CT

The core needs a little for itself. Before any current is copied, some of the primary ampere-turns are spent on magnetising the core and feeding its losses. So the secondary gets a little **less** than its share, and because the magnetising part is out of step, the copy is also turned by a small **angle**.

![Where the two errors come from](fig:me4-ct-error)

That is all the "theory of CT errors": one right-angled triangle.

- The secondary is too **small**: this is the **ratio error**. It spoils an ammeter reading.
- The secondary is **turned**: this is the **phase angle error**. An ammeter does not notice it, but a **wattmeter** does, because it depends on the angle.

```formula
- **Ratio error** $= \dfrac{K_n - R}{R}\times100\%$, with $R$ = actual ratio $I_1/I_2$.
- **Phase angle error** $\theta$: angle between $I_1$ and the reversed $I_2$. Resistive burden: $\tan\theta = \dfrac{\text{magnetising AT}}{\text{secondary AT}}$.
```

```example Both errors from one triangle
A 500/5 A bar-primary CT feeds 5 A into a purely resistive burden. The core needs 250 ampere-turns to magnetise it. Find the ratio error.
:::given $\given{K_n = 100}$, so 100 secondary turns; $\given{5}$ A; magnetising $\given{250}$ AT
:::find ratio error
:::idea The primary must feed the load side and also magnetise the core. The two parts stand at right angles.
:::step Secondary ampere-turns.
$100 \times 5 = 500$
:::step Primary ampere-turns: the two are at right angles.
$\sqrt{500^2 + 250^2} = \sqrt{312\,500} \approx 559$
:::step The primary has one turn, so the line current is 559 A. Actual ratio.
$R = 559/5 = 111.8$
:::step Ratio error.
$(100 - 111.8)/111.8 = -0.1056$
:::answer $\ans{-10.56\%}$
A real CT has a far better core. The big number is only to make the triangle easy to see. The phase error here is $\tan^{-1}(250/500) = 26.6°$.
:::more **A man pulls a cart and at the same time leans against the wind:** the force he needs is the diagonal.

**Wrong turns**
- 500 + 250 = 750 AT: ratio 150: added in line. True only if the magnetising current were in phase.
- Error with K_n below: −11.8/100 = −11.8%: the actual ratio stands below: −10.56 ✓.
- +10.56%: the meter shows **too little** (500 shown when 559 flow): negative.

**What does the meter show?** 5 A → "500 A", while the line has 559 A.

**Exact and rough:** for small magnetising parts: ratio error comes only from the part **in phase** with the load (core loss part), phase error from the across part: with 25 AT instead of 250: √(500² + 25²) = 500.6: ratio error only −0.12%, but phase angle 2.9°. This is why a pure magnetising current hardly hurts the ammeter, but does hurt the wattmeter.

**An inductive burden** turns the picture: then the magnetising part acts in line and the ratio error grows.

**Cure:** turns compensation: 99 instead of 100 turns; better steel (mu-metal), large core, small burden.

**For a one-turn primary** I₁ in ampere = ampere-turns ✓ easy arithmetic: bar primary questions use it.
:::remember **√(500² + 250²). Ratio error from the core current.**
```

**How to make the errors small?** Look at the triangle and shrink its short side. Use a core of high permeability and low loss. Keep the burden small, because then less voltage, and so less flux, is needed. There is also a sly trick called **turns compensation**: wind **one or two turns less** on the secondary. The secondary current rises a little and makes up for what the core took. If a 200-turn CT has a ratio error of −0.5 %, removing one turn (which is 0.5 %) brings it to 0. The phase error does not change.

```remember
CT errors come from the **exciting current** of the core. Smaller with a good core, low burden and **turns compensation** (one or two secondary turns fewer; corrects the ratio, not the angle).
```

A **measuring** CT must be exact at normal current. A **protection** CT must not saturate even at 10 or 20 times the rated current, or the relay would never see the fault.

## How the exam asks it

- 100 : 5 CT, ammeter 2.5 A: line current $= 2.5 \times 100/5 = 50$ A.
- Open secondary: very high voltage, saturated core.
- Primary current fixed by the line. Primary in series, rated secondary 5 A or 1 A.
- VA $= I_2^2Z$, with the fault current if asked.

**Typical GATE-style question:** The secondary of a current transformer is open-circuited while primary current flows. The result is (A) zero secondary voltage (B) very high voltage across the secondary and core saturation (C) no effect (D) the primary current falls to zero. Answer: (B)
