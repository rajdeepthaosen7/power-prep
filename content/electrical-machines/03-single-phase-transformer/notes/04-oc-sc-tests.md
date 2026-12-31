## Why tests instead of loading

To find a big transformer's losses, regulation and efficiency, we could load it fully and measure. But a 500 kVA transformer would need a 500 kVA load, and all that power would be wasted as heat, for hours, in a test room. Two simple tests, each using only a tiny amount of power, give every value in the approximate equivalent circuit (lesson 3).

The trick is to make each test show **only one kind of loss**. Remember what each loss depends on (lesson 1):

- the **iron loss** depends on the **flux**, i.e. on the **voltage** (V/f);
- the **copper loss** depends on the **current**, as $I^2R$.

So:

- the **open-circuit (OC) test** runs the core at **full voltage** (full flux) but with almost **no current** → it shows the **iron loss**;
- the **short-circuit (SC) test** runs the windings at **full current** but at a **tiny voltage** (almost no flux) → it shows the **copper loss**.

It is like testing a car's engine and its brakes separately: you do not need to drive at full speed down a hill to learn about each one.

## What each test "sees" of the equivalent circuit

Before the details, look at the approximate equivalent circuit in each test. In each case one part of the circuit does all the work and the other part can be ignored.

![(a) In the OC test only the shunt branch R0, X0 matters; the series parts carry almost no current. (b) In the SC test only the series Req, Xeq matter; the shunt branch gets almost no voltage](fig:em3-test-equivalents)

- **OC test (a):** the output is open, so the only current is $I_0$, which flows into the shunt branch. The series $R$ and $X$ carry this tiny current: their drop and loss are negligible. **The meters see only $R_0$ and $X_0$.**
- **SC test (b):** the output is shorted, so the current is limited only by the small series impedance, and full current flows at a few percent of rated voltage. The shunt branch has only that few percent of voltage across it: its current and loss are negligible. **The meters see only $R_{eq}$ and $X_{eq}$.**

## The open-circuit (no-load) test

![Open-circuit test](fig:em3-oc-test)

```definition
- **Done on:** the **LV side**. The HV side is left **open**.
- **Applied:** **rated voltage** of the LV side, at rated frequency.
- **Meters:** ammeter, voltmeter, wattmeter → read $V_0$, $I_0$, $W_0$.
- **Gives:** the **iron (core) loss**, and the shunt branch values $R_0$, $X_0$.
```

**Why the wattmeter reads iron loss.** Rated voltage at rated frequency means normal flux ($\phi_m$ is proportional to $V/f$), so the iron loss is its **full normal** value, exactly as in service. The current is only the no-load current, a few percent of rated, so the copper loss (which goes as $I^2$) is a few percent **squared** of full-load copper loss: 3 % of the current gives $0.03^2 = 0.0009$, under 0.1 % of the full-load copper loss. Whatever the wattmeter reads is, for all purposes, iron loss.

**Why on the LV side.** Rated LV voltage (say 230 V) is easy to get and safe to measure. On the HV side we would need, say, 11 kV, with dangerous terminals and costly instruments. The flux is the same either way (same volts per turn), so the iron loss measured is the same.

### Getting R0 and X0 from the three readings

The three readings fix the current triangle of lesson 2.

![(a) The OC readings split I0 into Iw and Iμ. (b) The SC readings give the impedance triangle Req, Xeq, Zeq](fig:em3-oc-sc-triangles)

1. **Power factor.** The wattmeter reads the real power $V_0I_0\cos\phi_0$. Divide by the voltmeter × ammeter reading: $\cos\phi_0 = \dfrac{W_0}{V_0I_0}$.
2. **Split the current.** $I_w = I_0\cos\phi_0$ (along $V$) and $I_\mu = I_0\sin\phi_0$ (90° behind).
3. **Ohm's law on each branch** (they are in parallel, both at $V_0$): $R_0 = V_0/I_w$, $X_0 = V_0/I_\mu$.

