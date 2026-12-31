## Slip: how far the rotor falls behind

In lesson 1 we saw that the rotor chases the rotating field but can never catch it. The gap between them is the single most useful number in induction-motor theory. Almost every formula in this chapter has it in it. This lesson starts from that one number and builds, step by step, the rotor's frequency, emf, reactance and current, the three modes of the machine (motor, generator, brake), and the way power flows from the supply to the shaft.

Two speeds are involved:
- $N_s$ = **synchronous speed**, the speed of the rotating field, $120f/P$ rpm ($f$ = supply frequency in Hz, $P$ = number of poles).
- $N$ = **rotor speed**, the actual speed of the shaft, in rpm.

The rotor falls behind by $N_s - N$. This is the speed at which the field **slips past** the rotor bars. On its own that number is not very handy (60 rpm behind is a lot for a 750 rpm motor but little for a 3000 rpm one), so we express it as a fraction of $N_s$.

```definition
**Slip** is the speed of the field relative to the rotor, as a fraction of the synchronous speed:
$$\fx{s = \frac{N_s - N}{N_s}}, \qquad N = N_s(1 - s)$$
- At standstill: $N = 0$, so $s = 1$.
- At synchronous speed: $s = 0$ (never reached as a motor).
- Full-load slip of a normal motor: **2 to 5 %**. Large motors have smaller slip.
```

The second form comes from the first: multiply both sides by $N_s$ to get $sN_s = N_s - N$, then move terms: $N = N_s - sN_s = N_s(1 - s)$.

A small table for a 4-pole, 50 Hz motor ($N_s = 1500$ rpm) makes the idea concrete:

| Rotor speed $N$ (rpm) | Field slips past the rotor at (rpm) | Slip $s$ |
|---|---|---|
| 0 (just switched on) | 1500 | 1 |
| 750 | 750 | 0.5 |
| 1440 (full load) | 60 | 0.04 |
| 1485 (no load) | 15 | 0.01 |

Only those few rpm of relative motion induce anything in the rotor. Everything about the rotor follows from that small relative speed.

## Rotor frequency, emf and reactance

### Rotor frequency: $f_r = sf$

Stand on the rotor and watch the field go past. It passes you at $N_s - N$ rpm. Each time one **pair** of poles (one N and one S) goes past, the emf in a rotor bar goes through one full cycle. The field has $P/2$ pole pairs, so:

$$f_r = \frac{N_s - N}{60}\times\frac{P}{2} = \frac{P(N_s - N)}{120}$$

Now write $N_s - N = sN_s$ (from the definition of slip):

$$f_r = s\times\frac{PN_s}{120}$$

and $PN_s/120$ is just the supply frequency $f$ (turn $N_s = 120f/P$ round). So $f_r = sf$.

At standstill the field cuts the rotor at the full $N_s$, so the rotor sees the full supply frequency, exactly like the secondary of a transformer. As the rotor speeds up, the field cuts it more and more slowly, and the rotor frequency falls.

### Rotor emf: $sE_2$

The emf of any AC winding is given by the familiar emf equation, $E = 4.44\,f\,N\,\phi_m$ (times a winding factor), where $N$ is the number of turns and $\phi_m$ the peak flux per pole. For the rotor, the turns and the flux stay the same while the motor runs (the flux is fixed by the supply voltage, as in a transformer). Only the frequency changes, from $f$ to $sf$. So the emf changes in the same proportion:

$$E_{2r} = 4.44\,(sf)\,N_2\,\phi_m = s\times(4.44\,f\,N_2\,\phi_m) = sE_2$$

$E_2$ = rotor emf per phase **at standstill** (V). A second way to see it: the emf depends on how fast the flux cuts the bars, and the cutting speed is $sN_s$, a fraction $s$ of the standstill cutting speed.

### Rotor reactance: $sX_2$

The rotor winding has a leakage inductance $L_2$ (henry). Its reactance is $2\pi\times(\text{frequency})\times L_2$. At standstill that is $X_2 = 2\pi fL_2$. Running, the frequency is $sf$:

$$X_{2r} = 2\pi(sf)L_2 = s\times2\pi fL_2 = sX_2$$

The rotor **resistance** $R_2$ (ohm per phase) does not depend on frequency, so it stays the same. (At very high rotor frequency the skin effect changes it a little; that is the trick behind the deep-bar rotor in lesson 3.)

