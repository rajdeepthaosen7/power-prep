Knowing a system is stable is not enough. A bridge that stands but sways in every breeze is not a good bridge. Gain margin and phase margin say **how much room is left** before the loop becomes unstable.

Gain margin: how many times you could turn up the gain before trouble. Phase margin: how much extra delay (phase lag) the loop could take before trouble. Both are read where the plot comes closest to −1. This lesson gets both of them from one question, "how far is the plot from −1?", first on the polar plot and then on the Bode plot.

## Relative stability: two ways to reach −1

The Nyquist criterion says whether the closed loop is stable. For an open-loop stable system ($P = 0$), the closed loop goes unstable when the plot of $GH$ is pushed onto −1. A point of the plot is a number with a **size** and an **angle**, so there are only two ways to push it there:
1. **make it bigger** (raise the gain), keeping its angle; or
2. **turn it** (add phase lag), keeping its size.

The gain margin measures the room for the first, the phase margin the room for the second. Think of a car on a curving mountain road: the gain margin is how far you can press the accelerator before skidding, the phase margin is how late you can react on the steering before going off the edge.

### Gain margin: how far can the plot be stretched?

Multiply the loop gain by a number $k$. Every point of the polar plot becomes $k$ times longer **along its own ray**; its angle does not change. So the point where the plot crosses the negative real axis, at $-a$, slides out to $-ka$.

It lands on −1 when $ka = 1$, that is when $k = 1/a$. So the gain can be multiplied by $1/a$ before the closed loop reaches the edge. That number is the gain margin.

![Raising K stretches the polar plot outward; its crossing slides along the negative real axis to −1 and beyond](fig:ct5-gain-scaling)

The crossing happens at the frequency where the phase is $-180^\circ$, called the **phase crossover frequency** $\omega_{pc}$, and $a$ is the size of $GH$ there. Hence
$$GM = \frac{1}{a} = \frac{1}{|GH(j\omega_{pc})|}$$

### Phase margin: how far can the plot be turned?

Now keep the size and add lag. A point can only land on −1 if its size is exactly 1. The points of size 1 all lie on the **unit circle** (radius 1, centre at the origin). The plot meets the unit circle at the frequency where $|GH| = 1$, called the **gain crossover frequency** $\omega_{gc}$.

That point sits at the angle $\angle GH(j\omega_{gc})$. The point −1 sits at $-180^\circ$. Turning the plot clockwise (adding lag) by the difference brings that point exactly onto −1. So the extra lag the loop can take is
$$PM = \angle GH(j\omega_{gc}) - (-180^\circ) = 180^\circ + \angle GH(j\omega_{gc})$$

![On the polar plot: GM = 1/a from the real-axis crossing, PM = the angle from the unit-circle crossing round to −1](fig:ct5-margins-polar)

```definition
- **Phase crossover frequency $\omega_{pc}$:** where $\angle G(j\omega)H(j\omega) = -180^\circ$.
- **Gain crossover frequency $\omega_{gc}$:** where $|G(j\omega)H(j\omega)| = 1$ (0 dB).
- **Gain margin (GM):** how much the gain can be multiplied before the system becomes unstable:
$$GM = \frac{1}{|GH(j\omega_{pc})|}, \qquad GM_{dB} = -20\log|GH(j\omega_{pc})|$$
- **Phase margin (PM):** how much extra phase lag can be added at $\omega_{gc}$ before instability:
$$PM = 180^\circ + \angle GH(j\omega_{gc})$$
```

## The same two margins on a Bode plot

The Bode plot holds the same numbers, so the same two readings can be made there. Just translate.

- **GM.** On the polar plot, GM is about the size $a$ at $\omega_{pc}$. On the Bode plot, find the frequency where the **phase curve crosses $-180^\circ$**. The magnitude curve there reads $20\log a$, a negative number of dB if $a < 1$. Since $GM_{dB} = 20\log(1/a) = -20\log a$, **GM is how far the magnitude curve lies below 0 dB** at that frequency.
- **PM.** On the polar plot, PM is about the angle at $|GH| = 1$. On the Bode plot, $|GH| = 1$ is 0 dB. Find the frequency where the **magnitude curve crosses 0 dB**; **PM is how far the phase curve lies above $-180^\circ$** there.

