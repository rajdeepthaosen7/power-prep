## Ratings of a circuit breaker

A breaker has to do three hard jobs during a fault: **break** the fault current, **make** (close onto) a fault, and **carry** the fault current for a short time without damage. Each has a rating.

## 1. Breaking capacity (breaking current)

```definition
**Symmetrical breaking current:** the rms value of the AC component of the current that the breaker can break at the instant the contacts separate.
**Breaking capacity** (in MVA):
$$\text{Breaking capacity} = \sqrt3\times V_{line}\times I_{break}\ \ \text{(3-phase)}$$
with $V$ in kV and $I$ in kA giving MVA.
```

**Asymmetrical breaking current:** when the DC offset is still present at contact separation, the rms of the total current is larger.

```formula
$$I_{asym} = \sqrt{I_{ac}^2 + I_{dc}^2}$$
Rough rule: asymmetrical breaking current ≈ 1.2–1.4 × symmetrical.
```

## 2. Making capacity

When a breaker closes onto an existing fault, the first peak of the current is the largest (full DC offset, doubling effect). The breaker must withstand the electromagnetic forces of this peak.

```formula
$$\text{Making current (peak)} = 2.55\times\text{symmetrical breaking current (rms)}$$
$2.55 = \sqrt2\times1.8$: $\sqrt2$ for the peak, 1.8 for the doubling effect allowing some decay.
```

```remember
Making current is always quoted as a **peak** value; breaking current as an **rms** value.
```

![The first peak of an asymmetrical fault current sets the making capacity](fig:c-ps16-making)

## 3. Short-time rating

The breaker must **carry** the fault current for a short time (1 s or 3 s) while other breakers clear the fault, without being damaged by heat. Written as the last figure of the rating, e.g. "3 s".

## 4. Normal current rating

The rms current the breaker can carry continuously without overheating, e.g. 1200 A.

```example Ratings from a nameplate
:::given
A 3-phase, 33 kV oil circuit breaker rated 1200 A, 2000 MVA, 3 s.
:::find
Rated normal current, symmetrical breaking current, making current, short-time rating.
:::step Rated normal current (directly from the nameplate)
$1200$ A
:::step Symmetrical breaking current $= \text{MVA}/(\sqrt3V)$
$\dfrac{2000}{\sqrt3\times33} = \dfrac{2000}{57.16} = 35$ kA (rms)
:::step Making current $= 2.55\times I_{break}$
$2.55\times35 = 89.3$ kA (peak)
:::step Short-time rating
$35$ kA for $3$ s
:::answer
**Normal 1200 A; breaking 35 kA rms; making 89.3 kA peak; short time 35 kA for 3 s.**
```

```watchout
- Do not confuse the **normal current** (1200 A) with the **breaking current** (35 kA).
- Use $\sqrt3$ for three-phase breakers; for single-phase, MVA = $V\times I$.
```

## Choosing breaker ratings from a fault study

The fault MVA at a bus (from the short-circuit study) decides the breaking capacity needed:

```formula
$$\text{Fault MVA} = \frac{\text{Base MVA}}{X_{pu,\ th}}$$
The breaker at that bus must have breaking capacity **at least** this value.
```

```example Breaker for a bus
:::given
Base 100 MVA, Thevenin reactance at the bus $0.05$ pu, voltage 33 kV.
:::find
Breaking capacity and breaking current needed.
:::step Fault MVA $= 100/0.05$
$2000$ MVA
:::step Breaking current $= 2000/(\sqrt3\times33)$
$35$ kA
:::answer
Choose a breaker of at least **2000 MVA (35 kA)** breaking capacity.
```

## How the exam asks it

```remember
- Breaking capacity (MVA) $= \sqrt3 \times$ rated kV $\times$ breaking current (kA).
- **Making current = 2.55 × symmetrical breaking current** (rms).
- Short-time rating: current carried for 1 s (or 3 s) without damage.
```

**Typical GATE-style question:** *"A breaker has a symmetrical breaking current of 20 kA. Its making current is…"* $2.55 \times 20 =$ **51 kA**.
