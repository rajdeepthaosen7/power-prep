## Electrodynamometer (dynamometer) instrument

Take a PMMC meter and replace the permanent magnet with a pair of **fixed coils** carrying current. The field is now made by the current itself, so when the current reverses, **both** fields reverse and the torque keeps its direction. The instrument therefore works on **ac and dc** with the **same calibration**. It is the basis of the wattmeter (next chapters) and is a very accurate **transfer instrument** (calibrated on dc, used on ac).

```definition
- **Fixed coils** (two halves, air-cored, so no iron errors) and a **moving coil** between them carrying the pointer.
- **Control**: springs (they also lead current to the moving coil).
- **Damping**: **air friction** (pneumatic). Eddy-current damping is not used: its magnet would upset the weak operating field.
- No iron, so the field is weak (about 0.005–0.006 T): the instrument needs more power and is sensitive to **stray fields** (it is shielded).
```

## Deflecting torque

The mutual inductance $M$ between fixed and moving coils changes with the angle. With currents $i_1$ (fixed) and $i_2$ (moving):

```formula
- Instantaneous torque: $T_i = i_1i_2\dfrac{dM}{d\theta}$.
- On **dc**: $T_d = I_1I_2\dfrac{dM}{d\theta}$; with spring control $\theta = \dfrac{I_1I_2}{k}\dfrac{dM}{d\theta}$.
- On **ac** (sinusoidal, rms $I_1$, $I_2$, phase difference $\phi$): average torque $T_d = I_1I_2\cos\phi\,\dfrac{dM}{d\theta}$, so
$$\theta = \frac{I_1I_2\cos\phi}{k}\frac{dM}{d\theta}$$
- As an **ammeter**, the coils are in series ($i_1 = i_2 = i$, $\phi = 0$): $\theta = \dfrac{I^2}{k}\dfrac{dM}{d\theta}$, so it reads **rms** and the scale is non-uniform (square law).
- Deflecting torque is **directly** proportional to the square of the current (not inversely).
- Practical ranges: ammeters up to about 10 A (coil current limit), voltmeters up to about 600 V.
```

```example Worked example 1: equal deflection of a PMMC and a dynamometer meter
A dc current flows through a PMMC ammeter (100 turns, 0.2 Wb/m², coil area 80 mm²) and a dynamometer ammeter ($dM/d\theta = 0.5$ mH per degree) in series. The spring constants are equal. At what current are the deflections equal? (GATE 2014 treats both torques per degree with the same spring constant.)
:::given PMMC $\given{N = 100}$, $\given{B = 0.2}$, $\given{A = 80 \times 10^{-6}}$ m²; dynamometer $\given{dM/d\theta = 0.5 \times 10^{-3}}$
:::find $I$ for equal deflection
:::step PMMC torque constant $NBA$.
$100 \times 0.2 \times 80 \times 10^{-6} = 1.6 \times 10^{-3}$
:::step PMMC torque.
$T_1 = 1.6 \times 10^{-3}\,I$
:::step Dynamometer torque ($I_1 = I_2 = I$).
$T_2 = 0.5 \times 10^{-3}\,I^2$
:::step Equal springs, equal deflection: equal torques.
$1.6 \times 10^{-3}\,I = 0.5 \times 10^{-3}\,I^2$
:::step Divide by $0.5 \times 10^{-3}\,I$.
$I = 1.6/0.5 = 3.2$ A
:::answer $\ans{I = 3.2\ \text{A}}$
Below 3.2 A the PMMC meter deflects more (linear beats square law at small current); above it, the dynamometer does.
```

## Thermal (thermocouple) instruments

```definition
The current flows through a fine **heater** wire. A **thermocouple** (junction of two different metals) touches the heater and gives a small dc voltage proportional to the heater's temperature rise, which is proportional to $I^2R$. A PMMC millivoltmeter reads this voltage.
- Heating depends on $I^2$ whatever the waveform, so it reads **true rms** of any shape: **no waveform error**.
- Works up to **very high frequencies** (radio frequencies, 50 MHz and more): the standard choice for **small currents of high frequency**.
- Used as a **transfer instrument** (calibrate on dc, use on ac) and in **true-rms voltmeters**.
- Delicate (the heater burns out on overload); slow; square-law scale.
```

The older **hot-wire** instrument used the expansion (sag) of a heated wire directly to move the pointer. It also read rms but was sluggish and affected by room temperature; it is obsolete.

## Electrostatic instruments

```definition
Two plates, one fixed and one movable, form a capacitor $C$. A voltage $V$ between them attracts the movable plate. Torque $T_d = \frac12V^2\dfrac{dC}{d\theta}$.
- Measures **voltage** directly (not current); used for **high voltages** (kilovolts).
- Draws **no current on dc** and almost no power on ac (very high input impedance).
- Works on ac and dc; reads **rms** ($V^2$ law); **non-uniform** scale; small torque at low voltages.
```

## Induction instruments

Induction instruments (a metal disc turned by eddy currents induced by ac fluxes, as in the **energy meter**) work on **ac only**.

## Which instrument for what

```remember
| Instrument | Works on | Reads | Scale | Damping |
|---|---|---|---|---|
| PMMC | **dc only** | average | **uniform** | eddy current |
| Rectifier type (PMMC + rectifier) | ac | average × 1.11 (sine only) | nearly uniform | eddy current |
| Moving iron | ac and dc | rms | non-uniform | air friction |
| Dynamometer | ac and dc (same calibration) | rms | non-uniform (square law) | air friction |
| Thermocouple | ac and dc, **high frequency** | true rms | square law | (PMMC part) |
| Electrostatic | ac and dc, **voltage only**, high voltage | rms | non-uniform | air/fluid |
| Induction | **ac only** | — | — | eddy current |
```

- A meter that suits **only dc**: PMMC (permanent magnet type).
- A moving-iron meter through a **current transformer**: **ac only** (a CT does not pass dc).
- A rectifier instrument (PMMC + rectifier): ac; read on dc it still works as a PMMC, so "ac and dc" in GATE 2015's match.
- The instrument with a **linear (uniform) scale**: PMMC.
- **True rms** of any waveform: thermocouple (or a true-rms electronic meter, which uses a thermocouple pair).

## How the exam asks it

- Dynamometer: $\theta \propto I_1I_2\cos\phi\,dM/d\theta$; ammeter: $I^2$; same calibration on ac and dc; air damping; transfer instrument.
- Thermocouple: true rms, high frequency, small currents.
- Electrostatic: voltage only, high voltage, almost no power.
- Induction: ac only.

**Typical GATE-style question:** Which instrument reads the same on dc and on ac (rms) and is used as a transfer instrument? (A) PMMC (B) electrodynamometer (C) induction (D) rectifier type. Answer: (B)
