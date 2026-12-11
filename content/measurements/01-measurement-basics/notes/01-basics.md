## What "measurement" means

To **measure** a quantity is to compare it with a standard of the same kind and say how many times the standard it is. When a voltmeter shows 230 V, it is saying "this voltage is 230 times the volt". The thing we measure (the voltage, the current, the resistance) is called the **measurand**.

Every measurement has three parts: the **quantity** being measured, the **instrument** that measures it, and the **person or system** that reads the instrument. Each part can add an error. This chapter is about the words used to describe how good a measurement is, the errors, and the common **indicating instruments** (the pointer meters) used for current and voltage.

## Static characteristics: the words you must know

These describe how an instrument behaves when the input is steady (not changing with time).

```definition
- **True value**: the exact value of the quantity. We never know it perfectly; in practice it is the value given by a much better (standard) instrument.
- **Accuracy**: how close the reading is to the **true value**. A meter that reads 99 V for a true 100 V is accurate to 1 %.
- **Precision**: how close repeated readings are to **each other** (reproducibility). A meter that reads 95.1, 95.0, 95.1 V every time for a true 100 V is **precise but not accurate**.
- **Error**: reading minus true value. **Static error** $= A_m - A_t$ (measured minus true).
- **Correction**: true minus reading $= A_t - A_m$ (the opposite sign of error); you **add** it to the reading.
- **Resolution** (discrimination): the **smallest change** of input that the instrument can show. On a scale it is the value of the smallest division you can read.
- **Threshold**: the smallest input, starting **from zero**, that gives a detectable output.
- **Dead zone** (dead band): the largest range of input for which there is **no** response (often due to friction or backlash).
- **Sensitivity**: output change per unit input change, $\dfrac{\Delta\,\text{output}}{\Delta\,\text{input}}$, for example mm of pointer movement per mA. Its reciprocal is called the **deflection factor** (inverse sensitivity).
- **Linearity**: how closely the output follows a straight line against the input.
- **Hysteresis**: the reading is different when the input is going up from when it is coming down (same input).
- **Drift**: slow change of the reading with time when the input is constant (due to temperature, ageing).
```

```example Worked example 1: accuracy versus precision
A 0–10 V meter is used five times on a true 5.00 V source. Readings: 5.40, 5.41, 5.39, 5.40, 5.40 V. Is it accurate? Is it precise?
:::given true value $\given{5.00}$ V, readings 5.40, 5.41, 5.39, 5.40, 5.40 V
:::find accuracy and precision
:::step Average reading.
$(5.40 + 5.41 + 5.39 + 5.40 + 5.40)/5 = 27.00/5 = 5.40$ V
:::step Error of the average.
$5.40 - 5.00 = 0.40$ V
:::step As a percentage of the true value.
$0.40/5.00 \times 100 = 8\%$
:::step Spread of the readings.
largest − smallest $= 5.41 - 5.39 = 0.02$ V
:::answer $\ans{\text{precise (spread only 0.02 V) but not accurate (8 \% high)}}$
Precision can be good while accuracy is poor. Calibration (comparing with a standard and correcting) removes such a constant error and improves **accuracy**; it cannot improve **precision**.
```

```example Worked example 2: resolution of a scale
A pressure gauge reads 0 to 50 kN/m² on a uniform scale of 100 divisions. One-fifth of a division can be read with certainty. Find the resolution.
:::given range $\given{50}$ kN/m², $\given{100}$ divisions, $\given{1/5}$ division readable
:::find resolution
:::step Value of one division.
$50/100 = 0.5$ kN/m² per division
:::step One-fifth of a division.
$0.5/5 = 0.1$ kN/m²
:::answer $\ans{\text{resolution} = 0.1\ \text{kN/m}^2}$
Sense check: the gauge can show 10.0, 10.1, 10.2 ... but not 10.05.
```

## Standards of measurement

A **standard** is a physical copy of a unit used to calibrate other instruments. They form a chain, from the most exact to the everyday:

```remember
| Standard | Kept where | Used for |
|---|---|---|
| **International** | International Bureau of Weights and Measures (BIPM), Paris | defining the units; not for calibration work |
| **Primary** | national laboratories (in India the NPL, New Delhi) | checking secondary standards |
| **Secondary** | industry and calibration labs | checking working standards |
| **Working** | the ordinary laboratory and the shop floor | **checking and calibrating laboratory instruments** day to day |
```

## Loading effect

When you connect a meter, it draws some power from the circuit and so **changes** the very quantity it is measuring. A voltmeter in parallel takes a small current; this lowers the voltage it is connected across, so it shows **less** than the voltage that existed before it was connected. This is the **loading effect**. A voltmeter must have a **very high** resistance and an ammeter a **very low** resistance to keep loading small. We will put numbers on this in the topic on shunts and multipliers.

## How the exam asks it

- Accuracy = closeness to the true value; precision = closeness of repeated readings to each other.
- Calibration improves accuracy, not precision.
- Error $= A_m - A_t$; correction $= A_t - A_m$.
- Resolution: smallest change shown; threshold: smallest input from zero; dead zone: range with no response.
- Sensitivity = output/input; deflection factor = 1/sensitivity.
- Working standards calibrate lab instruments; primary standards are in national labs.
- Loading: a meter disturbs the circuit; a voltmeter reads low.

**Typical GATE-style question:** A voltmeter of 1000 Ω/V on its 10 V range reads the voltage across a 10 kΩ resistor in a circuit with 10 kΩ Thevenin resistance. The reading will be (A) correct (B) lower than true, because of loading (C) higher than true (D) zero. Answer: (B)
