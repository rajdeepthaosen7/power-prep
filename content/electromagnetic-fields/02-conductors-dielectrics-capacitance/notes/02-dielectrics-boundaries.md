## The idea: charges that can only lean

In an insulator no electron can run. But the electron cloud of each atom can still **lean**. Put the material in a field: the cloud shifts a little one way, the nucleus a little the other way. Each atom becomes a tiny pair of $+$ and $-$, a **dipole**. In water the molecules are dipoles already, and the field only turns them into line.

Such a material is called a **dielectric**. The lean is very small, less than the size of an atom. But there are so many atoms that the effect is large, and it explains the whole lesson: why a slab raises the capacitance, why the field bends at a border, and why an air bubble can kill a cable.

## Dielectrics and polarisation

### What the lean does

Look at the slab between two charged plates. Inside it, the $+$ end of each dipole sits next to the $-$ end of its neighbour. They cancel. But at the two faces there is no neighbour. So one face is left with a thin layer of $-$ and the other with a thin layer of $+$. These are **bound charges**: they are real, but they cannot leave.

The bound layer has the opposite sign to the plate next to it. So it hides a part of the plate's charge, and the field inside the slab becomes **weaker**.

![Inside, neighbours cancel. At the faces a bound layer is left, and it weakens the field](fig:em2-dipoles)

Compare with a metal: there the charges run until the field is **zero**. Here they only lean, so the field falls but does not vanish. The number that says how many times weaker it gets is $\varepsilon_r$, the **relative permittivity**. For air it is 1, paper and oil about 2 to 4, glass 5 to 10, water 80.

### Why D = ε₀E + P

Let the plates carry a free charge $\rho_s$ on each square metre. Let the bound layer be $P$ on each square metre. (The dipole moment per unit volume and the bound charge per unit area are the same number: a block of area $S$ and length $\ell$ has charge $PS$ at its ends, moment $PS\ell$, volume $S\ell$.)

Gauss with **all** the charge gives the field: $\varepsilon_0E = \rho_s - P$. Move $P$ over:

$$\rho_s = \varepsilon_0E + P$$

The right side is what we call $D$. So $D$ is simply the field made by the **free** charge alone, the charge that we put there ourselves. That is why it is so useful: we never need to know the bound charge.

For most materials the lean grows with the field, $P = \varepsilon_0\chi_eE$. Then $D = \varepsilon_0(1 + \chi_e)E$, and the bracket is $\varepsilon_r$.

```formula
$$\vec D = \varepsilon_0\vec E + \vec P = \varepsilon_0\varepsilon_r\vec E$$
$$\vec P = \varepsilon_0\chi_e\vec E, \qquad \varepsilon_r = 1 + \chi_e$$
- Gauss's law needs only the free charge: $\nabla\cdot\vec D = \rho_v$.
- Bound charge: on a face $\rho_{sb} = \vec P\cdot\vec a_n$; inside $\rho_{vb} = -\nabla\cdot\vec P$.
- $P = \left(1 - \dfrac{1}{\varepsilon_r}\right)D$
```

$\chi_e$ is the **susceptibility**: how easily the material leans. It is never negative, because a cloud always leans the way it is pushed. So $\varepsilon_r$ is never below 1 in statics.

```example Worked example 1: free charge and bound charge
A slab with $\varepsilon_r = 5$ fills the gap between plates that carry 10 µC/m². Find $D$, $E$, $P$ and the bound charge.
:::given $\given{\rho_s = 10\ \mu\text{C/m}^2},\ \given{\varepsilon_r = 5}$
:::find $D, E, P$
:::idea $D$ sees only the free charge, so begin with it.
:::step $D$ equals the free charge on the plate.
$D = 10$ µC/m²
:::step Divide by $\varepsilon$.
$E = 10\times10^{-6}/(5\times8.85\times10^{-12}) = 2.26\times10^5$ V/m
:::step The bound part.
$P = (1 - 1/5)\times10 = 8$ µC/m²
:::answer $\ans{D = 10,\ P = 8\ \mu\text{C/m}^2,\ E = 226\ \text{kV/m}}$. The bound layer is 8 µC/m².
:::more **Ten soldiers attack, eight are held back by the enemy's guards:** two get through.

**Wrong turns**
- $D = \dfrac{10}{5}$: D does not know the material.
- $E = \dfrac{10\mu}{\varepsilon_0} = 1130$ kV/m: without the slab.
- $P = \varepsilon_rE$.

**The three letters**

| | made by | unit |
|---|---|---|
| D | free charge | C/m² |
| P | bound charge | C/m² |
| ε₀E | all charge | C/m² |

$D = \varepsilon_0E + P$: 10 = 2 + 8 ✓.

**Susceptibility:** χ = 4: $P = \varepsilon_0\chi E$ ✓.

**If a battery holds the voltage** instead of the charge: E stays, D grows 5 times, P = 4 parts. So first ask: what is fixed, charge or voltage?

**What are the bound charges?** Molecules that turn or stretch: at the surface one row of ends stays over. In water (ε_r = 80) nearly 99% are hidden: that is why salt falls apart in it.
:::remember **Of 10 parts, 8 are hidden by the bound layer. Only 2 make the field, one fifth.** That is what $\varepsilon_r = 5$ means.
```

