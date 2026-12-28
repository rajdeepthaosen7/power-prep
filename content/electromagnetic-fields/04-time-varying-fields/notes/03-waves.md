## Electromagnetic waves

Maxwell's two curl equations feed each other: a changing E makes H, a changing H makes E. In free space (no charges, no currents) they combine into a **wave equation**: E and H travel together as an **electromagnetic wave**.

```formula
$$\nabla^2\mathbf E = \mu\varepsilon\frac{\partial^2\mathbf E}{\partial t^2}, \qquad v = \frac{1}{\sqrt{\mu\varepsilon}}, \qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 3\times10^8\ \text{m/s}$$
```

This is how Maxwell predicted that light is an electromagnetic wave.

## Uniform plane wave in free space

For a wave travelling in the $+x$ direction:

```remember
- **E**, **H** and the direction of travel are **mutually perpendicular** (a transverse wave). If E is along $y$, H is along $z$ ($\hat y\times\hat z = \hat x$, the direction of travel).
- E and H are **in phase** in a lossless medium.
- Example: $\mathbf E = E_0\cos(\omega t - kx)\,\hat y$, $\mathbf H = \dfrac{E_0}{\eta_0}\cos(\omega t - kx)\,\hat z$.
```

```formula
$$\eta = \frac{|E|}{|H|} = \sqrt{\frac\mu\varepsilon}, \qquad \eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 120\pi \approx 377\ \Omega \quad\text{(intrinsic impedance of free space)}$$
$$\beta = k = \omega\sqrt{\mu\varepsilon} = \frac{2\pi}{\lambda}$$
```

```example Field ratio
:::given
Plane wave in air with peak E = 377 V/m.
:::find
Peak H.
:::idea In a wave E and H always go together in a fixed ratio, which in air is 377 Ω.
:::step $H = E/\eta_0 = 377/377$
$1$ A/m
:::answer
1 A/m.
:::remember **E/H = 377 Ω.**
```

![A uniform plane wave: E and H at right angles to each other and to the direction of travel](fig:em4-wave)

## Power flow: the Poynting vector

```formula
$$\mathbf P = \mathbf E\times\mathbf H\ \ (\text{W/m}^2), \qquad \text{average for a plane wave: } P_{avg} = \frac{E_0^2}{2\eta}$$
```

It points in the direction of energy flow.

## Waves in conductors: skin effect

In a good conductor the wave decays quickly. It falls to $1/e$ (37 %) of its surface value in the **skin depth**:

```formula
$$\delta = \frac{1}{\sqrt{\pi f\mu\sigma}}$$
```

```remember
- Skin depth falls with frequency, permeability and conductivity. Copper at 50 Hz: about 9.3 mm; at 1 MHz: about 66 µm.
- That is why AC resistance is higher than DC resistance (current crowds near the surface), why large conductors use stranded or hollow/ACSR construction, and why metal sheets shield high-frequency fields.
```

## How the exam asks it

```remember
- $v = 1/\sqrt{\mu\varepsilon}$; $c = 3\times10^8$ m/s.
- Plane wave: E ⟂ H ⟂ direction; $\eta_0 = 377\ \Omega$.
- Poynting $\mathbf E\times\mathbf H$; $P_{avg} = E_0^2/2\eta$.
- Skin depth $\delta = 1/\sqrt{\pi f\mu\sigma}$.
```

```watchout
- $\eta_0 = 120\pi$ Ω (not $120\pi^2$).
```

**Typical GATE-style question:** The intrinsic impedance of free space is about (A) 50 Ω (B) 75 Ω (C) 377 Ω (D) 600 Ω. Answer: (C)
