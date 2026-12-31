Push a swing gently, once every few seconds, and it swings back and forth at exactly your rhythm. Push at a different rhythm and the swing still follows your rhythm, only it swings higher or lower, and it lags a little behind your hand. Push at its own natural rhythm and it swings very high.

A linear system does the same with a sine wave. Feed in a sine and, after the start-up dies away, out comes a sine of **the same frequency**. Only two things change: its **size** and its **timing (phase)**. Frequency response is simply a record of those two changes at every frequency. It is how engineers test real plants: you can't always find the transfer function, but you can always feed in sines and measure.

## Why test with sines at all?

Two reasons.

1. **Any signal is a sum of sines.** A square wave, a voice, a sudden step: each can be broken into sines of many frequencies (this is the Fourier idea from Signals). A linear system treats each sine on its own and adds the results. So if we know what the system does to **every** sine, we know what it does to **any** input.
2. **It can be measured.** Connect a signal generator to a motor drive, set 1 Hz, read the output size and the time shift on an oscilloscope. Repeat at 2 Hz, 5 Hz, 10 Hz… The table you get *is* the frequency response, with no equations needed.

First, the symbols.

```definition
- **Angular frequency $\omega$** (rad/s): how fast the sine turns. $\omega = 2\pi f$, so 50 Hz is $\omega = 314$ rad/s, and $\omega = 1$ rad/s is one cycle every $2\pi = 6.28$ s.
- **Amplitude $A$**: the peak value of the sine, in the unit of the signal (volts, degrees, metres).
- **Phase**: how far the output sine is shifted in time, given as an angle. One full cycle is $360^\circ$, so a shift of a quarter cycle is $90^\circ$. A minus sign means the output is **late** (lag).
- **$G(j\omega)$**: the transfer function $G(s)$ with $s$ replaced by $j\omega$. It is one complex number for each $\omega$. Its size $|G(j\omega)|$ and its angle $\angle G(j\omega)$ are what this lesson is about.
```

## Why the output is a sine of the same frequency

Let the input be $r(t) = A\sin\omega t$. From the Laplace table, its transform is
$$R(s) = \frac{A\omega}{s^2 + \omega^2} = \frac{A\omega}{(s - j\omega)(s + j\omega)}$$
So the input brings two poles of its own, at $s = +j\omega$ and $s = -j\omega$, right on the imaginary axis.

The output is $C(s) = G(s)R(s)$. Break it into partial fractions. It has two kinds of poles:
- the **poles of $G(s)$**, which belong to the system;
- the **two input poles** $\pm j\omega$.

$$C(s) = \underbrace{\frac{a}{s - j\omega} + \frac{\bar a}{s + j\omega}}_{\text{from the input}} + \underbrace{\text{(terms from the poles of } G)}_{\text{transient}}$$

**Step 1: the system's own terms die.** The system is stable, so every pole of $G$ is in the left half-plane, and each of its terms is like $e^{-3t}$ or $e^{-t}\sin 2t$. They fade to zero. This is the **transient**, exactly like the swing's first wobbly pushes.

**Step 2: find $a$.** Use the cover-up rule: multiply $C(s)$ by $(s - j\omega)$ and put $s = j\omega$.
$$a = \left[G(s)\frac{A\omega}{s + j\omega}\right]_{s = j\omega} = G(j\omega)\frac{A\omega}{2j\omega} = \frac{A\,G(j\omega)}{2j}$$
In the same way, $\bar a = \dfrac{A\,G(-j\omega)}{-2j}$.

**Step 3: write $G(j\omega)$ as size and angle.** Let $G(j\omega) = M e^{j\phi}$, where $M = |G(j\omega)|$ and $\phi = \angle G(j\omega)$. A transfer function has real coefficients, so $G(-j\omega)$ is the mirror image (conjugate): $M e^{-j\phi}$.

**Step 4: add the two input terms.** They invert to $a e^{j\omega t} + \bar a e^{-j\omega t}$:
$$c_{ss}(t) = \frac{AM}{2j}\left(e^{j(\omega t + \phi)} - e^{-j(\omega t + \phi)}\right) = AM\sin(\omega t + \phi)$$
using $\dfrac{e^{jx} - e^{-jx}}{2j} = \sin x$.

So what is left after the transient is a sine of the **same $\omega$** (it came from the input's own poles, so it can only have the input's frequency), with its size multiplied by $M$ and its angle shifted by $\phi$. The system can change only *how much* and *when*, never *how fast*.

