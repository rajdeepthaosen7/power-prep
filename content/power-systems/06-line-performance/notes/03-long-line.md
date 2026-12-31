## Why a long line needs a new way of thinking

In topic 2 we squeezed all the line's capacitance into one or two lumps. That trick works when the line is "short" compared with the distance an electrical wave travels in one cycle. At 50 Hz that distance (the **wavelength**) is about 6000 km, as we will prove below. A 100 km line is only 1/60 of a wavelength, so lumping hardly matters. But on a 300 to 500 km line the voltage and current change noticeably from one end to the other, in size and in angle. Lumping then gives wrong answers.

So for a line longer than about 250 km we stop lumping. We treat $R$, $L$, $C$ and $G$ as **spread evenly along the whole length**, exactly as they really are.

![A long line has its series and shunt parameters spread all along it](fig:c-ps6-distributed)

```definition
Per unit length (per km, per phase):
- $z = r + j\omega l$: series impedance (Ω/km). $r$ = resistance, $l$ = inductance per km.
- $y = g + j\omega c$: shunt admittance (S/km). $g$ = leakage conductance, $c$ = capacitance per km.
Whole line of length $\ell$: $Z = z\ell$, $Y = y\ell$.
```

## Look at one tiny slice of the line

The idea is the same one used in calculus everywhere: if a thing changes smoothly, look at a piece so small that inside it nothing changes, write the law for that piece, and then add up all the pieces.

Measure the distance $x$ **from the receiving end** back towards the sending end. Take a thin slice of length $dx$ at distance $x$. Let the voltage and current there be $V$ and $I$.

![One tiny slice of the line, of length dx](fig:c-ps6-slice)

The slice has a small series impedance $z\,dx$ and a small shunt admittance $y\,dx$. Two facts follow at once.

1. **Voltage.** The current $I$ flows through $z\,dx$ and drops a voltage $I\,z\,dx$. So, moving one slice towards the sending end, the voltage goes up by that much:
$$dV = I\,z\,dx \quad\Rightarrow\quad \frac{dV}{dx} = z\,I$$
2. **Current.** The slice's shunt admittance leaks a current $V\,y\,dx$. So, moving one slice towards the sending end, the current goes up by that much (the sending end has to supply this leak too):
$$dI = V\,y\,dx \quad\Rightarrow\quad \frac{dI}{dx} = y\,V$$

That is all the physics. Everything else is careful algebra.

## Turning the two facts into one equation

Each equation has both $V$ and $I$ in it. To get one equation in $V$ alone, differentiate the first one again and put in the second:

$$\frac{d^2V}{dx^2} = z\,\frac{dI}{dx} = z\,(y\,V) = zy\,V$$

Give the constant $zy$ a name: $\gamma^2 = zy$, so $\gamma = \sqrt{zy}$.

```formula
$$\frac{d^2V}{dx^2} = \gamma^2 V,\qquad \gamma = \sqrt{zy}\ \ (\text{per km})$$
```

In words: **the voltage is a function whose second derivative is just $\gamma^2$ times itself.** Which function behaves like that? The exponential. If $V = e^{\gamma x}$, then $\dfrac{dV}{dx} = \gamma e^{\gamma x}$ and $\dfrac{d^2V}{dx^2} = \gamma^2e^{\gamma x}$ ✓. The same works for $e^{-\gamma x}$. A second-order equation needs two constants, so the full answer is

$$V(x) = V_1\,e^{\gamma x} + V_2\,e^{-\gamma x}$$

## Where the characteristic impedance comes from

Now find the current from fact 1: $I = \dfrac{1}{z}\dfrac{dV}{dx}$.

$$I(x) = \frac{\gamma}{z}\left(V_1e^{\gamma x} - V_2e^{-\gamma x}\right)$$

Look at the number $\gamma/z$:
$$\frac{\gamma}{z} = \frac{\sqrt{zy}}{z} = \sqrt{\frac{y}{z}}$$
That is one over an impedance. We call that impedance the **characteristic impedance**:

```formula
$$Z_c = \sqrt{\frac{z}{y}} = \sqrt{\frac{r + j\omega l}{g + j\omega c}}\ \ \Omega,\qquad I(x) = \frac{V_1e^{\gamma x} - V_2e^{-\gamma x}}{Z_c}$$
```

