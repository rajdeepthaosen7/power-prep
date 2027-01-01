## Three knobs for speed

For decades the induction motor was called a "constant-speed motor", and the DC motor ruled wherever speed had to change. Power electronics changed that. Today a variable frequency drive on a boiler feed pump or an ID fan saves a big share of the auxiliary power of a plant, simply by running the motor at the speed the process needs instead of throttling the flow with a valve or damper.

To see what we can change, start from the speed equation. Symbols:
- $N$ = rotor speed (rpm), for example 1440 rpm.
- $N_s$ = synchronous speed, the speed of the rotating field (rpm), for example 1500 rpm.
- $f$ = supply frequency (Hz), for example 50 Hz.
- $P$ = number of poles, for example 4.
- $s$ = slip $= (N_s - N)/N_s$, a fraction, for example 0.04.

The field turns at $N_s = 120f/P$, and the rotor falls behind it by the fraction $s$, so

$$N = N_s(1 - s) = \frac{120f}{P}(1 - s)$$

Check with the numbers: $120 \times 50 \div 4 = 1500$ rpm, and $1500 \times (1 - 0.04) = 1440$ rpm.

![The speed equation has three handles: f, P and s](fig:em7-speed-handles)

It has three knobs:
- change the **supply frequency** $f$ (variable frequency drives, the most important today);
- change the **number of poles** $P$ (pole changing, and two motors in cascade);
- change the **slip** $s$ (stator voltage, rotor resistance, slip-power recovery).

The first two move $N_s$ itself, like shifting a bicycle into another gear. The third leaves $N_s$ alone and only makes the rotor fall further behind it, like dragging your feet on the ground. You can already guess which kind wastes energy.

## 1. Constant V/f control (variable frequency drive)

Changing $f$ changes $N_s$ directly, with no extra slip and no waste. But there is a catch: the flux.

### Why the flux depends on V/f

The stator winding is like a transformer primary. The voltage induced in it by the rotating flux is

$$E_1 = 4.44\,f\,N_1\,k_w\,\phi$$

where $N_1$ = turns per phase, $k_w$ = winding factor (about 0.9), $\phi$ = flux per pole (webers). The stator drop is small, so the applied voltage $V \approx E_1$. Turn the formula round:

$$\phi = \frac{E_1}{4.44\,f\,N_1\,k_w} \approx \frac{V}{4.44\,f\,N_1\,k_w}$$

$N_1$ and $k_w$ are fixed by the winding, so the flux depends only on $V/f$. In words: the supply pushes the flux up and down $f$ times a second, and the voltage needed to do that grows with both the size of the flux and how fast it must change.

```definition
The air-gap flux is set by the ratio of voltage to frequency:
$$\phi \propto \frac{V}{f}$$
If $f$ is reduced but $V$ is kept the same, the flux rises, the core **saturates**, the magnetising current shoots up and the motor overheats. So $V$ is reduced **in proportion to** $f$, keeping $V/f$ and therefore the **flux constant**.
```

This is the same rule you met for transformers ($V/f$ sets the flux). A motor is designed to work with its flux just below the "knee" of the iron's magnetising curve. There is very little room above it.

![Lowering f with V fixed pushes the flux past the knee: a little more flux needs a lot more current](fig:em7-saturation)

```example Worked example 1: lowering f alone
A $\given{400\ \text{V}}$, $\given{50\ \text{Hz}}$ motor is fed at $\given{400\ \text{V}}$, $\given{40\ \text{Hz}}$ by mistake. What happens to the flux?
:::given rated $V/f = 400/50$; new $V/f = 400/40$
:::find new flux ÷ rated flux
:::idea The flux must make the voltage. The same voltage in longer cycles needs more flux.
:::step Rated $V/f$
$400 \div 50 = 8$ V per Hz
:::step New $V/f$
$400 \div 40 = 10$ V per Hz
:::step Flux ratio $\fx{= (V/f)_{new} \div (V/f)_{rated}}$
$10 \div 8 = 1.25$
:::answer $\ans{\text{flux rises to 1.25 times rated}}$: deep into saturation, with a very large magnetising current. To keep the flux at rated, the drive should give $8 \times 40 = 320$ V at 40 Hz.
:::more **Longer waves with the same height:** more water moves in each.

**Wrong turns**
- 0.8.
- No change: "voltage is the same".
- 1.25² .

**What does the motor feel?** The iron's knee lies at about 1.1 times rated flux: at 1.25 the magnetising current may be 3 to 5 times: more than full load, even without load: burns in minutes ✓.

**The same mistake in life:** a 60 Hz American motor for 460 V put on 415 V, 50 Hz: 8.3 against 7.67 V/Hz: +8%: just tolerable; a 400 V, 60 Hz machine on 400 V, 50 Hz: +20%: not.

**The other way:** 50 Hz motor on 60 Hz: thinner flux: harmless but weaker ✓ example 3.

**Transformers:** the same rule: over-fluxing relay (V/f) at power stations.

**With 320 V, 40 Hz:** torque as rated, speed 80%, power 80% ✓ constant torque region.
:::remember **φ ∝ V/f: lower both together.**
```

