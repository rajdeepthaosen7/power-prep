## Start here: what the exams ask in Power Electronics

Before you study this subject, look at what the papers really ask. We counted **every** Power Electronics question in the portal's past papers:

- **GATE EE 1992 to 2026:** 233 questions (all years, both sets where there were two).
- **APSC Assistant Manager (Electrical) 2023:** APGCL, APDCL and AEGCL Paper I, 28 questions.
- **Seven other APSC electrical papers** (Junior Manager APGCL and AEGCL 2023, AE PHE 2024, Electrical Inspector 2024, JE PHE, UTO and Forest Ranger 2025): about 35 questions.
- **ESE (IES) EE prelims:** 13 questions that are already in the portal.

The tables below are the result. Use them to decide where your time goes.

## How big is Power Electronics in each paper

| Paper | PE questions | Out of | What kind |
|---|---|---|---|
| **APGCL AM 2023** | **11** | 100 | 9 of the 11 are GATE EE questions, word for word (GATE 2002, 2005, 2007, 2010, 2011, 2016, 2022) |
| **APDCL AM 2023** | **10** | 100 | APDCL asks 10 questions from each of 10 subjects. Mostly one-line facts and easy numericals from question banks |
| **AEGCL AM 2023** | **7** | 100 | One-line facts and short numericals from other state exams (JE/AE/PSU) |
| GATE EE (2017 to 2026) | about 6 | 65 | About 9 to 10 marks out of 100 in every paper |
| Other APSC papers | 1 to 13 each | 100 | Almost all one-line facts |

```remember
**Power Electronics is about one tenth of the APSC AM paper (7 to 11 marks out of 100).** The questions are short, the formulas are few, and the same facts come again and again. That is why it is a **scoring subject**: a small, closed set of ideas gives you 7 to 11 sure marks.
```

## Which topics are asked, chapter by chapter

The numbers are questions. "APSC AM" means the three 2023 Assistant Manager papers.

| Chapter | GATE 1992-2026 | APSC AM 2023 | Other APSC | Verdict |
|---|---|---|---|---|
| 1. Power devices (switches, SCR, commutation) | 46 | **9** | **10** | **Most asked in APSC.** One-line facts. Study first |
| 2. Diode rectifiers | 21 | 1 | 4 | Base for Chapter 3; easy numericals |
| 3. Controlled rectifiers | **57** | **6** | 6 | **Most asked in GATE.** Formulas for $V_{dc}$, inverter mode, ripple frequency |
| 4. Choppers (DC-DC) | 46 | 4 | 6 | Buck and boost formulas, chopper classes |
| 5. Inverters | 40 | 4 | 0 | Square wave, harmonics, 3-phase 180° mode |
| 6. AC controllers, cycloconverter, SVC | 7 | 1 | 1 | Small: a few facts |
| 7. Drives | 16 | 3 | 3 | Stability of operating point, four-quadrant, braking |
| UPS and SMPS (not a GATE topic) | 2 | 0 | 5 | A handful of facts (SMPS uses MOSFET, UPS has rectifier + inverter) |

## The topics inside each chapter

### Chapter 1: Power devices (GATE 46, APSC AM 9)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Switch quadrants: which switch blocks or carries both ways | 7 | AEGCL Q69 | |
| Choosing a device: fastest, voltage vs current controlled, majority carrier | 7 | AEGCL Q72, APGCL Q76 | MOSFET is voltage controlled; MOSFET switch regions; SMPS switch = MOSFET |
| Conduction and switching losses, thermal resistance | 8 | | |
| BJT and MOSFET as switches, body diode | 2 | | |
| Power diode: reverse recovery | 2 | | p-n junction is a one-way switch |
| SCR: latching and holding current, turn-on with RL load | 3 | APDCL Q22 | **asked 3 times** (holding current; latching/holding ratio about 2) |
| SCR: gate triggering, pulse transformer, dv/dt turn-on | 5 | AEGCL Q77 | forward-voltage triggering |
| SCR: why semi-controlled, what damages it, latching present only in SCR | 2 | APDCL Q17, AEGCL Q74 | semi-controlled (also asked in APDCL and GATE 2009) |
| SCRs in series and parallel | 1 | | |
| TRIAC, GTO, DIAC (thyristor family) | 1 | | TRIAC "behaves like two SCRs"; GTO turned off by negative gate current |
| Commutation: circuit turn-off time, LC turn-off, natural commutation | 8 | APGCL Q87, APDCL Q18 | thyristor is a "controlled switch" |

