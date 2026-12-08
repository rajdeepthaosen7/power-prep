from r1_lib import Q
W = ("electrical-machines", "02-dc-machines")
T = {"ar": "dc-machines-armature-reaction-61", "wind": "dc-machines-armature-winding-96", "brk": "dc-machines-braking-66",
     "emf": "dc-machines-emf-equation-99", "gen": "dc-machines-generator-basics-62", "app": "dc-machines-motor-applications-63",
     "bemf": "dc-machines-motor-back-emf-current-139", "start": "dc-machines-motor-starting-97",
     "ts": "dc-machines-motor-torque-speed-98", "spd": "dc-machines-speed-direction-control-102"}

Q(W, "gate-2007-16", T["ts"], [("GATE-2007", 16, 1)],
  "The dc motor which can provide zero speed regulation at full load without any controller is",
  ["series", "shunt", "cumulative compound", "differential compound"], "D",
  """**Idea:** Speed $N \\propto (V - I_aR_a)/\\phi$. Load raises $I_aR_a$ (speed falls) but in a differential compound motor the series field **weakens** the flux (speed rises).

**Steps:** The two effects can cancel, so speed at full load equals no-load speed: **differential compound**.

**Trap:** A shunt motor still droops a little; cumulative compound droops more.

**Also remember:** differential compound motors are rarely used: at heavy load the flux can collapse and the motor runs away.""")

Q(W, "gate-2011-5", T["start"], [("GATE-2011", 5, 1), ("AEPHE-2024", 75, 1), ("JEPHE-2025", 72, 1)],
  "A 4-point starter is used to start and control the speed of a",
  ["dc shunt motor with armature resistance control", "dc shunt motor with field weakening control",
   "dc series motor", "dc compound motor"], "B",
  """**Idea:** In a 3-point starter the hold-on coil is in series with the field, so a weak field current lets the arm fall back.

**Steps:** The 4-point starter connects the hold-on coil directly across the supply, so field control (field weakening) does not release it: **shunt motor with field weakening**.

**Trap:** Series motors use a 2-point starter.

**Also remember:** starters limit the starting current ($E_b = 0$ at start).""",
  asked=["APSC Assistant Engineer (PHE) 2024 Q75 and APSC JE (PHE) 2025 Q72, word for word."])

Q(W, "gate-2014-s3-13", T["ts"], [("GATE-2014", "S3-Q13", 1)],
  "The no-load speed of a 230 V separately excited dc motor is 1400 rpm. The armature resistance drop and the brush drop are neglected. The field current is kept constant at rated value. The torque of the motor in N·m for an armature current of 8 A is",
  ["10.0", "12.55", "15.7", "25.1"], "B",
  """**Idea:** $E = K\\omega$ and $T = KI_a$ with the same $K$ (SI units).

**Steps:** $\\omega = 1400\\times2\\pi/60 = 146.6$ rad/s, $K = 230/146.6 = 1.569$ V·s/rad. $T = 1.569\\times8 = $ **12.55 N·m**.

**Trap:** Using rpm instead of rad/s.

**Also remember:** shortcut $T = P/\\omega = (230\\times8)/146.6$.""",
  nature="NUMERICAL", diff=2, nat=(12.4, 12.7), typ="NAT")

Q(W, "gate-2016-s1-24", T["wind"], [("GATE-2016", "S1-Q24", 1)],
  "A 4-pole, lap-connected, separately excited dc motor is drawing a steady current of 40 A while running at 600 rpm. A good approximation for the waveshape of the current in an armature conductor of the motor is given by\n\n![Options (A) to (D)](fig:q-gate2016s1-24)",
  ["(A): constant 10 A", "(B): constant 40 A", "(C): trapezoidal ±10 A, half period 25 ms", "(D): sinusoid ±10 A, half period 25 ms"], "C",
  """**Idea:** Lap winding: parallel paths $A = P = 4$. Each conductor carries $I_a/A$, and its direction flips every time it passes under the next pole (commutation).

**Steps:** $40/4 = 10$ A. 600 rpm = 10 rps; 4 poles = 2 pole pairs, so $f = 20$ Hz, period 50 ms, half period **25 ms**. Commutation is quick, so the wave is nearly **trapezoidal ±10 A**.

**Trap:** The current in the external circuit is dc, but inside a conductor it is ac.

**Also remember:** wave winding has $A = 2$ for any number of poles.""",
  nature="NUMERICAL", diff=2)

