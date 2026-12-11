## Why tests instead of loading

To find a big transformer's losses, regulation and efficiency, we could load it fully and measure. But a 500 kVA transformer would need a 500 kVA load, and all that power would be wasted as heat. Two simple tests, each using only a tiny amount of power, give every value in the approximate equivalent circuit (topic 3).

The trick is to make each test show **only one kind of loss**:

- the **open-circuit (OC) test** runs the core at full flux but with almost no current → it shows the **iron loss**;
- the **short-circuit (SC) test** runs the windings at full current but with almost no flux → it shows the **copper loss**.

## The open-circuit (no-load) test

![Open-circuit test](fig:em3-oc-test)

```definition
- **Done on:** the **LV side**. The HV side is left **open**.
- **Applied:** **rated voltage** of the LV side, at rated frequency.
- **Meters:** ammeter, voltmeter, wattmeter → read $V_0$, $I_0$, $W_0$.
- **Gives:** the **iron (core) loss**, and the shunt branch values $R_0$, $X_0$.
```

**Why the wattmeter reads iron loss.** Rated voltage means normal flux ($\phi_m \propto V/f$), so the iron loss is its **full normal** value. The current is only the no-load current, a few percent of rated, so the copper loss ($\propto I^2$) is **negligible**. Whatever the wattmeter reads is, for all purposes, iron loss.

**Why on the LV side.** Rated LV voltage (say 230 V) is easy to get and safe to measure. On the HV side we would need, say, 11 kV.

```formula
$$W_0 = \text{iron loss}\qquad \cos\phi_0 = \frac{W_0}{V_0I_0}$$
$$I_w = I_0\cos\phi_0\qquad I_\mu = I_0\sin\phi_0\qquad R_0 = \frac{V_0}{I_w}\qquad X_0 = \frac{V_0}{I_\mu}$$
(These values belong to the side the test was done on, i.e. the LV side.)
```

```example Worked example 1: from an OC test
An OC test on the LV side of a transformer gives $\given{230\ \text{V}}$, $\given{0.5\ \text{A}}$, $\given{25\ \text{W}}$. Find $R_0$ and $X_0$.
:::given $V_0 = 230$ V, $I_0 = 0.5$ A, $W_0 = 25$ W
:::find $R_0$, $X_0$
:::step No-load pf. $\fx{\cos\phi_0 = W_0/(V_0I_0)}$
$230 \times 0.5 = 115$
$25 \div 115 = 0.217$
:::step $\sin\phi_0$.
$\sqrt{1 - 0.217^2} = \sqrt{0.953} = 0.976$
:::step Working current.
$0.5 \times 0.217 = 0.109$ A
:::step Magnetising current.
$0.5 \times 0.976 = 0.488$ A
:::step $\fx{R_0 = V_0/I_w}$
$230 \div 0.109 = 2110\ \Omega$
:::step $\fx{X_0 = V_0/I_\mu}$
$230 \div 0.488 = 471\ \Omega$
:::answer $\ans{R_0 \approx 2.1\ \text{k}\Omega,\ X_0 \approx 471\ \Omega}$ (LV side). Iron loss = 25 W.
```

## The short-circuit test

![Short-circuit test](fig:em3-sc-test)

```definition
- **Done on:** the **HV side**. The LV side is **shorted** by a thick link.
- **Applied:** a **small voltage**, about **5 to 10 % of rated**, raised slowly until **rated current** flows.
- **Meters:** read $V_{sc}$, $I_{sc}$, $W_{sc}$.
- **Gives:** the **full-load copper loss**, and the series values $R_{eq}$, $X_{eq}$, $Z_{eq}$ (referred to the HV side).
```

**Why iron loss is negligible here.** The applied voltage is only 5 to 10 % of rated, so the flux is only 5 to 10 % of normal. Iron loss goes roughly as $B^2$, so it is less than 1 % of its normal value. Meanwhile rated current is flowing, so the copper loss is its **full-load** value. The wattmeter reads copper loss.

**Why on the HV side.** The HV side has the **smaller** rated current (say 20 A instead of 1000 A), which is easy to measure, and the 5 % voltage needed (say 550 V of 11 kV) is convenient. On the LV side we would need a huge current at a tiny, hard-to-measure voltage.

```formula
$$W_{sc} = \text{copper loss at } I_{sc}\qquad Z_{eq} = \frac{V_{sc}}{I_{sc}}\qquad R_{eq} = \frac{W_{sc}}{I_{sc}^2}\qquad X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$$
If the test was not done at rated current: $P_{cu,FL} = W_{sc}\left(\dfrac{I_{rated}}{I_{sc}}\right)^2$.
```

