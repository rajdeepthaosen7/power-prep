## Why commutation is needed

A conducting SCR cannot be turned off from its gate. To turn it off, its anode current must be brought **below the holding current** and then a **reverse voltage** must be kept across it long enough for the stored charge to recombine. Turning an SCR off is called **commutation**.

```definition
- **Device turn-off time** $t_q$: the time from the instant the anode current reaches zero until the SCR can again block a forward voltage without turning on. It is a property of the SCR (about 10–200 μs).
- **Circuit turn-off time** $t_c$: the time **for which the SCR is reverse biased by the commutation circuit** (after its current has become zero). It is a property of the circuit.
- Satisfactory turn-off needs $t_c > t_q$ (with a safety margin).
```

## Natural and forced commutation

```remember
- **Natural (line) commutation**: on an ac supply the anode current falls to **zero** by itself every half cycle and the supply then applies a reverse voltage. Used in controlled rectifiers, ac voltage controllers, cycloconverters. Natural commutation happens when the **anode current becomes zero** (and reverses the voltage).
- **Forced commutation**: on a dc supply the current never falls to zero by itself, so an extra **commutation circuit** (capacitor, inductor, auxiliary SCR) forces it to zero. Used in choppers and thyristor inverters. A force-commutated **current source inverter** uses **capacitors** for commutation.
```

```remember
| Class | Name | How it works |
|---|---|---|
| A | Self (load) commutation, by resonating the load | series LC with the load; the current rings to zero |
| B | Self commutation by an LC circuit (resonant pulse) | LC across the SCR rings and reverses the current through it |
| C | Complementary commutation | firing one SCR turns off another through a capacitor |
| D | Impulse (auxiliary SCR) commutation | a charged capacitor switched across the SCR by an auxiliary SCR |
| E | External pulse commutation | a pulse from an outside source |
| F | Line (natural) commutation | the ac supply |
```

## Series LC turn-off (class A): how long does the SCR conduct?

Put an SCR in series with $L$ and $C$ on a dc source $V$, capacitor uncharged. When fired, the current is a half sine:

```formula
$$i(t) = V\sqrt{\frac{C}{L}}\,\sin\omega_0t,\qquad \omega_0 = \frac{1}{\sqrt{LC}}$$
- The current returns to zero at $\omega_0t = \pi$, i.e. after $t = \pi\sqrt{LC}$. The SCR then turns off (current cannot reverse through it).
- Peak current $V\sqrt{C/L}$; the capacitor ends charged to $2V$.
```

```example Worked example 1: conduction time of a series LC circuit
An SCR in series with $L = \dfrac{100}{\pi}\ \mu\text{H}$ and $C = \dfrac{100}{\pi}\ \mu\text{F}$ is fired once on 15 V dc. The capacitor starts uncharged and the latching and holding currents are zero. How long does it conduct?
:::given $\given{L = (100/\pi) \times 10^{-6}}$ H, $\given{C = (100/\pi) \times 10^{-6}}$ F
:::find conduction time
:::step $LC$.
$\left(\dfrac{100}{\pi}\right)^2 \times 10^{-12}$
:::step $\sqrt{LC}$.
$\dfrac{100}{\pi} \times 10^{-6}$ s
:::step Half cycle $\pi\sqrt{LC}$.
$\pi \times \dfrac{100}{\pi} \times 10^{-6} = 100 \times 10^{-6}$ s
:::answer $\ans{100\ \mu\text{s}}$
The 10 μs gate pulse and the 15 V do not change the time.
```

## Anti-parallel diode across a thyristor

If a diode is connected in anti-parallel with an SCR, the reverse voltage across the SCR during turn-off is only the diode's forward drop (about 1 V). With so little reverse voltage the stored charge is removed slowly: the **turn-off time increases**, but the reverse current and so the **turn-off power loss decrease**.

## How the exam asks it

- Commutation = bringing the current below $I_H$ and holding a reverse voltage.
- Circuit turn-off time: time the circuit keeps the SCR reverse biased; must exceed the device turn-off time.
- Natural (line) commutation on ac; forced commutation on dc (classes A–E).
- Series LC: conducts for $\pi\sqrt{LC}$.

**Typical GATE-style question:** For an SCR to turn off reliably, the circuit turn-off time must be (A) less than the SCR turn-off time t_q (B) greater than t_q (C) equal to the turn-on time (D) zero. Answer: (B)
