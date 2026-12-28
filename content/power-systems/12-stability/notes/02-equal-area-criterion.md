## Reading stability from a graph

Solving the swing equation step by step is slow. For one machine on an infinite bus there is a shortcut that needs only the power-angle curve and a pencil. While $P_m > P_e$ the rotor gains energy; once $\delta$ passes the point where $P_e > P_m$ it gives energy back. If there is enough room on the curve to give back everything it gained, the rotor stops and returns: stable. That is the **equal area criterion**, and this lesson shows where it comes from.

## Where the equal areas come from

Start from the swing equation in per unit:
$$\frac{2H}{\omega_s}\frac{d^2\delta}{dt^2} = P_m - P_e = P_a$$

**Step 1.** Multiply both sides by $2\,\dfrac{d\delta}{dt}$. The left side becomes the rate of change of a square, because $\dfrac{d}{dt}\left(\dfrac{d\delta}{dt}\right)^2 = 2\dfrac{d\delta}{dt}\dfrac{d^2\delta}{dt^2}$:
$$\frac{2H}{\omega_s}\,\frac{d}{dt}\left(\frac{d\delta}{dt}\right)^2 = 2P_a\frac{d\delta}{dt}$$

**Step 2.** Integrate over time. On the right, $\dfrac{d\delta}{dt}dt$ is just $d\delta$, so time disappears and only the angle is left:
$$\left(\frac{d\delta}{dt}\right)^2 = \frac{\omega_s}{H}\int_{\delta_0}^{\delta}P_a\,d\delta$$

**Step 3.** Read it. The left side is the square of the rotor's extra speed. The rotor is at the far end of its swing when that extra speed is zero, that is, when it has come back to synchronous speed and is about to turn round. That happens when
$$\int_{\delta_0}^{\delta}(P_m - P_e)\,d\delta = 0$$

The integral is an **area** on the power-angle graph. Where $P_m > P_e$ the area counts as positive (the rotor is gaining energy, $A_1$). Where $P_e > P_m$ it counts as negative (the rotor is giving energy back, $A_2$). The swing stops when the two cancel: $A_1 = A_2$.

```definition
**Equal area criterion:** the system is stable if the **accelerating area** $A_1$ (where $P_m > P_e$) can be matched by an equal **decelerating area** $A_2$ (where $P_e > P_m$) before $\delta$ passes the maximum angle $\delta_{max} = 180^\circ - \delta_1$ (the right-hand crossing of $P_m$ with the curve the rotor ends on).
$$A_1 = A_2 \quad\Longleftrightarrow\quad \int_{\delta_0}^{\delta_{stop}}(P_m - P_e)\,d\delta = 0$$
```

Why must $A_2$ be found before $\delta_{max}$? Past the right-hand crossing the curve drops below $P_m$ again, so the rotor starts **gaining** energy again. If it reaches that point still running fast, nothing can stop it.

**A picture to keep in mind: a ball in a valley.** The areas are energies (power × angle). Plot the energy the rotor would need to climb to each angle and you get a valley. The rotor sits at the bottom. A disturbance gives it a kick of energy equal to $A_1$. It rolls up the far side, using up the kick as $A_2$. If the kick is smaller than the height of the lip, it rolls back. If it is bigger, it goes over the lip and is lost.

![The rotor as a ball in a valley: Pm = 1, Pmax = 2, lip at 150° is 1.37 pu·rad high](fig:c-ps12-valley)

For $P_m = 1$, $P_{max} = 2$ the lip height (the most energy the rotor can absorb from its resting point) is
$$\int_{30^\circ}^{150^\circ}(2\sin\delta - 1)\,d\delta = 2(\cos30^\circ - \cos150^\circ) - \tfrac{2\pi}{3} = 3.464 - 2.094 = 1.37$$

It tells us **whether** the system is stable (and how far the rotor swings), not how the angle changes with time. It applies to **synchronous** machines (generators and synchronous motors).

## Sudden increase in load (no fault)

