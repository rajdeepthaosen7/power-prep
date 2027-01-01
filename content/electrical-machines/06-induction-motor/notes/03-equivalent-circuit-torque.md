## A transformer whose secondary spins

Look at an induction motor at standstill. The stator is a primary winding. The rotor is a secondary winding, **short-circuited** (the end rings of a cage, or the shorted slip rings). Flux links both through the iron. That is a transformer with a shorted secondary, and that is exactly why a motor started direct on line draws 5 to 7 times its full-load current.

Now let the rotor spin. From lesson 2, the only new thing is slip $s$: the rotor emf becomes $sE_2$, the rotor reactance becomes $sX_2$, and the resistance $R_2$ stays the same. ($E_2$ = rotor emf per phase at standstill, V; $X_2$ = rotor leakage reactance per phase at standstill, Ω; $R_2$ = rotor resistance per phase, Ω.) So the rotor current is

$$I_2 = \frac{sE_2}{\sqrt{R_2^2 + (sX_2)^2}}$$

This lesson turns that one line into a full circuit of the motor, finds the circuit values from two simple tests, and then gets the torque, the maximum torque and the starting current out of the circuit, each step derived.

### The trick: divide by $s$

The rotor circuit above runs at the low frequency $sf$, while the stator runs at $f$. Two circuits at different frequencies cannot be joined into one circuit diagram. So we use a small algebra trick. Divide the top and the bottom of the fraction by $s$ (this changes nothing, like multiplying by $s/s = 1$):

$$I_2 = \frac{sE_2/s}{\sqrt{R_2^2 + (sX_2)^2}\,/\,s} = \frac{E_2}{\sqrt{(R_2/s)^2 + X_2^2}}$$

Read the new form as a circuit: an emf $E_2$ (the **standstill** value, at the supply frequency $f$), driving current through the **standstill** reactance $X_2$ and a resistance $R_2/s$. The current is exactly the same $I_2$, in size and in phase angle. Something magical has happened: the rotor now looks like a **stationary** circuit at the supply frequency, and all the effect of the motion has gone into one resistance, $R_2/s$, that changes with speed.

![From the real rotor to an equivalent stationary circuit: divide by s, then split R2/s into two parts](fig:em6-rotor-divide-s)

### Split $R_2/s$ into two parts

$R_2/s$ is bigger than the real rotor resistance $R_2$ (for example 25 times bigger at $s = 0.04$). Where does the extra come from? Write it as the real resistance plus the rest:

$$\frac{R_2}{s} = R_2 + \left(\frac{R_2}{s} - R_2\right) = R_2 + R_2\,\frac{1 - s}{s}$$

The power going into $R_2$ is the real rotor copper loss. The power going into the extra part $R_2(1-s)/s$ cannot be heat, because no such resistor exists in the rotor. It is the power that leaves as **mechanical** work. So $R_2(1-s)/s$ is a fake resistance that **stands for the mechanical load**, just as a load resistor on a transformer secondary stands for whatever the transformer feeds.

## The equivalent circuit (per phase, referred to the stator)

As with a transformer, we bring the rotor values over to the stator side using the turns ratio, so that the whole motor fits in one circuit. If $a$ is the effective turns ratio (stator turns ÷ rotor turns), then $E_2' = aE_2$ (which equals the stator induced emf $E_1$), $I_2' = I_2/a$, $R_2' = a^2R_2$ and $X_2' = a^2X_2$. A prime (′) on a symbol means "referred to the stator". For a cage rotor we never know the turns, so we simply work with referred values from the start: they come straight out of the tests below.

The stator side is just like a transformer primary:
- $R_1$, $X_1$: stator resistance and stator **leakage** reactance per phase (leakage flux links only the stator winding).
- A **magnetising branch** across the middle: $X_m$ (magnetising reactance, which draws the current that builds the flux) in parallel with $R_c$ (which stands for the iron loss).

![Per-phase equivalent circuit of the induction motor](fig:em6-equiv-circuit)

```formula
Series stator impedance $R_1 + jX_1$, a shunt magnetising branch ($R_c \parallel jX_m$), then the rotor: $jX_2'$ and $R_2'/s$.

Split the rotor resistance into two parts:
$$\frac{R_2'}{s} = R_2' + R_2'\,\frac{1 - s}{s}$$
- $R_2'$ = the real rotor resistance → **rotor copper loss**.
- $R_2'\dfrac{1-s}{s}$ = a fake resistance that stands for the **mechanical load**.

$$P_g = 3I_2'^2\frac{R_2'}{s}, \qquad P_{cu2} = 3I_2'^2R_2', \qquad P_m = 3I_2'^2R_2'\frac{1-s}{s}$$
```

The 3 is there because the circuit is for one phase, and the motor has three identical phases.

Check the ratio: $P_g : P_{cu2} : P_m = \frac1s : 1 : \frac{1-s}{s}$. Multiply every term by $s$: $1 : s : (1 - s)$. This is the same result we got in lesson 2 from the "slipping clutch" (same torque, two speeds). Two completely different routes give the same answer, so we can trust it.

