## Losses in a cable

Heat in a cable comes from three places:
1. **$I^2R$ loss in the conductor** (the main one);
2. **dielectric loss** in the insulation;
3. **sheath and armour losses** (eddy currents and circulating currents).

All three are real, and together they decide how much current the cable can carry.

## Dielectric loss and the loss angle

A perfect insulator would draw a charging current exactly 90° ahead of the voltage. A real one also lets a small in-phase (leakage) current through, so the current leads by a little less than 90°. The small angle by which it falls short is the **loss angle** $\delta$; $\tan\delta$ is the **dissipation factor**.

![Phasors of the insulation current: Ic leads V by 90°; the small in-phase part Ir tilts the total current back by the loss angle δ](fig:c-ps3-loss-angle)

**Deriving the loss.** Only the part of the current **in step with the voltage** carries power; the 90° part just charges and discharges the capacitor each half cycle and gives the energy back. From the phasor triangle, the in-step part is $I_r = I_c\tan\delta$, and the charging part is $I_c = \omega C V$. So

$$P = V I_r = V \cdot \omega C V \cdot \tan\delta = \omega C V^2\tan\delta$$

Two things to notice. The loss grows with $V^2$, because a higher voltage both pushes more charging current **and** multiplies it. And it grows with frequency: more charge-discharge cycles each second, each wasting a little heat, like a rubber ball that warms up when squeezed again and again.

For three single-core cables in a three-phase system, each has $V_\text{ph}$ across it: $3 \times \omega C (V_L/\sqrt3)^2\tan\delta = \omega C V_L^2\tan\delta$.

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
:::idea The insulation gets a little warm even with no load, as it is never a perfect capacitor.
:::step $\omega C = 314.16 \times 0.2 \times 10^{-6}$.
$= 6.28 \times 10^{-5}$
:::step $V^2 = (38\,100)^2$.
$= 1.452 \times 10^{9}$
:::step Multiply with $\tan\delta$.
$6.28 \times 10^{-5} \times 1.452 \times 10^{9} \times 0.003 = 274\ \text{W}$
:::answer $\ans{P \approx 274\ \text{W/km per cable}}$
:::more **A sponge pressed a hundred times a second** gets warm.

**Wrong turns**
- V = 66 kV: 822 W: just three times: this is the loss of **all three** cables: with line voltage the formula gives the total. Read which is asked.
- tan δ in %: 0.3% = 0.003 ✓.
- cos δ.

**What is δ?** The missing piece to 90°: current leads by 89.83°. The power factor of the insulation is sin δ ≈ tan δ = 0.003.

**Equivalent resistor:** $R = \dfrac{V^2}{P} = 5.3$ MΩ per km in parallel.

**Grows with V²:** at 400 kV: 37 times: 10 kW per km: day and night: then the material decides: paper-oil 0.003, XLPE 0.0005.

**Danger of runaway:** tan δ rises with heat, heat rises with tan δ. Therefore the loss angle is measured regularly (Schering bridge): a growing value announces the end of the insulation.
:::remember **P = V²ωC tan δ per phase.**
```

## Sheath losses and cross-bonding

**Where sheath voltages come from.** A single-core cable is like a transformer with one turn on each side: the core current is the primary, and the metal sheath wrapped round it is a one-turn secondary. The alternating magnetic field of the core (and of the two neighbouring cables) induces a voltage along each sheath. Join the sheaths at both ends and that voltage drives a **circulating current** round the loop, heating the sheath and taking away current rating.

![Cross-bonding: the sheaths are swapped round at two joints so that each sheath path runs beside phases A, B and C in turn](fig:c-ps3-cross-bond)

**Why cross-bonding cancels it.** Split the route into three equal sections and swap the sheaths round at each joint, so each continuous sheath path runs one third of the way beside phase A, one third beside B and one third beside C. The voltage it picks up is then the sum of three equal voltages 120° apart, and three equal phasors 120° apart add to **zero**. No net voltage, no circulating current, yet the sheaths are still earthed at the ends for safety.

```remember
- Single-core cables carrying a.c. induce voltages in their own metallic sheaths. If the sheaths are bonded (joined) and earthed at both ends, **circulating currents** flow in them: **sheath loss**. There are also **eddy currents** inside each sheath.
- **Cross-bonding**: the route is split into three equal sections; at each joint the sheaths are cross-connected so that each sheath path passes alongside all three phases in turn. The three induced voltages then add to (nearly) zero and the circulating current goes away.
- Cross-bonding works properly **together with transposition** of the cables, so that the induced voltages are truly equal and cancel. This is the usual way to eliminate sheath losses.
- Other ways: bonding the sheath at one point only (single-point bonding), or using three-core cables (the three fields cancel inside the common sheath).
```

## Current rating and voltage drop

![The heat path: heat made in the core flows out through the insulation, sheath and serving and the soil, each a thermal resistance in series, like resistors carrying a current](fig:c-ps3-heat-path)

**Heat flows like current.** Treat heat (watts) like current, temperature difference like voltage, and each layer's opposition to heat flow like a resistance (the **thermal resistance**, in °C per watt). Then the heat leaving each metre of cable obeys an "Ohm's law for heat":

$$\theta_\text{core} - \theta_\text{ambient} = (\text{heat per metre}) \times R_\text{th}$$

The heat is mostly $I^2R$. Set the core at its highest safe temperature and solve for $I$:

$$I^2 R \cdot R_\text{th} = \theta_{\max} - \theta_a \quad\Rightarrow\quad I_\text{rating} = \sqrt{\frac{\theta_{\max} - \theta_a}{R\,R_\text{th}}}$$

Everything in the rating rules falls out of this: hotter soil (bigger $\theta_a$) or a lower insulation limit (smaller $\theta_{\max}$) leaves less temperature room; dry soil, deep laying or neighbouring cables raise $R_\text{th}$; and all of them lower $I$.

```example Worked example 3: current rating and grouping
:::given
A cable has conductor resistance $6 \times 10^{-5}$ Ω/m and a total thermal resistance (insulation + serving + soil) of 1.2 °C·m/W. XLPE limit 90 °C, soil at 30 °C. Ignore dielectric loss.
:::find
The current rating, and the rating when grouping with other cables raises the thermal resistance to 1.8 °C·m/W.
:::idea A cable carries what it can lose as heat. Bedded among others it loses heat badly.
:::step Temperature room
$90 - 30 = 60$ °C
:::step Rating alone
$I = \sqrt{\dfrac{60}{6 \times 10^{-5} \times 1.2}} = \sqrt{833\,000} = 913$ A
:::step Rating when grouped
$I = \sqrt{\dfrac{60}{6 \times 10^{-5} \times 1.8}} = \sqrt{556\,000} = 745$ A
:::answer
About **913 A** alone and **745 A** when grouped: the same cable loses nearly a fifth of its rating just from sitting next to its neighbours.
:::more **A blanket over a warm body:** the more neighbours in the bed, the less heat gets out.

