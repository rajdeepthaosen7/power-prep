## The idea: two fields that carry each other

Look at the last two laws side by side, in empty space. A changing $\vec B$ makes a ring of $\vec E$. This new $\vec E$ is changing as well, so it makes a ring of $\vec B$ round it. This makes a new $\vec E$, a little further on. And so on. The two fields hand each other along through empty space, like two people who climb a wall by pulling each other up in turn. No wire, no charge, no air is needed.

Maxwell worked out the speed. He put in two numbers that had been measured with coils and capacitors on a table, $\mu_0$ and $\varepsilon_0$, and out came $3\times10^8$ m/s. That was the speed of **light**. So light itself is such a wave. It is one of the finest moments in physics.

## Electromagnetic waves

In empty space: $\nabla\times\vec E = -\mu\dfrac{\partial\vec H}{\partial t}$ and $\nabla\times\vec H = \varepsilon\dfrac{\partial\vec E}{\partial t}$. Let $\vec E$ point along $y$ and change only along $x$. Then the two laws become very short:

$$\frac{\partial E_y}{\partial x} = -\mu\frac{\partial H_z}{\partial t}, \qquad \frac{\partial H_z}{\partial x} = -\varepsilon\frac{\partial E_y}{\partial t}$$

Differentiate the first with $x$ and the second with $t$, and take $H_z$ out:

```formula
$$\frac{\partial^2E_y}{\partial x^2} = \mu\varepsilon\frac{\partial^2E_y}{\partial t^2}$$
$$v = \frac{1}{\sqrt{\mu\varepsilon}}, \qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = 3\times10^8\ \text{m/s}$$
```

**Why is this a wave?** Try any shape that slides along: $E = f(x - vt)$. Differentiating twice with $x$ gives $f''$, twice with $t$ gives $v^2f''$. So the equation is satisfied if $1 = \mu\varepsilon v^2$. A shape that slides along with the speed $v$: that is a wave. In a material it is slower: $v = c/\sqrt{\mu_r\varepsilon_r}$. In a cable with $\varepsilon_r = 2.3$ it is about two thirds of $c$. (The same speed came out for the travelling waves on a line in Power Systems.)

## Uniform plane wave in free space

![E and H are square to each other and to the way they travel](fig:em4-wave)

Put $E_y = E_0\cos(\omega t - \beta x)$ into the first short law and find $H_z$. You get $H_z = \dfrac{\beta}{\omega\mu}E_0\cos(\omega t - \beta x)$. So

- $\vec E$ and $\vec H$ have the **same phase**,
- they are **square** to each other, and both are square to the direction of travel. $\vec E\times\vec H$ points along the way,
- their ratio is fixed:

```formula
$$\eta = \frac EH = \sqrt{\frac\mu\varepsilon}$$
$$\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 120\pi \approx 377\ \Omega$$
$$\beta = \frac{2\pi}{\lambda} = \omega\sqrt{\mu\varepsilon}, \qquad v = f\lambda$$
```

$\eta$ is the **intrinsic impedance**: volts per metre over amperes per metre gives ohms.

```example Worked example 1: the partner field
A plane wave in air has a peak $E$ of 377 V/m. Find the peak $H$ and the average power through each m².
:::given $\given{E_0 = 377\ \text{V/m}}$
:::find $H_0$, $P_{avg}$
:::idea In a wave $E$ and $H$ always go together, in the ratio 377 Ω.
:::step $H_0$.
$377/377 = 1$ A/m
:::step The average of $\cos^2$ is one half.
$\tfrac12\times377\times1$
:::answer $\ans{H_0 = 1\ \text{A/m},\ P_{avg} = 188.5\ \text{W/m}^2}$
:::more **Two sisters who always go out together, one 377 times taller.**

**Wrong turns**
- H = 377 · 377.
- P = 377 W/m²: the peak value; average is half.
- With E_rms given: P = E²/377 without ½.

**Three equal forms:** ½EH = E²/(2η) = ½ηH² = 188.5 ✓.

**What is 377?** √(µ₀/ε₀) = 120π.

**Compare sunshine:** 1000 W/m²: E peak = √(2 · 377 · 1000) = 868 V/m. A mobile tower's limit in India is far below: about 1 W/m² or less: around 20 V/m.

**In glass (ε_r = 4):** η = 188.5 Ω: the same E would have double H.

**Direction:** E × H = way of travel: E along x, H along y → z. Often asked with signs: wave along +z, E along y: H along −x.

**Power through a tilted window:** × cos.

**Both equally strong:** ½ε₀E² = ½µ₀H²: the energy is shared half and half ✓.
:::remember **E/H = 377 Ω in air.**
```

