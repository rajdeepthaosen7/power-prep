No reading is perfect, so a good engineer asks two questions about every number: **how wrong can it be**, and **what happens to that error when I use the number in a formula**? This lesson answers them in that order.

## Types of error

Suppose five friends measure the length of a table.

- One writes 152 cm as 125 cm. That is a plain mistake: a **gross error**. Care, and a second person reading, removes it.
- The tape was stretched, so all five get a length that is a little short, every time, in the same direction. That is a **systematic error**. More readings do not help, because every reading is wrong the same way. You must find the cause and correct for it.
- After all that, the five answers still differ by a millimetre up or down, for no reason anyone can find. That is a **random error**. Now more readings do help: the ups and downs cancel when you take the average.

The box sorts the systematic ones by where they come from.

```definition
- **Gross errors**: human mistakes. Reading the wrong scale, writing 31.5 as 35.1, wrong connection. Cure: care, and taking each reading more than once.
- **Systematic errors**: errors that repeat in the same way every time. Three kinds:
  - **Instrumental**: faults of the instrument itself (friction, a weak spring, wrong calibration, **loading**).
  - **Environmental**: due to surroundings (temperature, humidity, stray magnetic and electric fields).
  - **Observational**: due to the observer, for example **parallax** (looking at the pointer from a slant). A mirror behind the pointer removes parallax.
- **Random errors**: small errors that remain after all the above are removed; their cause is not known and they change from reading to reading. Cure: take many readings and use statistics (mean, standard deviation).
```

## Guaranteed accuracy and limiting error

When you buy a meter, the maker makes you a promise about the worst it can do. That promise has a trap in it, and the exam loves the trap.

Makers of analog meters state the accuracy as a **percentage of full-scale reading** (FSR). A 0–150 V meter "accurate to ±1 % of full scale" can be wrong by up to $1\% \times 150 = 1.5$ V **anywhere on its scale**. This fixed number of volts is the **limiting error** (guarantee error).

```formula
- Limiting error in units $= \pm(\text{\% accuracy}) \times (\text{full scale})$, the same at every reading.
- Limiting error as a % of the reading $= \dfrac{\text{limiting error in units}}{\text{reading}} \times 100$.
```

```watchout
The same 1.5 V is a small part of a big reading but a big part of a small reading. So **the percentage error rises as the reading falls**. That is why we choose a range in which the reading is near full scale (above about two-thirds of the scale).
```

```example Worked example 1: limiting error at a low reading
A 0–150 V voltmeter has a guaranteed accuracy of 1 % of full-scale reading. It reads 75 V. Find the limiting error in percent.
:::given range $\given{150}$ V, accuracy $\given{1\%}$ of full scale, reading $\given{75}$ V
:::find percentage limiting error at 75 V
:::idea The error in volts is fixed by the full scale. On a small reading it weighs more.
:::step Error in volts. $\fx{\delta A = 1\% \times 150}$
$0.01 \times 150 = 1.5$ V
:::step As a part of the reading.
$1.5/75 = 0.02$
:::step In percent.
$0.02 \times 100 = 2\%$
:::answer $\ans{\pm 2\%}$
Half scale gives double the percentage error. At 83 V it would be $1.5/83 \approx 1.8\%$.
:::more **A tailor with a tape that is 1.5 cm wrong:** on a coat of 150 cm one does not see it, on a sleeve of 75 cm it is 2%, on a collar of 15 cm it is 10%.

**Wrong turns**
- 1%: only at full scale.
- 0.75 V: 1% of the **reading**.

**Quick rule:** % error at a reading = accuracy × (full scale ÷ reading): half scale: double, a tenth: ten times.

**What follows for the choice of range?** Choose the range so that the needle stands in the upper third. For 75 V: better the 100 V range: 1.33%.

**Class of an instrument:** "class 1.0" means just this: 1% of full scale. Class 0.2: laboratory; 1.5: panel.

**Digital meters** give both: "±(0.5% of reading + 2 digits)".
:::remember **% error = accuracy × full scale/reading.** Read in the upper part.
```

