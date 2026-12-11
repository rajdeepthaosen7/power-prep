## Even an unloaded transformer draws current

Connect the primary to the supply and leave the secondary open (no load). In an ideal transformer, with a perfect core, no current would flow at all. A real transformer draws a small current, the **no-load current** $I_0$, about **2 to 5 %** of rated current. Why? Because the real core asks for two things.

1. **To set up the flux.** Iron is very permeable, but not infinitely. Some mmf, and so some current, is needed to magnetise it. This part is the **magnetising current** $I_\mu$.
2. **To make up the iron loss.** Every cycle, the iron loses a little energy as hysteresis and eddy-current loss (Chapter 1). That power has to come from the supply. The current that carries this real power is the **working (core-loss) current** $I_w$.

```definition
- **Magnetising component $I_\mu$** (also $I_m$): sets up the core flux. It is **in phase with the flux**, so it **lags $V_1$ by 90°**. It takes no real power (it is reactive).
- **Working (core-loss) component $I_w$**: supplies the **iron loss**. It is **in phase with $V_1$** (real power).
$$I_0 = \sqrt{I_\mu^2 + I_w^2}\qquad I_w = I_0\cos\phi_0\qquad I_\mu = I_0\sin\phi_0$$
$\phi_0$ = the angle by which $I_0$ lags $V_1$; $\cos\phi_0$ = **no-load power factor**.
```

```formula
$$\text{Iron (core) loss} = V_1 I_0\cos\phi_0 = V_1 I_w$$
```

## The no-load phasor diagram

In a transformer the **flux is common to both windings**. So it is the natural **reference** phasor: we draw it first, along the horizontal, and place everything else relative to it.

![No-load phasor diagram](fig:em3-noload-phasor)

Build it in five steps:

1. Draw the flux $\phi$ along the horizontal. This is the reference.
2. $I_\mu$ makes the flux, so it is **in phase** with it: along $\phi$.
3. $E_1$ and $E_2$ are induced by the flux and **lag it by 90°** (topic 1): straight down.
4. The supply voltage must balance the induced emf, so $V_1 = -E_1$ (ignoring the tiny drop in the primary on no load): straight up, **90° ahead** of the flux.
5. $I_w$ is in phase with $V_1$: a short arrow up. Add $I_\mu$ and $I_w$ as phasors to get $I_0$. It lags $V_1$ by $\phi_0$, which is close to 90°.

```remember
- The iron loss is small, but a fair amount of magnetising current is needed, so $I_\mu \gg I_w$.
- Hence $\phi_0$ is close to 90°, and the **no-load power factor is very low**, about **0.1 to 0.3 lagging**.
- It is low **because the magnetising component is large**, not because the loss component is large.
```

## The no-load equivalent circuit

On no load, the transformer behaves like two branches in parallel across the supply:

- a **resistance $R_0$** which draws $I_w$ and so stands for the **core loss**;
- a **reactance $X_0$** which draws $I_\mu$ and so stands for the **magnetising** action.

```formula
$$R_0 = \frac{V_1}{I_w}\qquad X_0 = \frac{V_1}{I_\mu}\qquad Z_0 = \frac{V_1}{I_0}\ \text{at an angle } \phi_0 \text{ (inductive)}$$
```

```example Worked example 1: the two components
A transformer on no load takes $\given{0.5\ \text{A}}$ at a power factor of $\given{0.2}$ lagging from a $\given{230\ \text{V}}$ supply. Find the iron loss and the two components of the no-load current.
:::given $I_0 = 0.5$ A, $\cos\phi_0 = 0.2$, $V_1 = 230$ V
:::find iron loss, $I_w$, $I_\mu$
:::step Working component. $\fx{I_w = I_0\cos\phi_0}$
$0.5 \times 0.2 = 0.1$ A
:::step $\sin\phi_0$ from $\cos\phi_0$.
$\sqrt{1 - 0.2^2} = \sqrt{0.96} = 0.98$
:::step Magnetising component. $\fx{I_\mu = I_0\sin\phi_0}$
$0.5 \times 0.98 = 0.49$ A
:::step Iron loss. $\fx{V_1I_w}$
$230 \times 0.1 = 23$ W
:::answer $\ans{\text{iron loss } 23\ \text{W},\ I_w = 0.1\ \text{A},\ I_\mu = 0.49\ \text{A}}$. Almost all of $I_0$ is magnetising.
```

```example Worked example 2: magnetising branch from waveforms (APSC-type)
A voltage $v = \given{400\sin314t}$ is applied to a transformer on no load. The no-load current is $i_0 = \given{2\sin(314t - 85°)}$. Find the magnetising branch impedance.
:::given $V_m = 400$ V, $I_m = 2$ A, current lags by $85°$
:::find $Z_0$
:::step Magnitude: ratio of peaks (same as ratio of rms). $\fx{|Z_0| = V_m/I_m}$
$400 \div 2 = 200\ \Omega$
:::step Current lags voltage by 85°, so the impedance angle is $+85°$ (inductive).
$Z_0 = 200\angle 85°\ \Omega$
:::step No-load power factor.
$\cos 85° = 0.087$
:::answer $\ans{Z_0 = 200\angle85°\ \Omega}$; no-load pf 0.087 lagging.
```

