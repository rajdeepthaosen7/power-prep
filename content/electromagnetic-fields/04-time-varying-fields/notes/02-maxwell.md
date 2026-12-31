## The idea: a hole in Ampère's law

A capacitor is charged through a wire. Take a loop round the wire and use Ampère: the current through the loop is $I$. Fine.

But "through the loop" means through **any** surface that has the loop as its edge. So stretch the surface like a soap film, until it passes **between the plates**. Now no charge crosses it. The current is 0. The same loop, the same field, and two different answers: $I$ and 0. Something is missing in the law.

![The same loop, two surfaces: one is crossed by I, the other by nothing but a growing field](fig:em4-gap)

Maxwell looked for what passes through the second surface. No charge, but there is an **electric field, and it is growing**. So he said: a changing electric field must count as a current as well.

## The problem Maxwell found

The same in formulas. Ampère: $\nabla\times\vec H = \vec J$. The divergence of a curl is always 0. So $\nabla\cdot\vec J = 0$ everywhere: charge could never pile up anywhere. But it does, on the plates. The truth is the **continuity equation**, which we know from Chapter 2:

```formula
$$\nabla\cdot\vec J = -\frac{\partial\rho_v}{\partial t}$$
What flows out is missing inside.
```

## Displacement current

Now repair it. Gauss says $\rho_v = \nabla\cdot\vec D$. Put it into the continuity equation:

$$\nabla\cdot\vec J + \frac{\partial}{\partial t}(\nabla\cdot\vec D) = \nabla\cdot\left(\vec J + \frac{\partial\vec D}{\partial t}\right) = 0$$

So it is the sum $\vec J + \dfrac{\partial\vec D}{\partial t}$ that has no divergence, not $\vec J$ alone. This sum may be the curl of something. So write it in the place of $\vec J$:

```formula
$$\nabla\times\vec H = \vec J + \frac{\partial\vec D}{\partial t}$$
$\vec J_d = \dfrac{\partial\vec D}{\partial t}$ is the **displacement current density**, in A/m².
```

**Check with the capacitor.** The charge on the plate is $Q$, and $D = Q/A$. So $\dfrac{\partial D}{\partial t}\times A = \dfrac{dQ}{dt} = I$. The displacement current in the gap is exactly the current in the wire. The circuit is closed again.

**It is called a current, but nothing flows.** The name is old. It only means: it makes a magnetic field like a current.

### When does it matter?

In a sine field $E$ with the angular frequency $\omega$, the conduction current is $\sigma E$ and the displacement current $\omega\varepsilon E$. Their ratio is

$$\frac{\sigma}{\omega\varepsilon}$$

- Much larger than 1: a **conductor**. For copper at 50 Hz it is about $10^{16}$. This is why we never needed the new term in machines and lines.
- Much smaller than 1: an **insulator**.
- The ratio is the **loss tangent** that we met as $\tan\delta$ in capacitors. It depends on the frequency: wet earth is a conductor at 50 Hz and nearly an insulator for radio waves.

```example Worked example 1: size of the displacement current
In air $E = 10\sin(10^6t)$ V/m. Find the peak displacement current density.
:::given $\given{E_m = 10\ \text{V/m}},\ \given{\omega = 10^6}$
:::find $J_d$
:::idea Differentiate $D$. The derivative of the sine brings down $\omega$.
:::step $J_d = \omega\varepsilon_0E_m$.
$10^6\times8.85\times10^{-12}\times10$
:::answer $\ans{J_d = 88.5\ \mu\text{A/m}^2}$, tiny
:::remember **$J_d = \omega\varepsilon E$: it grows with the frequency.**
```

```example Worked example 2: current in the gap of a capacitor
A plate capacitor of 100 pF has $v = 200\sin(10^4t)$ V. Find the displacement current.
:::given $\given{C = 100\ \text{pF}},\ \given{v = 200\sin10^4t}$
:::find $i_d$
:::idea It is equal to the current in the wire, $C\,dv/dt$.
:::step Differentiate.
$dv/dt = 2\times10^6\cos10^4t$
:::step Multiply with $C$.
$10^{-10}\times2\times10^6 = 2\times10^{-4}$
:::answer $\ans{i_d = 0.2\cos(10^4t)\ \text{mA}}$
:::remember **Displacement current in the gap = current in the wire.**
```