![The rotor emf shrinks in both size and frequency as the slip falls](fig:em6-rotor-emf-waves)

```formula
$$\fx{f_r = sf}$$
- At standstill ($s = 1$): $f_r = f$ (50 Hz).
- At normal running: only **1 to 3 Hz**.

Everything in the rotor that depends on frequency scales with $s$:
$$E_{2r} = sE_2, \qquad X_{2r} = sX_2$$
$E_2$, $X_2$ = standstill values. The rotor **resistance** $R_2$ does **not** change.
```

```example Worked example 1: rotor frequency
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at $\given{1470\ \text{rpm}}$. Find the slip and the frequency of the rotor emf.
:::given $P = 4$, $f = 50$ Hz, $N = 1470$ rpm
:::find $\find{s}$ and $\find{f_r}$
:::idea The rotor is a little slower than the field. Only this small difference cuts lines, so the rotor frequency is small.
:::step $\fx{N_s = 120f/P}$
$120\times50\div4 = 1500$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$(1500 - 1470) \div 1500 = 30 \div 1500 = 0.02$
:::step $\fx{f_r = sf}$
$0.02 \times 50 = 1$ Hz
:::answer $\ans{s = 0.02,\ f_r = 1\ \text{Hz}}$. Sense check: a full-load rotor frequency of 1 to 3 Hz is normal.
:::more **A runner a little behind the pacemaker:** what you feel is only the gap.

**Wrong turns**
- s = 30/1470 = 0.0204: divided by rotor speed.
- f_r = 49 Hz.
- s = 2 rpm: no unit.

**Second way:** 30 rpm behind with 2 pole pairs: 30/60 · 2 = 1 cycle per second ✓.

**Range**

| state | s | f_r |
|---|---|---|
| standstill | 1 | 50 |
| full load | 0.02 to 0.05 | 1 to 2.5 |
| no load | 0.001 | 0.05 |
| synchronous | 0 | 0: no torque |

**Can one see it?** Yes: a needle ammeter in a slip-ring rotor swings slowly: count the swings: 60 per minute here: old way to measure slip.

**Iron loss in the rotor** at 1 Hz: nothing: therefore only the stator core counts at running.

**Doubling the load:** slip about double: 0.04, 1440 rpm.
:::remember **s = (N_s − N)/N_s, f_r = sf.**
```

```example Worked example 2: speed from stator and rotor frequencies
A $\given{6\text{-pole}}$ motor is fed from a variable-frequency drive at $\given{30\ \text{Hz}}$. The rotor current frequency is $\given{1.2\ \text{Hz}}$. Find the speed.
:::given $P = 6$, $f = 30$ Hz, $f_r = 1.2$ Hz
:::find $\find{N}$
:::idea Same story with a drive: the stator frequency sets the field, the rotor frequency the slip.
:::step $\fx{N_s = 120f/P}$, using the drive frequency, not 50 Hz.
$120 \times 30 = 3600$
:::step Divide by the poles
$3600 \div 6 = 600$ rpm
:::step $\fx{s = f_r/f}$
$1.2 \div 30 = 0.04$
:::step $\fx{N = N_s(1 - s)}$
$600 \times 0.96 = 576$ rpm
:::answer $\ans{576\ \text{rpm}}$. Sense check: a little below 600 rpm, as it must be.
:::more **A new clock in the factory:** the old times no longer hold.

**Wrong turns**
- s = 1.2/50 = 0.024: 586 rpm.
- N = 1000 · 0.96.
- 1.2 Hz subtracted from the speed directly: 598.8.

**Second way:** rotor turns with (30 − 1.2) = 28.8 Hz electrical: 120 · 28.8/6 = 576 ✓: the neatest path: f_mech = f − f_r.

**With constant V/f** the slip **speed** (24 rpm) for a given torque stays the same at every frequency: at 50 Hz: 976 rpm, at 30: 576, at 10: 176. So speed curves are parallel: basis of drives.

**Efficiency limit:** 1 − 0.04 = 96%; with 10 Hz: 1.2/10 = 12% slip: 88%: slow running is less efficient.

**Voltage at 30 Hz:** 415 · 0.6 = 249 V.

**Regenerative:** the drive lowers f to 27 Hz: the rotor (576) is suddenly faster than the field (540): s = −0.067: brakes and gives power back.
:::remember **s = f_r/f with the actual f.**
```