A shortcut for $R_0$: all of $W_0$ goes into $R_0$, so $W_0 = V_0^2/R_0$ and $R_0 = V_0^2/W_0$. It gives the same answer.

```formula
$$W_0 = \text{iron loss}\qquad \cos\phi_0 = \frac{W_0}{V_0I_0}$$
$$I_w = I_0\cos\phi_0\qquad I_\mu = I_0\sin\phi_0\qquad R_0 = \frac{V_0}{I_w} = \frac{V_0^2}{W_0}\qquad X_0 = \frac{V_0}{I_\mu}$$
(These values belong to the side the test was done on, i.e. the LV side. To refer them to the HV side, multiply by $(N_{HV}/N_{LV})^2$.)
```

```example Worked example 1: from an OC test
An OC test on the LV side of a transformer gives $\given{230\ \text{V}}$, $\given{0.5\ \text{A}}$, $\given{25\ \text{W}}$. Find $R_0$ and $X_0$.
:::given $V_0 = 230$ V, $I_0 = 0.5$ A, $W_0 = 25$ W
:::find $R_0$, $X_0$
:::idea Nothing on the other side, full voltage: only the iron works. The watts are the iron loss.
:::step No-load pf. $\fx{\cos\phi_0 = W_0/(V_0I_0)}$
$230 \times 0.5 = 115$
$25 \div 115 = 0.217$
:::step $\sin\phi_0$.
$0.217^2 = 0.047$
$1 - 0.047 = 0.953$
$\sqrt{0.953} = 0.976$
:::step Working current.
$0.5 \times 0.217 = 0.109$ A
:::step Magnetising current.
$0.5 \times 0.976 = 0.488$ A
:::step $\fx{R_0 = V_0/I_w}$
$230 \div 0.109 = 2110\ \Omega$
:::step $\fx{X_0 = V_0/I_\mu}$
$230 \div 0.488 = 471\ \Omega$
:::answer $\ans{R_0 \approx 2.1\ \text{k}\Omega,\ X_0 \approx 471\ \Omega}$ (LV side). Iron loss = 25 W. Check with the shortcut: $230^2/25 = 52\,900/25 = 2116\ \Omega$ ✓.
:::more **Weigh the empty truck:** full voltage, no load: only the iron is on the scale.

**Wrong turns**
- R₀ = W/I² = 100 Ω: series thinking.
- X₀ = V/I = 460.
- Copper loss of I₀: 0.25 × 0.1 = nothing.

**Why on the LV side?** Low, safe voltage easily available; I₀ in amperes larger, better to read. HV side open: beware: full high voltage there!

**Shortcut:** R₀ = V²/W; X₀ from Q = √(115² − 25²) = 112.3 VAr: 230²/112.3 = 471 ✓ no angles at all.

**To HV:** × a².

**Wattmeter:** LPF type, pf 0.22 ✓.

**If the test were done at 10% overvoltage:** watt +20 to 25%, current perhaps double.

**What does the test not show?** Load losses, leakage X, temperature rise.
:::remember **OC: V, I, W → R₀, X₀.** LV side.
```

## The short-circuit test

![Short-circuit test](fig:em3-sc-test)

```definition
- **Done on:** the **HV side**. The LV side is **shorted** by a thick link.
- **Applied:** a **small voltage**, about **5 to 10 % of rated**, raised slowly from zero until **rated current** flows.
- **Meters:** read $V_{sc}$, $I_{sc}$, $W_{sc}$.
- **Gives:** the **full-load copper loss**, and the series values $R_{eq}$, $X_{eq}$, $Z_{eq}$ (referred to the HV side).
```

**Why so small a voltage is enough.** With the output shorted, the only thing limiting the current is the series impedance $Z_{eq}$, which is small: it drops only 5 to 10 % of rated voltage at full current (that is what "5 % impedance" means, lesson 3). So 5 to 10 % of rated voltage already drives full current. Never apply full voltage with the output shorted: that would drive 10 to 20 times rated current.

