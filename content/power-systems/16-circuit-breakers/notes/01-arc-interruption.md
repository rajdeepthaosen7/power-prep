## What a circuit breaker does

```definition
**Circuit breaker:** a switch that can **make and break** a circuit both in **normal** conditions and in **fault** conditions, by hand or automatically (on a trip signal from a relay).
```

Inside it, there are two contacts. Normally they are closed. When the trip coil is energised, a spring or other mechanism pulls the moving contact away from the fixed one.

## The arc

When the contacts start to separate under current, the current does not stop at once. The small contact area gets very hot, the medium between the contacts **ionises**, and current keeps flowing through this ionised gas. This conducting path is the **arc**.

The breaker must "kill" the arc. Two things decide whether the arc survives:

```remember
Arc is maintained by:
- the **potential difference** between the contacts (it drives the arc current);
- **ionised particles** between the contacts.
The breaker must either make the arc resistance very high, or wait for a **current zero** and then make the gap strong enough before the voltage comes back.
```

## Two methods of arc extinction

**1. High resistance method:** the arc resistance is raised quickly (by cooling, lengthening and splitting the arc) until the current falls to a value that cannot maintain it. Energy is wasted in the arc. Used only in **low-power DC breakers and air-break breakers**.

**2. Low resistance (current zero) method:** used in all AC breakers. An AC current passes through **zero** twice every cycle. At a current zero the arc naturally goes out for a moment. The breaker must then **de-ionise** the gap fast, so that the returning voltage cannot restart the arc.

Two theories describe this race:
- **Slepian's (energy) theory:** a race between the rate at which the gap recovers its dielectric strength and the rate at which the restriking voltage rises.
- **Cassie's / energy balance theory:** the arc goes out if the heat removed is more than the heat produced.

## Restriking voltage and recovery voltage

```definition
- **Restriking voltage (transient recovery voltage, TRV):** the high-frequency transient voltage that appears across the contacts **just after** current zero. It is caused by the line's inductance and capacitance ringing together.
- **Recovery voltage:** the normal-frequency (50 Hz) rms voltage that appears across the contacts **after** the transient has died out.
- **Rate of rise of restriking voltage (RRRV):** the slope of the TRV, in kV/µs. The higher the RRRV, the harder the breaker's job.
```

```formula
Natural frequency of the TRV:
$$f_n = \frac{1}{2\pi\sqrt{LC}}$$
Peak TRV (no damping) reaches about **twice** the peak system voltage.
$$\text{RRRV (max)} = \frac{2V_m}{\pi\sqrt{LC}}\ \text{(approx.)} = 4f_nV_m$$
```

```example Natural frequency of restriking voltage
:::given
Inductance up to the breaker $L = 6$ mH, stray capacitance $C = 0.01$ µF.
:::find
Natural frequency of the restriking voltage.
:::step Product $LC$
$6\times10^{-3}\times0.01\times10^{-6} = 6\times10^{-11}$
:::step $\sqrt{LC}$
$7.75\times10^{-6}$ s
:::step $f_n = 1/(2\pi\sqrt{LC})$
$\dfrac{1}{2\pi\times7.75\times10^{-6}} = 20.5$ kHz
:::answer
**About 20.5 kHz.**
```

![Restriking voltage after the arc is interrupted at current zero](fig:c-ps16-restrike)

## Problem cases

**Current chopping:** in breakers with very strong de-ionisation (air-blast, vacuum), a **small inductive current** (such as the no-load current of a transformer) may be forced to zero **before** its natural zero. The energy stored in the inductance, $\frac12Li^2$, then goes into the capacitance and gives a high overvoltage:

```formula
$$V = i\sqrt{\frac LC}$$
Remedy: **resistance switching** (a resistor across the contacts) damps it.
```

**Capacitive current breaking:** opening an unloaded line or a capacitor bank. After current zero, the capacitor stays charged at peak voltage while the supply side swings to the opposite peak: up to $2V_m$ across the contacts. If the gap breaks down (**restrike**), the voltage can build up further. Breakers with very fast dielectric recovery (vacuum, SF$_6$) avoid restrikes.

## Times in breaker operation

```remember
- **Opening time:** from energising the trip coil to the **parting of the contacts**.
- **Arcing time:** from contact parting to **final arc extinction**.
- **Total break time (interrupting time):** opening time + arcing time = from **trip coil energised** to **arc extinction**. Modern EHV breakers: 2–3 cycles.
- **Auto-reclosing:** most line faults are temporary (lightning, birds). The breaker opens and recloses automatically after a dead time.
```

## How the exam asks it

```remember
- AC arcs are put out at a **current zero**; the gap must then recover faster than the voltage rises.
- RRRV $\approx$ peak restriking voltage ÷ time; natural frequency $f_n = 1/(2\pi\sqrt{LC})$.
- Peak restriking voltage up to **2 ×** peak recovery voltage.
- **Current chopping** (breaking small inductive currents early) causes overvoltage; cured with resistance switching.
- High resistance method (DC breakers, low-voltage); low resistance / current zero method (AC high-voltage).
```

**Typical GATE-style question:** *"In a circuit breaker, the arc is interrupted at…"* **A natural current zero.**