## Rotor current and rotor power factor

Now put the rotor emf, resistance and reactance together. Per phase, the running rotor is a simple series circuit: emf $sE_2$ driving current through $R_2$ and $sX_2$. Its impedance is $\sqrt{R_2^2 + (sX_2)^2}$, so

$$I_2 = \frac{sE_2}{\sqrt{R_2^2 + (sX_2)^2}}, \qquad \cos\phi_2 = \frac{R_2}{\sqrt{R_2^2 + (sX_2)^2}}$$

$I_2$ = rotor current per phase (A); $\phi_2$ = angle by which the rotor current lags the rotor emf. The power factor is resistance divided by impedance, read straight off the impedance triangle.

![Rotor impedance triangle: at standstill the reactance is large, when running it is tiny](fig:em6-rotor-triangles)

```example Worked example 3: rotor current at start and when running
A rotor has, per phase, standstill emf $\given{E_2 = 100\ \text{V}}$, $\given{R_2 = 0.2\ \Omega}$ and standstill reactance $\given{X_2 = 1.0\ \Omega}$. Find the rotor current and power factor (a) at standstill and (b) at slip $\given{0.04}$.
:::given $E_2 = 100$ V, $R_2 = 0.2\ \Omega$, $X_2 = 1.0\ \Omega$
:::find $\find{I_2}$ and $\find{\cos\phi_2}$ at $\find{s = 1}$ and at $\find{s = 0.04}$
:::idea At start the rotor sees 50 Hz, so its reactance is large: much current, but lagging badly. Running, almost only resistance is left.
:::step (a) $s = 1$: impedance squared $= 0.2^2 + 1.0^2$
$0.04 + 1 = 1.04$
:::step Impedance $= \sqrt{1.04}$
$1.020\ \Omega$
:::step $I_2 = 100 \div 1.020$
$98.0$ A
:::step $\cos\phi_2 = 0.2 \div 1.020$
$0.196$
:::step (b) $s = 0.04$: emf $sE_2 = 0.04\times100$
$4$ V
:::step Reactance $sX_2 = 0.04\times1.0$
$0.04\ \Omega$
:::step Impedance squared $= 0.2^2 + 0.04^2$
$0.04 + 0.0016 = 0.0416$
:::step Impedance $= \sqrt{0.0416}$
$0.204\ \Omega$
:::step $I_2 = 4 \div 0.204$
$19.6$ A
:::step $\cos\phi_2 = 0.2 \div 0.204$
$0.98$
:::answer $\ans{(a)\ 98\ \text{A at pf } 0.20;\ (b)\ 19.6\ \text{A at pf } 0.98}$. At start: five times the current, almost all of it lagging. Running: a modest current, nearly in phase with its emf.
:::more **Cycling up from standstill in top gear:** much effort, little drive.

**Wrong turns**
- X₂ = 1 Ω also at s = 0.04.
- E₂ not multiplied by s: 490 A.
- pf at start "good, since the current is large".

**(b) finished:** Z = 0.204 Ω, I = 19.6 A, pf 0.98.

**Second way:** divide all by s: I = E₂/√((R₂/s)² + X₂²) = 100/√(25 + 1) = 19.6 ✓: this trick makes the equivalent circuit.

**Torque compare:** I² R₂/s: start 98² · 0.2 = 1921; running 19.6² · 5 = 1923: equal! Five times the current for the same torque: this is the whole weakness of the cage motor's start.

**With 0.8 Ω added:** start: I = 100/√(1 + 1) = 70.7 A, 70.7² · 1 = 5000: more torque with less current ✓ slip rings.

**Best torque** at R₂ = X₂: exactly this point.
:::remember **I₂ = sE₂/√(R₂² + (sX₂)²).**
```

```remember
A neat fact behind the rotor reactance: at standstill $X_2$ is large compared with $R_2$, so the rotor current **lags badly** and gives little torque per ampere. When running, $sX_2$ is tiny, so the rotor current is almost **in phase** with its emf. That is why an induction motor draws a huge, poor-power-factor current at start but works well once running.
```

## Motor, generator and brake: what slip tells you