**Why iron loss is negligible here.** The applied voltage is only about 5 % of rated, so the flux is only about 5 % of normal. Iron loss goes roughly as $B^2$ (between $B^{1.6}$ and $B^2$), so it falls to about $0.05^2 = 0.0025$ of its normal value: a quarter of one percent. Meanwhile rated current is flowing, so the copper loss is its **full-load** value. The wattmeter reads copper loss.

**Why on the HV side.** The HV side has the **smaller** rated current (say 20 A instead of 1000 A), which is easy to measure, and the 5 % voltage needed (say 550 V of 11 kV) is convenient to read. On the LV side we would need a huge current at a tiny, hard-to-measure voltage (5 % of 230 V is under 12 V).

### Getting Req, Xeq and Zeq from the three readings

Now the meters see a simple series $R$–$X$ circuit (figure (b) above):

1. **The whole impedance**, by Ohm's law: $Z_{eq} = V_{sc}/I_{sc}$.
2. **The resistance**, from the power: only a resistance takes real power, and here all of it goes into $R_{eq}$. So $W_{sc} = I_{sc}^2R_{eq}$, giving $R_{eq} = W_{sc}/I_{sc}^2$.
3. **The reactance**, from the impedance triangle ($Z^2 = R^2 + X^2$ for a series circuit): $X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$.

```formula
$$W_{sc} = \text{copper loss at } I_{sc}\qquad Z_{eq} = \frac{V_{sc}}{I_{sc}}\qquad R_{eq} = \frac{W_{sc}}{I_{sc}^2}\qquad X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}$$
If the test was not done at rated current: $P_{cu,FL} = W_{sc}\left(\dfrac{I_{rated}}{I_{sc}}\right)^2$ (copper loss goes as current squared).
```

```example Worked example 2: from an SC test
An SC test on the HV side gives $\given{50\ \text{V}}$, $\given{10\ \text{A}}$, $\given{300\ \text{W}}$. Find $Z_{eq}$, $R_{eq}$ and $X_{eq}$ (HV side).
:::given $V_{sc} = 50$ V, $I_{sc} = 10$ A, $W_{sc} = 300$ W
:::find $Z_{eq}$, $R_{eq}$, $X_{eq}$
:::idea Shorted, a few volts are enough for full current. The iron sleeps, the watts are copper loss.
:::step $\fx{Z_{eq} = V_{sc}/I_{sc}}$
$50 \div 10 = 5\ \Omega$
:::step $\fx{R_{eq} = W_{sc}/I_{sc}^2}$
$10^2 = 100$
$300 \div 100 = 3\ \Omega$
:::step $\fx{X_{eq} = \sqrt{Z_{eq}^2 - R_{eq}^2}}$
$5^2 - 3^2 = 25 - 9 = 16$
$\sqrt{16} = 4\ \Omega$
:::answer $\ans{Z_{eq} = 5\ \Omega,\ R_{eq} = 3\ \Omega,\ X_{eq} = 4\ \Omega}$. The SC power factor is $300/(50 \times 10) = 0.6$: moderate, not low.
:::more **Push the truck with its brakes on:** a small force shows the friction of the wheels.

**Wrong turns**
- R = V²/W = 8.3: that is for the parallel branch.
- X = Z − R = 2.
- Full voltage applied: 400 A in place of 10: destroyed.

**Why on the HV side?** Small rated current, and the few per cent of a high voltage are easy to produce.

**Is the iron loss really negligible?** At 50 V of, say, 1000: flux 5%: loss 0.25% ✓.

**3-4-5** ✓.

**From it all else:** rated V = 1000, S = 10 kVA: ε_r = 3%, ε_x = 4%, ε_z = 5%: regulation at 0.8 lag: 2.4 + 2.4 = 4.8%; short-circuit current 20 ×.

**At another temperature:** R × (235 + 75)/(235 + 25) = 1.19; X unchanged: the standard asks for 75 °C.
:::remember **SC: Z = V/I, R = W/I², X by Pythagoras.** HV side.
```

