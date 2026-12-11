## Why windings deserve their own topic

Every AC machine you have studied, the alternator and the induction motor alike, has a distributed 3-phase winding in its stator slots. How those coils are laid out decides two things that matter a lot: **how much emf** you get from a given flux, and **how clean (sinusoidal)** that emf is. A badly laid-out winding gives a voltage full of harmonics, which heats equipment and interferes with telephone lines. This topic explains the two tricks every designer uses, **short pitching** and **distribution**, and how much emf each one costs.

## Electrical and mechanical degrees

One north–south pole pair under a conductor induces one full cycle of emf. So, electrically, **one pole pair = 360°**. A 2-pole machine gives one cycle per turn; a 4-pole machine gives two.

![Electrical and mechanical degrees](fig:em5-angles)

```formula
$$\fx{\theta_e = \frac{P}{2}\,\theta_m}$$
$$\fx{f = \frac{PN}{120}}\quad(N\ \text{in rpm})$$
**Pole pitch** = 180° electrical = the number of slots per pole.
```

Every angle in winding design (pitch, slot angle) is measured in **electrical** degrees.

```example Worked example 1: motor–generator set for a new frequency (GATE type)
Power at $\given{16.67\ \text{Hz}}$ is needed from a $\given{50\ \text{Hz}}$ grid. A synchronous motor on the grid drives a synchronous generator on the same shaft. Choose the poles of each.
:::given $f_m = 50$ Hz, $f_g = 16.67$ Hz, same shaft speed
:::find $P_m$, $P_g$
:::step Same speed: $\fx{120f_m/P_m = 120f_g/P_g}$, so $P_g/P_m = f_g/f_m$
$16.67 \div 50 = 1/3$
:::step The generator needs a third of the motor's poles. Try $P_m = 6$: speed
$6000 \div 6 = 1000$ rpm
:::step Generator with 2 poles at 1000 rpm: $\fx{f = PN/120}$
$2 \times 1000 \div 120 = 16.67$ Hz ✓
:::answer $\ans{\text{Motor 6 poles, generator 2 poles}}$
```

## The emf equation and the winding factor

```formula
$$\fx{E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w}, \qquad \fx{k_w = k_p \times k_d}$$
$\phi$ = flux per pole, $T_{ph}$ = turns per phase in series, $k_p$ = pitch factor, $k_d$ = distribution factor.
```

If all the turns of a phase sat in one slot pair exactly one pole pitch apart, their emfs would add up perfectly and $k_w$ would be 1. Real windings give up a few per cent of emf ($k_w \approx 0.9$ to $0.96$) in return for a much cleaner waveform.

## Pitch factor: short pitching

![Full-pitched and short-pitched coils](fig:em5-pitch)

A **full-pitched** coil has its two sides exactly **one pole pitch (180°)** apart. When one side is under the middle of a north pole, the other is under the middle of a south pole, so their emfs add directly.

A **short-pitched (chorded)** coil spans **less** than 180°, short by an angle $\alpha$. Its two side emfs are now slightly out of phase, so they add as phasors and the total is a little smaller.

```formula
$$\fx{k_p = \cos\frac{\alpha}{2}}, \qquad k_{pn} = \cos\frac{n\alpha}{2}\ \ \text{(for the }n\text{-th harmonic)}$$
Full pitch: $\alpha = 0$, $k_p = 1$.
To **remove** the $n$-th harmonic completely: $\cos\dfrac{n\alpha}{2} = 0$, so $\fx{\alpha = \dfrac{180°}{n}}$.
```

Why does this kill harmonics so well? The $n$-th harmonic sees the coil span as $n$ times larger in electrical angle. A short pitch that costs the fundamental only a little shifts the harmonic emfs by a large angle, so they cancel.

```example Worked example 2: removing the 5th harmonic (GATE type)
An alternator's coils are to be short-pitched so that the 5th-harmonic emf is zero. Find the short-pitch angle and the fundamental pitch factor.
:::given remove $n = 5$
:::find $\alpha$, $k_{p1}$
:::step $\fx{\alpha = 180°/n}$
$180 \div 5 = 36°$ (coil span $144°$)
:::step Fundamental: $\fx{k_p = \cos(\alpha/2)}$
$\cos18° = 0.951$
:::answer $\ans{\text{Short-pitch by } 36°;\ k_p = 0.951}$. The fundamental loses only 5 %, and the 5th harmonic is gone.
```

```example Worked example 3: the popular 5/6 pitch
A coil spans $\given{5/6}$ of a pole pitch. Find the pitch factors for the fundamental, 5th and 7th harmonics.
:::given span $= 5/6 \times 180° = 150°$, so $\alpha = 30°$
:::find $k_{p1}$, $k_{p5}$, $k_{p7}$
:::step Fundamental: $\cos(30/2)$
$\cos15° = 0.966$
:::step 5th: $\cos(5 \times 30/2)$
$\cos75° = 0.259$
:::step 7th: $\cos(7 \times 30/2)$
$\cos105° = -0.259$ (size 0.259)
:::answer $\ans{0.966,\ 0.259,\ 0.259}$. Both the 5th and the 7th drop to about a quarter, for only a 3.4 % loss of fundamental. That is why 5/6 pitch is so common.
```

