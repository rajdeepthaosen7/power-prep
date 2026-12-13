## The whole chapter on one page

### Formulas

```formula
- Insulation resistance: $R_{\text{ins}} = \dfrac{\rho}{2\pi l}\ln\dfrac{R}{r}$ ($\propto 1/l$).
- Capacitance: $C = \dfrac{2\pi\varepsilon_0\varepsilon_r l}{\ln(R/r)}$; charging current $I_c = \omega CV_{\text{ph}}$.
- Stress: $g = \dfrac{V}{x\ln(R/r)}$; $g_{\max} = \dfrac{V}{r\ln(R/r)}$ at the core; $g_{\max}/g_{\min} = R/r$.
- Economical size: $R/r = e$, $d = 2V/g_{\max}$, $D = ed$.
- Capacitance grading for equal $g_{\max}$: $\varepsilon_1 r = \varepsilon_2 r_1 = \varepsilon_3 r_2$.
- Three-core: $C_N = C_s + 3C_c$; tests: $C_1 = 3C_s$, $C_2 = C_s + 2C_c$, $C_N = \tfrac{3}{2}C_2 - \tfrac{1}{6}C_1$.
- Dielectric loss: $P = \omega CV^2\tan\delta$.
- Field in a void: $E_\text{air} = \varepsilon_r E_\text{paper}$.
- Current rating: $I = \sqrt{(\theta_{\max} - \theta_a)/(R\,R_\text{th})}$.
```

### The reason behind each result

```remember
- Leakage is radial, through thin rings in series; inner rings are narrowest, so the result is a log.
- Longer cable = more leakage paths side by side, so less insulation resistance.
- Stress is largest at the core because the same flux is squeezed through the smallest circle.
- Economical size: a thin core needs thick insulation, a fat core is big itself; the best is $R = er$.
- Grading: $D$ depends only on radius, $g = D/\varepsilon$, so high $\varepsilon$ goes next to the core.
- $3C_c$: each $C_c$ has the line voltage on it, and two currents 60° apart add to √3 times one.
- Voids take $\varepsilon_r$ times the paper's field and air is weak, so they ionise first: pressure cables stop voids.
- Cross-bonding makes each sheath pick up three equal voltages 120° apart, which add to zero.
```

### One-line facts that are asked again and again

```remember
- Layers: core, insulation, metallic sheath (moisture), bedding (protects the sheath from corrosion and the armour), armouring (mechanical), serving.
- Insulation needs **high** resistivity, high dielectric strength, high temperature withstand.
- Belted ≤ 11 kV; screened (H-type, S.L.) 22–66 kV; oil-filled and gas-pressure above 66 kV (pressure stops voids).
- Insulation resistance of 100 km = $\tfrac{1}{10}$ of that of 10 km.
- Cables in series: conductor R adds, insulation R in parallel.
- Highest stress at the core surface.
- Capacitance grading: highest $\varepsilon$ next to the core.
- Heat: $I^2R$ + dielectric + sheath/armour losses.
- Sheath loss removed by cross-bonding with transposition.
- Cable vs line: about 30 times the capacitance, lower inductance, lower surge impedance; long a.c. cables fill up with charging current.
```

### Traps

```watchout
- Use the phase voltage for charging current and dielectric loss per core.
- $\tan\delta$, not $\cos\delta$, in the loss formula.
- $C_N = C_s + 3C_c$ (not $+C_c$).
- Longer cable → **less** insulation resistance.
```
