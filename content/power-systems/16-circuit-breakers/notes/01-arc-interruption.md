## What a circuit breaker does

```definition
**Circuit breaker:** a switch that can **make and break** a circuit both in **normal** conditions and in **fault** conditions, by hand or automatically (on a trip signal from a relay).
```

Inside it, there are two contacts. Normally they are closed. When the trip coil is energised (chapter 15), a spring or other mechanism pulls the moving contact away from the fixed one.

Pulling two contacts apart sounds easy. The hard part is that the current does not want to stop.

## The arc

**Why the current keeps flowing.** As the contacts start to part, they touch over a smaller and smaller area. The whole current squeezes through that tiny spot, its resistance heats it white-hot, and metal and gas there begin to break into ions and free electrons. At the same time the gap is still tiny, so even a modest voltage across it gives a huge electric field, which pulls electrons straight out of the contact surface. The gap fills with charged particles and conducts. This glowing, conducting column of gas is the **arc**, and it runs at thousands of degrees.

![Contacts parting: the arc carries the current across the gap](fig:c-ps16-contacts)

The breaker must "kill" the arc. Two things decide whether the arc survives:

```remember
Arc is maintained by:
- the **potential difference** between the contacts (it drives the arc current);
- **ionised particles** between the contacts.
The breaker must either make the arc resistance very high, or wait for a **current zero** and then make the gap strong enough before the voltage comes back.
```

So every way of putting out an arc does one of these: removes the ions (cooling, blowing them away, letting them recombine) or stretches the gap so the voltage is too weak to drive current across it.

## Two methods of arc extinction

**1. High resistance method:** the arc resistance is raised quickly (by cooling, lengthening and splitting the arc) until the current falls to a value that cannot maintain it.

Why only for DC and low power? A DC current never passes through zero by itself, so the breaker has to **force** it down. All the energy stored in the circuit's inductance, $\frac12LI^2$, has to be burnt in the arc while it is being forced down, and that is a lot of heat. Used only in **low-power DC breakers and air-break breakers**.

**2. Low resistance (current zero) method:** used in all AC breakers. An AC current passes through **zero** twice every cycle. At a current zero, no energy is being fed into the arc, so it naturally goes out for a moment. The breaker does not fight the current at all; it only has to stop the arc from **restarting**. It must **de-ionise** the gap fast, so that the returning voltage cannot restart the arc. AC is far kinder to a breaker, which is one reason AC switchgear is so much cheaper than HVDC switchgear (chapter 17).

Two theories describe this:
- **Slepian's theory:** a race between the rate at which the gap recovers its dielectric strength and the rate at which the restriking voltage rises. If the strength always stays ahead, the arc stays out.
- **Cassie's / energy balance theory:** the arc goes out if the heat removed is more than the heat produced.

