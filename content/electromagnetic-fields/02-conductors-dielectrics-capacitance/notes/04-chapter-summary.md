## The whole chapter on one page

### The chain of ideas

1. In a **conductor** charges run. With a path they give current, $\vec J = \sigma\vec E$. Without a path they run until $E = 0$ inside.
2. So a conductor is at **one potential**. This gives images, and the borders for Laplace's equation.
3. In a **dielectric** charges only lean. The field falls to $1/\varepsilon_r$. $D$ counts only the free charge.
4. At a border: $E_t$ stays, $D_n$ stays.
5. Two conductors with a dielectric between them store charge: $C = Q/V$, and energy $\frac12CV^2$, which sits in the field.

![The chapter as one map](fig:em2-map)

### Formulas

```formula
- $\vec J = \sigma\vec E = \rho_v\vec v$; $R = \ell/\sigma A$; $\nabla\cdot\vec J = -\partial\rho_v/\partial t$; $\tau = \varepsilon/\sigma$.
- Conductor: $E = 0$ inside, $E_n = \rho_s/\varepsilon$ outside.
- Image: $-Q$ at the mirror point; $F = \dfrac{Q^2}{4\pi\varepsilon(2h)^2}$; $\rho_s = -\dfrac{Qh}{2\pi(h^2 + r^2)^{3/2}}$.
- $\nabla^2V = -\rho_v/\varepsilon$; no charge: $\nabla^2V = 0$.
- $\vec D = \varepsilon_0\vec E + \vec P$; $\varepsilon_r = 1 + \chi_e$; $P = (1 - 1/\varepsilon_r)D$.
- $\tan\delta = \dfrac{1}{\omega CR}$ (parallel), $\omega CR_s$ (series); loss $V^2\omega C\tan\delta$.
- $E_{1t} = E_{2t}$; $D_{1n} - D_{2n} = \rho_s$; $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\varepsilon_1}{\varepsilon_2}$.
- $C$: plates $\dfrac{\varepsilon A}{d}$; coaxial $\dfrac{2\pi\varepsilon L}{\ln(b/a)}$; spheres $\dfrac{4\pi\varepsilon ab}{b - a}$; one sphere $4\pi\varepsilon a$; two wires $\dfrac{\pi\varepsilon}{\ln(d/a)}$.
- $W = \tfrac12CV^2 = \dfrac{Q^2}{2C}$; $w = \tfrac12\varepsilon E^2$; pull of plates $\dfrac{Q^2}{2\varepsilon A}$.
- Layers: $C = \dfrac{\varepsilon_0A}{\sum d_i/\varepsilon_{ri}}$; $Q_{\max} = \varepsilon E_bA$.
```

### Facts that are asked again and again

```remember
- KCL is the continuity equation for steady current.
- Relaxation time: copper about $10^{-19}$ s, good insulators hours.
- 90° corner: three images.
- For an inhomogeneous medium $\varepsilon$ stays inside: $\nabla\cdot(\varepsilon\nabla V) = -\rho_v$.
- Air breaks at about 3 kV/mm. Water has $\varepsilon_r = 80$.
- Moisture: loss up, resistance and strength down.
- In layers the material with the smallest $\varepsilon$ gets the largest field, so air bubbles spark.
- In a coaxial cable the field is strongest at the inner conductor.
```

### Traps

```watchout
- Force to an earthed plate: distance $2h$.
- The image works only above the plate.
- Find the **normal** direction before you use the border rules.
- $\tan\delta$: parallel $1/\omega CR$, series $\omega CR$. Don't swap.
- Half the **thickness** filled: series. Half the **area** filled: parallel.
- Battery off: $Q$ stays. Battery on: $V$ stays.
- cm² to m² is $10^{-4}$, kV/cm to V/m is $10^5$.
```
