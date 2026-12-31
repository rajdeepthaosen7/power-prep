## The whole chapter on one page

### The chain of ideas

1. A moving charge makes a magnetic field that runs in **circles** round the current.
2. One small piece: **Biot and Savart**. Add all pieces and you have the wire and the loop.
3. Walk round the current: **Ampère**. With symmetry it gives $H$ in one line.
4. The lines have no ends: $\nabla\cdot\vec B = 0$. This gives the border rules.
5. The field pushes moving charges **sideways**, and so also wires.
6. Flux for each ampere is the **inductance**. The energy sits in the field.

![The chapter as one map](fig:em3-map)

### Formulas

```formula
- $\vec B = \mu_0\mu_r\vec H$, $\mu_0 = 4\pi\times10^{-7}$ H/m. In air near a long wire: $B = 2\times10^{-7}I/\rho$.
- $d\vec H = \dfrac{I\,d\vec l\times\vec a_R}{4\pi R^2}$; piece of wire $\dfrac{I}{4\pi\rho}(\sin\alpha_2 - \sin\alpha_1)$; long wire $\dfrac{I}{2\pi\rho}$.
- Loop: centre $\dfrac{I}{2a}$, axis $\dfrac{Ia^2}{2(a^2 + h^2)^{3/2}}$.
- $\oint\vec H\cdot d\vec l = I_{\text{enc}}$; $\nabla\times\vec H = \vec J$.
- Inside a wire $\dfrac{I\rho}{2\pi a^2}$; solenoid $nI$; toroid $\dfrac{NI}{2\pi\rho}$; sheet $\dfrac K2$.
- $\nabla\cdot\vec B = 0$; $B_n$ same, $H_t$ same; $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\mu_1}{\mu_2}$.
- $\vec F = q(\vec E + \vec v\times\vec B)$; $r = \dfrac{mv}{qB}$; wire $BIl\sin\theta$; coil $NBIA\sin\theta$; two wires $\dfrac{\mu_0I_1I_2}{2\pi d}$ per metre.
- $L = \dfrac{N\Phi}{I}$; solenoid $\dfrac{\mu N^2A}{l}$; strips $\dfrac{\mu_0d}{w}$; loop beside a wire $M = \dfrac{\mu_0a}{2\pi}\ln\dfrac{d + a}{d}$.
- $W = \tfrac12LI^2$; $w = \dfrac{B^2}{2\mu}$; $\vec B = \nabla\times\vec A$.
```

### Facts that are asked again and again

```remember
- Same direction currents attract and cancel in the middle. Opposite ones repel and add in the middle.
- Outside a coaxial cable, a solenoid and a toroid: $H = 0$.
- Magnetic force does no work.
- In crossed fields a charge drifts along $\vec E\times\vec B$ with $E/B$.
- Lines leave iron square to the surface. The energy sits in the air gap.
- $L \propto N^2$.
```

### Traps

```watchout
- Loop centre: no π.
- For a wire on the $x$ axis the distance is $y$ (in the plane), not $x$.
- Uneven $J$: rings, not $J\times$ area.
- $H$ along the border, $B$ across. In dielectrics: $E$ along, $D$ across.
- Order of the cross product; minus sign for the electron.
- $\mu_0$: read whether $B$ or $H$ is asked.
```
