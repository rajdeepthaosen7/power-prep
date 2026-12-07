## What voltage regulation is

When load is put on a transformer, its secondary voltage drops a little because of the drops in $R_{eq}$ and $X_{eq}$. Consumers want this change to be small.

```definition
**Voltage regulation** = the change in secondary terminal voltage from no load to full load, as a fraction of the rated (no-load) secondary voltage, with primary voltage kept constant:
$$\text{Regulation} = \frac{V_{2,NL} - V_{2,FL}}{V_{2,NL}}\times100\%$$
```

(Some books divide by the full-load voltage, "regulation up"; the usual exam convention divides by the rated/no-load voltage.)

```example Regulation from terminal voltages
:::given
50/100 V transformer; secondary voltage 95 V on load.
:::find
Regulation.
:::step No-load secondary = rated
$100$ V
:::step $(100 - 95)/100$
$0.05$
:::answer
5 %.
```

## The approximate formula

Exactly as for a short line (Power Systems, "Line performance"), the drop along $V_2$ is about $I(R\cos\phi \pm X\sin\phi)$. In per unit:

```formula
$$\text{Regulation} \approx \varepsilon_r\cos\phi + \varepsilon_x\sin\phi \quad(\text{lagging})$$
$$\text{Regulation} \approx \varepsilon_r\cos\phi - \varepsilon_x\sin\phi \quad(\text{leading})$$
$\varepsilon_r$, $\varepsilon_x$ = per-unit resistance and reactance drops at full load (for a fraction $x$ of full load, multiply by $x$).
```

```example From % impedance
:::given
5 % impedance drop at full load, of which 3 % is resistance; pf 0.8 lagging.
:::find
Regulation.
:::step $\varepsilon_x = \sqrt{5^2 - 3^2}$
$4\%$
:::step $3\times0.8$
$2.4$
:::step $4\times0.6$
$2.4$
:::step Add (lagging)
$4.8\%$
:::answer
4.8 %.
```

## Effect of power factor

```remember
- **Lagging pf:** both terms add → positive regulation, larger as pf falls (while $X > R$).
- **Unity pf:** regulation $= \varepsilon_r$, small.
- **Leading pf:** the reactance term subtracts → regulation can be **zero** or **negative** (voltage rises on load).
- **Zero regulation:** leading pf with $\tan\phi = \varepsilon_r/\varepsilon_x$.
- **Maximum regulation:** lagging pf with $\tan\phi = \varepsilon_x/\varepsilon_r$, i.e. $\cos\phi = \varepsilon_r/\varepsilon_z$; its value is $\varepsilon_z$.
```

```example Maximum regulation
:::given
$\varepsilon_r = 3\%$, $\varepsilon_x = 4\%$.
:::find
Maximum regulation and the pf at which it occurs.
:::step $\varepsilon_z = 5\%$
maximum regulation 5 %
:::step $\cos\phi = 3/5$
$0.6$ lagging
:::answer
5 % at pf 0.6 lagging.
```

## Quick revision

```remember
- Regulation $= (V_{NL} - V_{FL})/V_{NL}$.
- $\approx \varepsilon_r\cos\phi \pm \varepsilon_x\sin\phi$.
- Zero regulation only at leading pf; maximum $= \varepsilon_z$ at $\cos\phi = \varepsilon_r/\varepsilon_z$ lagging.
```

```watchout
- $\varepsilon_x = \sqrt{\varepsilon_z^2 - \varepsilon_r^2}$; don't use $\varepsilon_z$ in place of $\varepsilon_x$.
```