![Reading GM at the phase crossover and PM at the gain crossover](fig:ct5-margins)

The figure uses the same loop as the polar picture above, $\dfrac{3}{s(s + 1)(s + 2)}$: GM = 6 dB at $\omega_{pc} = 1.41$ rad/s, PM ≈ 20° at $\omega_{gc} \approx 0.97$ rad/s.

### Why "$\omega_{gc}$ before $\omega_{pc}$" means stable

For an ordinary loop, both the magnitude and the phase fall as $\omega$ rises. Now compare the two crossings.
- If $\omega_{gc} < \omega_{pc}$: the magnitude has already dropped to 1 **before** the phase reaches $-180^\circ$. So at $\omega_{pc}$ the magnitude is below 1: GM is positive in dB. And at $\omega_{gc}$ the phase has not yet reached $-180^\circ$: PM is positive. **Stable.**
- If $\omega_{gc} > \omega_{pc}$: the phase reaches $-180^\circ$ while the magnitude is still above 1. The plot crosses the negative real axis **outside** −1. **Unstable.**
- If they are equal, the plot passes through −1: **marginal**.

```remember
For a minimum-phase system:
- **GM > 0 dB and PM > 0°** → stable closed loop.
- GM = 0 dB, PM = 0° → marginally stable (the plot passes through −1).
- Either negative → unstable.
- Good design: GM about 6–10 dB, PM about 30–60°.
- If $\omega_{gc} < \omega_{pc}$ → stable; if $\omega_{gc} > \omega_{pc}$ → unstable.
```

```example Margins from a table
:::given
Magnitude $1.3, 1.2, 1.0, 0.8, 0.5, 0.3$ at phase $-130^\circ, -140^\circ, -150^\circ, -160^\circ, -180^\circ, -200^\circ$ respectively.
:::find
GM and PM.
:::idea How far to the edge, once in size and once in angle?
:::step At $-180^\circ$, $|G| = 0.5$: $GM = 1/0.5$
$2$
:::step In dB: $20\log2$
$6$ dB
:::step At $|G| = 1$, phase $-150^\circ$: $PM = 180 - 150$
$30^\circ$
:::answer
**GM = 6 dB, PM = 30°** — stable. (The 0 dB row comes before the $-180^\circ$ row, so $\omega_{gc} < \omega_{pc}$ ✓.)
:::more **Two safety distances:** how much louder may it become, and how much later may it answer?

**Wrong turns**
- GM = 0.5 = −6 dB.
- PM = 150 or −30.
- Row 0.8 used.

**With the gain raised by 1.25:** row 0.8 becomes 1.0: PM = 20°, GM = 1.6 ✓ shift the table: a likely follow-up.

**Gain for PM 40°:** row −140°: 1.2 → 1: × 0.833 ✓.

**At gain × 2:** 0.5 → 1 at −180°: limit ✓.

**Typical wishes:** GM > 6 dB, PM 30 to 60°.

**Delay that would eat 30°:** needs ω: not in the table.

**Which one is more telling?** For most loops PM: it is linked with overshoot: 30° ↔ ζ 0.3 ↔ 37%.

**Measured tables** are the normal case in industry: no formula exists.
:::remember **GM at −180°, PM at |G| = 1.**
```

