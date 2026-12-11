## Only two kinds of loss

A transformer has no moving parts, so **no friction or windage loss**. That is why its efficiency is so high, 95 to 99 %, the highest of any machine. It has only two losses:

```formula
| Loss | Where | Depends on | Found by |
|---|---|---|---|
| **Iron (core) loss** $P_i$ = hysteresis + eddy current | core | voltage and frequency; **constant** at all loads | **OC test** |
| **Copper loss** $P_{cu} = I_1^2R_1 + I_2^2R_2$ | windings | **(load current)²** | **SC test** |
```

The supply voltage and frequency are fixed, so the flux is fixed, and the iron loss is the **same from no load to full load**. The copper loss, on the other hand, goes as the **square** of the current.

```formula
$$P_h = k_h f B_m^{1.6}\qquad P_e = k_e f^2 B_m^2 t^2\quad(t = \text{lamination thickness})$$
At a fraction $x$ of full load: $P_{cu} = x^2 P_{cu,FL}$.
```

```example Worked example 1: losses at half load (APSC-type)
A transformer has full-load copper loss $\given{1000\ \text{W}}$ and iron loss $\given{500\ \text{W}}$. Find the copper and iron losses at $\given{50\ \%}$ load.
:::given $P_{cu,FL} = 1000$ W, $P_i = 500$ W, $x = 0.5$
:::find $P_{cu}$ and $P_i$ at half load
:::step Square the load fraction.
$0.5^2 = 0.25$
:::step Copper loss. $\fx{P_{cu} = x^2P_{cu,FL}}$
$0.25 \times 1000 = 250$ W
:::step Iron loss does not change with load.
$500$ W
:::answer $\ans{250\ \text{W and } 500\ \text{W}}$ (copper loss at half load is a **quarter**, not a half)
```

## Efficiency

```formula
$$\eta = \frac{\text{output}}{\text{output} + \text{losses}} = \frac{x\,S\cos\phi}{x\,S\cos\phi + P_i + x^2P_{cu,FL}}$$
$S$ = kVA rating, $x$ = fraction of full load, $\cos\phi$ = load power factor.
```

```example Worked example 2: efficiency at full load and half load
A $\given{50\ \text{kVA}}$ transformer has iron loss $\given{500\ \text{W}}$ and full-load copper loss $\given{800\ \text{W}}$. Find its efficiency at full load and at half load, both at $\given{0.8}$ pf.
:::given $S = 50$ kVA, $P_i = 500$ W, $P_{cu,FL} = 800$ W, $\cos\phi = 0.8$
:::find $\eta$ at $x = 1$ and $x = 0.5$
:::step Full-load output.
$50{,}000 \times 0.8 = 40{,}000$ W
:::step Full-load losses.
$500 + 800 = 1300$ W
:::step $\eta$ at full load.
$40{,}000 \div 41{,}300 = 0.9685$
:::step Half-load output.
$0.5 \times 40{,}000 = 20{,}000$ W
:::step Half-load copper loss.
$0.25 \times 800 = 200$ W
:::step Half-load losses.
$500 + 200 = 700$ W
:::step $\eta$ at half load.
$20{,}000 \div 20{,}700 = 0.9662$
:::answer $\ans{\eta_{FL} \approx 96.9\ \%,\ \eta_{HL} \approx 96.6\ \%}$
```

## When is efficiency the highest?

![Losses and efficiency against load](fig:em3-efficiency)

Look at the figure. At light load the fixed iron loss is large compared with the tiny output, so the efficiency is poor. At heavy load the copper loss, growing as $x^2$, takes over. The best point lies where the two loss lines **cross**.

Why exactly there? Losses per unit of output are $\dfrac{P_i}{x} + xP_{cu,FL}$ (divide the losses by $x$). The first part falls with $x$ and the second rises. Their sum is smallest when the two parts are **equal**: $\dfrac{P_i}{x} = xP_{cu,FL}$, i.e. $x^2P_{cu,FL} = P_i$.

```formula
$$\eta_{max}\ \text{when}\ \ x^2P_{cu,FL} = P_i\qquad\Longleftrightarrow\qquad\textbf{copper loss = iron loss}$$
$$x = \sqrt{\frac{P_i}{P_{cu,FL}}}$$
```

(The same rule held for the DC machine: variable loss = constant loss.)

```example Worked example 3: load for maximum efficiency (APSC-type)
A $\given{500\ \text{kVA}}$ transformer has constant (iron) loss $\given{500\ \text{W}}$ and full-load copper loss $\given{2000\ \text{W}}$. At what load is its efficiency maximum?
:::given $S = 500$ kVA, $P_i = 500$ W, $P_{cu,FL} = 2000$ W
:::find load at $\eta_{max}$
:::step Ratio of losses.
$500 \div 2000 = 0.25$
:::step Square root. $\fx{x = \sqrt{P_i/P_{cu,FL}}}$
$\sqrt{0.25} = 0.5$
:::step Load.
$0.5 \times 500 = 250$ kVA
:::answer $\ans{250\ \text{kVA (half load)}}$
```