Slip can be any number. Put different speeds into $s = (N_s - N)/N_s$ and see what comes out:

- **Rotor slower than the field, same direction** ($0 < N < N_s$): the top, $N_s - N$, is positive and smaller than $N_s$. So $0 < s < 1$. The field drags the rotor along: **motor**.
- **Rotor driven faster than the field** ($N > N_s$): the top is negative, so $s < 0$. Now the rotor bars overtake the field. The relative motion is reversed, so the induced currents and the torque reverse too. The torque now **opposes** the drive: the machine takes mechanical power in and sends electrical power out. **Generator.**
- **Rotor turning against the field** ($N < 0$): the top is $N_s + |N|$, bigger than $N_s$, so $s > 1$ (up to 2 when $|N| = N_s$). The field still pulls forward, but the rotor moves backward, so the torque **opposes** the motion. **Braking.**

![Torque over the full speed range: braking, motoring, generating](fig:em6-modes)

```remember
| Slip | Speed | Mode |
|---|---|---|
| $0 < s < 1$ | $0 < N < N_s$ | **Motor** |
| $s < 0$ | $N > N_s$ | **Generator** (driven above $N_s$) |
| $1 < s < 2$ | $N < 0$ (turning against the field) | **Braking / plugging** |
| $s = 1$ | standstill | starting instant |
```

**Plugging** is the usual way to brake hard: while the motor runs, swap two supply lines. The field reverses at once, but the rotor is still spinning the old way, so it is "turning against the field".

```example Worked example 4: slip just after plugging
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at $\given{1440\ \text{rpm}}$. Two supply lines are swapped. Find the slip and the rotor frequency at that instant.
:::given $N_s = 1500$ rpm, rotor at 1440 rpm, field now turning the other way
:::find $\find{s}$ and $\find{f_r}$ just after plugging
:::idea After the swap the field runs one way and the rotor still the other. The slip is nearly 2.
:::step Measure speeds in the new field direction: the rotor speed is now negative
$N = -1440$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$(1500 - (-1440)) \div 1500 = 2940 \div 1500$
:::step Divide
$s = 1.96$
:::step $\fx{f_r = sf}$
$1.96\times50 = 98$ Hz
:::answer $\ans{s = 1.96,\ f_r = 98\ \text{Hz}}$. Between 1 and 2, so braking. The rotor currents are huge, so plugging is used only for short, sharp stops.
:::more **Jumping on a belt that suddenly runs backward.**

**Wrong turns**
- s = 0.96 or 0.04.
- s = −1.96.
- 48 Hz.

**Quick:** 2 − 0.04 = 1.96 ✓.

**Rotor voltage:** 1.96 · E₂: twice the standstill value: insulation of slip-ring rotors is stressed.

**Where does the energy go?** Air-gap power comes in from the grid **and** the kinetic energy of the shaft: both end in the rotor copper: P_cu2 = sP_g. Stopping by plugging heats the rotor with **three times** the stored energy; dc braking only once. Three starts or stops by plugging in a row can burn a cage.

**Do not forget to switch off** at zero speed, or it runs up backward: a zero-speed relay.

**In crane practice:** lowering a heavy load with s > 1 and large rotor resistance: also "plugging", but steady.

**Compare names:** s < 0 generator, 0 to 1 motor, > 1 brake.
:::remember **Plugging: s = 2 − s_old.**
```

**Induction generator.** Drive the rotor faster than $N_s$ and the slip becomes negative. The rotor currents reverse, the torque opposes the drive, and power flows **back to the supply**. Small hydro and wind turbines use this, because the machine is cheap, rugged and needs no synchronising: just connect it to the grid and drive it a little above $N_s$.