```example Both margins of 3/(s(s + 1)(s + 2))
:::given
$GH = \dfrac{3}{s(s + 1)(s + 2)}$.
:::find
GM and PM.
:::idea GM comes from the crossing with the axis, PM by trial.
:::step Phase crossover (lesson 3): $\omega_{pc} = \sqrt2$, crossing at $-K/6$
$-3/6 = -0.5$
:::step $GM = 1/0.5$
$2$, that is $20\log2 = 6$ dB
:::step Gain crossover: $|GH| = \dfrac{3}{\omega\sqrt{\omega^2 + 1}\sqrt{\omega^2 + 4}}$; try $\omega = 1$
$\dfrac{3}{1\times1.414\times2.236} = 0.949$ (a bit below 1, so $\omega_{gc}$ is a bit below 1)
:::step Try $\omega = 0.97$: $\sqrt{1.941} = 1.393$, $\sqrt{4.941} = 2.223$
$\dfrac{3}{0.97\times1.393\times2.223} = \dfrac{3}{3.004} = 0.999$
:::step So $\omega_{gc} \approx 0.97$ rad/s. Phase there: $-90 - \tan^{-1}0.97 - \tan^{-1}0.485$
$-90 - 44.1 - 25.9 = -160^\circ$
:::step $PM = 180 - 160$
$20^\circ$
:::answer
**GM = 2 (6 dB) at 1.41 rad/s; PM ≈ 20° at 0.97 rad/s.** Stable, with $\omega_{gc} < \omega_{pc}$ ✓. A PM of 20° is low: the step response will ring (see the $\zeta$ rule below).
:::more **The first exact, the second by feeling the way.**

**Wrong turns**
- PM at ω_pc.
- −20°.
- tan⁻¹(0.97/2) as tan⁻¹1.94.

**Trial without pain:** the function falls steadily: two trials suffice; start where the lines cross: K/2 = 1.5 for the low part: a bit less: 1 ✓.

**Closed loop at K = 3:** poles −2.67, −0.164 ± j1.05: ζ = 0.155 ✓ PM/100 = 0.2: near; overshoot 61%.

**What K gives PM = 45°?** Phase −135: tan⁻¹ω + tan⁻¹(ω/2) = 45: ω = 0.56: K = 0.56 · 1.146 · 2.077 = 1.33 ✓.

**Improve without losing K_v:** lead compensator: next chapter starts with such loops.

**Delay limit:** 20° = 0.349 rad/0.97 = 0.36 s.

**Two margins of one loop** need not be similar: here both are poor.
:::remember **GM = 6/K here. Stable: ω_gc < ω_pc.**
```

```example Margins of the lesson-2 Bode plot
:::given
$G(s) = \dfrac{10}{s(1 + s)(1 + s/10)}$ (built step by step in lesson 2, where the phase reached $-180^\circ$ at $\omega = \sqrt{10}$).
:::find
The gain margin, exactly.
:::idea The straight lines are too rough when it is close.
:::step $\omega_{pc} = \sqrt{10} = 3.162$; the three sizes in the denominator: $\omega$, $\sqrt{1 + \omega^2}$, $\sqrt{1 + \omega^2/100}$
$3.162$, $\sqrt{11} = 3.317$, $\sqrt{1.1} = 1.049$
:::step Multiply: $3.162\times3.317$
$10.49$
:::step $10.49\times1.049$
$11.0$
:::step $|G(j\omega_{pc})| = 10/11.0$
$0.909$
:::step $GM = 1/0.909$
$1.1$, that is $20\log1.1 = 0.83$ dB
:::answer
**GM = 1.1 (only 0.83 dB).** The straight lines of lesson 2 put the gain crossover at 3.16 rad/s, right on top of $\omega_{pc}$, as if the loop were exactly marginal. The exact curve is 0.83 dB lower there, so the loop is just barely stable. Check with Routh: put a general gain $K$ in place of the 10. The characteristic equation is $s^3 + 11s^2 + 10s + 10K = 0$, which is stable only if $11\times10 > 10K$, that is $K < 11$. So the critical gain is 11 and $GM = 11/10 = 1.1$ ✓.
:::more **A ruler is not good enough** when the gap is as thin as paper.

**Wrong turns**
- GM = 1 (0 dB) from the lines.
- 0.909 given.
- 20 log 0.909 = −0.83: "unstable".

**By formula:** (1/T₁ + 1/T₂)/K = 11/10 ✓.

**PM exactly:** ω_gc ≈ 3.01: tan⁻¹3.01 + tan⁻¹0.301 = 71.6 + 16.8 = 88.4: PM = 1.6° ✓ tiny.

**Such a loop in reality:** swings for a minute after each touch: useless though "stable".

**Reduce K to 2.2:** GM = 5 = 14 dB ✓; PM about 30°: usable, but slower, and K_v is smaller.

**When is the line method allowed?** When crossover lies far (a factor 3) from corners.

**Moral:** "asymptotic" in the question → lines; otherwise calculate.
:::remember **Then compute exactly.**
```