### What the torque curve does when V/f is held constant

Now let us prove that, with $V/f$ held constant, the torque–speed curve keeps its shape and just slides along the speed axis. We need three facts, each of which grows with $f$:
- the rotor emf at standstill, $E_2 = 4.44 f N_2 k_w \phi$, so $E_2 \propto f\phi$;
- the rotor reactance at standstill, $X_2 = 2\pi f L_2$, so $X_2 \propto f$ ($L_2$ = rotor leakage inductance, fixed);
- the field speed in rad/s, $\omega_s = 4\pi f/P$, so $\omega_s \propto f$.

**Maximum torque.** From the last chapter (stator impedance neglected), $T_{max} = \dfrac{3}{\omega_s}\cdot\dfrac{E_2^2}{2X_2}$. Put in how each part depends on $f$:

$$T_{max} \propto \frac{1}{f}\cdot\frac{(f\phi)^2}{f} = \frac{f^2\phi^2}{f^2} = \phi^2$$

All the $f$'s cancel. With the flux constant, **the peak torque is the same at every frequency**.

**Slip speed at the peak.** The peak occurs at $s_m = R_2/X_2 \propto 1/f$. The speed gap between field and rotor at the peak is $s_mN_s$, and $N_s \propto f$. So $s_mN_s \propto (1/f) \times f$, a constant. The peak always sits the **same number of rpm** below the synchronous speed.

**Normal running (small slip).** From the last chapter, at small slip $T \approx \dfrac{3}{\omega_s}\cdot\dfrac{sE_2^2}{R_2}$. Put in the $f$'s:

$$T \propto \frac{1}{f}\cdot s\,(f\phi)^2 = \phi^2\,(s f)$$

And $sf$ is just the rotor frequency, which is proportional to the slip speed $N_s - N = sN_s = s\cdot 120f/P$. So:

```formula
With $V/f$ constant (flux $\phi$ constant):
- $T_{max} \propto \phi^2$: **the same at every frequency**.
- Near normal running: $T \propto \phi^2\,(N_s - N)$. So **the same load torque needs the same slip speed** $(N_s - N)$ in rpm at every frequency.
- The torque–speed curve keeps its shape and slides along the speed axis with $N_s$.
```

![With V/f constant, the torque curve shifts with frequency and keeps its peak](fig:em7-vf-family)

Like a family of identical hills placed side by side: the motor that settles 30 rpm below $N_s$ at 50 Hz settles 30 rpm below the new $N_s$ at any other frequency, if the load torque is the same.

```example Worked example 2: speed and voltage at a lower frequency
A $\given{6\text{-pole}}$, $\given{415\ \text{V}}$, $\given{50\ \text{Hz}}$ motor drives a constant-torque load at $\given{970\ \text{rpm}}$. A drive lowers the frequency to $\given{35\ \text{Hz}}$ with $V/f$ constant. Find the voltage and the new speed.
:::given 6 poles, 415 V, 50 Hz, $N = 970$ rpm; new $f = 35$ Hz; same load torque
:::find new $V$ and new $N$
:::idea With the same flux and load the rotor lags by the same number of **rpm**, whatever the frequency.
:::step Keep $\fx{V/f}$: $V = 415 \times 35 \div 50$
$415 \times 0.7 = 290.5$ V
:::step Old $N_s = 120 \times 50 \div 6$
$1000$ rpm
:::step Slip speed $\fx{= N_s - N}$
$1000 - 970 = 30$ rpm
:::step New $N_s = 120 \times 35 \div 6$
$4200 \div 6 = 700$ rpm
:::step Same torque, same slip speed: $N = 700 - 30$
$670$ rpm
:::answer $\ans{V = 290.5\ \text{V};\ N = 670\ \text{rpm}}$. Sense check: the slip as a fraction went up from $30/1000 = 3\ \%$ to $30/700 = 4.3\ \%$, but the gap in rpm stayed 30 ✓. (In practice the voltage is set a little higher, to make up for the stator resistance drop.)
:::more **A runner who always stays 30 steps behind,** whether the leader walks or runs.

**Wrong turns**
- Slip 3% kept: 679 rpm.
- V unchanged.
- 970 · 0.7 = 679: the same slip error.

**Why 30 rpm?** Torque = k · φ² · (slip speed)/R₂ ✓: flux and torque equal → slip speed equal.

**Rotor frequency** stays 1.5 Hz ✓ the same statement.

**Rotor copper loss** too: same torque × same slip speed: 3.14 rad/s · T.

**If the load is a fan** (T ~ N²): at 0.7: about half the torque: 15 rpm: 685 rpm.

**Half load at 50 Hz:** 985; at 35 Hz: 685 ✓ parallel lines.

**Lowest useful speed** without feedback: about 5% (50 rpm): slip speed 30 is then most of it: vector control helps.

**Exam trap:** options 679 and 670: always both.
:::remember **V/f constant → slip speed constant.**
```