Nobody invented $Z_c$ to make life harder; it simply drops out of the slice equations. Notice that in $z/y$ the "per km" cancels, so **$Z_c$ does not depend on the length of the line**. A 100 km line and a 1000 km line of the same build have the same $Z_c$.

```definition
**Characteristic (surge) impedance** $Z_c = \sqrt{z/y}$: for a lossless line ($r = g = 0$), $Z_c = \sqrt{l/c}$, a pure resistance. It is the ratio of voltage to current in a single wave running along the line (topic 5 shows this directly).
```

## Fitting the two constants to the receiving end

At the receiving end $x = 0$, and $e^0 = 1$. So:
- $V_R = V_1 + V_2$
- $I_R Z_c = V_1 - V_2$

Add and subtract these two lines:
$$V_1 = \frac{V_R + I_RZ_c}{2},\qquad V_2 = \frac{V_R - I_RZ_c}{2}$$

Put them back into $V(x)$ and collect the $V_R$ terms and the $I_R$ terms:
$$V(x) = V_R\,\frac{e^{\gamma x} + e^{-\gamma x}}{2} + I_RZ_c\,\frac{e^{\gamma x} - e^{-\gamma x}}{2}$$

### What cosh and sinh are

Those two fractions appear so often that they have names:
$$\cosh u = \frac{e^{u} + e^{-u}}{2}\ (\text{the average of } e^u \text{ and } e^{-u}),\qquad \sinh u = \frac{e^{u} - e^{-u}}{2}\ (\text{half their difference})$$
They are called the **hyperbolic cosine** and **hyperbolic sine**. For a small $u$: $\cosh u \approx 1 + \dfrac{u^2}{2}$ and $\sinh u \approx u$, just like $\cos$ and $\sin$ but with a plus sign.

So $V(x) = V_R\cosh\gamma x + I_RZ_c\sinh\gamma x$. Doing the same for the current gives $I(x) = \dfrac{V_R}{Z_c}\sinh\gamma x + I_R\cosh\gamma x$. At the sending end $x = \ell$:

```formula
**Long-line equations:**
$$V_S = \cosh(\gamma\ell)\,V_R + Z_c\sinh(\gamma\ell)\,I_R$$
$$I_S = \frac{\sinh(\gamma\ell)}{Z_c}\,V_R + \cosh(\gamma\ell)\,I_R$$
So $A = D = \cosh\gamma\ell$, $B = Z_c\sinh\gamma\ell$, $C = \dfrac{\sinh\gamma\ell}{Z_c}$.
Check: $AD - BC = \cosh^2 - \sinh^2 = 1$ ✓ (since $\cosh^2u - \sinh^2u = 1$, just as $\cos^2 + \sin^2 = 1$).
```

### The lossless line: back to ordinary cos and sin

For a lossless line $\gamma = \sqrt{(j\omega l)(j\omega c)} = j\omega\sqrt{lc} = j\beta$. Using Euler's formula $e^{j\theta} = \cos\theta + j\sin\theta$:
$$\cosh(j\theta) = \frac{e^{j\theta} + e^{-j\theta}}{2} = \cos\theta,\qquad \sinh(j\theta) = \frac{e^{j\theta} - e^{-j\theta}}{2} = j\sin\theta$$

```formula
**Lossless line:** $A = D = \cos\beta\ell$, $\;B = jZ_c\sin\beta\ell$, $\;C = \dfrac{j\sin\beta\ell}{Z_c}$.
```

## Why an overhead line has about 400 Ω, and a cable much less