## Why $K/(s(s+a))$ has infinite gain margin

Take $GH = \dfrac{K}{s(s + a)}$. Its phase is
$$\angle GH = -90^\circ - \tan^{-1}\frac{\omega}{a}$$
$\tan^{-1}$ of any finite number is less than $90^\circ$, so the phase is always **above** $-180^\circ$. It only gets there in the limit $\omega \to \infty$, where the size has already shrunk to zero. So the polar plot comes into the origin hugging the negative real axis, but **never crosses it**: there is no phase crossover at all.

Stretching the plot (raising $K$) can never push it onto −1. The closed loop is stable for every $K > 0$, so $GM = \infty$. Routh agrees: $s^2 + as + K$ has all coefficients positive for any $K > 0$.

![K/(s(s+1)): the polar plot never crosses the negative real axis, and the phase only reaches −180° at infinite frequency](fig:ct5-gm-infinite)

But infinite GM does **not** mean a good loop. As $K$ rises, $\omega_{gc}$ moves to higher frequency where the phase is closer to $-180^\circ$, so the **PM shrinks** and the response rings more. The same is true of any second-order loop of this kind.

```example PM of K/(s(s + 2)) with K = 8
:::given
$GH = \dfrac{8}{s(s + 2)}$.
:::find
GM, PM, and the closed-loop damping ratio.
:::idea Two poles never reach −180°, so no gain can upset them.
:::step Phase $= -90 - \tan^{-1}(\omega/2)$ never reaches $-180^\circ$
$GM = \infty$
:::step $|GH| = 1$: $\omega\sqrt{\omega^2 + 4} = 8$; square it
$\omega^4 + 4\omega^2 - 64 = 0$
:::step Quadratic in $\omega^2$: $\omega^2 = -2 + \sqrt{4 + 64}$
$-2 + 8.246 = 6.246$
:::step So
$\omega_{gc} = 2.499$ rad/s
:::step Phase there: $-90 - \tan^{-1}(2.499/2)$
$-90 - 51.3 = -141.3^\circ$
:::step $PM = 180 - 141.3$
$38.7^\circ$
:::step Closed loop $s^2 + 2s + 8$: $\omega_n = \sqrt8 = 2.828$, $\zeta = 2/(2\times2.828)$
$\zeta = 0.354$
:::answer
**GM = ∞, PM = 38.7°, $\zeta = 0.354$.** The rule $\zeta \approx PM/100$ gives 0.39: close, as the next section explains.
:::more **A seat belt that never tears:** no gain makes it unstable, but uncomfortable it can be.

**Wrong turns**
- A number for GM: the curve never reaches −180°.
- The negative root for ω² taken.
- PM = 51.3.

**Second way by ζ:** PM = tan⁻¹(2ζ/√(√(1 + 4ζ⁴) − 2ζ²)): ζ = 0.354: 38.7 ✓ exact formula: only for this type.

**Table for K/(s(s + a))**

| ζ | PM | overshoot |
|---|---|---|
| 0.2 | 23° | 53% |
| 0.35 | 39° | 30% |
| 0.5 | 52° | 16% |
| 0.6 | 59° | 9.5% |
| 0.707 | 65.5° | 4.3% |

✓ up to 60° the rule ζ ≈ PM/100 is good.

**K larger:** PM falls: K = 100: 11°.

**In reality** GM is never infinite: a small extra lag of the amplifier gives a third pole ✓.
:::remember **GM = ∞, ζ ≈ PM/100.**
```