```example Worked example 4: from OC and SC test results (APSC-type)
An OC test gives a no-load loss of $\given{64\ \text{W}}$. An SC test at $\given{90\ \%}$ of rated current gives $\given{81\ \text{W}}$. At what fraction of rated current is the efficiency maximum?
:::given $P_i = 64$ W, $W_{sc} = 81$ W at $0.9$ rated current
:::find $x$ for $\eta_{max}$
:::step Full-load copper loss (topic 4).
$81 \div 0.9^2 = 81 \div 0.81 = 100$ W
:::step Ratio.
$64 \div 100 = 0.64$
:::step Square root.
$\sqrt{0.64} = 0.8$
:::answer $\ans{80\ \%\ \text{of rated current}}$
```

```remember
- If the efficiency is the **same** at two loads $x_1$ and $x_2$, the maximum is at $x = \sqrt{x_1x_2}$.
- Example (APSC-type): same efficiency at full load and half load → maximum at $\sqrt{1 \times 0.5} = 0.707$ of full load → $P_i = 0.707^2P_{cu,FL} = 0.5\,P_{cu,FL}$. So at full load the **copper loss is twice the iron loss**, i.e. **more** than the iron loss.
- The **load** (kVA) at which $\eta_{max}$ occurs does **not** depend on the pf. The **value** of $\eta_{max}$ is highest at **unity** pf (more output for the same losses).
```

## All-day (energy) efficiency

A **distribution transformer** (the one on the pole near your house) is switched on all 24 hours, but it is fully loaded only for a few hours each evening. Its **iron loss runs all day**, while its copper loss is large only for those few hours. So the ordinary (power) efficiency at full load does not tell the true story. We judge it by **energy** over a whole day:

```formula
$$\eta_{\text{all-day}} = \frac{\text{energy output in 24 h (kWh)}}{\text{energy output} + \text{energy lost in 24 h (kWh)}}$$
Energy lost $= 24P_i + \sum (\text{copper loss} \times \text{hours})$ at each load.
```

```example Worked example 5: all-day efficiency
A $\given{100\ \text{kVA}}$ distribution transformer has iron loss $\given{1\ \text{kW}}$ and full-load copper loss $\given{2\ \text{kW}}$. In a day it runs: full load for $\given{6\ \text{h}}$, half load for $\given{10\ \text{h}}$, no load for $\given{8\ \text{h}}$, all at unity pf. Find the all-day efficiency.
:::given $S = 100$ kVA, $P_i = 1$ kW, $P_{cu,FL} = 2$ kW, unity pf
:::find $\eta_{\text{all-day}}$
:::step Output energy at full load.
$100 \times 6 = 600$ kWh
:::step Output energy at half load.
$50 \times 10 = 500$ kWh
:::step Total output.
$600 + 500 = 1100$ kWh
:::step Iron loss energy (all 24 h).
$1 \times 24 = 24$ kWh
:::step Copper loss energy at full load.
$2 \times 6 = 12$ kWh
:::step Copper loss at half load: $0.25 \times 2 = 0.5$ kW for 10 h.
$0.5 \times 10 = 5$ kWh
:::step Total losses.
$24 + 12 + 5 = 41$ kWh
:::step $\fx{\eta = \text{output}/(\text{output} + \text{losses})}$
$1100 \div 1141 = 0.964$
:::answer $\ans{\eta_{\text{all-day}} \approx 96.4\ \%}$. Notice the iron loss (24 kWh) is the biggest loss of the day.
```

```remember
- **Distribution transformers** are designed with **low iron loss**, so that their maximum efficiency comes at a lower load (about 50 to 70 %), and their all-day efficiency is high.
- **Power transformers** (in generating stations and substations) run near full load all the time, so they are designed for maximum efficiency **near full load**.
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Iron loss is **constant**; copper loss ∝ **load²**.
- $\eta_{max}$ when **copper loss = iron loss**; $x = \sqrt{P_i/P_{cu,FL}}$.
- Same efficiency at $x_1$ and $x_2$ → $x_{max} = \sqrt{x_1x_2}$.
- $\eta_{max}$ load is independent of pf; its value is highest at unity pf.
- **All-day efficiency** is the figure of merit for **distribution transformers** → designed for low iron loss.
- No rotating parts → highest efficiency of all machines.
```

```watchout
- Remember the **square root** in $x$.
- Copper loss at half load is **one quarter**, not one half.
- All-day efficiency uses **energy** (kWh), and the iron loss counts for all **24** hours.
```