```example Worked example 2: from an SC test
An SC test on the HV side gives $\given{50\ \text{V}}$, $\given{10\ \text{A}}$, $\given{300\ \text{W}}$. Find $Z_{eq}$, $R_{eq}$ and $X_{eq}$ (HV side).
:::given $V_{sc} = 50$ V, $I_{sc} = 10$ A, $W_{sc} = 300$ W
:::find $Z_{eq}$, $R_{eq}$, $X_{eq}$
:::step $\fx{Z_{eq} = V_{sc}/I_{sc}}$
$50 \div 10 = 5\ \Omega$
:::step $\fx{R_{eq} = W_{sc}/I_{sc}^2}$
$10^2 = 100$
$300 \div 100 = 3\ \Omega$
:::step $\fx{X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}}$
$5^2 - 3^2 = 16$
$\sqrt{16} = 4\ \Omega$
:::answer $\ans{Z_{eq} = 5\ \Omega,\ R_{eq} = 3\ \Omega,\ X_{eq} = 4\ \Omega}$
```

```example Worked example 3: SC test at 90 % current (APSC-type)
An SC test done at $\given{90\ \%}$ of rated current gives a loss of $\given{81\ \text{W}}$. Find the full-load copper loss.
:::given $W_{sc} = 81$ W at $I = 0.9 I_{rated}$
:::find $P_{cu,FL}$
:::step Copper loss ∝ current². Square the fraction.
$0.9^2 = 0.81$
:::step Scale up. $\fx{P_{cu,FL} = W_{sc}/0.81}$
$81 \div 0.81 = 100$ W
:::answer $\ans{P_{cu,FL} = 100\ \text{W}}$
```

## Choosing the meters

```remember
- **OC test:** rated voltage, very small current, **very low power factor** (0.1 to 0.3). An ordinary wattmeter would barely move, so use a **low power factor (LPF) wattmeter** with a **small current range**.
- **SC test:** rated current, small voltage, moderate power factor → an ordinary (**high pf**, UPF) wattmeter with a current range above the rated current.
```

```example Worked example 4: pick the wattmeters (APSC-type)
A $\given{230/115\ \text{V}}$, $\given{2\ \text{kVA}}$ transformer is to be tested. Available: W1 250 V, 10 A, LPF; W2 250 V, 5 A, LPF; W3 150 V, 10 A, HPF; W4 150 V, 5 A, HPF. Which wattmeters for the OC and SC tests?
:::given ratings of the four wattmeters
:::find wattmeter for OC, wattmeter for SC
:::step OC test is done on the LV (115 V) side at rated voltage, tiny current, low pf.
Needs: voltage range ≥ 115 V, LPF, small current → W2 (250 V, 5 A, LPF)
:::step SC test is done on the HV (230 V) side at rated current. Rated HV current. $\fx{I = S/V}$
$2000 \div 230 = 8.7$ A
:::step It needs a current range above 8.7 A, a small voltage, ordinary pf.
→ W3 (150 V, 10 A, HPF)
:::answer $\ans{\text{W2 for the OC test, W3 for the SC test}}$
```

## Two more tests worth knowing

- **Sumpner's (back-to-back) test:** two **identical** transformers; their primaries are in parallel across the supply, and their secondaries are connected in series opposition. The primary supply gives only the iron loss of both; a small voltage injected in the secondary loop circulates full-load current, giving the copper loss of both. It allows a **heat run** (temperature-rise test) at full load without wasting full-load power.
- **Polarity test:** checks which ends of the two windings have the same instantaneous polarity, needed before connecting transformers in parallel or in three-phase banks.

## How the exam asks it

```remember
**One-liners that keep coming:**
- OC test: **LV side**, **rated voltage**, HV open → **iron loss**, $R_0$, $X_0$.
- SC test: **HV side**, **rated current** at 5 to 10 % voltage, LV shorted → **full-load copper loss**, $R_{eq}$, $X_{eq}$.
- In the SC test iron loss is negligible because the **flux is very small** (low applied voltage).
- In the OC test copper loss is negligible because the **current is very small**.
- OC test needs an **LPF wattmeter**.
- Copper loss scales with **current²**; iron loss is constant.
- Sumpner's test: two identical transformers, heat run at full load.
```

```watchout
- OC on the **LV** side, SC on the **HV** side. Don't swap them.
- In the SC test the HV winding is **energised** and the LV winding is **shorted**.
- SC test values are referred to the side on which the test was done (HV).
```
