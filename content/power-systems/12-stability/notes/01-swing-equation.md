## A tug of war on every rotor

Picture a generator's rotor as a heavy wheel being pulled two ways at once. The turbine pushes it forward with mechanical power $P_m$. The grid holds it back with electrical power $P_e$, because every watt sent out has to be pulled out of the spinning rotor. When the two are equal the rotor turns at exactly synchronous speed (3000 rpm for a 2-pole, 50 Hz machine) and nothing moves.

Now a fault happens, or a line trips, or a big load comes on. For a moment the pulls are not equal. The wheel speeds up or slows down, and its position slides ahead of or behind where it should be. The whole chapter is about one question: **does the wheel come back into step, or does it slip away?**

![The rotor angle: the rotor axis runs ahead of a reference that turns at exactly synchronous speed](fig:c-ps12-rotor)

The angle $\delta$ in the picture is the **rotor angle** (load angle). It is measured from a reference arrow that spins at exactly synchronous speed. If the rotor runs a little fast, it creeps ahead of the reference and $\delta$ grows. If it runs a little slow, it falls behind and $\delta$ shrinks. So:

```remember
- $\delta$ is the rotor's position compared with a perfect synchronous clock.
- $d\delta/dt$ is how much faster (or slower) than synchronous speed the rotor turns.
- $d^2\delta/dt^2$ is how fast that speed difference is changing: the rotor's acceleration.
```

## What is stability?

```definition
**Power system stability:** the ability of the synchronous machines in a system to stay **in step (synchronism)** with each other after a disturbance.
- **Steady-state stability:** for small, slow changes of load. Limit: $P_{max} = EV/X$ at $\delta = 90^\circ$.
- **Transient stability:** for large sudden disturbances: faults, loss of a line, sudden load change.
- **Dynamic (small-signal) stability:** small oscillations over a longer time, with controls acting.
```

![Rotor angle after a disturbance: stable and unstable swings](fig:c-ps12-swing)

## Why there is a "back" and a "too far": the power-angle curve

For a generator (internal voltage $E$) joined through a reactance $X$ to a big grid (an **infinite bus**, voltage $V$, frequency fixed), the electrical power out is (from the chapter on transmission lines)

$$P_e = \frac{EV}{X}\sin\delta = P_{max}\sin\delta$$

Draw that curve and draw the turbine's $P_m$ as a flat line. Where they cross, the rotor is balanced. There are **two** crossings, and they behave very differently.

![Power-angle curve with Pm = 1 and Pmax = 2: the left crossing is stable, the right one is not](fig:c-ps12-pdelta)

- **At a (30°):** suppose a small push moves the rotor ahead to 31°. The curve is rising here, so $P_e$ becomes a little **more** than $P_m$. The grid now pulls harder than the turbine pushes, so the rotor slows and goes back. A nudge backward does the opposite. Like a ball at the bottom of a bowl, it is pushed back to the middle. **Stable.**
- **At b (150°):** a push ahead to 151° makes $P_e$ **less** than $P_m$, because the curve is falling here. Now the turbine wins, the rotor speeds up even more, $\delta$ grows further, and it never comes back. Like a ball balanced on a hilltop. **Unstable.**

The dividing point is the top of the curve, 90°. As long as the curve is still rising ($dP_e/d\delta = P_{max}\cos\delta > 0$), a nudge produces a restoring pull. That is why the **steady-state stability limit** is $\delta = 90^\circ$ and the most power you can ever send steadily is $P_{max} = EV/X$.

## Inertia constant H: how much spin is stored

A spinning rotor stores kinetic energy, $KE = \tfrac12 J\omega_s^2$. A big turbo-generator stores hundreds of megajoules. To compare machines of different sizes we divide the stored energy by the machine's rating:

```definition
$$H = \frac{\text{kinetic energy stored at synchronous speed (MJ)}}{\text{machine rating (MVA)}}$$
Units: MJ/MVA (= kW-s/kVA = seconds). Typical: 2–9 s (steam turbo-generators higher, hydro lower).
```

**Why is H counted in seconds?** MJ ÷ MVA = (MW × s) ÷ MVA, which is seconds. It has a plain meaning: if the turbine stopped and the machine had to keep sending its full rated output from its spin alone, the stored energy would last **H seconds**. A heavy rotor ($H$ large) is hard to speed up or slow down, so it swings more slowly. That gives the protection more time.