```remember
**Short pitching:** shorter end connections (**saves copper**), **reduces harmonics** (better waveform), but slightly **reduces the fundamental emf**.
```

## Distribution factor: spreading the coils

A phase does not put all its coils in one slot. It spreads them over $m$ neighbouring slots under each pole. Neighbouring slots are a **slot angle** $\beta$ apart, so the coil emfs are shifted by $\beta$ from each other and add as phasors, like steps curving round an arc.

![The coil emfs add as phasors, so the total is a little less than the plain sum](fig:em5-distribution)

```formula
$$\fx{k_d = \frac{\sin(m\beta/2)}{m\,\sin(\beta/2)}}$$
$m$ = slots per pole per phase, $\beta$ = slot angle $= \dfrac{180°}{\text{slots per pole}}$.
For the $n$-th harmonic: $k_{dn} = \dfrac{\sin(nm\beta/2)}{m\sin(n\beta/2)}$.
```

```example Worked example 4: winding factor of a 36-slot, 4-pole winding
A 3-phase, $\given{4\text{-pole}}$, $\given{36\text{-slot}}$ winding has its coils short-pitched by $\given{one\ slot}$. Find $k_d$, $k_p$ and $k_w$.
:::given 36 slots, 4 poles, 3 phases, short by 1 slot
:::find $k_d$, $k_p$, $k_w$
:::step Slots per pole
$36 \div 4 = 9$
:::step Slot angle $\fx{\beta = 180°/\text{slots per pole}}$
$180 \div 9 = 20°$
:::step Slots per pole per phase
$m = 9 \div 3 = 3$
:::step $\fx{k_d = \sin(m\beta/2) / (m\sin(\beta/2))}$
$\sin30° \div (3\sin10°) = 0.5 \div 0.521 = 0.960$
:::step Short by one slot: $\alpha = 20°$. $\fx{k_p = \cos(\alpha/2)}$
$\cos10° = 0.985$
:::step $\fx{k_w = k_p k_d}$
$0.985 \times 0.960 = 0.945$
:::answer $\ans{k_d = 0.960,\ k_p = 0.985,\ k_w = 0.945}$
```

```example Worked example 5: distribution factor for the 5th harmonic
For the same winding ($\given{m = 3}$, $\given{\beta = 20°}$), find the 5th-harmonic distribution factor.
:::given $m = 3$, $\beta = 20°$, $n = 5$
:::find $k_{d5}$
:::step Top: $\sin(nm\beta/2) = \sin(5 \times 3 \times 20/2)$
$\sin150° = 0.5$
:::step Bottom: $m\sin(n\beta/2) = 3\sin50°$
$3 \times 0.766 = 2.298$
:::step Divide
$0.5 \div 2.298 = 0.218$
:::answer $\ans{k_{d5} \approx 0.22}$, against $0.96$ for the fundamental. Distribution, too, cuts harmonics far more than the fundamental.
```

```watchout
- Always work in **electrical** degrees. A one-slot short pitch on a 36-slot, 4-pole machine is $20°$ electrical, not $10°$ mechanical.
- $m$ is slots per pole **per phase**, not slots per pole.
- $k_d$ and $k_p$ are both less than 1, so $k_w$ is always below either of them.
```

## Constructional features and what they fix

The exam likes to match a feature to its machine and to the problem it solves.

```remember
| Feature | Machine | Problem reduced |
|---|---|---|
| **Damper bars** (in the pole faces) | synchronous | **hunting**; also start a synchronous motor |
| **Skewed rotor slots** | induction motor | **cogging (magnetic locking)**, slot harmonics, noise |
| **Compensating winding** (in the pole faces) | DC machine | **armature reaction** (flux distortion under the poles) |
| **Interpoles** | DC machine | sparking at the brushes (**commutation**) |
| **Short pitching, distributed winding** | AC machines | **harmonics** in the emf |
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $\theta_e = (P/2)\theta_m$; $f = PN/120$.
- $E = 4.44 f\phi T_{ph}k_w$, $k_w = k_pk_d$.
- $k_p = \cos(\alpha/2)$; remove the $n$-th harmonic with $\alpha = 180°/n$ (5th: 36°, 7th: 25.7°).
- 5/6 pitch: $k_{p1} = 0.966$, 5th and 7th cut to about 0.26.
- $k_d = \sin(m\beta/2)/(m\sin(\beta/2))$, $\beta = 180°/\text{slots per pole}$.
- Distributed winding and short chording: **better waveform, slightly lower emf**.
- Damper bars → hunting; skewing → cogging; compensating winding → armature reaction; interpoles → commutation.
```

**Typical GATE-style question:** *"Distributed winding and short chording in AC machines result in…"* The answer is a **reduction of harmonics and a slight reduction in the fundamental emf** (better waveform, lower emf).