For a single-circuit overhead line (conductor radius $r$, spacing $D$):
$$l = 2\times10^{-7}\ln\frac{D}{r}\ \text{H/m},\qquad c = \frac{2\pi\varepsilon_0}{\ln(D/r)}\ \text{F/m}$$
(using $r$ in place of the slightly smaller $r'$ for $l$, to keep it simple).

Divide: $\dfrac{l}{c} = \dfrac{2\times10^{-7}}{2\pi\varepsilon_0}\left(\ln\dfrac{D}{r}\right)^2$, so
$$Z_c = \sqrt{\frac{l}{c}} \approx 60\,\ln\frac{D}{r}\ \Omega$$
(The number 60 is $\sqrt{2\times10^{-7}/(2\pi\times8.85\times10^{-12})}$.) For a real line $D/r$ is a few hundred, so $\ln(D/r)$ is about 6 to 7 and $Z_c$ is roughly **360 to 420 Ω**: the familiar 400 Ω.

A **cable** has its conductors very close together (small $D/r$, small log) and an insulation with relative permittivity 3 to 4 (more $c$). Both make $Z_c$ small: typically **30 to 60 Ω**.

```example Surge impedance from l and c
:::given
Lossless line: $l = 1.6$ mH/km, $c = 10$ nF/km.
:::find
$Z_c$.
:::idea The wave sees neither L nor C alone, only their balance.
:::step Ratio $l/c = 1.6\times10^{-3}/(10\times10^{-9})$
$1.6\times10^{5}$
:::step Write it as a perfect square: $16\times10^4$
$\sqrt{16\times10^4} = 4\times10^2$
:::answer
$Z_c = 400\ \Omega$. (Notice how $1.6\times10^5 = 16\times10^4$ makes the root easy without a calculator.)
:::more **A rope's "stiffness" for a wave:** it does not matter how long the rope is.

**Wrong turns**
- l/c without the root: 160,000.
- "Double length, double Z_c".
- √(lc): this gives 1/v.
- mH and nF not converted.

**Typical values:** overhead 250 to 400 Ω (bundled conductors lower), cable 30 to 60 Ω: small L, large C.

**What does it mean?** If the line ends in 400 Ω, the voltage is the same everywhere and nothing comes back: "flat line".

**Speed here:** 1/√(1.6e-3 × 10e-9) = 2.5 × 10⁵ km/s: a bit below light.

**Change one thing:** bundle conductors: l −25%, c +33%: Z_c × 0.75 = 300: SIL + 33%: why 400 kV lines have twin or quad bundles.

**A dc resistance measurement** can never show Z_c: a meter sees only the wire: it is a property for waves.
:::remember **Z_c = √(l/c): length does not matter.** About 400 Ω.
```

The same formula works with whole-line values: $Z_c = \sqrt{Z/Y}$, where $Z$ = total series impedance and $Y$ = **total** shunt admittance. The length cancels in the ratio, so you get the same answer.

```example Surge impedance from a nominal-π circuit
:::given
Nominal π: $Z = 100\angle80^\circ\ \Omega$; each shunt branch has reactance $3300\ \Omega$.
:::find
$|Z_c|$.
:::idea The π has half of Y at each end. Take the whole.
:::step One shunt branch is only $Y/2$
$|Y/2| = 1/3300$ S
:::step Total shunt admittance
$|Y| = 2/3300$ S
:::step $|Z|/|Y| = 100\div(2/3300)$
$100\times3300/2 = 165000$
:::step Square root ($\sqrt{16.5}\approx4.06$)
$\sqrt{165000} \approx 406$
:::answer
$|Z_c| \approx 406\ \Omega$. Sense check: close to the usual 400 Ω of an overhead line.
:::more **The two half capacitors at the ends together are the whole one.**

**Wrong turns**
- √(100 × 3300) = 574: only one branch.
- √(100/3300).

**By open and short circuit:** Z_c = √(Z_oc·Z_sc): measured from one end: open: −j3300 ∥ (j100 − j3300) = −j1625; short: j100 ∥ −j3300 = j103: √(1625 × 103) = 409 ✓: this is a well-known exam formula, true for any line.

**Angle:** Z 80°, Y 90°: Z_c = 406∠−5°: slightly capacitive, as losses are in the wire.

**SIL at 400 kV:** 394 MW.

**Length guess:** X = 100 Ω at 0.33 Ω/km: 300 km.

**Nominal π against exact:** for 300 km the error is below 1%; at 600 km several per cent: then sinh and tanh corrections ("equivalent π").
:::remember **Z_c = √(Z/Y), Y = 2 × one branch.**
```

## The propagation constant: how waves move along the line

Go back to $V(x) = V_1e^{\gamma x} + V_2e^{-\gamma x}$ and split $\gamma$ into real and imaginary parts, $\gamma = \alpha + j\beta$:
$$V_1e^{\gamma x} = V_1\,e^{\alpha x}\,e^{j\beta x}$$
- $e^{\alpha x}$ changes the **size**: this wave is bigger towards the sending end and shrinks as it travels towards the receiving end. It is the **incident (forward) wave**, sent from the sending end.
- $e^{j\beta x}$ changes only the **angle**: every km adds an angle $\beta$.
- The second term $V_2e^{-\gamma x}$ behaves the other way round: it is the **reflected (backward) wave**, coming back from the receiving end.

So the voltage you measure at any point is the sum of two waves running in opposite directions.

```definition
**Propagation constant** $\gamma = \sqrt{zy} = \alpha + j\beta$ per km.
- $\alpha$ = **attenuation constant** (neper/km): how fast a wave shrinks. After one km its size is multiplied by $e^{-\alpha}$. A neper is just the natural-log unit of a ratio: a drop of 1 neper means "divided by $e$".
- $\beta$ = **phase constant** (rad/km): how much angle the wave gains per km.
```

![A snapshot of a wave along the line: one wavelength is the distance for 2π of angle](fig:c-ps6-wave-snapshot)

One full cycle of angle is $2\pi$, so the distance for one cycle (the **wavelength**) is $\lambda = 2\pi/\beta$. In one second the wave goes through $f$ cycles, each one wavelength long, so its **speed** is $v = f\lambda = \omega/\beta$.

For a lossless line $\beta = \omega\sqrt{lc}$, so $v = \dfrac{1}{\sqrt{lc}}$. Put in the overhead-line $l$ and $c$ from above: the $\ln(D/r)$ cancels in the product $lc = \mu_0\varepsilon_0$, so $v = \dfrac{1}{\sqrt{\mu_0\varepsilon_0}} = 3\times10^8$ m/s, **the speed of light**. A wave on an overhead line travels at almost the speed of light because the field around the wires is in air.

```formula
Lossless line: $\beta = \omega\sqrt{lc}$, $\;v = \dfrac{\omega}{\beta} = \dfrac{1}{\sqrt{lc}}$, $\;\lambda = \dfrac{2\pi}{\beta} = \dfrac{v}{f}$.
Overhead line at 50 Hz: $v \approx 3\times10^5$ km/s, $\lambda \approx 6000$ km.
```

```example Phase constant, wavelength and Z_c
:::given
Lossless line: $l = 1$ mH/km, $c = 11.1$ nF/km, 50 Hz.
:::find
$v$, $\beta$, $\lambda$ and $Z_c$.
:::idea From l and c come speed, wavelength and Z_c. Without losses it is the speed of light.
:::step $lc = 10^{-3}\times11.1\times10^{-9}$
$11.1\times10^{-12} = 1.11\times10^{-11}$
:::step $\sqrt{lc}$ (note $1.11\times10^{-11} = 11.1\times10^{-12}$, and $\sqrt{11.1}\approx3.33$)
$3.33\times10^{-6}$ s/km
:::step $v = 1/\sqrt{lc} = 1/(3.33\times10^{-6})$
$3\times10^5$ km/s
:::step $\beta = \omega\sqrt{lc} = 314\times3.33\times10^{-6}$
$1.047\times10^{-3}$ rad/km
:::step $\lambda = v/f = 3\times10^5/50$
$6000$ km
:::step $Z_c = \sqrt{l/c} = \sqrt{10^{-3}/(11.1\times10^{-9})} = \sqrt{90\,000}$
$300\ \Omega$
:::answer
$v = 3\times10^5$ km/s, $\beta \approx 1.05\times10^{-3}$ rad/km, $\lambda = 6000$ km, $Z_c = 300\ \Omega$.
:::more **One wave is as long as the way from Assam to Europe:** our lines are only small pieces of it.

**Wrong turns**
- β in rad per metre.
- λ = 2π/β ✓ also 6000: use it as a check.
- 60 Hz: 5000 km.

**Why always the speed of light?** L and C of bare wires come from the same geometry: one up, the other down: lc is always 1/c²: so with Z_c known, both l and c are known: l = Z_c/v, c = 1/(Z_c·v): 300/3e5 = 1 mH/km ✓.

**In a cable:** insulation with ε_r = 4: half the speed.

**Special lengths:** λ/4 = 1500 km: open end: infinite voltage in theory (cos 90° = 0); λ/2 = 3000 km: V_R = −V_S: "half-wavelength line": seriously studied in China and Brazil.

**0.06° per km**: 300 km: 18°: from this one number many tasks can be done in the head.
:::remember **v = 1/√(lc), λ = v/f = 6000 km.**
```

## What the long-line equations tell us at no load

At no load $I_R = 0$, so $V_S = \cos(\beta\ell)\,V_R$ for a lossless line, and $V_R = V_S/\cos\beta\ell$. Because $\cos\beta\ell$ is less than 1, the receiving voltage is **higher** than the sending voltage. This is the Ferranti effect again, now with an exact formula.

```example No-load voltage rise
:::given
The line of the example above, 300 km long, $V_S = 400$ kV, no load.
:::find
$V_R$.
:::idea The voltage along an empty line follows a cosine backward: highest at the open end.
:::step $\beta\ell = 1.047\times10^{-3}\times300$
$0.314$ rad
:::step In degrees ($\pi$ rad = 180°, and $0.314 = \pi/10$)
$18^\circ$
:::step $\cos18^\circ$
$0.951$
:::step $V_R = 400/0.951$
$420.6$ kV
:::answer
About 421 kV, a rise of about 5 %. Topic 4 explains where this rise comes from.
:::more **The free end of a whip moves the most.**

**Wrong turns**
- 400 × cos 18° = 380.
- Calculator in degrees with 0.314: cos = 0.99998.
- 1/cos of 0.314°.

**At the middle** (150 km from the end): 420.6 × cos 9° = 415.4 kV: most of the rise is already reached in the first half.

**Table**

| km | angle | V_R/V_S |
|---|---|---|
| 100 | 6° | 1.0055 |
| 300 | 18° | 1.051 |
| 500 | 30° | 1.155 |
| 1000 | 60° | 2.0 |

**So** long lines are cut into pieces by substations with reactors every 300 to 400 km.

**With loss** the peak is slightly smaller.

**With a reactor at the end** of the right size the voltage is 400 at both ends and has a small bump in the middle: 400/cos 9° = 405 kV.
:::remember **V_R = V_S/cos βl. 0.06° per km.**
```

## The equivalent π: a lumped circuit that is exact

Engineers like lumped circuits because they fit into load-flow programs. Can we draw a π circuit that behaves **exactly** like the long line at its two ends? Yes. Call its series branch $Z'$ and each shunt branch $Y'/2$. From topic 2, a π has $B = Z'$ and $A = 1 + Y'Z'/2$. Match these to the long line.

1. **Series branch.** $Z' = B = Z_c\sinh\gamma\ell$. Since $Z_c\cdot\gamma\ell = \sqrt{z/y}\sqrt{zy}\,\ell = z\ell = Z$, we can write
$$Z' = Z\,\frac{\sinh\gamma\ell}{\gamma\ell}$$
2. **Shunt branch.** $1 + \dfrac{Y'Z'}{2} = \cosh\gamma\ell$, so $\dfrac{Y'}{2} = \dfrac{\cosh\gamma\ell - 1}{Z_c\sinh\gamma\ell}$.
Use two identities with $u = \gamma\ell$: $\cosh u - 1 = 2\sinh^2\dfrac{u}{2}$ and $\sinh u = 2\sinh\dfrac{u}{2}\cosh\dfrac{u}{2}$. Their ratio is $\tanh\dfrac{u}{2}$. So
$$\frac{Y'}{2} = \frac{\tanh(\gamma\ell/2)}{Z_c} = \frac{Y}{2}\cdot\frac{\tanh(\gamma\ell/2)}{\gamma\ell/2}$$
(because $\dfrac{Y/2}{\gamma\ell/2} = \dfrac{y}{\gamma} = \dfrac{1}{Z_c}$).

```formula
**Equivalent π of a long line:**
$$Z' = Z\cdot\frac{\sinh\gamma\ell}{\gamma\ell},\qquad \frac{Y'}{2} = \frac{Y}{2}\cdot\frac{\tanh(\gamma\ell/2)}{\gamma\ell/2}$$
It is the nominal π with two **correction factors**. For a small $u$: $\dfrac{\sinh u}{u} \approx 1 + \dfrac{u^2}{6}$ and $\dfrac{\tanh(u/2)}{u/2} \approx 1 - \dfrac{u^2}{12}$.
```

How big are the corrections? For a lossless line $u = j\beta\ell$, so $u^2 = -(\beta\ell)^2$. For our 300 km line, $(\beta\ell)^2 = 0.314^2 \approx 0.0986$:
- series factor $\approx 1 - 0.0986/6 = 0.984$ (the series impedance is about 1.6 % smaller);
- shunt factor $\approx 1 + 0.0986/12 = 1.008$ (the shunt admittance is about 0.8 % bigger).

![Equivalent π: the nominal π with small correction factors](fig:c-ps6-equiv-pi)

So at 300 km the nominal π is wrong by only 1 to 2 %, which is why it is fine for medium lines. The errors grow with $(\beta\ell)^2$, so at 600 km they are four times as big. That is why long lines need the exact model.

## The distortionless line

A signal such as speech is a mix of many frequencies. On a general line, $\alpha$ and $\beta$ both depend on $\omega$, so different frequencies travel at different speeds and shrink by different amounts. The signal arrives smeared: **distorted**.

Can we choose the line so that every frequency travels at the same speed and shrinks by the same amount? Suppose
$$\frac{r}{l} = \frac{g}{c} = k\ (\text{the same number})$$
Then $r + j\omega l = l(k + j\omega)$ and $g + j\omega c = c(k + j\omega)$. The two brackets are the same, so the square root comes out cleanly:
$$\gamma = \sqrt{lc}\,(k + j\omega)\quad\Rightarrow\quad \alpha = k\sqrt{lc} = \sqrt{rg},\qquad \beta = \omega\sqrt{lc}$$
- $\alpha$ has no $\omega$ in it: every frequency shrinks by the same factor.
- $\beta$ is exactly proportional to $\omega$, so $v = \omega/\beta = 1/\sqrt{lc}$ is the same for every frequency.
- $Z_c = \sqrt{l/c}$ is a pure resistance.

Think of a team of runners who must arrive together. If every runner runs at the same speed and tires at the same rate, they reach the finish in the same formation they started in. That is a distortionless line.

```formula
**Distortionless condition:** $\dfrac{r}{l} = \dfrac{g}{c}$ (that is, $rc = lg$). Then $\alpha = \sqrt{rg}$, $v = 1/\sqrt{lc}$, $Z_c = \sqrt{l/c}$.
```

On a real line $g$ is tiny, so $r/l$ is far bigger than $g/c$. To balance them, telephone engineers **added inductance** (loading coils) at intervals along telephone lines, raising $l$.

## How the exam asks it

```remember
- Long line (above about 250 km): parameters spread out, not lumped.
- Slice equations: $dV/dx = zI$, $dI/dx = yV$, so $d^2V/dx^2 = \gamma^2V$.
- $Z_c = \sqrt{z/y}$; lossless $Z_c = \sqrt{l/c}$; does not depend on length. Overhead ≈ 400 Ω ($\approx 60\ln(D/r)$); cable ≈ 40 Ω.
- $\gamma = \sqrt{zy} = \alpha + j\beta$; lossless $\beta = \omega\sqrt{lc}$, $v = 1/\sqrt{lc}$ (≈ speed of light on overhead lines); 50 Hz wavelength ≈ 6000 km.
- $A = D = \cosh\gamma\ell$, $B = Z_c\sinh\gamma\ell$, $C = \sinh\gamma\ell/Z_c$. Lossless: $\cos\beta\ell$, $jZ_c\sin\beta\ell$, $j\sin\beta\ell/Z_c$.
- Lossless, no load: $V_R = V_S/\cos\beta\ell$ (Ferranti rise).
- Equivalent π: $Z' = Z\,\dfrac{\sinh\gamma\ell}{\gamma\ell}$, $\dfrac{Y'}{2} = \dfrac{Y}{2}\,\dfrac{\tanh(\gamma\ell/2)}{\gamma\ell/2}$.
- Distortionless: $r/l = g/c$.
```

```watchout
- Length does not enter $Z_c$; it enters $\gamma\ell$.
- $\cosh(jx) = \cos x$, but $\sinh(jx) = j\sin x$ (keep the $j$).
- $Z_c = \sqrt{Z/Y}$ uses the **total** $Y$, not the $Y/2$ of one π branch.
```

**Typical GATE-style question:** *"The surge impedance of a 400 km lossless line is 400 Ω. For an 800 km line of the same type it is…"* **Still 400 Ω**: $Z_c = \sqrt{l/c}$ uses per-km values, so length cancels.
