## Chopper feeding a current: average voltage and power

When a chopper feeds a **constant current** load (a large inductor, a battery charger with a big L, or an ideal current source), the current stays at $I$ and the voltage is a pulse wave. Then:

```formula
$$V_{avg} = \frac{1}{T}\int_0^T v\,dt, \qquad P = V_{avg}\times I$$
```

```example Average voltage from a pulse pattern
:::given
A chopper on 20 V applies 20 V to a 5 A current source for 6 µs of every 10 µs period, and 0 V for the rest.
:::find
Average voltage and power.
:::step Duty $= 6/10$
$0.6$
:::step $V_{avg} = 0.6\times20$
$12$ V
:::step $P = 12\times5$
$60$ W
:::answer
12 V, 60 W.
```

## Charging a battery

With an inductor large enough for constant current and a battery of emf $E$ in the load, the average inductor voltage is zero, so the average voltage across (battery + its resistance $R$) equals the chopper's average output:

```formula
$$DV_s = E + IR \ \Rightarrow\ I = \frac{DV_s - E}{R}$$
```

```example Battery charging current
:::given
Buck chopper, $V_s = 20$ V, $D = 0.4$; load: 5 V battery in series with 3 Ω.
:::find
Charging current.
:::step Average output $0.4\times20$
$8$ V
:::step $I = (8 - 5)/3$
$1$ A
:::answer
1 A.
```

## Continuous and discontinuous conduction

```remember
- **Continuous conduction (CCM):** inductor current never reaches zero; the formulas above hold.
- **Discontinuous (DCM):** at light load or small L, the current falls to zero for part of the cycle; then the output rises above $DV_s$ in a buck converter.
- Ripple in the inductor current is smaller with larger L and higher frequency.
```

## Thyristor choppers and forced commutation

A thyristor cannot be turned off by its gate. In a DC circuit the current never naturally passes through zero, so a **commutation circuit** is needed: a pre-charged **capacitor** (with an auxiliary thyristor) is switched across the main thyristor to reverse-bias it.

With a constant load current $I_L$ the capacitor discharges linearly, and the main thyristor stays reverse biased until the capacitor voltage reaches zero:

```formula
$$t_c = \frac{CV_c}{I_L} \qquad\text{(circuit turn-off time)}$$
For successful commutation: $t_c > t_q$ (the thyristor's own turn-off time).
```

```example Turn-off time available
:::given
Commutating capacitor 10 µF charged to 50 V; load current 10 A.
:::find
Turn-off time available.
:::step $CV = 10\times10^{-6}\times50$
$5\times10^{-4}$ C
:::step Divide by 10 A
$50\ \mu$s
:::answer
50 µs.
```

```remember
Satisfactory turn-off needs **circuit turn-off time > device turn-off time**. Today MOSFETs and IGBTs (self-commutated) have replaced thyristors in choppers.
```

## How the exam asks it

```remember
- Constant-current load: $P = V_{avg}I$.
- Battery charging: $I = (DV_s - E)/R$.
- Forced commutation: $t_c = CV/I$; need $t_c > t_q$.
```

```watchout
- Use the **average** voltage, not the peak, for power with a constant current.
```

**Typical GATE-style question:** A step-down chopper feeds a constant current of 10 A from 200 V at duty ratio 0.4. The average source current is (A) 10 A (B) 4 A (C) 25 A (D) 6 A. Answer: (B)