```example Worked example 5: speed of an induction generator
A $\given{6\text{-pole}}$ machine works as a generator on a $\given{50\ \text{Hz}}$ grid. The rotor current frequency is $\given{2\ \text{Hz}}$. Find the rotor speed.
:::given $P = 6$, $f = 50$ Hz, $f_r = 2$ Hz, generator
:::find $\find{N}$
:::idea A generator runs **faster** than the field, so the slip is negative.
:::step $\fx{N_s = 120f/P}$
$6000 \div 6 = 1000$ rpm
:::step Size of the slip: $f_r/f$
$2 \div 50 = 0.04$
:::step Generator, so the slip is negative
$s = -0.04$
:::step $\fx{N = N_s(1 - s)}$, and $1 - (-0.04) = 1.04$
$1000 \times 1.04 = 1040$ rpm
:::answer $\ans{1040\ \text{rpm}}$ (above synchronous speed, as a generator must be). The rotor frequency alone only gives the **size** of the slip; the word "generator" gives its sign.
:::more **A child running down a hill faster than the escort:** now it pulls the escort.

**Wrong turns**
- 960: motor.
- N_s taken as 1040.
- "Frequency 52 Hz": the grid keeps 50.

**Power directions:** shaft gives P_m; P_g = P_m/(1 − s) = P_m/1.04 goes to the stator; the difference (0.04 P_g) heats the rotor.

**Example with 100 kW at the shaft:** P_g = 96.2 kW, rotor loss 3.85 kW.

**What does it need?** Magnetising VARs from the grid or capacitors: it cannot make its own. Alone on an island it needs a capacitor bank ("self-excited").

**Wind turbines:** first types were just this: cage machine at 1010 to 1020 rpm. Later the DFIG: rotor fed with slip frequency: speed free by ±30%.

**The word decides:** "generator", "driven by a turbine", "above synchronous": all mean minus.

**If the text said only "f_r = 2 Hz"**: two answers: 960 and 1040.
:::remember **N = N_s(1 + |s|).**
```

### The self-excited generator and its frequency

An induction machine has no field winding. Its flux must be built by **magnetising current**, which is reactive (lagging) current. On the grid, the grid supplies it. On its own (say a small hydro set feeding a village), a bank of **capacitors** across the terminals supplies it instead. This is a **self-excited induction generator**.

Who sets its frequency? Nobody fixes it from outside. The capacitors and the load settle the voltage and frequency together. But the slip rule still holds. With rotor speed $N$ and slip $s$ (negative), $N = N_s(1 - s)$ gives

$$N_s = \frac{N}{1 - s}$$

and $1 - s$ is bigger than 1 when $s$ is negative. So $N_s$ is a little **below** $N$, and the output frequency $f = PN_s/120$ is a little **below** the frequency that would match the shaft speed ($PN/120$). More load needs more (negative) slip; less load needs less. So if load is removed, $|s|$ shrinks, $N_s$ moves up towards $N$, and the frequency **rises** towards $PN/120$.

```watchout
An induction generator **cannot make its own magnetising current**. It always takes **reactive power** from the grid, or from **capacitors** in a stand-alone (self-excited) set. It gives real power, but consumes reactive power. A self-excited generator's frequency is set by the capacitors and the load. It is always a little **below** the frequency that matches its speed, and moves closer as the load falls.
```

## Power flow: where the input power goes

Follow the power from the supply to the shaft.

![Power flow in an induction motor](fig:em6-power-flow)

1. **Stator.** The supply gives the input $P_{in}$ (W). Some is lost as heat in the stator copper ($I_1^2R_1$ per phase) and in the stator iron (hysteresis and eddy currents). What is left crosses the air gap, carried by the rotating field. This is the **air-gap power** $P_g$.
2. **Rotor.** Some of $P_g$ heats the rotor copper: the **rotor copper loss** $P_{cu2} = 3I_2^2R_2$. The rest becomes **gross mechanical power** $P_m$ (also called the developed or internal mechanical power). The rotor iron loss is tiny, because the rotor frequency is only 1 to 3 Hz, and is ignored.
3. **Shaft.** Friction in the bearings and windage (air drag on the spinning rotor and fan) take a little more. What is left is the **shaft output** $P_{out}$.

### The key result: $P_g : P_{cu2} : P_m = 1 : s : (1 - s)$

Here is the lovely part. Think of the air gap as a **clutch** between two discs. One disc is the rotating field, turning at the synchronous angular speed $\omega_s$ (rad/s). The other disc is the rotor, turning at the slower $\omega$ (rad/s). The field pulls the rotor with a torque $T$ (N·m). By Newton's third law (action and reaction), the rotor pulls back on the field with the **same** torque $T$. So the same torque acts on both discs, but they turn at different speeds.

![The air gap works like a slipping clutch: the same torque on both sides, the speed difference turns into heat](fig:em6-clutch)

