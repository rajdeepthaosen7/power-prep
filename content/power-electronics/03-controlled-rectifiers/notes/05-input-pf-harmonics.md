## The supply side of a converter

So far we looked at the DC side. Now look at the AC side. A converter with a large inductive load draws a current that is **not sinusoidal**: it is a flat-topped block (square or quasi-square). Such a current contains a **fundamental** plus **harmonics**. This matters because:
- harmonics heat transformers and cables and disturb other loads;
- the power factor becomes worse than $\cos\alpha$.

## Power when only the current has harmonics

Let the supply voltage be a pure sine $v = V_m\sin\omega t$, and the current $i = I_{1m}\sin(\omega t - \phi_1) + I_{3m}\sin(3\omega t - \phi_3) + \dots$

The average of a product of two sines of **different** frequencies is zero. So only the fundamental current makes average power:

```formula
$$P = V\,I_1\cos\phi_1 \qquad(\text{rms values})$$
$$I = \sqrt{I_1^2 + I_3^2 + I_5^2 + \cdots} \qquad(\text{harmonics add to the rms current})$$
```

The power factor is real power divided by apparent power $VI$:

```formula
$$\text{pf} = \frac{VI_1\cos\phi_1}{VI} = \underbrace{\frac{I_1}{I}}_{\text{distortion factor}}\times\underbrace{\cos\phi_1}_{\text{displacement factor}}$$
$$\text{THD} = \frac{\sqrt{I^2 - I_1^2}}{I_1}, \qquad \text{distortion factor} = \frac{1}{\sqrt{1 + \text{THD}^2}}$$
```

```remember
- **Displacement factor** $\cos\phi_1$: the phase shift of the fundamental (depends on $\alpha$).
- **Distortion factor** $I_1/I$: how much of the current is useful fundamental (depends on the waveshape).
- Peak or rms values both work in the ratio $I_1/I$, as long as you use the same kind for all terms.
```

```example Fundamental + 3rd harmonic
:::given
$v = 325\sin\omega t$; $i = 12\sin\omega t + 9\sin3\omega t$.
:::find
Power factor.
:::step Displacement: fundamental in phase
$\cos\phi_1 = 1$
:::step $I_1/I$ with peak values: $\sqrt{12^2 + 9^2}$
$\sqrt{144 + 81} = 15$
:::step Distortion factor
$12/15 = 0.8$
:::answer
pf = 0.80.
```

```example Three harmonics, lagging fundamental
:::given
$v = 230\sqrt2\sin\omega t$; $i = 10\sin(\omega t - 60^\circ) + 4\sin(3\omega t - 30^\circ) + 3\sin(5\omega t - 60^\circ)$.
:::find
Power factor.
:::step $\sqrt{10^2 + 4^2 + 3^2} = \sqrt{125}$
$11.18$
:::step Distortion factor $10/11.18$
$0.894$
:::step Displacement factor $\cos60^\circ$
$0.5$
:::step Multiply
$0.894\times0.5 = 0.447$
:::answer
pf ≈ 0.45 lagging. (0.5 is only the displacement factor.)
```

```remember
If the **voltage** also has harmonics, each same-order pair adds power: $P = \sum V_nI_n\cos\phi_n$ (as in the wattmeter topic of Measurements).
```

## Square and quasi-square currents

```formula
| Input current | Harmonics | Fundamental rms | Distortion factor |
|---|---|---|---|
| Square wave $\pm I_0$ (1-ph full converter, constant $I_d$) | all odd: 3, 5, 7… | $\dfrac{2\sqrt2}{\pi}I_0 = 0.9I_0$ | $0.9$ |
| Quasi-square, width $\pi - \alpha$ (1-ph semi) | odd | $0.9I_0\cos\dfrac{\alpha}{2}$ | |
| 120° quasi-square (3-ph 6-pulse bridge line current) | $6k \pm 1$: **5, 7, 11, 13…** (no 3rd, no even) | $\dfrac{\sqrt6}{\pi}I_d = 0.78I_d$ | $\dfrac{3}{\pi} = 0.955$ |
```

```remember
- In a square wave the $n$th harmonic is $1/n$ of the fundamental (5th = 20 %, 7th = 14.3 %).
- A **six-pulse** bridge draws **no triplen** harmonics: the lowest is the **5th** (250 Hz on 50 Hz), then 7th (350 Hz).
- Displacement factor: full converter $\cos\alpha$; semi-converter $\cos(\alpha/2)$ — the semi-converter's block of current is centred later, but only by $\alpha/2$.
```

```example Semi-converter fundamental
:::given
Quasi-square current of height $I_0 = 20$ A, positive from 30° to 180° (semi-converter, $\alpha = 30^\circ$).
:::find
Rms of the fundamental.
:::step Square-wave fundamental $0.9\times20$
$18$ A
:::step Width factor $\cos(\alpha/2) = \cos15^\circ$
$0.966$
:::step Multiply
$18\times0.966 = 17.39$ A
:::answer
17.39 A. Displacement factor $= \cos15^\circ = 0.966$ (block centred at 105°, 15° after the voltage peak).
```

## How the exam asks it

```remember
- Pure-sine voltage: only fundamental current gives power.
- pf = $(I_1/I)\times\cos\phi_1$ = distortion × displacement.
- Square wave: $I_1 = 0.9I_0$. 6-pulse: lowest harmonic 5th (250 Hz).
- Full converter DF $\cos\alpha$; semi $\cos(\alpha/2)$.
```

```watchout
- Add currents in squares for rms: $\sqrt{I_1^2 + I_3^2 + \dots}$, never $I_1 + I_3 + \dots$
- Do not stop at the displacement factor when harmonics are present.
```

**Typical GATE-style question:** For a single-phase full converter with a constant (ripple-free) load current, the input displacement factor is (A) cos α (B) sin α (C) 0.9 (D) 1. Answer: (A)
