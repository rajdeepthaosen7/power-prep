## What a transformer does

A **transformer** is a static machine (no moving parts) that transfers AC power from one circuit to another **at the same frequency**, usually changing the voltage up or down. It works only on **AC**.

It has:
- a **core** of thin, insulated silicon-steel **laminations** (to keep eddy-current and hysteresis losses small);
- a **primary winding** ($N_1$ turns) connected to the supply;
- a **secondary winding** ($N_2$ turns) connected to the load.

The two windings are not connected electrically; they are linked only by the **magnetic flux** in the core (**mutual induction**). Chapter 1 (Magnetic basics, "Ideal transformer") introduced the ideal case; here we build the full practical picture.

## How it works

1. The AC supply drives a small current through the primary.
2. That current sets up an alternating flux $\phi = \phi_m\sin\omega t$ in the core.
3. The same flux passes through both windings.
4. By Faraday's law, an emf is induced in each turn: $e = -\dfrac{d\phi}{dt}$.
5. So both windings get the **same volts per turn**, and the winding with more turns gets more voltage.

```remember
- On **DC** the flux would be constant → no induced emf → the primary current would be limited only by its small resistance → the winding burns. Never connect a transformer to DC.
- The emf **lags the flux by 90°**: with $\phi = \phi_m\sin\omega t$, $e = -N\omega\phi_m\cos\omega t = N\omega\phi_m\sin(\omega t - 90^\circ)$.
```

## The EMF equation

From step 4, the peak emf per turn is $\omega\phi_m = 2\pi f\phi_m$. Its rms value is $\dfrac{2\pi f\phi_m}{\sqrt2} = 4.44f\phi_m$.

```formula
$$E_1 = 4.44\,f\,N_1\,\phi_m, \qquad E_2 = 4.44\,f\,N_2\,\phi_m \qquad (\phi_m = B_mA_i)$$
$f$ = frequency (Hz), $\phi_m$ = peak core flux (Wb), $B_m$ = peak flux density (T), $A_i$ = net iron area (m²).
```

```example Number of turns
:::given
A 230 V, 50 Hz primary; core area 0.01 m²; peak flux density 1.2 T.
:::find
Primary turns.
:::step $\phi_m = 1.2\times0.01$
$0.012$ Wb
:::step $4.44\times50\times0.012$
$2.664$ V per turn
:::step $N_1 = 230/2.664$
$86.3$
:::answer
About 87 turns.
```

## Transformation ratio

Dividing the two emf equations:

```formula
$$\frac{E_2}{E_1} = \frac{N_2}{N_1} = K \qquad\text{and (ideal, power in = power out)}\qquad \frac{I_2}{I_1} = \frac{N_1}{N_2} = \frac1K$$
```

```remember
- $K > 1$: **step-up**; $K < 1$: **step-down**.
- The winding with **more turns** has **higher voltage** and **lower current**.
- VA is the same on both sides: $V_1I_1 = V_2I_2$ (ideal).
```

## Voltage and frequency: keep $V/f$ constant

From $V \approx 4.44fN\phi_m$: $\phi_m \propto \dfrac{V}{f}$.

```remember
- Same $V/f$ → same flux → same magnetising current.
- Running a 50 Hz transformer on a **lower** frequency at the **same** voltage raises the flux, saturates the core, and the magnetising current shoots up.
- Raising the voltage at the same frequency does the same.
```

```example Changing frequency
:::given
A 400/230 V, 50 Hz transformer; LV winding to be fed at 25 Hz.
:::find
LV voltage for the same magnetising current.
:::step Keep $V/f$: $230\times\dfrac{25}{50}$
$115$ V
:::answer
115 V.
```

```example Feeding from the other side
:::given
200/100 V, 50 Hz transformer, to be excited at 40 Hz from the 100 V side, same exciting current.
:::find
Voltage.
:::step $100\times\dfrac{40}{50}$
$80$ V
:::answer
80 V.
```

## Quick revision

```remember
- Transformer: AC only, same frequency, mutual induction, laminated core.
- $E = 4.44fN\phi_m$; $E_2/E_1 = N_2/N_1$; $I_2/I_1 = N_1/N_2$.
- emf lags flux by 90°.
- Flux ∝ $V/f$: keep $V/f$ constant to keep the same flux and magnetising current.
```

```watchout
- The 4.44 already includes the rms conversion; use peak flux $\phi_m$, not rms flux.
- Current ratio is the **inverse** of the turns ratio.
```
