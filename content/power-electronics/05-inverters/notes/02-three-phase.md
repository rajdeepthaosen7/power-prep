## The three-phase bridge inverter

Six switches in three legs, fed from $V_{dc}$. Each leg's midpoint is a **pole** (a, b, c). The switches are fired in sequence every 60°. Two common modes:

## 180° conduction mode

Each switch conducts for **180°**; at any instant **three** switches are on (one in each leg).

- **Pole voltage** (pole to DC midpoint): a square wave $\pm V_{dc}/2$, all odd harmonics.
- **Line voltage** $v_{ab} = v_a - v_b$: a quasi-square wave of height $V_{dc}$, 120° wide.
- **Phase voltage** (star load, isolated neutral): a **six-step** wave with levels $\pm V_{dc}/3$ and $\pm2V_{dc}/3$.

```formula
$$V_{ph1,peak} = \frac{2V_{dc}}{\pi}, \qquad V_{L1,peak} = \frac{2\sqrt3V_{dc}}{\pi} = 1.1V_{dc}, \qquad V_{L1,rms} = 0.78V_{dc}$$
$$V_{ph,rms}(\text{total}) = \frac{\sqrt2}{3}V_{dc} = 0.471V_{dc}, \qquad V_{L,rms}(\text{total}) = \sqrt{\frac23}V_{dc} = 0.816V_{dc}$$
```

### Why the line voltage has no triplen harmonics

The 3rd harmonic of the three pole voltages: each pole is shifted by 120°, so its 3rd harmonic is shifted by $3\times120^\circ = 360^\circ$ — all three are **in phase**. Subtracting two equal in-phase components gives zero. So:

```remember
- **Pole voltages contain the 3rd harmonic; line voltages do not.** The star-load phase voltages (isolated neutral) do not either.
- The remaining harmonics are $6k \pm 1$: 5th, 7th, 11th, 13th…
- All outputs have half-wave symmetry → only odd harmonics.
```

![180° conduction: the phase voltage is a six-step wave](fig:pe5-six)

## 120° conduction mode

Each switch conducts for **120°**; at any instant only **two** switches are on (one upper, one lower, in different legs). So two load phases are in series across $V_{dc}$ and the third is open.

```example 120° mode power
:::given
600 V DC; star resistive load, 20 Ω per phase.
:::find
Load power.
:::step Two phases in series
$R = 40\ \Omega$
:::step Current
$600/40 = 15$ A
:::step Power
$600\times15 = 9$ kW
:::answer
9 kW, constant (it is always two phases in series).
```

```remember
- In 180° mode, a resistive star load sees $R + R/2 = 1.5R$ across $V_{dc}$ at every instant → power $= V_{dc}^2/1.5R$. Same load: $600^2/30 = 12$ kW.
- 120° mode needs a dead band but removes the risk of shoot-through (both switches of a leg on).
```

## PWM in three-phase inverters

With sinusoidal PWM (triangular carrier compared with sine references):

```remember
- The output voltage is controlled by the **modulation index** $m$ (ratio of sine to carrier peaks).
- Harmonics move to **high orders** around the carrier frequency on the **AC side**, which are easy to filter. (On the DC side, the current has high-frequency ripple.)
- Fundamental line voltage rms $= 0.612\,mV_{dc}$ for $m \le 1$.
```

## How the exam asks it

```remember
- 180°: three switches on; pole has 3rd harmonic, line does not; phase fundamental peak $2V_{dc}/\pi$.
- 120°: two switches on; two phases in series.
- Square-wave 3-phase outputs: only odd, non-triplen harmonics in the line voltage.
```

```watchout
- The phase fundamental ($2V_{dc}/\pi$) is the same as the pole fundamental; the line fundamental is $\sqrt3$ times larger.
```

**Typical GATE-style question:** In a three-phase inverter with 180° conduction, the rms line voltage is (A) 0.471 Vdc (B) 0.816 Vdc (C) 0.707 Vdc (D) Vdc. Answer: (B)
