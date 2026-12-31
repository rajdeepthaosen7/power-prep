## The whole chapter on one page

The chapter tells one story in three parts. **Lessons 1 to 3** are about making flux: a current in a coil gives an MMF, the MMF drives flux round a magnetic circuit against its reluctance, and iron makes this easy until it saturates. **Lessons 4 and 5** are about what flux does: a changing flux induces an EMF, and a field acting on a current gives a force. **Lessons 6 to 9** put it together as the transformer: one alternating flux, two windings, the same volts per turn, and the losses in the iron.

![The chain of ideas in this chapter](fig:em1-summary-chain)

### Formulas

| What | Formula |
|---|---|
| Flux density | $B = \Phi/A$ (T = Wb/m²) |
| Magnetising force | $H = NI/l$ (A/m), from Ampere's law $\oint H\,dl = I_{enclosed}$ |
| Permeability | $B = \mu_0\mu_r H$, $\mu_0 = 4\pi\times10^{-7}$ H/m; susceptibility $\chi = \mu_r - 1$ |
| MMF | $F = NI$ (AT) |
| Reluctance | $S = l/(\mu_0\mu_r A)$ (AT/Wb); $\Phi = F/S$; series: $S = S_1 + S_2 + \dots$ |
| Iron + air gap | "air length" $= l_g + l_i/\mu_r$; ideal iron: $NI = B l_g/\mu_0$ |
| Faraday + Lenz | $e = -N\,d\Phi/dt = -d\lambda/dt$; flux linkage $\lambda = N\Phi$ |
| Moving conductor | $e = Blv\sin\theta$; rotating coil $E_m = NBA\omega$ |
| Self-inductance | $L = N\Phi/I = N^2/S = \mu_0\mu_r N^2A/l$; $e = L\,di/dt$; energy $\tfrac12LI^2$ |
| Mutual inductance | $M = N_1N_2/S$; $k = M/\sqrt{L_1L_2}$ |
| Force on conductor | $F = BIl\sin\theta$; torque on coil $NBIA$ |
| Energy density | $\tfrac12 BH = B^2/(2\mu)$ J/m³; pull across a gap $B^2A/(2\mu_0)$ (AC average: half) |
| Force from co-energy | $F = \partial W'/\partial x$ at constant $i$; linear: $\tfrac12 i^2\,dL/dx$ |
| EMF equation | $E = 4.44fN\Phi_m = 4.44fNB_mA$ (rms); average EMF $4fN\Phi_m$; form factor 1.11 |
| Flux from the supply | $\Phi_m \approx V/(4.44fN)$, $B_m \propto V/f$ |
| Hysteresis loss | loop area per cycle ($\oint H\,dB$ J/m³); $P_h = \eta B_m^{1.6} f V$ |
| Eddy loss | $P_e = K_e B_m^2 f^2 t^2 V$ with $K_e = \pi^2/(6\rho)$; $P_e \propto V^2$ (not $f$) |
| Separation | at constant V/f: $P_i/f = A + Bf$ |
| Ideal transformer | $V_1/V_2 = N_1/N_2 = a$; $I_1/I_2 = 1/a$; $Z' = a^2Z$ |
| Rated-load impedance | $V^2/S$ |

### How the core losses move

Nearly every loss question is answered by two lines: $B_m$ is proportional to $V/f$, and the two loss formulas. The table below is those two lines worked out once and for all.

![How Bm, hysteresis loss and eddy loss change with V and f](fig:em1-summary-losses)

### One-line facts that are asked again and again

- Iron, nickel, cobalt are ferromagnetic. Diamagnetic: $\chi$ small and negative (copper, bismuth). Paramagnetic: $\chi$ small and positive (aluminium). Free space: $\mu_r = 1$.
- Iron is magnetic because of **domains**; magnetising only lines them up, and saturation is when all are lined up.
- Above the **Curie temperature** a ferromagnet becomes **paramagnetic** (iron about 770 °C).
- On the hysteresis loop, $B_r$ (retentivity) is where it cuts the B-axis and $H_c$ (coercivity) where it cuts the H-axis.
- **Soft** material: narrow loop, low coercivity, high permeability: cores. **Hard** material: broad loop, high coercivity, high retentivity, high Curie temperature: permanent magnets.
- Transformer core needs: high permeability, low hysteresis and low eddy losses (silicon steel / CRGO, thin laminations).
- **Ferrites** have very high resistivity: cores at high frequency (low eddy loss).
- **Magnetostriction** (small change of size on magnetising) causes transformer **hum** at twice supply frequency; reduce by lower flux density and tight clamping.
- KCL-type law holds for magnetic circuits (fluxes at a junction); no magnetic insulator, so leakage flux always exists.
- A short air gap can need more MMF than a long iron path; in a gapped core most stored energy is in the gap.
- Inductance goes as $N^2$; with no leakage $M = \sqrt{L_1 L_2}$ ($k = 1$).
- Energy = co-energy for a linear (constant-permeability) circuit; co-energy > energy when the iron saturates.
- Torque in a machine depends on stator field, rotor field and the angle between them.
- Transformer: static, mutual induction, same frequency; does not work on DC (primary burns out).
- Oil in a transformer: insulation and cooling. LV winding next to the core.
- Core type: windings surround the core. Shell type: core surrounds the windings (less leakage).
- Staggered joints: no continuous air gap, more strength. Stepped core: less copper, less copper loss.
- Laminations reduce **eddy** loss (loss ∝ thickness²); silicon raises resistivity and narrows the loop.
- Hysteresis loss ∝ $f$, eddy loss ∝ $f^2$ (at constant $B_m$). Eddy loss ∝ $V^2$ whatever the frequency.
- Core loss is a constant loss: the core flux is almost the same at all loads.
- Magnetising current of an iron core is peaky, rich in **3rd harmonic**; of an air core, sinusoidal.
- Least inrush when switched on at the **peak** of voltage; worst at a voltage zero (flux up to about $2\Phi_m$).
- Ideal transformer: zero winding resistance, no leakage, infinite permeability (no magnetising current), no core loss, linear.