```example Stored kinetic energy
A $\given{20\ \text{MVA}}$ generator has $\given{H = 9\ \text{kW-s/kVA}}$. Find the energy stored in its rotor at synchronous speed.
:::given $S = 20$ MVA, $H = 9$ s
:::find kinetic energy
:::idea H says for how many seconds the rotor alone could give full power.
:::step $KE = H\times S$
$9\times20 = 180$ MJ
:::step Meaning: at full 20 MVA, this lasts
$180\div20 = 9$ s
:::answer $\ans{180\ \text{MJ}}$
:::more **A flywheel as a savings account,** measured in seconds of full spending.

**Wrong turns**
- 9/20.
- 180 kJ: MVA · s = MJ.
- MW rating used instead of MVA.

**Unit chain:** kW·s/kVA = MJ/MVA = s ✓ three names, one number.

**J from it:** ½Jω² with 3000 rpm: J = 2 · 180 × 10⁶/314² = 3650 kg m².

**M in the other form:** M = HS/(180f) = 0.02 MJ·s per electrical degree ✓ GATE sometimes asks M.

**Typical H**

| machine | H (s) |
|---|---|
| turbo-generator | 4 to 9 |
| hydro | 2 to 4 |
| synchronous motor | 2 |
| wind behind a converter | about 0 |

**180 MJ in daily words:** 50 kWh: a small house for a week; a car of 1 t at 2160 km/h.

**Number of poles** plays no part if H is given.

**At 49 Hz** 4% less: 173 MJ: that is what the grid gets when f falls.
:::remember **KE = H·S in MJ.**
```

**Changing the base.** The stored energy $H S$ is a real amount of energy, so it cannot change when we change the MVA base. Only the number we divide by changes: $H_{old}S_{machine} = H_{new}S_{base}$.

```formula
Changing the base: $H_{new} = H_{old}\dfrac{S_{machine}}{S_{base}}$.
Machines swinging together (same plant): add their stored energies, then divide by the common base:
$$H_{eq} = \frac{H_1S_1 + H_2S_2}{S_{base}}$$
```

```example Equivalent H of two units
Two units in one station swing together. Unit 1 is $\given{500\ \text{MVA}, H = 5}$ and unit 2 is $\given{200\ \text{MVA}, H = 5}$. Find $H_{eq}$ on a $\given{100\ \text{MVA}}$ base.
:::given $S_1 = 500$, $S_2 = 200$ MVA, both $H = 5$
:::find $H_{eq}$ on 100 MVA
:::idea H cannot simply be added; the stored energies can.
:::step Total stored energy $5\times500 + 5\times200$
$3500$ MJ
:::step Divide by the base
$3500\div100 = 35$
:::answer $\ans{H_{eq} = 35\ \text{MJ/MVA}}$ on 100 MVA
:::more **Two weights on one cart:** in kilos you may add, in "kilos per own size" not.

**Wrong turns**
- 5 + 5 = 10.
- 5: "same, so same": right on **their own total** of 700 MVA! ✓ On 100 MVA: 35.
- 5 · 700/200.

**Changing the base:** H_new = H · S_own/S_base: bigger base, smaller H: just the other way than reactance ✓ (X_new = X · S_base/S_own).

**When do they not swing together?** Two machines far apart against each other: H = H₁H₂/(H₁ + H₂), like masses joined by a spring: 25 and 10 → 7.14 s on 100 MVA: the second GATE form: read "swing together" or "against each other".

**"Infinite bus":** H → ∞: leaves H₁ alone ✓.

**Check with M:** M adds for coherent machines.

**With different speeds** (3000 and 125 rpm): no matter: H contains it.
:::remember **H_eq = ΣH·S/S_base.**
```

## Deriving the swing equation

This is just Newton's second law for something that turns.

**Step 1: Newton for rotation.** Net torque = moment of inertia × angular acceleration:
$$J\frac{d\omega}{dt} = T_m - T_e$$

**Step 2: turn torques into powers.** Power = torque × speed, so multiply both sides by $\omega$:
$$J\omega\frac{d\omega}{dt} = P_m - P_e$$
During a swing the speed changes by only a fraction of a percent, so we put $\omega \approx \omega_s$ on the left. The product $M = J\omega_s$ is the rotor's **angular momentum** at synchronous speed.