```definition
**Frequency response:** the steady-state output of a stable system when the input is a sinusoid, as the frequency is varied. For an input $A\sin\omega t$, the steady-state output is
$$A\,|G(j\omega)|\,\sin\big(\omega t + \angle G(j\omega)\big)$$
Get $G(j\omega)$ by putting $s = j\omega$ in the transfer function.
```

Only the **amplitude** and **phase** change; the frequency stays the same. The system must be **stable**: if it had a pole in the right half-plane, its "transient" would grow, not die, and there would be no steady sine to talk about.

```example Full response of a first-order system to a sine
:::given
$G(s) = \dfrac{1}{1 + s}$, input $r(t) = \sin t$ switched on at $t = 0$, system at rest.
:::find
The complete output $c(t)$, and which part is left after a few seconds.
:::idea At first there is a dying part, then only the sine remains, smaller and later.
:::step Transform of the input ($\omega = 1$)
$R(s) = \dfrac{1}{s^2 + 1}$
:::step Output
$C(s) = \dfrac{1}{(s + 1)(s^2 + 1)}$
:::step Partial fractions: try $\dfrac{P}{s + 1} + \dfrac{Qs + R}{s^2 + 1}$; cover-up at $s = -1$
$P = \dfrac{1}{(-1)^2 + 1} = \dfrac{1}{2}$
:::step Match the $s^2$ terms of $P(s^2 + 1) + (Qs + R)(s + 1) = 1$
$P + Q = 0$, so $Q = -\dfrac{1}{2}$
:::step Match the constant terms
$P + R = 1$, so $R = \dfrac{1}{2}$
:::step Invert each part
$c(t) = \dfrac{1}{2}e^{-t} - \dfrac{1}{2}\cos t + \dfrac{1}{2}\sin t$
:::step Join the sine and cosine: $\dfrac{1}{2}\sin t - \dfrac{1}{2}\cos t$, size $= \sqrt{0.25 + 0.25}$
$\sqrt{0.5} = 0.707$
:::step Its angle: $\tan^{-1}\dfrac{-0.5}{0.5}$
$-45^\circ$
:::step So
$c(t) = \fx{0.5e^{-t}} + \ans{0.707\sin(t - 45^\circ)}$
:::step At $t = 4$ s, the transient part is $0.5e^{-4}$
$0.5\times0.018 = 0.009$
:::answer
$c(t) = 0.5e^{-t} + 0.707\sin(t - 45^\circ)$. The first part is the transient and is under 0.01 after 4 s; the second part is the steady sine.
Sense check: at $t = 0$, $c = 0.5 + 0.707\sin(-45^\circ) = 0.5 - 0.5 = 0$ ✓ (the system started at rest).
:::more **Jumping on a moving merry-go-round:** at first you stumble, then you go round with it.

**Wrong turns**
- The dying part ½e^(−t) forgotten, though "complete output" is asked.
- R = −½: then c(0) would not be 0. Check: ½ − ½ + 0 = 0 ✓.
- Angle +45°.

**Size of the stumble:** ½ at the start, 0.018 after 4 s: gone.

**Second way for the lasting part:** put s = j1 (next example): 0.707 at −45° ✓. So the long way is needed only when the start is asked.

**Can one switch on without a dying part?** Yes: at the moment when the lasting part itself is zero: input sin(t + 45°): c = 0.707 sin t ✓. In power systems this is the choice of the switching moment: a coil switched at the right angle has no dc offset; at the wrong one the first peak is nearly double.

**General rule:** transient = poles of G; steady part = poles of the input.
:::remember **Steady state = the sine through G(jω).**
```

![The total output starts at zero; the transient part dies and only the steady sine is left](fig:ct5-transient-dies)

Now the short way, which is what exams want. We do not need the transient at all; we only put $s = j\omega$.

