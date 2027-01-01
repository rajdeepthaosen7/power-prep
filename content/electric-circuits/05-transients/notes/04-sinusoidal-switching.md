## A new question: switching on AC

So far the sources were DC. In power systems the source is a sine wave, and switching happens all the time: a circuit breaker closes onto a line, a transformer is switched on, a fault suddenly shorts a line. Now there is a new thing to think about: the sine wave has a different value at every instant, so the result depends on **where on the wave** the switch closes.

We take the most important case: an AC source switched onto a series $R$–$L$ circuit. Almost every power-system element (lines, transformers, generators, motors) is mostly resistance plus inductance, so this one small circuit explains fault currents, breaker ratings and transformer inrush.

![An AC source switched onto series R–L at t = 0](fig:ec5-ac-rl-circuit)

```definition
- Source: $v = V_m\sin(\omega t + \theta)$, switched on at $t = 0$.
- $V_m$ = peak voltage (V); $\omega = 2\pi f$ = angular frequency (rad/s), e.g. 314 rad/s at 50 Hz.
- $\theta$ = **switching angle**: where on the voltage wave the switch closes. At $t = 0$ the voltage is $V_m\sin\theta$. $\theta = 0$ means closing at a voltage zero (going up); $\theta = 90^\circ$ means closing at the positive peak.
- $X = \omega L$ = **reactance** of the inductor (Ω). For example $L = 0.1$ H at 314 rad/s gives $X = 31.4\ \Omega$.
```

Before the switch closes there is no current, and the inductor current cannot jump (topic 1), so

$$i(0^+) = 0$$

## The equation and its two parts

KVL around the loop for $t > 0$:

$$L\frac{di}{dt} + Ri = V_m\sin(\omega t + \theta)$$

As in topic 2, the answer has two parts:
1. a **forced** (steady-state) part $i_{ss}$, the AC current that flows "for ever" once things settle, and
2. a **natural** (transient) part $i_t$, which satisfies the equation with the source set to zero, and dies away.

### The steady AC current

The source is a sine, so after a long time the current is also a sine at the same frequency, but with its own size $I_m$ and lagging the voltage by some angle $\phi$ (the inductor holds it back). Try

$$i_{ss} = I_m\sin(\omega t + \theta - \phi)$$

To keep the writing short, let $x = \omega t + \theta - \phi$. Then $\dfrac{di_{ss}}{dt} = \omega I_m\cos x$, and the source is $V_m\sin(x + \phi) = V_m(\sin x\cos\phi + \cos x\sin\phi)$. Substitute into the equation:

$$\omega LI_m\cos x + RI_m\sin x = V_m\cos\phi\,\sin x + V_m\sin\phi\,\cos x$$

This must hold at every instant, so the $\sin x$ parts must match and the $\cos x$ parts must match:

$$RI_m = V_m\cos\phi, \qquad \omega LI_m = V_m\sin\phi$$

- **Divide** the second by the first: $\tan\phi = \dfrac{\omega L}{R}$.
- **Square and add** (using $\cos^2\phi + \sin^2\phi = 1$): $I_m^2(R^2 + \omega^2L^2) = V_m^2$, so $I_m = \dfrac{V_m}{\sqrt{R^2 + \omega^2L^2}}$.

The quantity $Z = \sqrt{R^2 + \omega^2L^2}$ (Ω) is the **impedance**: the total opposition of R and L to AC. The angle $\phi$ is the **impedance angle**: how far the current lags the voltage. A pure resistor gives $\phi = 0$; a pure inductor gives $\phi = 90^\circ$. (Chapter 6 gets the same results faster with phasors.)

### The transient part

With the source set to zero, $L\dfrac{di_t}{dt} + Ri_t = 0$. This is the RL equation of topic 2 with no source, so $i_t = Ke^{-Rt/L}$, a decaying exponential with $\tau = L/R$. It does not swing up and down: it is a slowly fading constant, which is why it is called the **DC offset** (or DC component).

### Fixing K: the current must start at zero

Total current $i = I_m\sin(\omega t + \theta - \phi) + Ke^{-Rt/L}$. At $t = 0$ it must be 0:

$$I_m\sin(\theta - \phi) + K = 0 \quad\Rightarrow\quad K = -I_m\sin(\theta - \phi)$$

