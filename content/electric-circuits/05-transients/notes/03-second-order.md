## Two stores: now the energy can swing

In topic 2 the circuit had one store, and every quantity crept towards its final value along one exponential, like tea cooling. Now put **both** an inductor and a capacitor in the circuit. Something new can happen: energy can **swing back and forth** between them.

Think of a mass hanging on a spring, sitting in a pot of oil.
- The **mass** has inertia: once moving, it wants to keep moving. That is the **inductor** (its current, like the mass's speed, cannot change suddenly; it stores energy $\tfrac12Li^2$ like kinetic energy $\tfrac12mv^2$).
- The **spring** stores energy when stretched and pushes back. That is the **capacitor** (it stores $\tfrac12Cv^2$, like the spring's $\tfrac12kx^2$).
- The **oil** turns motion into heat. That is the **resistor**.

Pull the mass down and let go. With thin oil, it bounces up and down many times before it settles: energy passes from spring to mass and back, losing a little to the oil each time. With thick oil (honey), it creeps slowly back without ever bouncing. In between there is a just-right thickness where it returns as fast as possible without overshooting. These are exactly the three kinds of response of an RLC circuit.

Because the circuit equation now contains a **second** derivative, these are called **second-order circuits**.

![Series RLC (one current, KVL) and parallel RLC (one voltage, KCL)](fig:ec5-rlc-circuits)

## Series RLC: writing the equation

Take picture (a): a DC source $V$ switched at $t = 0$ onto $R$, $L$ and $C$ in series. One current $i$ flows through all three. **KVL**:

$$V = v_R + v_L + v_C = Ri + L\frac{di}{dt} + v_C$$

Choose the capacitor voltage $v_C$ as the unknown (it is a state variable, so we know its starting value). The same current flows into C, so $i = C\dfrac{dv_C}{dt}$, and then $\dfrac{di}{dt} = C\dfrac{d^2v_C}{dt^2}$. Substitute both:

$$V = RC\frac{dv_C}{dt} + LC\frac{d^2v_C}{dt^2} + v_C$$

Divide through by $LC$ to make the first term clean:

$$\frac{d^2v_C}{dt^2} + \frac RL\frac{dv_C}{dt} + \frac{1}{LC}v_C = \frac{V}{LC}$$

(If we use $i$ as the unknown instead, write $v_C = \frac1C\int i\,dt$, differentiate KVL once, and get $\dfrac{d^2i}{dt^2} + \dfrac RL\dfrac{di}{dt} + \dfrac{1}{LC}i = 0$. The left side has the same shape, so it gives the same behaviour.)

**Final value.** As $t \to \infty$ everything settles, so both derivatives are 0 and $v_C(\infty) = V$. (This agrees with topic 1: C is an open in DC steady state, so no current flows, no drop on R or L, and the whole $V$ sits on C.)

**Transient part.** Write $v_C = V + v_t$, where $v_t$ is the part that must die out. Substituting, the $V$ terms cancel and

$$\frac{d^2v_t}{dt^2} + \frac RL\frac{dv_t}{dt} + \frac{1}{LC}v_t = 0$$

## Trying an exponential: the characteristic equation

In topic 2 the solution was an exponential. So try $v_t = Ae^{st}$ here, where $s$ is a number to be found (unit 1/second). Its derivatives are easy: $\dfrac{dv_t}{dt} = sAe^{st}$ and $\dfrac{d^2v_t}{dt^2} = s^2Ae^{st}$. Substitute:

$$Ae^{st}\left(s^2 + \frac RLs + \frac{1}{LC}\right) = 0$$

$Ae^{st}$ is never zero (unless there is no transient at all), so the bracket must be zero:

```formula
**Characteristic equation of series RLC:**
$$s^2 + \frac RLs + \frac{1}{LC} = 0$$
```

Its two roots, by the quadratic formula, are

$$s_{1,2} = -\frac{R}{2L} \pm \sqrt{\left(\frac{R}{2L}\right)^2 - \frac{1}{LC}}$$

Two numbers keep appearing here, so we name them.

```definition
- **Damping factor** (neper frequency) $\alpha = \dfrac{R}{2L}$, unit 1/s (nepers per second). It measures how fast the energy is being burnt.
- **Undamped natural frequency** $\omega_0 = \dfrac{1}{\sqrt{LC}}$, unit rad/s. The frequency at which an LC circuit with no resistance would swing for ever. (Also written $\omega_n$.)
- **Damping ratio** $\zeta = \dfrac{\alpha}{\omega_0}$ (Greek "zeta"), no unit. It compares the two.
Example: $R = 10\ \Omega$, $L = 1$ mH, $C = 10\ \mu$F give $\alpha = 5000$ /s, $\omega_0 = 10\,000$ rad/s, $\zeta = 0.5$.
```

With these names the characteristic equation is $s^2 + 2\alpha s + \omega_0^2 = 0$, the roots are $s = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$, and (dividing by $\omega_0^2$ inside) the equation has the same form as in Control Systems, $s^2 + 2\zeta\omega_ns + \omega_n^2 = 0$.

Work out $\zeta$ for the series circuit:

$$\zeta = \frac{\alpha}{\omega_0} = \frac{R}{2L}\times\sqrt{LC} = \frac R2\cdot\frac{\sqrt{L}\sqrt{C}}{L} = \frac R2\sqrt{\frac CL}$$

```formula
**Series RLC:**
$$\alpha = \frac{R}{2L}, \qquad \omega_0 = \frac{1}{\sqrt{LC}}, \qquad \zeta = \frac{\alpha}{\omega_0} = \frac R2\sqrt{\frac CL}$$
**Critical resistance** ($\zeta = 1$): $\quad R_{cr} = 2\sqrt{\dfrac LC}$
```

## The three cases

Everything depends on the square root $\sqrt{\alpha^2 - \omega_0^2}$: is the number inside positive, zero or negative? In other words, is the burning ($\alpha$) stronger than, equal to, or weaker than the swinging ($\omega_0$)?

![Where the two roots sit for each amount of damping](fig:ec5-roots)

**Case 1: $\alpha > \omega_0$ ($\zeta > 1$), overdamped.** The square root is real, so there are **two different real, negative roots** $s_1$ and $s_2$. The transient is a sum of two decaying exponentials:
$$v_C = V + A_1e^{s_1t} + A_2e^{s_2t}$$
No oscillation. The slower root (the one closer to zero) controls how long it takes, so a very large R makes the response **slow**. This is the honey.

**Case 2: $\alpha = \omega_0$ ($\zeta = 1$), critically damped.** The square root is zero, so both roots are the same: $s = -\alpha$ twice. One exponential $Ae^{-\alpha t}$ is not enough, because we need two free constants for two starting conditions. The second solution is $te^{-\alpha t}$. (Check: with $x = te^{-\alpha t}$, $x' = e^{-\alpha t}(1 - \alpha t)$ and $x'' = e^{-\alpha t}(\alpha^2t - 2\alpha)$; then $x'' + 2\alpha x' + \alpha^2x = e^{-\alpha t}[\alpha^2t - 2\alpha + 2\alpha - 2\alpha^2t + \alpha^2t] = 0$ ✓.) So
$$v_C = V + (A_1 + A_2t)e^{-\alpha t}$$
This is the **fastest response with no overshoot**: the just-right oil.

**Case 3: $\alpha < \omega_0$ ($\zeta < 1$), underdamped.** The number under the root is negative, so the roots are complex: $s = -\alpha \pm j\omega_d$, where
$$\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}$$
is the **damped natural frequency** (rad/s). Using Euler's formula $e^{jx} = \cos x + j\sin x$, the two complex exponentials combine into real cosines and sines:
$$v_C = V + e^{-\alpha t}\left(B_1\cos\omega_dt + B_2\sin\omega_dt\right)$$
An oscillation at $\omega_d$ inside a shrinking envelope $e^{-\alpha t}$: the thin oil. The **real part** $\alpha$ of the root sets how fast the swing dies; the **imaginary part** $\omega_d$ sets how fast it swings.

**Case 4: $R = 0$ ($\alpha = 0$, $\zeta = 0$), undamped.** Roots $\pm j\omega_0$ on the imaginary axis. Nothing burns the energy, so it swings for ever at $\omega_0$.

![Step response of a series RLC for different damping: same L and C, only R changed](fig:ec5-damping)

```formula
| Condition (series RLC) | $\zeta$ | Name | Roots | Response |
|---|---|---|---|---|
| $R > 2\sqrt{L/C}$ | $> 1$ | overdamped | two real, unequal | two exponentials; slow; no oscillation |
| $R = 2\sqrt{L/C}$ | $= 1$ | critically damped | real, equal ($-\alpha$) | $(A_1 + A_2t)e^{-\alpha t}$; fastest with no overshoot |
| $R < 2\sqrt{L/C}$ | $< 1$ | underdamped | $-\alpha \pm j\omega_d$ | decaying oscillation at $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$ |
| $R = 0$ | $0$ | undamped | $\pm j\omega_0$ | steady oscillation at $\omega_0$ for ever |
```

## Two starting conditions are needed

A second-order equation leaves **two** unknown constants ($A_1, A_2$ or $B_1, B_2$). So we need **two** facts about the start. We get them from topic 1:
1. The **value** at $0^+$: $v_C(0^+) = v_C(0^-)$ (continuity).
2. The **slope** at $0^+$: $\dfrac{dv_C}{dt}(0^+) = \dfrac{i_C(0^+)}{C}$. In a series circuit $i_C = i = i_L$, which is continuous, so $\dfrac{dv_C}{dt}(0^+) = \dfrac{i_L(0^-)}{C}$.

If the unknown is the current $i$, the second condition is $\dfrac{di}{dt}(0^+) = \dfrac{v_L(0^+)}{L}$, with $v_L(0^+)$ from KVL in the $0^+$ picture.

```example Initial slope in an RLC circuit
A series RLC has $v_C(0^-) = 4$ V and $i(0^-) = 0$. It is switched onto a 10 V source; $L = 2$ H.
:::given
$\given{v_C(0^-) = 4\text{ V}}$, $\given{i(0^-) = 0}$, $\given{V = 10\text{ V}}$, $\given{L = 2\text{ H}}$.
:::find
$\find{di/dt}$ at $0^+$.
:::idea At the start the coil stops any current and the capacitor keeps its 4 V. So the coil has to take the rest, and that fixes the slope.
:::step Continuity: $i(0^+) = 0$, so the drop on R
$v_R = 0$
:::step Continuity: $v_C(0^+)$
$4$ V
:::step KVL: $v_L = V - v_R - v_C = 10 - 0 - 4$
$6$ V
:::step $di/dt = v_L/L = 6/2$
$3$ A/s
:::answer
$\ans{3\text{ A/s}}$. The value of R did not matter at this instant, because no current flowed through it yet.
:::more **Three people at a table:** two have said what they take (0 and 4), the third gets the rest.

**Wrong turns**
- 10/2 = 5: capacitor voltage forgotten.
- R asked for: not needed.
- 14/2: sign of 4 V: it has the same polarity as in normal charging: it helps against the source.

**The other starting slope:** $\dfrac{dv_C}{dt} = \dfrac{i(0^+)}{C} = 0$: the voltage begins flat, the current with a slope: draw both so.

**These two values** (i and its slope, or $v_C$ and its slope) are what fixes the two constants in every second-order solution. So this small example is the first step of each of the next ones.

**With i(0) = 1 A and R = 3 Ω:** $v_L = 10 - 3 - 4 = 3$ V: 1.5 A/s: now R counts.

**Parallel RLC:** KCL instead: $i_C = I - \dfrac{v}{R} - i_L$; $\dfrac{dv}{dt} = \dfrac{i_C}{C}$.
:::remember **First moment: L takes what is left.**
```

## Solving complete problems, one of each kind

```example Overdamped: two exponentials
A series RLC with $R = 5\ \Omega$, $L = 1$ H, $C = 0.25$ F, starting from rest ($v_C = 0$, $i = 0$), is switched onto 10 V.
:::given
$\given{R = 5\ \Omega}$, $\given{L = 1\text{ H}}$, $\given{C = 0.25\text{ F}}$, $\given{V = 10\text{ V}}$, at rest.
:::find
$\find{v_C(t)}$.
:::idea Coil and capacitor want to swing, the resistor brakes. Compare the brake α with the swing ω₀: here the brake wins, so two dying exponentials and no overshoot.
:::step $\alpha = R/(2L) = 5/2$
$2.5$ /s
:::step $\omega_0^2 = 1/(LC) = 1/0.25$
$4$, so $\omega_0 = 2$ rad/s
:::step $\zeta = 2.5/2$
$1.25$: overdamped
:::step Roots: $-2.5 \pm \sqrt{2.5^2 - 4} = -2.5 \pm \sqrt{2.25}$
$-2.5 \pm 1.5$, so $s_1 = -1$, $s_2 = -4$
:::step Form of the answer
$v_C = 10 + A_1e^{-t} + A_2e^{-4t}$
:::step Condition 1, $v_C(0^+) = 0$
$10 + A_1 + A_2 = 0$, so $A_1 + A_2 = -10$
:::step Condition 2, $dv_C/dt(0^+) = i(0^+)/C = 0$
$-A_1 - 4A_2 = 0$, so $A_1 = -4A_2$
:::step Put into condition 1: $-4A_2 + A_2 = -10$
$-3A_2 = -10$, so $A_2 = 10/3$
:::step Then $A_1 = -4\times10/3$
$-40/3$
:::answer
$\ans{v_C = 10 - \tfrac{40}{3}e^{-t} + \tfrac{10}{3}e^{-4t}\text{ V}}$. Checks: at $t = 0$, $10 - 13.33 + 3.33 = 0$ ✓; at $t = \infty$, 10 V ✓. The current $i = C\,dv_C/dt = \tfrac{10}{3}(e^{-t} - e^{-4t})$ starts at 0, rises, and dies: it never reverses, so no oscillation.
:::more **A door with a strong closer:** it comes back slowly and never swings through.

**Wrong turns**
- $A_1 + A_2 = 0$: end value forgotten.
- $\alpha = \dfrac RL$.
- One condition only.

**Which root rules?** −1: the slow one: after 1 s the $e^{-4t}$ is only 2%. So approximately $10 - 13.3e^{-t}$: first order with 1 s: "dominant pole": R·C = 1.25 s: near.

**When is the current largest?** $e^{-t} = 4e^{-4t}$: $t = \dfrac{\ln4}{3} = 0.46$ s: $\frac{10}{3}(0.63 - 0.157) = 1.57$ A.

**By the characteristic equation:** $s^2 + 5s + 4 = (s + 1)(s + 4)$ ✓: written straight from $s^2 + \dfrac RLs + \dfrac{1}{LC}$.

**Check of slope:** $\frac{40}{3} - \frac{40}{3} = 0$ ✓.

**In control language:** $\dfrac{4}{(s + 1)(s + 4)}$, step 10: the same curve as in the time-response chapter.
:::remember **ζ > 1: slow, no swing.**
```

```example Critically damped
A series RLC with $R = 2\ \Omega$, $L = 1$ H, $C = 1$ F, starting from rest, is switched onto 1 V.
:::given
$\given{R = 2\ \Omega}$, $\given{L = 1\text{ H}}$, $\given{C = 1\text{ F}}$, $\given{V = 1\text{ V}}$.
:::find
The type of response and $\find{v_C(t)}$.
:::idea Brake and swing are just equal: the quickest way to the goal without overshooting. A double root brings the factor t.
:::step Critical resistance $2\sqrt{L/C} = 2\sqrt{1/1}$
$2\ \Omega$, equal to R: critically damped
:::step $\alpha = R/(2L) = 2/2$
$1$ /s
:::step Form
$v_C = 1 + (A_1 + A_2t)e^{-t}$
:::step $v_C(0) = 0$
$1 + A_1 = 0$, so $A_1 = -1$
:::step $dv_C/dt = (A_2 - A_1 - A_2t)e^{-t}$; at $t = 0$ it must be $i(0)/C = 0$
$A_2 - A_1 = 0$, so $A_2 = -1$
:::answer
$\ans{v_C = 1 - (1 + t)e^{-t}\text{ V}}$. Check: at $t = 0$, $1 - 1 = 0$ ✓; at $t = \infty$, 1 V ✓.
:::more **The best door closer:** as fast as possible, but no bang.

**Wrong turns**
- $A_1e^{-t} + A_2e^{-t}$: two equal terms are only one: the t is needed.
- $R = \sqrt{L/C}$: 2 forgotten (the parallel one is ½).

**Current:** $i = te^{-t}$: largest at t = 1 s: 0.37 A.

**How long does it need?** To 95%: $(1 + t)e^{-t} = 0.05$: t ≈ 4.7 s. The overdamped one with R = 5 would need about 14 s; a slightly underdamped one (ζ = 0.7) only about 3 s, with 5% overshoot: that is why engineers prefer 0.7 to 1.

**Table**

| R | ζ | behaviour |
|---|---|---|
| 0 | 0 | swings for ever |
| 1 | 0.5 | 16% over |
| 2 | 1 | critical |
| 5 | 2.5 | slow |

**Exact equality** never happens in reality: it is the border between two worlds. But a favourite exam number: "find R for critical damping".
:::remember **R = 2√(L/C): critical.**
```

### The underdamped step response, and its overshoot

For the underdamped case from rest ($v_C(0) = 0$, $i(0) = 0$), the two conditions give:
- $v_C(0) = V + B_1 = 0$, so $B_1 = -V$;
- $\dfrac{dv_C}{dt}(0) = -\alpha B_1 + \omega_dB_2 = 0$, so $B_2 = \dfrac{\alpha B_1}{\omega_d} = -\dfrac{\alpha V}{\omega_d}$.

$$v_C(t) = V\left[1 - e^{-\alpha t}\left(\cos\omega_dt + \frac{\alpha}{\omega_d}\sin\omega_dt\right)\right]$$

Differentiating (the cosine terms cancel) gives $\dfrac{dv_C}{dt} = V\dfrac{\omega_0^2}{\omega_d}e^{-\alpha t}\sin\omega_dt$. The voltage stops rising, and reaches its first peak, when $\sin\omega_dt = 0$ again, that is at $\omega_dt = \pi$:

$$t_p = \frac{\pi}{\omega_d}$$

At that instant $\cos\omega_dt = -1$ and $\sin\omega_dt = 0$, so $v_C(t_p) = V\left[1 + e^{-\alpha\pi/\omega_d}\right]$. The part above $V$ is the **overshoot**:

$$\text{overshoot} = e^{-\alpha\pi/\omega_d} = e^{-\pi\zeta/\sqrt{1 - \zeta^2}}$$

(using $\alpha/\omega_d = \zeta\omega_0/(\omega_0\sqrt{1 - \zeta^2})$). The envelope $e^{-\alpha t}$ dies to about 2 % after $t = 4/\alpha$, so the ringing is practically over by then.

![Underdamped response: an oscillation at ωd inside a shrinking envelope](fig:ec5-envelope)

```formula
**Underdamped series RLC, step from rest:**
$$\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}, \qquad t_p = \frac{\pi}{\omega_d}, \qquad \text{overshoot} = e^{-\pi\zeta/\sqrt{1 - \zeta^2}}$$
Ringing practically over after about $4/\alpha$.
```

```example Underdamped: how much overshoot?
A series RLC with $R = 10\ \Omega$, $L = 1$ mH, $C = 10\ \mu$F is switched onto a DC step from rest.
:::given
$\given{R = 10\ \Omega}$, $\given{L = 10^{-3}\text{ H}}$, $\given{C = 10^{-5}\text{ F}}$.
:::find
The type of response, $\find{\omega_0}$, $\find{\zeta}$, $\omega_d$ and the overshoot.
:::idea The brake is weaker than the swing: it shoots over the goal and rocks back. Only ζ decides how far.
:::step $LC = 10^{-3}\times10^{-5}$
$10^{-8}$
:::step $\omega_0 = 1/\sqrt{10^{-8}}$
$10^4$ rad/s
:::step $\sqrt{C/L} = \sqrt{10^{-5}/10^{-3}} = \sqrt{0.01}$
$0.1$
:::step $\zeta = \dfrac{10}{2}\times0.1$
$0.5$: underdamped
:::step $\omega_d = 10^4\sqrt{1 - 0.25} = 10^4\times0.866$
$8660$ rad/s
:::step $\pi\zeta/\sqrt{1 - \zeta^2} = 3.1416\times0.5/0.866$
$1.814$
:::step Overshoot $= e^{-1.814}$
$0.163$
:::step $t_p = \pi/\omega_d = 3.1416/8660$
$0.363$ ms
:::answer
$\ans{\text{underdamped},\ \zeta = 0.5}$, $\ans{\omega_0 = 10^4\text{ rad/s}}$; the capacitor voltage overshoots by about $\ans{16\ \%}$, first peak at 0.36 ms, ringing at 8660 rad/s. Cross-check: $\alpha = R/(2L) = 10/0.002 = 5000$, and $\alpha/\omega_0 = 0.5$ ✓.
:::more **A swing in honey:** it goes over the goal once or twice.

**Wrong turns**
- ζ with $\sqrt{L/C}$: 50: then "overdamped": check: series: $\zeta = \dfrac R2\sqrt{\dfrac CL}$.
- Overshoot of the **current** meant.
- Ringing with ω₀ instead of $\omega_d$.

**Overshoot to remember:** ζ = 0.2: 53%, 0.4: 25%, 0.5: 16%, 0.6: 9.5%, 0.7: 4.6%, 0.8: 1.5%.

**With 100 V:** peak 116 V at 0.36 ms; then 97.3, 100.4: each half swing × 0.163.

**Quality factor:** $Q = \dfrac{1}{2\zeta} = 1$.

**How long does the ringing last?** Envelope $e^{-5000t}$: 5/5000 = 1 ms.

**For critical damping:** R = 20 Ω. So this circuit has half of the critical resistance: ζ = ratio R/R_cr = 0.5 ✓: the quickest way to ζ.
:::remember **ζ = 0.5: about 16% over.**
```

## The undamped LC circuit: swinging up to 2V

Make $R = 0$. Then $\alpha = 0$, $\omega_d = \omega_0$, and the formula above gives

$$v_C(t) = V(1 - \cos\omega_0t)$$

The capacitor voltage swings between 0 and $2V$, for ever. Why twice the supply? Energy: when $v_C$ first reaches $V$, the current is at its largest, and the inductor's stored energy pushes the charge on past $V$, exactly as far again, until the current stops at $2V$. Then it swings back. With no resistance, nothing is lost, so it never stops. (Real circuits always have a little R, so the swing slowly dies, as in the underdamped curve.)

```example An LC circuit switched onto DC
A 100 V DC source is switched onto an uncharged 1 µF capacitor in series with a 10 mH inductor (no resistance).
:::given
$\given{V = 100\text{ V}}$, $\given{L = 10^{-2}\text{ H}}$, $\given{C = 10^{-6}\text{ F}}$, $R = 0$.
:::find
The frequency of oscillation and the largest capacitor voltage.
:::idea Without any resistor nothing stops the swing. The capacitor goes as far beyond 100 V as it began below: up to 200 V.
:::step $LC = 10^{-2}\times10^{-6}$
$10^{-8}$
:::step $\omega_0 = 1/\sqrt{10^{-8}}$
$10^4$ rad/s
:::step $f = \omega_0/(2\pi) = 10^4/6.283$
$1592$ Hz
:::step Largest $v_C = 2V = 2\times100$
$200$ V
:::answer
$\ans{f \approx 1.59\text{ kHz}}$, $\ans{v_{C,\max} = 200\text{ V}}$. This is why a capacitor rated just above the supply voltage can fail in a lightly damped LC circuit.
:::more **A weight on a spring, let go:** it falls to twice the depth where it would hang at rest.

**Wrong turns**
- 100 V: without swing.
- $f = \omega_0$.
- 141 V: √2: rms thinking.

**Largest current:** $V\sqrt{\dfrac CL} = 100\times0.01 = 1$ A at the moment when $v_C = 100$ V.

**Energy check:** source gives $Q\,V = 1\mu\times200\times100 = 20$ mJ; capacitor $\frac12\times1\mu\times200^2 = 20$ mJ ✓: nothing lost.

**With a diode in series:** the current cannot come back: the capacitor stays at 200 V: a voltage doubler: used in forced commutation of thyristors.

**Real life:** cables between a long inverter lead and the motor make the pulses double at the motor's terminals: insulation suffers: just this effect. And a capacitor bank switched on: up to twice the normal voltage for a moment.

**With start voltage** −100 V: up to 300 V.
:::remember **LC on DC: up to twice the voltage.**
```

## Parallel RLC

Take picture (b): $R$, $L$ and $C$ all in parallel, fed by a DC current source $I$ switched on at $t = 0$. Now one **voltage** $v$ is common to all three, so we use **KCL** at the top node:

$$I = \frac vR + i_L + C\frac{dv}{dt}$$

Choose the inductor current $i_L$ as the unknown (a state variable). Since $v = L\dfrac{di_L}{dt}$, we have $\dfrac{dv}{dt} = L\dfrac{d^2i_L}{dt^2}$. Substitute and divide by $LC$:

$$\frac{d^2i_L}{dt^2} + \frac{1}{RC}\frac{di_L}{dt} + \frac{1}{LC}i_L = \frac{I}{LC}$$

The same shape as before. Compare the middle coefficients: series had $R/L$, parallel has $1/(RC)$. So

$$\alpha = \frac{1}{2RC}, \qquad \zeta = \frac{\alpha}{\omega_0} = \frac{1}{2RC}\sqrt{LC} = \frac{1}{2R}\sqrt{\frac LC}$$

```formula
**Parallel RLC:**
$$\alpha = \frac{1}{2RC}, \qquad \omega_0 = \frac{1}{\sqrt{LC}}, \qquad \zeta = \frac{1}{2R}\sqrt{\frac LC}$$
**Critical resistance:** $R_{cr} = \dfrac12\sqrt{\dfrac LC}$. A **large** R gives **little** damping (the opposite of series).
```

**Why the opposite?** Ask: "how do I take the resistor out?" In a **series** circuit, you take R out by **shorting** it ($R = 0$); then only L and C are left and they swing for ever. In a **parallel** circuit, you take R out by **opening** it ($R = \infty$); a very large parallel resistor draws almost no current, so again only L and C are left. So in series a small R means little damping; in parallel a large R means little damping.

```example Damping of a parallel RLC
A parallel RLC has $R = 500\ \Omega$, $L = 0.2$ H, $C = 5\ \mu$F.
:::given
$\given{R = 500\ \Omega}$, $\given{L = 0.2\text{ H}}$, $\given{C = 5\times10^{-6}\text{ F}}$.
:::find
$\find{\alpha}$, $\find{\omega_0}$, $\find{\zeta}$, the type of response, and the R for critical damping.
:::idea In parallel the resistor brakes by carrying current away, so a **large** R brakes little. Just the reverse of series.
:::step $RC = 500\times5\times10^{-6}$
$2.5\times10^{-3}$ s
:::step $\alpha = 1/(2RC) = 1/(5\times10^{-3})$
$200$ /s
:::step $LC = 0.2\times5\times10^{-6}$
$10^{-6}$
:::step $\omega_0 = 1/\sqrt{10^{-6}}$
$1000$ rad/s
:::step $\zeta = 200/1000$
$0.2$: underdamped
:::step $\omega_d = \sqrt{1000^2 - 200^2} = \sqrt{1\,000\,000 - 40\,000}$
$\sqrt{960\,000} = 980$ rad/s
:::step $R_{cr} = \tfrac12\sqrt{L/C} = 0.5\times\sqrt{0.2/(5\times10^{-6})} = 0.5\times\sqrt{40\,000}$
$0.5\times200 = 100\ \Omega$
:::answer
$\ans{\alpha = 200\text{ /s}}$, $\ans{\omega_0 = 1000\text{ rad/s}}$, $\ans{\zeta = 0.2}$ (underdamped). Critical damping needs $\ans{R = 100\ \Omega}$: **smaller** R gives **more** damping here. Check: $\zeta = \frac{1}{2\times500}\times200 = 0.2$ ✓.
:::more **A leaking bathtub:** in parallel the resistor is a leak: a small leak (large R) hardly disturbs the waves.

**Wrong turns**
- $\alpha = \dfrac{R}{2L} = 1250$: the series formula: then overdamped: wrong world.
- $R_{cr} = 2\sqrt{L/C} = 400$.

**Table of the two worlds**

| | series | parallel |
|---|---|---|
| α | R/2L | 1/2RC |
| ω₀ | 1/√LC | the same |
| R critical | 2√(L/C) | ½√(L/C) |
| more damping | larger R | smaller R |
| Q | ω₀L/R | R/ω₀L |

**ζ by ratio:** $\dfrac{R_{cr}}{R} = \dfrac{100}{500} = 0.2$ ✓ (in series it is R/R_cr).

**Q** = 500/200 = 2.5 = 1/(2 × 0.2) ✓.

**How do I know which it is?** Switch off the source (voltage source: short; current source: open) and look at R, L and C: one loop: series; one pair of nodes: parallel. A series circuit with a resistor **across** the capacitor is neither: write the equation.
:::remember **Series α = R/2L, parallel α = 1/2RC.**
```

## State equations: the same circuit as two first-order equations

Instead of one second-order equation, we can write **two first-order equations**, one for each state variable ($v_C$ and $i_L$). For the series RLC:
- From the capacitor law: $\dfrac{dv_C}{dt} = \dfrac{1}{C}\,i$.
- From KVL, solved for the inductor's slope: $\dfrac{di}{dt} = \dfrac{1}{L}\left(V - Ri - v_C\right)$.

In matrix form, with the state vector $\mathbf x = \begin{bmatrix}v_C\\ i\end{bmatrix}$:

$$\frac{d}{dt}\begin{bmatrix}v_C\\ i\end{bmatrix} = \begin{bmatrix}0 & \dfrac1C\\ -\dfrac1L & -\dfrac RL\end{bmatrix}\begin{bmatrix}v_C\\ i\end{bmatrix} + \begin{bmatrix}0\\ \dfrac1L\end{bmatrix}V$$

The recipe: **one equation per capacitor** (from $i_C = C\,dv_C/dt$, with $i_C$ found by KCL) and **one per inductor** (from $v_L = L\,di_L/dt$, with $v_L$ found by KVL), each written using only state variables and sources. The characteristic equation of the matrix, $\det(s\mathbf I - \mathbf A) = 0$, is the same as before: $s\left(s + \dfrac RL\right) + \dfrac{1}{LC} = s^2 + \dfrac RLs + \dfrac{1}{LC} = 0$ ✓.

```remember
State variables of a circuit = capacitor voltages and inductor currents. The **order** of the circuit = the number of independent energy stores (after combining series/parallel L's and C's) = the number of state variables.
```

## How the exam asks it

```remember
- Series RLC: $s^2 + \frac RLs + \frac{1}{LC} = 0$; $\alpha = \frac{R}{2L}$, $\omega_0 = \frac{1}{\sqrt{LC}}$, $\zeta = \frac R2\sqrt{C/L}$; critical $R = 2\sqrt{L/C}$.
- Parallel RLC: $s^2 + \frac{1}{RC}s + \frac{1}{LC} = 0$; $\alpha = \frac{1}{2RC}$, $\zeta = \frac{1}{2R}\sqrt{L/C}$; critical $R = \frac12\sqrt{L/C}$.
- $\zeta > 1$ overdamped (two real roots), $= 1$ critical ($-\alpha$ twice, $(A_1 + A_2t)e^{-\alpha t}$), $< 1$ underdamped ($-\alpha \pm j\omega_d$), $= 0$ undamped.
- $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$; first peak at $\pi/\omega_d$; overshoot $e^{-\pi\zeta/\sqrt{1 - \zeta^2}}$ ($\zeta = 0.5$ gives 16 %).
- Two starting conditions: the value and the slope at $0^+$ (from $v_C$, $i_L$ continuity, $dv_C/dt = i_C/C$, $di_L/dt = v_L/L$).
- Lossless LC on a DC step: $v_C$ swings between 0 and $2V$ at $\omega_0$.
```

```watchout
- Series: more R → more damping. Parallel: more R → **less** damping.
- $\omega_d$ (the ringing frequency) is less than $\omega_0$; they are equal only when $R$ gives no damping.
- Order = number of **independent** stores: two capacitors in parallel are one store, not two.
```

**Typical GATE-style question:** A series RLC has $R = 2\ \Omega$, $L = 1$ H, $C = 1$ F. The response is (A) underdamped (B) critically damped (C) overdamped (D) undamped. Answer: (B), because $2\sqrt{L/C} = 2\sqrt{1} = 2\ \Omega = R$.