The turbine input jumps from $P_{m0}$ to $P_{m1}$. The rotor was resting at $\delta_0$; the new balance point is $\delta_1$. Because of its inertia the rotor cannot jump there. It starts at $\delta_0$, where it is now short of electrical output ($P_m > P_e$), so it speeds up ($A_1$). It reaches $\delta_1$ running fast, so it **overshoots**, slowing down ($A_2$) until the areas match at $\delta_2$. Then it swings back and keeps rocking between $\delta_0$ and $\delta_2$ until damping settles it at $\delta_1$.

![Equal area criterion for a sudden increase in mechanical input](fig:c-ps12-eac)

```example A sudden step of input
A machine with $\given{P_{max} = 2\ \text{pu}}$ sends $\given{0.5\ \text{pu}}$. The input is suddenly raised to $\given{1.0\ \text{pu}}$. Find how far the rotor swings and whether it stays in step.
:::given $P_{max} = 2$, $P_m$: 0.5 → 1.0 pu
:::find the farthest angle $\delta_2$
:::idea Going up to the new angle the rotor gathers speed (A₁); beyond it brakes (A₂). It turns back when both areas are equal.
:::step Old angle $\sin\delta_0 = 0.5/2$
$\delta_0 = 14.48^\circ$ (0.2527 rad)
:::step New balance $\sin\delta_1 = 1/2$
$\delta_1 = 30^\circ$ (0.5236 rad)
:::step $A_1 = \int_{\delta_0}^{\delta_1}(1 - 2\sin\delta)\,d\delta = (\delta_1 - \delta_0) - 2(\cos\delta_0 - \cos\delta_1)$
$0.2709 - 2(0.9682 - 0.8660) = 0.0665$
:::step Find $\delta_2$ with $A_2 = 2(\cos30^\circ - \cos\delta_2) - (\delta_2 - \delta_1) = 0.0665$ (trial)
$\delta_2 \approx 46.4^\circ$
:::step Compare with the limit $\delta_{max} = 180^\circ - 30^\circ$
$46.4^\circ$ is far below $150^\circ$
:::answer $\ans{\text{stable}}$: the rotor rocks between 14.5° and 46.4° and settles at 30°
:::remember **Overshoots, but turns before 180° − δ₁: stable.**
```

Notice the overshoot: the rotor swings about as far past 30° as it started below it. A step that looks safe for the new steady point can still throw the rotor beyond 90° on the way.

```example Maximum sudden load from no load
A machine on an infinite bus runs at no load ($\given{\delta_0 = 0}$), $P_e = P_{max}\sin\delta$. Find the largest sudden step of $P_m$ that keeps it stable.
:::given $\delta_0 = 0$, $P_m = P_{max}\sin\delta_1$
:::find the largest $P_m$
:::idea A sudden load makes the rotor overshoot, so one cannot go up to the peak.
:::step At the limit the swing just reaches $\delta_{max} = \pi - \delta_1$ with $A_1 = A_2$, so the whole area from 0 to $\delta_{max}$ cancels:
$P_m\,\delta_{max} = \int_0^{\delta_{max}}P_{max}\sin\delta\,d\delta = P_{max}(1 - \cos\delta_{max})$
:::step Put $P_m = P_{max}\sin\delta_1$ and $\delta_{max} = \pi - \delta_1$
$\sin\delta_1(\pi - \delta_1) = 1 + \cos\delta_1$
:::step Solve by trial
$\delta_1 \approx 46.4^\circ$
:::step $P_m = P_{max}\sin46.4^\circ$
$0.724P_{max}$
:::answer $\ans{\text{about } 72\%\text{ of } P_{max}}$, less than the steady-state limit
:::remember **Sudden step from zero: 72 % of P_max.**
```

## A fault, and the race against the breaker

Now the big one: a three-phase fault right at the generator's terminals. During the fault the voltage there is zero, so **no power gets out at all**: $P_e = 0$. The whole of $P_m$ goes into speeding the rotor up. The breakers then clear the fault and the line returns (here we take the same curve before and after).

![Three-phase fault with Pe = 0, cleared at the critical angle: A1 = A2 = 0.865](fig:c-ps12-fault)

