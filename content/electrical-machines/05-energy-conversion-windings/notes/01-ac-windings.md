## Basic ideas

```formula
Electrical and mechanical angles: $$\theta_e = \frac P2\theta_m$$ (P = number of poles).
Frequency of a machine: $$f = \frac{PN}{120}$$ (N in rpm).
**Pole pitch** = 180° electrical = slots per pole.
```

```example Motor–generator set for a new frequency
:::given
Need 16.67 Hz from a 50 Hz grid using a synchronous motor driving a synchronous generator on one shaft.
:::find
Suitable poles (motor, generator).
:::step Same speed: $\dfrac{120\times50}{P_m} = \dfrac{120\times16.67}{P_g}$
$\dfrac{P_g}{P_m} = \dfrac13$
:::step Try $P_m = 6$: speed $= 6000/6$
$1000$ rpm
:::step Generator at 1000 rpm with 2 poles: $f = 2\times1000/120$
$16.67$ Hz
:::answer
**Motor 6 poles, generator 2 poles.**
```

## EMF equation of an AC machine

```formula
$$E_{ph} = 4.44\,f\,\phi\,T_{ph}\,k_w, \qquad k_w = k_p\times k_d$$
$\phi$ = flux per pole, $T_{ph}$ = turns per phase in series, $k_w$ = winding factor.
```

## Pitch (coil span) factor

A **full-pitched** coil spans exactly one pole pitch (180°). A **short-pitched (chorded)** coil spans less, by an angle $\alpha$.

```formula
$$k_p = \cos\frac{\alpha}{2}, \qquad k_{pn} = \cos\frac{n\alpha}{2}\ \text{(for the }n\text{-th harmonic)}$$
Full pitch: $k_p = 1$.
To **remove** the $n$-th harmonic: $\cos\dfrac{n\alpha}{2} = 0$ → $\alpha = \dfrac{180^\circ}{n}$.
```

```example Removing the 5th harmonic
:::given
Want zero 5th-harmonic emf.
:::find
Short-pitch angle and fundamental pitch factor.
:::step $\alpha = 180^\circ/5$
$36^\circ$ (coil span $144^\circ$)
:::step Fundamental $k_p = \cos18^\circ$
$0.951$
:::answer
**Short-pitch by 36°;** the fundamental falls only to 95.1 %.
```

```remember
Short pitching: saves copper (shorter end connections), **reduces harmonics** (improves waveform), slightly reduces the fundamental emf. A 5/6 pitch (30° short) is a common compromise that greatly reduces both 5th and 7th.
```

## Distribution (breadth) factor

Coils of a phase are spread over several slots, so their emfs are slightly out of phase and add as phasors.

```formula
$$k_d = \frac{\sin(m\beta/2)}{m\sin(\beta/2)}$$
$m$ = slots per pole per phase, $\beta$ = slot angle $= \dfrac{180^\circ}{\text{slots per pole}}$.
For harmonics: $k_{dn} = \dfrac{\sin(nm\beta/2)}{m\sin(n\beta/2)}$.
```

```example Winding factor
:::given
3-phase, 4-pole, 36-slot winding; coils short-pitched by one slot.
:::find
$k_d$, $k_p$, $k_w$.
:::step Slots per pole $= 36/4$
$9$ → $\beta = 180/9 = 20^\circ$
:::step $m = 9/3$
$3$
:::step $k_d = \dfrac{\sin30^\circ}{3\sin10^\circ} = \dfrac{0.5}{0.521}$
$0.960$
:::step Short by one slot: $\alpha = 20^\circ$, $k_p = \cos10^\circ$
$0.985$
:::step $k_w = 0.960\times0.985$
$0.945$
:::answer
**$k_d = 0.960$, $k_p = 0.985$, $k_w = 0.945$.**
```

## Constructional features and what they fix

| Feature | Machine | Problem reduced |
|---|---|---|
| **Damper bars** (in pole faces) | synchronous | **hunting**; also allow starting of motors |
| **Skewed rotor slots** | induction motor | **magnetic locking (cogging)**, slot harmonics, noise |
| **Compensating winding** (in pole faces) | DC machine | **armature reaction** (flux distortion) |
| **Interpoles** | DC machine | sparking (commutation) |
| **Short pitching, distributed winding** | AC machines | harmonics in the emf |
