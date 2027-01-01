The wattmeter of the last lesson was perfect. A real one takes a little power for its own coils, and its pressure coil is not a pure resistance. Both faults are small. But at low power factor the thing we want to measure is small too, and then a small fault is a big error. This lesson takes the faults one at a time, with the cure for each.

## Two ways to connect a wattmeter

The CC goes in series and the PC goes across. But across what? The PC can be joined **before** the CC or **after** it, and each choice makes the meter count one of its own coils.

![The two connections and the extra loss each one reads](fig:me3-pc-sides)

**PC on the supply side.** The PC sees the load voltage **plus** the small drop in the CC. So the meter reads load power plus the loss in the **current coil**, $I^2R_{CC}$.

**PC on the load side.** The PC sees the exact load voltage. But now the CC carries the load current **plus** the small PC current. So the meter reads load power plus the loss in the **pressure coil**, $V^2/R_{PC}$.

Which is better? The one with the smaller extra loss. If the load takes a **small current** (high impedance), $I^2R_{CC}$ is tiny, so use the supply side. If the load takes a **large current** (low impedance), $I^2R_{CC}$ is big, so use the load side.

```remember
| PC connected | Also reads | Use for |
|---|---|---|
| on the **supply side** of the CC | CC loss $I^2R_{CC}$ | small current, **high** load impedance |
| on the **load side** of the CC | PC loss $V^2/R_{PC}$ | large current, **low** load impedance |

Either way the meter reads a little **high**.
```

```example Size of the connection error
:::given
200 V, 20 A, unity-pf load; CC resistance 0.02 Ω; PC resistance 1000 Ω connected on the supply side.
:::find
Error in the reading.
:::idea One of the coils is always measured with the load. Choose the side where the extra is small.
:::step True power
$200\times20 = 4000$ W
:::step Extra: CC loss $I^2R_{CC} = 20^2\times0.02$
$400\times0.02 = 8$ W
:::step As a fraction
$8/4000 = 0.002$
:::answer
The meter reads **0.2 % more**. (Load side would add $200^2/1000 = 40$ W, i.e. 1 % more; so the supply-side connection is the better one here.)
:::more **A shopkeeper weighs the goods with the paper bag:** choose the lighter bag.

**Wrong turns**
- Error negative: both connections read too **high** (for a generator side view the other way).
- 0.02/1000.
- "Large current → load side" applied without numbers: here it would be the worse one.

**Border:** I²R_cc = V²/R_pc: I = V/√(R_cc·R_pc) = 200/√20 = 44.7 A: below: supply side; above: load side ✓. This formula settles each such question.

**At 100 A:** 200 W (supply side) against 40: load side ✓ the rule of thumb.

**Compensated wattmeter:** a small winding with the pressure coil's current in opposite sense inside the current coil: removes the 40 W: for low-pf meters.

**Same thought** for ammeter-voltmeter measurement of a resistance: small R: voltmeter directly at R; large R: ammeter directly: border √(R_a R_v).

**At pf 0.1** the 8 W would be 2% of 400 W: at low pf losses weigh more.
:::remember **Large current: PC on the load side; small current: PC on the supply side.** But always compare I²R_cc with V²/R_pc.
```

### Compensated wattmeter

The load-side error comes from one thing: the PC current passing through the CC. So wind a second, thin coil right on top of the current coil, and send the **PC current** through it in the **opposite** direction. The extra field and its copy cancel, and the meter reads the load alone. This is the **compensating coil**.

```remember
The compensating coil cancels the effect of the **pressure-coil current** (the voltage coil circuit). It does not compensate the current coil's impedance.
```

## The pressure-coil inductance error

The PC still has a small inductance, so its current lags the voltage by a small angle $\beta$. See what that does.

![The pressure-coil current lags V, so its angle to I is smaller than φ](fig:me3-pc-phasor)

The meter multiplies with the PC's current, not with $V$ itself. For a **lagging** load, the load current is behind $V$ by $\phi$. The PC current is also a little behind $V$, so the angle between the two is only $\phi - \beta$. A smaller angle has a bigger cosine, so the meter reads **high**. For a leading load it reads low.

How big is the error? Compare $\cos(\phi - \beta)$ with $\cos\phi$:
$$\cos(\phi - \beta) = \cos\phi\cos\beta + \sin\phi\sin\beta$$
Divide by $\cos\phi$, and use $\cos\beta \approx 1$ for a small angle. What is left over is $\tan\phi\tan\beta$.

```formula
$$\beta = \tan^{-1}\frac{\omega L_p}{R_p}, \qquad \text{error (as a fraction of the true power)} \approx \tan\phi\,\tan\beta$$
- Lagging load: reads **high**. Leading load: reads **low**.
```

At unity pf, $\tan\phi = 0$ and there is no error. At pf 0.1, $\tan\phi$ is about 10, and the same small $\beta$ hurts ten times more than at pf 0.707. So the error is **higher at low power factor**.