Q(W, "gate-2018-24", T["ts"], [("GATE-2018", 24, 1)],
  "A separately excited dc motor has an armature resistance $R_a = 0.05\\ \\Omega$. The field excitation is kept constant. At an armature voltage of 100 V, the motor produces a torque of 500 N·m at zero speed. Neglecting all mechanical losses, the no-load speed of the motor (in rad/s) for an armature voltage of 150 V is",
  ["400", "600", "750", "3000"], "B",
  """**Idea:** At zero speed $E = 0$, so $I_a = V/R_a$; then $K = T/I_a$.

**Steps:** $I_a = 100/0.05 = 2000$ A, $K = 500/2000 = 0.25$. No load: $E = V$, so $\\omega = 150/0.25 = $ **600 rad/s**.

**Trap:** 400 rad/s uses 100 V.

**Also remember:** no-load speed of a separately excited motor $\\approx V/K$.""",
  nature="NUMERICAL", diff=2, nat=(599, 601), typ="NAT")

Q(W, "gate-2023-30", T["ts"], [("GATE-2023", 30, 1)],
  "A separately excited DC motor rated 400 V, 15 A, 1500 RPM drives a constant torque load at rated speed operating from 400 V DC supply drawing rated current. The armature resistance is 1.2 Ω. If the supply voltage drops by 10 % with field current unaltered, then the resultant speed of the motor in RPM is (round off to the nearest integer)",
  ["1200", "1343", "1350", "1413"], "B",
  """**Idea:** Constant torque and constant field means the same armature current; speed $\\propto E$.

**Steps:** $E_1 = 400 - 15\\times1.2 = 382$ V. $E_2 = 360 - 18 = 342$ V. $N_2 = 1500\\times342/382 = $ **1343 rpm**.

**Trap:** 1350 rpm just scales speed with supply voltage (ignores $I_aR_a$).

**Also remember:** $N \\propto E/\\phi$.""",
  nature="NUMERICAL", diff=2, nat=(1342, 1344), typ="NAT")

Q(W, "gate-1995-1-11", T["gen"], [("GATE-1995", "1.11", 1)],
  "A differentially compounded d.c. motor with interpoles and with brushes on the neutral axis is to be driven as a generator in the same direction with the same polarity of the terminal voltage. It will then",
  ["be a cumulatively compounded generator, but the interpole coil connections are to be reversed",
   "be a cumulatively compounded generator without reversing the interpole coil connections",
   "be a differentially compounded generator without reversing the interpole coil connections",
   "be a differentially compounded generator, but the interpole coil connections are to be reversed"], "B",
  """**Idea:** Same terminal polarity means the shunt field current is unchanged, but the **armature current reverses** (generator gives current out).

**Steps:** The series field carries armature current, so its mmf reverses: differential becomes **cumulative**. The interpoles also carry armature current, so their polarity reverses by itself, which is exactly what generator action needs. No reconnection.

**Trap:** Thinking interpoles must be rewired.

**Also remember:** generator interpole polarity = next main pole ahead; motor = main pole behind.""", diff=2)