```example Worked example 2: range of the reading
A 0–300 V voltmeter has an error of ±2 % of full scale. The true voltage is 30 V. Between what values can the reading lie?
:::given range $\given{300}$ V, $\given{\pm 2\%}$ of full scale, true $\given{30}$ V
:::find range of the reading
:::idea 6 V either way, whatever the needle shows. On 30 V that is much.
:::step Error in volts.
$0.02 \times 300 = 6$ V
:::step Lowest reading.
$30 - 6 = 24$ V
:::step Highest reading.
$30 + 6 = 36$ V
:::answer $\ans{24\ \text{V to}\ 36\ \text{V}}$
That is ±20 % of the 30 V reading: a big range on a small reading, as the watch-out said.
:::more **Same 6 V, different meaning:** at 300 V: 2%, at 150: 4%, at 30: 20%. At 5 V the meter could even show less than nothing.

**Wrong turns**
- 2% of 30: 29.4 to 30.6.
- Only upwards.

**Turned round:** the meter shows 30 V: what is the true voltage? Also between 24 and 36.

**Which range should have been used?** 0 to 50 V: ±1 V: 29 to 31.

**An exam form:** two voltmeters measure 100 V: A: 0 to 100 V, class 1.5; B: 0 to 300 V, class 1.0. Which is better? A: ±1.5 V; B: ±3 V: the "worse" class with the right range wins. Always change the class into **volts** before you compare.
:::remember **± % of full scale, in volts, on both sides.**
```

## How errors combine (limiting errors)

You rarely want just one reading. You measure $V$ and $I$ and then work out $P = VI$. How wrong can $P$ be?

Try it with easy numbers. Say $V = 100$ V but it could be 1 % high (101), and $I = 10$ A but it could be 2 % high (10.2). The true power is 1000 W. The worst result is $101 \times 10.2 = 1030.2$ W, which is 3 % high. And $1 \% + 2 \% = 3 \%$. For a product, the **percentages add**.

What about a division, such as $R = V/I$? The worst case is $V$ high and $I$ **low** at the same time: $101/9.8 = 10.306$ in place of 10, again about 3 %. So they add here too. We cannot hope that errors cancel, because we do not know their directions. "Limiting" means exactly this: assume the worst.

For a sum it is the **units** that add: a 100 ± 2 Ω resistor in series with a 50 ± 1 Ω resistor can be off by up to 3 Ω.

```formula
- **Sum or difference** $y = x_1 \pm x_2$: add the errors **in units**: $\delta y = \delta x_1 + \delta x_2$.
- **Product or quotient** $y = x_1x_2$ or $y = x_1/x_2$: add the **percentage** (relative) errors: $\dfrac{\delta y}{y} = \dfrac{\delta x_1}{x_1} + \dfrac{\delta x_2}{x_2}$.
- **Power** $y = x^n$: relative error is $n$ times: $\dfrac{\delta y}{y} = n\dfrac{\delta x}{x}$.
- Errors **always add** in the worst case, even when the formula divides or subtracts.
```