## Maxwell's equations

Now all is together. Four laws, and each says one simple thing:

```formula
| Law | At a point | For a region | In words |
|---|---|---|---|
| Gauss | $\nabla\cdot\vec D = \rho_v$ | $\oint\vec D\cdot d\vec S = Q$ | electric lines begin on charges |
| Gauss, magnetic | $\nabla\cdot\vec B = 0$ | $\oint\vec B\cdot d\vec S = 0$ | magnetic lines never begin |
| Faraday | $\nabla\times\vec E = -\dfrac{\partial\vec B}{\partial t}$ | $\oint\vec E\cdot d\vec l = -\dfrac{d\phi}{dt}$ | changing $\vec B$ makes rings of $\vec E$ |
| Ampère and Maxwell | $\nabla\times\vec H = \vec J + \dfrac{\partial\vec D}{\partial t}$ | $\oint\vec H\cdot d\vec l = I + \dfrac{d}{dt}\int\vec D\cdot d\vec S$ | currents and changing $\vec D$ make rings of $\vec H$ |
```

With them go three facts about materials: $\vec D = \varepsilon\vec E$, $\vec B = \mu\vec H$, $\vec J = \sigma\vec E$.

**How to keep them in mind.** Two divergences: where do lines **begin**? Two curls: what do lines **circle round**? Electric first, magnetic second. The divergence of $\vec B$ is 0 because there is no magnetic charge. For the same reason there is no "magnetic current" in Faraday's law.

```remember
- Nothing changes in time: put $\partial/\partial t = 0$, and the four fall into electrostatics and magnetostatics.
- Sine waves with phasors: put $j\omega$ for $\partial/\partial t$.
- Maxwell corrected **Ampère's** law. Faraday's law stayed as it was.
```

```example Worked example 3: which is not a Maxwell equation? (APSC type)
(A) $\nabla\cdot\vec D = \rho_v$ (B) $\nabla\cdot\vec E = -\dfrac{\partial\vec B}{\partial t}$ (C) $\nabla\cdot\vec B = 0$ (D) $\nabla\times\vec H = \vec J + \dfrac{\partial\vec D}{\partial t}$
:::given four equations
:::find the wrong one
:::idea A divergence is a plain number. An arrow cannot be equal to a number.
:::step In (B) the left side is a number and the right side an arrow.
impossible
:::step The right law has a curl.
$\nabla\times\vec E = -\partial\vec B/\partial t$
:::answer $\ans{\text{(B)}}$
:::remember **Number = number, arrow = arrow. This test costs two seconds.**
```

```example Worked example 4: statements on the continuity equation (GATE 2006)
$\nabla\cdot\vec J = -\dfrac{\partial\rho}{\partial t}$. True or not: (1) It is the point form of the continuity equation. (2) The outflow of current from each unit of volume equals the fall of its charge in each second. (3) It is Maxwell's divergence equation. (4) It says that charge is conserved.
:::given four statements
:::find the true ones
:::idea Read the equation in words.
:::step (1), (2) and (4) all say: what flows out is missing inside.
true
:::step (3): Maxwell's divergence equations are for $\vec D$ and $\vec B$.
not true
:::answer $\ans{1, 2\ \text{and}\ 4}$
:::remember **Continuity is not one of the four. But it follows from them.**
```

## The reason behind each result

```remember
- **$\partial\vec D/\partial t$:** without it charge could never pile up.
- **Displacement current = wire current:** $D = Q/A$.
- **Not needed at 50 Hz in metals:** $\sigma/\omega\varepsilon$ is about $10^{16}$.
- **div and curl:** begin and circle.
```

## How the exam asks it

### What APSC asks

```remember
- Name the law for a given equation, or find the wrong equation.
- Maxwell's correction: displacement current in **Ampère's** law.
- Integral and point forms.
```

### What GATE asks

```remember
- $\vec J$ from $\vec H$ by the curl; an unknown from $\nabla\cdot\vec B = 0$.
- Meaning of the continuity equation.
```

```watchout
- Faraday's law was not changed by Maxwell.
- $\nabla\cdot\vec J = 0$ only when nothing changes in time.
```

**Typical GATE-style question:** Displacement current density is (A) σE (B) ∂D/∂t (C) ∂B/∂t (D) ρv. Answer: (B)
