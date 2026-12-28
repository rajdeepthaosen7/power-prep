A diode with a plain resistor is easy: it conducts for exactly half a cycle. GATE likes to change the load. Put a **pure inductor** behind the diode and the diode never turns off. Put a **battery** behind it and the diode conducts for less than half a cycle. Put several dc sources around a few diodes and you must work out which diodes are on. One rule settles all of these: **a diode conducts while its current is positive, and blocks while the voltage across it is negative.**

## A diode feeding a pure inductor
<!-- exam: gate -->

Supply $v_s = V_m\sin\omega t$, an ideal diode, and a pure inductor $L$ with no resistance. Start at $\omega t = 0$ with zero current.

While the diode conducts, the whole supply voltage is across $L$:
$$L\frac{di}{dt} = V_m\sin\omega t \;\Rightarrow\; i = \frac{V_m}{\omega L}\Big[-\cos\theta\Big]_0^{\theta} = \frac{V_m}{\omega L}(1 - \cos\omega t)$$

Now look at this current. $1 - \cos\omega t$ is **never negative**: it rises from 0 to a peak of 2 at $\omega t = \pi$, falls back to 0 at $2\pi$, just touches zero, and rises again. The current never has to reverse, so the diode **never turns off**.

Why does the current keep flowing after $\pi$, when the supply is negative? Because the inductor stored energy while the current rose. After $\pi$ the negative supply voltage slowly takes that energy back. It takes exactly as long to empty the inductor (from $\pi$ to $2\pi$) as it took to fill it (from 0 to $\pi$).

![Diode and pure inductor: the current never goes negative, so the diode conducts for 360°](fig:pe2-diode-l)

```formula
$$i_L = \frac{V_m}{\omega L}(1 - \cos\omega t)$$
- The diode conducts for the **whole cycle, 360°**.
- Peak current $= \dfrac{2V_m}{\omega L}$ at $\omega t = \pi$; average current $= \dfrac{V_m}{\omega L}$.
- An SCR fired at $\alpha = 0$ behaves exactly like the diode.
```

```example Worked example 1: conduction angle
:::given
An ideal diode connects an ac source to a pure inductance L.
:::find
For how long does the diode conduct?
:::idea The coil gives back in the second half all it took in the first. The current just comes back to zero as the next cycle begins.
:::step Current while conducting
$i = (V_m/\omega L)(1 - \cos\omega t) \ge 0$ for every $\omega t$
:::step The current never needs to reverse
the diode never turns off
:::answer
**360°.**
:::remember **Pure L: conducts always.**
```

```example Worked example 2: the shape of the current
:::given
$v_s = 10\sin100\pi t$, ideal diode, $L = 0.1/\pi$ H.
:::find
The inductor current waveform.
:::idea The current is a cosine lifted up so that it never goes below zero.
:::step $\omega L$
$100\pi\times0.1/\pi = 10$ Ω
:::step Current
$i = (10/10)(1 - \cos100\pi t) = 1 - \cos100\pi t$ A
:::step Shape
zero at 0, 20, 40 ms; peak (2 A) at 10, 30 ms; never negative; smooth (no sharp corners)
:::answer
A **smooth wave** that touches zero once every 20 ms and peaks halfway between.
:::remember **i = (V_m/ωL)(1 − cos ωt), peak 2V_m/ωL.**
```

```example Worked example 3: an SCR at zero firing angle
:::given
$v = 230\sqrt2\sin(2\pi\times50t)$ V feeds an ideal inductor $L = 100$ mH through an ideal SCR fired at $\alpha = 0°$.
:::find
Peak inductor current.
:::idea The SCR fired at 0° is the same as a diode.
:::step $\omega L$
$314.16\times0.1 = 31.42$ Ω
:::step Peak $= 2V_m/\omega L$
$2\times325.27/31.42$
:::answer
**20.71 A.**
:::remember **Peak twice V_m/ωL.**
```

### Switching on part-way through the cycle

Suppose a switch in series closes at $\omega t = \theta_0$ (not at a zero crossing). Integrate from $\theta_0$ instead of 0:
$$i = \frac{V_m}{\omega L}(\cos\theta_0 - \cos\omega t)$$

This current rises to a peak at $\omega t = \pi$ (where $-\cos$ is largest) and falls back to zero at $\omega t = 2\pi - \theta_0$, where $\cos\omega t = \cos\theta_0$ again. There the current would have to go negative, so the diode turns off.

```formula
Switched on at $\theta_0$: peak $= \dfrac{V_m}{\omega L}(1 + \cos\theta_0)$, the diode conducts from $\theta_0$ to $2\pi - \theta_0$.
```

```example Worked example 4: switch closed at 2.5 ms
:::given
$v_s = 100\sin\omega t$, $\omega = 100\pi$ rad/s, $L = 31.83$ mH, a switch and a diode in series with $L$. The switch closes at $t = 2.5$ ms; initial current zero.
:::find
Peak inductor current in the first cycle.
:::idea Starting later leaves less of the positive half to build up current.
:::step $\omega L$
$314.16\times0.03183 = 10$ Ω
:::step Switching angle
$\theta_0 = \omega t = 100\pi\times0.0025 = \pi/4 = 45°$
:::step Peak $= (V_m/\omega L)(1 + \cos\theta_0)$
$(100/10)(1 + 0.707)$
:::answer
**17.07 A.**
:::remember **(V_m/ωL)(1 + cos θ₀).**
```

### Adding resistance

With $R$ in series with $L$, energy is lost in $R$, so the inductor cannot give back everything it stored. The current reaches zero a little **after** $\pi$ but **before** $2\pi$, at the extinction angle $\beta$ ($\pi < \beta < 2\pi$). The larger $\omega L/R$, the closer $\beta$ comes to $2\pi$. Pure $R$: $\beta = \pi$. Pure $L$: $\beta = 2\pi$ (the 360° case above).