The longer the fault lasts, the further $\delta$ runs along the axis and the wider $A_1$ becomes, while the room left for $A_2$ shrinks. There is one clearing angle where they just match: the **critical clearing angle** $\delta_{cr}$.

**Deriving $\delta_{cr}$.** With $P_m = P_{max}\sin\delta_0$ and $\delta_{max} = \pi - \delta_0$:

- Gained during the fault (a rectangle, since $P_e = 0$): $A_1 = P_m(\delta_{cr} - \delta_0)$
- Room after clearing: $A_2 = \int_{\delta_{cr}}^{\delta_{max}}(P_{max}\sin\delta - P_m)\,d\delta = P_{max}(\cos\delta_{cr} - \cos\delta_{max}) - P_m(\delta_{max} - \delta_{cr})$

Set $A_1 = A_2$. The $P_m\delta_{cr}$ terms cancel, and $\cos\delta_{max} = -\cos\delta_0$:
$$P_m(\pi - 2\delta_0) = P_{max}(\cos\delta_{cr} + \cos\delta_0)$$
Divide by $P_{max}$ and use $P_m/P_{max} = \sin\delta_0$.

**Deriving $t_{cr}$.** During the fault $P_a = P_m$ is constant, so the rotor has a steady acceleration, just like a stone falling under gravity:
$$\frac{d^2\delta}{dt^2} = \frac{\omega_sP_m}{2H}\quad\Rightarrow\quad \delta = \delta_0 + \frac{\omega_sP_m}{4H}t^2$$
Put $\delta = \delta_{cr}$ and solve for $t$.

```formula
Critical clearing angle for a 3-phase fault at the sending end ($P_e = 0$ during fault), same pre- and post-fault curve:
$$\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0$$
Critical clearing time (only when $P_e = 0$ during the fault):
$$t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_sP_m}}$$
($\delta$ in radians, $\omega_s = 2\pi f$.)
```

```example Critical clearing angle and time
A $\given{50\ \text{Hz}}$ generator with $\given{H = 5\ \text{s}}$ sends $\given{1\ \text{pu}}$ over a link with $\given{P_{max} = 2\ \text{pu}}$. A three-phase fault at its terminals stops all power transfer until cleared; the link is the same afterwards. Find the critical clearing angle and time.
:::given $P_m = 1$, $P_{max} = 2$ pu, $H = 5$ s, $f = 50$ Hz
:::find $\delta_{cr}$ and $t_{cr}$
:::idea During the fault it only speeds up. The brakes after clearing must just suffice.
:::step $\sin\delta_0 = 1/2$
$\delta_0 = 30^\circ = 0.5236$ rad
:::step $\fx{\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0} = (2.0944)(0.5) - 0.8660$
$0.1812$, so $\delta_{cr} = 79.56^\circ$
:::step Check: $A_1 = 1\times(79.56^\circ - 30^\circ)$ in radians
$0.865$
:::step $A_2 = 2(\cos79.56^\circ + \cos30^\circ) - (150^\circ - 79.56^\circ)$ in radians
$2.0945 - 1.2294 = 0.865$ (equal, as it should be)
:::step $\fx{t_{cr} = \sqrt{4H(\delta_{cr} - \delta_0)/\omega_sP_m}} = \sqrt{4\times5\times0.865/314.16}$
$\sqrt{0.0551} = 0.235$ s
:::answer $\ans{\delta_{cr} = 79.6^\circ,\ t_{cr} \approx 0.235\ \text{s}}$ (about 12 cycles)
:::remember **cos δ_cr = (π − 2δ₀) sin δ₀ − cos δ₀. Radians!**
```

![During the fault the angle runs away faster and faster; it reaches 79.6° at 0.235 s](fig:c-ps12-clock)

The curve explains why fast breakers matter so much. Because $\delta$ grows with $t^2$, the first tenth of a second costs only 9° (30° to 39°). The next tenth costs 27° more. A breaker that clears in 0.1 s (5 cycles) leaves $A_1 = 0.157$ against 1.35 of room: a big margin. One that takes 0.25 s loses the machine.