```example Output of a first-order system (short way)
:::given
$\dfrac{C(s)}{R(s)} = \dfrac{1}{1 + s}$, input $r(t) = \sin t$.
:::find
Steady-state output.
:::idea The short way: put jω in for s.
:::step Put $s = j1$
$T(j1) = \dfrac{1}{1 + j}$
:::step Magnitude: $\dfrac{1}{\sqrt{1^2 + 1^2}}$
$\dfrac{1}{\sqrt2} = 0.707$
:::step Phase: $0 - \tan^{-1}\dfrac{1}{1}$
$-45^\circ$
:::answer
**$c(t) = 0.707\sin(t - 45^\circ)$**, the same as the long way gave. The output is smaller and $45^\circ$ late (that is $45/360$ of a cycle, or $0.785$ s at this frequency).
:::more **Only two questions to ask:** how much smaller, how much later?

**Wrong turns**
- 0.5: |1 + j| = 2.
- +45°.
- sin(t − 0.785) and sin(t − 45°) thought different: the same ✓.
- cos in place of sin: the kind of the input stays.

**With other inputs**

| input | output |
|---|---|
| 5 sin t | 3.54 sin(t − 45°) |
| sin 10t | 0.0995 sin(10t − 84°) |
| 3 | 3 |
| 3 + sin t | 3 + 0.707 sin(t − 45°) |

✓ each tone alone, then add.

**Circuit:** RC with τ = 1 s.

**A frequent variant:** "output is A sin(ωt − 60°): find ω": tan⁻¹ω = 60°: 1.73 rad/s, A = 0.5 ✓.

**Closed or open?** Read carefully which function is given: C/R here is already the closed loop. If G = 1/s in unity feedback is given, first form G/(1 + G) = 1/(s + 1) ✓.
:::remember **Size × |G|, angle + ∠G.**
```

![The output is the same sine, made smaller and shifted later](fig:ct5-sine)

## Seeing $G(j\omega)$ as arrows from poles and zeros

Write $G(s)$ in factor form, $G(s) = K\dfrac{(s - z_1)(s - z_2)\cdots}{(s - p_1)(s - p_2)\cdots}$, where the $z$'s are the zeros and the $p$'s are the poles. Each factor $(j\omega - p)$ is a complex number. On the s-plane it is simply **an arrow from the pole $p$ to the point $j\omega$** on the imaginary axis.

So, as we slide the point $j\omega$ up the imaginary axis:
- $|G(j\omega)| = K\times\dfrac{\text{product of arrow lengths from the zeros}}{\text{product of arrow lengths from the poles}}$;
- $\angle G(j\omega) = (\text{sum of angles of arrows from zeros}) - (\text{sum of angles of arrows from poles})$.

Check it on $1/(1 + s)$: the pole is at $-1$. At $\omega = 1$ the arrow from $-1$ to $j1$ has length $\sqrt2$ and points up at $45^\circ$. So $|G| = 1/\sqrt2$ and $\angle G = -45^\circ$, exactly as before.

This picture explains two things at a glance:
- **A zero on the $j\omega$ axis blocks that frequency.** When $j\omega$ reaches the zero, the arrow from the zero has length zero, so $|G| = 0$.
- **A pole close to the $j\omega$ axis gives a peak.** When $j\omega$ passes near it, the arrow from that pole becomes very short, and dividing by a short length gives a big $|G|$. This is resonance.

![Arrows from the zeros and poles to the point jω: a zero on the axis gives a notch, a pole near the axis gives a peak](fig:ct5-pole-vectors)

```example Notch at 3 rad/s
:::given
$G(s) = \dfrac{(s^2 + 9)(s + 2)}{(s + 1)(s + 3)(s + 4)}$, input $\sin\omega t$.
:::find
Frequency at which the steady-state output is zero.
:::idea A zero right on the axis swallows just this frequency.
:::step At $s = j\omega$, the factor $s^2 + 9$ becomes $(j\omega)^2 + 9$
$9 - \omega^2$
:::step Zero when $9 - \omega^2 = 0$
$\omega = 3$ rad/s
:::answer
**3 rad/s**. The zeros of $s^2 + 9$ are $\pm j3$, right on the $j\omega$ axis, so an input of 3 rad/s is blocked completely. The poles are all in the left half-plane, so the system is stable and the answer is meaningful.
:::more **A deaf spot:** on just one tone the system does not answer.

**Wrong turns**
- 9.
- √(9 + 4).
- −2 from s + 2: a zero on the real axis swallows no sine.

**Near the notch:** at 2.9: 9 − 8.41 = 0.59: small: the band around it is weak too.

**DC gain:** 18/12 = 1.5: at dc it lives ✓.

**Phase:** jumps by 180° at 3.

**Practice:** "zero steady output for sin 3t" in a disturbance: one puts the **pole** s² + 9 into the controller: then the disturbance vanishes at the output: "internal model": resonant controller of grid inverters ✓ the mirror thought.

**Test of the stability condition:** if a pole were at +1, the answer "3" would have no meaning.

**Input cos 3t with a dying part:** at the start still something is seen, then zero.
:::remember **s² + ω₀² on top: notch at ω₀.**
```

## Bandwidth: how far up in frequency the system follows