```example Worked example 3: power from V and I
$V = 220\ \text{V} \pm 1\%$, $I = 5.0\ \text{A} \pm 1\%$, and wattmeter reading $W = 555\ \text{W} \pm 2\%$. Power factor is worked out as $\cos\phi = W/(VI)$. Find the worst-case error in the power factor.
:::given $V$: $\given{1\%}$, $I$: $\given{1\%}$, $W$: $\given{2\%}$
:::find worst error of $W/(VI)$
:::idea In a product or a quotient the percentages add in the worst case.
:::step It is a product and quotient, so add the percentages.
$2\% + 1\% + 1\%$
:::step Total.
$4\%$
:::answer $\ans{\pm 4.0\%}$
Dividing by $V$ and $I$ does not cancel their errors; in the worst case they add.
:::more **Why do they not cancel in a fraction?** In the worst case W is read too high while V and I are read too low: all three push the result up.

**Wrong turns**
- 2 − 1 − 1 = 0%.
- $\sqrt{4 + 1 + 1} = 2.4\%$: this is for independent **standard deviations**, not for limits.

**The value itself:** $\dfrac{555}{1100} = 0.5045$; ±4%: ±0.02: so 0.48 to 0.52.

**Powers count several times:** $P = I^2R$: 2 × error of I + error of R. $\rho = \dfrac{R\pi d^2}{4l}$: the diameter counts double: measure it most carefully.

**The angle:** cos φ = 0.5045 → 59.7°; ±0.02 → about ±1.3°. Near pf 1 a small error in cos φ would mean a large one in φ.
:::remember **× and ÷: add % errors.** Sums: add the absolute errors.
```

### Resistors in parallel: a special case

For $R = \dfrac{R_1R_2}{R_1 + R_2}$, $R_1$ appears on top and bottom, so adding percentages would count the same error twice. The true worst case is found by putting the extreme values:

- smallest $R$ comes from both resistors at their smallest values;
- largest $R$ comes from both at their largest values.

```remember
- If both resistors have the **same** percentage tolerance, the parallel (and the series) combination has the **same** percentage tolerance. Two 1 % resistors in parallel give a 1 % result.
- If the tolerances differ, the result lies between them, nearer the tolerance of the **smaller** resistor (it carries more current, it decides more).
```

```example Worked example 4: 100 Ω and 900 Ω in parallel, each ±5 %
:::given $\given{R_1 = 100\ \Omega}$, $\given{R_2 = 900\ \Omega}$, each $\given{\pm 5\%}$
:::find maximum % error of the parallel value
:::idea If both resistors are 5 % too large, their parallel value is too.
:::step Nominal value.
$\dfrac{100 \times 900}{100 + 900} = \dfrac{90\,000}{1000} = 90\ \Omega$
:::step Largest values.
$R_1 = 105$, $R_2 = 945$
:::step Largest parallel value.
$\dfrac{105 \times 945}{105 + 945} = \dfrac{99\,225}{1050} = 94.5\ \Omega$
:::step Change.
$94.5 - 90 = 4.5\ \Omega$
:::step As a percentage.
$4.5/90 \times 100 = 5\%$
:::answer $\ans{5\%}$
Both are 5 %, so the result is 5 %: the rule in the box.
:::more **Try it with the general formula** (unequal errors): $\dfrac{\Delta R}{R} = \dfrac{R_2}{R_1 + R_2}\varepsilon_1 + \dfrac{R_1}{R_1 + R_2}\varepsilon_2 = 0.9\times5 + 0.1\times5 = 5$ ✓.

**What does it show?** The **smaller** resistor (100 Ω) counts 90%: if it were ±1% and the large one ±5%: only 1.4%. In parallel most current goes through the small one, so it decides. In series the larger one decides.

**Wrong turns**
- 10%: adding as in a product: the formula $\dfrac{R_1R_2}{R_1 + R_2}$ contains three times the same letters: the errors are not independent.
- 2.5%.

**The short proof:** if both are multiplied by 1.05, the result is too: every formula of resistors only gives something with the unit Ω.

**Downwards:** both −5%: 85.5: also −5% ✓.
:::remember **Same % in all parts → same % in the result.**
```

### Which meter gives the smaller error?

A question that looks hard and is not: "Measure 1 A. Which meter should you choose?" Turn each meter's promise into **amperes** and compare. A 20 A meter at ±0.1 % of full scale can be wrong by 0.02 A. A 1 A meter at ±1 % can be wrong by only 0.01 A. The "worse" 1 % meter wins, because its full scale is just above the current you want.

For a digital meter the promise has two parts, such as "0.2 % of reading + 10 counts". A **count** is one step of the last digit. Change the counts to volts, add both parts, then take the percentage of the reading.