### Above base speed: field weakening

**Base speed** is the speed at rated voltage and rated frequency. To go faster, the drive raises $f$ above rated. But it cannot raise $V$ above the motor's rated voltage (the insulation and the drive's own DC link set that limit). So $V$ stays fixed while $f$ rises, and $V/f$ falls.

Follow it through, step by step, at rated current (the most the motor may carry continuously):
1. Flux $\phi \propto V/f$ with $V$ fixed: $\phi \propto 1/f$.
2. Torque at a given current $\propto \phi \times I$ (force on a conductor = flux × current, like $BIl$). At rated current: $T \propto 1/f$.
3. Power = torque × speed. Speed $\propto f$. So power $\propto (1/f)\times f$ = constant.
4. Peak torque $\propto \phi^2 \propto 1/f^2$: it falls even faster than the usable torque.

![The two regions of a VFD-fed motor: constant torque below base speed, constant power above](fig:em7-vf-regions)

```remember
- **Below base speed** ($V/f$ constant): flux constant, so the motor can give **constant (rated) torque** at rated current. This is the **constant torque region**. Power rises in step with speed.
- **Above base speed:** $V$ stays at rated while $f$ rises, so $V/f$ and the flux **fall**. This is **field weakening**, the **constant power region**. Torque available at rated current falls as $1/f$; peak torque falls as $1/f^2$.
- **At very low frequency**, the stator resistance drop $I_1R_1$ is a large part of the small applied voltage, so the real flux falls below rated. Drives add a **voltage boost** at low speed to make up for it.
```

```example Worked example 3: a 50 Hz motor run at 60 Hz
A $\given{400\ \text{V}}$, $\given{50\ \text{Hz}}$ cage motor is fed at $\given{400\ \text{V}}$, $\given{60\ \text{Hz}}$. Find the change in flux, in torque at rated current, in speed, in power, and in peak torque.
:::given rated 400 V, 50 Hz; fed 400 V, 60 Hz
:::find the five ratios
:::idea Above 50 Hz the voltage cannot grow, so the flux thins out: more speed, less push.
:::step Flux ratio = new $V/f$ ÷ rated $V/f$ $= (400/60) \div (400/50)$
$50 \div 60 = 0.833$
:::step Torque at rated current $\fx{\propto \phi I}$
$0.833$ of rated
:::step Speed $\propto f$
$60 \div 50 = 1.2$ times
:::step Power = torque × speed
$0.833 \times 1.2 = 1.0$
:::step Peak torque $\fx{\propto \phi^2}$
$0.833 \times 0.833 = 0.694$
:::answer $\ans{\text{flux and usable torque } 0.83;\ \text{speed } 1.2;\ \text{power } 1.0;\ T_{max}\ 0.69}$. This is the constant power region: faster, but weaker. Sense check: torque fell and speed rose by the same factor, so the power did not change ✓.
:::more **A lighter hammer swung faster:** the same work per second.

**Wrong turns**
- Torque same, power 1.2.
- T_max 0.833.
- Flux 1.2.

**Peak torque** ∝ (V/f)² ✓ 0.694.

**Slip speed for the same torque** grows: ÷ 0.694: 30 → 43 rpm.

**How far up can one go?** T_max falls with 1/f², needed torque (constant power) with 1/f: they meet at about f = T_max/T_rated × 50: with 2.5: 125 Hz: end of the constant power range ✓ a pretty 2-mark question.

**Compare dc motor:** field weakening: same thing; electric car: up to base speed full torque, then constant power ✓.

**Mechanical limits:** bearings and fan: standard motors up to about 90 Hz.

**Fan load at 60 Hz:** needs 1.44 torque, 1.73 power: overload ✓ dangerous: "it only turns 20% faster".
:::remember **Field weakening: P constant, T_max ∝ 1/f².**
```

### At very low frequency: the voltage boost

The stator winding has resistance $R_1$, so part of the applied voltage is lost as the drop $I_1R_1$ ($I_1$ = stator current) before any of it reaches the "flux-making" part of the circuit. Roughly, $E_1 \approx V - I_1R_1$ (taking the drop as a plain subtraction is the worst case; it gives the right idea).

