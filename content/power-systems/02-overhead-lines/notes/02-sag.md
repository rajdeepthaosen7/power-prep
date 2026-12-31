## Why a line sags

Hang a washing line and pull it as hard as you can. It still droops in the middle. Why can't you pull it straight?

The wire has weight, which pulls **down**. The only thing holding it up is the tension at the ends, and tension acts **along** the wire. If the wire were perfectly straight and level, the tension would be purely sideways, with no upward part at all to hold the weight. To get even a tiny upward part from a nearly flat wire, the tension must be enormous. A perfectly straight wire would need **infinite** tension. So every real line hangs in a curve, and the drop of its lowest point below the line joining the supports is the **sag**.

![A conductor between two supports at the same level: span l, sag S and ground clearance](fig:c-ps2-sag)

```remember
- **Small sag** means very high tension, and the conductor may snap.
- **Large sag** means more conductor, taller towers to keep the ground clearance, and more swing in the wind.
- So the sag is chosen as a balance. The tension used in calculations is the working tension: $T = \dfrac{\text{breaking strength}}{\text{factor of safety}}$ (factor of safety is usually 2).
- The **maximum sag** decides the **ground clearance**, so it decides the height of the towers.
- Sag **increases with temperature** (the conductor expands) and **decreases in cold weather** (it shrinks and the tension rises). Lines are strung by **stringing charts** that give sag and tension for each temperature.
```

## Finding the shape of the wire

Put the origin at the lowest point O. Cut out the piece of wire from O to some point P that is a horizontal distance $x$ away and a height $y$ above O. That piece is in balance under three forces:

![Free body of the piece from the lowest point O to a point P: tension T at O, weight w x at the middle, and the tension at P](fig:c-ps2-sag-fbd)

1. At O the wire is level, so the pull there is **horizontal**: tension $T$.
2. The **weight** of the piece. Real sags are small (2 to 10 m on a 300 m span), so the wire's length is almost exactly $x$. Its weight is $w x$, acting at its middle, a distance $x/2$ from O.
3. The **tension at P**, along the wire there. We do not know it, so we take moments about P to get rid of it.

Moments about P must balance. $T$ acts at a vertical distance $y$ below P; the weight acts at a horizontal distance $x/2$ from P:

$$T \cdot y = (w x)\cdot\frac{x}{2} \qquad\Rightarrow\qquad y = \frac{w x^2}{2T}$$

The wire hangs as a **parabola**. (The exact curve is a catenary, but for small sags the two match to well within a centimetre.)

### Supports at the same level

With both supports at the same height, the lowest point is at mid-span. The support is at $x = l/2$, and there the height above O is the sag:

$$S = \frac{w (l/2)^2}{2T} = \frac{w l^2}{8T}$$

Read the formula like a story: a heavier wire ($w$ up) sags more; a tighter wire ($T$ up) sags less; and the span enters **squared**, because a longer span both adds more weight **and** gives that weight a longer lever arm.

```formula
- Shape: $y = \dfrac{w x^2}{2T}$ (from the lowest point)
- Sag, equal supports: $S = \dfrac{wl^2}{8T}$
  - $w$ = weight of the conductor per unit length (N/m or kg/m), $l$ = span, $T$ = tension at the lowest point.
- Length of conductor in one span: $L = l + \dfrac{8S^2}{3l}$
- Sag is proportional to $l^2$: **doubling the span makes the sag four times**.
- Sag is proportional to $w$ and inversely proportional to $T$.
```

```example Worked example 1: sag of a line
A conductor weighs 0.6 kg/m. The span is 200 m and the working tension is 1500 kg. Find the sag.
:::given $\given{w = 0.6\ \text{kg/m}},\ \given{l = 200\ \text{m}},\ \given{T = 1500\ \text{kg}}$
:::find $S$
:::idea A washing line: heavier or longer, it hangs lower; pulled tighter, higher.
:::step Formula for equal supports.
$S = \dfrac{wl^2}{8T}$
:::step Put in the values. $l^2 = 40\,000$.
$S = \dfrac{0.6 \times 40\,000}{8 \times 1500} = \dfrac{24\,000}{12\,000}$
:::answer $\ans{S = 2\ \text{m}}$
:::more **In the hills** you see it from the road: long spans hang deep.

**Where does the 8 come from?** Half the span weighs $\dfrac{wl}{2}$ and pulls with the lever $\dfrac l4$; the tension holds it with the lever S: $TS = \dfrac{wl}{2}\cdot\dfrac l4$ ✓.

**Wrong turns**
- Breaking strength instead of working tension: $T = \dfrac{\text{ultimate strength}}{\text{safety factor}}$: most exam questions give these two.
- l = 100 with the 8: for the half span the formula is $\dfrac{wx^2}{2T}$.
- N and kg mixed: w and T must be in the same kind of unit.

**Scaling:** span × 2: sag × 4: 8 m. Tension × 2: 1 m. Same sag with double span needs four times the tension.

**Tower height:** ground clearance (6.1 m at 132 kV) + 2 m + string.

**Too little sag?** In winter the wire shrinks and could tear or pull down a tower. So the line workers use a sag table for the day's temperature.
:::remember **S = wl²/8T.**
```