Q(W, "gate-2000-1-8", T["ar"], [("GATE-2000", "1.8", 1)],
  "The compensating winding in a dc machine",
  ["is located in armature slots for compensation of the armature reaction",
   "is located on commutating poles for improving the commutation",
   "is located on pole shoes for avoiding the flashover at the commutator surface",
   "is located on pole shoes to avoid the sparking at the brushes"], "C",
  """**Idea:** Compensating winding sits in slots in the **main pole faces** and carries armature current to cancel armature reaction under the poles.

**Steps:** Uncancelled armature reaction distorts the flux, raising the voltage between some commutator segments and causing **flashover**. Answer: pole shoes, to avoid flashover.

**Trap:** Sparking at brushes is cured by **interpoles**.

**Also remember:** used in large machines with heavy or fast-changing load.""")

Q(W, "gate-2003-29", T["spd"], [("GATE-2003", 29, 1)],
  "Match the control methods of a dc motor (Group I) with their speed/torque regimes (Group II).\n\nGroup I: P. Field control; Q. Armature control\n\nGroup II: 1. Below base speed; 2. Above base speed; 3. Above base torque; 4. Below base torque",
  ["P-1, Q-3", "P-2, Q-1", "P-2, Q-3", "P-1, Q-4"], "B",
  """**Idea:** $N \\propto V/\\phi$.

**Steps:** Armature voltage control (rated flux) gives speeds **below** base speed at constant torque. Field weakening gives speeds **above** base speed at constant power. So **P-2, Q-1**.

**Trap:** Weakening the field cannot reduce speed below base.

**Also remember:** below base: constant torque region; above base: constant power region.""")

# ---- APSC one-liners ----
Q(W, "apgcl-2023-25", T["emf"], [("APGCL-2023", 25, 1.5)],
  "A 4-pole dynamo with wave-wound armature has 51 slots containing 20 conductors in each slot. The induced e.m.f. is 357 volts and the speed is 8500 r.p.m. The flux per pole will be",
  ["3.5 mWb", "1.2 mWb", "14 mWb", "21 mWb"], "B",
  """**Idea:** $E = \\dfrac{P\\phi Z N}{60A}$; wave winding $A = 2$.

**Steps:** $Z = 51\\times20 = 1020$. $\\phi = \\dfrac{357\\times60\\times2}{4\\times1020\\times8500} = 1.23\\times10^{-3}$ Wb $\\approx$ **1.2 mWb**.

**Trap:** Taking $A = P = 4$ (lap) doubles the answer.

**Also remember:** lap: $A = P$; wave: $A = 2$.

**Asked before:** GATE EE 1996 (1 mark), same question.""",
  nature="NUMERICAL", diff=2)

Q(W, "apdcl-2023-69", T["ar"], [("APDCL-2023", 69, 1.5)],
  "A 4-pole, wave-wound d.c. machine armature has 880 conductors and delivers 120 A. The brushes have been displaced through 3 angular degrees from the geometrical axes. The demagnetizing amp-turns per pole is",
  ["440", "880", "1460", "6160"], "A",
  """**Idea:** Demagnetising AT per pole $= Z I_c \\dfrac{\\theta_m}{360}$, with $\\theta_m$ in mechanical degrees and $I_c$ the conductor current.

**Steps:** Wave: $I_c = 120/2 = 60$ A. $880\\times60\\times3/360 = $ **440 AT**.

**Trap:** Using $I_a$ instead of $I_c$ doubles it.

**Also remember:** cross-magnetising AT/pole $= Z I_c (1/2P - \\theta_m/360)$.""",
  nature="NUMERICAL", diff=2)

Q(W, "aegcl-2023-9", T["bemf"], [("AEGCL-2023", 9, 1.5)],
  "The current drawn by a 220 V d.c. motor of armature resistance 0.5 Ω and back e.m.f. 200 V is",
  ["40 A", "44 A", "400 A", "440 A"], "A",
  """**Idea:** $I_a = (V - E_b)/R_a$.

**Steps:** $(220 - 200)/0.5 = $ **40 A**.

**Trap:** 440 A is $V/R_a$, the current at standstill.

**Also remember:** for a generator, $E = V + I_aR_a$.""",
  nature="NUMERICAL", asked=["APSC JM (AEGCL) 2023 Q34: 250 V, 2 Ω, back emf 225 V gives 12.5 A, same method."])

