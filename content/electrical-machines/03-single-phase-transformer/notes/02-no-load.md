## The practical transformer on no load

Even with no load, the primary draws a small current $I_0$, the **no-load current** (2–5 % of rated). It has two jobs:

```definition
- **Magnetising component $I_m$** (or $I_\mu$): sets up the core flux. It is **in phase with the flux** and lags $V_1$ by 90°. It does no work (reactive).
- **Working (core-loss) component $I_w$**: supplies the **iron (core) losses** (hysteresis + eddy current). It is **in phase with $V_1$**.
$$I_0 = \sqrt{I_m^2 + I_w^2}, \qquad I_w = I_0\cos\phi_0, \qquad I_m = I_0\sin\phi_0$$
```

```remember
- Iron loss is small, but a lot of magnetising current is needed, so $I_m \gg I_w$: the **no-load power factor is very low** (about 0.1–0.3 lagging).
- Core loss $= V_1I_0\cos\phi_0 = V_1I_w$.
```

## The no-load phasor diagram

Since the flux is common to both windings, it is drawn as the **reference** phasor:
1. $\phi$ along the horizontal axis.
2. $I_m$ along $\phi$.
3. $E_1$ and $E_2$ lag $\phi$ by 90° (they are induced by it).
4. $V_1 = -E_1$ (ignoring the tiny primary drop) leads $\phi$ by 90°.
5. $I_w$ in phase with $V_1$; $I_0$ is the sum of $I_m$ and $I_w$, lagging $V_1$ by $\phi_0$ (close to 90°).

## The magnetising branch

On no load the transformer looks like a shunt branch across the supply:

```formula
$$R_0 = \frac{V_1}{I_w}\ \ (\text{represents core loss}), \qquad X_0 = \frac{V_1}{I_m}\ \ (\text{represents magnetising})$$
$$Z_0 = \frac{V_1}{I_0}\ \ \text{at an angle of } \phi_0 \text{ (inductive)}$$
```

```example Magnetising branch from waveforms
:::given
$v = 400\sin314t$; no-load current $i_0 = 2\sin(314t - 85^\circ)$.
:::find
Magnetising branch impedance.
:::step $|Z| = 400/2$
$200\ \Omega$
:::step Current lags by 85° → inductive angle
$+85^\circ$
:::answer
$200\angle85^\circ\ \Omega$; no-load pf $= \cos85^\circ = 0.087$.
```

## Primary current on load

When a load draws $I_2$, the secondary mmf $N_2I_2$ tries to change the core flux. The primary immediately draws an extra **load component** $I_2' = \dfrac{N_2}{N_1}I_2$ whose mmf cancels it, so the flux stays (almost) the same. Then:

```formula
$$\vec I_1 = \vec I_0 + \vec I_2' \qquad\text{(phasor sum)}$$
```

```example Primary current with a resistive load
:::given
Turns ratio 1:2; magnetising current 1 A (core loss neglected); secondary current 1 A into a resistor.
:::find
Primary current.
:::step Load component: $1\times\dfrac21$
$2$ A, in phase with $V$
:::step Magnetising current lags $V$ by 90°
$1$ A
:::step Phasor sum $\sqrt{2^2 + 1^2}$
$\sqrt5 = 2.24$ A
:::answer
2.24 A.
```

## Harmonics and inrush current

```remember
- **Harmonics:** the core's B–H curve bends (saturation). To get a sinusoidal flux (forced by a sinusoidal voltage), the magnetising current must be **peaky**, rich in the **3rd harmonic** (then 5th, 7th…).
- **Inrush current:** when a transformer is switched on, the flux must start from zero (or residual), but in steady state it should be at the value fixed by the voltage. If switched on at **voltage zero**, the flux has to swing up to nearly $2\phi_m$ (the doubling effect, like the DC offset of an RL circuit); the core saturates hard and the inrush current can reach 6–10 times rated current for a short time.
- **Minimum inrush:** switch on at **maximum voltage** (where the steady-state flux passes through zero).
- Inrush is rich in the **2nd harmonic**; differential relays use 2nd-harmonic restraint so they do not trip on it.
```

## Quick revision

```remember
- $I_0 = I_m + I_w$ (phasors); $I_m \gg I_w$ → low no-load pf.
- Phasor diagram reference: core flux; $E$ lags flux by 90°.
- $R_0 = V/I_w$, $X_0 = V/I_m$.
- $I_1 = I_0 + I_2'$ (phasor sum).
- Magnetising current: 3rd harmonic. Inrush: worst at voltage zero, least at voltage maximum; 2nd harmonic.
```

```watchout
- Add $I_0$ and $I_2'$ as phasors, never arithmetically.
- Large iron-loss component would **raise** the no-load pf; it is the large magnetising component that keeps it low.
```
