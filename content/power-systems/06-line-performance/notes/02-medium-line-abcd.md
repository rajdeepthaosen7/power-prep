## Why a medium line needs a new model

In a line longer than about 80 km, the **capacitance** between the conductors can no longer be ignored. It draws a **charging current** $I_C$ that flows even when no load is connected. So now the sending-end current is **not** equal to the receiving-end current:

$$I_S = I_R + I_C$$

The capacitance is really spread along the whole line. In a medium line we make life simple: we **lump** it at one or two points. That gives two standard models.

```definition
- $Y$ = total shunt admittance of the line per phase $= j\omega C\times$ length (siemens). For a lossless shunt, $Y = j/X_C$.
- $Z$ = total series impedance per phase $= R + jX_L$.
```

## Nominal-π model

Put **half** the capacitance at each end ($Y/2$ at S and $Y/2$ at R), and the full $Z$ in the middle. It looks like the Greek letter π.

Let us find $V_S$ and $I_S$ step by step.
1. Current in the receiving-end capacitor: $\dfrac{Y}{2}V_R$.
2. Current through $Z$: $I_R + \dfrac{Y}{2}V_R$.
3. Sending voltage: $V_S = V_R + Z\left(I_R + \dfrac{Y}{2}V_R\right) = \left(1 + \dfrac{YZ}{2}\right)V_R + Z\,I_R$.
4. Sending current = current through $Z$ + current in the sending-end capacitor $\dfrac{Y}{2}V_S$.

```formula
$$V_S = \left(1 + \frac{YZ}{2}\right)V_R + Z\,I_R$$
$$I_S = Y\left(1 + \frac{YZ}{4}\right)V_R + \left(1 + \frac{YZ}{2}\right)I_R$$
```

## Nominal-T model

Put **all** the capacitance $Y$ at the middle, with $Z/2$ on each side. It looks like the letter T.

```formula
$$V_S = \left(1 + \frac{YZ}{2}\right)V_R + Z\left(1 + \frac{YZ}{4}\right)I_R$$
$$I_S = Y\,V_R + \left(1 + \frac{YZ}{2}\right)I_R$$
```

Compare: the two models share the same $A$ and $D$; they differ in where the extra factor $\left(1 + YZ/4\right)$ appears.

![Nominal π and nominal T models of a medium line](fig:c-ps6-pi-t)

## ABCD (transmission) constants

Every line model above has the same shape: $V_S$ and $I_S$ are each a straight combination of $V_R$ and $I_R$. So we can write **any** line, short or long, as a two-port network:

```formula
$$V_S = A\,V_R + B\,I_R$$
$$I_S = C\,V_R + D\,I_R$$
```

What each constant means, found by opening or shorting the receiving end:

```definition
- $A = \dfrac{V_S}{V_R}$ with the receiving end **open** ($I_R = 0$). No unit. So the **no-load** receiving voltage is $V_{R0} = V_S/A$.
- $B = \dfrac{V_S}{I_R}$ with the receiving end **shorted** ($V_R = 0$). Unit: ohm.
- $C = \dfrac{I_S}{V_R}$ with the receiving end open. Unit: siemens.
- $D = \dfrac{I_S}{I_R}$ with the receiving end shorted. No unit.
```

```formula
| Model | $A$ | $B$ | $C$ | $D$ |
|---|---|---|---|---|
| Short line | 1 | $Z$ | 0 | 1 |
| Nominal π | $1 + \dfrac{YZ}{2}$ | $Z$ | $Y\left(1 + \dfrac{YZ}{4}\right)$ | $1 + \dfrac{YZ}{2}$ |
| Nominal T | $1 + \dfrac{YZ}{2}$ | $Z\left(1 + \dfrac{YZ}{4}\right)$ | $Y$ | $1 + \dfrac{YZ}{2}$ |
| Long line | $\cosh\gamma l$ | $Z_c\sinh\gamma l$ | $\dfrac{\sinh\gamma l}{Z_c}$ | $\cosh\gamma l$ |
```

