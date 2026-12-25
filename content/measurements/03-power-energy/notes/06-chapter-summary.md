## The whole chapter on one page

### Formulas

```formula
- Wattmeter reads $VI\cos\phi$ = (PC voltage)(CC current)(cos of the angle between them).
- Connection error: PC on supply side $+I^2R_{CC}$; PC on load side $+V^2/R_{PC}$.
- PC inductance error $\approx \tan\phi\tan\beta$ (high for lagging, low for leading).
- LPF wattmeter: multiplying factor $= V \times I \times \text{rated pf} \div \text{divisions}$.
- Two wattmeters: $W_{1,2} = V_LI_L\cos(30° \mp \phi)$; $P = W_1 + W_2$; $\tan\phi = \sqrt3\,\dfrac{W_1 - W_2}{W_1 + W_2}$; $Q = \sqrt3(W_1 - W_2)$.
- One wattmeter, CC in R and PC across Y-B: $V_LI_L\sin\phi$.
- Energy meter: rev $= K \times \text{kW} \times \text{h}$; kW = (turns per hour) ÷ $K$.
- Three voltmeters: $P = (V_1^2 - V_2^2 - V_3^2)/2R$.
```

### One-line facts

```remember
- Wattmeter: CC fixed, series, thick; PC moving, across the load, **highly resistive**. Reads **average active power**, ac and dc.
- High load impedance: PC on the **supply** side. Low load impedance: PC on the **load** side.
- Low pf: large error, because the PC's voltage and current are not in phase.
- Compensating coil: cancels the **pressure-coil** current. **Phantom loading**: very little power used in calibration.
- Down-scale reading: change the **potential coil** connection (JE PHE 2025 key).
- $n$ wires: $n - 1$ wattmeters. 3-wire: 2. 4-wire unbalanced: 3.
- pf 1: equal. pf 0.866: 2 : 1. pf 0.5: one zero. pf 0: equal and opposite.
- Energy meter: induction, **ac only**, integrating. Push ∝ power, brake ∝ speed. **Creeping**: two holes in the disc. Lag: shading band. Full load: brake magnet.
- Power factor meter: two crossed coils (R and L), **no spring**, $\theta = \phi$.
```

### Traps

```watchout
- A reversed wattmeter's reading is **subtracted**.
- $\tan\phi$ has a $\sqrt3$ in front.
- Seconds to hours: use turns per hour.
- "Of true value" and "of full scale" give different bands.
```
