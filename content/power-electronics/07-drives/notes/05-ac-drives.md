Most motors in the world are induction motors: rugged, cheap, with no brushes or commutator. Their one weakness is speed control. Connected to the mains they run at almost one fixed speed, just below synchronous speed. Power electronics fixed that weakness, and today a variable frequency drive running an induction motor has replaced the dc drive in most new plants. This note looks at the induction motor from the converter's side: which converter is connected where, what it changes inside the motor, and why. The motor's own theory (slip, the torque curve, V/f, slip power) is taught in Electrical Machines → *Speed control*; here we recall what each drive needs, and work out in full the V/f drive numericals that GATE asks.

## What sets an induction motor's speed

The stator's three-phase currents make a magnetic field that rotates at the **synchronous speed**
$$N_s = \frac{120f}{P} \text{ rpm}$$
($f$ = supply frequency, $P$ = number of poles). The rotor runs a little slower; the fraction by which it lags is the **slip** $s = (N_s - N)/N_s$, so $N = N_s(1 - s)$. The rotor makes torque only because it slips: the field cuts its bars at the slip frequency $sf$ and induces the rotor currents.

So there are three handles on the speed, and each needs a different converter:

| Handle | What changes | Converter | Motor |
|---|---|---|---|
| Supply **frequency** (with voltage) | $N_s$ itself | inverter (variable frequency drive), or a cycloconverter | cage or slip-ring |
| Supply **voltage** only | the torque curve shrinks, slip rises | ac voltage controller (Chapter 6) | cage (fan and pump loads) |
| **Rotor circuit** | the slip at a given torque | chopper-controlled resistor, or slip power recovery | slip-ring (wound rotor) only |

## Stator voltage control

![Stator voltage control: a three-phase ac voltage controller (an anti-parallel thyristor pair in each line) between the mains and a cage induction motor; lowering the voltage lowers the torque curve as V squared, and a fan load settles at a lower speed](fig:pe7-stator-v)

**How it is connected.** An anti-parallel thyristor pair (or a TRIAC for a small fan) sits in each supply line (Chapter 6, *Integral cycle control and three-phase ac controllers*). Firing later lowers the rms voltage at the motor, at the same frequency.

**What it does inside the motor.** At any slip, the motor is a fixed impedance, so its current is proportional to $V$ and its torque (which goes as current squared) to $V^2$. The whole torque curve shrinks as $V^2$; the synchronous speed does not move. To make the same load torque the motor must slip more, so it slows down.

**Why it suits only fans and pumps.** The speed can only fall a little before the operating point slides over the peak of the shrunken curve, and every bit of extra slip is burnt as heat in the rotor (rotor copper loss $= s \times$ air-gap power). A fan's torque falls as speed squared, so it settles at a much lower speed with a small torque: a useful range, little heating, and a stable crossing. The same controller is used as a **soft starter**: it raises the voltage gradually so the starting current stays low.

```example Worked example 1: fan speed with a lower voltage
:::given
A fan driven by a 4-pole, 50 Hz cage motor runs at 1440 rpm on full voltage. Assume, near synchronous speed, motor torque $\propto V^2 s$ and fan torque $\propto N^2$. The ac voltage controller is set to 0.8 of rated voltage.
:::find
The approximate new speed.
:::idea Less voltage needs more slip for the same torque; the fan needs a little less at lower speed.
:::step Full-voltage slip
$s_1 = (1500 - 1440)/1500 = 0.04$
:::step The balance: motor torque $\propto V^2s$ equals fan torque $\propto N^2$; at full voltage
$1^2 \times 0.04 = k \times 1440^2$
:::step At 0.8 V the speed must satisfy
$0.64\,s = 0.04\,(N/1440)^2$
:::step Try $N = 1410$ rpm: left side, with $s = 90/1500 = 0.06$
$0.64 \times 0.06 = 0.0384$
:::step Right side
$0.04 \times (1410/1440)^2 = 0.04 \times 0.959 = 0.0384$
:::step Both sides agree
$N \approx 1410$ rpm
:::answer
**About 1410 rpm.** With a normal low-slip motor, a 20 % cut in voltage gives only about a 2 % drop in speed. Fan motors meant for voltage control are built with a high-resistance rotor (a large slip at full load) to widen the range; where a really wide range is needed, variable frequency is used.
:::more **A softer hand on the fan:** a bit more slip, a bit less wind.

**Wrong turns**
- 1440 · 0.8 = 1152.
- s ∝ 1/V only: 0.05.
- Fan law forgotten: 0.0625: 1406: close ✓.

**Finish:** V²s = k(1 − s)²: 0.64s/(1 − s)² = 0.04/0.9216 = 0.0434: s ≈ 0.060: 1410 ✓.

**A fan motor with 20% rated slip:** 1200 rpm: at 0.8 V: 0.64 s/(1 − s)² = 0.3125: s = 0.264: 1104 rpm: 8% lower ✓: high resistance rotor pays.

**Heat:** rotor loss = s/(1 − s) · P: greatest at s = ⅓ for fans ✓: MCQ: 1/3.

**Ceiling fan:** capacitor or triac regulator: just this.

**Constant torque load:** no speed range, more current: never.

**Best way:** frequency: no extra slip.
:::remember **V²s ∝ N². By trial.** Small effect.
```

## Variable frequency drives

### The circuit: rectifier, dc link, inverter