```example Worked example 1: the load resistance
A motor has $\given{R_2' = 0.5\ \Omega}$ per phase and runs at slip $\given{0.04}$. Find the resistance that represents the load, and the share of the air-gap power lost in the rotor copper.
:::given $R_2' = 0.5\ \Omega$, $s = 0.04$
:::find $\find{R_2'(1-s)/s}$ and $\find{P_{cu2}/P_g}$
:::idea Pretend the rotor stands still and hang a resistor on it that eats as much as the load.
:::step $1 - s$
$1 - 0.04 = 0.96$
:::step $(1 - s)/s$
$0.96 \div 0.04 = 24$
:::step $R_2'(1 - s)/s$
$0.5\times24 = 12\ \Omega$
:::step Total rotor resistance $R_2'/s$
$0.5 \div 0.04 = 12.5\ \Omega$
:::step Share lost in copper $= R_2' \div (R_2'/s)$
$0.5 \div 12.5 = 0.04$
:::answer $\ans{12\ \Omega;\ 4\ \%}$ of the air-gap power is rotor copper loss, which is just $s$, as expected.
:::more **An actor plays the load:** a resistor that warms up exactly as much as the shaft would work.

**Wrong turns**
- 0.5/0.04 = 12.5 called the load.
- R₂(1 − s) = 0.48.
- 0.5 added twice.

**Check:** 12 + 0.5 = 12.5 ✓.

**At other slips:** s = 1: load resistance 0: short circuit: starting; s = 0.5: 0.5 Ω; s → 0: infinite: open: no load. So the one resistor tells the motor's whole life.

**Negative slip:** −0.04: −13 Ω: a negative resistor gives power: generator ✓.

**Plugging 1.96:** −0.245 Ω: takes shaft power, turns it to heat.

**Watt with 17.4 A:** per phase: 151 W copper, 3633 W load.

**Same as a transformer** with a resistive load: therefore its test methods, its regulation and its phasor diagram carry over. That is the reason for this trick.
:::remember **R₂(1 − s)/s = load, R₂ = copper, together R₂/s.**
```

```remember
- At **no load** $s \to 0$, so $R_2'(1-s)/s \to \infty$: the rotor branch is open, and only the magnetising current flows.
- At **standstill** $s = 1$, so $R_2'(1-s)/s = 0$: the load resistance is a short circuit, like a transformer on short circuit.
- **Magnetising reactance $X_m$** depends on saturation, so it changes when the voltage (flux) changes. Resistances and leakage reactances do not.
- **Leakage flux** links only the stator **or** only the rotor, not both. It shows up as $X_1$ and $X_2$.
- Because of the air gap, the magnetising current is **30 to 50 %** of full-load current (a transformer needs only 2 to 5 %). So the **no-load power factor is very low, about 0.1 to 0.2**. A **larger air gap** means more magnetising current and a **poorer** power factor.
- **Slip** depends on rotor speed, synchronous speed and load torque. It does **not** depend on the core-loss branch.
```

Why does only $X_m$ change with voltage? The magnetising flux runs mostly through **iron**. When you lower the voltage (at the same frequency), the flux falls, the iron is less saturated, its permeability changes, and so the inductance of that path changes. The leakage fluxes run mostly through **air** (across slots and round the end windings), and air never saturates, so $X_1$ and $X_2$ stay put. Resistances depend only on the copper. (This is also why a reduced-voltage test can measure the leakage reactances reliably.)

## Finding the circuit values: two tests

Just as for a transformer, two tests give the circuit values. A DC test (a battery and two meters across one phase) gives the stator resistance $R_1$ directly.

### No-load test

Run the motor at rated voltage and frequency with **nothing on the shaft**. Measure the line voltage, the current $I_0$ and the input power $P_0$ (two wattmeters).

What does the input cover? With no load the slip is tiny, so $R_2'/s$ is huge and almost no rotor current flows: the rotor branch is practically open. The input power therefore covers only:
- **core loss** (in $R_c$),
- **friction and windage** (the rotor must still be kept spinning at nearly $N_s$),
- a small **stator copper loss** $3I_0^2R_1$.

The current is mostly the magnetising current, so this test gives the **magnetising branch**.

**Separating friction and windage from core loss.** Repeat the test at lower and lower voltages and plot $P_0$ against $V$. As $V$ falls:
- core loss falls fast (the flux is proportional to $V$, and core loss rises roughly as flux squared, so as $V^2$);
- friction and windage hardly change, because the speed stays close to $N_s$.

So extend (extrapolate) the curve down to $V = 0$. There the core loss would be zero, and what is left on the power axis is the **friction and windage loss**.

![No-load test: input power against voltage, extended to zero voltage, gives the friction and windage loss](fig:em6-noload-plot)

(Plotting $P_0$ against $V^2$ gives a straight line, which is easier to extend; the idea is the same.)

### Blocked-rotor test

Lock the rotor so it cannot turn ($s = 1$). Apply a **reduced** voltage, raised slowly until **rated current** flows. (At full voltage a locked motor would draw 5 to 7 times its rated current.) Measure the voltage $V_{sc}$, current $I_{sc}$ and power $P_{sc}$.

