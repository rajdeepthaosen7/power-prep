## Why a long line is different

In a long line (above about 250 km) the series impedance and the shunt capacitance are **both spread evenly** along the whole length. Every small piece of line has a little series drop and a little charging current. Lumping them at one or two points (like the π or T model) is no longer accurate enough.

So we study a tiny piece of line of length $dx$ and see how voltage and current change along it.

```definition
Per unit length (per km, per phase):
- $z = r + j\omega l$ = series impedance (Ω/km), $r$ = resistance, $l$ = inductance.
- $y = g + j\omega c$ = shunt admittance (S/km), $g$ = leakage conductance, $c$ = capacitance.
```

Over the small piece $dx$:
- the voltage changes by the series drop: $dV = I\,z\,dx$
- the current changes by the shunt current: $dI = V\,y\,dx$

Combining these two gives a wave equation. Its solution brings in two new constants of the line.

![A long line has its series and shunt parameters spread all along it](fig:c-ps6-distributed)

## Characteristic (surge) impedance $Z_c$

```formula
$$Z_c = \sqrt{\frac{z}{y}} = \sqrt{\frac{r + j\omega l}{g + j\omega c}}\ \ \Omega \qquad\text{Lossless line } (r = g = 0):\ \ Z_c = \sqrt{\frac{l}{c}}$$
```

Meaning: a voltage wave travelling along the line is always accompanied by a current wave with $V/I = Z_c$. If the line were infinitely long, this is the impedance you would see looking into it. That is why it is also called the **surge impedance**.

```remember
- $Z_c$ uses $l$ and $c$ **per unit length**. Both scale with length in the same way, so **$Z_c$ does not depend on line length**. A 400 km line and a 200 km piece of it have the same $Z_c$.
- Typical values: overhead line 300–500 Ω (about 400 Ω); underground cable 30–60 Ω (cables have much higher capacitance and lower inductance).
- $Z_c$ is purely resistive for a lossless line.
```

```example Surge impedance from l and c
:::given
Lossless line: $l = 1.6$ mH/km, $c = 10$ nF/km.
:::find
$Z_c$.
:::step Ratio $l/c = 1.6\times10^{-3}/(10\times10^{-9})$
$1.6\times10^{5}$
:::step Write it as a perfect square: $16\times10^4$
$\sqrt{16\times10^4} = 4\times10^2$
:::answer
$Z_c = 400\ \Omega$. (Notice how $1.6\times10^5 = 16\times10^4$ makes the root easy without a calculator.)
```

The same formula works with whole-line values: $Z_c = \sqrt{Z/Y}$, where $Z$ = total series impedance and $Y$ = **total** shunt admittance (length cancels in the ratio).

```example Surge impedance from a nominal-π circuit
:::given
Nominal π: $Z = 100\angle80^\circ\ \Omega$; each shunt branch has reactance $3300\ \Omega$.
:::find
$|Z_c|$.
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
```

## Propagation constant $\gamma$

```formula
$$\gamma = \sqrt{z\,y} = \alpha + j\beta \quad\text{(per km)}$$
- $\alpha$ = **attenuation constant** (neper/km): how fast the wave shrinks. Lossless line: $\alpha = 0$.
- $\beta$ = **phase constant** (rad/km): how fast the phase turns along the line. Lossless: $\beta = \omega\sqrt{lc}$.
```

```formula
$$\text{Wavelength } \lambda = \frac{2\pi}{\beta}, \qquad \text{speed } v = \frac{\omega}{\beta} = \frac{1}{\sqrt{lc}} \approx 3\times10^5\ \text{km/s for an overhead line}$$
At 50 Hz: $\lambda = v/f = 3\times10^5/50 = 6000$ km.
```