```formula
**AC source switched onto series R–L (no initial current):**
$$i(t) = \underbrace{\frac{V_m}{Z}\sin(\omega t + \theta - \phi)}_{\text{steady AC}} \;-\; \underbrace{\frac{V_m}{Z}\sin(\theta - \phi)\,e^{-Rt/L}}_{\text{DC offset}}$$
$$Z = \sqrt{R^2 + \omega^2L^2}, \qquad \phi = \tan^{-1}\frac{\omega L}{R}, \qquad \tau = \frac LR$$
```

**What the offset means physically.** At the closing instant the steady AC current "would like" to be $I_m\sin(\theta - \phi)$. But the inductor's current was 0 and cannot jump. So the circuit adds a DC current of exactly the opposite value, $-I_m\sin(\theta - \phi)$, to make the total start at zero. Then this extra current fades away with the time constant $L/R$, and only the steady AC is left.

$$\text{starting DC offset} = -\big(\text{steady current at the closing instant}\big)$$

So the whole question "how big is the transient?" becomes: **what is the steady current doing at the moment the switch closes?**

## When is there no transient at all?

If the switch closes at the very moment when the steady current would be passing through zero, there is no gap to fill. The offset is $\sin(\theta - \phi) = 0$, so

$$\theta = \phi \quad\text{(or } \theta = \phi + 180^\circ\text{)}$$

The current then starts directly on its steady sine wave from the first instant. Note that the **voltage** is not zero at that instant: it is $V_m\sin\phi$. For a pure inductor ($\phi = 90^\circ$) this means closing at the **voltage peak**.

![Closing at θ = φ: the steady current is passing through zero anyway, so the current is steady from the first instant](fig:ec5-no-offset)

## When is the transient largest?

The offset is largest when $|\sin(\theta - \phi)| = 1$:

$$\theta - \phi = \pm90^\circ, \quad\text{that is,}\quad \theta = \phi \pm 90^\circ$$

At that instant the steady current would be at its **peak** ($\pm I_m$), so the offset must start at $\mp I_m$: as big as the AC peak itself.

![The starting DC offset against the closing angle: zero at θ = φ and φ + 180°, largest at θ = φ ± 90°](fig:ec5-switch-angle)

For a highly inductive circuit (power systems: $\omega L$ is 10 to 30 times $R$, so $\phi$ is close to $90^\circ$), the worst angle $\theta = \phi - 90^\circ$ is close to $0^\circ$: **closing at a voltage zero gives the biggest offset.** For such a circuit, closing at the voltage peak gives almost none.

**Why voltage zero is the worst, in plain words.** For a nearly pure inductor, the current is the running total (integral) of the voltage, divided by $L$. Close at a voltage zero and the next half cycle of voltage is all on one side, so the current keeps building up in one direction for a whole half cycle, to twice its normal peak. Close at a voltage peak, and the voltage changes sign after only a quarter cycle, so the current builds up for a quarter cycle and then comes back down symmetrically, exactly like the steady sine.

```example Angle for no offset and for maximum offset
A series circuit with $R = 3.77\ \Omega$ and $L = 10$ mH is switched onto $v = 150\sin(377t + \theta)$.
:::given
$\given{R = 3.77\ \Omega}$, $\given{L = 0.01\text{ H}}$, $\given{\omega = 377\text{ rad/s}}$, $\given{V_m = 150\text{ V}}$.
:::find
$\find{\theta}$ for no DC offset and for the maximum DC offset; the size of that offset.
:::idea The coil's current must start at 0. If the steady current would be 0 just then, nothing more is needed. If it would be at its peak, an offset must fill the gap.
:::step $\omega L = 377\times0.01$
$3.77\ \Omega$
:::step $\tan\phi = \omega L/R = 3.77/3.77$
$1$, so $\phi = 45^\circ$
:::step No offset: $\theta = \phi$
$45^\circ$
:::step Maximum: $\theta = \phi - 90^\circ$
$-45^\circ$ (or $\phi + 90^\circ = 135^\circ$)
:::step $Z = \sqrt{3.77^2 + 3.77^2} = 3.77\times\sqrt2$
$5.33\ \Omega$
:::step Largest offset $= V_m/Z = 150/5.33$
$28.1$ A
:::answer
No offset at $\ans{\theta = 45^\circ}$; maximum offset at $\ans{\theta = -45^\circ}$ (or 135°), starting at about 28 A. Trap: $\theta = 45^\circ$ is the angle that gives **zero** offset, not the largest.
:::more **Jumping on a moving merry-go-round:** if you run along with the right speed, there is no jerk.

**Wrong turns**
- 45° for the largest: as shown.
- θ = 0 "since the voltage is zero there": right only for a pure resistor. For a pure coil it is the worst moment.
- Offset with R only: 150/3.77.

**General:** offset = $-I_m\sin(\theta - \phi)$: 0 at θ = φ, largest at ±90° ✓.

**It dies with** τ = L/R = 2.65 ms: after half a period (8.3 ms) only 4% are left: with φ = 45° the offset hardly matters. With φ near 90° (lines, transformers) it lasts for many cycles.

**In three phases** the three angles differ by 120°: it is impossible to switch all without offset: at least one phase always gets a large one. Exam sentence.

**For a pure resistor** φ = 0: never an offset: there is nothing to store.
:::remember **θ = φ: no offset. θ = φ ± 90°: largest.**
```