At $s = 1$ the load resistance $R_2'(1-s)/s$ is zero, so the rotor branch is a short circuit through $R_2'$ and $X_2'$. The voltage is low, so the magnetising branch takes almost nothing and is ignored. What is left is one series impedance: $(R_1 + R_2') + j(X_1 + X_2')$. This is exactly the transformer short-circuit test.

Per phase (star):
$$Z = \frac{V_{sc,ph}}{I_{sc}}, \qquad R_1 + R_2' = \frac{P_{sc}}{3I_{sc}^2}, \qquad X_1 + X_2' = \sqrt{Z^2 - (R_1 + R_2')^2}$$

Subtract the DC-measured $R_1$ to get $R_2'$. The test cannot split $X_1 + X_2'$, so for an ordinary motor we take $X_1 = X_2'$ (half each).

```definition
- **No-load test** (rated voltage, shaft free): the input covers core loss, friction and windage, and a small stator copper loss. It gives the **magnetising branch** ($R_c$, $X_m$). Plot input power against voltage and extend the curve to **zero voltage**: what is left there is the **friction and windage loss**, because core loss vanishes when $V = 0$.
- **Blocked-rotor test** (rotor locked, reduced voltage, rated current): like the transformer short-circuit test. It gives $R_1 + R_2'$ and $X_1 + X_2'$.
```

```example Worked example 2: no-load test
A $\given{400\ \text{V}}$, 50 Hz, 4-pole, star-connected motor takes $\given{6\ \text{A}}$ and $\given{600\ \text{W}}$ at no load and rated voltage. Its stator resistance is $\given{R_1 = 0.5\ \Omega}$ per phase, and the extended curve gave friction and windage of $\given{150\ \text{W}}$. Find the core loss, the no-load power factor and the magnetising reactance.
:::given $V_L = 400$ V, $I_0 = 6$ A, $P_0 = 600$ W, $R_1 = 0.5\ \Omega$, F and W $= 150$ W
:::find core loss, $\find{\cos\phi_0}$, $\find{X_m}$
:::idea Empty, the motor only needs watts for iron, friction and a little copper. Take off what is known.
:::step Stator copper loss $= 3I_0^2R_1 = 3\times36\times0.5$
$54$ W
:::step Core loss $= 600 - 54 - 150$
$396$ W
:::step $\cos\phi_0 = P_0/(\sqrt3V_LI_0)$. Bottom: $1.732\times400\times6$
$4157$
:::step Divide
$600 \div 4157 = 0.144$
:::step $\sin\phi_0 = \sqrt{1 - 0.144^2}$
$\sqrt{1 - 0.0208} = 0.990$
:::step Magnetising current $I_m = I_0\sin\phi_0$
$6\times0.990 = 5.94$ A
:::step Phase voltage $= 400\div1.732$
$230.9$ V
:::step $X_m = V_{ph}/I_m$
$230.9 \div 5.94 = 38.9\ \Omega$
:::answer $\ans{396\ \text{W};\ 0.144\ \text{lagging};\ 38.9\ \Omega}$. Sense check: a no-load pf of about 0.1 to 0.2 is exactly what the air gap leads us to expect.
:::more **A car on the stand with running engine:** what it drinks, it drinks for itself.

**Wrong turns**
- V/√3 forgotten in X_m.
- 36 · 0.5 = 18 W: for one phase.
- Friction left inside "core loss": 546 W.
- pf cosine used for X_m: need the across part.

**Finished:** I_m = 6 · 0.99 = 5.94 A: X_m = 230.9/5.94 = 38.9 Ω.

**How is friction separated?** Lower the voltage step by step, plot P against V², draw the line back to V = 0: what is left there is friction ✓.

**Compare with a transformer:** 6 A of 20 A = 30%; transformer 3%: the gap.

**The pf of 0.144** is why empty running motors are bad for the factory's bill.

**Rotor copper at no load:** none (s ≈ 0).

**More exact:** voltage behind X₁: X_m = 38.9 − 1.35 = 37.5: books differ; GATE usually says which.
:::remember **Core = P₀ − copper − friction.** pf 0.1 to 0.2.
```

```example Worked example 3: blocked-rotor test
The same motor, with the rotor locked, takes rated current $\given{20\ \text{A}}$ and $\given{1200\ \text{W}}$ at $\given{100\ \text{V}}$ (line). Find $R_2'$ and $X_1 + X_2'$.
:::given $V_{sc} = 100$ V (line), $I_{sc} = 20$ A, $P_{sc} = 1200$ W, star, $R_1 = 0.5\ \Omega$
:::find $\find{R_2'}$ and $\find{X_1 + X_2'}$
:::idea Locked, it is like the short-circuit test of a transformer.
:::step Phase voltage $= 100 \div 1.732$
$57.74$ V
:::step $Z = 57.74 \div 20$
$2.887\ \Omega$
:::step $R_1 + R_2' = P_{sc}/(3I_{sc}^2) = 1200 \div (3\times400)$
$1200 \div 1200 = 1.0\ \Omega$
:::step $R_2' = 1.0 - 0.5$
$0.5\ \Omega$
:::step $Z^2 = 2.887^2$
$8.333$
:::step $(X_1 + X_2')^2 = 8.333 - 1.0^2$
$7.333$
:::step $X_1 + X_2' = \sqrt{7.333}$
$2.708\ \Omega$
:::answer $\ans{R_2' = 0.5\ \Omega,\ X_1 + X_2' = 2.708\ \Omega}$ (so $X_1 = X_2' = 1.354\ \Omega$). We use this motor again below.
:::more **Hold the wheel and feel how hard the engine pushes.**

**Wrong turns**
- 100/20 = 5 Ω.
- P/I² = 3 Ω: three phases at once.
- R₂′ = 1 Ω: R₁ not taken off.
- X = Z − R = 1.89.

**In delta** the phase values: V = 100, I = 11.55: Z = 8.66 = 3 × 2.887 ✓: star value is a third: torque and powers are the same if one keeps to one picture.

**What may be neglected?** The magnetising branch (39 Ω beside 1.4) and core loss at 100 V.

**At full voltage:** 80 A = 4 times: example 9 ✓.

**Small trap in practice:** the rotor at 50 Hz shows a higher resistance than at 2 Hz (skin effect in bars): so the test is often made at a lower frequency (15 Hz).

**Split of X:** class A, D and wound: half and half; B: 0.4 : 0.6; C: 0.3 : 0.7.

**Order:** dc test (R₁), no load, blocked rotor: the three together give the whole circuit.
:::remember **R = P/3I², Z = V/I, X by Pythagoras.** Phase voltage!
```

## The torque equation

Torque comes from the air-gap power, as in lesson 2: $T = P_g/\omega_s$, where $\omega_s = 2\pi N_s/60$ is the synchronous speed in rad/s. And from the circuit, $P_g = 3I_2'^2R_2'/s$. So everything depends on finding $I_2'$.

**Step 1: the current.** Move the magnetising branch to the terminals (the **approximate circuit**). This makes very little difference to $I_2'$, and it lets one current flow straight through all the series parts.

![Approximate equivalent circuit: the magnetising branch moved to the supply terminals](fig:em6-approx-circuit)

With $V$ = phase voltage, the series path has resistance $R_1 + R_2'/s$ and reactance $X_1 + X_2'$:

$$I_2' = \frac{V}{\sqrt{(R_1 + R_2'/s)^2 + (X_1 + X_2')^2}}$$

**Step 2: the air-gap power.** Square the current and multiply by $3R_2'/s$:

$$P_g = \frac{3V^2\,(R_2'/s)}{(R_1 + R_2'/s)^2 + (X_1 + X_2')^2}$$

**Step 3: divide by $\omega_s$.**

```formula
$$T = \frac{3}{\omega_s}\cdot\frac{V^2\,(R_2'/s)}{(R_1 + R_2'/s)^2 + (X_1 + X_2')^2}$$
Neglecting the stator impedance, the simpler form with rotor values is
$$\fx{T = \frac{3}{\omega_s}\cdot\frac{sE_2^2R_2}{R_2^2 + (sX_2)^2}}$$
```

Where does the simpler form come from? If $R_1$ and $X_1$ are neglected, the full supply voltage appears across the rotor, so we can work with rotor values directly. The rotor current is $I_2 = sE_2/\sqrt{R_2^2 + (sX_2)^2}$, and $P_g = 3I_2^2R_2/s$:

$$P_g = 3\cdot\frac{s^2E_2^2}{R_2^2 + (sX_2)^2}\cdot\frac{R_2}{s} = \frac{3sE_2^2R_2}{R_2^2 + (sX_2)^2}$$

(one $s$ on top cancels the $s$ underneath). Divide by $\omega_s$ and you have the boxed form. We will use it for the maximum-torque results, because it keeps the algebra short.

```remember
**$T \propto V^2$** at any given slip. If the supply voltage falls by 10 %, the torque at the same slip falls to $0.9^2 = 0.81$, a 19 % drop. This is why a sagging bus voltage can stall big motors.
```

Why $V^2$? The flux is proportional to $V$, so the rotor emf $E_2$ is proportional to $V$. The rotor current is proportional to $E_2$, so also to $V$. Torque is (flux) × (rotor current), so it goes as $V\times V = V^2$. In the formula, it is the $E_2^2$ (or $V^2$) on top.

```example Worked example 4: torque from the circuit
Use the motor of examples 2 and 3: $\given{400\ \text{V}}$ (star, so $V = 230.9$ V per phase), 4-pole, 50 Hz, $\given{R_1 = R_2' = 0.5\ \Omega}$, $\given{X_1 + X_2' = 2.708\ \Omega}$. Find the rotor current and torque at slip $\given{0.04}$.
:::given $V = 230.9$ V, $R_1 = 0.5\ \Omega$, $R_2' = 0.5\ \Omega$, $X_1 + X_2' = 2.708\ \Omega$, $s = 0.04$
:::find $\find{I_2'}$ and $\find{T}$
:::idea One series circuit gives the current. The watts in R₂/s cross the air gap and make torque.
:::step $R_2'/s = 0.5 \div 0.04$
$12.5\ \Omega$
:::step Series resistance $R_1 + R_2'/s$
$0.5 + 12.5 = 13.0\ \Omega$
:::step Resistance squared
$13.0^2 = 169.0$
:::step Reactance squared
$2.708^2 = 7.333$
:::step Impedance $= \sqrt{169.0 + 7.333}$
$\sqrt{176.33} = 13.28\ \Omega$
:::step $I_2' = 230.9 \div 13.28$
$17.39$ A
:::step $P_g = 3I_2'^2(R_2'/s) = 3\times17.39^2\times12.5$
$3\times302.4\times12.5 = 11\,340$ W
:::step $\omega_s = 1500\times2\pi\div60$
$157.08$ rad/s
:::step $T = P_g/\omega_s$
$11\,340 \div 157.08 = 72.2$ N·m
:::answer $\ans{I_2' = 17.4\ \text{A},\ T = 72.2\ \text{N·m}}$. Sense check: mechanical output $= (1 - s)P_g = 0.96\times11.34 = 10.9$ kW, a sensible rating for a motor drawing about 20 A at 400 V.
:::more **One loop, one current, and the watts that cross the air.**

**Wrong turns**
- 400 V used: 30 A.
- P with 0.5 Ω instead of 12.5: only copper.
- 3 forgotten.
- ω = 150.8.

**Compact formula:** T = 3V²(R₂/s)/(ω_s[(R₁ + R₂/s)² + X²]) = 3 · 53,315 · 12.5/(157.08 · 176.33) = 72.2 ✓.

**For small slips roughly:** X and R₁ left out: T ≈ 3V²s/(ω_sR₂) = 81: 13% too high: good as a rough check; shows T ~ s in the working part.

**The line current** also has the magnetising 5.9 A: |17.4∠−11.8° + 5.94∠−90°| = 19.5 A: pf 0.87.

**Efficiency:** in: 11.34 + stator copper 3 · 19.5² · 0.5 = 0.57 + core 0.4 = 12.31; out 10.89 − 0.15 = 10.74: 87% ✓ a normal 10 kW motor.

**The thread** through examples 2 to 9: one machine, all questions.
:::remember **T = 3I²(R₂/s)/ω_s.**
```

## The torque–slip curve

![Torque against speed for an induction motor](fig:em6-torque-slip)

Look at the simple torque equation in two extremes:

- **Small slip** (normal running), $sX_2 \ll R_2$: the bottom is just $R_2^2$, so $T \approx \dfrac{3}{\omega_s}\cdot\dfrac{sE_2^2R_2}{R_2^2} = \dfrac{3}{\omega_s}\cdot\dfrac{sE_2^2}{R_2}$. Torque is almost **proportional to slip**. This is the straight, steep part near $N_s$. Load goes up, the motor slows a little, slip rises, torque rises to match.
- **Large slip** (near standstill), $sX_2 \gg R_2$: the bottom is just $s^2X_2^2$, so $T \approx \dfrac{3}{\omega_s}\cdot\dfrac{sE_2^2R_2}{s^2X_2^2} = \dfrac{3}{\omega_s}\cdot\dfrac{E_2^2R_2}{sX_2^2}$. Torque is about **proportional to $1/s$**: as the motor speeds up from standstill (slip falling), torque rises.

In between, the curve peaks at the **maximum (breakdown, pull-out) torque**.

### Stable and unstable running

![A load torque line cuts the curve at two points: A on the stable side, B on the unstable side](fig:em6-stability)

A constant load torque meets the curve at two points. Which one can the motor really run at?

- **At A** (right of the peak), suppose a small disturbance slows the motor. The motor torque **rises** above the load torque, so the motor speeds back up. If it speeds up a little, the motor torque falls below the load and it slows back. Every push is corrected, like a ball sitting at the bottom of a bowl. **Stable.**
- **At B** (left of the peak), a small slow-down makes the motor torque **fall**, so the load slows it further, and further, until it stalls. A small speed-up makes the torque rise, so it races away towards A. Like a ball balanced on top of a hill. **Unstable.**

So a motor always runs on the part of the curve between $N_s$ and the peak. If the load torque is raised above the peak, there is no stable point left and the motor **stalls** ("breaks down"), which is why the peak is called the breakdown or pull-out torque.

## Maximum torque

### Finding the slip at maximum torque

Write the simple torque equation as $T = K\dfrac{sR_2}{R_2^2 + s^2X_2^2}$, where $K = 3E_2^2/\omega_s$ is a constant for a given supply. We want the slip $s$ that makes $T$ biggest. At a peak the slope is zero, so set $dT/ds = 0$.

Use the quotient rule, $\dfrac{d}{ds}\left(\dfrac{u}{v}\right) = \dfrac{v\,u' - u\,v'}{v^2}$, with
- $u = sR_2$, so $u' = R_2$;
- $v = R_2^2 + s^2X_2^2$, so $v' = 2sX_2^2$.

The slope is zero when the top is zero:

$$(R_2^2 + s^2X_2^2)R_2 - sR_2\cdot2sX_2^2 = 0$$

Divide every term by $R_2$:

$$R_2^2 + s^2X_2^2 - 2s^2X_2^2 = 0 \quad\Rightarrow\quad R_2^2 - s^2X_2^2 = 0 \quad\Rightarrow\quad s^2X_2^2 = R_2^2$$

Take the positive square root (motoring slip is positive):

$$s_m = \frac{R_2}{X_2}$$

**What it means.** At this slip, $s_mX_2 = R_2$: the rotor resistance equals the rotor reactance **at that slip**. The rotor impedance triangle is a 45° triangle. It is the same "matching" idea as the maximum power transfer theorem.

### How big is the maximum torque?

Put $s_m = R_2/X_2$ back in. The bottom becomes $R_2^2 + R_2^2 = 2R_2^2$ (because $s_m^2X_2^2 = R_2^2$). The top becomes $s_mR_2 = R_2^2/X_2$. So

$$T_{max} = K\cdot\frac{R_2^2/X_2}{2R_2^2} = \frac{K}{2X_2} = \frac{3}{\omega_s}\cdot\frac{E_2^2}{2X_2}$$

Look carefully: $R_2$ has **cancelled out**. The maximum torque does not depend on the rotor resistance at all. Changing $R_2$ only changes **where** the peak comes ($s_m = R_2/X_2$), not **how high** it is.

```formula
Maximum torque comes at the slip where the rotor resistance equals the rotor reactance at that slip:
$$R_2 = s_mX_2 \quad\Rightarrow\quad \fx{s_m = \frac{R_2}{X_2}}$$
$$T_{max} = \frac{3}{\omega_s}\cdot\frac{E_2^2}{2X_2}$$
- $T_{max}$ **does not depend on $R_2$**. Only the slip at which it occurs does.
- $T_{max} \propto V^2$ and $T_{max} \propto 1/X_2$.
```

### With the stator impedance included

If $R_1$ and $X_1$ are not neglected, the same question can be answered with the **maximum power transfer theorem**. The air-gap power is the power in the variable resistance $R_2'/s$, fed from $V$ through the fixed impedance $R_1 + j(X_1 + X_2')$. Power into a variable resistance is largest when that resistance equals the **size** of the rest of the impedance:

$$\frac{R_2'}{s_m} = \sqrt{R_1^2 + (X_1 + X_2')^2} \quad\Rightarrow\quad s_m = \frac{R_2'}{\sqrt{R_1^2 + (X_1 + X_2')^2}}$$

Call that size $Z_1$. Putting $R_2'/s = Z_1$ into $P_g$ and using $Z_1^2 = R_1^2 + (X_1 + X_2')^2$, the bottom of $P_g$ becomes $(R_1 + Z_1)^2 + (X_1 + X_2')^2 = 2Z_1^2 + 2R_1Z_1 = 2Z_1(Z_1 + R_1)$, so

$$T_{max} = \frac{3}{\omega_s}\cdot\frac{V^2}{2\left[R_1 + \sqrt{R_1^2 + (X_1 + X_2')^2}\right]}$$

Again $R_2'$ does not appear. Put $R_1 = 0$ and $X_1 = 0$, and both results shrink back to the simple forms above.

```example Worked example 5: maximum torque of the tested motor
For the motor of example 4 ($\given{R_1 = R_2' = 0.5\ \Omega}$, $\given{X_1 + X_2' = 2.708\ \Omega}$, $\given{V = 230.9\ \text{V}}$, $\omega_s = 157.08$ rad/s), find $s_m$ and $T_{max}$ including the stator impedance.
:::given $R_1 = 0.5$, $R_2' = 0.5$, $X = 2.708\ \Omega$, $V = 230.9$ V
:::find $\find{s_m}$, $\find{T_{max}}$
:::idea Torque is highest when the rotor branch matches what stands before it.
:::step $Z_1 = \sqrt{R_1^2 + X^2} = \sqrt{0.25 + 7.333}$
$\sqrt{7.583} = 2.754\ \Omega$
:::step $s_m = R_2'/Z_1$
$0.5 \div 2.754 = 0.182$
:::step $V^2 = 230.9^2$
$53\,315$
:::step Bottom: $2(R_1 + Z_1) = 2\times(0.5 + 2.754)$
$6.508$
:::step $V^2/[2(R_1 + Z_1)]$
$53\,315 \div 6.508 = 8192$
:::step Multiply by 3
$24\,577$ W (this is the largest air-gap power)
:::step Divide by $\omega_s$
$24\,577 \div 157.08 = 156.5$ N·m
:::answer $\ans{s_m = 0.18,\ T_{max} = 156.5\ \text{N·m}}$, about 2.2 times the torque at $s = 0.04$ (72.2 N·m). A breakdown torque of 2 to 2.5 times full-load torque is typical.
:::more **Tuning again:** the best power goes to the load that equals what stands before it.

**Wrong turns**
- s_m = R₂/X₂ with 1.354: 0.37: stator left out.
- T_max formula 3V²/(2ω_sX) = 188: stator resistance ignored: 20% too much.
- R₂ put into T_max.

**Maximum power transfer theorem:** R₂/s = |Z₁| ✓: the same as "resistive load on a complex source": ac-power lesson.

**If R₂ is doubled:** s_m = 0.36, T_max the same 156.5; only the place moves ✓ the most asked fact about this machine.

**Speed at breakdown:** 1500 · 0.818 = 1228 rpm.

**As generator:** T_max = 3V²/(2ω_s(Z₁ − R₁)) = 226: larger: because R₁ changes side.

**Frequency lower with V/f constant:** X shrinks, R₁ stays: T_max falls at low speed: therefore the "voltage boost" in drives.

**V²:** at 90% voltage: 127 N·m.
:::remember **s_m = R₂/√(R₁² + X²). T_max does not contain R₂.**
```

### Why slip-ring motors exist

![Adding rotor resistance moves the peak towards standstill but does not change its height](fig:em6-r2-family)

This picture is the reason slip-ring motors exist. Add resistance to the rotor and the peak slides towards standstill without getting any lower. Make $R_2 + R_{ext} = X_2$ and $s_m = 1$: the motor **starts with its maximum torque**. At the same time the larger rotor resistance limits the starting current. Once the motor is up to speed, the external resistance is cut out, so it runs with small slip and good efficiency.

### Torque as a fraction of the maximum

Divide the torque at any slip by the maximum torque. Using $T = K\dfrac{sR_2}{R_2^2 + s^2X_2^2}$ and $T_{max} = \dfrac{K}{2X_2}$:

$$\frac{T}{T_{max}} = \frac{sR_2}{R_2^2 + s^2X_2^2}\times2X_2 = \frac{2sR_2X_2}{R_2^2 + s^2X_2^2}$$

Now divide the top and the bottom by $X_2^2$, and write $R_2/X_2 = s_m$:

$$\frac{T}{T_{max}} = \frac{2s\,(R_2/X_2)}{(R_2/X_2)^2 + s^2} = \frac{2ss_m}{s^2 + s_m^2}$$

At starting, $s = 1$:

$$\frac{T_{st}}{T_{max}} = \frac{2s_m}{1 + s_m^2}$$

```formula
Two ratios worth knowing ($s_m = R_2/X_2$):
$$\frac{T}{T_{max}} = \frac{2ss_m}{s^2 + s_m^2}, \qquad \frac{T_{start}}{T_{max}} = \frac{2s_m}{1 + s_m^2}$$
```

These need no voltages or constants at all, only slips. That makes them favourites for quick 1-mark and 2-mark numericals.

```example Worked example 6: starting torque from breakdown torque
A rotor has $\given{R_2 = 0.1\ \Omega}$ and $\given{X_2 = 0.5\ \Omega}$ per phase at standstill. Find the slip at maximum torque and the ratio $T_{start}/T_{max}$.
:::given $R_2 = 0.1\ \Omega$, $X_2 = 0.5\ \Omega$
:::find $\find{s_m}$ and $\find{T_{st}/T_{max}}$
:::idea The whole curve hangs on one number, s_m. At start put s = 1.
:::step $\fx{s_m = R_2/X_2}$
$0.1 \div 0.5 = 0.2$
:::step $\fx{T_{st}/T_{max} = 2s_m/(1 + s_m^2)}$. Top: $2 \times 0.2$
$0.4$
:::step Bottom: $1 + 0.2^2$
$1.04$
:::step Divide
$0.4 \div 1.04 = 0.385$
:::answer $\ans{s_m = 0.2;\ T_{st} = 38.5\ \%\ \text{of}\ T_{max}}$. For maximum torque at start, make the rotor resistance equal $X_2 = 0.5\ \Omega$: add $0.4\ \Omega$ externally (slip-ring motor only).
:::more **One number, the whole curve:** as a face can be drawn from a few lines.

**Wrong turns**
- T_st/T_max = s_m = 0.2.
- 2 · 0.2/(1 + 0.2).
- Added resistance 0.5: total, not extra: extra 0.4 ✓.

**From the ratio back to s_m:** T_st = ½T_max: s_m² − 4s_m + 1 = 0: 0.268: a frequent exam question ("the smaller root").

**Table**

| s_m | T_st/T_max |
|---|---|
| 0.1 | 0.198 |
| 0.2 | 0.385 |
| 0.5 | 0.8 |
| 1 | 1 |
| 2 | 0.8 |

So too much rotor resistance makes it worse again ✓.

**When is it valid?** Stator impedance neglected. With it: factor from the full formula.

**Lift and crane motors:** started with s_m = 1: full pull from the first moment, resistances cut out step by step.
:::remember **T_st/T_max = 2s_m/(1 + s_m²).**
```

```example Worked example 7: full-load torque as a fraction of maximum torque
The same motor ($\given{s_m = 0.2}$) runs at full load with slip $\given{0.05}$. What fraction of the maximum torque is the full-load torque?
:::given $s_m = 0.2$, $s = 0.05$
:::find $\find{T_{fl}/T_{max}}$
:::idea The same curve at the slip of full load.
:::step $\fx{T/T_{max} = 2ss_m/(s^2 + s_m^2)}$. Top: $2 \times 0.05 \times 0.2$
$0.02$
:::step Bottom: $0.05^2 + 0.2^2$
$0.0025 + 0.04 = 0.0425$
:::step Divide
$0.02 \div 0.0425 = 0.47$
:::answer $\ans{T_{fl} = 0.47\,T_{max}}$, so the motor can take a sudden overload of about twice full-load torque before it stalls.
:::more **A rope that can carry double:** the reserve before it breaks.

**Wrong turns**
- 0.05/0.2 = 0.25: the straight line drawn to the top: too steep? No: the line at the origin has the slope 2/s_m: gives 0.5 ✓ a quick estimate.
- T_max/T_fl = 0.47.

**Second way:** s/s_m = ¼: 2/(¼ + 4) = 0.47 ✓.

**Overload capacity:** 2.1. Standards ask for at least 1.6.

**The other slip with the same torque:** s = s_m²/s = 0.8: on the unstable side: 200 rpm (for N_s = 1000): the motor could balance there, but not stay.

**Starting torque in full-load units:** 0.385/0.47 = 0.82: not enough to start at full load: needs more rotor resistance or a double cage.

**With voltage 80%:** T_max 0.64: still above 0.47: it survives; slip rises to about 0.09: more current, hotter.
:::remember **T/T_max = 2/(s/s_m + s_m/s).**
```

```example Worked example 8: effect of a voltage dip
A motor gives a maximum torque of $\given{250\ \text{N·m}}$ at rated voltage. The supply voltage falls by $\given{20\ \%}$. Find the new maximum torque and say what happens to the slip at maximum torque.
:::given $T_{max} = 250$ N·m, $V \to 0.8V$
:::find new $\find{T_{max}}$
:::idea Lower voltage means less flux **and** less rotor current. So the torque falls with the square.
:::step $\fx{T_{max} \propto V^2}$
$0.8^2 = 0.64$
:::step New maximum torque
$0.64 \times 250 = 160$ N·m
:::step $s_m = R_2/X_2$ has no $V$ in it
unchanged
:::answer $\ans{160\ \text{N·m}}$; the slip at maximum torque stays the same.
:::more **A swimmer in thinner water:** less grip and less push at once.

**Wrong turns**
- 200 N·m: V instead of V².
- 50 or 0.04 · 250.
- s_m smaller.

**What does the load say?** If full load is 120 N·m: margin was 2.08, now 1.33. At a dip to 69% (0.48): stall. So: V_min = √(120/250) = 0.69: a favourite follow-up.

**Slip under the same load:** in the straight part s ∝ 1/V²: 0.04 → 0.0625; rotor current 1/V: +25%; rotor copper +56%: motors burn at **low** voltage, not only at high.

**With frequency down too (V/f constant):** T_max stays.

**Star instead of delta:** V/√3: torque a third ✓ the same rule.

**In the grid:** at a dip all motors slow down, then draw more current together to recover: the voltage stays down: "voltage collapse" in summers with many air conditioners.
:::remember **T ∝ V²; s_m unchanged.**
```

```watchout
- $T_{max}$ is **independent of $R_2$**, but $s_m$ is **proportional to $R_2$**. Doubling $R_2$ doubles $s_m$ and leaves $T_{max}$ alone.
- $T_{max}$ goes as $1/X_2$, not $1/R_2$. A motor with high leakage reactance has a lower breakdown torque.
- The full-load point is **not** the maximum-torque point. A motor runs at full load well to the right of the peak.
```

## Starting current

At start, $s = 1$, so the load resistance $R_2'(1-s)/s$ is zero. In the approximate circuit, the current through the series path is then limited only by the motor's own small leakage impedance:

```formula
$$I_{start} = \frac{V}{\sqrt{(R_1 + R_2')^2 + (X_1 + X_2')^2}}$$
($V$ = phase voltage.) About **5 to 7 times** full-load current for a cage motor at full voltage, at a poor power factor. The starting torque is $T_{st} = \dfrac{3}{\omega_s}\cdot I_{start}^2R_2'$.
```

(The magnetising current is ignored here; it is small beside this large current.) Since $I_{start} \propto V$ and $T_{st} \propto I_{start}^2 \propto V^2$, any starter that lowers the voltage cuts the starting current, but cuts the starting torque even more. Chapter 7 works this out for star-delta and autotransformer starters.

```example Worked example 9: starting current and torque of the tested motor
For the same motor ($\given{V = 230.9\ \text{V}}$, $\given{R_1 + R_2' = 1.0\ \Omega}$, $\given{X_1 + X_2' = 2.708\ \Omega}$, $\given{R_2' = 0.5\ \Omega}$), find the starting current and starting torque at full voltage.
:::given $V = 230.9$ V, $R_1 + R_2' = 1.0\ \Omega$, $X = 2.708\ \Omega$
:::find $\find{I_{st}}$, $\find{T_{st}}$
:::idea At s = 1 the motor is only its impedance: much current, little torque.
:::step Impedance squared $= 1.0^2 + 2.708^2$
$1 + 7.333 = 8.333$
:::step Impedance $= \sqrt{8.333}$
$2.887\ \Omega$
:::step $I_{st} = 230.9 \div 2.887$
$80.0$ A
:::step $I_{st}^2R_2' = 80^2\times0.5$
$6400\times0.5 = 3200$ W
:::step Times 3 (three phases)
$9600$ W
:::step $T_{st} = 9600 \div 157.08$
$61.1$ N·m
:::answer $\ans{I_{st} = 80\ \text{A},\ T_{st} = 61.1\ \text{N·m}}$. Compared with example 4, the motor takes $80/17.4 = 4.6$ times the running current but gives less torque (61 against 72 N·m): most of the starting current is lagging and does little useful work.
:::more **A shout without result:** 80 A for less push than at full speed.

**Wrong turns**
- T with s = 0.04.
- (R₁ + R₂) in the torque: 122.
- 400 V: 139 A.

**Compare with T_max:** 61.1/156.5 = 0.39; short formula with s_m = 0.182: 2 · 0.182/(1.033) = 0.352: a little off since R₁ is there.

**Ways to start it**

| way | line current | torque |
|---|---|---|
| direct | 80 A | 61 |
| star-delta (delta motor) | ⅓ | ⅓ |
| autotransformer 70% | 49% | 49% |
| stator resistor to 70% | 70% | 49% |

So the autotransformer is better than the resistor: current falls with the square, too ✓.

**With slip rings:** 2.25 Ω added: torque at the maximum (156), current down to 55 A.

**pf at start:** 1/2.887 = 0.35.

**Duration matters:** a fan with great inertia: 10 s of 80 A: fuse and relay must bear it.
:::remember **Start: I = V/Z, T = 3I²R₂/ω_s.**
```

## Double-cage and deep-bar rotors
<!-- gate: skip -->

A cage motor has a dilemma. It wants **high rotor resistance at start** (more starting torque, less starting current) but **low resistance when running** (small slip, little rotor loss, good efficiency). A cage rotor has no slip rings, so we cannot add and remove resistance. The double cage solves this with physics alone: it uses the fact that the rotor frequency is 50 Hz at start but only 1 to 2 Hz when running.

![A double-cage rotor slot and its torque curves](fig:em6-double-cage)

Why does the inner cage have a high reactance? Its bars sit deep in the iron, under a narrow slit. Leakage flux can circle round them almost entirely through **iron**, which is an easy path, so a lot of leakage flux links them: high leakage inductance. The outer bars sit right at the surface; any leakage flux round them must cross the slot opening and the air gap, a hard path, so little links them: low leakage inductance. Then the rotor frequency decides how much that inductance matters ($X = 2\pi f_rL$).

```definition
**Double-cage rotor:** two cages in the same slots.
- **Outer cage:** thin bars of high-resistivity material near the surface → **high R, low X**.
- **Inner cage:** thick copper bars deep in the iron, under a narrow slit → **low R, high X** (lots of leakage flux).

**At starting** ($f_r = 50$ Hz), the inner cage's reactance is large, so the current is pushed into the **outer** cage. High resistance → **high starting torque**.
**At running** ($f_r$ = 1 to 2 Hz), reactance hardly matters, so the current flows in the **inner** low-resistance cage → **good efficiency, small slip**.
```

The torque curve of a double-cage motor is roughly the sum of two curves: the outer cage's (peak near standstill, like a high-resistance rotor) and the inner cage's (peak near $N_s$, like a low-resistance rotor). The result is a high, fairly flat torque over the whole speed range.

A **deep-bar** rotor does the same job with one tall, narrow bar. Picture the bar as a stack of thin horizontal layers. The bottom layers are ringed by more leakage flux than the top layers (the flux crossing the slot above a layer links everything below it), so they have more reactance. At 50 Hz this reactance matters, and the current crowds into the **top** of the bar. This is the **skin effect**. Using only part of the bar's area means a higher resistance. At 1 to 2 Hz the reactance hardly matters, so the current spreads over the whole bar: low resistance.

![Deep-bar rotor: at start the current crowds to the top of the bar, when running it spreads evenly](fig:em6-deep-bar)

## The circle diagram, in brief
<!-- gate: skip -->

One more way to see the whole motor at a glance. In the approximate circuit the rotor current is $I_2' = V/(R + jX)$, where $X = X_1 + X_2'$ is fixed and $R = R_1 + R_2'/s$ changes with slip. If $\phi$ is the angle by which $I_2'$ lags $V$, then $\sin\phi = X/\sqrt{R^2 + X^2}$, so

$$|I_2'| = \frac{V}{\sqrt{R^2 + X^2}} = \frac{V}{X}\sin\phi$$

A length that equals (a fixed diameter) × $\sin\phi$ traces a **circle** through the origin: a semicircle of diameter $V/X$, drawn 90° behind $V$. As the slip goes from 0 to 1, the tip of the current phasor slides round this semicircle. Add the no-load current $I_0$ and the stator current traces the same circle shifted by $I_0$. Drawn to scale from the no-load and blocked-rotor test results, this **circle diagram** gives the current, power factor, output, torque and efficiency at any load with a ruler. GATE asks it only rarely; knowing why it is a circle is usually enough.

## How the exam asks it

```remember
**One-liners that keep coming:**
- Rotor at slip $s$ = a stationary circuit with $E_2$, $X_2$ and $R_2/s$.
- Load resistance in the equivalent circuit: $R_2'(1 - s)/s$.
- $s_m = R_2/X_2$; $T_{max} \propto V^2/X_2$, **independent of $R_2$**.
- With stator impedance: $s_m = R_2'/\sqrt{R_1^2 + (X_1 + X_2')^2}$.
- $T \propto V^2$ at a given slip. Low slip: $T \propto s$ (stable). High slip: $T \propto 1/s$.
- Maximum torque at start when $R_2 = X_2$.
- $T_{st}/T_{max} = 2s_m/(1 + s_m^2)$; $T/T_{max} = 2ss_m/(s^2 + s_m^2)$.
- $I_{st} = V/\sqrt{(R_1 + R_2')^2 + (X_1 + X_2')^2}$, 5 to 7 times full-load current.
- No-load pf very low (0.1 to 0.2) because of the air gap.
- No-load test → magnetising branch; extend P against V to zero → friction and windage.
- Blocked-rotor test → $R_1 + R_2'$ and $X_1 + X_2'$.
- Only $X_m$ changes with voltage (saturation); leakage reactances and resistances do not.
- Double cage: **outer = high R, low X (starting)**; **inner = low R, high X (running)**.
```

**Typical GATE-style question:** *"If the rotor resistance of a slip-ring induction motor is doubled, the maximum torque…"* The answer is that it **stays the same**, and only the slip at maximum torque doubles.