## When some power still gets out during the fault

Most faults are not a dead short at the generator terminals. A fault out on a line, or an unsymmetrical fault, still lets some power through: during the fault $P_e = P_{2}\sin\delta$ with $P_2$ smaller than before. And clearing it often means tripping the faulted line, so after the fault the curve is lower than before: $P_e = P_3\sin\delta$. Three curves, one for each stage.

The same area balance, done with these curves ($\delta_{max} = \pi - \sin^{-1}(P_m/P_3)$ now comes from the post-fault curve), gives the general result:

```formula
General critical clearing angle (during-fault curve $P_2$, post-fault curve $P_3$):
$$\cos\delta_{cr} = \frac{P_m(\delta_{max} - \delta_0) + P_3\cos\delta_{max} - P_2\cos\delta_0}{P_3 - P_2}$$
with $\delta_{max} = 180^\circ - \sin^{-1}(P_m/P_3)$. Put $P_2 = 0$ and $P_3 = P_{max}$ to get back the simple formula. There is no simple time formula here: $P_a$ changes with $\delta$ during the fault, so the time needs a step-by-step solution.
```

```example A fault on one of two parallel lines
Before the fault $\given{P_{max} = 2}$ and $\given{P_m = 1}$ pu. During the fault the link can carry $\given{P_2 = 0.5\sin\delta}$. The faulted line is then tripped, leaving $\given{P_3 = 1.5\sin\delta}$. Find the critical clearing angle.
:::given $P_m = 1$, $\delta_0 = 30^\circ$, $P_2 = 0.5$, $P_3 = 1.5$
:::find $\delta_{cr}$
:::idea Three curves: before, during, after. Take each for its part of the way.
:::step Post-fault limit $\delta_{max} = 180^\circ - \sin^{-1}(1/1.5)$
$180^\circ - 41.81^\circ = 138.19^\circ$ (2.4119 rad)
:::step Numerator $1\times(2.4119 - 0.5236) + 1.5\cos138.19^\circ - 0.5\cos30^\circ$
$1.8883 - 1.1180 - 0.4330 = 0.3372$
:::step Divide by $P_3 - P_2 = 1.0$
$\cos\delta_{cr} = 0.3372$
:::answer $\ans{\delta_{cr} \approx 70.3^\circ}$
:::remember **cos δ_cr = (P_m(δ_max − δ₀) + P₃cos δ_max − P₂cos δ₀)/(P₃ − P₂).**
```

Compare with 79.6° for the same machine with the line intact after the fault. Losing a line lowers the post-fault curve, shrinks the room for $A_2$, and so the breaker must act earlier even though some power gets out during the fault.

```remember
- **Critical clearing angle/time:** the fault must be cleared before this, or the machine loses synchronism.
- Faster clearing → smaller $A_1$ → more stable. $\delta$ grows with $t^2$ during the fault, so each extra cycle costs more than the last.
- If one of two parallel lines trips (no fault), the post-fault $P_{max}$ falls; the rotor swings past the new balance point and oscillates about it if stable.
```

```watchout
The equal area criterion directly applies to **one machine – infinite bus** or two-machine systems. Multi-machine systems need numerical (step-by-step) solution of the swing equations.
```

## How the exam asks it

```remember
- $A_1 = A_2$ comes from multiplying the swing equation by $2\,d\delta/dt$ and integrating: the swing stops when the net area is zero.
- Stable if the decelerating area $A_2$ can equal the accelerating area $A_1$ before $\delta$ reaches $\delta_{max} = 180° - \delta_1$.
- Critical clearing angle: the largest angle at which the fault can be cleared and still keep $A_1 = A_2$.
- Fault with zero transfer during the fault: $\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0$; $t_{cr} = \sqrt{4H(\delta_{cr}-\delta_0)/\omega_sP_m}$.
- Largest sudden load from no load: about 72 % of $P_{max}$.
```

**Typical GATE-style question:** *"The equal area criterion is used to judge the… of a single machine connected to an infinite bus."* **Transient stability.**