## The doubling effect

Take the worst case $\theta - \phi = -90^\circ$. Then $\sin(\omega t + \theta - \phi) = \sin(\omega t - 90^\circ) = -\cos\omega t$, and $-\sin(\theta - \phi) = -\sin(-90^\circ) = +1$. The current is

$$i(t) = I_m\left(e^{-Rt/L} - \cos\omega t\right)$$

Follow it for the first half cycle. At $t = 0$: $1 - 1 = 0$ ✓. Half a cycle later, $\omega t = \pi$, so $\cos\omega t = -1$ and $t = \pi/\omega$:

$$i = I_m\left(e^{-R\pi/(\omega L)} + 1\right)$$

If the offset has hardly decayed in half a cycle (large $\omega L/R$), this is nearly $2I_m$: **the first peak is almost twice the normal peak.** This is the **doubling effect**. For a pure inductor ($R = 0$) it is exactly $2I_m$, and the offset never dies.

![Worst-angle switching: steady AC (green) plus decaying DC offset (red) gives a first peak near twice the normal peak](fig:ec5-max-offset)

```formula
**Worst-case first peak** (closing at $\theta = \phi - 90^\circ$):
$$i_{\text{first peak}} \approx I_m\left(1 + e^{-\pi R/(\omega L)}\right) = I_m\left(1 + e^{-\pi/(X/R)}\right), \qquad I_m = \frac{V_m}{Z}$$
Pure inductor: exactly $2I_m$. Larger $X/R$ → closer to 2.
```

```example How big is the first peak?
A circuit with $R = 1\ \Omega$ and $\omega L = 10\ \Omega$ is switched onto a source of peak 100 V at the worst angle.
:::given
$\given{R = 1\ \Omega}$, $\given{X = \omega L = 10\ \Omega}$, $\given{V_m = 100\text{ V}}$.
:::find
$\find{I_m}$, the worst switching angle, and the first peak.
:::idea The offset lifts the whole wave and dies out slowly. So the first peak is the highest, nearly double if R is small.
:::step $Z = \sqrt{1^2 + 10^2} = \sqrt{101}$
$10.05\ \Omega$
:::step $I_m = 100/10.05$
$9.95$ A
:::step $\phi = \tan^{-1}(10/1)$
$84.3^\circ$
:::step Worst angle $\theta = \phi - 90^\circ$
$-5.7^\circ$ (just before a voltage zero)
:::step $\pi R/(\omega L) = 3.1416/10$
$0.314$
:::step $e^{-0.314}$
$0.730$
:::step First peak $\approx 9.95\times(1 + 0.730) = 9.95\times1.730$
$17.2$ A
:::answer
$\ans{I_m = 9.95\text{ A}}$; worst angle about $\ans{-5.7^\circ}$; first peak about $\ans{17.2\text{ A} = 1.73\,I_m}$. Sense check: $X/R = 10$ is large, so the factor is well above 1 but below 2 ✓.
:::more **A wave on a high tide:** the first crest stands on the tide; later the tide goes out.

**Wrong turns**
- 2 × 9.95 = 19.9: only without resistance.
- $e^{-\pi X/R}$: turned round.
- 9.95 × 1.73 with rms.

**Second peak** (one period later): offset $e^{-0.942} = 0.39$: 13.8 A; after 5 cycles practically symmetric.

**Factor by X/R**

| X/R | factor |
|---|---|
| 3 | 1.35 |
| 10 | 1.73 |
| 14 | 1.8 |
| 30 | 1.9 |

**14 is the value behind the "1.8"** in the making current of breakers ✓: next example.

**What does the first peak do?** Forces go with i²: 1.73² = 3 times the normal: bus bars and windings must stand this in the first 10 ms, long before any breaker opens. That is why it is calculated at all.
:::remember **First peak up to 2, usually 1.8 times.**
```

