## What voltage regulation measures

Switch on a load. The secondary current flows through the transformer's own resistance and leakage reactance (topic 3), and drops some voltage inside. So the secondary terminal voltage **falls** a little from its no-load value. Consumers want this fall to be small: lights should not dim when the neighbour switches on a heater.

```definition
**Voltage regulation:** the change in secondary terminal voltage from no load to full load, as a fraction of the no-load (rated) secondary voltage, with the primary voltage held constant.
$$\%\ \text{Regulation} = \frac{V_{2,NL} - V_{2,FL}}{V_{2,NL}}\times100$$
Smaller regulation = steadier voltage = better transformer.
```

(Some books divide by the full-load voltage instead; the usual exam convention is to divide by the no-load (rated) voltage.)

```example Worked example 1: regulation from terminal voltages (APSC-type)
A $\given{50/100\ \text{V}}$ transformer gives $\given{95\ \text{V}}$ at its secondary terminals on load. Find the regulation.
:::given $V_{2,NL} = 100$ V (rated), $V_{2,FL} = 95$ V
:::find % regulation
:::step Fall in voltage.
$100 - 95 = 5$ V
:::step Divide by no-load voltage.
$5 \div 100 = 0.05$
:::answer $\ans{5\ \%}$
```

## Seeing the drop on a phasor diagram

Refer everything to the secondary. Take $V_2$ along the horizontal. The load current $I_2$ lags it by the load angle $\phi$ (lagging pf).

![On-load phasor diagram for a lagging load](fig:em3-load-phasor)

Starting from the tip of $V_2$, add the two internal drops:

1. **$I_2R$** is **in phase with $I_2$** (a resistor's voltage is in step with its current).
2. **$I_2X$** is **90° ahead of $I_2$** (an inductor's voltage leads its current by 90°).

The phasor from the origin to the end is $E_2$, the voltage the secondary would show at no load. The difference in **length** between $E_2$ and $V_2$ is the drop. When the angle between $E_2$ and $V_2$ is small, that difference is very nearly the sum of the parts of the two drops that lie **along** $V_2$:

$$E_2 - V_2 \approx I_2R\cos\phi + I_2X\sin\phi$$

## The approximate formula

Divide by the voltage and use the per-unit drops of topic 3:

```formula
$$\text{Regulation} \approx \varepsilon_r\cos\phi + \varepsilon_x\sin\phi\qquad(\textbf{lagging pf})$$
$$\text{Regulation} \approx \varepsilon_r\cos\phi - \varepsilon_x\sin\phi\qquad(\textbf{leading pf})$$
$\varepsilon_r$, $\varepsilon_x$ = per-unit resistance and reactance drops at full load. At a fraction $x$ of full load, multiply by $x$.
```

(This is the same formula as for a short transmission line. Power Systems, "Line performance".)

```example Worked example 2: from % impedance (APSC-type)
A $\given{100\ \text{kVA}}$ transformer has a full-load impedance drop of $\given{5\ \%}$, of which $\given{3\ \%}$ is due to resistance. Find the regulation at full load, $\given{0.8}$ pf lagging.
:::given $\varepsilon_z = 5\ \%$, $\varepsilon_r = 3\ \%$, $\cos\phi = 0.8$ lagging
:::find % regulation
:::step Reactance drop. $\fx{\varepsilon_x = \sqrt{\varepsilon_z^2 - \varepsilon_r^2}}$
$5^2 - 3^2 = 16$
$\sqrt{16} = 4\ \%$
:::step $\sin\phi$.
$\sqrt{1 - 0.8^2} = 0.6$
:::step Resistance part.
$3 \times 0.8 = 2.4$
:::step Reactance part.
$4 \times 0.6 = 2.4$
:::step Lagging: add.
$2.4 + 2.4 = 4.8$
:::answer $\ans{4.8\ \%}$
```

```example Worked example 3: the same transformer at a leading pf
Same transformer, full load at $\given{0.8}$ pf **leading**.
:::given $\varepsilon_r = 3\ \%$, $\varepsilon_x = 4\ \%$, $\cos\phi = 0.8$ leading
:::find % regulation
:::step Resistance part.
$3 \times 0.8 = 2.4$
:::step Reactance part.
$4 \times 0.6 = 2.4$
:::step Leading: subtract.
$2.4 - 2.4 = 0$
:::answer $\ans{0\ \%}$: the terminal voltage does not change at all from no load to full load.
```

## How power factor changes regulation

```remember
- **Lagging pf:** both terms add → regulation is **positive** (voltage falls on load), and it **rises** as the pf gets worse (while $X > R$, which is usual).
- **Unity pf:** $\sin\phi = 0$ → regulation $= \varepsilon_r$, small.
- **Leading pf:** the reactance term subtracts → regulation can be **zero** or even **negative** (the voltage **rises** on load).
```

Two special cases are asked again and again:

```formula
**Zero regulation:** only at a **leading** pf, when $\varepsilon_r\cos\phi = \varepsilon_x\sin\phi$, i.e.
$$\tan\phi = \frac{\varepsilon_r}{\varepsilon_x}\quad(\text{leading})$$
**Maximum regulation:** at a **lagging** pf with
$$\tan\phi = \frac{\varepsilon_x}{\varepsilon_r},\qquad\cos\phi = \frac{\varepsilon_r}{\varepsilon_z}$$
and its value is then $\varepsilon_z$ (the whole impedance drop lines up with $V_2$).
```

```example Worked example 4: maximum regulation
A transformer has $\varepsilon_r = \given{3\ \%}$ and $\varepsilon_x = \given{4\ \%}$. Find the maximum regulation and the pf at which it occurs.
:::given $\varepsilon_r = 3\ \%$, $\varepsilon_x = 4\ \%$
:::find maximum regulation and its pf
:::step Impedance drop. $\fx{\varepsilon_z = \sqrt{\varepsilon_r^2 + \varepsilon_x^2}}$
$\sqrt{9 + 16} = 5\ \%$
:::step Maximum regulation equals $\varepsilon_z$.
$5\ \%$
:::step Power factor. $\fx{\cos\phi = \varepsilon_r/\varepsilon_z}$
$3 \div 5 = 0.6$ lagging
:::answer $\ans{5\ \%\ \text{at } 0.6\ \text{pf lagging}}$
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Regulation $= (V_{NL} - V_{FL})/V_{NL}$.
- Regulation $\approx \varepsilon_r\cos\phi \pm \varepsilon_x\sin\phi$ (+ lagging, − leading).
- **Zero regulation** is possible only at a **leading** pf.
- Negative regulation (voltage rises on load) → leading pf.
- Maximum regulation $= \varepsilon_z$, at $\cos\phi = \varepsilon_r/\varepsilon_z$ lagging.
- At unity pf, regulation $= \varepsilon_r$.
```

```watchout
- Use $\varepsilon_x = \sqrt{\varepsilon_z^2 - \varepsilon_r^2}$; don't put $\varepsilon_z$ in place of $\varepsilon_x$.
- At a fraction $x$ of full load, regulation is $x$ times the full-load value.
- Zero regulation at a **lagging** pf is impossible (both terms are positive).
```