The key point: **$I_1R_1$ does not fall with frequency.** At rated current it is the same few volts at 5 Hz as at 50 Hz. But $V$ has been cut to a tenth. So at low frequency that drop eats a big share of the voltage, $E_1/f$ falls, and the flux falls below rated. The motor gets weak at very low speed.

![A real drive adds a boost to the V/f line at low frequency](fig:em7-low-f-boost)

```example Worked example 4: how much flux is lost at 5 Hz
A motor has $\given{231\ \text{V}}$ per phase at $\given{50\ \text{Hz}}$. At rated current its stator drop is $\given{7\ \text{V}}$. The drive keeps $V/f$ strictly constant. Estimate the flux at $\given{5\ \text{Hz}}$, and the voltage needed to restore it.
:::given $V = 231$ V at 50 Hz; $I_1R_1 = 7$ V; new $f = 5$ Hz
:::find flux at 5 Hz as a fraction of rated; boosted voltage
:::idea The winding's own drop does not shrink with the frequency. At 5 Hz it eats a third of the small voltage.
:::step At 50 Hz: $E_1 = 231 - 7$
$224$ V
:::step At 5 Hz with pure V/f: $V = 231 \times 5 \div 50$
$23.1$ V
:::step $E_1$ at 5 Hz $= 23.1 - 7$
$16.1$ V
:::step $E_1$ needed for rated flux at 5 Hz $= 224 \times 5 \div 50$
$22.4$ V
:::step Flux ratio $\fx{= 16.1 \div 22.4}$
$0.72$
:::step Voltage for rated flux $= 22.4 + 7$
$29.4$ V
:::answer $\ans{\text{flux falls to about 0.72 of rated; boost the voltage to about 29.4 V}}$. Sense check: at 50 Hz the 7 V drop was 3 % of the voltage; at 5 Hz it is $7 \div 23.1 = 30\ \%$, so it matters only at low speed ✓.
:::more **A fixed toll on a small salary:** at 50 Hz 7 of 231 is nothing; at 5 Hz 7 of 23 hurts.

**Wrong turns**
- 7 V also scaled: 0.7.
- 16.1/231.
- Boost 7 V at 50 Hz too: possible, not needed.

**Peak torque at 5 Hz** without boost: roughly half or less: the motor does not start its load ✓.

**Boost curve:** V = 7 + 4.48 f: at 0 Hz 7 V: enough to push the current through R ✓; at 50 Hz 231.

**Too much boost** at no load: current small, drop small: over-fluxed: hot at standstill. So good drives boost with the load ("IR compensation").

**Vector control** knows R₁ and the current and corrects each ms.

**GATE type:** "why is V/f raised at low frequency?" → to make up for the stator resistance drop ✓ one mark.

**For large motors** R₁ is 1% only: less trouble; small ones 5 to 8%.
:::remember **Low speed needs a voltage boost: E/f must stay.**
```

## 2. Stator voltage control
<!-- gate: skip -->

Lower the supply voltage (usually with back-to-back thyristors, as in a soft starter) and the torque at every slip falls as $V^2$. Why $V^2$? At a given slip the motor is a fixed impedance, so the current goes as $V$, and torque goes as $I^2$.

For the same load, the motor must then slip more to make the same torque, so it slows down. How much more? At small slip, torque $\approx k\,V^2 s$ ($k$ a constant of the motor). For a constant load torque, $V^2s$ must stay the same:

$$s \propto \frac{1}{V^2}$$

![Lower voltage, lower speed: a fan load gives a useful range, a constant-torque load does not](fig:em7-voltage-control)

**Why the speed range is narrow.** Three reasons, all visible in the picture:
1. The motor runs stably only on the steep part of its curve, between $s = 0$ and $s = s_m$ (the slip at peak torque). For an efficient cage motor $s_m$ is only about 0.1 to 0.2. So the speed can only fall to about 80 to 90 % of $N_s$.
2. The peak torque also falls as $V^2$. Cut $V$ to 0.7 and $T_{max}$ falls to 0.49. A load that needed half the old peak torque can no longer be carried: the motor **stalls**.
3. Every bit of extra slip is burnt in the rotor: rotor copper loss $= sP_g$ ($P_g$ = air-gap power). At high slip the rotor overheats.

A **fan or pump** is different. Its torque falls fast as speed falls ($T \propto N^2$), so lowering $V$ lets it settle at a much lower speed with a small torque, and the rotor loss stays bearable. The fan curve also rises more steeply with speed than the motor curve where they cross, so the operating point is stable.

