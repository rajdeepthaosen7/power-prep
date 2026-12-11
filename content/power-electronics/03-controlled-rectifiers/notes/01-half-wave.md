## From diode rectifier to controlled rectifier

A **diode rectifier** turns AC into DC, but its output is fixed: a diode conducts as soon as it is forward biased. To **control** the DC output we use a **thyristor (SCR)** instead (Chapter 1). An SCR conducts only when it is forward biased **and** it has received a **gate pulse**. So by delaying the gate pulse we can choose how much of each cycle reaches the load.

```definition
- **Firing angle $\alpha$**: the delay, in electrical degrees, from the instant the SCR becomes forward biased (where a diode would start conducting) to the instant the gate pulse is given.
- **Conduction angle**: the part of the cycle for which the SCR conducts.
- A circuit that turns AC into variable DC this way is a **phase-controlled rectifier** (or **converter**). It is **line-commutated**: the SCR turns off naturally when the AC supply reverses its current.
```

Notation: $V_m$ = peak supply voltage $= \sqrt2V_{rms}$.

## Half-wave converter with a resistive load

One SCR in series with a resistor $R$ across the supply $v = V_m\sin\omega t$.

- From 0 to $\alpha$: SCR forward biased but not fired → off → $v_o = 0$.
- From $\alpha$ to $\pi$: SCR fired → on → $v_o = v$.
- At $\pi$ the voltage (and, for R load, the current) reaches zero → SCR turns off.
- From $\pi$ to $2\pi$: SCR reverse biased → off → $v_o = 0$.

The average output is the area under the sine from $\alpha$ to $\pi$, divided by $2\pi$:

```formula
$$V_{dc} = \frac{1}{2\pi}\int_\alpha^\pi V_m\sin\theta\,d\theta = \frac{V_m}{2\pi}(1 + \cos\alpha)$$
```

```example Half-wave output
:::given
230 V, 50 Hz; $\alpha = 60^\circ$; resistive load.
:::find
$V_{dc}$.
:::step Peak
$V_m = 230\times1.414 = 325.3$ V
:::step $\dfrac{V_m}{2\pi}$
$325.3/6.283 = 51.8$ V
:::step $1 + \cos60^\circ$
$1.5$
:::step Multiply
$51.8\times1.5 = 77.7$ V
:::answer
About 78 V. (At $\alpha = 0$ it would be $V_m/\pi = 103.5$ V, the diode value.)
```

```remember
- $\alpha = 0$ → $V_{dc} = V_m/\pi$ (maximum, like a diode). $\alpha = 180^\circ$ → 0.
- With an R load the output never goes negative.
```

## Half-wave with an inductive (RL) load

An inductor opposes any change in current. So when the supply voltage passes through zero at $\pi$, the current is **still flowing**; the inductor keeps the SCR conducting into the negative half-cycle until its stored energy is used up, at an angle $\beta > \pi$ (the **extinction angle**). During $\pi$ to $\beta$ the output voltage is **negative**, which lowers the average:

```formula
$$V_{dc} = \frac{V_m}{2\pi}(\cos\alpha - \cos\beta)$$
```

## The free-wheeling diode

```definition
A **free-wheeling diode (FWD)** is connected **across the load** (anti-parallel: cathode to the load's + side).
```

When the supply goes negative, the load's + side would go below its − side. The FWD then becomes forward biased and **carries the load current** in a closed loop (inductor → load → diode), and the SCR turns off. So:

- the load voltage is clamped at about **0** instead of going negative → $V_{dc}$ is **higher** (back to $\frac{V_m}{2\pi}(1+\cos\alpha)$);
- the load current becomes smoother (it keeps "free-wheeling");
- the supply no longer has to take back the inductor's energy, so the **input power factor improves**;
- the SCR is relieved of current during the negative half.

```remember
- A FWD conducts the load current **during the free-wheeling period** (when the supply voltage would make the load voltage negative).
- With a FWD the instantaneous load voltage is always **≥ 0** and the load current always **≥ 0** (one-quadrant operation).
- A FWD matters only for an **inductive** load. With a purely **resistive** load the current falls to zero with the voltage, so the FWD never carries any current.
```

## How the exam asks it

```remember
- SCR needs forward bias + gate pulse; firing angle $\alpha$ is measured from the diode's natural turn-on point.
- Half-wave, R load: $V_{dc} = \dfrac{V_m}{2\pi}(1+\cos\alpha)$.
- RL load: conduction continues past $\pi$ → negative output portion → lower $V_{dc}$.
- FWD across load: no negative output, better input pf, carries current during free-wheeling; useless with R load.
```

```watchout
- Do not use $\cos\alpha$ alone for a half-wave R-load converter; it is $(1 + \cos\alpha)$.
- $V_m$ is the **peak** voltage: $\sqrt2\times$ rms.
```

**Typical GATE-style question:** A single-phase half-wave controlled rectifier with a resistive load is fired at α = 90°. Its average output (Vm = peak) is (A) Vm/π (B) Vm/2π (C) 0 (D) 2Vm/π. Answer: (B), because Vdc = Vm(1 + cos α)/2π.