### Where the length formula comes from

A tiny piece of the curve with horizontal width $dx$ has length $\sqrt{dx^2 + dy^2} = dx\sqrt{1 + (dy/dx)^2}$. The slope is small, and for small $u$, $\sqrt{1+u^2} \approx 1 + u^2/2$. With $dy/dx = wx/T$:

$$\text{half length} \approx \int_0^{l/2}\left(1 + \frac{w^2x^2}{2T^2}\right)dx = \frac{l}{2} + \frac{w^2 l^3}{48 T^2}$$

Double it for the whole span, and swap $w/T = 8S/l^2$ (from the sag formula):

$$L = l + \frac{w^2 l^3}{24T^2} = l + \frac{8S^2}{3l}$$

This has a surprising lesson. On a 200 m span with 2 m sag, $L = 200 + 8(4)/600 = 200.053$ m: only **5 cm** of extra wire makes the whole 2 m sag. Turn it round: if a hot day stretches the wire by just a few centimetres, the sag grows by tens of centimetres. That is why sag is so sensitive to temperature, and why lines are strung from a chart for the day's temperature.

```example A few centimetres of wire, a lot of sag
:::given
Span 200 m. On a cold morning the sag is 2 m. By afternoon the wire has expanded so that its length is 200.090 m (ignore any change in stretch).
:::find
The new sag.
:::idea The wire is almost straight, so a little extra length must go down, not along.
:::step Extra length over the span
$L - l = 0.090$ m
:::step Use $L - l = 8S^2/3l$
$S^2 = \dfrac{3 \times 200 \times 0.090}{8} = 6.75$
:::step Square root
$S = 2.6$ m
:::answer
Only 3.7 cm more wire than the morning's 200.053 m, yet the sag grows from 2 m to about **2.6 m**.
:::more **Pull a string tight between two hands** and let it go slack by just a centimetre: it hangs down by a hand's width.

**Wrong turns**
- Adding the lengths: 2 + 0.037 m.
- 0.090 taken as the growth since morning: the morning already had $\dfrac{8\times4}{600} = 0.053$ m.

**Why so strong?** The formula has a square: $S \propto \sqrt{\Delta L}$: near a straight line a small change of length makes a large change of depth.

**How warm was it?** Aluminium with steel: about $19\times10^{-6}$ per degree: 0.037 m on 200 m: ΔT ≈ 10 °C, if no stretch is counted. In truth the tension falls and the wire gets shorter again, so a real line needs more degrees for this.

**Practical side:** at full load in summer the conductor is at 75 °C: this decides the ground clearance. Hence "hot" days with much load limit a line more than the generator does. New conductors with a carbon core (HTLS) hardly stretch: more current on old towers.
:::remember **L = l + 8S²/3l.** Small ΔL, large ΔS.
```

## Supports at different levels

On hills the two supports are at different heights. The wire still hangs as the same parabola $y = wx^2/2T$; we just see a different stretch of it. The higher support is further up the curve, so it must be further along it: the lowest point O moves towards the **lower** support.

![Supports at different levels: the lowest point O is nearer the lower support; S1 and S2 are measured from O](fig:c-ps2-unequal)

Let O be $x_1$ from the lower support and $x_2$ from the higher one. Two facts fix them:

1. The two pieces fill the span: $x_1 + x_2 = l$.
2. Each support sits on the parabola, and their heights differ by $h$:
$$S_2 - S_1 = \frac{w x_2^2}{2T} - \frac{w x_1^2}{2T} = \frac{w}{2T}(x_2 - x_1)(x_2 + x_1) = h$$

Put $x_1 + x_2 = l$ into the second fact: $x_2 - x_1 = \dfrac{2Th}{wl}$. Now we know the sum and the difference, so each one is half of (sum ± difference):