```example Worked example 5: how little the speed changes
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ cage motor runs a constant-torque load with slip $\given{0.04}$ at rated voltage. The voltage is cut to $\given{0.8}$ of rated. Find the new speed.
:::given $s_1 = 0.04$ at $V$; new voltage $0.8V$; same torque
:::find new speed
:::idea Less voltage makes the curve flatter, so the rotor lags a bit more. A few rpm only, but the peak falls much.
:::step $\fx{s \propto 1/V^2}$, so $s_2 = s_1 \div 0.8^2$
$0.8 \times 0.8 = 0.64$
:::step Divide
$0.04 \div 0.64 = 0.0625$
:::step $N_s = 120 \times 50 \div 4$
$1500$ rpm
:::step Old speed $1500 \times (1 - 0.04)$
$1440$ rpm
:::step New speed $1500 \times (1 - 0.0625)$
$1406$ rpm
:::answer $\ans{\text{about 1406 rpm}}$, only 34 rpm lower, while the peak torque fell to 64 %. Sense check: the rotor loss rose from 4 % to 6.25 % of the air-gap power: little speed range, more heat ✓.
:::more **Loosening the reins:** the horse hardly changes pace, but may break away.

**Wrong turns**
- 0.04/0.8 = 0.05.
- 1440 · 0.8 = 1152.
- 1440 · 0.64.

**Current:** rotor current × 1.25; copper loss × 1.56 ✓ hotter with less voltage.

**Will it hold?** T_max was, say, 2.5: 1.6 now: yes. Limit: V = √(1/2.5) = 63%.

**So voltage control is no speed control for cage motors with constant torque.** For fans it works: torque falls with N²: ceiling fan regulators ✓: with a high-resistance rotor.

**Fan on 0.6 V:** intersection far down the curve: stable, since the load line is steep ✓ but efficiency about N/N_s.

**Formula limits:** s ∝ 1/V² only for small slip (linear part).

**Star connection of a lightly loaded delta motor:** voltage 58%: saves iron loss ✓ "energy saver".
:::remember **s ∝ 1/V²: poor speed control.**
```

```watchout
The speed range is small, and running at high slip means large **rotor copper loss** ($sP_g$). It suits **fan and pump loads** only, where the torque falls fast with speed ($T \propto N^2$). On a constant-torque load the rotor would overheat, or the motor would stall.
```

## 3. Rotor resistance control (slip-ring motors)

Add resistance to the rotor through the slip rings and the same torque needs a higher slip, so the speed falls. We can find exactly how much, without any approximation.

Look at the equivalent circuit: the rotor appears **only** through the term $R_2'/s$. Nothing else in the circuit depends on $s$. So the current, the air-gap power and the torque all depend only on the ratio $R_2'/s$. Keep that ratio the same and you get the same torque. So:

```formula
For the same torque (supply unchanged):
$$\frac{R_2}{s} = \text{constant} \qquad\Rightarrow\qquad \frac{s_2}{s_1} = \frac{R_2 + R_{ext}}{R_2}$$
Double the rotor-circuit resistance → double the slip. The peak torque does not change; only the slip at which it occurs moves.
```

![More rotor resistance, more slip at the same torque; and where the air-gap power goes](fig:em7-rotor-resistance-speed)

**The losses.** The air-gap power $P_g$ splits into shaft power $(1-s)P_g$ and rotor-circuit loss $sP_g$ (rotor winding plus the external resistors). At half speed ($s = 0.5$) **half** the air-gap power is burnt as heat. The rotor-circuit efficiency can never be better than $(1 - s)$. Rotor resistance control is simple and cheap to buy, but expensive to run.

