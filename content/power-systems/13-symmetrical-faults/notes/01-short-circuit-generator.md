## Why we must know the fault current

When a short circuit happens, current rises to 10 to 20 times its normal value within a fraction of a cycle. Breakers must be strong enough to interrupt it, bus bars strong enough to survive its forces, and relays set to see it. All of that needs one number for each point of the grid: **how big is the fault current?** This topic shows what that current looks like on a generator, and why it is largest in the first few cycles.

## What a fault is

```definition
A **fault** is any abnormal condition that makes current leave its normal path, usually a **short circuit**: a conductor touches another conductor or the earth (a tree branch, a broken insulator, lightning flashover, a bird).
```

Fault currents are many times the normal current. They overheat conductors, create huge mechanical forces in windings and busbars, cause dips in voltage for everyone nearby, and can make generators fall out of step. We calculate them for two reasons:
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

A **three-phase fault** is the only **symmetrical (balanced)** fault: all three phases stay balanced, so we can solve it **per phase**, like a normal balanced circuit. The other three are **unsymmetrical** and need symmetrical components (next chapter).

## A short circuit on an RL circuit: the DC offset

Before looking at a generator, look at the simplest case. A sinusoidal source $v = V_m\sin(\omega t + \alpha)$ is suddenly connected (at $t = 0$) to a series $R$–$L$ circuit (this is how a line looks when a fault closes on it).

```formula
$$i(t) = \underbrace{\frac{V_m}{Z}\sin(\omega t + \alpha - \theta)}_{\text{steady-state AC}} \;-\; \underbrace{\frac{V_m}{Z}\sin(\alpha - \theta)\,e^{-Rt/L}}_{\text{DC offset (decays)}}$$
$Z = \sqrt{R^2 + \omega^2L^2}$, $\theta = \tan^{-1}(\omega L/R)$, $\alpha$ = point on the voltage wave where the fault occurs.
```

Why the DC part: an inductor's current cannot jump. At $t = 0$ the current is 0, but the AC part would want to start at $\frac{V_m}{Z}\sin(\alpha - \theta)$. The DC term is exactly the opposite of that, so the total starts at zero; it then decays with time constant $L/R$.

```remember
- **No DC offset** when $\alpha = \theta$ (the fault occurs at the instant the steady current would pass through zero).
- **Maximum DC offset** when $\alpha - \theta = \pm90^\circ$. For a mostly inductive circuit ($\theta \approx 90^\circ$) this means the fault happens near a **voltage zero** ($\alpha \approx 0$). Then the first current peak can reach nearly **twice** the AC peak (the **doubling effect**).
- Circuit breakers must be rated for this asymmetric first peak (**making capacity** ≈ 2.55 × rms symmetrical breaking current).
```

```example Angle for zero or maximum DC offset
:::given
$R = 3.77\ \Omega$, $L = 10$ mH, $v = 150\sin(377t + \alpha)$.
:::find
$\alpha$ for zero DC offset and for maximum DC offset.
:::step $\omega L = 377\times0.01$
$3.77\ \Omega$
:::step $\theta = \tan^{-1}(3.77/3.77)$
$45^\circ$
:::step Zero offset: $\alpha = \theta$
$45^\circ$
:::step Maximum offset: $\alpha - \theta = -90^\circ$ (or $+90^\circ$)
$\alpha = -45^\circ$ (or $135^\circ$)
:::answer
No DC offset at $\alpha = 45^\circ$; maximum offset at $\alpha = -45^\circ$ (equivalently $135^\circ$).
```

![Short circuit at a voltage zero: the current has a decaying DC offset](fig:c-ps13-offset)

## Short circuit at the terminals of an unloaded generator

When a generator's terminals are suddenly shorted, the armature current does not settle at once. Look at the AC envelope of the current (ignoring the DC offset): it starts very high and falls in **two stages** to a steady value.

Why: the sudden armature current tries to change the flux in the rotor. The **damper (amortisseur) windings** and the **field winding** on the rotor oppose this change (Lenz's law), keeping the flux trapped for a while. While they oppose, the machine behaves as if it had a **small** reactance.

```definition
- **Subtransient reactance $X_d''$** — the first few cycles, while the damper windings oppose (smallest; gives the largest current).
- **Transient reactance $X_d'$** — next, while only the field winding opposes (lasts up to a second or so).
- **Synchronous reactance $X_d$** — steady state, after all rotor currents have died (largest).
$$X_d'' < X_d' < X_d$$
```

```formula
$$I'' = \frac{E}{X_d''}, \qquad I' = \frac{E}{X_d'}, \qquad I_{ss} = \frac{E}{X_d}$$
Typical values (pu): $X_d'' \approx 0.1$–0.25, $X_d' \approx 0.2$–0.35, $X_d \approx 1$–2.
```

```example Initial vs final fault current
:::given
50 MVA alternator, $X_s = 1.0$ pu, $X_d'' = 0.2$ pu; unloaded at rated voltage; 3-phase short at the terminals.
:::find
Ratio of initial symmetrical (rms) fault current to final steady-state fault current.
:::step Initial: $I'' = 1/0.2$
$5$ pu
:::step Final: $I_{ss} = 1/1.0$
$1$ pu
:::step Ratio
$5/1 = 5$
:::answer
5. (The generator size does not matter: both are on the same base.)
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
- Generator: $X_d'' < X_d' < X_d$; current falls from $E/X_d''$ to $E/X_d$.
```

```watchout
- The largest current uses the **smallest** reactance ($X_d''$).
- $\theta$ is the impedance angle, $\alpha$ is the voltage angle at the fault instant.
```

**Typical GATE-style question:** *"The reactance that decides the current in the first few cycles of a generator short circuit is…"* **The subtransient reactance $X''_d$.**