```formula
- Let the span be $l$, the difference in height of the supports $h$.
- Horizontal distance of O from the lower support: $x_1 = \dfrac{l}{2} - \dfrac{Th}{wl}$; from the higher support: $x_2 = \dfrac{l}{2} + \dfrac{Th}{wl}$.
- Sags measured from each support: $S_1 = \dfrac{wx_1^2}{2T}$, $S_2 = \dfrac{wx_2^2}{2T}$, with $S_2 - S_1 = h$.
```

The shift $Th/(wl)$ makes sense: a bigger height difference $h$ pushes O further over, and so does a tighter, flatter wire (large $T$), since a flat parabola has to travel a long way sideways to climb a given height.

```example Worked example 2: unequal supports
Span 300 m, $w = 1$ kg/m, $T = 2250$ kg, one support 6 m higher than the other. Find the sag from the lower support.
:::given $\given{l = 300\ \text{m}},\ \given{w = 1\ \text{kg/m}},\ \given{T = 2250\ \text{kg}},\ \given{h = 6\ \text{m}}$
:::find $S_1$
:::idea With unequal supports the lowest point moves toward the lower tower. Treat each side as half a span.
:::step Shift of the lowest point from mid-span.
$\dfrac{Th}{wl} = \dfrac{2250 \times 6}{1 \times 300} = 45\ \text{m}$
:::step Distance of O from the lower support.
$x_1 = 150 - 45 = 105\ \text{m}$
:::step Sag from the lower support.
$S_1 = \dfrac{1 \times 105^2}{2 \times 2250} = \dfrac{11\,025}{4500} = 2.45\ \text{m}$
:::answer $\ans{S_1 = 2.45\ \text{m}}$ (check: $x_2 = 195$ m, $S_2 = 8.45$ m, and $S_2 - S_1 = 6$ m ✓)
:::more **A washing line from a balcony to a lower post:** the deepest point lies near the lower end.

**Wrong turns**
- $x_1 = 195$: plus instead of minus.
- S with $8T$: for the distance to the lowest point the formula has 2T.
- 5 m: the formula for equal supports.

**Check:** $S_2 - S_1 = 6$ ✓: always do this: it finds every slip.

**When is there no lowest point between the towers?** If $\dfrac{Th}{wl} > \dfrac l2$: $x_1$ negative: the lowest point lies outside: on steep hills. Then the wire pulls the lower tower **upwards**: uplift: the string would swing up: extra weights are hung on it. An interview question.

**Height above ground at mid-span:** measured from O: 45 m away: $\dfrac{45^2}{4500} = 0.45$ m above O.

**Shortcut from equal supports:** S = 5 m; $S_1 = S\left(1 - \dfrac{h}{4S}\right)^2 = 5\times0.49 = 2.45$ ✓.
:::remember **x₁ = l/2 − Th/wl, S₁ = wx₁²/2T.**
```

```watchout
If $\dfrac{Th}{wl}$ comes out **larger than** $\dfrac{l}{2}$, then $x_1$ is negative. That is not an error: it means the lowest point of the parabola lies outside the span, beyond the lower support. The wire climbs all the way from the lower support to the higher one, with no dip in between (common on steep hill crossings).
```

## Effect of wind and ice

![Ice of thickness t makes the conductor heavier; wind pushes it sideways; the two add as a right-angled triangle](fig:c-ps2-wind-ice)

**Ice adds weight.** A ring of ice of thickness $t$ round a wire of diameter $d$ has outer diameter $d + 2t$. Its cross-section is the big circle minus the small one:

$$\frac{\pi}{4}\left[(d+2t)^2 - d^2\right] = \frac{\pi}{4}\left[4dt + 4t^2\right] = \pi t(d + t)$$

Multiply by the density of ice to get its weight per metre.

**Wind pushes sideways.** Wind pressure $p$ acts on the shadow the iced wire throws, which is $(d + 2t)$ wide for each metre of length. So the sideways force per metre is $p(d + 2t)$.

**Adding them.** The weight is straight down; the wind is straight across. Two forces at right angles add by Pythagoras. The wire then hangs in the plane of this resultant, tilted by angle $\theta$ from the vertical, like a pendulum blown sideways. The sag formula gives the sag along that tilted plane; its vertical part is $S\cos\theta$.

