## The whole chapter on one page

### The chain of ideas

1. Charges push each other as $1/r^2$, because their influence spreads over a ball (**Coulomb**).
2. The push for each coulomb is the **field** $\vec E$. Fields of many charges add as arrows.
3. Counting the lines through a closed bag gives the charge inside (**Gauss**). At one point this reads $\nabla\cdot\vec D = \rho_v$.
4. The field has no curl, so every point has a height, the **potential**. The field is its downhill slope: $\vec E = -\nabla V$.

![How charge, field and potential are found from one another](fig:em1-map)

### Formulas

```formula
- Unit vector $\vec a_A = \vec A/|\vec A|$; distance vector = end − start.
- $\vec A \cdot \vec B = AB\cos\theta$; $|\vec A \times \vec B| = AB\sin\theta$.
- $dv$: $r\,dr\,d\phi\,dz$ (cylinder), $R^2\sin\theta\,dR\,d\theta\,d\phi$ (sphere), $4\pi R^2dR$ (only $R$ matters).
- Radial divergence: $\dfrac{1}{r}\dfrac{d(rA_r)}{dr}$ (cylinder), $\dfrac{1}{R^2}\dfrac{d(R^2A_R)}{dR}$ (sphere).
- $\oint \vec A \cdot d\vec S = \int \nabla \cdot \vec A\,dv$; $\oint \vec A \cdot d\vec l = \int (\nabla \times \vec A) \cdot d\vec S$.
- $F = \dfrac{Q_1Q_2}{4\pi\varepsilon r^2}$; $E = \dfrac{Q}{4\pi\varepsilon r^2}$; $V = \dfrac{Q}{4\pi\varepsilon r}$; $\dfrac{1}{4\pi\varepsilon_0} = 9 \times 10^9$.
- Line $\dfrac{\rho_L}{2\pi\varepsilon_0 r}$; sheet $\dfrac{\rho_s}{2\varepsilon_0}$; skin of a conductor $\dfrac{\rho_s}{\varepsilon_0}$; ring $\dfrac{Qh}{4\pi\varepsilon_0(a^2 + h^2)^{3/2}}$; plates $\dfrac Vd$.
- $\vec D = \varepsilon_0\varepsilon_r\vec E$; $\oint \vec D \cdot d\vec S = Q_{\text{enc}}$; $\nabla \cdot \vec D = \rho_v$.
- Insulating ball: inside $E = \dfrac{Qr}{4\pi\varepsilon_0a^3}$, outside $\dfrac{Q}{4\pi\varepsilon_0r^2}$.
- $\vec E = -\nabla V$; $W = q(V_B - V_A)$; line charge $V_{AB} = \dfrac{\rho_L}{2\pi\varepsilon_0}\ln\dfrac{r_B}{r_A}$.
```

### Facts that are asked again and again

```remember
- curl grad = 0 (vector zero); div curl = 0 (scalar zero).
- Conservative: curl = 0 (static $\vec E$). Solenoidal: divergence = 0 ($\vec B$).
- $\vec a_R/R^2$: divergence 0 away from the centre, $4\pi$ over a ball round it.
- Units: $\varepsilon$ in F/m, $E$ in V/m, $D$ in C/m², flux in C.
- Conductor at rest: $E = 0$ inside, one potential, extra charge on the outer surface, field normal and strongest at sharp points.
- $+q$ inside a hollow conductor: inner wall $-q$, outer wall $+q$.
- Centre of a charged ring: $E = 0$, $V = kQ/a$.
- Endless plane: catches half of the charge's flux.
- Forces inside a group of charges add to zero.
- Unit magnetic pole: repels an equal pole 1 m away in vacuum with $\dfrac{1}{4\pi\mu_0}$ N.
```

### Traps

```watchout
- Conservative ↔ curl, solenoidal ↔ divergence: don't swap.
- $\oint \vec D \cdot d\vec S = Q$ but $\oint \vec E \cdot d\vec S = Q/\varepsilon_0$.
- Crowded field lines = strong field.
- $V_{PQ} = V_P - V_Q$: watch the sign.
- Inside a charged **insulating** ball $E \propto r$; inside a **conductor** $E = 0$.
- A sheet gives $\rho_s/2\varepsilon_0$, a conductor's skin $\rho_s/\varepsilon_0$.
```
