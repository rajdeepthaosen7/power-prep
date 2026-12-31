## Ratings of a circuit breaker

A breaker has to do three hard jobs during a fault: **break** the fault current, **make** (close onto) a fault, and **carry** the fault current for a short time without damage. Each job stresses the breaker in a different way, so each has its own rating:
- breaking stresses the arc-quenching medium (note 01), and depends on the **rms** current being interrupted;
- making stresses the contacts and frame mechanically, because magnetic forces between conductors grow with the **square of the instantaneous** current, so the **peak** matters;
- carrying stresses everything thermally, and heat depends on $I^2t$.

## 1. Breaking capacity (breaking current)

```definition
**Symmetrical breaking current:** the rms value of the AC component of the current that the breaker can break at the instant the contacts separate.
**Breaking capacity** (in MVA):
$$\text{Breaking capacity} = \sqrt3\times V_{line}\times I_{break}\ \ \text{(3-phase)}$$
with $V$ in kV and $I$ in kA giving MVA.
```

The $\sqrt3\,VI$ is the same three-phase power formula as for any load. The MVA figure is not power that flows anywhere; it is a convenient single number that combines "how much current" with "at what voltage", because a breaker that breaks 30 kA at 11 kV has a much easier job than one breaking 30 kA at 400 kV.

**Asymmetrical breaking current:** chapter 13 showed that a fault current starts with a DC offset that decays over a few cycles. If the contacts part before it has died away, the breaker sees both parts. A DC part and an AC part add "at right angles" in an rms sense (the average of their product over a cycle is zero), so:

```formula
$$I_{asym} = \sqrt{I_{ac}^2 + I_{dc}^2}$$
Rough rule: asymmetrical breaking current ≈ 1.2–1.4 × symmetrical.
```

```example Asymmetrical breaking current
At contact separation the AC component is $\given{20\ \text{kA}}$ rms and the DC component is $\given{15\ \text{kA}}$. Find the asymmetrical breaking current.
:::given $I_{ac} = 20$ kA, $I_{dc} = 15$ kA
:::find $I_{asym}$
:::idea Steady and swinging parts heat independently, so add their squares.
:::step $\sqrt{20^2 + 15^2} = \sqrt{625}$
$25$ kA
:::answer $\ans{I_{asym} = 25\ \text{kA}}$, which is 1.25 times the symmetrical value
:::more **A wave riding on a sinking platform:** heat of both adds up.

**Wrong turns**
- 35: simple sum.
- 15√2 for dc: dc's rms is itself ✓.
- 13.2: minus.

**3-4-5** ✓.

**dc share in percent:** 15/(20√2) = 53% ✓: that is how standards name it: "percent dc at contact separation": from e^(−t/45 ms): 53% after 29 ms.

**Slower breakers** see less dc: easier for them ✓; quick ones (2 cycles) must bear more.

**Largest peak at that time:** 20√2 + 15 = 43.3 kA.

**Near generators:** dc can exceed the ac peak: no current zero for some cycles ✓: generator breakers are special.

**In MVA:** rating is always by the symmetrical part.

**In one phase only:** others have other dc parts.
:::remember **√(I_ac² + I_dc²).**
```

## 2. Making capacity

When a breaker closes onto an existing fault, the first peak of the current is the largest (full DC offset, doubling effect). The breaker must withstand the electromagnetic forces of this peak.

**Where the 2.55 comes from.** The symmetrical current has rms value $I$, so its peak is $\sqrt2I$. With full DC offset, the first peak would be twice that, $2\sqrt2I$, if nothing decayed. But the DC part starts to decay before the first peak, about half a cycle later, so the factor is about 1.8 instead of 2:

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

Why would a breaker carry a fault without opening? Because of grading (chapter 15): a fault further down the line is cleared by the breaker nearest to it, and every breaker upstream sees the same fault current flowing through it while it waits. Heating goes as $I^2t$, so a breaker rated for a current $I$ for 3 s can stand about $\sqrt3I$ for 1 s.

## 4. Normal current rating

The rms current the breaker can carry continuously without overheating, e.g. 1200 A.

