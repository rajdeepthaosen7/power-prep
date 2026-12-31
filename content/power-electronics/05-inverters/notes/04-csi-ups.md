The inverters so far were fed from a stiff **voltage**. This note looks at the other kind, fed from a stiff **current**, and at why its switches and its commutation are different. It then covers two more ideas the exams ask about: **resonant** converters that switch at zero voltage or current, and the **UPS**, the inverter most people meet at home and in offices.

## Voltage source and current source inverters

**What makes the source "stiff".**
- A **VSI** has a large **capacitor** (or a battery) across its dc input. A capacitor's voltage cannot change suddenly, so the inverter sees a constant **voltage**. The switches chop that voltage into a square wave or PWM wave; the **current** is whatever the load makes of it.
- A **CSI** has a large **inductor** $L_d$ in series with its dc input. An inductor's current cannot change suddenly, so the inverter sees a constant **current** $I_d$. The switches steer that current through the load, first one way, then the other: the load **current** is a square wave (blocks of $\pm I_d$), and the **voltage** is whatever the load makes of it.

**What each needs from its switches.** Think about what each switch must withstand.
- In a VSI, the current must be able to flow **backwards** through a switch position (the feedback current of an inductive load), but the voltage across an off switch is always in one direction (the dc supply is never reversed). So each position needs a switch that blocks **forward** voltage only, plus an **anti-parallel diode**.
- In a CSI, the current through a position always flows **one way** (the link current never reverses), but the voltage across an off switch can be **either** polarity, because the load voltage (for example a motor's back emf) appears across it. So each position needs a switch that blocks **reverse** voltage too: a thyristor, or a transistor with a **series** diode. An anti-parallel diode is forbidden: it would short the reverse voltage.

| | Voltage source inverter | Current source inverter | Why |
|---|---|---|---|
| dc-side element | large capacitor (or battery) | large series inductor | each holds its quantity constant |
| Output fixed by the switches | voltage (square or PWM) | current (blocks of $\pm I_d$) | that is the stiff quantity |
| Set by the load | current | voltage | the other quantity |
| Switch must block | forward voltage only | forward **and reverse** voltage | in a CSI the load voltage can reverse across an off switch |
| Diode with each switch | anti-parallel (feedback) | in series (or a reverse-blocking switch) | VSI current reverses; CSI voltage reverses |
| A short circuit at the output | dangerous (the capacitor dumps its charge) | harmless (the inductor limits the current) | a CSI is naturally short-circuit proof |
| An open circuit at the output | harmless | dangerous (the inductor's current has nowhere to go: a huge voltage) | |
| Switches of one leg on together | shoot-through: forbidden | allowed (needs an overlap) | in a CSI the link current must always have a path |

```example Worked example 1: a bridge of six MOSFETs
:::given
The statement: "Six MOSFETs connected in a bridge configuration (having no other power device) MUST be operated as a Voltage Source Inverter (VSI)".
:::find
Whether it is true, and why.
:::idea A current source inverter must block backward voltage. The MOSFET's hidden diode would let it through.
:::step Inside a power MOSFET
there is a body diode from source to drain: an anti-parallel diode comes with every MOSFET
:::step What a CSI needs
switches that block reverse voltage; the body diode would conduct and short it
:::step So
a bridge of bare MOSFETs can only work where anti-parallel diodes are wanted: a VSI
:::answer
**True, because MOSFETs have inherently anti-parallel diodes**, option (B). (Being voltage driven at the gate has nothing to do with it.)
:::more **A door that can only be locked from one side** is no use where both sides must be locked.

**Wrong turns**
- "False, a CSI is possible too": without extra diodes the body diode shorts.
- Mixed up with gate control.

**CSI switches:** block both directions of voltage, carry current in one ✓; VSI switches: carry both directions, block one ✓: mirror image: learn this pair.

**How to build a CSI with MOSFETs:** a diode in series with each: more loss ✓: "having no other power device" excludes just that.

**Which devices fit a CSI by nature?** Thyristor, symmetrical GTO, reverse-blocking IGBT.

**Dead time ↔ overlap:** VSI: never both on (short of a capacitor); CSI: never both off (open of a coil) ✓ second mirror pair.

**dc side:** VSI capacitor, CSI inductor. Short-circuit safety: the CSI wins: the coil holds the current.
:::remember **MOSFET bridge → VSI.**
```

## The capacitor-commutated current source inverter

Older CSIs, still used for large motors, are built from **thyristors**, which cannot be turned off from the gate. They need a reverse voltage to turn off. In a CSI that reverse voltage comes from **capacitors**. The commonest circuit is the **auto-sequential commutated inverter (ASCI)**.

**How it is connected.** The current $I_d$ from the inductor goes to the top rail. Left side: thyristor T1, then a diode D1, to load terminal X; below X a diode D4, then thyristor T4 to the bottom rail. Right side the same: T3, D3 to terminal Y, D2, T2. A capacitor C1 joins the cathodes of T1 and T3; another, C2, joins the anodes of T4 and T2. The diodes D1 to D4 **isolate** the capacitors from the load, so the capacitors keep their charge.

![The capacitor-commutated current source inverter: the inductor current Id, thyristors T1 to T4, isolating diodes D1 to D4, commutating capacitors C1 and C2, and the load between X and Y](fig:pe5-csi-ckt)

**How it works.**
- **T1 and T2 conducting:** $I_d$ flows T1, D1, through the load from X to Y, D2, T2. The capacitors charge, through the load, to a voltage that will later reverse-bias the incoming thyristors' partners.
- **Fire T3 and T4.** The charged C1 now sits across T1 in the reverse direction: T1 is reverse biased and turns off at once (and C2 turns T2 off the same way). The capacitor is commutating the thyristor, the same idea as in a thyristor chopper.
- **The current changes over.** $I_d$ now flows through T3, C1, D1, the load, D2, C2, T4: the capacitors charge linearly at constant current until the diodes D3 and D4 can conduct. Then the load current moves from D1, D2 to D3, D4, and the load current reverses. The capacitors are left charged the other way, ready to commutate T3 and T4 next time. "Auto-sequential": each firing prepares the next commutation by itself.

So the capacitors are the commutating elements; the big inductor is the current source, not part of the commutation. And because every commutation needs time for the capacitor to charge and discharge through the load, a CSI has an **upper limit on its output frequency**.

```example Worked example 2: what a force-commutated CSI needs
:::given
A force-commutated current source inverter.
:::find
The elements needed for its commutation: capacitors, inductors, diodes or resistors.
:::idea Something must push the current out of the old thyristor. A charged capacitor does that.
:::step To turn a thyristor off
a reverse voltage must be put across it for at least its turn-off time
:::step In a CSI
a capacitor charged by the link current provides that reverse voltage
:::answer
**Capacitors** (A). The diodes only isolate the capacitors from the load; the inductor is the current source.
:::more **A spring that pushes the bolt back.** It was wound up in the last stroke.

**Wrong turns**
- Diodes: they only keep the charge from running off through the load ✓.
- Inductor.
- Resistor.

**Auto-sequential (ASCSI):** six thyristors, six diodes, six capacitors ✓ number question.

**Turn-off time given to the thyristor:** C V/I: with small load current long, with large current short: at overload the commutation fails.

**Voltage spikes** at each commutation: L_leak · di/dt with motors: so C must be large enough.

**Load commutation:** with a leading load (over-excited synchronous motor) no capacitors are needed ✓: big drives of pumps and fans (LCI), HVDC cousins.

**Modern:** GTO or IGCT with PWM: capacitors only as filters.

**One-mark memory:** VSI: capacitor on the dc side; CSI: capacitor on the ac side.
:::remember **CSI: capacitors.**
```

```example Worked example 3: the highest output frequency of a CSI
:::given
A current source inverter with thyristor pairs (T1, T2) and (T3, T4) turned on alternately, commutating capacitors of 0.1 µF, a purely resistive load of 10 Ω, and a link current of 10 A.
:::find
The theoretical maximum output frequency.
:::idea The capacitor needs time to turn round, and this sets the limit.
:::step What limits the frequency
each commutation is the capacitor charging and discharging through the load resistor, a process with time constant $RC$
:::step Time constant
$RC = 10 \times 0.1\times10^{-6} = 1$ µs
:::step Textbook limit
each half cycle must last at least one time constant: $\dfrac T2 \ge RC$, so $f_{max} = \dfrac{1}{2RC}$
:::answer
$\dfrac{1}{2 \times 1\ \mu\text{s}} = $ **500 kHz**, option (C). (This is the idealised textbook estimate the question expects; with real thyristor turn-off times and the full capacitor charging, practical CSIs run far below it.)
:::more **A glass must be emptied and filled** before the next guest.

**Wrong turns**
- 1/(RC) = 1 MHz: only half a period per τ.
- 1/(2πRC) = 159 kHz: corner frequency.
- 1/(4RC) = 250 kHz: if two time constants per half cycle are asked.
- The current 10 A used.

**What would be honest?** A full swing needs 3 to 5 time constants: 100 to 170 kHz; and a real thyristor needs 10 to 50 µs to recover: below 20 kHz ✓.

**So take it as a formula question:** "theoretical maximum": f = 1/(2RC).

**With 1 µF:** 50 kHz.

**Voltage of the capacitor:** 10 A · 10 Ω = 100 V.

**In an exam:** if your careful value is not among the options, look for the book formula that gives one: 500 kHz ✓.
:::remember **Here f = 1/(2RC).**
```

## Resonant converters and soft switching
<!-- exam: gate -->

Every time a hard-switched device turns on or off, its voltage and current overlap for a short time, and $v \times i$ during that overlap is lost as heat (the switching loss of the first chapter). The loss per second grows with the switching frequency. That is what stops us switching at hundreds of kilohertz, where inductors and transformers become tiny.

A **resonant converter** adds a small L-C circuit that makes the switch's voltage or current swing through **zero** at the moment of switching:
- **Zero voltage switching (ZVS):** the switch turns on (or off) when the voltage across it is zero.
- **Zero current switching (ZCS):** the switch turns off (or on) when the current through it is zero.

Either way, there is almost no $v \times i$ overlap, so the **switching loss falls**, and the converter can run at a much higher frequency. We met a small example already: a square-wave VSI with a lagging load turns its switches on at zero voltage, because the diode is conducting at that moment.

```example Worked example 4: what resonant converters are for
:::given
The statement "Resonant converters are basically used to ...", with options: generate large peaky voltage; reduce the switching losses; eliminate harmonics; convert a square wave into a sine wave.
:::find
The right option.
:::idea If one switches just when voltage or current is zero, nothing is lost.
:::step What the resonance does
it brings the switch voltage or current to zero at the switching instants (ZVS or ZCS)
:::step The result
almost no overlap of $v$ and $i$, so little switching loss
:::answer
**To reduce the switching losses** (B).
:::more **Changing trains at the moment both stand still.**

**Wrong turns**
- "Convert square into sine": this happens too, but as a means, not the purpose ✓ the tempting option.
- "Large peaky voltage": a side effect to be avoided.

**Numbers:** 400 V, 10 A, 100 ns overlap, 100 kHz: ½ · 400 · 10 · 10⁻⁷ · 2 · 10⁵ = 40 W hard; soft a few watts ✓.

**What one wins:** higher frequency → small transformer: phone charger, LLC converter in TVs, induction cooker (20 to 80 kHz) ✓.

**ZVS or ZCS?** Above resonance the tank looks inductive: ZVS: good for MOSFETs; below: capacitive: ZCS: good for thyristors and IGBTs ✓.

**Price:** higher peak currents; control by frequency.

**Less noise (EMI)** as well: soft edges.
:::remember **Resonance → ZVS/ZCS → higher frequency.**
```

## Uninterruptible power supply (UPS)
<!-- exam: apsc -->

A computer, a hospital monitor or a control room must not lose power even for a few milliseconds. A **UPS** keeps the load supplied from a **battery** when the mains fails.

**How an on-line (double-conversion) UPS is built.**
- A **rectifier** (which also works as the battery **charger**) turns the mains ac into dc.
- The dc link holds the **battery**.
- An **inverter** turns the dc back into clean ac for the load, all the time.
- A **static bypass switch** (back-to-back thyristors) can join the mains straight to the load if the inverter fails or is overloaded.

![An on-line UPS: mains, rectifier and charger, dc link with the battery, inverter, load, and a static bypass switch from the mains to the load](fig:pe5-ups)

**What happens when the mains fails.** The rectifier stops, and the battery, already connected to the dc link, simply carries on feeding the inverter. The inverter never stopped, so the load sees **no break at all**. (An **off-line** UPS instead feeds the load straight from the mains and starts its inverter only when the mains fails; there is a short switching gap of a few milliseconds.)

**The battery.** Most UPS units use **lead-acid** batteries (sealed, valve-regulated): cheap, able to give large currents for short times, and well understood. Lithium-ion is growing in large units, and nickel-cadmium is used in a few industrial ones.

**Backup time.** A battery's charge is given in **ampere-hours (Ah)**. The energy stored is roughly voltage × ampere-hours (watt-hours). Divided by the load power, it gives the hours of backup:
$$t_{backup} = \frac{V_{battery} \times \text{Ah}}{P_{load}} \quad (\times \text{ inverter efficiency, if given})$$

```example Worked example 5: the converters in a static UPS
:::given
"The converter(s) used in a static UPS work as": rectifier; inverter; both inverter and rectifier; none of these.
:::find
The right option.
:::idea The mains fill the battery through one, the battery feeds the load through the other.
:::step From the block diagram
the mains side converter is a rectifier (and charger); the load side converter is an inverter
:::answer
**Both inverter and rectifier** (C).
:::more **A water tower:** a pump fills, a pipe delivers.

**Wrong turns**
- Only inverter: the output side alone.

**Three kinds**

| | normal way | on failure |
|---|---|---|
| offline | mains directly | switches in 4 to 10 ms |
| line-interactive | mains with voltage steps | 2 to 4 ms |
| online | rectifier + inverter always | 0 ms |

✓ "static" = no rotating parts (compare motor-generator with flywheel).

**Static bypass switch:** thyristors that connect mains directly if the inverter fails.

**Efficiency:** offline 98%, online 90 to 95%.

**At home** the "inverter" does both with one bridge: rectifier when mains is there, inverter when not ✓: bidirectional.

**Rectifier's rating:** load plus charging: 1.2 to 1.3 times.
:::remember **UPS: rectifier + battery + inverter.**
```

```example Worked example 6: the usual UPS battery
:::given
"The suitable battery for UPS is": NC; Li-ion; lead-acid; all of the above.
:::find
The option of the official key.
:::idea Cheap, strong, easy to keep.
:::step Why lead-acid
cheap per watt-hour, supplies large currents for minutes, works on float charge for years
:::answer
**Lead-acid** (C), as the official UTO 2025 key gives. (Li-ion and Ni-Cd are also used today, so "all of the above" is a tempting trap; the key treats lead-acid as the standard UPS battery.)
:::more **The old lorry:** heavy, cheap, reliable.

**Wrong turns**
- "All of the above": true today, but the key says lead-acid ✓.

**Numbers per cell:** lead-acid 2 V, Ni-Cd 1.2 V, Li-ion 3.7 V ✓ asked separately.

**Compare**

| | lead-acid | Li-ion |
|---|---|---|
| Wh per kg | 35 | 150 |
| cycles | 300 to 500 | 2000 and more |
| price per kWh | low | falling |
| needs a protection circuit | no | yes |

**Float charge:** 2.25 V per cell: 13.5 V for a 12 V battery ✓ stands so for years: just the UPS duty: rarely emptied.

**Sealed type (VRLA):** no water, may stand in an office.

**Life rule:** every 10 °C more halves it: keep it cool.

**In substations:** 110 V or 220 V lead-acid for relays and breakers ✓.
:::remember **By the key: lead-acid.**
```

```example Worked example 7: backup time of a 150 Ah battery
:::given
A UPS backed by a 150 Ah, 12 V battery drives a 150 W load.
:::find
The backup time.
:::idea Volts times ampere-hours are the watt-hours in the tank.
:::step Energy stored
$12 \times 150 = 1800$ Wh
:::step Time
$1800/150$
:::answer
**12 h** (C), taking the battery and inverter as ideal.
:::more **A tank and a tap:** litres by litres per hour.

**Wrong turns**
- 150/150 = 1 h: voltage forgotten.
- 1800/12.

**Quick:** current 150/12 = 12.5 A; 150/12.5 = 12 h ✓.

**Honest value:** inverter 85%, only 80% of the charge may be used: 12 · 0.68 = 8.2 h ✓; and Ah are given for a 10 h or 20 h discharge: here fine; at 1500 W (125 A) not 1.2 h but about 40 minutes: Peukert effect.

**Backward question:** 300 W for 4 h: 1200 Wh: ideal 100 Ah; real 150 Ah ✓: so sizes in shops.

**Charging:** 15 A (a tenth of the Ah): about 12 h with losses.

**Two batteries:** series: 24 V, 150 Ah; parallel: 12 V, 300 Ah: the same energy ✓.
:::remember **t = V·Ah/P.**
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- A force-commutated CSI needs **capacitors** for commutation (APDCL 2023).
- A static UPS uses both a rectifier and an inverter; its battery is usually lead-acid (UTO 2025).
- Backup time = V × Ah ÷ load watts (Junior Manager AEGCL 2023).

```remember
- VSI: capacitor on the dc side, anti-parallel diodes. CSI: series inductor on the dc side, reverse-blocking switches, short-circuit proof.
- CSI thyristors are turned off by capacitors charged by the link current.
- UPS: rectifier + battery + inverter; on-line has no break when the mains fails.
```

### What GATE asks
<!-- exam: gate -->

- A bridge of bare MOSFETs must be a VSI, because of the body diodes.
- The frequency limit of a capacitor-commutated CSI from $R$ and $C$.
- Resonant converters exist to cut switching loss (ZVS / ZCS).

```watchout
- In a CSI the big inductor is the current source; the commutating elements are the capacitors.
- A CSI cannot use anti-parallel diodes; a VSI cannot do without them.
```