```example Worked example 3: SC test at 75 % current (APSC-type)
An SC test done at $\given{75\ \%}$ of rated current gives a loss of $\given{45\ \text{W}}$. Find the full-load copper loss.
:::given $W_{sc} = 45$ W at $I = 0.75\,I_{rated}$
:::find $P_{cu,FL}$
:::idea Copper loss goes with the square of the current. At 75 % current only 56 % of the loss is seen.
:::step Copper loss goes as current squared. Square the fraction.
$0.75^2 = 0.5625$
:::step Scale up. $\fx{P_{cu,FL} = W_{sc}/0.5625}$
$45 \div 0.5625 = 80$ W
:::answer $\ans{P_{cu,FL} = 80\ \text{W}}$. Sense check: at 75 % current the loss should be a little over half the full-load loss, and $45/80 = 0.56$ ✓.
:::more **A price for a small bag, scaled up by area, not by length.**

**Wrong turns**
- 45/0.75 = 60.
- 45 × 0.5625 = 25.
- Iron loss added.

**By voltage too:** at 75% current the SC voltage is also 75%.

**At half load the loss is** 20 W; at 120%: 115 W.

**Why was the test not done at full current?** Source too small, or winding must not get warm.

**Continuation in exams:** iron loss 45 W: best load √(45/80) = 0.75: at that very current: nice coincidence: SC loss = iron loss at the test current tells directly: "maximum efficiency at 75%".

**In per cent of rating:** for 5 kVA: 1.6% = ε_r.

**Square law** also for the voltage drop? No: drop ∝ I, loss ∝ I²: keep apart: example 6 of the regulation lesson.
:::remember **P_FL = W/(fraction)².**
```

## Putting the two tests together

Two quick tests, six readings, and we know the whole approximate circuit. From it we can predict the transformer's behaviour at any load without ever loading it.

```example Worked example 4: the whole equivalent circuit from the two tests
A $\given{10\ \text{kVA}}$, $\given{2000/200\ \text{V}}$ transformer gives:
OC test (LV side): $\given{200\ \text{V}}$, $\given{2\ \text{A}}$, $\given{120\ \text{W}}$. SC test (HV side): $\given{100\ \text{V}}$, $\given{5\ \text{A}}$, $\given{250\ \text{W}}$.
Find the circuit referred to the HV side, and the % resistance and % impedance.
:::given OC: 200 V, 2 A, 120 W (LV). SC: 100 V, 5 A, 250 W (HV). Turns ratio 10.
:::find $R_0$, $X_0$ (HV side), $R_{eq}$, $X_{eq}$, $\varepsilon_r$, $\varepsilon_z$
:::idea Each test shows one half of the circuit: the open test the iron branch, the short test the copper branch. Then bring both to the same side.
:::step OC power factor.
$200 \times 2 = 400$
$120 \div 400 = 0.3$
:::step $\sin\phi_0$.
$1 - 0.09 = 0.91$
$\sqrt{0.91} = 0.954$
:::step The two currents.
$I_w = 2 \times 0.3 = 0.6$ A
$I_\mu = 2 \times 0.954 = 1.908$ A
:::step Shunt branch on the LV side.
$R_0 = 200 \div 0.6 = 333\ \Omega$
$X_0 = 200 \div 1.908 = 104.8\ \Omega$
:::step Refer to the HV side: multiply by $10^2 = 100$.
$R_0 = 333 \times 100 = 33.3\ \text{k}\Omega$
$X_0 = 104.8 \times 100 = 10.5\ \text{k}\Omega$
:::step Rated HV current, to check the SC test was at full load.
$10\,000 \div 2000 = 5$ A ✓
:::step Series values.
$Z_{eq} = 100 \div 5 = 20\ \Omega$
$R_{eq} = 250 \div 5^2 = 250 \div 25 = 10\ \Omega$
$X_{eq} = \sqrt{20^2 - 10^2} = \sqrt{300} = 17.3\ \Omega$
:::step Per-unit drops. $\fx{\varepsilon_r = P_{cu,FL}/S}$, $\fx{\varepsilon_z = V_{sc}/V_{rated}}$
$250 \div 10\,000 = 0.025$
$100 \div 2000 = 0.05$
:::answer $\ans{R_0 = 33.3\ \text{k}\Omega,\ X_0 = 10.5\ \text{k}\Omega,\ R_{eq} = 10\ \Omega,\ X_{eq} = 17.3\ \Omega\ \text{(HV side)};\ \varepsilon_r = 2.5\ \%,\ \varepsilon_z = 5\ \%}$. Iron loss 120 W and full-load copper loss 250 W are now known too, which is all lesson 6 needs for efficiency.
:::more **Two photographs from two sides make the whole person.**

**Wrong turns**
- OC values left on the LV side, SC on the HV: mixing.
- R₀ ÷ 100.
- %Z = 100/200.

**SC part:** Z = 20 Ω, R = 10, X = 17.3; rated HV current 5 A ✓ test at full load; ε_z = 100/2000 = 5% ✓ directly from the voltage; ε_r = 250/10,000 = 2.5% ✓ directly from the watts: two one-line results which one should always use.

**Efficiency at full load, pf 1:** 10,000/(10,000 + 120 + 250) = 96.4%.

**Best load:** √(120/250) = 0.69.

**Regulation at 0.8 lagging:** 2.5 · 0.8 + 4.33 · 0.6 = 4.6%.

**Six answers** from six meter readings, without ever loading it: saves 10 kW of load: the charm of the two tests.
:::remember **LV to HV: × a².** ε_z = V_sc/V_rated.
```