### One problem through the whole chapter

```example A choke designed from start to finish
A choke for $\given{230\ \text{V}}$, $\given{50\ \text{Hz}}$ is wound on a core of net area $\given{25\ \text{cm}^2}$ with an air gap of $\given{0.8\ \text{mm}}$. Treat the iron as ideal and ignore resistance and fringing. The peak flux density is to be $\given{1.0\ \text{T}}$. Find the turns, the current, the inductance and the average pull across the gap.
:::given $V = 230\ \text{V}$, $f = 50\ \text{Hz}$, $A = 25\ \text{cm}^2$, $l_g = 0.8\ \text{mm}$, $B_m = 1.0\ \text{T}$, ideal iron
:::find $N$, rms current $I$, $L$, average pull $F$
:::idea The whole chapter in one device: flux from B, turns from the voltage, ampere-turns from the gap, then current, L and pull.
:::step Peak flux. $\fx{\Phi_m = B_m A}$
$A = 25 \times 10^{-4}\ \text{m}^2$
$\Phi_m = 1.0 \times 25 \times 10^{-4} = 2.5 \times 10^{-3}\ \text{Wb}$
:::step Turns from the EMF equation (lesson 7). $\fx{N = V \div (4.44 f \Phi_m)}$
$4.44 \times 50 = 222$
$222 \times 2.5 \times 10^{-3} = 0.555\ \text{V per turn}$
$N = 230 \div 0.555 = 414$
:::step Peak MMF: only the gap needs it (lesson 2). $\fx{F_m = B_m l_g \div \mu_0}$
$F_m = 1.0 \times 0.8 \times 10^{-3} \div (12.566 \times 10^{-7})$
$= (0.8 \div 12.566) \times 10^{4} = 637\ \text{AT}$
:::step Peak and rms current.
$I_m = 637 \div 414 = 1.54\ \text{A}$
$I = 1.54 \div 1.414 = 1.09\ \text{A}$
:::step Inductance (lesson 4). $\fx{L = N\Phi_m \div I_m}$
$414 \times 2.5 \times 10^{-3} = 1.035\ \text{Wb-turn}$
$L = 1.035 \div 1.54 = 0.673\ \text{H}$
:::step Average pull with AC (lesson 5). $\fx{F = B_m^2 A \div (4\mu_0)}$
$4\mu_0 = 50.27 \times 10^{-7}$
$F = 1.0 \times 25 \times 10^{-4} \div (50.27 \times 10^{-7}) = 497\ \text{N}$
:::answer $\ans{N \approx 414,\ I \approx 1.09\ \text{A},\ L \approx 0.67\ \text{H},\ F \approx 500\ \text{N}}$
**Sense check:** the reactance is $2\pi \times 50 \times 0.673 \approx 211\ \Omega$, and $230 \div 211 \approx 1.09$ A, the same current found from the ampere-turns. ✓
:::more **What decides what?**
- voltage, frequency and area → turns
- gap and B → ampere-turns → current
- so a **larger gap** gives more current, not less flux

**Wrong turns**
- Thinking that a larger gap weakens the flux: that is so on DC (current fixed). On AC the voltage fixes the flux, and the current follows.
- Leaving out √2 between peak and rms.

**Short check through energy:** peak energy in the gap: $\dfrac{B^2}{2\mu_0}\times$ volume $= 3.98\times10^5\times2\times10^{-6} = 0.80$ J; $\frac12LI_m^2 = \frac12\times0.673\times1.54^2 = 0.80$ ✓. Both ways of thinking agree.

**Change one thing:** 0.4 mm gap: half the current, twice the inductance, the same flux and the same pull. So with the gap one tunes a choke: tube-light makers did it with a strip of paper.
:::remember **Voltage fixes the flux; the gap fixes the current.**
```

### Traps

- cm² → m²: × $10^{-4}$ (not $10^{-2}$); mm² → m²: × $10^{-6}$.
- 4.44 gives **rms** EMF from **peak** flux.
- Lower frequency at the same voltage **raises** the flux density (and the magnetising current).
- Capacitance referred across a transformer is **divided** by $a^2$, not multiplied.
- Check V/f is constant before separating hysteresis and eddy losses.
- A flux **reversal** is a change of $2\Phi$; hum is at **2f**; in a shell-type core take the MMF of **one** outer path.
- B-H loop area is per m³ (× volume × f); Φ-MMF loop area is for the whole core (× f only).

## How the exam asks it

```remember
Most one-mark questions in this chapter are a single fact from the list above; most numericals are one of: reluctance and MMF with an air gap, $E = 4.44fN\Phi_m$, a loss scaled by V and f, or an impedance referred by $a^2$.
```

**Typical GATE-style question:** *"A transformer is fed at the same voltage but a lower frequency. Its eddy current loss…"* **Stays the same** ($P_e \propto V^2$).