### Dielectric strength: when the lean becomes a break

Pull harder and harder. At some field an electron is torn off. It is thrown forward, hits other atoms and frees more electrons, and they free still more. This **avalanche** makes a conducting path, and the insulator has failed. In air you see it as a spark. In a solid the path stays burnt for ever.

```definition
- **Dielectric strength:** the largest field that a material can stand without breaking down. Air: about 3 MV/m (3 kV/mm, 30 kV/cm).
```

It is not a fixed number like $\varepsilon_r$. It becomes lower with **moisture**, with heat, with impurities and air bubbles, with higher frequency and with a longer time under voltage. A thick sheet stands more volts, but fewer volts **per mm** than a thin one, because it has more weak spots and loses its heat less easily.

### Dielectric loss and tan δ

In AC the dipoles must turn back and forth 100 times a second at 50 Hz. They rub against their neighbours, and a few charges leak through. Both give heat. So a real capacitor is not perfect: besides the charging current $I_C$, which leads the voltage by 90°, it takes a small current $I_R$ in phase with the voltage.

The total current then leads by a little less than 90°. The missing angle is $\delta$, the **loss angle**.

![The total current leads by 90° − δ, because a small part is in phase with V](fig:em2-tan-delta)

Read it from the picture: $\tan\delta = I_R/I_C$. For $C$ parallel to $R$: $I_R = V/R$ and $I_C = V\omega C$. The heat is $VI_R = V\cdot I_C\tan\delta$. So

```formula
$$\tan\delta = \frac{I_R}{I_C} = \frac{1}{\omega CR}\quad\text{(parallel)}$$
$$\tan\delta = \omega CR_s\quad\text{(series)}$$
$$\text{Loss: } P = \frac{V^2}{R} = V^2\omega C\tan\delta$$
```

In the series model the same current flows in both, so the voltages are compared: $\tan\delta = IR_s/(I/\omega C) = \omega CR_s$. A good capacitor has a **large** parallel $R$ or a **small** series $R_s$. Both make $\tan\delta$ small.

```example Worked example 2: loss in a high-voltage capacitor (GATE 2010 idea)
At 5 kV, 50 Hz a lossy capacitor behaves like 0.102 µF in parallel with 1.25 MΩ. Find the power loss and $\tan\delta$.
:::given $\given{V = 5000\ \text{V}},\ \given{C = 0.102\ \mu\text{F}},\ \given{R = 1.25\ \text{M}\Omega},\ \omega = 314.16$
:::find $P$, $\tan\delta$
:::idea Only the resistor takes power. $\tan\delta$ compares its current with the capacitor's current.
:::step Power in the resistor.
$P = 5000^2/(1.25\times10^6) = 20$ W
:::step $\omega CR$.
$314.16\times0.102\times10^{-6}\times1.25\times10^6 = 40.06$
:::step Turn it over.
$\tan\delta = 1/40.06 = 0.025$
:::answer $\ans{P = 20\ \text{W},\quad \tan\delta = 0.025}$
:::more **A nearly ideal store with a small leak.**

**Wrong turns**
- tan δ = ωCR = 40: this belongs to a series circuit (with the series R): parallel: turned over.
- P = V²ωC = 801: that is the reactive power in VAr: × 0.025 = 20 ✓: a check.
- cos δ as power factor: it is sin δ ≈ 0.025.

**Currents:** 160 mA capacitive, 4 mA through R: ratio 0.025 ✓.

**Series picture:** $r = \dfrac{\tan\delta}{\omega C} = 780$ Ω: the same loss: $0.16^2\times780 = 20$ ✓.

**σ of the material:** $\tan\delta = \dfrac{\sigma}{\omega\varepsilon}$: loss density $\sigma E^2$: this is how microwave ovens cook.

**At double frequency:** if R stays: tan δ halves, power the same. In real insulation tan δ is about constant: then power doubles. Read what is given.

**Good or bad?** 0.025 is poor for a high-voltage capacitor (good film: 0.0002): 20 W would heat it up.
:::remember **Parallel: tan δ = 1/(ωCR). The loss is V²/R.**
```