Power is torque times angular speed:
- Power handed over by the field (the air-gap power): $P_g = T\omega_s$.
- Power received by the rotor as mechanical power: $P_m = T\omega$.

The difference is power lost in the "slipping": $P_g - P_m = T(\omega_s - \omega)$. Every car driver knows what happens to it: a slipping clutch gets hot. In the motor, this heat appears in the rotor bars, so it **is** the rotor copper loss.

Now use the slip. Since $\omega = \omega_s(1 - s)$ (the same rule as $N = N_s(1 - s)$, in rad/s):

$$P_m = T\omega = T\omega_s(1 - s) = (1 - s)P_g$$
$$P_{cu2} = P_g - P_m = P_g - (1 - s)P_g = sP_g$$

So, as a ratio, $P_g : P_{cu2} : P_m = 1 : s : (1 - s)$. In lesson 3 we will get exactly the same result from the equivalent circuit, which is a good check.

```formula
$$T = \frac{P_g}{\omega_s} = \frac{P_m}{\omega}$$
$\omega_s = 2\pi N_s/60$ rad/s; $\omega = 2\pi N/60$ rad/s. This gives $P_m = (1 - s)P_g$, and the difference is the rotor copper loss:
$$\fx{P_g : P_{cu2} : P_m = 1 : s : (1 - s)}$$
```

```remember
- **Rotor copper loss $= s \times$ air-gap power.** A motor running at high slip wastes a lot of power as heat in its rotor.
- If every other loss is ignored, $\eta = 1 - s$ (the "rotor efficiency"). Running at 4 % slip caps efficiency at 96 %.
- Gross mechanical power ÷ air-gap power $= 1 - s$.
- Torque from air-gap power uses $\omega_s$; torque from shaft or mechanical power uses the **rotor speed** $\omega$.
```

Why is high slip so wasteful? At $s = 0.5$, half of everything that crosses the air gap is burnt in the rotor. This is why running a motor slowly by adding rotor resistance (a slip-ring speed control) is inefficient, and why a stalled motor ($s = 1$) heats up so fast: **all** of the air-gap power becomes rotor heat.

```example Worked example 6: efficiency with only rotor loss
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ motor runs at $\given{1425\ \text{rpm}}$. Stator losses, core loss and rotational losses are neglected. Find the efficiency.
:::given $P = 4$, $f = 50$ Hz, $N = 1425$ rpm
:::find $\find{\eta}$
:::idea If only the rotor loses, the share lost is the slip.
:::step $\fx{N_s = 120f/P}$
$6000 \div 4 = 1500$ rpm
:::step $\fx{s = (N_s - N)/N_s}$
$75 \div 1500 = 0.05$
:::step Input = air-gap power (no stator loss); output = $P_m$ (no rotational loss). So $\fx{\eta = P_m/P_g = 1 - s}$
$1 - 0.05 = 0.95$
:::answer $\ans{95\ \%}$
:::more **A toll at the gate:** of each 100 rupees the rotor keeps 5.

**Wrong turns**
- 1425/1500 not seen: the ratio is directly the answer ✓.
- 5%.
- 1/(1 + s) = 95.2%.

**So for every real motor:** η < N/N_s: a seller who promises 97% at 1425 rpm lies.

**What follows for design?** High efficiency = small slip = small rotor resistance; but then the starting torque is weak: deep bars and double cage give both.

**Slip control by rotor resistance** at half speed: at most 50%: half the power in the resistors: why it died out in favour of inverters.

**The same law elsewhere:** fluid coupling, eddy current clutch, car clutch while slipping: η = output speed/input speed. Torque goes through, the speed difference becomes heat.

**With other losses:** e.g. stator 5%, friction 1%: 0.95 · 0.95 · 0.99 = 89%.
:::remember **η can never be above 1 − s.**
```