**Wrong turns**
- $I = \dfrac{60}{R\,S}$ without the root.
- 90 °C as the temperature room: 1118 A: the ground is already at 30.
- Rating ∝ 1/S: 609: root: $\sqrt{1.2/1.8} = 0.816$ ✓.

**"Ohm's law of heat":** temperature difference = heat × thermal resistance: 50 W per metre × 1.2 = 60 ✓ ($913^2\times6\times10^{-5} = 50$).

**Summer or winter?** Soil 20 °C: $\sqrt{70/60}$: +8%.

**Dry soil** may have twice the thermal resistance: near the cable the ground dries out: therefore special sand round it.

**Old and new:** paper: limit 65 to 70 °C, XLPE 90 °C: $\sqrt{60/40} = 1.22$: 22% more current from the same copper: the main reason for XLPE.

**Three-core or three single cores?** Heat of three in one: the factor n = 3 stands in front of the outer resistances.
:::remember **I = √(Δθ/(R·S)).** Wire Ω law: heat instead of current.
```

```remember
- The **current rating** is the current at which the conductor reaches its highest safe temperature (about 70 °C for PVC, 90 °C for XLPE, 65 °C for paper). Heat must flow out through the insulation, the sheath, the serving and the soil. Each has a **thermal resistance**.
- Rating falls when cables are grouped together, laid deep, or in hot or dry soil (high soil thermal resistivity).
- In wiring cables, the **voltage drop** is proportional to current × length: $V_{\text{drop}} = I \times R_{\text{per m}} \times l$. A table "1 V drop every $x$ metres at $I$ amperes" can be scaled for any other current and length.
```

```example Worked example 2: scaling a voltage drop
A wiring cable gives a 1 V drop every 12 m when carrying 20 A. Find the drop in a 100 m run carrying 10 A.
:::given $\given{1\ \text{V per } 12\ \text{m at } 20\ \text{A}}$
:::find drop for 100 m at 10 A
:::idea Twice the length, twice the drop; half the current, half the drop.
:::step Drop is proportional to length.
$100/12 = 8.33\ \text{V at } 20\ \text{A}$
:::step Drop is proportional to current.
$8.33 \times 10/20$
:::answer $\ans{\approx 4.2\ \text{V}}$
:::more **A recipe for 4 people, needed for 6:** scale each quantity by itself.

**Wrong turns**
- 100/12 × 20/10: 16.7: the current turned round.
- 1 V taken per 20 A for any length.

**Per ampere and metre:** 1/(12 × 20) = 4.17 mV: × 100 m × 10 A = 4.17 V ✓: this is how cable tables are written: "4.2 mV/A/m".

**Is it allowed?** Limit for house wiring in India: 3% for lighting (6.9 V of 230 V), 5% for motors: 4.2 V = 1.8% ✓.

**Which wire is it?** 4.17 mV per A and m (go and return): 2.08 mΩ per metre each: copper: $\dfrac{0.0172}{0.00208} = 8.3$ mm²: near to 10 mm² when warm.

**If the drop is too large:** next thicker size, or three-phase: with the same wire the drop at the same power is only a sixth.
:::remember **mV per ampere and metre: just scale.**
```

```watchout
- Dielectric loss is $\omega CV^2\tan\delta$: **voltage squared** and **tan** δ (not $\cos\delta$ or $\sin\delta$).
- To kill sheath losses, cross-bond **and** transpose.
```

## Summary of this topic

- Heat sources: $I^2R$, dielectric loss, sheath and armour loss.
- $P_{\text{diel}} = V \times I_c\tan\delta = \omega CV^2\tan\delta$: only the in-step part of the current wastes power.
- Rating: $I = \sqrt{(\theta_{\max} - \theta_a)/(R\,R_\text{th})}$, an Ohm's law for heat.
- Cross-bonding with transposition removes circulating sheath currents.
- Current rating is a heat limit; voltage drop scales with current × length.

## How the exam asks it

```remember
- Dielectric loss $= V^2\omega C\tan\delta$; $\delta$ is the loss angle.
- Sheath losses are cut by **cross-bonding** the sheaths.
- Current rating is set by how fast heat leaves the cable.
```

**Typical GATE-style question:** *"Dielectric loss in a cable is proportional to…"* **The square of the voltage** (and to frequency and $\tan\delta$).