```example Pure inductor switched at voltage zero
A 0.1 H inductor (no resistance) is switched onto $v = 314\sin(314t)$, that is, at a voltage zero ($\theta = 0$).
:::given
$\given{L = 0.1\text{ H}}$, $\given{V_m = 314\text{ V}}$, $\given{\omega = 314\text{ rad/s}}$, $\theta = 0$, $R = 0$.
:::find
$\find{i(t)}$ and its largest value.
:::idea At a voltage zero the push in the first half wave is all in one direction, and nothing removes the current again. So it swings between 0 and twice the peak.
:::step With $R = 0$: $i = \dfrac1L\int_0^tv\,dt = \dfrac{1}{0.1}\int_0^t314\sin(314t)\,dt$
$10\times314\times\dfrac{1 - \cos314t}{314}$
:::step Simplify
$i = 10(1 - \cos314t)$ A
:::step Largest when $\cos314t = -1$
$10\times2 = 20$ A
:::answer
$\ans{i = 10(1 - \cos314t)\text{ A}}$, swinging between 0 and $\ans{20\text{ A}}$, never negative. The normal peak is $V_m/(\omega L) = 314/31.4 = 10$ A, so the peak is exactly **doubled**, and the 10 A offset never dies (with $R = 0$, $\tau = L/R$ is infinite). Closing at the voltage peak instead ($\theta = 90^\circ = \phi$) would give $i = 10\sin314t$: no offset at all.
:::more **A swing pushed only to one side:** it never comes back over the middle.

**Wrong turns**
- 10 A: the steady value.
- $i = -10\cos314t$: the offset forgotten: at t = 0 this gives −10 A, but it must be 0.

**By area:** the first half wave of voltage has the area $\dfrac{2V_m}{\omega} = 2$ V·s; divided by L = 0.1: 20 A ✓: at once.

**A transformer at no load** is such a coil: flux instead of current: switched on at voltage zero the flux wants to be twice the normal: the iron saturates at 1.2 times: the magnetising current shoots up to 5 to 10 times the rated current: **inrush**. Full of second harmonic: by this the differential relay knows it is no fault. So this small example explains three exam topics.

**Best moment to switch a coil:** at the voltage **peak**. Best moment for a capacitor: at the voltage **zero** (if empty). Modern breakers do this automatically.
:::remember **L switched at voltage zero: double. At voltage peak: normal.**
```

## Why breakers have a "making current" rating
<!-- gate: skip -->

A circuit breaker may have to **close** onto a fault (a short circuit). It cannot choose the angle, so it must survive the worst case: the full DC offset and the doubling effect on the first peak.

- Let $I$ be the rms value of the symmetrical (steady AC) fault current. Its peak is $\sqrt2I$.
- For typical power circuits ($X/R$ around 15), the first-peak factor is $1 + e^{-\pi/15} = 1 + 0.81 \approx 1.8$.
- So the worst first peak is about $1.8\times\sqrt2\times I = 2.55I$.

```remember
**Making current** of a breaker (a peak value) $\approx 2.55\times$ its rms symmetrical **breaking current**. The 2.55 is $1.8\times\sqrt2$: $\sqrt2$ turns rms into peak, and 1.8 is the doubling effect with a typical $X/R$.
```

```example A breaker's making current
A breaker has a symmetrical breaking current of 20 kA (rms).
:::given
$\given{I = 20\text{ kA rms}}$.
:::find
Its rated making current.
:::idea If a breaker closes on a fault, it feels the first, offset peak. So its making current is given as a peak: rms × √2 × 1.8.
:::step Making $= 2.55\times20$
$51$ kA (peak)
:::answer
$\ans{51\text{ kA peak}}$. Equivalently, $1.8\times\sqrt2\times20 = 1.8\times28.3 = 51$ kA ✓.
:::more **A door must not only be opened but sometimes closed against a crowd:** closing onto a fault is the harder job, since the first peak comes at once.

**Wrong turns**
- 28.3 kA: offset forgotten.
- 51 kA rms: making current is always a **peak**.
- 2.55 × MVA.

**Why is breaking current smaller?** The contacts part after 2 to 5 cycles: by then the offset is mostly gone.

**The full name plate:** 220 kV, 20 kA, 3 s: breaking capacity $\sqrt3\times220\times20 = 7621$ MVA; making 51 kA; short time: 20 kA for 3 s (heat: 1200 kA²s).

**Turned round:** "making capacity 100 kA, symmetrical breaking?" 39.2 kA.

**Where does 2.55 come from?** 1.8 × 1.414 = 2.546 ✓. (For 60 Hz 2.6.)

**Isolators** may neither make nor break; load-break switches may **make** a fault but not break it: a nice interview question.
:::remember **Making = 2.55 × breaking.**
```