```example Worked example 7: full power flow
A $\given{415\ \text{V}}$, $\given{50\ \text{Hz}}$, $\given{4\text{-pole}}$ motor runs at $\given{1440\ \text{rpm}}$. Input $\given{25\ \text{kW}}$, stator losses $\given{1\ \text{kW}}$, friction and windage $\given{0.5\ \text{kW}}$. Find the efficiency, and the torque developed.
:::given $N_s = 1500$ rpm, $N = 1440$ rpm, $P_{in} = 25$ kW
:::find $\find{\eta}$ and $\find{T}$
:::idea Walk down the stairs: input, minus stator, gives air gap power; of that the share s heats the rotor, the rest turns.
:::step $\fx{s = (N_s - N)/N_s}$
$60 \div 1500 = 0.04$
:::step $\fx{P_g = P_{in} - \text{stator losses}}$
$25 - 1 = 24$ kW
:::step $\fx{P_{cu2} = sP_g}$
$0.04 \times 24 = 0.96$ kW
:::step $\fx{P_m = P_g - P_{cu2}}$
$24 - 0.96 = 23.04$ kW
:::step $\fx{P_{out} = P_m - \text{friction and windage}}$
$23.04 - 0.5 = 22.54$ kW
:::step $\fx{\eta = P_{out}/P_{in}}$
$22.54 \div 25 = 0.9016$
:::step Synchronous speed in rad/s: $1500\times2\pi\div60$
$157.08$ rad/s
:::step $\fx{T = P_g/\omega_s}$
$24\,000 \div 157.08 = 152.8$ N·m
:::answer $\ans{\eta = 90.2\ \%,\ T = 152.8\ \text{N·m}}$. Check the torque the other way: $P_m/\omega = 23\,040 \div (1440\times2\pi\div60) = 23\,040 \div 150.80 = 152.8$ N·m. The same, as it must be.
:::more **A walk down the stairs with a basket of 25 apples:** on each step a few fall out.

**Wrong turns**
- Slip taken of the 25 kW: 1 kW.
- T with rotor speed and P_g: 159.2.
- Friction taken off before the rotor copper.

**Second way for T:** P_m/ω = 23,040/150.8 = 152.8 ✓: always equal to P_g/ω_s: a good check.

**Shaft torque:** 22,540/150.8 = 149.5 N·m: 3.3 lost by friction. Read the word: "developed" or "shaft".

**The order in one line:** P_g : P_cu2 : P_m = 1 : s : (1 − s) = 24 : 0.96 : 23.04 ✓.

**Where is the core loss?** Within the "stator losses".

**Current:** at pf 0.85: 25,000/(1.732 · 415 · 0.85) = 40.9 A.

**Temperature:** 2.46 kW of heat must go out through the frame: like two room heaters: the fan is not decoration.
:::remember **P_g : P_cu2 : P_m = 1 : s : 1 − s. T = P_g/ω_s.**
```

```example Worked example 8: shaft power from shaft torque
A $\given{6\text{-pole}}$, $\given{50\ \text{Hz}}$ cage motor gives a shaft torque of $\given{100\ \text{N·m}}$. The rotor emf makes $\given{120}$ complete cycles per minute. Find the shaft output.
:::given $P = 6$, $T_{shaft} = 100$ N·m, rotor emf 120 cycles/min
:::find $\find{P_{out}}$
:::idea Cycles per minute give the slip, the slip gives the speed. Shaft torque works at the shaft's own speed.
:::step Rotor frequency in Hz: cycles per minute ÷ 60
$120 \div 60 = 2$ Hz
:::step $\fx{s = f_r/f}$
$2 \div 50 = 0.04$
:::step $N_s = 6000 \div 6$
$1000$ rpm
:::step $\fx{N = N_s(1 - s)}$
$1000 \times 0.96 = 960$ rpm
:::step Rotor speed in rad/s: $960 \times 2\pi \div 60$
$100.53$ rad/s
:::step $\fx{P = T\omega}$
$100 \times 100.53 = 10\,053$ W
:::answer $\ans{10.05\ \text{kW}}$. With **shaft** torque, use the **rotor** speed, not $N_s$. (Using $N_s$ would give $100\times104.72 = 10.47$ kW, the trap answer.)
:::more **A shaft knows only its own speed.**

**Wrong turns**
- 10.47 kW: N_s.
- 120 cycles taken as Hz.
- Slip = 120/1000.

**When which speed?**
- Air-gap power with **developed** torque: ω_s.
- Mechanical power (developed or shaft) with torque: ω of the rotor.
Both exist because the torque is the same on both sides of the gap, but the speeds are not: difference = rotor heat.

**Continue:** with friction torque 2 N·m: developed 102 N·m: P_g = 102 · 104.72 = 10.68 kW; rotor copper 0.427 kW. With stator losses 0.8 kW: input 11.48 kW, η = 87.6%: this is the full classical question (Nagrath).

**"Cycles per minute"** is an old exam costume for slip frequency. Others: "the ammeter needle makes 40 swings in 30 s"; "a stroboscope shows the rotor going back 40 turns a minute" = slip speed 40 rpm ✓.
:::remember **P_out = T_shaft · ω, not ω_s.**
```