## Good insulating materials

Every wish in the list has a simple reason.

| We want | Because |
|---|---|
| high dielectric strength | it must not spark |
| high resistance | little leakage |
| high thermal conductivity | the heat of the loss must get out |
| low $\tan\delta$ | little heat is made |
| strength, no brittleness | it must also hold the conductor |
| no water absorbed | water conducts and has a high loss |
| low $\varepsilon_r$ in cables and lines | less capacitance, less charging current |

```remember
- **Moisture** gets in: resistance and strength **fall**, dielectric loss **rises**.
- **High $\varepsilon_r$ is not wanted** in cable and line insulation. In a **capacitor** it is wanted.
- Good dielectrics: mica, glass, porcelain, paper in oil, XLPE, SF₆ gas, vacuum.
```

## Boundary conditions between two dielectrics

A field line comes out of oil and enters glass. Does it go straight on? No. One part of the field stays the same, and the other part changes. Two small tests at the border tell us which.

![A thin loop tests the part along the border; a flat pillbox tests the part across it](fig:em2-boundary)

**Test 1: a thin loop across the border.** The static field gives no net work round a closed loop. Make the two short sides vanishingly small. Then only the two long sides count, one in each material: $E_{1t}\ell - E_{2t}\ell = 0$. So

$$E_{1t} = E_{2t}$$

**Test 2: a flat pillbox across the border.** What comes out minus what goes in is the free charge inside. Make the box very flat. Then only the two lids count: $D_{1n}S - D_{2n}S = \rho_sS$. On a normal border there is no **free** charge, so

$$D_{1n} = D_{2n}\quad\Rightarrow\quad \varepsilon_1E_{1n} = \varepsilon_2E_{2n}$$

**In plain words:** along the border $E$ goes on as if nothing were there. Across the border $E$ is weaker in the material that leans more, because of the bound layer.

```formula
$$E_{1t} = E_{2t}, \qquad D_{1n} - D_{2n} = \rho_s$$
With no free charge: $D_{1n} = D_{2n}$.
$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$$
$\theta$ is measured from the normal.
```

**Where the law of bending comes from.** From the normal, $\tan\theta = E_t/E_n$. $E_t$ is the same on both sides. So $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{E_{2n}}{E_{1n}} = \dfrac{\varepsilon_1}{\varepsilon_2}$. In the material with larger $\varepsilon$, $E_n$ is smaller, so the line lies **flatter**, away from the normal.

![Field lines lean away from the normal in the material with the larger permittivity](fig:em2-refraction)

```example Worked example 3: field across a border (GATE 2015)
The plane $y = 0$ divides region 1 ($y < 0$, $\varepsilon_r = 2$) from region 2 ($y > 0$, $\varepsilon_r = 5$). In region 1 $\vec E_1 = 3\vec a_x + 4\vec a_y + 2\vec a_z$. Find $\vec E_2$.
:::given $\given{\varepsilon_{r1} = 2},\ \given{\varepsilon_{r2} = 5},\ \given{\vec E_1 = 3\vec a_x + 4\vec a_y + 2\vec a_z}$
:::find $\vec E_2$
:::idea First ask: which direction goes across the border? The border is $y = 0$, so it is $y$. Only that part changes.
:::step The parts along the border stay.
$E_{2x} = 3$, $E_{2z} = 2$
:::step The part across: $D$ stays.
$2\times4 = 5\times E_{2y}$, so $E_{2y} = 1.6$
:::answer $\ans{\vec E_2 = 3\vec a_x + 1.6\vec a_y + 2\vec a_z}$
:::more **Crossing from a road onto sand:** what runs along the border stays as it is, what goes across is changed.

**Wrong turns**
- z taken as the direction across, by habit: the border is y = 0.
- 4 × 5/2 = 10: ratio turned round: the **larger** ε gets the smaller field.
- All parts × 2/5.

**D₂:** $5\varepsilon_0(3, 1.6, 2) = \varepsilon_0(15, 8, 10)$; D₁ = ε₀(6, 8, 4): y the same ✓, the others not: a complete check.

**Angles from the normal:** 1: $\tan\theta = \dfrac{\sqrt{13}}{4}$: 42°; 2: $\dfrac{\sqrt{13}}{1.6}$: 66°: tan ratio 2.5 = 5/2 ✓.

**If the border is slanted** (say x + y = 0): find the unit normal, take the part along it by a dot product, the rest is tangential.

**Magnetic twin:** B across, H along stay: with µ instead of ε: the same three lines of work.

**Energy density:** $\frac12\varepsilon E^2$: 1: 29ε₀; 2: 38.9ε₀: it jumps: allowed.
:::remember **Along: E same. Across: D same. Find the direction across first.**
```