Q(W, "aegcl-2023-12", T["start"], [("AEGCL-2023", 12, 1.5), ("JMAEGCL-2023", 31, 1), ("FOREST-2025", 41, 1)],
  "The purpose of inserting external resistance in series with the armature winding at the time of starting a d.c. motor is to",
  ["increase the starting torque", "increase the armature flux", "reduce the armature flux", "reduce the starting current"], "D",
  """**Idea:** At start the back emf is zero, so $I_a = V/R_a$ is huge.

**Steps:** Extra resistance limits this: **reduce the starting current**.

**Trap:** It does not raise torque; it actually lowers the starting current and so the torque.

**Also remember:** the resistance is cut out step by step as the back emf builds up.""",
  asked=["APSC JM (AEGCL) 2023 Q31 and APSC Forest Ranger 2025 Q41 ask the same idea (why a starter is needed)."])

Q(W, "aegcl-2023-10", T["spd"], [("AEGCL-2023", 10, 1.5), ("JMAEGCL-2023", 32, 1), ("JEPHE-2025", 60, 1)],
  "If the field winding of a d.c. motor is opened while running, then",
  ["the armature current will reduce", "the speed of the motor will reduce",
   "the motor will attain dangerously high speed", "the motor will continue to run at constant speed"], "C",
  """**Idea:** $N \\propto 1/\\phi$.

**Steps:** With the field open only residual flux is left, so the speed rises very high: **dangerous overspeed**.

**Trap:** The armature current actually rises sharply too.

**Also remember:** a shunt motor needs a field failure (no-volt) trip; a series motor must never run without load.""",
  asked=["APSC JM (AEGCL) 2023 Q32 and APSC JE (PHE) 2025 Q60, same question."])

Q(W, "aegcl-2023-11", T["brk"], [("AEGCL-2023", 11, 1.5)],
  "If a d.c. motor is disconnected from the source and its armature circuit is short-circuited through a suitable resistance, the process is called",
  ["regenerative braking", "plugging", "dynamic (rheostatic) braking", "no braking is possible"], "C",
  """**Idea:** The running motor becomes a generator and its energy is burnt in the resistor.

**Steps:** That is **dynamic (rheostatic) braking**.

**Trap:** Regenerative braking returns energy to the supply; plugging reverses the supply.

**Also remember:** dynamic braking weakens as speed falls.

*Note:* in the AEGCL paper, (B) read "rheostatic braking" and (C) "dynamic braking". Both names mean the same method; the options here are made unambiguous.""")

Q(W, "apdcl-2023-75", T["brk"], [("APDCL-2023", 75, 1.5), ("UTO-2025", 61, 1)],
  "Reversing the supply connections of a running motor as a method of electric braking is called",
  ["regenerative braking", "dynamic or rheostatic braking", "plugging or counter-current braking", "inductive braking"], "C",
  """**Idea:** Reversed supply makes the motor develop torque against the rotation.

**Steps:** That is **plugging** (counter-current braking). It stops fastest.

**Trap:** The motor must be switched off at zero speed, or it starts running backwards.

**Also remember:** plugging draws a very high current; extra resistance is added.""",
  asked=["APSC UTO (Electrical) 2025 Q61: interchanging the terminals of a DC machine gives plugging."])

Q(W, "apgcl-2023-23", T["brk"], [("APGCL-2023", 23, 1.5)],
  "Plugging of DC motors is normally achieved by",
  ["reversing the field polarity", "reversing the armature polarity", "reversing both the field and armature polarities",
   "connecting a resistance across the armature"], "B",
  """**Idea:** Torque direction depends on field × armature current; reverse only one of them.

**Steps:** In practice the **armature** supply is reversed (the field has high inductance and reverses slowly).

**Trap:** Reversing both keeps the torque direction the same.

**Also remember:** connecting a resistor across the armature is dynamic braking.""")