Most control systems pass slow signals well and fail to follow fast ones, just as a heavy car cannot follow a steering wheel shaken left and right very fast. The **bandwidth** says where "fast" begins.

```definition
- **Bandwidth $\omega_b$** (rad/s): the frequency at which the closed-loop gain $|T(j\omega)|$ falls to $\dfrac{1}{\sqrt2} = 0.707$ of its low-frequency value. In decibels that is a fall of 3 dB, since $20\log_{10}0.707 = -3$ dB.
- Why 0.707? At that gain the **output power** (which goes as amplitude squared) is **half** the low-frequency power: $0.707^2 = 0.5$. So the bandwidth is also called the half-power frequency.
```

### First-order system: $\omega_b = 1/T$

Take $T(s) = \dfrac{1}{1 + sT}$, where $T$ is the **time constant** in seconds (the same $\tau$ as in the time-response chapter). Put $s = j\omega$:
$$|T(j\omega)| = \frac{1}{\sqrt{1 + \omega^2T^2}}$$
At low frequency this is 1. Set it equal to $1/\sqrt2$:
$$\sqrt{1 + \omega^2T^2} = \sqrt2 \;\Rightarrow\; 1 + \omega^2T^2 = 2 \;\Rightarrow\; \omega^2T^2 = 1 \;\Rightarrow\; \omega_b = \frac{1}{T}$$

A small time constant (fast system) gives a large bandwidth. A sluggish system with $T = 10$ s follows only signals slower than about $0.1$ rad/s.

```example Bandwidth and rise time of a first-order system
:::given
$T(s) = \dfrac{1}{1 + 0.1s}$.
:::find
Bandwidth, and the 10–90 % rise time of its step response.
:::idea Quick in time means wide in frequency.
:::step Time constant
$T = 0.1$ s
:::step $\omega_b = 1/T$
$1/0.1 = 10$ rad/s
:::step Rise time of a first-order system $t_r = 2.2T$
$2.2\times0.1 = 0.22$ s
:::step Product
$\omega_b\times t_r = 10\times0.22 = 2.2$
:::answer
**$\omega_b = 10$ rad/s, $t_r = 0.22$ s.** The product $\omega_b t_r = 2.2$ for every first-order system, because $\omega_b = 1/T$ and $t_r = 2.2T$.
:::more **A quick typist has a wide keyboard of tones.**

**Wrong turns**
- ω_b = 0.1.
- t_r = 0.1 or 4T = 0.4 (that is settling).
- In Hz: 1.59 Hz: × t_r = 0.35 ✓: the scope rule: bandwidth (Hz) × rise time = 0.35.

**Where does 2.2 come from?** e^(−t/T) from 0.9 to 0.1: ln 9 = 2.197 ✓.

**Change one thing:** T halved: bandwidth 20, rise 0.11 s.

**For second order** roughly the same: ω_b t_r ≈ 2 to 3.

**With feedback:** G = K/(1 + sT): closed loop bandwidth (1 + K)/T: gain falls, speed rises: product constant: op-amp gain-bandwidth ✓ link to electronics.

**Why not endlessly wide?** Noise also comes through, and motors saturate.

**Quick reading of data sheets:** a 100 MHz scope shows edges down to 3.5 ns ✓.
:::remember **ω_b = 1/T, t_r = 2.2T.**
```

### Bandwidth and rise time go together

Why should a system that passes high frequencies also rise fast? Think of a step input as a sum of sines. The sudden **edge** of the step is made of the **high-frequency** sines. A system with a small bandwidth throws those away, so the edge comes out rounded and slow. A system with a large bandwidth keeps them, so the edge stays sharp.

![Four times the bandwidth gives one quarter of the rise time](fig:ct5-bandwidth-risetime)

For a first-order system the product is exactly $\omega_b t_r = 2.2$. For second-order systems it stays roughly constant too (about 2 to 3.5, depending on $\zeta$ and on which rise-time definition you use). The exact number matters less than the rule: **double the bandwidth, halve the rise time.**

The price: noise (hiss from sensors, ripple) is mostly high frequency. A wide bandwidth lets more of it through. So bandwidth is a trade-off between speed and noise.

## The second-order system: resonance

Now the standard second-order closed loop from the time-response chapter:
$$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$$
where $\omega_n$ is the **natural frequency** (rad/s) and $\zeta$ (zeta) is the **damping ratio** (no unit; $\zeta = 0.5$ means half the damping needed to stop all overshoot).

