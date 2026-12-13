## The whole chapter on one page

### Formulas

```formula
- Strands: $N = 3n^2 - 3n + 1$ (layer $k$ holds $6(k-1)$); diameter $(2n - 1)d$.
- Same resistance: $A_\text{Al}/A_\text{Cu} \approx 1.6$, weight about half.
- Shape of the wire: $y = \dfrac{wx^2}{2T}$ (moments about P: $Ty = wx \cdot x/2$).
- Sag (equal supports): $S = \dfrac{wl^2}{8T}$; conductor length $L = l + \dfrac{8S^2}{3l}$; $T$ = breaking strength ÷ factor of safety.
- Unequal supports: $x_{1,2} = \dfrac{l}{2} \mp \dfrac{Th}{wl}$; $S_{1,2} = \dfrac{wx_{1,2}^2}{2T}$.
- Wind and ice: $w_i = \rho\pi t(d + t)$, $w_w = p(d + 2t)$, $w_t = \sqrt{(w + w_i)^2 + w_w^2}$; vertical sag $= S\cos\theta$.
- String: $m = C_{\text{shunt}}/C_{\text{self}}$; $V_2 = V_1(1 + m)$; $V_3 = V_1(1 + 3m + m^2)$; $\eta = \dfrac{V}{nV_n}$; grading for equal voltage: $C_{k+1} = C_k + k\,mC$.
- Surface field: $g = \dfrac{V}{r\ln(d/r)}$ (from Gauss, $E = q/2\pi\varepsilon_0 x$).
- Corona: $V_d = m_0g_0\delta r\ln\dfrac{d}{r}$ ($g_0 = 21.1$ kV/cm rms); $\delta = \dfrac{3.92b}{273 + t}$; Peek's loss $\propto (f + 25)\sqrt{r/d}\,(V - V_d)^2/\delta$.
```

### The reason behind each result

```remember
- Lines sag because a straight wire would need infinite tension to hold its weight.
- Sag goes as span² because a longer span adds weight and gives it a longer lever arm.
- A few centimetres of extra wire make metres of sag, so sag is very sensitive to temperature.
- Discs nearest the line carry the most voltage because every link above leaks charging current to the tower.
- Puncture strength is kept far above flashover so that failure happens in self-healing air.
- Corona starts at the surface because that is where the field ($\propto 1/x$) is strongest; thin wires and thin air make it worse.
```

### One-line facts that are asked again and again

```remember
- ACSR: steel core inside, aluminium strands outside.
- Hollow and ACSR conductors reduce corona because the radius is larger for the same cross-section.
- Doubling the span makes the sag 4 times.
- Maximum sag decides the ground clearance (tower height).
- Pin insulators up to 33 kV; suspension above 33 kV (~11 kV per disc); strain at dead ends, sharp turns and crossings; shackle for LT lines.
- Puncture strength ≫ flashover voltage; insulators have a negative temperature coefficient of resistance.
- Largest voltage is across the disc nearest the line; guard ring and capacitance grading equalise it.
- String efficiency: two discs with $m = 1$ → 75%.
- Corona: violet glow, hissing, ozone, power loss, radio interference; attenuates surges.
- Corona does not depend on the line current or the line length.
- Bundled conductors: less corona and RI, lower reactance and surge impedance, higher capacitance and capacity.
- $V_d$ is largest when $r = d/e$.
- Corona loss at 60 Hz = 85/75 of that at 50 Hz.
```

### Traps

```watchout
- Use phase voltage ($V_L/\sqrt3$) across a string on a three-phase line.
- Hilly areas and rain mean **more** corona.
- Bundling **lowers** the voltage gradient.
- Sheds **increase** creepage distance.
```
