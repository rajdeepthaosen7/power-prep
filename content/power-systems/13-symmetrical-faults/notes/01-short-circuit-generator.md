## Why we must know the fault current

When a short circuit happens, current rises to 10 to 20 times its normal value within a fraction of a cycle. Breakers must be strong enough to interrupt it, bus bars strong enough to survive its forces, and relays set to see it. All of that needs one number for each point of the grid: **how big is the fault current?** This topic shows why the current is so big, what it looks like in the first cycles, and why a generator gives its largest current right at the start.

## What a fault is

```definition
A **fault** is any abnormal condition that makes current leave its normal path, usually a **short circuit**: a conductor touches another conductor or the earth (a tree branch, a broken insulator, lightning flashover, a bird).
```

**Why is the current so large?** In normal running, the load sits in the current's path and its impedance (about 1 pu at full load) is what limits the current. A fault is a short cut that goes **around** the load. All that is left to hold the current back is the small reactance of the generator, transformers and lines, typically 0.05 to 0.3 pu. With 1 pu of voltage pushing through 0.2 pu, the current is 5 pu.

![A fault bypasses the load, leaving only the small source and line reactance to limit the current](fig:c-ps13-bypass)

Fault currents overheat conductors, create huge mechanical forces in windings and busbars (force grows with current squared, so 10× current gives 100× force), cause voltage dips for everyone nearby, and can make generators fall out of step. We calculate them for two reasons:
1. to choose **circuit breakers** that can break the current (breaking capacity);
2. to set **relays** that detect the fault (Round 3).

```formula
| Fault | Short name | How often (approx.) | Severity |
|---|---|---|---|
| Single line to ground | LG | 70–80 % | least severe in general |
| Line to line | LL | 10–15 % | |
| Double line to ground | LLG | ~10 % | |
| Three phase (with or without ground) | LLL / LLLG | ~5 % | most severe in general |
```

Why is LG the most common? Most faults on overhead lines are a flashover from one conductor to a tower or a tree, which involves only one phase and earth. For all three phases to touch together needs something bigger, like a fallen tower or a crew forgetting to remove earthing clamps.

A **three-phase fault** is the only **symmetrical (balanced)** fault: all three phases are short-circuited in the same way, so the currents stay equal in size and 120° apart. We can then solve it **per phase**, like a normal balanced circuit. The other three are **unsymmetrical** and need symmetrical components (next chapter).

## A short circuit on an RL circuit: the DC offset

Before looking at a generator, look at the simplest case. A sinusoidal source $v = V_m\sin(\omega t + \alpha)$ is suddenly connected (at $t = 0$) to a series $R$–$L$ circuit. That is how a line looks to the source when a fault closes on it. $\alpha$ says where on the voltage wave the fault happens.

**The rule that decides everything: an inductor's current cannot jump.** Just before the fault the current in this circuit is zero, so just after it must also be zero.

But the steady AC current the circuit wants is $\dfrac{V_m}{Z}\sin(\omega t + \alpha - \theta)$, lagging the voltage by the impedance angle $\theta$. At $t = 0$ that would be $\dfrac{V_m}{Z}\sin(\alpha - \theta)$, which is usually not zero. To keep the total at zero, the circuit adds a **DC current** equal and opposite to that value. A DC current in an R–L loop dies away with time constant $L/R$.

```formula
$$i(t) = \underbrace{\frac{V_m}{Z}\sin(\omega t + \alpha - \theta)}_{\text{steady-state AC}} \;-\; \underbrace{\frac{V_m}{Z}\sin(\alpha - \theta)\,e^{-Rt/L}}_{\text{DC offset (decays)}}$$
$Z = \sqrt{R^2 + \omega^2L^2}$, $\theta = \tan^{-1}(\omega L/R)$, $\alpha$ = point on the voltage wave where the fault occurs.
```

![Whether a DC offset appears depends on where on the wave the fault happens](fig:c-ps13-dcterm)

- If the fault happens just when the steady current would be passing through zero ($\alpha = \theta$), no correction is needed: **no DC offset**.
- If it happens when the steady current would be at its peak ($\alpha - \theta = \pm90^\circ$), the correction is a whole peak: **maximum DC offset**. Half a cycle later the AC part reaches its peak on the other side and the DC part has hardly decayed, so the two add. The first peak approaches **twice** the AC peak.

