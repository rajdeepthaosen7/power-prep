Most motors in the world are induction motors: rugged, cheap, with no brushes or commutator. Their one weakness is speed control. Connected to the mains they run at almost one fixed speed, just below synchronous speed. Power electronics fixed that weakness, and today a variable frequency drive running an induction motor has replaced the dc drive in most new plants. This note looks at the induction motor from the converter's side: which converter is connected where, what it changes inside the motor, and why. The motor's own theory (slip, the torque curve, V/f, slip power) is taught in Electrical Machines → *Speed control*; here we recall only what each drive needs.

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

```example Worked example 3: firing angle of a Kramer drive
:::given
A slip-ring motor (4-pole, 50 Hz) has a rotor open-circuit line voltage of 400 V at standstill. In its static Kramer drive the inverter is fed from a transformer giving 200 V (line). Drops are neglected.
:::find
The firing angle for a speed of 1200 rpm.
:::step Slip
$s = (1500 - 1200)/1500 = 0.2$
:::step $s = -(V_2/E_2)\cos\alpha$
$0.2 = -(200/400)\cos\alpha = -0.5\cos\alpha$
:::step $\cos\alpha$
$-0.4$, so $\alpha = 180° - 66.4° = 113.6°$
:::answer
**About 114°.** Sense check: the largest slip (α near 180°) would be $200/400 = 0.5$: the transformer ratio is chosen to give just the speed range needed, which keeps the converter small.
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

GATE asks the induction motor drives from the machine side (V/f and slip power numericals are in Electrical Machines → *Speed control*). From this note it needs the converter facts: which converter feeds which drive, why a diode rectifier cannot regenerate, and why the Kramer drive works only below synchronous speed.

```watchout
- V/f constant keeps the **flux**, not the speed or the slip, constant.
- A diode-bridge Kramer drive cannot run above synchronous speed; a Scherbius drive can.
- A diode-rectifier VSI drive cannot send braking energy to the mains: it needs a braking chopper or an active front end.
```