## Choosing the meters

Each test has an unusual power factor, and that decides the wattmeter.

**OC test.** The pf is very low (0.1 to 0.3). An ordinary wattmeter is built so that its pointer reaches full scale at **unity pf** with full voltage and full current. Suppose it is a 250 V, 5 A meter: full scale = $250 \times 5 = 1250$ W. The OC power in worked example 1 was 25 W, just 2 % of the scale: the pointer would barely move, and the reading would be mostly error. A **low power factor (LPF) wattmeter** is built to reach full scale at, say, pf 0.2: full scale = $250 \times 5 \times 0.2 = 250$ W, so 25 W is now 10 % of the scale, and with a smaller current range even more. The current range should also be **small**, because $I_0$ is small.

**SC test.** The pf is moderate (often 0.3 to 0.6, see worked example 2), the current is full rated current and the voltage is small. An ordinary (**high pf**, UPF) wattmeter works well; its current range must be **above** rated current, and its voltage range can be small.

```remember
- **OC test:** rated voltage, very small current, **very low power factor** (0.1 to 0.3). Use a **low power factor (LPF) wattmeter** with a **small current range**.
- **SC test:** rated current, small voltage, moderate power factor → an ordinary (**high pf**, UPF) wattmeter with a current range above the rated current.
```

```example Worked example 5: pick the wattmeters (APSC-type)
A $\given{440/220\ \text{V}}$, $\given{5\ \text{kVA}}$ transformer is to be tested. Available: W1 300 V, 5 A, LPF; W2 300 V, 15 A, LPF; W3 100 V, 15 A, HPF; W4 100 V, 5 A, HPF. Which wattmeter for the OC test, and which for the SC test?
:::given ratings of the four wattmeters
:::find wattmeter for OC, wattmeter for SC
:::idea Ask of each test: what voltage, what current, what power factor? The meter must just fit all three.
:::step OC test: on the LV (220 V) side at rated voltage. Voltage range needed:
at least 220 V → 300 V meters only (W1 or W2)
:::step OC current is tiny: rated LV current is $5000 \div 220 = 22.7$ A, and $I_0$ is 2 to 5 % of it.
$0.02 \times 22.7 = 0.45$ A
$0.05 \times 22.7 = 1.1$ A
:::step Small current and low pf → small current range, LPF.
W1 (300 V, 5 A, LPF)
:::step SC test: on the HV (440 V) side at rated current. $\fx{I = S/V}$
$5000 \div 440 = 11.4$ A → needs the 15 A range
:::step SC voltage is 5 to 10 % of 440 V.
$0.05 \times 440 = 22$ V
$0.10 \times 440 = 44$ V → a 100 V range is enough
:::step Moderate pf → ordinary (HPF) meter.
W3 (100 V, 15 A, HPF)
:::answer $\ans{\text{W1 for the OC test, W3 for the SC test}}$
:::more **The right ladle for each pot.**

**Wrong turns**
- W2 for OC "to be safe": 0.5 A on a 15 A scale: needle hardly moves.
- W4 for SC: 11.4 A burns the 5 A coil.
- Tests on the exchanged sides.

**Expected readings:** OC: say 50 W: full scale of W1: 300 × 5 × 0.2 = 300 W ✓ readable. SC: say 100 W at 30 V, 11.4 A: pf 0.3 to 0.6: full scale 1500 W with HPF: small deflection but fits.

**Rule:** current and voltage ranges are limits (coils burn); pf type decides about readability.

**The same for ammeter, voltmeter:** OC: 0 to 2 A, 300 V; SC: 15 A, 50 V.

**Autotransformer** (variac): 0 to 270 V for OC; in SC start from zero: turned too quickly it gives ten times the current.

**APSC and viva** love this one.
:::remember **OC: full volts, small current, LPF. SC: few volts, full current, ordinary pf.**
```