Put $s = j\omega$, and use $j^2 = -1$:
$$T(j\omega) = \frac{\omega_n^2}{\omega_n^2 - \omega^2 + j\,2\zeta\omega_n\omega}$$
Divide top and bottom by $\omega_n^2$ and call $u = \omega/\omega_n$ (the **normalised frequency**: $u = 1$ means $\omega = \omega_n$):
$$T(j\omega) = \frac{1}{(1 - u^2) + j\,2\zeta u}, \qquad |T| = \frac{1}{\sqrt{(1 - u^2)^2 + (2\zeta u)^2}}, \qquad \angle T = -\tan^{-1}\frac{2\zeta u}{1 - u^2}$$

### Where is the peak? A parabola does the work

$|T|$ is biggest where the thing under the square root is smallest. Call it $D$ and write $x = u^2$ (a positive number):
$$D = (1 - x)^2 + 4\zeta^2x = x^2 - 2x + 1 + 4\zeta^2x = x^2 - (2 - 4\zeta^2)x + 1$$

This is an upward parabola in $x$. A parabola $x^2 - bx + c$ has its lowest point at $x = b/2$. Here $b = 2 - 4\zeta^2$, so the lowest point is at
$$x_r = 1 - 2\zeta^2 \;\Rightarrow\; u_r = \sqrt{1 - 2\zeta^2} \;\Rightarrow\; \omega_r = \omega_n\sqrt{1 - 2\zeta^2}$$

The lowest value of $D$ there: $1 - x_r = 2\zeta^2$, so
$$D_{min} = (2\zeta^2)^2 + 4\zeta^2(1 - 2\zeta^2) = 4\zeta^4 + 4\zeta^2 - 8\zeta^4 = 4\zeta^2(1 - \zeta^2)$$
$$M_r = \frac{1}{\sqrt{D_{min}}} = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}$$

**Why no peak for $\zeta \ge 0.707$?** The lowest point $x_r = 1 - 2\zeta^2$ must be a positive number, because $x = u^2$. That needs $2\zeta^2 < 1$, that is $\zeta < 1/\sqrt2 = 0.707$. If $\zeta \ge 0.707$, the bottom of the parabola lies at $x \le 0$, which no real frequency can reach. For every real frequency $D$ is then only rising, so $|T|$ only falls from its value 1 at $\omega = 0$. No hump.

**What happens exactly at $\omega = \omega_n$?** Put $u = 1$: the real part $1 - u^2$ is zero, so $T = \dfrac{1}{j2\zeta}$. Its size is $\dfrac{1}{2\zeta}$ and its angle is $-90^\circ$, whatever $\zeta$ is.

![|T| against ω/ωn for several ζ: the peak shrinks and moves left as ζ rises](fig:ct5-resonance-curves)

### The bandwidth of the second-order system

Set $|T| = 1/\sqrt2$, that is $D = 2$:
$$x^2 - (2 - 4\zeta^2)x + 1 = 2 \;\Rightarrow\; x^2 - (2 - 4\zeta^2)x - 1 = 0$$
Solve the quadratic and keep the positive root (a frequency squared cannot be negative):
$$x = (1 - 2\zeta^2) + \sqrt{(1 - 2\zeta^2)^2 + 1}$$
Open the bracket under the root: $(1 - 2\zeta^2)^2 + 1 = 4\zeta^4 - 4\zeta^2 + 2$. Since $\omega_b = \omega_n\sqrt x$:

```formula
For a standard second-order system $\dfrac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$:
$$M_r = \frac{1}{2\zeta\sqrt{1 - \zeta^2}}, \qquad \omega_r = \omega_n\sqrt{1 - 2\zeta^2}\quad(\zeta < 0.707)$$
$$\omega_b = \omega_n\sqrt{1 - 2\zeta^2 + \sqrt{4\zeta^4 - 4\zeta^2 + 2}}$$
- For $\zeta \ge 0.707$: no resonant peak ($M_r = 1$ at $\omega = 0$).
- At $\omega = \omega_n$: $|T| = \dfrac{1}{2\zeta}$, phase $= -90^\circ$.
```

A few values make it real:

| $\zeta$ | $M_r$ | $\omega_r/\omega_n$ | $\omega_b/\omega_n$ |
|---|---|---|---|
| 0.1 | 5.03 | 0.99 | 1.54 |
| 0.3 | 1.75 | 0.91 | 1.45 |
| 0.5 | 1.15 | 0.71 | 1.27 |
| 0.707 | 1 (no peak) | 0 | 1.00 |
| 1.0 | 1 (no peak) | 0 | 0.64 |