```example Worked example 2: read the wave
$\vec E = 50\cos(6\pi\times10^8t - 4\pi x)\,\vec a_y$ V/m in a material with $\mu_r = 1$. Find the frequency, the wavelength and $\varepsilon_r$.
:::given $\given{\omega = 6\pi\times10^8},\ \given{\beta = 4\pi}$
:::find $f$, $\lambda$, $\varepsilon_r$
:::idea The number at $t$ is ω, the number at $x$ is β. All else follows.
:::step Frequency and wavelength.
$f = 300$ MHz, $\lambda = 2\pi/4\pi = 0.5$ m
:::step Speed.
$v = f\lambda = 1.5\times10^8$ m/s
:::step Compare with $c$.
$\sqrt{\varepsilon_r} = 3/1.5 = 2$
:::answer $\ans{f = 300\ \text{MHz},\ \lambda = 0.5\ \text{m},\ \varepsilon_r = 4}$
:::more **A person's walk tells the ground:** half speed means heavy soil.

**Wrong turns**
- f = 6π × 10⁸: ω and f mixed.
- ε_r = 2: root not squared.
- λ = 1 m: value in air.
- 377 Ω used for H: η = 377/2 = 188.5: H = 0.265 A/m.

**Second way in one line:** √ε_r = βc/ω = 4π · 3 × 10⁸/(6π × 10⁸) = 2 ✓.

**Which way?** (ωt − βx): +x; (ωt + βx): −x. H then along +z (y × z = x ✓).

**What changes when it goes from air into this?** Frequency never; speed and wavelength half.

**Power:** 50²/(2 · 188.5) = 6.6 W/m².

**If µ_r is not 1:** β gives the product µ_rε_r = 4; the ratio E/H gives the quotient: two measurements for two unknowns: the harder GATE type.

**Where?** Coaxial cable with polyethylene: v = 0.66c: 5 ns per metre.
:::remember **$v = \omega/\beta$. Minus sign: the wave goes to $+x$.**
```

## Power flow: the Poynting vector

How much energy does the wave carry? In each m³ there are $\frac12\varepsilon E^2$ and $\frac12\mu H^2$. With $E/H = \sqrt{\mu/\varepsilon}$ the two are **equal**, together $\varepsilon E^2$. It moves with the speed $v$. So through each m² pass $\varepsilon E^2v = E\times E\sqrt{\varepsilon/\mu} = EH$ watts.

```formula
$$\vec P = \vec E\times\vec H\ \ (\text{W/m}^2), \qquad P_{avg} = \frac{E_0^2}{2\eta}$$
```

It points where the energy goes. A surprise: even in a simple DC circuit the energy travels in the space **round** the wires, not inside them. The wire only leads it.

## Waves in conductors: skin effect
<!-- gate: skip -->

Let a wave meet metal. It drives currents, the currents make heat, and so the wave dies away quickly. In a good conductor $\vec J = \sigma\vec E$ is far larger than the displacement current, and the law becomes $\dfrac{\partial^2E}{\partial x^2} = j\omega\mu\sigma E$. The solution is $e^{-\gamma x}$ with $\gamma = \sqrt{j\omega\mu\sigma} = (1 + j)\sqrt{\pi f\mu\sigma}$, because $\sqrt j = \dfrac{1 + j}{\sqrt2}$. The real part makes it die away. After the depth $\delta$ it is down to $1/e = 37$ %:

```formula
$$\delta = \frac{1}{\sqrt{\pi f\mu\sigma}}$$
```