### Chapter 2: Diode rectifiers (GATE 21, APSC AM 1)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Diode with L or RL load: conduction angle, peak current | 7 | APGCL Q85 | |
| Single-phase R load: average, rms, ripple frequency | 4 | | bridge average voltage; half-wave ripple = supply frequency |
| Constant (ripple-free) load current: input current, harmonics, power factor | 4 | | input current is a square wave |
| Battery charging through a diode | 2 | | |
| Three-phase diode bridge | 2 | | |
| Source inductance (overlap) and circuit states | 2 | | input power factor of a diode + R circuit |

### Chapter 3: Controlled rectifiers (GATE 57, APSC AM 6)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Single-phase full and semi converters: $V_{dc}$, rms, motor or battery load | 21 | AEGCL Q76, APGCL Q88 | |
| Three-phase converters: $V_{dc}$, inverter mode, ripple 300 Hz, 3-pulse / 6-pulse | 15 | | **300 Hz ripple asked 2 times**; semi-converter works as 3-pulse and 6-pulse (2 times) |
| Input current harmonics, displacement and distortion factor, input power factor | 10 | APGCL Q89 | |
| Half-wave converter and free-wheeling diode | 6 | AEGCL Q73 | free-wheeling diode purpose; half-wave rms numerical |
| Inverter mode, overlap, dual converter | 5 | APGCL Q86, APDCL Q19 | |

### Chapter 4: Choppers (GATE 46, APSC AM 4)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Buck (step-down): $V_o = DV_s$, ripple, harmonics, battery charging, CCM boundary | 15 | APGCL Q90, APDCL Q24, APDCL Q20 | buck numerical with device drop |
| Boost (step-up): $V_o = V_s/(1-D)$, switching frequency, currents | 8 | AEGCL Q71 | **asked 2 times** (formula; on-time from off-time) |
| Buck-boost: $V_o = DV_s/(1-D)$, switch voltage | 4 | | |
| Reading a converter from its inductor or diode waveform | 10 | | |
| Thyristor chopper commutation (voltage and current commutated) | 9 | | |
| Chopper classes A to E, four-quadrant chopper | 0 | | **asked 3 times** (Type E; four-quadrant chopper cannot be a cycloconverter) |

### Chapter 5: Inverters (GATE 40, APSC AM 4)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Single-phase square and quasi-square wave: rms, fundamental, harmonics, pulse width to remove a harmonic | 20 | APDCL Q23, APGCL Q91 | |
| Three-phase 180° and 120° mode: phase and line voltages, power, missing triplen harmonics | 11 | APGCL Q92 | |
| Sine PWM: modulation index, fundamental | 5 | | |
| Current source inverter, resonant converter, line-commutated inverter | 4 | APDCL Q25 | |

### Chapter 6: AC voltage controllers, cycloconverter, SVC (GATE 7, APSC AM 1)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| AC voltage controller with R and RL load: firing range, $\alpha > \phi$ | 5 | | |
| TRIAC use, cycloconverter | 2 | | cycloconverter changes frequency directly (it is asked 2 more times as a drive, see Chapter 7) |
| Static VAR compensator (TCR, TSC) | 0 | APDCL Q26 | |

### Chapter 7: Drives (GATE 16, APSC AM 3)

| Topic | GATE | APSC AM 2023 | Other APSC |
|---|---|---|---|
| Motor and load torque-speed curves: stable point, acceleration time | 8 | APGCL Q94 | |
| Converter and chopper fed dc motor: speed, braking, firing angle | 8 | APGCL Q99, APDCL Q21 | plugging; cycloconverter drive for low speed, high power (asked 2 times) |

## What this means for your study

```remember
1. **Chapter 1 first and best.** It gives the most APSC marks (9 of 28 in 2023) and every other chapter uses it. Study it for understanding: once you can picture what happens inside each device (its layers, how it turns on and off), every one-line fact follows from that picture and you will not need to learn the list by heart.
2. **Then the converter formulas**, which give the numericals: $V_{dc}$ of 1-phase and 3-phase converters (Chapter 3), buck and boost (Chapter 4), square-wave inverter fundamental and harmonics (Chapter 5).
3. **APGCL copies GATE.** 9 of its 11 PE questions in 2023 were GATE EE questions, old and new. So every GATE 1-mark question, and every 2-mark question that can be done by hand, is worth practising.
4. **APDCL and AEGCL ask one-line facts** in question-bank wording: semi-controlled SCR, holding and latching current, natural commutation, free-wheeling diode, 300 Hz ripple, chopper classes, TRIAC, cycloconverter, SVC.
5. **Small chapters still pay.** Chapter 6 and UPS/SMPS together need one evening and gave 7 questions across the ten APSC papers.
```

```watchout
The same facts come back in different words. The AE PHE 2024 and Electrical Inspector 2024 papers asked the same three questions (3-pulse/6-pulse semi-converter, four-quadrant chopper, cycloconverter drive) word for word. Learn the idea behind each fact, not the wording, and you will recognise it in any form.
```
