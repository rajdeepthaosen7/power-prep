The PMMC is accurate but reads only dc. The moving-iron meter reads ac but its iron brings hysteresis and frequency errors. Can one meter be as clean as the first and as willing as the second? This lesson follows that search. Each instrument here was built because the one before it could not do something.

## Electrodynamometer (dynamometer) instrument

Go back to the PMMC and ask why it fails on ac. The current in the coil reverses, but the magnet does not. So the force reverses.

What if the magnet **also** reversed at the same moment? Then the force would keep its direction, because minus times minus is plus. A permanent magnet cannot do that. But a **coil carrying the same current** can. So take out the magnet and put a pair of fixed coils in its place. That is the **dynamometer** (electrodynamometer) instrument.

![How a dynamometer instrument is built](fig:me1-dyn-build)

- **Fixed coil**, in two halves, so that the field between them is even.
- **Moving coil** between the halves, with the pointer. Springs give the control and lead the current in.
- **No iron anywhere.** So there is no hysteresis and very little eddy current. Whatever the meter does on dc, it does the same on ac.
- But without iron the field is weak, only about 0.005 T, against 0.1 T or more in a PMMC. So it needs more power, it must be shielded from stray fields, and it cannot use a damping magnet. It uses **air-friction (pneumatic) damping**.

This gives it a special use. There is no standard cell for ac, so how can anyone check an ac meter? Calibrate a dynamometer on dc, against exact dc standards, and then use it on ac. It carries the accuracy from dc to ac, so it is called a **transfer instrument**.

```remember
- Dynamometer = PMMC with the magnet replaced by **fixed coils**. Works on **ac and dc with the same calibration**: a **transfer instrument**.
- **Air-friction (pneumatic)** damping, spring control, no iron, weak field, so it must be shielded.
- Usual ranges: ammeters up to about 10 A, voltmeters up to about 600 V. Its most important use is the **wattmeter** (chapter 3).
```

## Deflecting torque

The force on the moving coil needs its own current $i_2$ and the field made by the fixed coil's current $i_1$. So the torque goes with the **product** $i_1i_2$. The exact factor is how fast the mutual inductance $M$ between the coils changes with angle.

On ac the pointer averages this product. If the two currents have rms values $I_1$ and $I_2$ and are $\phi$ apart, the average of their product is $I_1I_2\cos\phi$. (It is the same algebra as $P = VI\cos\phi$. Keep it in mind: in chapter 3 this turns the meter into a wattmeter.)

```formula
- At any instant: $T = i_1i_2\,\dfrac{dM}{d\theta}$. On dc: $T_d = I_1I_2\,\dfrac{dM}{d\theta}$.
- On ac: $\theta = \dfrac{I_1I_2\cos\phi}{k}\,\dfrac{dM}{d\theta}$.
- As an ammeter both coils carry the same current: $\theta = \dfrac{I^2}{k}\,\dfrac{dM}{d\theta}$. It goes **directly** with the square of the current, so it reads **rms** and the scale is not uniform.
```

```example Worked example 1: equal deflection of a PMMC and a dynamometer meter
A dc current flows through a PMMC ammeter (100 turns, 0.2 Wb/m², coil area 80 mm²) and a dynamometer ammeter ($dM/d\theta = 0.5$ mH per degree) in series. The spring constants are equal. At what current are the deflections equal? (GATE 2014 treats both torques per degree with the same spring constant.)
:::given PMMC $\given{N = 100}$, $\given{B = 0.2}$, $\given{A = 80 \times 10^{-6}}$ m²; dynamometer $\given{dM/d\theta = 0.5 \times 10^{-3}}$
:::find $I$ for equal deflection
:::idea One torque grows with I, the other with I². They cross at one current.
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
:::more **A line and a parabola** through the origin: below the crossing the line is higher, above it the parabola. At I = 0 they are equal too (both 0): this solution is thrown away.

**Wrong turns**
- Unit: "mH per degree" and radian: the example takes the same unit for both torques, as GATE did; strictly one would have to change degrees to radians: read the note.
- Forgetting that the same current flows in both (series).

**Why has the dynamometer I²?** It has no permanent magnet: the fixed coil makes the field with the same current: field ∝ I, force ∝ field × I.

**Consequences:** works on ac and dc alike: a **transfer instrument**: calibrated with dc, used on ac. But weak torque, disturbed by outer fields, uneven scale. Its best job is the **wattmeter**: one coil for I, one for V: torque ∝ VI cos φ: even scale.
:::remember **NBA·I = I²·dM/dθ.**
```