![After a current zero, the gap's strength and the returning voltage race each other](fig:c-ps16-race)

## Restriking voltage and recovery voltage

```definition
- **Restriking voltage (transient recovery voltage, TRV):** the high-frequency transient voltage that appears across the contacts **just after** current zero. It is caused by the line's inductance and capacitance ringing together.
- **Recovery voltage:** the normal-frequency (50 Hz) rms voltage that appears across the contacts **after** the transient has died out.
- **Rate of rise of restriking voltage (RRRV):** the slope of the TRV, in kV/µs. The higher the RRRV, the harder the breaker's job.
```

**Where the TRV comes from.** Picture a breaker clearing a fault at its own terminals. The circuit is the source inductance $L$, plus a small stray capacitance $C$ across the contacts (bushings, windings, the breaker itself).

1. A fault circuit is almost pure inductance, so the current lags the voltage by 90°. When the current passes through zero, the source voltage is at its **peak**, $V_m$.
2. Just before current zero, the arc is a near short circuit, so the voltage across $C$ (and across the contacts) is almost zero.
3. The arc goes out. Now $V_m$ drives current through $L$ into $C$. An $L$ and $C$ charged from a step voltage ring: $v_C = V_m(1 - \cos\omega_nt)$, with $\omega_n = 1/\sqrt{LC}$.
4. This swings from 0 up to $2V_m$ and back. The "overshoot" happens because the current built up in $L$ keeps flowing after $v_C$ reaches $V_m$, just as a swing goes past its lowest point.

![The circuit that rings after current zero, and the voltage across the contacts](fig:c-ps16-trvckt)

From $v_C = V_m(1 - \cos\omega_nt)$, the slope is $V_m\omega_n\sin\omega_nt$. It is largest when $\sin\omega_nt = 1$:

```formula
Natural frequency of the TRV:
$$f_n = \frac{1}{2\pi\sqrt{LC}}$$
Peak TRV (no damping) $= 2V_m$, reached at $t = \pi\sqrt{LC}$ (half a natural period).
$$\text{RRRV}_{max} = \frac{V_m}{\sqrt{LC}} = 2\pi f_nV_m, \qquad \text{RRRV}_{average} = \frac{2V_m}{\pi\sqrt{LC}} = 4f_nV_m$$
```

The average form is the peak ($2V_m$) divided by the time to reach it ($\pi\sqrt{LC}$). Notice that a **small $C$** makes $f_n$ large and the TRV very steep: the harder case for the breaker.

```example Natural frequency of restriking voltage
The inductance up to the breaker is $\given{L = 6\ \text{mH}}$ and the stray capacitance is $\given{C = 0.01\ \mu\text{F}}$. Find the natural frequency of the restriking voltage.
:::given $L = 6$ mH, $C = 0.01\ \mu$F
:::find $f_n$
:::idea When the arc goes out, the energy swings between the line's L and the small C, very quickly.
:::step Product $LC$
$6\times10^{-3}\times0.01\times10^{-6} = 6\times10^{-11}$
:::step $\sqrt{LC}$
$7.75\times10^{-6}$ s
:::step $f_n = 1/(2\pi\sqrt{LC})$
$\dfrac{1}{2\pi\times7.75\times10^{-6}} = 20.5$ kHz
:::answer $\ans{f_n \approx 20.5\ \text{kHz}}$
:::more **A spring suddenly let go:** small mass (C), stiff spring: very quick trembling.

**Wrong turns**
- 1/√(LC) = 129,000 as hertz: rad/s ✓.
- µ forgotten.
- 50 Hz thought to matter.

**Half a swing:** 24.3 µs ✓ time to the peak (next example).

**What makes it slower (good)?** More C: a capacitor across the breaker ✓: 0.04 µF: half the frequency.

**Where is it high?** Short-line fault: some km of line: sawtooth with 100 kHz ✓: hardest duty for gas breakers.

**Damping by a resistor across the contacts:** R = ½√(L/C) = 387 Ω: no overshoot at all ✓: "critical value for resistance switching": the usual third part of this question.

**Typical:** 132 kV: some kHz; low voltage: 100 kHz.

**Meaning:** race between voltage and insulation regrowth ✓ (Slepian).
:::remember **f = 1/(2π√(LC)).**
```

```example Peak TRV and RRRV
Use the same $\given{L = 6\ \text{mH}}$ and $\given{C = 0.01\ \mu\text{F}}$ on a $\given{132\ \text{kV}}$ system. Find the peak restriking voltage, the time to reach it, and the average and maximum RRRV.
:::given $\sqrt{LC} = 7.75\ \mu$s, 132 kV line
:::find peak TRV, time, RRRV
:::idea The voltage swings over its goal and reaches twice the peak. How steeply it climbs decides whether the arc comes back.
:::step Peak phase voltage $V_m = 132\times\sqrt2/\sqrt3$
$107.8$ kV
:::step Peak TRV $= 2V_m$
$215.6$ kV
:::step Time to peak $= \pi\sqrt{LC}$
$24.3\ \mu$s
:::step Average RRRV $= 215.6/24.3$
$8.87$ kV/µs
:::step Maximum RRRV $= V_m/\sqrt{LC} = 107.8/7.75$
$13.9$ kV/µs
:::answer $\ans{215.6\ \text{kV in } 24.3\ \mu\text{s};\ \text{RRRV } 8.9\ \text{(average)},\ 13.9\ \text{kV}/\mu\text{s (max)}}$
:::more **The gap must heal faster than the pressure returns.**

**Wrong turns**
- 132√2 = 187: line voltage ✓.
- 2 · 76.2: rms.
- Average and maximum exchanged.

**Formula:** v = V_m(1 − cos ωt) ✓: steepest at a quarter swing: 12.2 µs.

**First pole to clear:** factor 1.5 (unearthed fault) ✓: 323 kV: "in which phase is the stress highest?": the first.

**Modifiers in exam sums:** × 1.5 for first pole; × sin φ for pf of the fault: e.g. pf 0.4: sin φ = 0.917; × 0.9 armature reaction ✓: all multiplied.

**With these:** 107.8 · 1.5 · 0.917 · 0.9 = 133 kV active recovery voltage.

**Can a breaker stand it?** SF₆ regains at tens of kV/µs; oil 2 to 5; air blast high with resistor ✓.

**Halve RRRV:** C four times.
:::remember **TRV = 2V_m, after π√(LC).** Phase peak!
```

**Resistance switching** tames the TRV: a resistor connected across the contacts damps the $LC$ ringing, so the voltage rises more slowly and overshoots less. With $R = \frac12\sqrt{L/C}$ the ringing is critically damped and the overshoot disappears. For the circuit above, $\sqrt{L/C} = \sqrt{6\times10^{-3}/10^{-8}} = 775\ \Omega$, so $R \approx 387\ \Omega$.

![Restriking voltage after the arc is interrupted at current zero](fig:c-ps16-restrike)

## Problem cases

**Current chopping:** in breakers with very strong de-ionisation (air-blast, vacuum), a **small inductive current** (such as the no-load current of a transformer) may be forced to zero **before** its natural zero. The current in an inductor cannot stop instantly. With the arc gone, the only place for that current to go is the stray capacitance. All the magnetic energy, $\frac12Li^2$, is poured into $C$:

$$\tfrac12Li^2 = \tfrac12CV^2$$

```formula
$$V = i\sqrt{\frac LC}$$
Remedy: **resistance switching** (a resistor across the contacts) damps it.
```

Because $L$ (a transformer's magnetising inductance) is large and $C$ is small, $\sqrt{L/C}$ is huge, and even a couple of amperes chopped can give a dangerous voltage.

```example Overvoltage from current chopping
A breaker chops a magnetising current of $\given{2\ \text{A}}$. The magnetising inductance is $\given{10\ \text{H}}$ and the stray capacitance $\given{0.01\ \mu\text{F}}$. Find the voltage across the contacts.
:::given $i = 2$ A, $L = 10$ H, $C = 0.01\ \mu$F
:::find $V$
:::idea The current is cut off before zero. Its energy in the coil has nowhere to go but into the tiny C.
:::step $L/C = 10/10^{-8}$
$10^9\ \Omega^2$
:::step $\sqrt{L/C}$
$31\,623\ \Omega$
:::step $V = 2\times31\,623$
$63.2$ kV
:::answer $\ans{V \approx 63\ \text{kV}}$ from just 2 A
:::more **A door slammed on running water:** hammer in the pipe.

**Wrong turns**
- L di/dt: unknown di/dt.
- C/L.
- 2 · √10⁹ in volts right, but kV forgotten.

**Energy:** ½ · 10 · 4 = 20 J: tiny, but in 10 nF ✓.

**Which breakers chop?** Vacuum and air blast: they blow equally hard at small currents ✓; oil and SF₆ less, since their blast comes from the arc itself.

**Which loads?** Unloaded transformers, reactors, motors at start ✓.

**Real value is lower:** arc restrikes at some kV, several times: series of needles: hard for winding insulation.

**Cures:** opening resistor, surge arrester, RC snubber ✓; vacuum contacts of Cu-Cr: chop only 3 to 5 A.

**Voltage ~ i:** 4 A: 126 kV.

**Capacitive switching** is the brother: restrikes give 3, 5 times V_m ✓: other mechanism.
:::remember **½Li² = ½CV² → V = i√(L/C).** Cure: opening resistor.
```

![Current chopping: the current is forced to zero early and the inductor's energy rings into C](fig:c-ps16-chop)

**Capacitive current breaking:** opening an unloaded line or a capacitor bank. Capacitor current leads the voltage by 90°, so at current zero the voltage is at its peak, and the capacitor is left charged at $+V_m$ with nowhere to discharge. Half a cycle later the supply side has swung to $-V_m$. The gap now holds $V_m - (-V_m) = 2V_m$. If the gap breaks down (**restrike**), the line voltage swings around the new supply value and can build up further, to $3V_m$ and more. Breakers with very fast dielectric recovery (vacuum, SF$_6$) avoid restrikes.

![Breaking a capacitive current leaves 2Vm across the gap half a cycle later](fig:c-ps16-capacitive)

## Times in breaker operation

```remember
- **Opening time:** from energising the trip coil to the **parting of the contacts**.
- **Arcing time:** from contact parting to **final arc extinction**.
- **Total break time (interrupting time):** opening time + arcing time = from **trip coil energised** to **arc extinction**. Modern EHV breakers: 2–3 cycles.
- **Auto-reclosing:** most line faults are temporary (lightning, birds). The breaker opens and recloses automatically after a dead time.
```

Why a dead time before reclosing? The fault arc on the line (not in the breaker) also needs time for its hot, ionised air to cool and drift away. Reclose too soon and the fault simply strikes again.

## How the exam asks it

```remember
- AC arcs are put out at a **current zero**; the gap must then recover faster than the voltage rises.
- RRRV $\approx$ peak restriking voltage ÷ time; natural frequency $f_n = 1/(2\pi\sqrt{LC})$.
- Peak restriking voltage up to **2 ×** peak recovery voltage.
- **Current chopping** (breaking small inductive currents early) causes overvoltage $i\sqrt{L/C}$; cured with resistance switching.
- High resistance method (DC breakers, low-voltage); low resistance / current zero method (AC high-voltage).
```

**Typical GATE-style question:** *"In a circuit breaker, the arc is interrupted at…"* **A natural current zero.**