![The current crowds under the skin; at the depth δ it has fallen to 37 %](fig:em4-skin)

**In plain words.** In a wire with AC, the flux that lies inside the wire goes round the middle more than round the skin. So the middle has more inductance and gets less current. The current moves outwards. The useful area is smaller, and the AC resistance is larger than the DC resistance.

```remember
- δ gets smaller with frequency, with μ and with σ.
- Copper: 9.3 mm at 50 Hz, 66 µm at 1 MHz. Iron: much less, because of $\mu_r$.
- This is why busbars are flat or hollow, why lines are stranded with steel in the middle, and why a thin metal sheet stops radio waves.
```

```example Worked example 3: skin depth of copper
Find δ for copper at 50 Hz, with $\sigma = 5.8\times10^7$ S/m.
:::given $\given{f = 50\ \text{Hz}},\ \given{\sigma = 5.8\times10^7},\ \mu = \mu_0$
:::find $\delta$
:::idea Put in, then the root.
:::step The product.
$\pi\times50\times4\pi\times10^{-7}\times5.8\times10^7 = 11450$
:::step One over the root.
$1/107$
:::answer $\ans{\delta = 9.3\ \text{mm}}$
:::more **The crowd at the edge of the road:** at high frequency everybody walks on the outer strip.

**Wrong turns**
- δ = 9.3 cm or µm: check: 1/107 m = 9.3 mm.
- ω instead of πf: 6.6 mm. (With ω the form is √(2/ωµσ).)
- Root forgotten.

**A number to keep:** copper: 66/√f in mm with f in Hz: 50 Hz: 9.3 ✓; 10 kHz: 0.66; 1 MHz: 0.066 mm.

**After one δ** 37% is left, after five less than 1%.

**Meaning at 50 Hz**
- Wires thinner than about 18 mm: hardly any skin effect.
- Bars of a generator (several cm): must be divided and twisted (Roebel bar).
- Large conductors: hollow or steel core: aluminium outside carries the current: ACSR loses nothing.

**Steel:** µ_r = 1000 makes δ under 1 mm: tank walls shield, and heat up.

**Deep-bar motor:** uses it: high rotor resistance at start, low when running ✓ machines.

**Aluminium:** σ 0.61 of copper: δ = 11.9 mm.
:::remember **δ goes with $1/\sqrt f$: 100 times the frequency, one tenth of the depth.**
```

## A wave that meets a wall
<!-- gate: skip -->

A sea wave runs at a slant against a harbour wall. Look only at the wall: where is the crest now, and where the next one? The distance **along the wall** is longer than the true distance between the crests, because you measure at a slant.

![Along the wall the crests are further apart than along the ray](fig:em4-wall)

If the angle between the ray and the normal of the wall is $\theta$, then $\lambda_{wall} = \dfrac{\lambda}{\sin\theta}$. It is always **larger** than λ. APSC asked this.

## The reason behind each result

```remember
- **Wave:** each field makes the other.
- **$c$ from $\mu_0$ and $\varepsilon_0$:** the shape $f(x - vt)$ fits only for $v = 1/\sqrt{\mu\varepsilon}$.
- **377 Ω:** $\sqrt{\mu_0/\varepsilon_0}$.
- **Poynting:** energy in 1 m³ times its speed.
- **Skin effect:** the wave spends itself as heat.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- $c = 1/\sqrt{\mu_0\varepsilon_0} = 3\times10^8$ m/s; $\eta_0 = 377\ \Omega$.
- $\mathbf E \perp \mathbf H \perp$ direction of travel; same phase.
- Skin depth falls with frequency.
- Wavelength along a wall is larger than the wavelength in space.
```

### What GATE asks

```remember
- Waves are not in the GATE EE syllabus as a topic. Skin effect and the speed $1/\sqrt{\mu\varepsilon}$ come in Power Systems.
```

```watchout
- $\eta_0 = 120\pi$ Ω, not $120\pi^2$.
- Average power: do not forget the one half.
```

**Typical GATE-style question:** The intrinsic impedance of free space is about (A) 50 Ω (B) 75 Ω (C) 377 Ω (D) 600 Ω. Answer: (C)