## Phase margin and damping: where $\zeta \approx PM/100$ comes from

Take the standard second-order loop: open loop $GH = \dfrac{\omega_n^2}{s(s + 2\zeta\omega_n)}$, which with unity feedback gives the closed loop $\dfrac{\omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2}$. Let $u = \omega/\omega_n$ again.

**Step 1: gain crossover.** $|GH| = \dfrac{\omega_n^2}{\omega\sqrt{\omega^2 + 4\zeta^2\omega_n^2}} = 1$. Divide by $\omega_n^2$ and square:
$$u^2(u^2 + 4\zeta^2) = 1 \;\Rightarrow\; u^4 + 4\zeta^2u^2 - 1 = 0 \;\Rightarrow\; u_{gc}^2 = \sqrt{1 + 4\zeta^4} - 2\zeta^2$$

**Step 2: phase there.** $\angle GH = -90^\circ - \tan^{-1}\dfrac{u}{2\zeta}$, so
$$PM = 180^\circ - 90^\circ - \tan^{-1}\frac{u_{gc}}{2\zeta} = \tan^{-1}\frac{2\zeta}{u_{gc}}$$
(using $90^\circ - \tan^{-1}x = \tan^{-1}(1/x)$).

```formula
Exact phase margin of the standard second-order loop:
$$PM = \tan^{-1}\frac{2\zeta}{\sqrt{\sqrt{1 + 4\zeta^4} - 2\zeta^2}}$$
Rule of thumb: $\zeta \approx \dfrac{PM^\circ}{100}$, good for PM up to about $60^\circ$ (roughly, below $70^\circ$).
```

**Step 3: where the rule comes from.** For small $\zeta$, $\sqrt{1 + 4\zeta^4} \approx 1$ and $2\zeta^2$ is tiny, so $u_{gc} \approx 1$ and $PM \approx \tan^{-1}(2\zeta) \approx 2\zeta$ radians $= 115\zeta$ degrees. So the curve starts a little steeper than $100\zeta$. Then it bends over, because $\tan^{-1}$ flattens out towards $90^\circ$. A straight line of $100\zeta$ runs between the steep start and the bent part, and stays within a few degrees of the true curve up to about $\zeta = 0.6$:

| $\zeta$ | 0.2 | 0.4 | 0.5 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|---|
| exact PM | 22.6° | 43.1° | 51.8° | 59.2° | 69.9° | 76.3° |
| rule $100\zeta$ | 20° | 40° | 50° | 60° | 80° | 100° |

![Exact PM against ζ, and the straight-line rule PM = 100ζ](fig:ct5-pm-zeta)

So a PM of 45° means $\zeta$ about 0.45 (overshoot about 20 %); a PM of 20° means $\zeta$ about 0.2 (overshoot over 50 %). That is why designers ask for 30° to 60°.

## A time delay eats phase margin

A delay $e^{-sT}$ has size 1 at every frequency (lesson 1), so it **does not move the magnitude curve** and leaves $\omega_{gc}$ where it was. But it adds a lag of $\omega T$ radians. At the gain crossover that lag comes straight off the phase margin:
$$PM_{\text{with delay}} = PM_{\text{without}} - \omega_{gc}T\times57.3^\circ$$

The loop can tolerate a delay up to the point where this reaches zero: the largest delay is $T_{max} = \dfrac{PM\ (\text{rad})}{\omega_{gc}}$, sometimes called the **delay margin**. A loop with a high $\omega_{gc}$ (a fast loop) can tolerate less delay.

![The delay leaves the magnitude alone but bends the phase down, cutting PM from 90° to 30°](fig:ct5-delay-pm)