```example Worked example 6: resistance for a lower speed
A $\given{4\text{-pole}}$, $\given{50\ \text{Hz}}$ slip-ring motor runs at $\given{1440\ \text{rpm}}$ at full-load torque with its rings shorted. Rotor resistance is $\given{0.2\ \Omega}$ per phase. Find the external resistance per phase for $\given{1200\ \text{rpm}}$ at the same torque, and the share of air-gap power then wasted.
:::given $N_s = 1500$ rpm, $N_1 = 1440$, $N_2 = 1200$, $R_2 = 0.2\ \Omega$
:::find $R_{ext}$; loss share
:::idea The same torque needs the same R₂/s. Five times the slip, five times the resistance.
:::step $s_1 = (1500 - 1440) \div 1500$
$60 \div 1500 = 0.04$
:::step $s_2 = (1500 - 1200) \div 1500$
$300 \div 1500 = 0.2$
:::step Slip ratio
$0.2 \div 0.04 = 5$
:::step Total resistance $\fx{= 5 \times R_2}$
$5 \times 0.2 = 1.0\ \Omega$
:::step $R_{ext} = 1.0 - 0.2$
$0.8\ \Omega$
:::step Loss share $\fx{= s_2}$
$0.2$, that is 20 %
:::answer $\ans{R_{ext} = 0.8\ \Omega\ \text{per phase; 20 \% of the air-gap power is burnt}}$. Sense check: for a 20 % speed cut we waste 20 % of the power: the loss share always equals the slip ✓.
:::more **Walking in deep sand:** the same effort, less speed, more heat.

**Wrong turns**
- R_ext = 1.0.
- Ratio of speeds.
- 0.2/0.2.

**Rotor circuit:** total rotor power 0.2 P_g: of it 0.8/1.0 in the outer resistor (16% of P_g), 4% inside ✓: so the motor itself stays cool: the good side.

**Efficiency** at most 80%; at half speed 50%.

**With half torque:** slip 0.1: 1350 rpm: speed depends on the load ✓ the weak side: a crane hook drops faster when empty.

**R for standstill with full torque:** s = 1: total 5 Ω.

**R for maximum torque at start** needs X₂: other question!

**Rotor current** the same as before ✓ since R₂/s is equal: also the stator current and pf: the whole circuit sees no difference.

**Better today:** slip-power recovery or inverter: next.
:::remember **R ∝ s; the share s is burnt.**
```

## 4. Slip-power recovery

Instead of burning the slip power in resistors, take it out of the rotor through the slip rings and **send it back** to the supply. First, how big is it? Let $P_0$ be the shaft (output) power, ignoring friction:

$$P_0 = (1 - s)P_g \quad\Rightarrow\quad P_g = \frac{P_0}{1 - s}$$

$$\text{slip power} = sP_g = \frac{s}{1 - s}\,P_0$$

```formula
Slip power available at the rotor terminals:
$$P_{slip} = sP_g = \frac{s}{1 - s}\,P_0$$
At $s = 0.5$ it equals the whole output power.
```

![Static Kramer drive: rectifier, DC link and inverter send the slip power back to the supply](fig:em7-slip-power)

- **Static Kramer drive:** the rotor's slip-frequency power is rectified by diodes, smoothed in a DC link, and fed back to the supply through a thyristor inverter and a transformer. The inverter sets a back voltage in the rotor circuit, which acts like an "electronic resistance" that returns the power instead of burning it. Diodes pass power one way only (rotor → supply), so speeds **below synchronous** only.
- **Static Scherbius drive:** a two-way converter, so the rotor can take in or give out power. Speeds **above and below** synchronous. The modern form is the **doubly-fed induction generator (DFIG)** used in most large wind turbines.

("Static" means made of power electronics. The older versions used rotating machines for the same job.)

```example Worked example 7: what slip-power recovery saves
A slip-ring motor delivers $\given{45\ \text{kW}}$ at slip $\given{0.25}$. Find the slip power. Compare the efficiency of the rotor circuit with resistance control and with ideal slip-power recovery (friction and stator losses ignored).
:::given $P_0 = 45$ kW, $s = 0.25$
:::find $P_{slip}$; efficiency both ways
:::idea The slip share of the power is not lost by nature. Bring it out over the rings and send it back to the line.
:::step $\fx{P_g = P_0 / (1 - s)}$
$45 \div 0.75 = 60$ kW
:::step $\fx{P_{slip} = sP_g}$
$0.25 \times 60 = 15$ kW
:::step Check with $\fx{s/(1-s) \times P_0}$
$(0.25 \div 0.75) \times 45 = 15$ kW
:::step Resistance control: 15 kW burnt, efficiency $= 45 \div 60$
$0.75$
:::step Recovery: 15 kW returned, net drawn $= 60 - 15$
$45$ kW, efficiency $45 \div 45 = 1.0$ (ideal)
:::answer $\ans{P_{slip} = 15\ \text{kW}}$; resistance control 75 %, recovery close to 100 % (less the converter's own small losses). Sense check: the loss share with resistors equals the slip, 25 % ✓.
:::more **Collecting the rain that runs off the roof** instead of letting it wet the wall.

**Wrong turns**
- 0.25 · 45 = 11.25.
- 45 · 1.25.
- 25% saved: seen from the output 33% less input: 60 → 45.

**Money:** 15 kW, 4000 h, ₹7: 4.2 lakh rupees a year ✓: pays the converter in one or two years.

**Names:** Kramer drive (slip power back to the shaft or line), Scherbius (both directions: also above synchronous speed) ✓ matching question.

**Rating of the converter:** only the slip share: 25% of the machine: this is why wind turbines with DFIG use a converter of 30% ✓.

**dc link voltage:** 1.35 · s · E₂ = 1.35 V cos α (inverter): speed set by the firing angle: s = |cos α| at equal voltages ✓ power electronics link.

**Weakness:** poor pf (inverter takes VARs), rings and brushes.

**Real efficiency** around 90%.
:::remember **P_slip = s/(1 − s) · P_m.**
```

