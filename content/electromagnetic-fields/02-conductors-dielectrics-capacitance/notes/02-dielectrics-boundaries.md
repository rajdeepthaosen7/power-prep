## Dielectrics and polarisation

A **dielectric** (insulator) has no free charges, but its molecules form tiny **dipoles** when placed in an electric field. This alignment is **polarisation** $\vec P$ (dipole moment per unit volume). It reduces the field inside the material.

```formula
$$\vec D = \varepsilon_0\vec E + \vec P = \varepsilon_0\varepsilon_r\vec E = \varepsilon\vec E$$
$\vec P = \varepsilon_0\chi_e\vec E$, $\varepsilon_r = 1 + \chi_e$ ($\chi_e$ = electric susceptibility).
**Gauss's law** uses only free charge: $\nabla\cdot\vec D = \rho_v$.
```

```definition
- **Dielectric strength:** the largest field a material can stand without breaking down (air ≈ 3 MV/m).
- **Dielectric loss / loss tangent $\tan\delta$:** a real dielectric has a small conduction current in phase with the voltage. For the parallel model (C ∥ R): $\tan\delta = \dfrac{I_R}{I_C} = \dfrac{1}{\omega CR}$. Series model: $\tan\delta = \omega CR_s$.
```

## Good insulating materials

```remember
**Wanted:** high dielectric strength, high insulation resistivity, high thermal conductivity (to carry heat away), low dielectric loss, mechanical strength, not absorbing moisture.
**Not wanted:** high **relative permittivity** (raises capacitance and charging current) for cable and line insulation; moisture (it **increases dielectric loss** and lowers resistivity and strength).
(For a **capacitor** dielectric, high $\varepsilon_r$ is of course wanted.)
```

## Boundary conditions between two dielectrics

```formula
At a boundary with no free surface charge:
$$E_{1t} = E_{2t}\ \ \text{(tangential E continuous)}$$
$$D_{1n} = D_{2n} \Rightarrow \varepsilon_1E_{1n} = \varepsilon_2E_{2n}\ \ \text{(normal D continuous)}$$
Refraction of field lines: $$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$ ($\theta$ measured from the normal)
With free surface charge $\rho_s$: $D_{1n} - D_{2n} = \rho_s$.
```

```example Field across a dielectric boundary
:::given
Boundary $y = 0$; region 1 ($y < 0$): $\varepsilon_r = 2$, $\vec E_1 = 3\hat a_x + 4\hat a_y + 2\hat a_z$; region 2 ($y > 0$): $\varepsilon_r = 5$.
:::find
$\vec E_2$.
:::idea Along the border the field stays as it is. Across it D stays, and so E shrinks in the denser material.
:::step Normal is $y$: tangential parts ($x$, $z$) unchanged
$E_{2x} = 3$, $E_{2z} = 2$
:::step Normal D continuous: $2\times4 = 5E_{2y}$
$E_{2y} = 1.6$
:::answer
**$\vec E_2 = 3\hat a_x + 1.6\hat a_y + 2\hat a_z$.**
:::remember **E_t same, D_n same.** First find which direction is normal.
```

```watchout
- The **normal** component of $E$ jumps (it is $D_n$ that is continuous); the **tangential** component of $D$ jumps (it is $E_t$ that is continuous).
- Conductor–dielectric boundary: $E_t = 0$, $D_n = \rho_s$.
```

## How the exam asks it

```remember
- $\mathbf D = \varepsilon_0\varepsilon_r\mathbf E$; polarisation $\mathbf P = \varepsilon_0\chi_e\mathbf E$, $\varepsilon_r = 1 + \chi_e$.
- At a boundary with no free surface charge: tangential $E$ is continuous, normal $D$ is continuous.
- $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\varepsilon_1}{\varepsilon_2}$.
```

**Typical GATE-style question:** At the boundary between two dielectrics with no free surface charge, which quantity is continuous? (A) normal E (B) tangential D (C) normal D (D) all of E. Answer: (C)