![Variable frequency drive: a diode rectifier turns the mains into dc, a large capacitor holds the dc link voltage steady, and a PWM inverter makes three-phase ac of any frequency and voltage for the induction motor; a braking chopper and resistor across the link burn the energy when the motor brakes](fig:pe7-vfd)

A modern drive has three stages:
1. A **rectifier** (usually diodes) turns the ac mains into dc.
2. A **dc link**: a large capacitor (for a voltage source inverter) holds the dc voltage steady, so the inverter is fed from a stiff voltage. In a current source drive a large inductor holds the dc current steady instead.
3. A **PWM inverter** (Chapter 5, *Three-phase inverters*) chops the dc into three-phase ac. By changing its switching pattern, the controller sets both the output **frequency** and the output **voltage**.

### Why the voltage must follow the frequency

The stator winding is like a transformer primary: its applied voltage is balanced by the emf of the air-gap flux, $V \approx 4.44\,f\,N\phi$ (Electrical Machines → *Speed control → Why the flux depends on V/f*). So
$$\phi \propto \frac{V}{f}$$
Lower the frequency but keep the voltage, and the flux rises: the iron saturates and the magnetising current shoots up. Raise the frequency at the same voltage and the flux falls: less torque per ampere. So below the rated (base) frequency, the drive keeps **$V/f$ constant**, and with it the flux.

**What happens to the torque.** With constant flux, the torque near synchronous speed is proportional to the **slip frequency** $sf$ (the rate at which the field cuts the rotor). So a given load torque needs the same slip speed $N_s - N$ in rpm at every frequency: the torque-speed curve simply **shifts sideways** with $N_s$, keeping its shape and its peak torque.

![Constant V/f: the torque-speed curve shifts left as the frequency falls, keeping the same shape and peak torque; above base frequency the voltage is held at its rated value and the peak torque falls (field weakening)](fig:pe7-vf-curves)

- **Below base frequency:** constant $V/f$, constant flux, the same peak torque: the **constant-torque region** (like armature voltage control of a dc motor).
- **Above base frequency:** the inverter cannot give more than rated voltage, so $V$ stays fixed while $f$ rises. The flux falls as $1/f$: the **field-weakening** (constant-power) region, like field weakening of a dc motor.
- **At very low frequency** the stator resistance drop is no longer small compared with $V$, so the flux falls. The drive adds a small **voltage boost** at low frequency.

```example Worked example 2: speed at 30 Hz with constant V/f
:::given
A 400 V, 50 Hz, 4-pole induction motor runs at 1460 rpm at rated torque. It is fed from a V/f drive set to 30 Hz, with the same load torque.
:::find
The drive's output voltage and the motor speed.
:::idea With the same flux the same torque means the same slip **in rpm**.
:::step Constant V/f
$V = 400 \times 30/50 = 240$ V
:::step New synchronous speed
$N_s = 120 \times 30/4 = 900$ rpm
:::step Rated slip speed (same flux, same torque: same slip speed)
$1500 - 1460 = 40$ rpm
:::step New speed
$900 - 40 = 860$ rpm
:::answer
**240 V and about 860 rpm.** The slip itself has grown ($40/900 = 4.4$ % instead of 2.7 %), but the slip **speed** in rpm is unchanged.
:::more **The rope between horse and cart keeps its length in metres,** not in percent.

**Wrong turns**
- 1460 · 0.6 = 876 ✓: next to 860 among the options.
- V = 400.
- s = 2.7% kept.

**Finish:** 1500 − 1460 = 40; 900 − 40 = 860 ✓.

**Power:** 59% of before; rotor loss the same ✓: share grows.

**Lowest frequency for turning at rated torque:** 40 rpm ↔ 1.33 Hz ✓: that is also the starting frequency for rated torque.

**Half torque:** 880.

**70 Hz, 400 V:** flux 0.714: slip speed 40/0.51 = 78: 2022 rpm (if torque allows) ✓.

**Stiffness** of the line in rpm per N m: equal for all f ✓: parallel lines: draw them.

**With voltage boost** at low f the picture holds down to some Hz.
:::remember **N = N_s,new − 40.**
```

### The motor as a circuit: reactances grow with frequency

To work out the current and the torque at a new frequency, we need the motor's per-phase circuit (the same one as in Electrical Machines → *Equivalent circuit and torque*), and one fact about it.

![Per-phase equivalent circuit of an induction motor fed at frequency f: the supply V feeds the stator resistance R1 and the stator leakage reactance jkX1 in series; then, past the air-gap point E, the rotor leakage reactance jkX2' and the resistance R2'/s; k = f / f rated, so both reactances grow with frequency while the resistances stay fixed; the magnetising branch is left out](fig:pe7-im-circuit)

**What each part is.**
- $R_1$ is the stator winding's resistance. $X_1$ is its **leakage reactance**: the part of the stator's own flux that does not cross the air gap.
- $X_2'$ and $R_2'$ are the same two things for the rotor, "referred" to the stator (scaled by the turns ratio, so the whole motor can be drawn as one circuit).
- The rotor's resistance appears as $R_2'/s$. Why divided by $s$? At slip $s$ the rotor emf and the rotor reactance are both $s$ times their standstill values, so the rotor current is $sE_2/\sqrt{R_2^2 + (sX_2)^2} = E_2/\sqrt{(R_2/s)^2 + X_2^2}$. Dividing top and bottom by $s$ moves the $s$ onto the resistance, and the whole rotor can be drawn at the stator frequency.
- The magnetising branch (which carries the small current that makes the flux) is left out here. GATE questions on drives usually say "neglect magnetising current" or "neglect the shunt branch" to allow exactly this.