**Step 3: bring in $\delta$.** The rotor's position is "where the reference is" plus "how far ahead it is": $\theta = \omega_s t + \delta$. The $\omega_s t$ part grows at a steady rate, so it has no acceleration. Therefore the rotor's acceleration is just $d^2\delta/dt^2$:
$$M\frac{d^2\delta}{dt^2} = P_m - P_e = P_a$$
$P_a$ is the **accelerating power**: whatever is left over after the grid takes its share.

**Step 4: write M using H.** From $KE = \tfrac12 J\omega_s^2 = HS$ we get $J\omega_s = 2HS/\omega_s$, so
$$M = \frac{2HS}{\omega_s}$$
Divide everything by $S$ to work in per unit, and the swing equation is ready.

```formula
$$M\frac{d^2\delta}{dt^2} = P_m - P_e = P_a$$
In per unit: $$\frac{2H}{\omega_s}\frac{d^2\delta}{dt^2} = P_m - P_e$$ ($\delta$ in electrical radians, $\omega_s = 2\pi f$)
or $\dfrac{H}{180f}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ ($\delta$ in electrical degrees, because $\omega_s = 360f$ degrees per second).
$M = \dfrac{HS}{180f}$ MJ-s/elec. degree (angular momentum at synchronous speed).
For a machine on an infinite bus: $P_e = P_{max}\sin\delta$.
```

```remember
- $P_m > P_e$: rotor **accelerates**, $\delta$ grows.
- $P_m < P_e$: rotor **decelerates**, $\delta$ falls.
- $d\delta/dt$ = speed above (or below) synchronous speed.
- Without damping, the rotor angle **oscillates** about the new operating point after a disturbance; in a stable case the swing stays bounded.
- Bigger $H$ means the same $P_a$ gives a smaller acceleration: slower, gentler swings.
```

```example Initial acceleration
A $\given{50\ \text{Hz}}$ machine has $\given{H = 5\ \text{s}}$. It runs at $P_m = P_e = 1.0$ pu. A fault suddenly cuts $P_e$ to $\given{0.4\ \text{pu}}$ while $P_m$ stays 1.0 pu. Find the rotor's starting acceleration and how far $\delta$ moves in the first 0.1 s.
:::given $H = 5$ s, $f = 50$ Hz, $P_m = 1.0$, $P_e = 0.4$ pu
:::find $d^2\delta/dt^2$ and the angle gained in 0.1 s
:::idea More goes in than comes out, so the rotor speeds up.
:::step Accelerating power $P_a = 1.0 - 0.4$
$0.6$ pu
:::step From $\dfrac{H}{180f}\dfrac{d^2\delta}{dt^2} = P_a$: $\dfrac{d^2\delta}{dt^2} = \dfrac{180\times50}{5}\times0.6$
$1080$ elec. deg/s²
:::step Starting from rest (relative to the reference), angle $= \tfrac12 a t^2 = \tfrac12\times1080\times0.1^2$
$5.4°$
:::answer $\ans{1080\ \text{elec. deg/s}^2}$; about 5.4° gained in the first 0.1 s
:::more **The car with the brake released on a slope:** first slowly, then faster and faster.

**Wrong turns**
- 1.0 or 0.4 as the accelerating power.
- H and 2H mixed. In radians: πf/H · P_a = 31.4 · 0.6 = 18.85 rad/s² = 1080 °/s² ✓.
- Angle 1080 · 0.01 = 10.8: ½ forgotten.
- Mechanical degrees: for 4 poles half.

**Speed gained in 0.1 s:** 108 el. deg/s: 0.3 Hz above synchronous: 50.3 Hz ✓ (108/360).

**After 0.2 s:** 21.6°; the square law makes each further cycle costly: the breaker's speed is all.

**When P_e rises with δ** during the fault: not constant: small steps (point-by-point method) as in the old exams.

**With three-phase fault at the terminals:** P_e = 0: 1800 °/s²: 9° in 0.1 s.

**Damping** neglected: safe side.
:::remember **d²δ/dt² = 180f·P_a/H in degrees.**
```

## Why the rotor swings back and forth: a spring

Go back to point a on the power-angle curve. Move the rotor a small angle $\Delta\delta$ ahead. Because the curve is nearly straight over a small stretch, the extra electrical power is the slope times the step:

$$\Delta P_e \approx \left(P_{max}\cos\delta_0\right)\Delta\delta = P_s\,\Delta\delta$$

$P_s = P_{max}\cos\delta_0$ is the **synchronizing power coefficient**: how hard the grid pulls the rotor back per radian of slip. Put this into the swing equation ($P_m$ does not change, so $P_a = -\Delta P_e$):