```example Phase constant and wavelength
:::given
Lossless 300 km line with $\beta = 0.00127$ rad/km; 50 Hz.
:::find
Wavelength and the speed of the wave.
:::step $\lambda = 2\pi/\beta = 6.2832/0.00127$
$\approx 4947$ km
:::step Speed $v = f\lambda = 50\times4947$
$2.47\times10^5$ km/s
:::answer
About 4950 km; the wave moves at about 0.82 times the speed of light. (Total phase shift over 300 km $= 300\times0.00127 = 0.381$ rad ≈ 21.8°.)
```

## The long-line equations

```formula
$$V_S = V_R\cosh\gamma l + I_R\,Z_c\sinh\gamma l$$
$$I_S = \frac{V_R}{Z_c}\sinh\gamma l + I_R\cosh\gamma l$$
So $A = D = \cosh\gamma l$, $B = Z_c\sinh\gamma l$, $C = \dfrac{\sinh\gamma l}{Z_c}$.
```

For a **lossless** line, $\gamma l = j\beta l$, and $\cosh(j\beta l) = \cos\beta l$, $\sinh(j\beta l) = j\sin\beta l$:

```formula
$$V_S = V_R\cos\beta l + j\,I_RZ_c\sin\beta l, \qquad I_S = j\frac{V_R}{Z_c}\sin\beta l + I_R\cos\beta l$$
```

At no load ($I_R = 0$): $V_S = V_R\cos\beta l$, so $V_R = V_S/\cos\beta l$. Since $\cos\beta l < 1$, the receiving voltage is **higher** than the sending voltage: this is the **Ferranti effect** in exact form.

```example No-load voltage rise
:::given
Lossless line, 300 km, $\beta l = 0.381$ rad (≈ 21.8°), $V_S = 400$ kV.
:::find
$V_R$ at no load.
:::step $\cos21.8^\circ$
$0.928$
:::step $V_R = 400/0.928$
$431$ kV
:::answer
About 431 kV, a 7.8 % rise. A quick rule: rise ≈ $(\beta l)^2/2 = 0.381^2/2 = 0.073$, about 7 % ✓.
```

## Equivalent π of a long line

A long line can still be drawn as a π, but with corrected values (the "equivalent π"):

```formula
$$Z' = Z_c\sinh\gamma l = Z\,\frac{\sinh\gamma l}{\gamma l}, \qquad \frac{Y'}{2} = \frac{Y}{2}\,\frac{\tanh(\gamma l/2)}{\gamma l/2}$$
```

For short lengths the correction factors are close to 1, which is why the nominal π works well for medium lines.

## The distortionless line

```definition
A line is **distortionless** when every frequency travels with the same speed and the same attenuation, so a pulse keeps its shape. The condition (Heaviside's condition) is
$$\frac{r}{l} = \frac{g}{c} \quad\text{i.e.}\quad rc = lg$$
Then $Z_c = \sqrt{l/c}$ (purely resistive), $\alpha = \sqrt{rg}$, and $\beta = \omega\sqrt{lc}$ (proportional to frequency).
```

Telephone lines were made distortionless by adding inductance (loading coils) to raise $l$.

## How the exam asks it

```remember
- $Z_c = \sqrt{z/y}$; lossless $Z_c = \sqrt{l/c}$; independent of length; overhead ≈ 400 Ω, cable ≈ 40 Ω.
- $\gamma = \sqrt{zy} = \alpha + j\beta$; lossless $\beta = \omega\sqrt{lc}$, $v = 1/\sqrt{lc}$, 50 Hz wavelength ≈ 6000 km.
- $A = D = \cosh\gamma l$, $B = Z_c\sinh\gamma l$, $C = \sinh\gamma l/Z_c$.
- Lossless no load: $V_R = V_S/\cos\beta l$ (Ferranti rise).
- Distortionless: $r/l = g/c$.
```

```watchout
- Length does not enter $Z_c$; it enters $\gamma l$.
- $\cosh(j x) = \cos x$, but $\sinh(jx) = j\sin x$ (keep the $j$).
```

**Typical GATE-style question:** *"The surge impedance of a 400 km lossless line is 400 Ω. For an 800 km line of the same type it is…"* **Still 400 Ω** (it does not depend on length).