## Two more tests worth knowing

**Sumpner's (back-to-back) test.** The OC and SC tests are done one at a time, so the transformer never has full flux and full current **together**. That is fine for losses, but not for a **heat run** (a temperature-rise test), which needs both losses at once for hours. Sumpner's test does this with two **identical** transformers:

![Sumpner's back-to-back test: primaries in parallel on the supply (W1 reads the iron loss of both); secondaries joined in series opposition, with a small injected voltage driving full-load current round them (W2 reads the copper loss of both)](fig:em3-sumpner)

- Their **primaries are in parallel** across the rated supply. This gives both cores full flux. With the secondaries cancelling each other, no load current flows from this supply, so W₁ reads only the **iron loss of both**.
- Their **secondaries are in series opposition** (joined so their voltages cancel), so no current flows round them by itself. A small extra voltage injected into this loop (from a small regulating transformer) drives **full-load current** round it. The current is limited only by the two series impedances, so the voltage needed is small, and W₂ reads the **full-load copper loss of both**.

The supply gives only the losses, yet both transformers run at full flux and full current, exactly as in service. Each transformer's iron loss is $W_1/2$ and its full-load copper loss is $W_2/2$.

**Polarity test:** checks which ends of the two windings have the same instantaneous polarity (the dots). It is needed before connecting transformers in parallel or in three-phase banks: a wrong connection would short the windings through each other. One end of each winding is joined, a low voltage is applied to one winding, and a voltmeter across the two free ends reads either the **sum** or the **difference** of the two voltages. The difference means the joined ends have the same polarity.

## How the exam asks it

```remember
**One-liners that keep coming:**
- OC test: **LV side**, **rated voltage**, HV open → **iron loss**, $R_0$, $X_0$.
- SC test: **HV side**, **rated current** at 5 to 10 % voltage, LV shorted → **full-load copper loss**, $R_{eq}$, $X_{eq}$.
- In the SC test iron loss is negligible because the **flux is very small** (low applied voltage).
- In the OC test copper loss is negligible because the **current is very small**.
- OC test needs an **LPF wattmeter** with a small current range.
- Copper loss scales with **current²**; iron loss is constant.
- The SC voltage as a % of rated = the **% impedance**.
- Sumpner's test: two identical transformers, heat run at full load, supply gives only the losses.
```

```watchout
- OC on the **LV** side, SC on the **HV** side. Don't swap them.
- In the SC test the HV winding is **energised** and the LV winding is **shorted**.
- SC test values are referred to the side on which the test was done (HV); OC values to the LV side.
- If the SC test is not at rated current, scale the loss by the **square** of the current ratio.
```

**Typical GATE-style question:** *"During the SC test on a transformer, the wattmeter reading mainly gives…"* the **copper loss** (full-load copper loss if done at rated current), because the low voltage keeps the flux, and so the iron loss, tiny.
