## Why a line sags

A conductor hung between two supports cannot be pulled perfectly straight: that would need an infinite tension. So it hangs in a curve. The vertical drop of the lowest point below the line joining the supports is the **sag**.

![A conductor between two supports at the same level: span l, sag S and ground clearance](fig:c-ps2-sag)

```remember
- **Small sag** means very high tension, and the conductor may snap.
- **Large sag** means more conductor, taller towers to keep the ground clearance, and more swing in the wind.
- So the sag is chosen as a balance. The tension used in calculations is the working tension: $T = \dfrac{\text{breaking strength}}{\text{factor of safety}}$ (factor of safety is usually 2).
- The **maximum sag** decides the **ground clearance**, so it decides the height of the towers.
- Sag **increases with temperature** (the conductor expands) and **decreases in cold weather** (it shrinks and the tension rises). Lines are strung by **stringing charts** that give sag and tension for each temperature.
```

## Supports at the same level

```formula
- Sag: $S = \dfrac{wl^2}{8T}$
  - $w$ = weight of the conductor per unit length (N/m or kg/m), $l$ = span, $T$ = tension at the lowest point.
- Length of conductor in one span: $L = l + \dfrac{8S^2}{3l}$
- Sag is proportional to $l^2$: **doubling the span makes the sag four times**.
- Sag is proportional to $w$ and inversely proportional to $T$.
```

```example Worked example 1: sag of a line
A conductor weighs 0.6 kg/m. The span is 200 m and the working tension is 1500 kg. Find the sag.
:::given $\given{w = 0.6\ \text{kg/m}},\ \given{l = 200\ \text{m}},\ \given{T = 1500\ \text{kg}}$
:::find $S$
:::step Formula for equal supports.
$S = \dfrac{wl^2}{8T}$
:::step Put in the values. $l^2 = 40\,000$.
$S = \dfrac{0.6 \times 40\,000}{8 \times 1500} = \dfrac{24\,000}{12\,000}$
:::answer $\ans{S = 2\ \text{m}}$
```

## Supports at different levels

On hills the two supports are at different heights. The lowest point O is no longer at the middle; it moves towards the **lower** support.

```formula
- Let the span be $l$, the difference in height of the supports $h$.
- Horizontal distance of O from the lower support: $x_1 = \dfrac{l}{2} - \dfrac{Th}{wl}$; from the higher support: $x_2 = \dfrac{l}{2} + \dfrac{Th}{wl}$.
- Sags measured from each support: $S_1 = \dfrac{wx_1^2}{2T}$, $S_2 = \dfrac{wx_2^2}{2T}$, with $S_2 - S_1 = h$.
```

```example Worked example 2: unequal supports
Span 300 m, $w = 1$ kg/m, $T = 2250$ kg, one support 6 m higher than the other. Find the sag from the lower support.
:::given $\given{l = 300\ \text{m}},\ \given{w = 1\ \text{kg/m}},\ \given{T = 2250\ \text{kg}},\ \given{h = 6\ \text{m}}$
:::find $S_1$
:::step Shift of the lowest point from mid-span.
$\dfrac{Th}{wl} = \dfrac{2250 \times 6}{1 \times 300} = 45\ \text{m}$
:::step Distance of O from the lower support.
$x_1 = 150 - 45 = 105\ \text{m}$
:::step Sag from the lower support.
$S_1 = \dfrac{1 \times 105^2}{2 \times 2250} = \dfrac{11\,025}{4500} = 2.45\ \text{m}$
:::answer $\ans{S_1 = 2.45\ \text{m}}$ (check: $x_2 = 195$ m, $S_2 = 8.45$ m, and $S_2 - S_1 = 6$ m ✓)
```

## Effect of wind and ice

```formula
- Ice of radial thickness $t$ on a conductor of diameter $d$ adds weight $w_i = \rho_{\text{ice}} \cdot \pi t(d + t)$ per metre.
- Wind of pressure $p$ (per unit projected area) pushes sideways with $w_w = p(d + 2t)$ per metre.
- Total (resultant) weight per metre: $w_t = \sqrt{(w + w_i)^2 + w_w^2}$.
- Sag in the slant direction: $S = \dfrac{w_tl^2}{8T}$; **vertical sag** $= S\cos\theta$, where $\tan\theta = \dfrac{w_w}{w + w_i}$.
```

```watchout
- Sag goes with the **square** of the span: double span → 4 times sag, not 2 times.
- With wind, the conductor swings sideways: the vertical sag is $S\cos\theta$, smaller than the slant sag $S$.
- On unequal supports the lowest point is nearer the **lower** support.
```

## Summary of this topic

- $S = \dfrac{wl^2}{8T}$; $L = l + \dfrac{8S^2}{3l}$.
- Maximum sag decides ground clearance and tower height.
- Sag rises with temperature, ice and span (as $l^2$).
- Unequal supports: $x_{1,2} = \dfrac{l}{2} \mp \dfrac{Th}{wl}$, $S = \dfrac{wx^2}{2T}$.

## How the exam asks it

```remember
- Equal levels: $S = \dfrac{wl^2}{8T}$ ($l$ = span).
- Sag ∝ span²: double the span, four times the sag.
- With wind and ice the effective weight is $\sqrt{(w + w_i)^2 + w_w^2}$; the sag is then slanted.
```

**Typical GATE-style question:** *"If the span of a line is doubled (same tension), the sag becomes…"* **Four times.**