```example Why low pf is bad
:::given
$\beta = 0.5^\circ$ ($\tan\beta = 0.0087$).
:::find
Error at pf 1 and pf 0.1.
:::idea The pressure coil's small angle hardly matters when φ is small. At low pf the cosine is steep, and it matters much.
:::step pf 1: $\tan0^\circ = 0$
error $0$
:::step pf 0.1: $\phi = 84.3^\circ$, $\tan\phi = 10$
$10\times0.0087 = 0.087$
:::answer
No error at unity pf, but **8.7 %** at pf 0.1.
:::more **A slightly wrong clock matters little at noon, but much when the train leaves in a minute.**

**Wrong turns**
- 0.87%.
- tan of 0.5 radian.
- Reading too low: for **lagging** loads the coil's inductance makes it too high; for leading too low.

**Why too high?** The pressure coil's current lags by β: so the angle to the lagging load current is φ − β: smaller: cosine larger ✓.

**In watts:** V·I·sin φ·tan β: nearly constant extra: Q × tan β: at pf 0.1 Q is ten times P: that is the whole mystery.

**Correction factor:** true = reading × cos φ/(cos β cos(φ − β)).

**Cure:** a small capacitor across part of the series resistor: C = L/r² (roughly 0.41 L/r² in the exact design); many ohms of pure resistance.

**Transformers' open-circuit test** has pf 0.1 to 0.2: there one uses a special LPF wattmeter ✓ next example.

**pf 0.5:** 1.5%.
:::remember **Error = tan φ · tan β.**
```

**Cure:** a small capacitor across part of the series resistance. Its lead cancels the coil's lag, and the PC circuit behaves like a pure resistance.

```remember
The error at low pf comes because the voltage across and the current through the **pressure coil are not in phase**. Higher at **lower** pf. Cure: capacitor across part of the series resistor.
```

## Low power factor (LPF) wattmeter

Test a transformer on no load. It takes full voltage and some current, but the pf is about 0.1 to 0.2, so the power is tiny. An ordinary wattmeter has two troubles here: the pointer hardly moves, and the pf error is at its worst. So a special meter is made:

- its PC has **lower resistance**, so it carries more current and gives more push for the same power;
- it has the **compensating coil** and the **capacitor** described above;
- it has weaker springs, and its scale is marked for a low rated pf, such as 0.2.

One division of the scale is then worth less than on an ordinary wattmeter:

```formula
$$\text{Multiplying factor} = \frac{V_{range}\times I_{range}\times\text{rated pf}}{\text{full-scale divisions}}$$
```

```example Multiplying factor
:::given
LPF wattmeter, rated pf 0.2; used on 150 V and 10 A; scale has 150 divisions.
:::find
Multiplying factor.
:::idea How many watts does full scale stand for? Then divide by the divisions.
:::step Full-scale power
$150\times10\times0.2 = 300$ W
:::step Watts per division
$300/150 = 2$
:::answer
2: multiply each reading by 2.
:::more **A map's scale:** how many kilometres is one centimetre?

**Wrong turns**
- Rated pf forgotten: MF 10.
- The load's pf used instead of the meter's.
- Division count upside down: 0.5.

**Why pf 0.2 as a rating?** With a usual meter (UPF) a load at pf 0.2 would only reach a fifth of the scale: badly readable; so the spring is made five times weaker: full scale at 300 W with 1500 VA.

**With an instrument set of ranges:** 300 V, 10 A: MF 4; 150 V, 5 A: 1.

**With CT 100/5 and PT 11000/110:** multiply by 20 × 100 as well.

**Careful:** the coils can be overloaded though the needle stands low: at pf 0.05 with 10 A and 150 V: only 75 W shown, but full current. So always an ammeter and a voltmeter beside it.

**Example:** needle at 62 divisions: 124 W.
:::remember **MF = V·I·cos φ/divisions.**
```

## Calibration and phantom loading
<!-- gate: skip -->

To check a 250 V, 100 A wattmeter you need 250 V on one coil and 100 A in the other. With a real load that is 25 kW, wasted as heat for an hour. But look at the meter again: its two coils are separate. Nobody says they must be fed from the **same** source.

So feed the current coil from a **low-voltage** supply that can push 100 A through its tiny resistance, and feed the pressure coil from a normal 250 V supply that gives only milliamperes. The meter "feels" 25 kW, but the two sources together give only a few watts. The load is a ghost, so this is called **phantom loading** (or fictitious loading). The exact values are measured with a dc **potentiometer** (chapter 2).

```remember
Phantom loading: CC and PC fed from **separate** sources. Used because **very little power is consumed** during calibration.
```

## Accuracy

Read the maker's promise carefully, because two different promises look alike.

```remember
- "±1 % of **true value**": the band moves with the reading. True 1250 W: ±12.5 W, so **1237.5 W to 1262.5 W**.
- "±1 % of **full scale**": the same watts at every reading, so the percentage error grows at low readings.
```

## How the exam asks it

- PC on the supply side: high load impedance; adds $I^2R_{CC}$.
- PC on the load side: low load impedance; adds $V^2/R_{PC}$.
- PC inductance: error $\approx \tan\phi\tan\beta$, larger at low pf, reads high on lagging loads.
- Compensating coil: for the pressure-coil current. Phantom loading: to save power.

**Typical GATE-style question:** In a wattmeter, the error caused by pressure-coil inductance makes it read (A) low on lagging pf loads (B) high on lagging pf loads (C) correctly at all pf (D) zero at unity pf. Answer: (B)