## 5. Pole changing
<!-- gate: skip -->

$N_s = 120f/P$: double the poles and the field turns at half the speed. Pole changing reconnects the stator winding to give a different number of poles.

How can one winding give two pole numbers? Look at one phase made of two coil groups. If the two groups carry current in **opposite** directions, one makes a north pole and the other a south pole. If we reverse the current in one group so that both make **north** poles, the flux of the two north poles must return somewhere. It comes back through the iron between them, and **south poles appear in the gaps**. These are called **consequent poles**. Now there are twice as many poles.

![Consequent-pole connection: reversing half the coils doubles the number of poles](fig:em7-pole-change)

This works only for **cage** motors. A cage rotor has no fixed pole number: its bars simply carry whatever current pattern the stator field induces, like a crowd that falls into step with any marching band. A wound rotor has its own fixed pole number, so it would need reconnecting too.

```remember
- **Consequent-pole** method: one winding, reconnected, gives speeds in the ratio **2 : 1** (for example 1500 and 750 rpm).
- **Two separate windings** give other ratios (for example 1500 and 1000 rpm).
- The speed changes in **steps**, not smoothly. Used in machine tools, lifts and two-speed fans.
- **Cage motors only.**
```

```example Worked example 8: speeds of a multi-speed motor
A $\given{50\ \text{Hz}}$ cage motor has two stator windings: winding A is a consequent-pole winding for $\given{4}$ or $\given{8}$ poles, winding B is a $\given{6}$-pole winding. Find the synchronous speeds available.
:::given $f = 50$ Hz; pole numbers 4, 8 and 6
:::find the synchronous speeds
:::idea Join the coils another way and one winding makes twice as many poles.
:::step $\fx{120f}$
$120 \times 50 = 6000$
:::step 4 poles: $6000 \div 4$
$1500$ rpm
:::step 8 poles: $6000 \div 8$
$750$ rpm
:::step 6 poles: $6000 \div 6$
$1000$ rpm
:::answer $\ans{1500,\ 1000\ \text{and}\ 750\ \text{rpm}}$: a three-speed motor. Sense check: the consequent-pole pair 1500 and 750 is in the ratio 2 : 1 ✓.
:::more **A wardrobe with three jackets:** nothing in between.

**Wrong turns**
- 4 speeds.
- 12 poles (4 + 8).
- 1500 and 3000.

**How does one winding make 4 and 8 poles?** Current in half of the coils reversed: all made poles equal (all N), and the "consequent" S poles appear between them ✓: twice as many.

**Always 2 : 1** for one winding (Dahlander). Newer: PAM winding: 4 and 6 from one.

**Only cage rotors** follow by themselves: a wound rotor would have to be changed as well ✓ MCQ.

**Torque choices:** series-star/parallel-star: constant torque; or constant power: by connection.

**Used in** lifts (fast and slow for stopping), lathes, cooling tower fans.

**Actual speeds** with 4% slip: 1440, 960, 720.

**Compared with an inverter:** cheaper, robust, but steps.
:::remember **Pole changing: speeds in steps.**
```

## 6. Cascade (concatenation)
<!-- gate: skip -->

Two wound-rotor motors on one shaft. The stator of motor 1 is on the supply. The rotor output of motor 1, taken out through its slip rings, feeds the stator of motor 2. Let motor 1 have $P_1$ poles, motor 2 have $P_2$ poles, and $s_1$ be the slip of motor 1.

![Cascade: rotor 1 feeds stator 2; both rotors share one shaft](fig:em7-cascade)

Let us find the speed (cumulative connection: both fields turn the same way), at no load.

1. **Motor 1.** Its rotor frequency is $s_1f$. The shaft turns at $N = \dfrac{120f}{P_1}(1 - s_1)$.
2. **Motor 2.** Its stator is fed at frequency $s_1f$, so its field turns at $\dfrac{120\,s_1f}{P_2}$. At no load motor 2 runs at almost exactly its own field speed: $N = \dfrac{120\,s_1f}{P_2}$.
3. **Same shaft, same speed.** Set the two equal and cancel $120f$:
$$\frac{1 - s_1}{P_1} = \frac{s_1}{P_2} \;\Rightarrow\; P_2(1 - s_1) = P_1s_1 \;\Rightarrow\; s_1 = \frac{P_2}{P_1 + P_2}$$
4. **Put back into step 2:**
$$N = \frac{120f}{P_2}\cdot\frac{P_2}{P_1 + P_2} = \frac{120f}{P_1 + P_2}$$