```remember
- For every passive line: $AD - BC = 1$ (the network is **reciprocal**).
- For a line that looks the same from both ends (symmetrical): $A = D$.
- Check with the short line: $1\times1 - Z\times0 = 1$ ✓.
```

```example Check AD − BC for nominal π
:::given
Nominal π: $A = D = 1 + \dfrac{YZ}{2}$, $B = Z$, $C = Y\left(1 + \dfrac{YZ}{4}\right)$.
:::find
$AD - BC$.
:::step $AD = \left(1 + \dfrac{YZ}{2}\right)^2$
$1 + YZ + \dfrac{Y^2Z^2}{4}$
:::step $BC = Z\,Y\left(1 + \dfrac{YZ}{4}\right)$
$YZ + \dfrac{Y^2Z^2}{4}$
:::step Subtract
$1$
:::answer
$AD - BC = 1$ ✓.
```

### Lines in cascade

Two lines (or a line and a transformer) one after the other: multiply their ABCD matrices **in order**:

```formula
$$\begin{bmatrix}A & B\\ C & D\end{bmatrix} = \begin{bmatrix}A_1 & B_1\\ C_1 & D_1\end{bmatrix}\begin{bmatrix}A_2 & B_2\\ C_2 & D_2\end{bmatrix}$$
```

## Using A: no-load voltage and regulation

At no load ($I_R = 0$): $V_S = A\,V_{R0}$, so $V_{R0} = V_S/|A|$. The general regulation formula is then

```formula
$$\text{Regulation} = \frac{V_S/|A| - V_{R,\text{FL}}}{V_{R,\text{FL}}}\times100\%$$
```

```example Receiving voltage at no load (nominal π)
:::given
Nominal π: $Z = 100\angle80^\circ\ \Omega$ (take it as almost $j100$), each shunt branch $-j3300\ \Omega$. $V_S = 400$ kV, load removed.
:::find
$V_R$ at no load.
:::step Each shunt admittance $Y/2 = 1/(-j3300)$
$j\,3.03\times10^{-4}$ S
:::step $YZ/2 = (Y/2)\times Z = j3.03\times10^{-4}\times j100$
$-0.0303$
:::step $A = 1 + YZ/2$
$1 - 0.0303 = 0.9697$
:::step $V_{R0} = V_S/A = 400/0.9697$
$412.5$ kV
:::answer
About 412 kV: **higher** than the sending voltage. This rise at light load is the Ferranti effect (topic 4).
Simpler view: at no load the circuit is just $Z$ in series with $-j3300$; the divider gives $400\times\dfrac{3300}{3300 - 100} = 400\times1.03125 = 412.5$ kV ✓.
```

```example Charging current
:::given
132 kV, 3-phase, 100 km line; capacitance $0.01\ \mu$F/km per phase; 50 Hz.
:::find
Charging current per phase (whole capacitance taken at the sending end, a rough value).
:::step Total $C$
$0.01\times100 = 1\ \mu\text{F}$
:::step $X_C = 1/(2\pi fC) = 1/(314\times10^{-6})$
$3183\ \Omega$
:::step Phase voltage $= 132/\sqrt3$
$76.2$ kV
:::step $I_C = 76200/3183$
$23.9$ A
:::answer
About 24 A. It flows even at no load, and it grows with **voltage** and **length**.
```

## How the exam asks it

```remember
- Medium line: capacitance lumped; nominal π (half $Y$ at each end) or nominal T (all $Y$ in the middle).
- $V_S = AV_R + BI_R$, $I_S = CV_R + DI_R$; $AD - BC = 1$; symmetrical line: $A = D$.
- Short line: $A = D = 1$, $B = Z$, $C = 0$.
- $A$ and $D$ have no unit, $B$ is in ohm, $C$ in siemens.
- No-load receiving voltage $= V_S/|A|$; with shunt capacitance $|A| < 1$, so it is above $V_S$.
```

```watchout
- In nominal π, $B = Z$ exactly; in nominal T, $C = Y$ exactly. Do not swap them.
- Cascade: multiply matrices in the order the power flows (S side first).
```

**Typical GATE-style question:** *"For a short transmission line, the ABCD constants are…"* $A = D = 1$, $B = Z$, $C = 0$.