## Thermal (thermocouple) instruments

Now go up in frequency. Radio engineers needed to measure a few milliamperes at megahertz. Every meter so far has a **coil**, and a coil's reactance $2\pi fL$ is huge at such a frequency. So the coil had to go.

What does a current do that has nothing to do with a coil? It **heats** a wire. The first try was the **hot-wire** meter: the wire gets hot, grows longer and sags, and the sag moves a pointer. It read rms, but it was slow and the room's own temperature changed it. It is out of use now.

The better idea was to measure the heat with a **thermocouple**: a junction of two different metals gives a small dc voltage when it is hot.

![Two meters with no working coil: heat and charge](fig:me1-heat-static)

Follow the chain: current → heat in a short straight wire → temperature → dc millivolts → **PMMC**. The delicate PMMC at the end sees only steady dc, however fast the current changes.

The heat is $i^2R$. It does not care about the frequency or the shape of the wave. So this meter reads the **true rms** of any waveform, and it works from dc up to many megahertz. Its weak point is the thin heater: an overload burns it out before you can blink.

```remember
**Thermocouple instrument**: heater + thermocouple + PMMC. Best for **very small currents of high frequency**. Reads **true rms** of any waveform, with **no waveform error**; used in true-rms voltmeters. Weak point: overload.
```

## Electrostatic instruments

One more wish: measure a high **voltage** without taking any current at all. All the meters above work by current. But two charged plates attract each other, and that needs only a voltage. In the picture, the moving plate is pulled further over the fixed plate as the voltage rises. The energy stored is $\tfrac12CV^2$, and as before the torque is how fast it changes with angle.

```formula
$$T_d = \frac12V^2\,\frac{dC}{d\theta}$$
```

On dc, once the plates are charged, **no current flows**. On ac only a tiny charging current flows. Reverse the voltage and both plates swap charge, so they still attract: it works on ac and dc and reads **rms**. The force is very small at a few volts, so this meter is used for **high voltages**, in kilovolts.

```remember
**Electrostatic**: measures **voltage only**, mainly **high voltage**; takes no current on dc; ac and dc; reads rms.
```

## Induction instruments

The last type uses ac itself. Two alternating fluxes, a little out of step, sweep across an aluminium disc and drag it round, as in the household **energy meter** (chapter 3 has its picture). Steady dc induces nothing, so induction instruments work on **ac only**.

## Which instrument for what

Cover the last column and see how many reasons you can give.

```remember
| Instrument | Works on | Reads | Scale | Why |
|---|---|---|---|---|
| PMMC | **dc only** | average | **uniform** | fixed magnet, $T \propto I$ |
| Rectifier type | ac | 1.11 × average (right for sine) | nearly uniform | PMMC after diodes |
| Moving iron | ac and dc | rms | crowded at start | $T \propto I^2$ |
| Dynamometer | ac and dc, **same calibration** | rms | square law | both coils reverse |
| Thermocouple | ac and dc, **high frequency** | **true rms** | square law | heat $i^2R$, no coil |
| Electrostatic | ac and dc, **voltage only**, kV | rms | not uniform | charges attract |
| Induction | **ac only** | rms (ammeter), energy (meter) | | needs changing flux |
```

Three match-the-list points:

- A moving-iron meter fed through a **current transformer** works on **ac only**, because the CT does not pass dc.
- A rectifier instrument still answers to dc (the diodes simply pass it), so GATE 2015 matched it with "ac and dc".
- Any meter that takes a square on the way (MI, dynamometer, thermocouple, electrostatic) works on both; the PMMC takes no square, so it does not.

## How the exam asks it

- Dynamometer: $\theta \propto I_1I_2\cos\phi$; as an ammeter $\theta \propto I^2$ (not inversely); pneumatic damping; transfer instrument.
- Very small current, high frequency: thermocouple. True rms of any wave: thermocouple.
- High voltage, no current: electrostatic. ac only: induction.

**Typical GATE-style question:** Which instrument reads the same on dc and on ac (rms) and is used as a transfer instrument? (A) PMMC (B) electrodynamometer (C) induction (D) rectifier type. Answer: (B)