## Speed regulation

How much does the speed fall from no load to full load? At no load the motor needs only enough torque for friction, so the slip is tiny (about 0.5 to 1 %). At full load it is 2 to 5 %. The difference is small.

```formula
$$\text{Speed regulation} = \frac{N_{no\,load} - N_{full\,load}}{N_{full\,load}}\times100\ \%$$
```

```example Worked example 9: speed regulation
A $\given{6\text{-pole}}$, $\given{50\ \text{Hz}}$ motor has no-load slip $\given{0.5\ \%}$ and full-load slip $\given{4\ \%}$. Find its speed regulation.
:::given $N_s = 1000$ rpm, $s_{nl} = 0.005$, $s_{fl} = 0.04$
:::find speed regulation
:::idea How much does the motor slow down from empty to full, compared with full-load speed?
:::step No-load speed $= 1000\times(1 - 0.005)$
$1000\times0.995 = 995$ rpm
:::step Full-load speed $= 1000\times(1 - 0.04)$
$1000\times0.96 = 960$ rpm
:::step Speed drop
$995 - 960 = 35$ rpm
:::step $\fx{(N_{nl} - N_{fl})/N_{fl} \times 100}$
$35 \div 960 \times 100 = 3.65\ \%$
:::answer $\ans{3.65\ \%}$. Divide by the **full-load** speed, not the no-load speed (that would give 3.52 %).
:::more **How much does the horse slow down when the cart is loaded?**

**Wrong turns**
- 3.5%: difference of slips: near, but not asked.
- Divided by 1000.
- 995 forgotten: 40/960 = 4.17%.

**Second way:** (s_fl − s_nl)/(1 − s_fl) = 0.035/0.96 = 3.65% ✓.

**What is good?** Small for pumps, lathes; but a **large** one (8 to 13%) is wanted with a flywheel: presses, rolling mills: the motor yields at the blow and lets the flywheel work.

**Compare:** synchronous motor 0%; dc shunt 5 to 10%; dc series: extremely large.

**Always over full load:** also in voltage regulation of alternators and transformers: (no load − full load)/full load ✓ one definition for all.

**Rotor resistance doubled:** both slips double: 1% and 8%: regulation 7.6%.
:::remember **Below = full-load speed.**
```

The speed hardly changes from no load to full load, so an induction motor is a **nearly constant-speed** motor, much like a DC shunt motor. The reason: the motor needs only a tiny extra slip to make a lot of extra rotor current, because the rotor impedance at small slip is just the small $R_2$.

## How the exam asks it

```remember
**One-liners that keep coming:**
- $s = (N_s - N)/N_s$; full-load slip 2 to 5 %.
- $f_r = sf$; rotor emf $sE_2$; rotor reactance $sX_2$; $R_2$ unchanged.
- $I_2 = sE_2/\sqrt{R_2^2 + (sX_2)^2}$; rotor pf poor at start, near 1 when running.
- $P_g : P_{cu2} : P_m = 1 : s : (1 - s)$. Rotor copper loss $= sP_g$.
- Ignore other losses: $\eta = 1 - s$.
- $T = P_g/\omega_s$ (synchronous speed) $= P_m/\omega$ (rotor speed).
- Generator: $s < 0$, driven above $N_s$, **takes reactive power**. Braking (plugging): $1 < s < 2$.
- Nearly constant speed, like a DC shunt motor.
```

```watchout
- Rotor frequency gives only the **size** of the slip. For a generator, the slip is negative.
- Friction and windage come out of the **mechanical** power, not out of the air-gap power.
- Use $\omega_s$ with air-gap power and $\omega$ (rotor speed) with mechanical or shaft power.
```

**Typical GATE-style question:** *"A 4-pole, 50 Hz induction motor runs at 1455 rpm. If the air-gap power is 20 kW, the rotor copper loss is…"* Here $s = 45/1500 = 0.03$, so the answer is $0.03 \times 20 = 0.6$ kW.