## What happens when load is connected

Now connect a load. The secondary current $I_2$ flows, and its mmf $N_2I_2$ tries to **oppose** (weaken) the core flux (Lenz's law).

But the flux cannot fall much: $\phi_m \approx V_1/(4.44fN_1)$ is fixed by the supply voltage. So as soon as the flux starts to fall, the back emf $E_1$ falls a little, and the primary draws **extra** current. This extra current, the **load component** $I_2'$, has exactly the mmf needed to cancel the secondary's mmf:

$$N_1 I_2' = N_2 I_2\qquad\Rightarrow\qquad I_2' = \frac{N_2}{N_1}I_2$$

The flux returns to (almost) its no-load value. The total primary current is the **phasor** sum:

```formula
$$\vec I_1 = \vec I_0 + \vec I_2'$$
```

This is the beautiful self-adjusting nature of a transformer: the primary takes from the supply just what the secondary gives to the load, plus the small $I_0$.

```example Worked example 3: primary current with a resistive load (APSC-type)
A transformer has a turns ratio $N_1:N_2 = \given{1:2}$. It feeds a purely resistive load. The magnetising current is $\given{1\ \text{A}}$ and the secondary current is $\given{1\ \text{A}}$. Neglect core loss and leakage. Find the primary current.
:::given $N_2/N_1 = 2$, $I_\mu = 1$ A, $I_2 = 1$ A (in phase with $V$)
:::find $I_1$
:::step Load component. $\fx{I_2' = (N_2/N_1)I_2}$
$2 \times 1 = 2$ A, in phase with $V$ (resistive load)
:::step Magnetising current lags $V$ by 90°.
$1$ A at $-90°$
:::step The two are at right angles, so use Pythagoras. $\fx{I_1 = \sqrt{I_2'^2 + I_\mu^2}}$
$\sqrt{2^2 + 1^2} = \sqrt5 = 2.24$ A
:::answer $\ans{I_1 \approx 2.24\ \text{A}}$ (not 3 A: currents at 90° do not add arithmetically)
```

## Harmonics in the magnetising current

The supply voltage is a sine wave, so the flux must also be a sine wave ($V \approx 4.44fN\phi_m$ holds at every instant). But the iron's B-H curve **bends** at high flux (saturation). To push the flux to its peak, the current must rise **much faster** near the peaks. So the magnetising current is not a sine wave: it is **peaky**.

Such a peaky wave contains odd harmonics, mainly the **3rd** (then 5th, 7th). So:

```remember
The **magnetising current is rich in the 3rd harmonic**, because of saturation (and hysteresis) of the core.
```

## Inrush current: the switching-on surge

![Flux when switched on at voltage maximum and at voltage zero](fig:em3-inrush)

At the moment of switching on, the core flux starts from zero (or its small residual value). But the steady-state flux, which lags the voltage by 90°, has its own value at that instant. The flux cannot jump, so for a while it carries an offset (just like the DC offset in an RL circuit).

- **Switched on at voltage maximum** (panel a): the steady-state flux happens to be **zero** at that instant. Flux starts from zero, which is exactly where it should be. **No offset, no inrush.**
- **Switched on at voltage zero** (panel b): the steady-state flux should be at $-\phi_m$, but it starts at zero. So the flux rises from zero up to about $2\phi_m$: the **doubling effect**. At twice the normal flux the core is deep in saturation, and the magnetising current becomes huge, **6 to 10 times rated current** (in large transformers even more), dying away over several cycles.

```remember
- **Maximum inrush:** switched on at **voltage zero**. **Minimum inrush:** switched on at **voltage maximum**.
- Residual flux in the same direction makes it worse.
- Inrush current is rich in the **2nd harmonic**. **Differential relays** use **2nd-harmonic restraint** so that they do not trip on inrush.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $I_0$ = 2 to 5 % of rated; components $I_\mu$ (lags $V$ by 90°) and $I_w$ (in phase with $V$).
- No-load pf is low because the **magnetising component is large**.
- Phasor diagram reference: the **core flux** (common to both windings). $E$ lags the flux by 90°.
- $R_0 = V/I_w$ (core loss), $X_0 = V/I_\mu$ (magnetising).
- $\vec I_1 = \vec I_0 + \vec I_2'$, added as phasors.
- Magnetising current: rich in the **3rd harmonic**. Inrush current: rich in the **2nd harmonic**.
- Switch on at **voltage maximum** for minimum inrush.
```

```watchout
- Add $I_0$ and $I_2'$ as **phasors**, never arithmetically.
- A large **iron-loss** component would **raise** the no-load pf. It is the large magnetising component that keeps it low.
- Inrush is worst at **voltage zero**, not at voltage maximum.
```