Q(W, "apdcl-2023-70", T["gen"], [("APDCL-2023", 70, 1.5)],
  "The polarity of a d.c. generator can be reversed by",
  ["reversing the field current", "increasing the field current",
   "reversing field current as well as direction of rotation", "any of the above"], "A",
  """**Idea:** Generated emf direction depends on flux direction and rotation direction.

**Steps:** Reverse **one** of them: reversing the **field current** reverses the polarity.

**Trap:** Reversing both brings the polarity back.

**Also remember:** a self-excited generator run backwards fails to build up (residual flux gets cancelled).""")

Q(W, "apgcl-2023-31", T["gen"], [("APGCL-2023", 31, 1.5)],
  "A DC shunt generator driven at normal speed in the normal direction fails to build up armature voltage because",
  ["the field current is not sufficiently high", "the armature resistance is very high",
   "DC supply has odd harmonics", "there is no residual magnetism"], "D",
  """**Idea:** Self-excitation starts from the small emf made by residual flux.

**Steps:** No residual magnetism, no starting emf, so **no build-up**. Cure: flash the field from a battery.

**Trap:** Other causes (field resistance above critical, reversed field) also exist, but here the only valid option is residual magnetism.

**Also remember:** field resistance must be below the critical resistance.""")

Q(W, "apgcl-2023-21", T["wind"], [("APGCL-2023", 21, 1.5)],
  "The parts of the armature electric circuit which take active part in electromotive force generation are",
  ["the coil sides inside the slots", "the overhangs", "both the coil sides inside the slots and the overhangs", "the commutator segments"], "A",
  """**Idea:** Emf is induced where conductors cut the flux.

**Steps:** Only the **coil sides in the slots** lie under the poles. The overhangs only join them.

**Trap:** Overhangs add resistance and leakage, not emf.

**Also remember:** $e = Blv$ per conductor.""")

Q(W, "apdcl-2023-71", T["app"], [("APDCL-2023", 71, 1.5)],
  "For which of the following applications is a d.c. motor preferred over an a.c. motor?",
  ["Low-speed operation", "High-speed operation", "Variable-speed operation", "Constant-speed operation"], "C",
  """**Idea:** A DC motor's speed is easy to vary over a wide range (armature voltage and field).

**Steps:** Answer: **variable-speed** drives.

**Trap:** For constant speed an induction or synchronous motor is cheaper.

**Also remember:** today VFD-fed induction motors have replaced many DC drives.""")

Q(W, "apdcl-2023-74", T["app"], [("APDCL-2023", 74, 1.5), ("JEPHE-2025", 59, 1), ("FOREST-2025", 29, 1), ("JMAEGCL-2023", 33, 1)],
  "DC series motors are used in those applications where it is desired to have",
  ["low starting torque", "practically constant speed", "high no-load speed", "high starting torque"], "D",
  """**Idea:** Series motor: $T \\propto I_a^2$ (before saturation).

**Steps:** Very **high starting torque**, so used for traction, cranes, hoists, car starters.

**Trap:** Its speed is far from constant and it must never run at no load.

**Also remember:** shunt motor = nearly constant speed (lathes, fans).""",
  asked=["APSC JE (PHE) 2025 Q59, Forest Ranger 2025 Q29 (cranes and hoists) and JM (AEGCL) 2023 Q33 (car starter) ask the same."])

Q(W, "apgcl-2023-29", T["spd"], [("APGCL-2023", 29, 1.5), ("JEPHE-2025", 61, 1)],
  "The direction of rotation of a DC series motor can be reversed",
  ["by interchanging the supply terminals", "by interchanging the field terminals", "either (A) or (B)", "none of the above"], "B",
  """**Idea:** Reverse the current in field **or** armature, not both.

**Steps:** Interchanging the supply terminals reverses both, so rotation stays the same. **Interchanging the field terminals** works.

**Trap:** Option A looks natural but does nothing.

**Also remember:** a series motor even runs on AC for the same reason (universal motor).""",
  asked=["APSC JE (PHE) 2025 Q61 asks the same for a shunt motor (reverse the armature connection)."])