```example K for a 30° phase margin with delay
:::given
$G(s) = \dfrac{Ke^{-s}}{s}$, unity feedback.
:::find
$K$ for $PM = 30^\circ$.
:::idea The delay costs no size, only angle, and more the faster the loop.
:::step $|G| = K/\omega = 1$ (the delay has size 1)
$\omega_{gc} = K$
:::step Phase at $\omega_{gc}$: $-\dfrac{\pi}{2}$ from $1/s$, $-\omega_{gc}\times1$ from the delay (radians)
$-\dfrac{\pi}{2} - K$
:::step $PM = \pi + \text{phase}$
$\pi - \dfrac{\pi}{2} - K = \dfrac{\pi}{2} - K$
:::step Set $PM = 30^\circ = \dfrac{\pi}{6}$
$K = \dfrac{\pi}{2} - \dfrac{\pi}{6} = \dfrac{\pi}{3}$
:::answer
**K = π/3 = 1.05.** Without the delay this loop would have PM = 90° at any $K$; the delay takes $1.05$ rad $= 60^\circ$ away.
:::more **An answer that comes one second late:** the quicker you talk, the more confusing.

**Wrong turns**
- 60: K in degrees.
- K = π/2: limit of stability.
- K = π/6.

**Table**

| K | PM |
|---|---|
| 0.39 (π/8) | 67.5° |
| 0.785 | 45° |
| 1.05 | 30° |
| 1.57 | 0 ✓ limit |

**GM at π/3:** 1.5.

**Delay T in general:** KT = π/2 − PM.

**Best practice for such plants** (rule of Ziegler, Skogestad): K = 1/(2T): PM = 61° ✓.

**Steady error for a ramp:** 1/K = 0.95 s: cannot be improved beyond ⅔ s: a delay limits every design: physics, not cleverness.

**Smith predictor:** a trick with a model of the plant to hide the delay ✓ name to know.
:::remember **ω_gc = K; PM = 90° − K (rad).**
```

```example How much delay can a loop take?
:::given
A loop has $PM = 45^\circ$ at $\omega_{gc} = 2$ rad/s. A sensor adds a delay of 0.2 s.
:::find
The new PM, and the largest delay before instability.
:::idea The delay eats up the phase margin.
:::step Lag added at $\omega_{gc}$: $\omega_{gc}T = 2\times0.2$
$0.4$ rad
:::step In degrees: $0.4\times57.3$
$22.9^\circ$
:::step New PM
$45 - 22.9 = 22.1^\circ$
:::step PM in radians: $45\times\dfrac{\pi}{180}$
$0.785$ rad
:::step $T_{max} = 0.785/2$
$0.39$ s
:::answer
**PM falls to about 22°; the loop goes unstable for a delay above about 0.39 s.** Sense check: a 0.2 s delay used about half of the 0.39 s allowance, and PM fell to about half ✓.
:::more **A credit account in degrees:** each delay draws from it.

**Wrong turns**
- 0.4° or 0.2 · 57.3 = 11.5.
- 45/2 = 22.5 s.
- T_max = 0.785 · 2.

**Speed makes it dear:** the same 0.2 s at ω_gc = 10 costs 115°: unstable: fast loops need quick sensors ✓.

**Digital control:** sampling time T_s costs about 1.5T_s: with T_s = 0.05: 0.075 s: 8.6°. Rule: sample 10 to 20 times quicker than ω_gc ✓.

**ζ falls** from about 0.45 to 0.22: overshoot from 20 to 49%.

**Does a delay change the gain crossover?** No: size 1 ✓: therefore the calculation is so easy.

**Internet control of a robot:** 100 ms: ω_gc below 5.

**Units check:** rad/(rad/s) = s ✓.
:::remember **T_max = PM(rad)/ω_gc.**
```

## Special cases and one trap