So the bandwidth always lies between about $0.64\,\omega_n$ and $1.55\,\omega_n$. **Bandwidth rises in proportion to $\omega_n$**, and falls a little as $\zeta$ rises.

```definition
- **Resonant peak $M_r$:** the maximum value of $|T(j\omega)|$ (closed loop).
- **Resonant frequency $\omega_r$:** where the peak occurs.
- **Bandwidth $\omega_b$:** the frequency where $|T|$ falls to $0.707$ (−3 dB) of its low-frequency value.
```

```remember
- Larger **bandwidth** → faster response (smaller rise time), but more noise.
- Larger **$M_r$** → smaller $\zeta$ → more overshoot in the step response.
- First-order $\dfrac{1}{1 + sT}$: bandwidth $= 1/T$.
- $\omega_r < \omega_n$ always, and $\omega_r$ is a little below the damped frequency $\omega_d = \omega_n\sqrt{1 - \zeta^2}$.
```

```example Resonant peak
:::given
$\zeta = 0.4$, $\omega_n = 10$ rad/s.
:::find
$M_r$, $\omega_r$ and the bandwidth.
:::idea With little damping it rocks up at its own frequency, like a swing.
:::step $\zeta^2$
$0.4\times0.4 = 0.16$
:::step $\sqrt{1 - 0.16}$
$\sqrt{0.84} = 0.9165$
:::step $M_r = 1/(2\times0.4\times0.9165)$
$1/0.7332 = 1.364$
:::step In dB: $20\log1.364$
$2.7$ dB
:::step $\omega_r = 10\sqrt{1 - 2\times0.16}$
$10\sqrt{0.68} = 8.25$ rad/s
:::step Bandwidth: $4\zeta^4 = 4\times0.0256$
$0.1024$
:::step $4\zeta^4 - 4\zeta^2 + 2 = 0.1024 - 0.64 + 2$
$1.4624$, root $= 1.2093$
:::step $1 - 2\zeta^2 + 1.2093 = 0.68 + 1.2093$
$1.8893$
:::step $\omega_b = 10\sqrt{1.8893}$
$10\times1.3745 = 13.7$ rad/s
:::answer
**$M_r = 1.36$ (2.7 dB) at $\omega_r = 8.25$ rad/s; $\omega_b \approx 13.7$ rad/s.** Sense check: $\zeta = 0.4 < 0.707$, so a peak must exist ✓, and $\omega_r$ is below $\omega_n = 10$ ✓.
:::more **A swing likes its own rhythm,** but friction moves the best rhythm a little lower.

**Wrong turns**
- 1/(2ζ) = 1.25: value **at** ω_n: the peak is a bit higher and earlier ✓.
- ω_r = ω_d = 9.17: another formula: √(1 − ζ²).
- 13.7 for all ζ.

**Three neighbours to keep apart**

| | formula | here |
|---|---|---|
| ω_n | | 10 |
| ω_d (time) | √(1 − ζ²) | 9.17 |
| ω_r (frequency) | √(1 − 2ζ²) | 8.25 |

✓ order always ω_r < ω_d < ω_n.

**Links:** ζ = 0.707: no peak, ω_b = ω_n. For ζ = 0.4: overshoot 25%.

**Same formula in circuits:** peak voltage at C: Q/√(1 − 1/4Q²) with Q = 1.25 ✓ resonance chapter.

**Good design:** M_r between 1.1 and 1.5.

**Bandwidth formula** is too long for memory: rough: ω_b ≈ ω_n(1.85 − 1.19ζ) = 13.7 ✓.
:::remember **M_r = 1/(2ζ√(1 − ζ²)), ω_r = ω_n√(1 − 2ζ²).** Only for ζ < 0.707.
```