## Charging a battery through a diode
<!-- exam: gate -->

A battery of voltage $E$ is charged from the ac supply through a diode and a current-limiting resistor $R$. The diode can conduct only while the supply is **higher** than the battery: $V_m\sin\theta > E$.

![Battery charging: the diode conducts only while the supply is above E](fig:pe2-battery)

```formula
- Turn-on angle: $\theta_1 = \sin^{-1}(E/V_m)$; turn-off angle $\theta_2 = \pi - \theta_1$; conduction angle $\pi - 2\theta_1$.
- Charging current: $i = \dfrac{V_m\sin\theta - E}{R}$ between $\theta_1$ and $\pi - \theta_1$.
- Average current:
$$I_{avg} = \frac{1}{2\pi R}\int_{\theta_1}^{\pi-\theta_1}(V_m\sin\theta - E)\,d\theta = \frac{1}{2\pi R}\Big[2V_m\cos\theta_1 - E(\pi - 2\theta_1)\Big]$$
- Power into the battery $= EI_{avg}$. PIV of the diode $= V_m + E$ (at the negative peak the supply and the battery add).
```

```example Worked example 5: 12 V battery from a 4:1 transformer
:::given
230 V, 50 Hz mains, 4:1 step-down transformer, half-wave diode charging a 12 V battery through 19.04 Ω.
:::find
Charging (average) current.
:::idea The diode opens only when the supply is above the battery.
:::step Secondary peak
$V_s = 230/4 = 57.5$ V; $V_m = 57.5\sqrt2 = 81.32$ V
:::step Turn-on angle
$\theta_1 = \sin^{-1}(12/81.32) = 8.49° = 0.148$ rad
:::step Bracket
$2\times81.32\times\cos8.49° - 12(\pi - 0.296) = 160.85 - 34.14 = 126.71$
:::step Divide by $2\pi R = 119.63$
$I_{avg} = 1.06$ A
:::answer
**About 1.06 A** (the nearest option in the GATE paper is 1.0 A).
:::remember **sin θ₁ = E/V_m.** Peak value of the secondary!
```

```example Worked example 6: battery of 50 V
:::given
$v_s = 100\sin(2\pi50t)$ V, ideal diode, $R = 10$ Ω, battery $V_{dc} = 50$ V.
:::find
Average diode current.
:::idea The same: conducts from θ₁ to 180° − θ₁.
:::step Turn-on angle
$\theta_1 = \sin^{-1}(50/100) = 30° = \pi/6$
:::step Bracket
$2\times100\times\cos30° - 50(\pi - \pi/3) = 173.21 - 104.72 = 68.49$
:::step Divide by $2\pi R = 62.83$
$I_{avg} = 1.09$ A
:::answer
**1.09 A.**
:::remember **I = [2V_m cos θ₁ − E(π − 2θ₁)]/2πR.**
```

## Which diodes conduct? Circuits with dc sources
<!-- exam: gate -->

When a circuit has several ideal diodes and dc sources, guess the states and check them. Two facts speed this up:

```remember
- An **on** diode has zero voltage across it and a forward (positive) current. An **off** diode has zero current and a reverse (negative) voltage.
- A **current source** must always find a path. If only one path is open, the diode on that path must conduct, whatever voltage it needs.
- Between two possible paths, the current takes the one that ends at the **lower** voltage: the diode to the higher voltage is then reverse biased.
```

```example Worked example 7: three diodes, a switch and three cells
:::given
Common bottom rail. A 10 V cell feeds a 4 A dc current source into node X. D2 goes from X to node Y, which a 20 V cell holds at 20 V. A 2 A dc current source goes from Y into node Z. Switch S connects Z to the bottom rail. D3 goes from Z to a 40 V cell. D1 goes from X to Z. All ideal.
:::find
Which diodes conduct with S ON and with S OFF.
:::idea A current source must have a way. Try the lowest voltage: there it will go, and this keeps the others shut.
:::step S ON: Z is held at 0 V
D3 has 0 V on its anode and 40 V on its cathode: **off**
:::step The 4 A from X can go through D1 (to Z, 0 V) or D2 (to Y, 20 V)
it takes D1, so X = 0 V and D2 (0 V anode, 20 V cathode) is **off**. Only D1 conducts.
:::step S OFF: the 2 A into Z has only one way out
through D3, so **D3 conducts** and Z = 40 V
:::step The 4 A from X can go through D1 (to 40 V) or D2 (to 20 V)
it takes D2, so X = 20 V and D1 (20 V anode, 40 V cathode) is **off**
:::answer
S ON: D1 conducts, D2 and D3 are off. S OFF: D1 is off, D2 and D3 conduct.
:::remember **Current takes the lowest end.** Then check each diode.
```

## How the exam asks it

### What GATE asks
<!-- exam: gate -->

```remember
- Diode (or SCR at $\alpha = 0$) + pure L: conducts 360°, $i = (V_m/\omega L)(1 - \cos\omega t)$, peak $2V_m/\omega L$.
- Switched on at $\theta_0$: peak $(V_m/\omega L)(1 + \cos\theta_0)$.
- Battery charging: $\theta_1 = \sin^{-1}(E/V_m)$, $I_{avg} = [2V_m\cos\theta_1 - E(\pi - 2\theta_1)]/(2\pi R)$.
- Diode states: a current source must find a path; the current takes the path to the lower voltage.
```

### What APSC asks
<!-- exam: apsc -->

APSC has asked the plainest case: a diode feeding a pure inductance conducts for **360°** (APGCL 2023, copied from GATE 2007).
