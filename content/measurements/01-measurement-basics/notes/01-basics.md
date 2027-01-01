Step on a bathroom scale five times. It shows 72.4, 72.4, 72.5, 72.4, 72.4 kg. It looks like a very good scale. Then a doctor's scale says 70.0 kg. So your scale is steady, but it is steadily **wrong**.

That one morning holds most of this lesson. How close is a reading to the truth? How well does it repeat? What is the smallest change it can show? Does the act of measuring disturb the thing we measure? Engineers have a word for each, and the exam asks for those words.

## What "measurement" means

To **measure** a quantity is to compare it with a standard of the same kind and say how many times the standard it is. A voltmeter that shows 230 V says "this voltage is 230 times the volt". The thing we measure is called the **measurand**.

There are two ways to compare, and an old shop shows both.

- **Deflection method:** hang the potatoes on a spring balance and read the pointer. It is quick, but the answer is only as good as the spring and the markings on the scale. Almost every pointer meter works this way.
- **Null method:** put the potatoes on a two-pan balance and add standard weights until the beam is level. The beam only has to show "equal", so its own markings do not matter. The answer depends only on the weights, which can be made very exact. It is slower but **more accurate**. Bridges and potentiometers (chapter 2) work this way.

## Static characteristics: the words you must know

These words describe an instrument when the input is steady. Go back to the bathroom scale and meet them one by one.

![Accuracy and precision are two different things](fig:me1-target)

**How close to the truth?** That is **accuracy**. Your scale is about 2.4 kg off, so it is not accurate.

**How close to each other?** That is **precision**, also called reproducibility. Your scale repeats within 0.1 kg, so it is precise. The left target shows exactly this case: a tight group in the wrong place. The cure is **calibration**: compare the instrument with a better one and correct it. That moves the whole group to the centre, so it improves **accuracy**. It cannot make a scattered group tight, so it does not improve precision.

**How wrong, in units?** The **error** is reading minus true value: $72.4 - 70.0 = +2.4$ kg. The **correction** is what you must add to the reading to get the truth: $-2.4$ kg. It is the error with its sign changed.

**What is the smallest change it can show?** That is the **resolution**. If the scale shows 72.4 and then 72.5 but nothing between, its resolution is 0.1 kg.

**What is the smallest thing it notices from zero?** Put a coin on an empty scale and it still says 0.0. Keep adding coins until it first moves. That smallest input from zero is the **threshold**.

**Is there a range where it does nothing?** A stiff old scale may not move until you have added 1 kg, because of friction or loose parts. The largest range of input with no response is the **dead zone**.

**How much does it move for a small input?** A needle that swings 5 mm per milliampere is more **sensitive** than one that swings 1 mm. Sensitivity is output change divided by input change. Turn it upside down (mA per mm) and it is called the **deflection factor**.

Three more words describe bad habits. If the scale reads differently on the way up and on the way down for the same weight, it has **hysteresis**. If the reading creeps slowly though nothing changes (heat, ageing), it has **drift**. If equal steps of input do not give equal steps of output, it lacks **linearity**.

```definition
- **Accuracy**: closeness to the **true value**. **Precision** (reproducibility): closeness of repeated readings to **each other**.
- **Error** $= A_m - A_t$ (measured minus true). **Correction** $= A_t - A_m$; **add** it to the reading.
- **Resolution**: smallest **change** that can be shown. **Threshold**: smallest input **from zero** that is noticed. **Dead zone**: largest range of input with **no** response.
- **Sensitivity** = output change ÷ input change. **Deflection factor** = 1 ÷ sensitivity.
- Good to have: accuracy, sensitivity, reproducibility, linearity. Not wanted: hysteresis, drift, dead zone.
- **Calibration** improves accuracy, not precision. A **null** instrument is more accurate than a deflection instrument.
```

```example Worked example 1: accuracy versus precision
A 0–10 V meter is used five times on a true 5.00 V source. Readings: 5.40, 5.41, 5.39, 5.40, 5.40 V. Is it accurate? Is it precise?
:::given true value $\given{5.00}$ V, readings 5.40, 5.41, 5.39, 5.40, 5.40 V
:::find accuracy and precision
:::idea Think of darts: all five close together, but beside the bull's eye.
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
:::more **Four dartboards:**

| | near each other | near the middle |
|---|---|---|
| precise and accurate | yes | yes |
| precise only | yes | no |
| accurate on average only | no | yes |
| neither | no | no |

Our meter is the second one.

**Wrong turns**
- "Same reading five times, so it must be right": a watch that is 10 minutes fast is also very steady.
- Dividing the error by the **reading** (7.4%): the per cent error refers to the true value.

**What is the correction?** −0.40 V: opposite sign of the error.

**Which fault is worse?** The systematic one is easy to repair if one knows it, but dangerous if not: averaging does not help. Scattered readings get better by averaging: with n readings the error falls with √n.

**Precision is needed for accuracy**, but is not enough.
:::remember **Precise = repeats well. Accurate = near the truth.**
```