## The same idea elsewhere

**Power-system faults.** A short circuit on a line is like suddenly closing an $R$–$L$ circuit onto the generator voltage. The fault current therefore has the same two parts: a symmetrical AC part and a decaying DC offset whose size depends on the instant of the fault. A fault near a voltage zero on a highly inductive system gives the most **asymmetric** current. (Power Systems, symmetrical faults.)

**Transformer inrush.** The flux in a transformer core is the running total of the voltage: $\Phi = \dfrac1N\int v\,dt$ ($N$ = number of turns). That is the same mathematics as the current in a pure inductor. Switch a transformer on at a **voltage zero** and the flux swings from 0 up to nearly **twice** its normal peak (plus any flux left in the core from before). The core is designed to work just below saturation at normal peak flux, so at twice the flux it saturates heavily, and the magnetising current becomes a large, lopsided **inrush current**, many times its normal value. Switching at a voltage peak avoids this.

**Capacitor switching.** Switch an AC source onto an uncharged capacitor through a small resistance $R$. Now the capacitor **voltage** cannot jump (topic 1). The transient is zero when the steady capacitor voltage happens to be zero at the closing instant. Since the capacitor's steady voltage is close to the source voltage, that means closing near a **voltage zero**. The worst case is closing at the **voltage peak**: the capacitor is still at 0 V, so at $0^+$ the whole peak voltage sits across the small resistance, giving a huge current spike $V_m/R$. (Exactly the opposite of the inductor, as you would expect from the "mirror images" of topic 1.)

```remember
- Inductive circuit: **worst** at voltage **zero**, **best** near voltage peak (exactly at $\theta = \phi$).
- Capacitive circuit: **worst** at voltage **peak**, **best** near voltage zero.
- In both cases the reason is the same: the state variable ($i_L$ or $v_C$) starts at 0 and cannot jump, so the transient fills the gap between 0 and the steady value at that instant.
```

## How the exam asks it

```remember
- $i(t) = \frac{V_m}{Z}\sin(\omega t + \theta - \phi) - \frac{V_m}{Z}\sin(\theta - \phi)e^{-Rt/L}$, with $Z = \sqrt{R^2 + \omega^2L^2}$, $\phi = \tan^{-1}(\omega L/R)$.
- DC offset = −(steady current at the closing instant); it decays with $\tau = L/R$.
- No offset: $\theta = \phi$ (or $\phi + 180^\circ$). Maximum offset: $\theta - \phi = \pm90^\circ$; for $\phi \approx 90^\circ$ this is closing at voltage zero.
- Doubling effect: worst first peak $\approx I_m(1 + e^{-\pi R/\omega L})$, up to $2I_m$.
- Breaker making current $\approx 2.55\times$ rms breaking current ($= 1.8\times\sqrt2$).
- Same physics: asymmetric fault current, transformer inrush (flux doubling), capacitor switching (worst at voltage peak).
```

```watchout
- $\phi$ is the circuit's **impedance angle**; $\theta$ is the **switching angle** on the voltage wave. Do not mix them up.
- No offset needs $\theta = \phi$, **not** $\theta = 0$. Closing at voltage zero is the **worst** case for an inductive circuit.
- The offset is a decaying **DC** term, not a second sine wave. Its time constant is $L/R$, which in power systems is a few cycles.
```

**Typical GATE-style question:** An RL circuit is switched onto $V_m\sin(\omega t + \theta)$. There is no transient if the switching angle $\theta$ equals (A) 0 (B) 90° (C) the impedance angle $\phi = \tan^{-1}(\omega L/R)$ (D) 180°. Answer: (C). At $\theta = \phi$ the steady current is passing through zero at the closing instant, so there is no gap for a transient to fill.