```formula
- Ice of radial thickness $t$ on a conductor of diameter $d$ adds weight $w_i = \rho_{\text{ice}} \cdot \pi t(d + t)$ per metre.
- Wind of pressure $p$ (per unit projected area) pushes sideways with $w_w = p(d + 2t)$ per metre.
- Total (resultant) weight per metre: $w_t = \sqrt{(w + w_i)^2 + w_w^2}$.
- Sag in the slant direction: $S = \dfrac{w_tl^2}{8T}$; **vertical sag** $= S\cos\theta$, where $\tan\theta = \dfrac{w_w}{w + w_i}$ and $\cos\theta = \dfrac{w + w_i}{w_t}$.
```

```example Worked example 3: wind and ice together
The line of example 1 ($w = 0.6$ kg/m, $l = 200$ m, $T = 1500$ kg) carries ice weighing 0.4 kg/m and feels a wind force of 0.75 kg/m.
:::given $\given{w + w_i = 1.0\ \text{kg/m}},\ \given{w_w = 0.75\ \text{kg/m}}$
:::find Slant sag and vertical sag
:::idea Ice pulls down, wind pushes sideways. Together they pull at a slant.
:::step Resultant weight by Pythagoras.
$w_t = \sqrt{1.0^2 + 0.75^2} = \sqrt{1.5625} = 1.25\ \text{kg/m}$
:::step Slant sag.
$S = \dfrac{1.25 \times 40\,000}{8 \times 1500} = 4.17\ \text{m}$
:::step Vertical part.
$\cos\theta = \dfrac{1.0}{1.25} = 0.8$, so $S\cos\theta = 3.33\ \text{m}$
:::answer $\ans{S = 4.17\ \text{m}}$ along the tilt, $\ans{3.33\ \text{m}}$ vertically, against 2 m on a calm, ice-free day. This worst case is what sets the tower height.
:::more **A flag line in a storm:** it does not hang straight down but swings out to the side.

**Wrong turns**
- 1.0 + 0.75 = 1.75: weight and wind are square to each other: Pythagoras.
- 3-4-5 not seen: 0.75, 1, 1.25 ✓: examiners like it.
- Slant sag used for the ground clearance: the **vertical** one counts.

**How are the loads found?** Ice of thickness t round a wire of diameter d: volume per metre $\pi t(d + t)$ × 915 kg/m³. Wind: pressure × (d + 2t) × 1 m: the ice also makes the target larger.

**A nice fact:** vertical sag = $\dfrac{(w + w_i)l^2}{8T}$ = 3.33 ✓: the wind falls out: it only swings the wire, if T is the same.

**Swing angle:** $\tan\theta = 0.75$: 37°: this decides how far the arms must keep the wires from the tower.

**In Assam** no ice: wind only: 0.6 and 0.75: 0.96 kg/m.
:::remember **w = √((w + w_i)² + w_w²). Vertical = S·cos θ.**
```

```watchout
- Sag goes with the **square** of the span: double span → 4 times sag, not 2 times.
- With wind, the conductor swings sideways: the vertical sag is $S\cos\theta$, smaller than the slant sag $S$.
- On unequal supports the lowest point is nearer the **lower** support.
- Ice adds to the **weight** (vertical); wind adds a **sideways** force. Never add wind to weight directly; combine them by Pythagoras.
```

## Summary of this topic

- A straight wire would need infinite tension, so every line sags.
- Moments on the piece from O: $Ty = wx \cdot x/2$, so the wire is a parabola $y = wx^2/2T$.
- $S = \dfrac{wl^2}{8T}$; $L = l + \dfrac{8S^2}{3l}$ (a few cm of extra wire makes metres of sag).
- Maximum sag decides ground clearance and tower height.
- Unequal supports: sum $x_1 + x_2 = l$, difference $2Th/wl$, so $x_{1,2} = \dfrac{l}{2} \mp \dfrac{Th}{wl}$, and $S = \dfrac{wx^2}{2T}$.
- Wind and ice: $w_t = \sqrt{(w + w_i)^2 + w_w^2}$, vertical sag $S\cos\theta$.

## How the exam asks it

```remember
- Equal levels: $S = \dfrac{wl^2}{8T}$ ($l$ = span).
- Sag ∝ span²: double the span, four times the sag.
- With wind and ice the effective weight is $\sqrt{(w + w_i)^2 + w_w^2}$; the sag is then slanted.
```

**Typical GATE-style question:** *"If the span of a line is doubled (same tension), the sag becomes…"* **Four times.**