```example Worked example 4: how much does a line bend?
A field line in oil-soaked paper ($\varepsilon_r = 3$) meets an air gap at 60° from the normal. At what angle does it go on in the air?
:::given $\given{\varepsilon_{r1} = 3},\ \given{\theta_1 = 60^\circ},\ \varepsilon_{r2} = 1$
:::find $\theta_2$
:::idea Air leans less, so the field across is stronger there. The line must come closer to the normal.
:::step The law of bending.
$\tan\theta_2 = \tan60^\circ\times1/3 = 0.577$
:::step Take the angle.
$\theta_2 = 30^\circ$
:::answer $\ans{\theta_2 = 30^\circ}$
:::more **Light in water bends, field lines too, but by another law:** tan instead of sin.

**Wrong turns**
- tan 60° × 3: 79°: away from the normal.
- sin used: 16.8°.
- 60° measured from the **surface**: then 30° from the normal: 10.9°.

**Check the direction:** across, E grows 3 times in the air; along, it stays: so the arrow becomes steeper ✓.

**Size of the field in the air:** with E₁ = 10: along 8.66, across 5 → 15: total 17.3: 1.73 times. So small gaps are dangerous even at a slant.

**No total reflection:** for every angle there is a solution, unlike light.

**Metal as the limit** ($\varepsilon \to \infty$): in the air θ = 0: lines stand square on the surface ✓.

**Friendly pairs:** tan 60°/tan 30° = 3; tan 45° = 1, tan 63.4° = 2: these are the ones used.

**Iron and air:** µ_r = 1000: field lines leave the iron practically at right angles: the pole pictures of machines.
:::remember **Into smaller ε: towards the normal. Check the direction before you trust the number.**
```

```example Worked example 5: with free charge on the border
The border $z = 0$ carries 6 nC/m² of free charge. Below it ($\varepsilon_r = 4$) $\vec D_2 = 2\vec a_x + 10\vec a_z$ nC/m². Above it is air. Find $\vec D_1$ in the air.
:::given $\given{\rho_s = 6\ \text{nC/m}^2},\ \given{\vec D_2 = 2\vec a_x + 10\vec a_z},\ \varepsilon_{r2} = 4$
:::find $\vec D_1$
:::idea Across the border $D$ jumps by the free charge. Along the border it is $E$, not $D$, that stays.
:::step Across: lines from below plus new lines from the charge.
$D_{1z} = 10 + 6 = 16$
:::step Along: $E$ is the same, so $D/\varepsilon$ is the same.
$D_{1x} = 2\times1/4 = 0.5$
:::answer $\ans{\vec D_1 = 0.5\vec a_x + 16\vec a_z\ \text{nC/m}^2}$
:::more **A road junction where new cars join:** more leave than arrived.

**Wrong turns**
- 10 − 6 = 4: normal the wrong way: positive charge **sends out** lines, upwards too.
- $D_{1x} = 2$: D along the border is not the same: E is.
- 2 × 4 = 8.

**Check with E:** below: (0.5, 2.5)/ε₀; above: (0.5, 16)/ε₀: x equal ✓.

**A picture for the sign:** a charged sheet alone in space with 6: it sends 3 up and 3 down: above +3, below −3: jump 6 ✓. So whatever other fields exist, the jump is always the free charge.

**Metal below:** D₂ = 0: $D_{1n} = \rho_s$ ✓: the law of the conductor surface is a special case.

**Units:** nC/m² all through: no ε₀ needed until E is asked: $E_{1z} = \dfrac{16\times10^{-9}}{8.85\times10^{-12}} = 1808$ V/m.

**Magnetic twin:** surface current makes H along jump.
:::remember **The normal in $D_{1n} - D_{2n} = \rho_s$ points from 2 to 1.** New lines start on the positive charge.
```