## Statistics of random errors

Random errors go up and down by chance, so we treat them the way we treat marks in a class: an average, and a number for how spread out they are.

Two steps need a reason. We **square** the deviations because the plain ones add up to zero (the pluses cancel the minuses). We divide by $n - 1$ and not $n$ for a few readings because the average was worked out from the same readings, so it sits a little too close to them; the smaller divisor makes up for that.

```formula
- **Arithmetic mean** $\bar x = \dfrac{x_1 + x_2 + \dots + x_n}{n}$: the best estimate of the true value.
- **Deviation** of a reading $d_i = x_i - \bar x$ (the deviations add up to zero).
- **Standard deviation** $\sigma = \sqrt{\dfrac{\sum d_i^2}{n - 1}}$ (for a small number of readings; $n$ in place of $n - 1$ for a very large number). **Variance** $= \sigma^2$.
- **Probable error** $= 0.6745\,\sigma$ (half the readings lie within it).
- When independent errors combine **as standard deviations** (not worst case), they add as squares: for $y = f(x_1, x_2)$, $\sigma_y = \sqrt{\left(\dfrac{\partial y}{\partial x_1}\sigma_1\right)^2 + \left(\dfrac{\partial y}{\partial x_2}\sigma_2\right)^2}$. For a plain sum, $\sigma_y = \sqrt{\sigma_1^2 + \sigma_2^2}$.
```

```example Worked example 5: currents with standard deviations
Three parallel branches carry $50 \pm 2$ A, $100 \pm 3$ A and $200 \pm 5$ A, the errors being standard deviations. Find the total current.
:::given $\sigma$: $\given{2}$, $\given{3}$, $\given{5}$ A
:::find total and its standard deviation
:::idea Chance errors rarely all go the same way. So their squares add, not they themselves.
:::step Total current.
$50 + 100 + 200 = 350$ A
:::step Squares of the deviations.
$2^2 + 3^2 + 5^2 = 4 + 9 + 25 = 38$
:::step Square root ($6^2 = 36$, $6.2^2 = 38.4$).
$\sqrt{38} \approx 6.16$
:::answer $\ans{350 \pm 6.16\ \text{A}}$
Worst-case (limiting) addition would have given $\pm 10$ A; standard deviations add as squares, so the result is smaller.
:::more **Why squares?** One error is up, another down: they partly cancel. Like walking: 3 steps east and 4 north: only 5 away from home.

**Wrong turns**
- 10 A: for guaranteed limits.
- Adding relative errors: 4% + 3% + 2.5%: currents are **added**: use amperes.

**What counts most?** The largest: 25 of 38. Halving the 2 A error brings only 6.16 → 5.9; halving the 5 A error: → 4.4. So improve the worst part first.

**For products** the same with per cent: P = VI with 1% and 2%: $\sqrt5 = 2.2\%$.

**Meaning of σ:** 68% of the results lie within ±6.16, 95% within ±12.3.

**How do I see which rule is meant?** Words: "limiting, guaranteed, worst case": plain sum. "Standard deviation, probable error, uncertainty": squares.
:::remember **σ = √(σ₁² + σ₂² + …).** Limits: plain sum.
```

## How the exam asks it

- Gross (human), systematic (instrumental, environmental, observational), random (statistics).
- Limiting error is fixed in volts or amperes ($\%$ × full scale); its percentage grows as the reading falls.
- Sum/difference: add units; product/quotient: add percentages; power $n$: $n$ times.
- Same % tolerance in parallel or series gives the same %.
- Standard deviations add as squares; worst-case errors add directly.

**Typical GATE-style question:** A 0–100 V voltmeter has a guaranteed accuracy of 1% of full scale. When it reads 25 V, the limiting error is (A) 1% (B) 2% (C) 4% (D) 0.25%. Answer: (C), because ±1 V on 25 V is 4%.