For a nearly pure inductance $\theta \approx 90^\circ$, so maximum offset happens at $\alpha \approx 0$: a fault at a **voltage zero** is the worst case. (A pure inductance's current peaks when its voltage is zero.)

```remember
- **No DC offset** when $\alpha = \theta$ (the fault occurs at the instant the steady current would pass through zero).
- **Maximum DC offset** when $\alpha - \theta = \pm90^\circ$. For a mostly inductive circuit ($\theta \approx 90^\circ$) this means the fault happens near a **voltage zero** ($\alpha \approx 0$). Then the first current peak can reach nearly **twice** the AC peak (the **doubling effect**).
- Circuit breakers must be rated for this asymmetric first peak (**making capacity** ≈ 2.55 × rms symmetrical breaking current).
```

**Where 2.55 comes from.** The first peak comes about half a cycle after the fault. In that half cycle a DC offset in a typical high-voltage circuit ($X/R \approx 15$) decays to $e^{-\pi R/X} \approx 0.8$ of its start. So the first peak is about $1 + 0.8 = 1.8$ times the AC peak. The AC peak is $\sqrt2$ times the rms, so the first peak $\approx 1.8\times\sqrt2 = 2.55$ times the rms symmetrical current.

```example Angle for zero or maximum DC offset
A fault closes $\given{v = 150\sin(377t + \alpha)}$ onto $\given{R = 3.77\ \Omega}$ in series with $\given{L = 10\ \text{mH}}$. Find $\alpha$ for zero DC offset and for maximum DC offset.
:::given $R = 3.77\ \Omega$, $L = 10$ mH, $\omega = 377$ rad/s
:::find $\alpha$ for zero and maximum offset
:::idea The current in a coil cannot jump. Where the steady wave would not start at zero, a DC part fills the gap.
:::step $\omega L = 377\times0.01$
$3.77\ \Omega$
:::step $\theta = \tan^{-1}(3.77/3.77)$
$45^\circ$
:::step Zero offset: $\alpha = \theta$
$45^\circ$
:::step Maximum offset: $\alpha - \theta = -90^\circ$ (or $+90^\circ$)
$\alpha = -45^\circ$ (or $135^\circ$)
:::answer $\ans{\alpha = 45^\circ}$ for no offset; $\alpha = -45^\circ$ (equivalently $135^\circ$) for maximum offset
:::more **Jumping on a swing:** if you jump on just as it passes your height, no jerk; at the wrong moment a big one.

**Wrong turns**
- α = 0 for no offset: that holds only for a pure resistance.
- α = 90° for the most: true for a pure coil with a cosine: read the function.
- ωL calculated with 50 Hz: 3.14: here ω = 377 (60 Hz).

**The full current:** i = (V_m/Z)[sin(ωt + α − θ) − sin(α − θ)e^(−Rt/L)] ✓: at t = 0 always zero.

**Numbers:** Z = 5.33 Ω, V_m/Z = 28.1 A; τ = L/R = 2.65 ms: the offset is gone after half a cycle: so the first peak is hardly larger. In real networks X/R = 15: τ = 48 ms: the offset lives for some cycles ✓.

**Largest first peak** for a pure coil: double.

**Three phases:** always 120° apart: so at least two get an offset at each fault ✓: "in how many phases can the offset be zero?" At most one.

**The same formula** when a transformer or motor coil is switched on.
:::remember **α = θ: none. α = θ ± 90°: most.**
```

![Short circuit at a voltage zero: the current has a decaying DC offset](fig:c-ps13-offset)

## Short circuit at the terminals of an unloaded generator

When a generator's terminals are suddenly shorted, the AC part of the armature current does not settle at once. Look at its envelope (ignoring the DC offset): it starts very high and falls in **two stages** to a steady value.

**Why: trapped flux.** The big armature current tries to push flux back against the rotor's own flux. But the rotor carries closed circuits: the **damper (amortisseur) bars** in the pole faces and the **field winding**. By Lenz's law, any change of flux through a closed circuit drives a current that opposes the change. So these circuits fight back and keep the flux trapped.

In circuit terms, each rotor circuit is an **extra path in parallel** with the magnetising reactance $X_{ad}$. Parallel paths make a small total, like opening extra lanes on a road. So at first the machine looks like a **small** reactance, and the current is large. The damper currents die out first (they have low inductance and some resistance, so a few cycles); then the field's extra current dies out (up to a second or so). Each time a path drops out, the reactance grows.

![Equivalent circuits for the three stages: rotor circuits in parallel with the magnetising path drop out one by one](fig:c-ps13-stages)

```definition
- **Subtransient reactance $X_d''$**: the first few cycles, while the damper windings and the field both oppose (smallest; gives the largest current).
- **Transient reactance $X_d'$**: next, while only the field winding opposes (lasts up to a second or so).
- **Synchronous reactance $X_d$**: steady state, after all extra rotor currents have died (largest).
$$X_d'' < X_d' < X_d$$
```

```formula
With leakage $X_l$, magnetising $X_{ad}$, field $X_f$ and damper $X_{kd}$:
$$X_d = X_l + X_{ad},\qquad X_d' = X_l + \frac{1}{\frac{1}{X_{ad}} + \frac{1}{X_f}},\qquad X_d'' = X_l + \frac{1}{\frac{1}{X_{ad}} + \frac{1}{X_f} + \frac{1}{X_{kd}}}$$
$$I'' = \frac{E}{X_d''}, \qquad I' = \frac{E}{X_d'}, \qquad I_{ss} = \frac{E}{X_d}$$
Typical values (pu): $X_d'' \approx 0.1$–0.25, $X_d' \approx 0.2$–0.35, $X_d \approx 1$–2.
```

```example Building the three reactances
A machine has $\given{X_l = 0.1}$, $\given{X_{ad} = 1.0}$, $\given{X_f = 0.15}$ and $\given{X_{kd} = 0.05}$ pu. Find $X_d$, $X_d'$ and $X_d''$, and the three currents after a terminal short at 1 pu.
:::given $X_l = 0.1$, $X_{ad} = 1.0$, $X_f = 0.15$, $X_{kd} = 0.05$ pu
:::find $X_d$, $X_d'$, $X_d''$ and $I''$, $I'$, $I_{ss}$
:::idea In the first moment damper and field windings hold the flux and help the current. One after the other they give up.
:::step $X_d = 0.1 + 1.0$
$1.1$ pu
:::step $X_d' = 0.1 + \dfrac{1\times0.15}{1 + 0.15}$
$0.1 + 0.130 = 0.230$ pu
:::step $X_d'' = 0.1 + \dfrac{1}{1 + 6.67 + 20}$
$0.1 + 0.036 = 0.136$ pu
:::step Currents $1/0.136,\ 1/0.230,\ 1/1.1$
$7.35,\ 4.35,\ 0.91$ pu
:::answer $\ans{X_d'' = 0.136,\ X_d' = 0.230,\ X_d = 1.1\ \text{pu}}$: the current starts about 8 times its final value
:::more **Three doorkeepers:** the damper goes home first, the field winding next; at last only the big inner reactance is on duty, and it lets the least through.

**Wrong turns**
- Series sum: 0.1 + 1 + 0.15.
- X_l also put in parallel.
- Order reversed.

**Physics:** flux in a closed coil cannot jump. So at the first moment damper and field windings answer with counter-currents and keep the flux: armature flux is forced into leakage paths: small X ✓.

**How long?** T″ about 0.03 s (2 cycles), T′ about 1 s ✓: which reactance for what:

| use | X |
|---|---|
| breaker making, first relay | X″ |
| breaker opening, stability | X′ |
| steady state, V-curves | X_d |

**Same circuit as a transformer** with short-circuited secondaries ✓: that is why it looks parallel.

**No field on the q axis:** X_q′ = X_q for salient poles.

**Test of the result:** X″ always larger than X_l (0.1) ✓.
:::remember **X″ < X′ < X_d: parallel branches fall away.**
```

Notice that the final steady fault current (0.91 pu) is **less than full-load current**. A generator's own short-circuit current settles very low because $X_d$ is so large. That is why relays and breakers are set from the first cycles, not the steady state.

```example Initial vs final fault current
A 50 MVA alternator with $\given{X_s = 1.0\ \text{pu}}$ and $\given{X_d'' = 0.2\ \text{pu}}$ runs unloaded at rated voltage when a 3-phase short occurs at its terminals. Find the ratio of the initial symmetrical (rms) fault current to the final steady-state fault current.
:::given $E = 1$ pu, $X_d'' = 0.2$, $X_d = 1.0$ pu
:::find $I''/I_{ss}$
:::idea First only X″ is in the way, at last the whole X_d.
:::step Initial: $I'' = 1/0.2$
$5$ pu
:::step Final: $I_{ss} = 1/1.0$
$1$ pu
:::step Ratio
$5/1 = 5$
:::answer $\ans{5}$ (the generator size does not matter: both are on the same base)
:::more **A dam breaks:** first the flood, then only the normal river.

**Wrong turns**
- 0.2: reversed.
- 5√2 or 5 · 1.8: only symmetrical rms is asked.
- 50 MVA worked in.

**Why does it fall to 1 pu?** At the end the armature reaction works against the field with full strength: E/X_s = 1: rated current! ✓ A generator with SCR 1 can stand a lasting short circuit: only the first second is dangerous.

**With real voltage regulators** the field is pushed up 2 times: 2 pu.

**In amperes:** 13.1 kA → 2.6 kA (next example).

**With a transformer of 0.1 pu in between:** 1/0.3 = 3.33 and 1/1.1 = 0.91: ratio 3.67 ✓: far away faults do not decay: "far-from-generator fault".

**Motors** help also for the first cycles.

**Force** goes with I²: 25 : 1.
:::remember **Ratio = X_d/X″. The size does not matter.**
```

```example Breaking and making current in amperes
The same $\given{50\ \text{MVA}}$, $\given{11\ \text{kV}}$ alternator ($X_d'' = 0.2$ pu) is shorted at its terminals. Find the initial rms symmetrical current in kA and the peak current a breaker must be able to close on.
:::given 50 MVA, 11 kV, $X_d'' = 0.2$ pu
:::find $I''$ in kA and the making current
:::idea The breaker must close onto the first, highest peak: √2 for the peak, × 1.8 for the DC part.
:::step $I_{base} = \dfrac{50\times10^6}{\sqrt3\times11\times10^3}$
$2624$ A
:::step $I'' = 5\times2624$
$13.1$ kA rms
:::step Making current $\approx 2.55\times13.1$
$33.5$ kA peak
:::answer $\ans{I'' \approx 13.1\ \text{kA rms; making} \approx 33.5\ \text{kA peak}}$
:::more **The door must be strong enough to be shut against a storm.**

**Wrong turns**
- √3 forgotten: 4545 A.
- 2.55 · 2624.
- Making current as rms.

**Where does 2.55 come from?** √2 · 1.8 = 2.55 ✓: 1.8 = 1 + e^(−π R/X) with X/R about 14. In the worst case 2.83.

**Which duty for which moment?**
- **making:** peak, first half cycle: contacts close on a fault
- **breaking:** rms at the moment of opening (3 to 5 cycles later)
- **short-time:** 1 s or 3 s rms ✓

**Breaking MVA:** √3 · 11 · 13.1 = 250 = 50/0.2 ✓ the quickest route to the current: 250/(√3 · 11).

**Why is making larger than breaking?** Current is largest at first; and closing contacts are pushed apart by the force.

**Choose:** an 11 kV breaker with 25 kA breaking, 63 kA making: standard ✓ ratio 2.5.
:::remember **Making ≈ 2.55 × rms.**
```

```remember
- Breaker **breaking** current is found with $X_d''$ (or $X_d'$ for slower breakers); relay settings with $X_d'$; steady-state with $X_d$.
- The DC offset adds on top of the subtransient AC current in the first cycles.
```

![Symmetrical short-circuit current of a generator: subtransient, transient and steady state](fig:c-ps13-envelope)

## How the exam asks it

```remember
- 3-phase fault: rare but usually the most severe; the only balanced fault, solved per phase.
- RL short circuit: AC part + decaying DC part; no DC offset at $\alpha = \theta$; maximum at $\alpha - \theta = \pm90^\circ$; peak up to 2×.
- Making current ≈ $1.8\times\sqrt2 = 2.55$ × rms symmetrical breaking current.
- Generator: $X_d'' < X_d' < X_d$ because rotor circuits act as parallel paths that die away; current falls from $E/X_d''$ to $E/X_d$.
```

```watchout
- The largest current uses the **smallest** reactance ($X_d''$).
- $\theta$ is the impedance angle, $\alpha$ is the voltage angle at the fault instant.
```

**Typical GATE-style question:** *"The reactance that decides the current in the first few cycles of a generator short circuit is…"* **The subtransient reactance $X''_d$.**