The set runs as if it were one motor with $P_1 + P_2$ poles. If the phase sequence to motor 2 is reversed (differential connection), its field turns against motor 1's, and the same steps give $120f/(P_1 - P_2)$. Each motor can also run alone.

```formula
Possible speeds:
$$\frac{120f}{P_1},\quad \frac{120f}{P_2},\quad \frac{120f}{P_1 + P_2}\ \text{(cumulative)},\quad \frac{120f}{P_1 - P_2}\ \text{(differential)}$$
```

```example Worked example 9: cascade speeds
Two motors with $\given{6}$ and $\given{4}$ poles are connected in cascade on a $\given{50\ \text{Hz}}$ supply. Find the possible synchronous speeds.
:::given $P_1 = 6$, $P_2 = 4$, $f = 50$ Hz
:::find the four speeds
:::idea One motor's rotor feeds the other. Working together they count as one motor with all the poles; against each other with the difference.
:::step First motor alone: $6000 \div 6$
$1000$ rpm
:::step Second motor alone: $6000 \div 4$
$1500$ rpm
:::step Cumulative: $6000 \div (6 + 4)$
$600$ rpm
:::step Differential: $6000 \div (6 - 4)$
$3000$ rpm
:::step Check the cumulative case: $\fx{s_1 = P_2/(P_1 + P_2)}$
$4 \div 10 = 0.4$; motor 1 gives $1000 \times 0.6 = 600$ rpm
:::answer $\ans{1000,\ 1500,\ 600,\ 3000\ \text{rpm}}$. Sense check: motor 2's field turns at $120 \times 0.4 \times 50 \div 4 = 600$ rpm, the same as the shaft ✓.
:::more **Two horses before one cart,** one pulling through the other.

**Wrong turns**
- 6000/24.
- Differential 6000/2 = 3000 believed to start by itself: it does not: no starting torque ✓.
- Slip 0.4 taken for both.

**Power sharing (cumulative):** motor 1 gives (1 − s₁) = 60% directly; 40% goes over its rotor to motor 2 ✓ in the ratio P₁ : P₂ = 6 : 4.

**Rotor frequency of motor 1:** 20 Hz ✓.

**Proof:** shaft: N = 1000(1 − s₁) and N = 120 · 50 s₁/4 = 1500s₁: s₁ = 0.4 ✓.

**History:** Italian three-phase railways around 1900; today only exam. But the thought lives on: brushless doubly fed machines.

**With P₁ = P₂:** cumulative half speed; differential impossible (0) ✓.

**Exam order of answers:** 600, 1000, 1500, 3000.
:::remember **120f/(P₁ ± P₂).**
```

Cascade is mostly of historical and exam interest now: the set is costly, and its efficiency is only fair.

## Summary

```remember
| Method | Changes | Smooth? | Efficiency | Motor |
|---|---|---|---|---|
| V/f (VFD) | $f$ | yes | **high** | cage |
| Stator voltage | $s$ | yes | low | cage (fans, pumps) |
| Rotor resistance | $s$ | yes | low (rotor loss $sP_g$) | slip-ring |
| Slip-power recovery | $s$ | yes | high | slip-ring |
| Pole changing | $P$ | steps | high | cage |
| Cascade | $P$ (effectively) | steps | fair | two slip-ring motors |
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $N = \dfrac{120f}{P}(1 - s)$: change $f$, $P$ or $s$.
- $\phi \propto V/f$. Keep $V/f$ constant below base speed → **constant torque**; $T_{max}$ the same at every frequency.
- With $V/f$ constant, the same load torque needs the **same slip speed** $(N_s - N)$ in rpm.
- Above base speed, $V$ fixed → flux falls as $1/f$ → **constant power** (field weakening); usable torque $\propto 1/f$, $T_{max} \propto 1/f^2$.
- Voltage boost at low frequency, because of the $I_1R_1$ drop; without it the flux **falls** at low frequency.
- Stator voltage control: $T \propto V^2$, $s \propto 1/V^2$; narrow range; only for fans and pumps; high rotor loss.
- Rotor resistance: same torque at the same $R_2/s$, so $s \propto R_2$; wastes $sP_g$.
- Slip power $= sP_g = \dfrac{s}{1-s}P_0$; recovery feeds it back (Kramer: below $N_s$; Scherbius: both sides).
- Pole changing: cage motors only; consequent pole gives 2 : 1.
- Cascade: $120f/(P_1 + P_2)$ and $120f/(P_1 - P_2)$.
```

**Typical GATE-style question:** *"For constant torque operation of an induction motor below base speed, the supply voltage should be varied…"* The answer is **in proportion to the frequency**, so that $V/f$ stays constant.