```example From the peak back to the overshoot
:::given
A unity-feedback second-order system has a resonant peak $M_r = 1.25$.
:::find
$\zeta$ and the step-response peak overshoot.
:::idea A peak in frequency tells of an overshoot in time.
:::step $2\zeta\sqrt{1 - \zeta^2} = 1/M_r$
$1/1.25 = 0.8$
:::step Square both sides: $4\zeta^2(1 - \zeta^2) = 0.64$. Let $y = \zeta^2$
$4y - 4y^2 = 0.64$
:::step Rearrange
$y^2 - y + 0.16 = 0$
:::step Smaller root (the larger one gives $\zeta > 0.707$, which has no peak)
$y = \dfrac{1 - \sqrt{1 - 0.64}}{2} = \dfrac{1 - 0.6}{2} = 0.2$
:::step $\zeta = \sqrt{0.2}$
$0.447$
:::step Overshoot $= e^{-\pi\zeta/\sqrt{1 - \zeta^2}}$; $\sqrt{1 - 0.2} = 0.894$
$\dfrac{\pi\times0.447}{0.894} = 1.571$
:::step $e^{-1.571}$
$0.208$
:::answer
**$\zeta \approx 0.45$, overshoot $\approx 21\%$.** A peak of 25 % in the frequency domain goes with an overshoot of about 21 % in the time domain: the two ways of looking agree.
:::more **From the echo to the size of the cave.**

**Wrong turns**
- y = 0.8: ζ = 0.894: no peak at all there.
- 25% as the overshoot.
- M_r = 1/(2ζ): ζ = 0.4: rough: 25% overshoot.

**Quick way with an angle:** sin 2θ = 1/M_r with ζ = sin θ: 2 sin θ cos θ = 0.8: 2θ = 53.13°: θ = 26.57°: ζ = 0.447 ✓ elegant: 3-4-5 again.

**What else follows?** ω_r/ω_n = √0.6 = 0.775; PM about 45 to 48°.

**Table**

| M_r | ζ | overshoot |
|---|---|---|
| 1.04 | 0.6 | 9.5% |
| 1.25 | 0.447 | 21% |
| 1.67 | 0.32 | 35% |
| 2.55 | 0.2 | 53% |

**M_r = √2 or less** is the usual wish.

**In the lab** the frequency test is safer than a step: small signal, no bang.
:::remember **M_r → ζ → M_p. Take the smaller root.**
```

## Minimum-phase, all-pass and time delay

Two different systems can have **exactly the same magnitude plot** and still behave differently. The difference shows only in the phase.

### Mirror-image zeros: same size, different phase

Put a zero at $-2$ in one system and at $+2$ (mirror image, in the right half-plane) in another. Draw the arrow from each zero to the point $j\omega$. The two arrows are mirror images, so they are **always the same length**. The magnitudes are therefore identical at every frequency.

The angles are not. The arrow from $-2$ starts pointing right ($0^\circ$) and tilts up towards $+90^\circ$: a phase **lead**. The arrow from $+2$ starts pointing left and tilts up the other way. Written as $(1 - s/2)$, its angle is $-\tan^{-1}(\omega/2)$: it goes from $0^\circ$ to $-90^\circ$, a phase **lag**. The right-half-plane zero turns $+90^\circ$ of lead into $-90^\circ$ of lag.

![Mirror-image zeros give the same magnitude but very different phase](fig:ct5-minphase)

That is the reason for the name. Among all systems with the same magnitude plot, the one with every pole and zero in the left half-plane has the **least** phase lag: it is **minimum-phase**. For such a system the phase is tied to the magnitude slope (a slope of $-20$ dB/decade goes with about $-90^\circ$), so the phase can be found from the magnitude plot alone. For a non-minimum-phase system it cannot.

### All-pass: a zero that cancels the pole's size

Now put a pole at $-a$ and a zero at $+a$:
$$G(s) = \frac{1 - s/a}{1 + s/a}$$
The arrow from the zero and the arrow from the pole are mirror images, so their lengths are equal and $|G(j\omega)| = 1$ at **every** frequency (0 dB, flat). Every sine passes at full size: hence "all-pass". But the phase is the zero's lag plus the pole's lag:
$$\angle G = -\tan^{-1}\frac{\omega}{a} - \tan^{-1}\frac{\omega}{a} = -2\tan^{-1}\frac{\omega}{a}$$
It goes from $0^\circ$ to $-180^\circ$, passing $-90^\circ$ at $\omega = a$. It changes the timing of every sine without changing its size.

### Time delay: lag that never stops growing

A conveyor belt, a long pipe of hot water, or a signal sent over a network delays the input by a fixed time $T$ seconds: $c(t) = r(t - T)$. The Laplace transform of this is $e^{-sT}$.

Put $s = j\omega$: $e^{-j\omega T}$. Its size is $|e^{-j\omega T}| = 1$ (a delay does not make anything smaller) and its angle is $-\omega T$ radians.

Why does the lag grow with $\omega$? One cycle takes $2\pi/\omega$ seconds. A fixed delay of $T$ seconds is the fraction $\dfrac{T}{2\pi/\omega} = \dfrac{\omega T}{2\pi}$ of a cycle, which is $\omega T$ radians. Faster sines have shorter cycles, so the same delay is a bigger part of each cycle. There is no limit: at high enough $\omega$ the lag passes $-360^\circ$, $-720^\circ$ and so on.