### Why an air bubble is dangerous

Take a cable with solid insulation and a tiny flat bubble inside, lying across the field. Across a border $D$ is the same, so

$$E_{\text{air}} = \varepsilon_rE_{\text{solid}}$$

The air gets the **stronger** field, though it is the **weaker** insulator. It sparks again and again inside the solid. This is **partial discharge**, and it slowly eats the insulation. This is why cables are filled with oil or gas, or made without voids.

```example Worked example 6: a void in cable insulation
XLPE ($\varepsilon_r = 2.3$) works at 5 kV/mm. It has a thin air void across the field. Air breaks at about 3 kV/mm. Is it safe?
:::given $\given{E_{\text{solid}} = 5\ \text{kV/mm}},\ \given{\varepsilon_r = 2.3}$
:::find the field in the void
:::idea $D$ is the same in both, so the air gets $\varepsilon_r$ times the field.
:::step Multiply.
$E_{\text{air}} = 2.3\times5 = 11.5$ kV/mm
:::step Compare with what air can stand.
$11.5 > 3$
:::answer $\ans{E_{\text{air}} = 11.5\ \text{kV/mm}}$: the void will spark, though the XLPE itself is fine.
:::more **A weak link in a strong chain:** the air bubble gets more than twice the load and holds only a fraction.

**Wrong turns**
- 5/2.3: turned round.
- "Same voltage, same field": layers: same D.
- Void **along** the field (a long thin channel): there E is the same: 5: also above 3.

**Round bubble:** factor $\dfrac{3\varepsilon_r}{2\varepsilon_r + 1} = 1.23$: 6.2 kV/mm: between the two cases ✓.

**What happens then?** A small spark in every half wave: partial discharge: it eats tiny channels ("trees") into the plastic: after months or years the cable breaks down. That is why cables are tested for partial discharge before delivery (some picocoulombs), and why no bubble or moisture may enter.

**Very thin voids** hold more (Paschen): 0.1 mm of air stands about 5 kV/mm: still below 11.5.

**In old paper cables** oil filled the voids: the main idea of oil and gas pressure cables.
:::remember **In layers, the material with the smallest ε gets the largest field.**
```

```watchout
- The **normal** part of $E$ jumps; it is $D_n$ that goes on. The **tangential** part of $D$ jumps; it is $E_t$ that goes on.
- Border of a conductor: $E_t = 0$ and $D_n = \rho_s$. The metal side has no field at all.
- $\theta$ is measured from the **normal**. If the question gives the angle from the surface, take 90° minus it.
```

## The reason behind each result

```remember
- **$\varepsilon_r$:** how many times the bound layer weakens the field.
- **$D = \varepsilon_0E + P$:** Gauss with the bound layer moved to the other side. $D$ counts only free charge.
- **$\tan\delta$:** current in phase with $V$ divided by current at 90°.
- **$E_t$ same:** no work round a thin loop. **$D_n$ same:** no free charge in a flat box.
- **Lines bend:** only the part across the border changes.
- **Voids spark:** same $D$, small $\varepsilon$, large $E$.
```

## How the exam asks it

### What APSC asks
<!-- gate: skip -->

```remember
- Dielectric strength depends on thickness, temperature, moisture, frequency. Unit: kV/mm.
- Moisture: loss goes up, resistance goes down.
- Parallel model: $\tan\delta = 1/(\omega CR)$.
- Not wanted in insulation: high relative permittivity, high loss.
- $\mathbf D = \varepsilon_0\varepsilon_r\mathbf E$, $\varepsilon_r = 1 + \chi_e$.
```

### What GATE asks

```remember
- $\vec E_2$ from $\vec E_1$ across a plane border. The border may be $x = 0$, $y = 0$ or $z = 0$: find the normal first.
- $\dfrac{\tan\theta_1}{\tan\theta_2} = \dfrac{\varepsilon_1}{\varepsilon_2}$.
- Loss and $\tan\delta$ of a lossy capacitor.
- Field in each layer of a layered insulator.
```

**Typical GATE-style question:** At the boundary between two dielectrics with no free surface charge, which quantity is continuous? (A) normal E (B) tangential D (C) normal D (D) all of E. Answer: (C)
