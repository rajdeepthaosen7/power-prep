## The whole chapter on one page

### Formulas

```formula
- Error $= A_m - A_t$; correction $= A_t - A_m$.
- Limiting error $= \pm\%\text{FS} \times \text{full scale}$ (fixed in units); % of reading $=$ that $\div$ reading.
- Sum/difference: add errors in units. Product/quotient: add % errors. $x^n$: $n \times$ % error.
- Standard deviation $\sigma = \sqrt{\sum d^2/(n - 1)}$; probable error $0.6745\sigma$; independent errors add as squares.
- Spring control $T_c = k\theta$; gravity control $T_c \propto \sin\theta$.
- PMMC: $T_d = NBIA$, $\theta \propto I$ (average). MI: $T_d = \frac12I^2\,dL/d\theta$ (rms). Dynamometer: $T_d = I_1I_2\cos\phi\,dM/d\theta$. Electrostatic: $T_d = \frac12V^2\,dC/d\theta$.
- rms of $I_0 + \sum I_m\sin(k\omega t)$ $= \sqrt{I_0^2 + \sum I_m^2/2}$.
- Sine: rms $0.707V_m$, average (rectified) $0.637V_m$, form factor 1.11, peak factor 1.414. Triangle/saw-tooth: rms $V_m/\sqrt3$.
- Rectifier meter: full wave $I_{dc} = 0.9V_{rms}/R$; half wave $0.45V_{rms}/R$.
- Shunt $R_{sh} = R_m/(m - 1)$; multiplying power $m = 1 + R_m/R_{sh}$. Multiplier $R_{se} = V/I_m - R_m$.
- Ω/V $= 1/I_{fs}$; $R_V = (\Omega/\text{V}) \times$ range.
- MI shunt: $L_{sh}/R_{sh} = L_m/R_m$.
```

### One-line facts that are asked again and again

```remember
- Accuracy: closeness to the true value. Precision: closeness of repeated readings (reproducibility). Calibration improves accuracy, not precision.
- Resolution: smallest change shown. Threshold: smallest input from zero. Dead zone: no response.
- **Working** standards calibrate lab instruments; primary standards are in national labs (NPL).
- A voltmeter reading less than the voltage before it was connected: **loading effect**.
- Gross (human), systematic (instrumental, environmental, observational), random errors. Parallax: mirror scale.
- PMMC = **d'Arsonval** movement; dc only; uniform scale; eddy-current damping; most sensitive; reads zero on pure ac.
- Spiral springs: give controlling torque **and** lead current to the moving coil. Snapped PMMC spring: reading **zero**; weak spring still connected: pointer goes to **full scale**.
- Swamping resistance: **manganin**, in series with the copper coil, for **temperature** compensation.
- MI: ac and dc; reads rms; air damping; deflection ∝ $I^2$ (same direction for either polarity); non-uniform scale; **radial vane repulsion** type: most sensitive and most linear MI type.
- MI hysteresis: reads **higher** for descending values. MI current doubled: force **four** times.
- MI frequency limit: about 125 Hz uncompensated (books); **5 kHz** in the APSC UTO 2025 key.
- Dynamometer: ac and dc with the **same** calibration (transfer instrument); air (pneumatic) damping; deflection ∝ $I^2$ (not inversely).
- **Thermocouple** instrument: true rms; very small currents at **high frequency**; true-rms voltmeters use a thermocouple.
- Electrostatic: voltage only, high voltage, no current on dc.
- Induction: ac only. Integrating instrument: energy (watt-hour) meter.
- Pointer: **aluminium** (light, non-magnetic). Torque/weight ratio: **sensitivity**. Null type: more accurate than deflection type. Multimeter: V, I and R.
- Meter for **only dc**: permanent magnet (PMMC) type. **Linear scale**: PMMC.
- To increase a voltmeter's range: **high resistance in series**. Ammeter's range: **low resistance in parallel**.
```

### Traps

```watchout
- Percentage limiting error grows as the reading falls: half scale doubles it.
- Errors add in the worst case even when you divide or subtract.
- Dynamometer meters per degree: GATE 2014 used the per-degree value directly with equal springs.
- Two ammeters in parallel: same voltage; the one that hits full-scale voltage first sets the limit.
- Voltmeters in series: share by resistance (Ω/V × range), not by range.
- An "average-reading" meter scaled for sine waves gives a form-factor error on other waveforms.
```