![All-pass and time delay: both have 0 dB at every frequency, but the all-pass lag stops at −180° and the delay lag grows forever](fig:ct5-allpass-delay)

```definition
- **Minimum-phase:** all poles and zeros in the left half-plane. For a given magnitude plot it has the least phase lag, and the phase can be found from the magnitude.
- **Non-minimum phase:** at least one zero (or pole) in the right half-plane, or a time delay.
- **All-pass:** $\dfrac{1 - s/a}{1 + s/a}$: magnitude **1 at all frequencies**, phase $= -2\tan^{-1}(\omega/a)$, going from $0$ to $-180^\circ$.
- **Time delay** $e^{-sT}$: magnitude 1, phase $= -\omega T$ radians (grows without limit).
```

```example Phase of a delay and of an all-pass
:::given
A delay $e^{-0.1s}$, and an all-pass $\dfrac{1 - s/10}{1 + s/10}$, both at $\omega = 10$ rad/s.
:::find
The magnitude and phase of each.
:::idea Both let the size through and only turn. The delay turns on and on, the all-pass at most 180°.
:::step Delay: $\omega T = 10\times0.1$
$1$ rad
:::step In degrees: $1\times57.3$
$-57.3^\circ$, magnitude 1
:::step All-pass: $\omega/a = 10/10$
$1$
:::step $-2\tan^{-1}1 = -2\times45^\circ$
$-90^\circ$, magnitude 1
:::answer
**Delay: 0 dB, $-57.3^\circ$. All-pass: 0 dB, $-90^\circ$.** At $\omega = 100$ the delay gives $-573^\circ$ but the all-pass only about $-169^\circ$: the delay keeps going, the all-pass stops at $-180^\circ$.
:::more **Two messengers who change no word of the letter,** only its time of arrival.

**Wrong turns**
- −1°: radian taken as degree.
- All-pass −45°: only once.
- dB other than 0.

**Low frequency:** delay −ωT; all-pass −2ω/a = −0.2ω: so this all-pass imitates a delay of 0.2 s ✓ (Padé). For a delay of 0.1 s take a = 20.

**Why are both dangerous?** In a Bode size plot they are invisible! Two plants with the same size plot, but another phase: "minimum phase" is the one with the least lag ✓. From the size plot alone G can only be found for minimum phase.

**Gain margin with a delay:** the phase passes −180° again and again: at least one crossover: so each loop with a delay has a limit of gain.

**Where?** Rolling mill thickness meter 2 m behind the rolls; network control; hot water pipe.
:::remember **Delay: −ωT·57.3°.**
```

## How the exam asks it

```remember
- Put $s = j\omega$: output amplitude $= A|G(j\omega)|$, phase shift $= \angle G(j\omega)$; frequency unchanged. The system must be stable.
- The same-frequency result comes from the input's own poles at $\pm j\omega$; the system's poles give only a transient that dies.
- $|G|$ = product of arrow lengths from zeros ÷ product from poles; zeros at $\pm j\omega_0$ block that frequency completely.
- $M_r = 1/(2\zeta\sqrt{1-\zeta^2})$ and $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$ for $\zeta < 0.707$; no peak for $\zeta \ge 0.707$; $|T(j\omega_n)| = 1/(2\zeta)$.
- Bandwidth: $1/T$ (first order); between $0.64\omega_n$ and $1.55\omega_n$ (second order), rising with $\omega_n$. $\omega_b\,t_r \approx$ constant.
- All-pass and delay: flat 0 dB; all-pass lag stops at $-180^\circ$, delay lag $\omega T$ grows forever.
```

```watchout
- $\omega$ is in rad/s. If a question gives $f$ in Hz, use $\omega = 2\pi f$ first.
- The bandwidth is read from the **closed-loop** $|T|$, not from the open-loop $G$.
- $\omega_r = \omega_n\sqrt{1 - 2\zeta^2}$ (with a 2), not $\omega_n\sqrt{1 - \zeta^2}$ (that is $\omega_d$ of the step response).
```

**Typical GATE-style question:** For $G(s) = 1/(s+1)$ and input $\sin t$, the steady-state output is (A) $\sin t$ (B) $0.707\sin(t - 45^\circ)$ (C) $0.5\sin(t - 90^\circ)$ (D) $0.707\sin(t + 45^\circ)$. Answer: (B).