```example Worked example 2: resolution of a scale
A pressure gauge reads 0 to 50 kN/m² on a uniform scale of 100 divisions. One-fifth of a division can be read with certainty. Find the resolution.
:::given range $\given{50}$ kN/m², $\given{100}$ divisions, $\given{1/5}$ division readable
:::find resolution
:::idea The smallest step one can still see: a fifth of a division.
:::step Value of one division.
$50/100 = 0.5$ kN/m² per division
:::step One-fifth of a division.
$0.5/5 = 0.1$ kN/m²
:::answer $\ans{\text{resolution} = 0.1\ \text{kN/m}^2}$
Sense check: the gauge can show 10.0, 10.1, 10.2 ... but not 10.05.
:::more **Words that are mixed up**
- **resolution**: smallest step that can be read
- **sensitivity**: movement of the needle per unit: 2 divisions per kN/m² here
- **threshold**: smallest input from zero that moves it at all
- **accuracy**: how near to the truth

**Wrong turns**
- 0.5: value of a whole division.
- Good resolution = good accuracy: a cheap digital meter may show four digits and still be wrong in the second.

**In per cent of full scale:** 0.1/50 = 0.2%.

**Digital instruments:** resolution = one step of the last digit: 3½ digits on 20 V: 10 mV. For an N-bit converter: range ÷ $2^N$: 10 bits on 5 V: 4.9 mV: the same thought.

**A finer scale** is useless if friction or noise are larger than the step.
:::remember **Resolution = range/divisions × readable part.**
```

## Standards of measurement
<!-- gate: skip -->

You trust the doctor's scale because someone checked it with better weights. Those weights were checked with still better ones, and so on up to the unit itself. Each link in that chain is a **standard**.

Why so many links? Every time a standard is used it wears a little. So the best one is used the least, and copies do the daily work.

```remember
| Standard | Kept where | Used for |
|---|---|---|
| **International** | International Bureau of Weights and Measures (BIPM), near Paris | defining the units; not for daily calibration |
| **Primary** | national laboratories (in India the NPL, New Delhi) | checking secondary standards |
| **Secondary** | industry and calibration laboratories | checking working standards |
| **Working** | the ordinary laboratory | **checking and calibrating laboratory instruments** day to day |
```

## Loading effect

Dip a cold, fat thermometer into a small cup of tea. The tea warms the thermometer, and in doing so the tea cools. You read the temperature of tea that has a thermometer in it, not the tea you wanted.

A meter does the same to a circuit. A voltmeter across two points takes a small current. That current causes an extra drop in the circuit, so the voltage there **falls**, and the meter honestly shows the lower value. A reading lower than the voltage that was there before the meter was connected is the **loading effect**.

So a good meter should be hard to notice. A voltmeter needs a **very high** resistance (it takes almost no current). An ammeter, which sits in series, needs a **very low** resistance (it drops almost no voltage). We put numbers on this in the lesson on shunts and multipliers.

## Parts and family names you will be asked
<!-- gate: skip -->

Two small facts, with their reasons.

- The **pointer** is made of **aluminium**. It must be light, so the coil can move it easily, and non-magnetic, so the meter's own field does not pull it. Copper and silver are heavy; steel is magnetic.
- A **multimeter** is one sensitive meter with switches that add shunts, multipliers and a small battery, so the same pointer reads current, voltage and resistance.

## How the exam asks it

- Accuracy: near the truth. Precision: near each other. Calibration helps only accuracy.
- Error $= A_m - A_t$; correction has the opposite sign.
- Resolution (smallest change), threshold (smallest input from zero), dead zone (no response).
- Working standards calibrate laboratory instruments; primary standards sit in national laboratories.
- A meter that reads less than the earlier voltage: loading effect.
- Null type: more accurate than deflection type. Pointer: aluminium. All three of V, I and R: multimeter.

**Typical GATE-style question:** A voltmeter of 1000 Ω/V on its 10 V range reads the voltage across a 10 kΩ resistor in a circuit with 10 kΩ Thevenin resistance. The reading will be (A) correct (B) lower than true, because of loading (C) higher than true (D) zero. Answer: (B)