$$\frac{2H}{\omega_s}\frac{d^2\Delta\delta}{dt^2} = -P_s\,\Delta\delta$$

This is exactly the equation of a mass on a spring ($m\ddot x = -kx$). The rotor is the mass, $2H/\omega_s$ plays the part of $m$, and $P_s$ is the spring stiffness. So the rotor **oscillates**, with natural frequency

```formula
Synchronizing power coefficient: $P_s = \dfrac{dP_e}{d\delta} = P_{max}\cos\delta_0$ (pu per radian)
Natural frequency of the rotor swing: $$\omega_n = \sqrt{\frac{\omega_s P_s}{2H}}\ \text{rad/s},\qquad f_n = \frac{\omega_n}{2\pi}$$
```

```example Natural frequency of the swing
A $\given{50\ \text{Hz}}$ machine with $\given{H = 5\ \text{s}}$ sends $\given{1\ \text{pu}}$ over a link with $\given{P_{max} = 2\ \text{pu}}$. Find how often the rotor swings after a small disturbance.
:::given $H = 5$ s, $P_m = 1$, $P_{max} = 2$ pu, $f = 50$ Hz
:::find $f_n$
:::idea Around its angle the rotor swings like a mass on a spring. The steeper the power curve, the stiffer the spring.
:::step Operating angle $\sin\delta_0 = 1/2$
$\delta_0 = 30^\circ$
:::step Spring stiffness $P_s = 2\cos30^\circ$
$1.732$ pu/rad
:::step $\fx{\omega_n = \sqrt{\omega_sP_s/2H}} = \sqrt{314.16\times1.732/10}$
$7.38$ rad/s
:::step $f_n = 7.38/2\pi$
$1.17$ Hz (one swing about every 0.85 s)
:::answer $\ans{f_n \approx 1.17\ \text{Hz}}$
:::more **A ship that rocks after a wave:** calmly once per second.

**Wrong turns**
- P_max = 2 as stiffness: at δ₀ = 0 only.
- 50 instead of 314.
- H in place of 2H: 10.4 rad/s.
- 7.38 given as Hz.

**At 60° load angle:** P_s = 1: 0.89 Hz; at 90°: 0: no spring: falls over ✓ limit of steady-state stability. So the period lets one feel how near the limit is.

**Longer line (P_max less):** softer, slower.

**Real grids:** local swings 1 to 2 Hz; between regions 0.2 to 0.8 Hz: weakly damped: power system stabiliser (PSS): gives the excitation a little push in the right phase ✓.

**What does one see?** Lamps do not flicker; the tie-line power waves up and down.

**Damping term D:** ω_d slightly lower.

**The mechanical twin:** ω = √(k/m) ✓ m = 2H/ω_s = 0.0318, k = 1.732.
:::remember **ω_n = √(ω_s P_s/2H), P_s = P_max cos δ₀.** About 1 Hz.
```

Two things follow from the spring picture:

- At $\delta_0 = 90^\circ$, $P_s = \cos90^\circ = 0$. There is no spring left, so nothing pulls the rotor back. This is the steady-state limit seen from a different side.
- Real swings die away because the **damper (amortisseur) windings** in the rotor face act like a shock absorber. The swing equation above leaves them out, which is the safe side: if the undamped swing comes back, the real one certainly does.

## How the exam asks it

```remember
- Swing equation: $\dfrac{2H}{\omega_s}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ (pu), or $\dfrac{H}{180f}\dfrac{d^2\delta}{dt^2} = P_m - P_e$ with $\delta$ in degrees.
- $H$ = stored kinetic energy ÷ machine rating (MJ/MVA), typically 2 to 9 s.
- Changing the MVA base: $H_{new} = H_{old} \times S_{machine}/S_{base}$.
- Machines swinging together: add stored energies, $H_{eq} = (H_1S_1 + H_2S_2)/S_{base}$.
- Synchronizing power $P_s = P_{max}\cos\delta_0$; swing frequency $f_n = \frac{1}{2\pi}\sqrt{\omega_sP_s/2H}$.
- Steady-state stability: small, slow changes, limit $\delta = 90°$. Transient stability: large sudden disturbances.
```

**Typical GATE-style question:** *"A 100 MVA machine has $H = 5$ MJ/MVA. On a 200 MVA base its H is…"* $5 \times 100/200 =$ **2.5 MJ/MVA**.