```formula
- A **second-order** system $\dfrac{K}{s(s + a)}$: phase never reaches −180° → $GM = \infty$.
- Phase margin and damping (2nd order, approx.): $\zeta \approx \dfrac{PM^\circ}{100}$ for $PM < 70^\circ$ (best below about $60^\circ$).
- A **time delay** $e^{-sT}$ adds phase $-\omega T$ (radians) but no magnitude, so it **reduces PM** directly, by $\omega_{gc}T$ radians.
```

The margins assume the "usual" shape of plot. When the plot crosses the negative real axis **beyond** −1, the margin comes out below 1 (negative in dB), and the Nyquist count confirms trouble.

```example Open-loop stable plot crossing beyond −1
:::given
An open-loop stable system (type 1, shaped like the plots of lesson 3) whose polar plot crosses the negative real axis at −1.42.
:::find
Closed-loop stability.
:::idea It crosses beyond −1: too much gain.
:::step GM $= 1/1.42$
$0.704$
:::step In dB: $20\log0.704$
$-3.05$ dB (negative)
:::step The polar branch and its mirror both cross the negative real axis at −1.42, to the left of −1, so the full Nyquist plot wraps −1 twice clockwise
$N = 2$, $P = 0$
:::step $Z = N + P$
$2$
:::answer
**Closed loop unstable** (two RHP poles). The gain would have to be cut to 0.70 of its value (by 3 dB) to reach the edge.
:::more **Over the cliff by 42 cm:** step back by a third.

**Wrong turns**
- "1.42 > 1, so good".
- GM = +3 dB.
- N = 1.

**Repair:** gain × 0.7: at the edge; for GM = 6 dB: × 0.35 ✓.

**1.42 ≈ √2:** 3 dB: number friend.

**For conditionally stable loops** (curve crosses the axis three times): −1 between crossings: too little gain can also be unstable: there one GM is not enough ✓.

**Is "open-loop stable" said?** Necessary: else count P.

**Phase margin** is negative as well: in normal loops both have the same sign ✓.

**What does the time answer do?** Grows with about ω_pc until something limits it: a steady swing at the limit of the amplifier: limit cycle.

**In an exam** the number 1.42 with the word "polar" → one division: 20 seconds.
:::remember **GM < 1, negative in dB → unstable.**
```

```watchout
- GM is read at the **phase** crossover; PM at the **gain** crossover. Swapping them is the classic mistake.
- $GM_{dB} = -20\log|GH(j\omega_{pc})|$: a crossing at $-0.5$ gives $+6$ dB, a crossing at $-2$ gives $-6$ dB.
- "Both margins positive means stable" is for **minimum-phase, open-loop stable** loops. With open-loop RHP poles, use the full Nyquist count.
- Infinite GM does not mean a good design: check the PM too.
```

## How the exam asks it

```remember
- GM: stretch the plot until its real-axis crossing $-a$ reaches −1 → $GM = 1/a = 1/|GH|$ at $\omega_{pc}$ (phase = −180°).
- PM: turn the plot until its unit-circle point reaches −1 → $PM = 180^\circ + \angle GH$ at $\omega_{gc}$ (|GH| = 1).
- On Bode: GM = how far the magnitude is below 0 dB where the phase is −180°; PM = how far the phase is above −180° where the magnitude is 0 dB.
- Both positive → stable (minimum phase). $\omega_{gc} < \omega_{pc}$ → stable.
- $K/(s(s+a))$: $GM = \infty$ (phase never reaches −180°). Delay $e^{-sT}$ cuts PM by $\omega_{gc}T$ rad.
- $\zeta \approx PM/100$ (exact: $PM = \tan^{-1}\big[2\zeta/\sqrt{\sqrt{1 + 4\zeta^4} - 2\zeta^2}\big]$).
```

**Typical GATE-style question:** For $G(s) = K/(s(s+1)(s+2))$ with unity feedback and $K = 3$, the gain margin is (A) 2 (B) 3 (C) 6 (D) infinite. Answer: (A). At $\omega_{pc} = \sqrt2$ the plot crosses at $-K/6$, so the critical gain is 6 and $GM = 6/3 = 2$.