Q(W, "forest-2025-36", T["app"], [("FOREST-2025", 36, 1)],
  "A DC series motor is accidentally connected to a single-phase AC supply. The torque produced will be",
  ["of zero average", "oscillating", "steady and unidirectional", "pulsating and unidirectional"], "D",
  """**Idea:** Field and armature currents reverse together every half cycle.

**Steps:** $T \\propto \\phi I_a$ keeps the same sign but varies at twice supply frequency: **pulsating and unidirectional**.

**Trap:** It does not average to zero.

**Also remember:** this is the universal motor (mixers, drills).""")

Q(W, "eiped-2024-86", T["wind"], [("EIPED-2024", 86, 1)],
  "Wave winding is employed in a DC machine of",
  ["high current and low voltage rating", "low current and high voltage rating", "high current and high voltage rating", "low current and low voltage rating"], "B",
  """**Idea:** Wave winding has only 2 parallel paths, so more conductors are in series per path.

**Steps:** More voltage, less current per path: **low current, high voltage**.

**Trap:** Lap winding ($A = P$) suits high current, low voltage.

**Also remember:** lap windings need equaliser rings.""")

Q(W, "aephe-2024-63", T["gen"], [("AEPHE-2024", 63, 1)],
  "A DC machine is connected to 220 V supply mains. Its armature resistance is 0.2 Ω. The magnitude of e.m.f. generated so that it may feed 100 A to the supply is",
  ["200 V", "220 V", "240 V", "260 V"], "C",
  """**Idea:** As a generator feeding the mains, $E = V + I_aR_a$.

**Steps:** $220 + 100\\times0.2 = $ **240 V**.

**Trap:** 200 V would be the motor case.

**Also remember:** a machine on fixed mains becomes a generator when $E > V$.""",
  nature="NUMERICAL")

Q(W, "jephe-2025-53", T["ts"], [("JEPHE-2025", 53, 1)],
  "The torque-speed characteristic of a DC shunt motor is",
  ["a rectangular hyperbola", "a drooping straight line", "a parabola", "none of the above"], "B",
  """**Idea:** Constant flux: $\\omega = V/K - (R_a/K^2) T$.

**Steps:** A straight line falling slightly with torque: **drooping straight line**.

**Trap:** Rectangular hyperbola is the series motor (roughly $N \\propto 1/\\sqrt{T}$).

**Also remember:** shunt motor speed regulation is about 5 to 10 %.""")

Q(W, "uto-2025-65", T["ar"], [("UTO-2025", 65, 1)],
  "Interpoles are used in DC machines to",
  ["neutralize the effect of armature reaction in the interpolar region", "generate more induced e.m.f. in the armature",
   "avoid interference of armature flux with main flux", "increase the speed of the machine"], "A",
  """**Idea:** Interpoles sit between main poles and carry armature current.

**Steps:** They cancel armature reaction **in the commutating zone** and supply a small reversing emf, giving sparkless commutation.

**Trap:** Armature reaction under the main poles is handled by the compensating winding.

**Also remember:** interpole winding is in series with the armature.""")

Q(W, "jmaegcl-2023-30", T["spd"], [("JMAEGCL-2023", 30, 1)],
  "The speed of a DC shunt motor can be increased by",
  ["increasing the resistance in armature circuit", "increasing the resistance in field circuit",
   "reducing the resistance in field circuit", "reducing the supply voltage"], "B",
  """**Idea:** More field resistance gives less field current and less flux; $N \\propto 1/\\phi$.

**Steps:** **Increase the field resistance**.

**Trap:** Adding armature resistance lowers speed.

**Also remember:** field control works only above base speed.""")