**The one fact.** A reactance is $X = 2\pi fL$. The inductance $L$ is set by the winding and does not change, so **every reactance grows in step with the frequency**. If the rated-frequency values are $X_1$ and $X_2'$, then at frequency $f$ they are $kX_1$ and $kX_2'$ with
$$k = \frac{f}{f_{rated}}$$
The resistances do **not** change with frequency. This one difference, reactance scales with $f$ but resistance does not, explains everything in the next three sections.

**At standstill** the rotor is not turning, so $s = 1$ and $R_2'/s = R_2'$. The motor is then just a plain series impedance:
$$Z_{standstill} = (R_1 + R_2') + jk(X_1 + X_2')$$
This is the impedance that sets the starting (locked-rotor) current.

### Starting current at a new voltage and frequency

From the circuit at standstill, the current per phase is
$$I_{start} = \frac{V_{ph}}{\sqrt{(R_1 + R_2')^2 + k^2(X_1 + X_2')^2}}$$
Two cases come up again and again.

**Case 1: resistances neglected** (the question says "neglecting losses", which means no copper loss, so no resistance). Then $I_{start} = V_{ph}/k(X_1 + X_2')$, so
$$I_{start} \propto \frac{V}{f}$$
Everyday picture: a reactance is like a turnstile that turns faster when the frequency is higher; it resists more. Raise the voltage and frequency together and the push and the resistance grow together: the current stays the same. This is why a constant V/f drive starts a motor with a modest current at any frequency.

**Case 2: resistances counted.** Now only the reactance shrinks at low frequency; the resistance stays. At a low frequency the reactance becomes small and the **resistance takes over**: the impedance cannot fall below $R_1 + R_2'$. So at low frequency the current is smaller than pure V/f would give. The same fact makes the flux fall at low frequency, which is why drives add a **voltage boost** there (the stator drop $I_1R_1$ does not shrink with $f$).

```example Worked example 3: locked-rotor current on a different supply
:::given
A 3-phase, star connected 15 kW, 4-pole, 230 V, 50 Hz induction motor draws a locked-rotor current of 50 A at rated conditions. Losses and magnetising current are neglected. It is connected to a 236 V, 57 Hz supply.
:::find
The approximate locked-rotor line current.
:::idea At standstill only the leakage counts, and this grows with f.
:::step No losses, so no resistance: the locked-rotor impedance is only the leakage reactance, which grows with $f$
$I \propto V/f$
:::step Scale the current
$I = 50 \times \dfrac{236}{230} \times \dfrac{50}{57}$
:::step Work it out
$50 \times 1.026 \times 0.877 = 45.0$ A
:::answer
**About 45.0 A.** The voltage rose by 2.6 % but the frequency (and so the reactance) rose by 14 %, so the current fell. Trap: scaling by the voltage alone gives $50 \times 236/230 = 51.3$ A.
:::more **A travel plug:** other voltage, other frequency: which one matters more?

**Wrong turns**
- 51.3.
- 50 · 57/50.
- V/f logic turned round.

**Finish:** 50 · (236/230)/(57/50) = 50 · 1.026/1.14 = 45.0 ✓ = V/f ratio: 4.14/4.6 = 0.9.

**So locked-rotor current ~ V/f = flux** ✓: one thought.

**Starting torque:** ~ I²R/ω_s: 0.81/1.14 = 0.71 ✓ (R constant).

**Magnetising current:** also 0.9.

**Speed:** 14% up: fan load + 48% power: danger ✓.

**60 Hz motor in India at the same volts:** 1.2 times flux: hot.

**If resistance counts:** current falls less.

**15 kW, star, 4-pole:** all decoration.
:::remember **I ∝ V/f.**
```

```example Worked example 4: starting current at 10 Hz with resistance counted
:::given
A delta-connected, 400 V (line), 50 Hz, 4-pole cage motor has, per phase referred to the stator, $R_1 = 5.39\ \Omega$, $R_2 = 5.72\ \Omega$, $X_1 = X_2 = 8.22\ \Omega$ (at 50 Hz). The shunt branch is neglected. It is connected to a 100 V (line), 10 Hz supply.
:::find
The starting line current.
:::idea At 10 Hz the reactances are a fifth, but the resistances stay. So R rules now.
:::step Delta: each phase winding sits across a line voltage
$V_{ph} = 100$ V
:::step Scale the reactances: $k = 10/50 = 0.2$
$k(X_1 + X_2) = 0.2 \times 16.44 = 3.288\ \Omega$
:::step Resistances do not scale
$R_1 + R_2 = 11.11\ \Omega$
:::step Impedance per phase
$Z = \sqrt{11.11^2 + 3.288^2} = \sqrt{123.43 + 10.81} = 11.586\ \Omega$
:::step Phase current
$I_{ph} = 100/11.586 = 8.631$ A
:::step Delta: line current is $\sqrt3$ times phase current
$I_L = 1.732 \times 8.631 = 14.95$ A
:::answer
**About 14.95 A.** At 10 Hz the resistance (11.1 Ω) is much bigger than the shrunken reactance (3.3 Ω): exactly Case 2. Traps: using the 50 Hz reactance (gives 8.73 A), stopping at the phase current (8.63 A), or treating the motor as star connected (4.98 A).
:::more **At walking speed the wind (X) is gone, only the hill (R) is left.**

**Wrong turns**
- 8.73, 8.63, 4.98: each a forgotten step ✓: read them as a checklist: scale X, √3, delta.
- X · 10/50 for R too.

**Finish:** Z = √(11.11² + 3.288²) = 11.59; 100/11.59 = 8.63; · √3 = 14.95 ✓.

**At 50 Hz, 400 V:** Z = 19.85: 20.2: line 34.9 A ✓: so the soft start draws 43%.

**Torque comparison:** T = 3I²R₂/ω_s: 10 Hz: 3 · 74.5 · 5.72/31.4 = 40.7; 50 Hz: 3 · 406 · 5.72/157 = 44.4 N m ✓: nearly the same torque with less than half the current: the true advantage of a drive.

**With boost:** more still.

**Constant V/f = 8 → 10** V/Hz here: a boost already ✓.
:::remember **Only X scales with f.**
```

### Torque depends only on the slip frequency

Now the most useful result for V/f questions. Hold the **air-gap flux** constant (that is what constant $E/f$ does; with the stator impedance neglected, constant $V/f$ does the same). Follow the rotor, step by step.

1. **Rotor emf.** The flux cuts the rotor at the slip frequency $f_r = sf$ (the rate at which the field overtakes the rotor). The emf of a winding is $4.44 \times$ frequency $\times$ turns $\times$ flux, so the rotor emf is $sE_2 = c\,\phi f_r$, where $c$ is a constant of the winding. With $\phi$ fixed, the rotor emf depends **only on $f_r$**.
2. **Rotor reactance.** At slip $s$ the rotor currents alternate at $f_r$, so the rotor reactance is $2\pi f_rL_2$: again **only $f_r$**.
3. **Rotor current.** $I_2 = \dfrac{c\,\phi f_r}{\sqrt{R_2^2 + (2\pi f_rL_2)^2}}$: **only $f_r$**.
4. **Torque.** The air-gap power $P_g$ crosses into the rotor; the slip part of it, $sP_g$, is burnt in the rotor resistance, so $sP_g = 3I_2^2R_2$. Torque is $T = P_g/\omega_s = 3I_2^2R_2/(s\,\omega_s)$. And $s\,\omega_s$ is the slip speed in rad/s, which is $4\pi f_r/P$. So
$$T = \frac{3I_2^2R_2\,P}{4\pi f_r}$$
which again contains **only $f_r$** (and fixed motor constants).

So at constant flux there is one single torque against slip-frequency curve, the same at 50 Hz, 25 Hz or 5 Hz:

![Torque against slip frequency at constant air-gap flux: one curve for every supply frequency; it rises in a nearly straight line at small slip frequency (rated torque at 2 Hz, twice rated at 4 Hz), peaks where the rotor reactance at the slip frequency equals R2, then falls](fig:pe7-slip-freq)

**Small slip frequency.** When $2\pi f_rL_2$ is small compared with $R_2$ (normal running), step 3 gives $I_2 \approx c\phi f_r/R_2$, and step 4 gives $T \approx \dfrac{3c^2\phi^2P}{4\pi R_2}\,f_r$: **torque is proportional to slip frequency**, a straight line from the origin. Double the torque, double $f_r$.

```formula
At constant air-gap flux:
- Torque depends **only on the slip frequency** $f_r = sf$, at any supply frequency.
- The same load torque needs the same $f_r$, which means the same **slip speed** $N_s - N = 120f_r/P$ in rpm.
- Near normal running $T \propto f_r$ (straight line).
- At **starting** the rotor is still ($s = 1$), so $f_r = f$: the drive chooses the starting torque by choosing the supply frequency.
```

This is the result Worked example 2 used. Two more questions use it.

```example Worked example 5: frequency for twice rated torque at starting
:::given
A voltage source inverter controls a 3-phase, 50 Hz cage induction motor. Its slip at rated torque is 4 %. The flux is kept at the rated value. Stator resistance and rotational losses are neglected.
:::find
The supply frequency that gives twice the rated torque at starting.
:::idea The torque only asks for the rotor frequency. At start this is the supply frequency.
:::step Slip frequency at rated torque (on 50 Hz)
$f_r = sf = 0.04 \times 50 = 2$ Hz
:::step Constant flux, small $f_r$: torque $\propto f_r$, so twice rated torque needs
$f_r = 2 \times 2 = 4$ Hz
:::step At starting the rotor is still, $s = 1$, so $f_r = f$
$f = 4$ Hz
:::answer
**4 Hz.** Sense check: a very low frequency gives a big starting torque, because the field now sweeps the still rotor gently, at just the slip frequency the rotor likes, instead of at 50 Hz (where the rotor reactance is large and the rotor current lags badly). Trap: 2 Hz is the frequency for rated torque, not twice rated.
:::more **The rotor only feels how fast the field runs past it.**

**Wrong turns**
- 2 Hz.
- 100 Hz.
- 50 · 0.08 as "slip 8% at 50 Hz": gives 4 as well ✓: that is the reasoning.

**Rated:** rotor frequency 2 Hz ↔ T; twice T ↔ 4 Hz ✓ (straight part).

**At start** rotor frequency = supply frequency.

**Voltage then:** 8% of rated (+ boost).

**Is it still on the straight part?** Pull-out must be above 2: yes for normal motors (2.5) at about 5 to 6 Hz ✓.

**Current:** about twice rated, against 6 times when switched directly ✓.

**For half torque:** 1 Hz.

**Drives do it so:** begin at 1 to 2 Hz, ramp up: motor never sees large slip ✓: cool start.

**Vector control:** torque even at 0 Hz.
:::remember **T ∝ f_r; start: f = f_r.**
```

```example Worked example 6: speed after cutting voltage and frequency by 20 %
:::given
A 3-phase, 415 V, 50 Hz, 6-pole, 960 rpm, 4 HP cage motor drives a constant-torque load at rated speed on rated supply. The supply voltage and frequency are both reduced by 20 %. Stator leakage impedance and rotational losses are neglected.
:::find
The new speed (to the nearest rpm).
:::idea V/f stays, load stays, so slip speed stays.
:::step V and f both fall by 20 %, so V/f is unchanged; with no stator impedance the air-gap flux is unchanged
$\phi$ constant
:::step Old synchronous speed and slip speed
$N_s = 120 \times 50/6 = 1000$ rpm, slip speed $= 1000 - 960 = 40$ rpm
:::step New synchronous speed at $0.8 \times 50 = 40$ Hz
$N_s = 120 \times 40/6 = 800$ rpm
:::step Constant torque load, constant flux: same slip frequency, so the same slip speed
$N = 800 - 40 = 760$ rpm
:::answer
**760 rpm.** Trap: keeping the slip at 4 % gives $0.96 \times 800 = 768$ rpm. The slip as a fraction grows to $40/800 = 5$ %; the slip speed in rpm stays 40.
:::more **Both hands lowered together:** the grip stays.

**Wrong turns**
- 768.
- 960 · 0.8 = 768 ✓ the same trap.
- 1000 − 40 · 0.8.

**Finish:** 800 − 40 = 760 ✓.

**Torque:** 4 · 746/100.5 = 29.7 N m; power now 2.36 kW.

**If only f were cut:** flux 1.25: slip speed 40/1.5625 = 25.6: 774 rpm, but saturated ✓.

**If only V were cut:** slip 40/0.64 = 62.5: 937 rpm ✓.

**Three cases side by side:** speed follows f; the slip follows 1/flux² ✓: general formula: N = 120f/P − 40(φ_r/φ)².

**Fan load:** torque about 0.63: 775 rpm.

**"Nearest rpm"** hints that the straight line is wanted.
:::remember **40 rpm below the new N_s.**
```

### Maximum torque at starting

Now count the stator leakage reactance $X_1$ too, but neglect the stator resistance (most GATE questions say "neglect stator resistance"). With the magnetising branch left out, the circuit is $V$ feeding $jk(X_1 + X_2')$ in series with $R_2'/s$. Write $X = k(X_1 + X_2')$ for the total reactance at frequency $f$.

**Torque.** All the power that reaches $R_2'/s$ is the air-gap power: $P_g = 3I^2R_2'/s$ with $I = V_{ph}/\sqrt{(R_2'/s)^2 + X^2}$. So
$$T = \frac{P_g}{\omega_s} = \frac{3V_{ph}^2}{\omega_s}\cdot\frac{R_2'/s}{(R_2'/s)^2 + X^2}$$

**When is it largest?** $R_2'/s$ is a resistor fed through a fixed reactance $X$. The power into a resistor fed through a reactance is largest when the resistance equals the reactance (the maximum power transfer rule: write $r = R_2'/s$; $r/(r^2 + X^2)$ is largest when $r = X$). So
$$\frac{R_2'}{s_m} = X \quad\Rightarrow\quad s_m = \frac{R_2'}{X} \qquad\text{and}\qquad T_{max} = \frac{3V_{ph}^2}{\omega_s}\cdot\frac{X}{2X^2} = \frac{3V_{ph}^2}{2\,\omega_s X}$$

**What V/f does to these.** Under constant V/f, $V \propto f$, $\omega_s \propto f$ and $X \propto f$. Then
$$T_{max} \propto \frac{f^2}{f \times f} = \text{constant}$$
the **same peak torque at every frequency** (stator resistance neglected). And $s_m = R_2'/X \propto 1/f$, while $N_s \propto f$, so the slip speed at the peak, $s_mN_s$, is the **same number of rpm** at every frequency. Lower the frequency and the whole curve slides left; at one particular frequency the peak lands exactly on zero speed:

![Constant V/f with stator resistance neglected (R2' = 1 ohm, total reactance 3 ohm at 50 Hz, 4-pole): the 50 Hz, 33.3 Hz and 16.7 Hz torque-speed curves all reach the same peak torque, each 500 rpm below its own synchronous speed; at 16.7 Hz the peak sits at zero speed, so the motor starts with its maximum torque](fig:pe7-vf-start)

**Starting with maximum torque.** We want the peak at standstill, $s_m = 1$, so $X = R_2'$:
$$k(X_1 + X_2') = R_2' \quad\Rightarrow\quad k = \frac{R_2'}{X_1 + X_2'}, \qquad f = k f_{rated}, \qquad V = kV_{rated}$$

```formula
**Constant V/f, stator resistance and magnetising branch neglected:**
$$s_m = \frac{R_2'}{k(X_1 + X_2')} \qquad T_{max} = \frac{3V_{ph}^2}{2\,\omega_s\,k(X_1 + X_2')} = \text{same at every } f$$
**Maximum torque at starting:** $k = \dfrac{R_2'}{X_1 + X_2'}$ (reactances at rated frequency), then $f = kf_{rated}$ and $V = kV_{rated}$.
```

```example Worked example 7: voltage and frequency for maximum starting torque (1)
:::given
A 400 V, 50 Hz, 4-pole, 1400 rpm, star connected cage motor has, referred to the stator, $R_r' = 1.0\ \Omega$ and $X_s = X_r' = 1.5\ \Omega$. Stator resistance, core and rotational losses are neglected. It is fed from a 3-phase voltage source inverter with constant V/f control.
:::find
The line voltage and frequency that give maximum torque at starting.
:::idea The peak lies at standstill when the reactance has shrunk to the rotor resistance.
:::step Total reactance at 50 Hz
$X_s + X_r' = 3\ \Omega$
:::step Peak at standstill needs $k \times 3 = R_r' = 1$
$k = 1/3$
:::step Frequency
$f = 50/3 = 16.7$ Hz
:::step Line voltage (constant V/f)
$V = 400/3 = 133.3$ V
:::answer
**133.3 V at 16.7 Hz.** The 1400 rpm is not needed. Sense check: at 50 Hz the peak is at $s_m = 1/3$ (500 rpm below 1500 rpm); at 16.7 Hz the synchronous speed is 500 rpm, so the peak, still 500 rpm below it, lands on zero speed.
:::more **Move the summit to the starting line.**

**Wrong turns**
- 400 V.
- X of only one winding: 33 Hz ✓.
- s_m = R/X at 50 Hz = ⅓ and stop.

**Condition:** s = 1: R = X_total · f/50: f = 50 · ⅓ = 16.7 ✓; V = 400/3.

**Torque there** = peak torque of 50 Hz (flux constant, no R_s) ✓: 3V²/(2ω_s X): 3 · 231²/(2 · 157 · 3) = 170 N m.

**Starting current:** 77/√(1 + 1) = 54 A against 73 A direct ✓.

**Direct start torque:** 2 · s_m/(1 + s_m²) = 0.6 of the peak ✓.

**In general:** f_start = s_m · f_rated ✓ one line.

**With resistance in the stator:** a little lower and needs boost.

**Slip-ring motor** does the same with R: R_ext = X − R = 2 Ω.
:::remember **k = R_r/(X_s + X_r), f = 50k, V = V_r·k.**
```

<!-- paper: 2025 -->
```example Worked example 8: voltage and frequency for maximum starting torque (2)
:::given
A 3-phase, 400 V, 4-pole, 50 Hz star connected motor has, referred to the stator, $R_r' = 1\ \Omega$ and $X_s = X_r' = 2\ \Omega$. Stator resistance, magnetising reactance and core loss are neglected. It runs on constant V/f control.
:::find
The drive's output voltage and frequency for maximum starting torque.
:::idea The same with other numbers.
:::step Total reactance at 50 Hz
$2 + 2 = 4\ \Omega$
:::step Peak at standstill: $4k = 1$
$k = 0.25$
:::step Frequency and voltage
$f = 0.25 \times 50 = 12.5$ Hz, $V = 0.25 \times 400 = 100$ V
:::answer
**100 V and 12.5 Hz.** Trap: 200 V, 25 Hz would put the peak at standstill only if the total reactance were 2 Ω, i.e. if only one of the two leakage reactances were counted.
:::more **The same key in another lock:** 1 to 4.

**Wrong turns**
- 25 Hz, 200 V.
- 12.5 V.
- Voltage per phase given as line.

**Finish:** s_m = 1/4: 12.5 Hz, 100 V ✓.

**Synchronous speed** 375 rpm: the peak lies 375 rpm below synchronous speed on each of the parallel curves ✓.

**Peak at 50 Hz:** 1125 rpm.

**Compare 7 and 8:** more leakage → lower frequency, smaller peak torque ✓: 3 · 231²/(2 · 157 · 4) = 127 N m.

**What if R_r′ = 4?** s_m = 1: maximum torque already at 50 Hz start ✓.

**Rated slip speed** unknown and not needed.

**Drive practice:** never sits at the peak: current too large: starts at 2 to 4 Hz with 1.5 times torque.

**15 seconds** with f = 50 · R/X.
:::remember **¼: 12.5 Hz and 100 V.**
```

### Braking a variable frequency drive

Lower the inverter frequency below the rotor speed and the motor runs above its new synchronous speed: the slip turns negative and the machine generates. Its power flows back through the inverter's diodes into the dc link and charges the capacitor. A **diode rectifier cannot pass power back** to the mains, so the link voltage would rise dangerously. Three ways out:
- **Dynamic braking:** a **braking chopper** switches a resistor across the dc link whenever the voltage rises too high, burning the energy (the resistor in the picture above).
- **Regenerative braking:** replace the diode rectifier by a controlled one (an anti-parallel thyristor bridge, or a PWM "active front end") that can work as an inverter and return the energy to the mains: used in lifts, cranes and trains.
- **DC injection braking:** feed dc into the stator to make a stationary field; the rotor's induced currents brake it to a stop (energy burnt in the rotor).

### Voltage source or current source drive

| Point | Voltage source inverter (VSI) drive | Current source inverter (CSI) drive |
|---|---|---|
| DC link | large capacitor: stiff voltage | large inductor: stiff current |
| Motor voltage | PWM pulses of the link voltage | nearly sinusoidal; current is a 120° block |
| Short circuit | dangerous: needs fast protection | current is limited by the inductor: rugged |
| Regeneration | needs a braking chopper or an active rectifier | easy: reverse the dc link voltage with a controlled rectifier (the current keeps its direction) |
| Use | most drives (with IGBTs) | large single-motor drives, fans, pumps, compressors |

## Rotor resistance control with a chopper

For a slip-ring motor, adding resistance to the rotor makes it slip more at the same torque, so it slows down (Electrical Machines → *Speed control → 3. Rotor resistance control (slip-ring motors)*). Instead of moving a rheostat in steps, a drive does it smoothly:

![Static rotor resistance control: the slip rings feed a three-phase diode bridge; its dc output goes through a smoothing inductor to a resistor R that is shunted by a chopper switch; raising the duty ratio lowers the effective resistance and raises the speed](fig:pe7-rotor-chop)

- The rotor's slip-frequency ac is rectified by a **diode bridge**.
- The dc current passes a smoothing inductor and a fixed resistor $R$.
- A **chopper switch** across $R$ shorts it for a fraction $D$ of each period. On average the dc side sees $R_{eff} = (1 - D)R$, exactly as in a chopper-controlled braking resistor.

Raise $D$: less resistance, less slip, higher speed. It is smooth and cheap, but the slip power is still **burnt** in $R$: at slip $s$ the rotor circuit wastes the fraction $s$ of the air-gap power.

## Slip power recovery: the static Kramer drive

Why burn the slip power? Take it out of the rotor and **send it back to the mains**.

![Static Kramer drive: the slip rings feed a diode bridge; the dc link (with a smoothing inductor) feeds a line-commutated thyristor inverter, which returns the slip power to the mains through a transformer; the inverter's firing angle sets the speed](fig:pe7-kramer)

**How it is connected.** The rotor feeds a **diode bridge**. Its dc output goes through a smoothing inductor to a **line-commutated thyristor bridge** working as an inverter ($\alpha > 90°$, Chapter 3, *Single-phase full converter → Rectifier and inverter mode*, the three-phase version), which feeds a transformer back to the supply.

**Why the firing angle sets the speed.** Let $E_2$ be the rotor's open-circuit line voltage at standstill. At slip $s$ the rotor line voltage is $sE_2$, so the diode bridge gives $1.35\,sE_2$. The inverter, fed from a transformer secondary of line voltage $V_2$, gives a back voltage of $1.35\,V_2\cos\alpha$, which is negative for $\alpha > 90°$. In steady state the dc current is just big enough to make the load torque, and (neglecting the small drops in the inductor and the rotor) the two dc voltages balance:
$$1.35\,sE_2 = -1.35\,V_2\cos\alpha \quad\Rightarrow\quad s = -\frac{V_2}{E_2}\cos\alpha$$
Fire the inverter at $\alpha$ near 90° and the back voltage is near zero: the rotor needs almost no voltage, so the slip is near zero (full speed). Fire it later (towards 150° to 160°) and the back voltage is larger: the rotor must slip more to produce it, so the motor slows. The inverter acts like an "electronic resistance" that returns the power instead of burning it.

**Torque.** The power through the dc link is $1.35\,sE_2\,I_d$, and this is the slip power $sP_g$. So the air-gap power is $P_g = 1.35\,E_2I_d$ and the torque $T = P_g/\omega_s$ is **proportional to the dc link current**, as in a dc motor.

```formula
**Static Kramer drive** (drops neglected):
$$s = -\frac{V_2}{E_2}\cos\alpha \quad (90° < \alpha < 180°) \qquad T = \frac{1.35\,E_2\,I_d}{\omega_s}$$
Slip power returned $= sP_g = \dfrac{s}{1 - s}P_0$ (Electrical Machines → *Speed control → 4. Slip-power recovery*).
Diodes pass power only out of the rotor, so speeds **below synchronous** only.
```

```example Worked example 9: firing angle of a Kramer drive
:::given
A slip-ring motor (4-pole, 50 Hz) has a rotor open-circuit line voltage of 400 V at standstill. In its static Kramer drive the inverter is fed from a transformer giving 200 V (line). Drops are neglected.
:::find
The firing angle for a speed of 1200 rpm.
:::idea The slip power is not burnt but sent back to the mains. The inverter's counter voltage decides how far the motor must slow down.
:::step Slip
$s = (1500 - 1200)/1500 = 0.2$
:::step $s = -(V_2/E_2)\cos\alpha$
$0.2 = -(200/400)\cos\alpha = -0.5\cos\alpha$
:::step $\cos\alpha$
$-0.4$, so $\alpha = 180° - 66.4° = 113.6°$
:::answer
**About 114°.** Sense check: the largest slip (α near 180°) would be $200/400 = 0.5$: the transformer ratio is chosen to give just the speed range needed, which keeps the converter small.
:::more **A water wheel lifted against a dam:** the height of the dam (inverter voltage) sets how far the water falls (slip).

**Wrong turns**
- α = 66°: the inverter needs above 90° ✓.
- cos α = −s: transformer ratio forgotten: 101.5°.
- 1.35 on one side only.

**Finish:** s = 0.2: 1.35 · 0.2 · 400 = 108 = −1.35 · 200 cos α: cos α = −0.4: 113.6° ✓.

**Lowest speed:** α = 165°: s = 0.483: 775 rpm ✓.

**Power back:** 20% of the air-gap power; converter rated for the slip only ✓.

**At synchronous speed:** α = 90°.

**pf of the whole:** poor: inverter takes VARs: transformer keeps α near 180° at the lowest speed: that is its sense ✓.

**Only below synchronous speed;** Scherbius with two controlled bridges: also above ✓: wind power.
:::remember **sE₂ = −V₂ cos α, α > 90°.**
```

**The static Scherbius drive** replaces the one-way diode bridge by a **two-way converter** (a cycloconverter, or two back-to-back bridges). Power can then flow into the rotor as well as out, so the motor can run **above** as well as below synchronous speed. Its modern form is the **doubly-fed induction generator** of most large wind turbines.

## Synchronous motor drives

A synchronous motor runs at exactly $N_s = 120f/P$, so the only way to change its speed is to change the frequency, with an inverter or a cycloconverter.

- **Separate (open-loop) control:** the inverter's frequency is set from outside, like a V/f induction drive. Several motors can follow one inverter exactly in step (textile mills). But a sudden load or a fast frequency change can pull the rotor out of step, and the motor can hunt.
- **Self-control:** a **rotor position sensor** tells the inverter when to switch, so the stator field always stays a fixed angle ahead of the rotor. The rotor can never fall out of step, because the frequency follows the rotor. The motor then behaves like a dc motor whose commutator has been replaced by the inverter: it is called a **commutatorless (brushless) dc motor**.
- **Load-commutated inverter (LCI):** a large synchronous motor run **over-excited** draws a **leading** current. A leading current reaches zero before the voltage reverses, so the inverter's thyristors are turned off by the motor's own voltage, just as a line-commutated converter's thyristors are turned off by the mains. No forced commutation is needed: simple, cheap thyristor inverters for multi-megawatt compressors and fans.
- **Cycloconverter drives** (Chapter 6, *Cycloconverters*) give low frequencies directly from the mains: low-speed, high-power drives such as cement mills, rolling mills and ship propulsion.

## Vector control in one paragraph

In a dc motor the flux (from the field) and the torque-producing current (in the armature) are separate, so each can be controlled on its own, quickly. In an induction motor both come from the same stator currents. **Vector (field-oriented) control** uses a fast processor to split the stator current, at every instant, into a part along the rotor flux (which sets the flux) and a part at right angles to it (which sets the torque), and controls the two separately. The induction motor then responds like a separately excited dc motor: full torque from zero speed and very fast response. Servo drives, lifts and rolling mills use it.

## Choosing a drive

| Need | Usual drive | Why |
|---|---|---|
| Fan or pump, small speed range | stator voltage control (ac voltage controller) | cheapest; fan torque falls with speed |
| Wide speed range, cage motor | V/f variable frequency drive (VSI) | rugged motor, constant torque below base speed |
| Large slip-ring motor, limited range (pumps, compressors) | static Kramer (below synchronous), Scherbius (both sides) | converter rated only for the slip power |
| Battery or dc traction supply | chopper (dc motor) or inverter (ac motor) | the supply is dc |
| Very large, slow, reversible | cycloconverter-fed synchronous or induction motor | low frequency straight from the mains |
| Large high-speed synchronous motor | load-commutated inverter | leading pf lets thyristors turn off naturally |
| Very fast torque response | vector-controlled induction motor, brushless dc motor | flux and torque controlled separately |

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks these drives as one-line facts: V/f is kept constant to keep the flux constant; slip power recovery is for slip-ring motors and sends the slip power back to the supply (static Kramer below synchronous speed, Scherbius above and below); a cycloconverter suits low-speed, high-power drives; a soft starter or fan regulator uses an ac voltage controller.

```remember
- $\phi \propto V/f$: constant V/f below base speed (constant torque), constant V above (field weakening).
- Constant flux: same torque needs the same slip speed (rpm).
- Stator voltage control: $T \propto V^2$; fans and pumps only.
- Rotor chopper: $R_{eff} = (1 - D)R$, slip power burnt. Kramer: slip power returned, $s = -(V_2/E_2)\cos\alpha$, below synchronous only.
- Synchronous motor: self-control (position sensor) never loses step; LCI needs an over-excited (leading pf) motor.
```

### What GATE asks
<!-- exam: gate -->

GATE asks the V/f drive as a 2-mark numerical, in four patterns (Worked examples 3 to 8 are all GATE questions):
- **Starting current on a new V and f** (2012, 2019): the standstill impedance, with the reactances scaled by $k = f/f_{rated}$ and the resistances not scaled. "Neglecting losses" means drop the resistances, so $I \propto V/f$.
- **Starting torque at a chosen frequency** (2007): at constant flux torque follows the slip frequency, and at standstill the slip frequency is the supply frequency.
- **New speed after a V/f change** (2023): same torque, same slip speed in rpm (not the same slip).
- **V and f for maximum starting torque** (2008, 2025): $k = R_2'/(X_1 + X_2')$ with both leakage reactances added.

It also needs the converter facts: which converter feeds which drive, why a diode rectifier cannot regenerate, and why the Kramer drive works only below synchronous speed. Slip power numericals are in Electrical Machines → *Speed control*.

```watchout
- V/f constant keeps the **flux**, not the speed or the slip, constant.
- Reactances scale with $f$; resistances do not. At low frequency the resistance takes over.
- For maximum starting torque add **both** leakage reactances ($X_1 + X_2'$) before setting them equal to $R_2'$.
- A diode-bridge Kramer drive cannot run above synchronous speed; a Scherbius drive can.
- A diode-rectifier VSI drive cannot send braking energy to the mains: it needs a braking chopper or an active front end.
```