```example Ratings from a nameplate
A 3-phase, $\given{33\ \text{kV}}$ oil circuit breaker is rated $\given{1200\ \text{A}}$, $\given{2000\ \text{MVA}}$, $\given{3\ \text{s}}$. Find the rated normal current, symmetrical breaking current, making current and short-time rating.
:::given 33 kV, 1200 A, 2000 MVA, 3 s
:::find the four ratings
:::idea One MVA figure gives all: breaking current, then making current.
:::step Rated normal current (directly from the nameplate)
$1200$ A
:::step Symmetrical breaking current $= \text{MVA}/(\sqrt3V)$
$\dfrac{2000}{\sqrt3\times33} = \dfrac{2000}{57.16} = 35$ kA (rms)
:::step Making current $= 2.55\times I_{break}$
$2.55\times35 = 89.3$ kA (peak)
:::step Short-time rating
$35$ kA for $3$ s
:::answer $\ans{\text{normal } 1200\ \text{A};\ \text{breaking } 35\ \text{kA rms};\ \text{making } 89.3\ \text{kA peak};\ 35\ \text{kA for } 3\ \text{s}}$
:::more **A passport with one main number:** the others are calculated.

**Wrong turns**
- 2000/33 = 60.6: √3.
- Making 35 kA; or as rms ✓: peak.
- Normal current from MVA.

**Check:** √3 · 33 · 35 = 2000 ✓.

**Why 2.55?** √2 · 1.8 ✓.

**Modern nameplates** give kA, not MVA ✓: "36 kV, 31.5 kA, 80 kA peak, 3 s": because the breaking current is limited, not the product: at 11 kV this breaker would not manage 105 kA.

**Short-time:** 35² · 3 = 3675 kA²s: heat; for 1 s: 60.6 kA allowed thermally ✓.

**Operating sequence:** O, 0.3 s, CO, 3 min, CO.

**Normal current 1200 A:** 68.6 MVA: 3.4% of the fault rating ✓: a feeling for the size of faults.
:::remember **I = MVA/(√3V), making 2.55 ×.**
```

```watchout
- Do not confuse the **normal current** (1200 A) with the **breaking current** (35 kA).
- Use $\sqrt3$ for three-phase breakers; for single-phase, MVA = $V\times I$.
```

## Choosing breaker ratings from a fault study

The fault MVA at a bus (from the short-circuit study of chapter 13) decides the breaking capacity needed. A breaker that is too small will fail to clear the fault, and may explode; one that is too large wastes money. The fault MVA comes from the Thevenin reactance at the bus: with 1 pu prefault voltage, fault current is $1/X_{th}$ pu, and in MVA that is base MVA $\div X_{th}$.

```formula
$$\text{Fault MVA} = \frac{\text{Base MVA}}{X_{pu,\ th}}$$
The breaker at that bus must have breaking capacity **at least** this value.
```

```example Breaker for a bus
The base is $\given{100\ \text{MVA}}$, the Thevenin reactance at the bus is $\given{0.05\ \text{pu}}$ and the voltage is $\given{33\ \text{kV}}$. Find the breaking capacity and breaking current needed.
:::given base 100 MVA, $X_{th} = 0.05$ pu, 33 kV
:::find breaking capacity and current
:::idea Find the fault level first; the breaker must be at least as strong.
:::step Fault MVA $= 100/0.05$
$2000$ MVA
:::step Breaking current $= 2000/(\sqrt3\times33)$
$35$ kA
:::step Making current needed $= 2.55\times35$
$89.3$ kA peak
:::answer $\ans{\text{at least } 2000\ \text{MVA } (35\ \text{kA})}$, which the nameplate breaker above just meets
:::more **First ask how strong the storm can be, then choose the door.**

**Wrong turns**
- 100 · 0.05 = 5.
- 5 pu.
- √3 forgotten: 60.6 kA.

**Reserve:** a breaker exactly at the limit is a bad choice: networks grow ✓: next size 2500 MVA or 40 kA.

**A second transformer comes:** X_th 0.03: 3333 MVA: breaker too weak: reactor of 0.02 pu brings it back ✓ (0.02 · 10.89 = 0.218 Ω): previous chapter's example 4.

**X″ for making, X′ for breaking** by some rules ✓.

**Motor contribution:** for the first cycle add 3 to 5 times motor current.

**X/R above 15:** dc part larger: choose stronger.

**One line for each:** MVA = S/X; kA = MVA/(√3 kV); peak = 2.55 kA ✓: three keys, all in 30 seconds.
:::remember **MVA = S_B/X_th.**
```

## How the exam asks it

```remember
- Breaking capacity (MVA) $= \sqrt3 \times$ rated kV $\times$ breaking current (kA).
- **Making current = 2.55 × symmetrical breaking current** (rms).
- Asymmetrical current $= \sqrt{I_{ac}^2 + I_{dc}^2}$.
- Short-time rating: current carried for 1 s (or 3 s) without damage.
```

**Typical GATE-style question:** *"A breaker has a symmetrical breaking current of 20 kA. Its making current is…"* $2.55 \times 20 =$ **51 kA**.
