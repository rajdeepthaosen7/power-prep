The CT gave us a safe copy of the current. For power we also need a safe copy of the voltage. This half is easier, because the PT is simply a small, very careful step-down transformer. The interesting part is that nearly everything about it is the **opposite** of the CT, and each opposite has the same single reason: one sits in series, the other sits across.

## Potential transformer (PT)

![CT in series, PT across the line](fig:me4-pt)

The primary is connected **across** the line, like a voltmeter. The secondary gives **110 V** to voltmeters, the pressure coils of wattmeters, and relays. All of these have a **high** impedance, so the PT supplies only a little current. It works almost at **no load**, nearly open-circuited.

```formula
$$\frac{V_1}{V_2} \approx \frac{N_1}{N_2}, \qquad \text{line voltage} = \text{reading}\times K_n$$
```

What if its secondary is **shorted** by mistake? The line voltage is strong and does not fall, so a huge current flows and burns the winding. So a PT must **never be shorted**, and it has fuses. Leaving it open is harmless. (The CT is just the other way round.)

One end of the secondary is always **earthed**. If the insulation inside ever fails, the meter does not rise to line voltage.

Above about 66 kV, a winding that can stand the full voltage becomes very costly. So a chain of capacitors first divides the voltage, and a small PT takes the last piece. This is the **capacitive voltage transformer (CVT)**. The same capacitors also let telephone and relay signals onto the line.

## Errors of a PT

The winding has some resistance and leakage reactance, so a little voltage is lost inside, and it is turned by a small angle. So we get a ratio error and a phase angle error once more. Both grow with the burden.

```remember
Ratio and phase errors of instrument transformers come from their own **open-circuit and short-circuit parameters** (exciting current, winding resistance, leakage reactance). They are not faults of the meter connected to them.
```

## CT versus PT

Do not learn this table by heart. Start from the first row, "series" and "across", and work out the others.

```remember
| Point | CT | PT |
|---|---|---|
| Primary connected in | **series** | **parallel** (across the line) |
| Primary current decided by | the **line** | the **secondary burden** |
| Secondary rating | 5 A or 1 A | 110 V |
| Works nearly | **short-circuited** | **open-circuited** |
| Danger if the secondary is | **open** | **shorted** |
| Core flux | small, changes with current | almost constant |
```

```example Using both with a wattmeter
:::given
A wattmeter is connected through a 100/5 A CT and an 11000/110 V PT. It reads 400 W.
:::find
Power in the line (ignoring errors).
:::idea Current is made 20 times smaller, voltage 100 times, so power 2000 times.
:::step CT ratio
$20$
:::step PT ratio
$100$
:::step Multiplier $= 20\times100$
$2000$
:::step Power $= 400\times2000$
$800\,000$ W
:::answer
**800 kW.**
:::more **A photo that is 20 times too small in width and 100 times in height:** the area is 2000 times too small.

**Wrong turns**
- 400 × 100 = 40 kW; × 20 = 8 kW: only one ratio.
- 120: ratios added.
- 100/5 = 20 and 11,000/110 = 100 ✓ but √3 put in: this is one wattmeter: no.
- pf multiplied again: the wattmeter already contains it.

**Full scale:** 5 A and 110 V: 550 W on the meter = 1100 kW in the line; so 73% of full load.

**In three phases, two-wattmeter method:** W₁ + W₂, then × 2000.

**Energy meter behind the same transformers:** units × 2000 = "multiplying factor MF": on each HT consumer's bill.

**What errors add?** The CT's phase angle θ and the PT's δ turn the current and voltage: the wattmeter sees φ − θ − δ (lagging load): at pf 0.5 a turn of 0.5° makes 1.5% too much; at pf 1 nothing. Low pf, large error: same story as the pressure coil.

**GATE form:** true power = reading × K_CT × K_PT × cos φ/cos(φ − total error angle): the correction factor.
:::remember **Multiply by both ratios.**
```

## How the exam asks it

- PT: primary across the line; secondary 110 V; never short it.
- Match (GATE 2024): CT has an open secondary "not desirable" and primary current = line current. PT is in parallel, and its burden affects the primary current.
- Wattmeter with both: multiply by both ratios.

**Typical GATE-style question:** A wattmeter is fed through a 100/5 A CT and a 11000/110 V PT and reads 400 W. The actual power is (A) 8 kW (B) 80 kW (C) 800 kW (D) 40 kW. Answer: (C), because 400 × 20 × 100 = 800 kW.
