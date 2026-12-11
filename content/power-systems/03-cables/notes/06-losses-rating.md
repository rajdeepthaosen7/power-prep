## Losses in a cable

Heat in a cable comes from three places:
1. **$I^2R$ loss in the conductor** (the main one);
2. **dielectric loss** in the insulation;
3. **sheath and armour losses** (eddy currents and circulating currents).

All three are real, and together they decide how much current the cable can carry.

## Dielectric loss and the loss angle

A perfect insulator would draw a charging current exactly 90° ahead of the voltage. A real one also lets a small in-phase (leakage) current through, so the current leads by a little less than 90°. The small angle by which it falls short is the **loss angle** $\delta$; $\tan\delta$ is the **dissipation factor**.

```formula
- Dielectric loss: $P = \omega C V^2 \tan\delta$ (watt), with $V$ the voltage across the insulation (core to sheath; phase voltage on three-phase).
- For a three-phase system of three single-core cables, total loss $= 3 \times \omega C V_{\text{ph}}^2\tan\delta = \omega C V_L^2\tan\delta$.
- A good insulation has a very small $\tan\delta$ (XLPE about $2 \times 10^{-4}$, oil-paper about $3 \times 10^{-3}$).
- Dielectric loss rises with the **square of the voltage**, so it matters most for high-voltage cables.
```

```example Worked example 1: dielectric loss per km
A 66 kV three-phase system uses single-core cables with $C = 0.2\ \mu$F/km and $\tan\delta = 0.003$. Find the dielectric loss per km in one cable. Take $66/\sqrt3 = 38.1$.
:::given $\given{V_{\text{ph}} = 38.1\ \text{kV}},\ \given{C = 0.2\ \mu\text{F/km}},\ \given{\tan\delta = 0.003},\ \given{f = 50\ \text{Hz}}$
:::find $P$ per km
:::step $\omega C = 314.16 \times 0.2 \times 10^{-6}$.
$= 6.28 \times 10^{-5}$
:::step $V^2 = (38\,100)^2$.
$= 1.452 \times 10^{9}$
:::step Multiply with $\tan\delta$.
$6.28 \times 10^{-5} \times 1.452 \times 10^{9} \times 0.003 = 274\ \text{W}$
:::answer $\ans{P \approx 274\ \text{W/km per cable}}$
```

## Sheath losses and cross-bonding

```remember
- Single-core cables carrying a.c. induce voltages in their own metallic sheaths. If the sheaths are bonded (joined) and earthed at both ends, **circulating currents** flow in them: **sheath loss**. There are also **eddy currents** inside each sheath.
- **Cross-bonding**: the route is split into three equal sections; at each joint the sheaths are cross-connected so that each sheath path passes alongside all three phases in turn. The three induced voltages then add to (nearly) zero and the circulating current goes away.
- Cross-bonding works properly **together with transposition** of the cables, so that the induced voltages are truly equal and cancel. This is the usual way to eliminate sheath losses.
- Other ways: bonding the sheath at one point only (single-point bonding), or using three-core cables (the three fields cancel inside the common sheath).
```

## Current rating and voltage drop

```remember
- The **current rating** is the current at which the conductor reaches its highest safe temperature (about 70 °C for PVC, 90 °C for XLPE, 65 °C for paper). Heat must flow out through the insulation, the sheath, the serving and the soil. Each has a **thermal resistance**.
- Rating falls when cables are grouped together, laid deep, or in hot or dry soil (high soil thermal resistivity).
- In wiring cables, the **voltage drop** is proportional to current × length: $V_{\text{drop}} = I \times R_{\text{per m}} \times l$. A table "1 V drop every $x$ metres at $I$ amperes" can be scaled for any other current and length.
```

```example Worked example 2: scaling a voltage drop
A wiring cable gives a 1 V drop every 12 m when carrying 20 A. Find the drop in a 100 m run carrying 10 A.
:::given $\given{1\ \text{V per } 12\ \text{m at } 20\ \text{A}}$
:::find drop for 100 m at 10 A
:::step Drop is proportional to length.
$100/12 = 8.33\ \text{V at } 20\ \text{A}$
:::step Drop is proportional to current.
$8.33 \times 10/20$
:::answer $\ans{\approx 4.2\ \text{V}}$
```

```watchout
- Dielectric loss is $\omega CV^2\tan\delta$: **voltage squared** and **tan** δ (not $\cos\delta$ or $\sin\delta$).
- To kill sheath losses, cross-bond **and** transpose.
```

## Summary of this topic

- Heat sources: $I^2R$, dielectric loss, sheath and armour loss.
- $P_{\text{diel}} = \omega CV^2\tan\delta$.
- Cross-bonding with transposition removes circulating sheath currents.
- Current rating is a heat limit; voltage drop scales with current × length.

## How the exam asks it

```remember
- Dielectric loss $= V^2\omega C\tan\delta$; $\delta$ is the loss angle.
- Sheath losses are cut by **cross-bonding** the sheaths.
- Current rating is set by how fast heat leaves the cable.
```

**Typical GATE-style question:** *"Dielectric loss in a cable is proportional to…"* **The square of the voltage** (and to frequency and $\tan\delta$).
