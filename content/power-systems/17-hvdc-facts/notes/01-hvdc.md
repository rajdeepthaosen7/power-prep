## Why carry power as DC at all?

Almost the whole world generates and uses AC. Yet the longest and largest links (thousands of kilometres overland, or under the sea) often carry DC. The reason is that a long AC line has problems that grow with distance: reactance limits the power and threatens stability, and the line's capacitance draws a huge charging current (in a cable this can use up the cable's whole rating). A DC line has neither problem. The price is the expensive converter stations at each end, so DC wins only beyond a **break-even distance**.

## HVDC link

```definition
**HVDC transmission:** AC is converted to DC at the sending end (**rectifier**), sent over a DC line or cable, and converted back to AC (**inverter**). Generation and distribution remain **AC**.
```

![An HVDC link between two AC grids](fig:c-ps17-hvdc)

## Types of DC links

- **Monopolar:** one conductor, earth/sea return.
- **Bipolar:** two conductors (+ and −), the most common; each pole can run alone.
- **Homopolar:** two conductors of the same polarity, earth return.
- **Back-to-back:** rectifier and inverter in the same station, no line — joins two AC grids of different frequency or ones that are not synchronised.

## Advantages and disadvantages

```remember
**Advantages:**
- No reactive power, no skin effect, no charging current → **lower line losses** and cheaper line (fewer conductors, smaller towers) over long distances.
- **No stability limit** on distance; connects **asynchronous** systems.
- Fast, accurate control of power flow; does not raise fault levels of the AC systems.
- Long submarine/underground cables possible (no capacitive charging).
**Disadvantages:**
- **Costly converter stations**; converters **absorb reactive power** (50–60 % of the DC power) and create **harmonics** (filters needed).
- DC circuit breaking is difficult (no current zero).
- **Break-even distance:** about 500–800 km for overhead lines, 30–50 km for cables.
```

## Line-commutated converter (LCC)

```formula
6-pulse bridge with firing delay α (rectifier) or extinction angle γ (inverter):
$$V_d = 1.35V_L\cos\alpha - \frac{3}{\pi}\omega L_cI_d$$
- Rectifier: $\alpha$ small (5–20°) → $V_d$ positive.
- Inverter: $\alpha$ beyond 90° → $V_d$ negative (power flows back to AC).
```

```remember
- An LCC is a **current-source** converter: a big smoothing reactor keeps DC current constant. So: **voltage harmonics on the DC side** ($6n$: 300, 600 Hz…), **current harmonics on the AC side** ($6n \pm 1$: 5th, 7th, 11th, 13th…).
- Thyristors conduct in one direction only, so the **DC current cannot reverse**. To **reverse power flow**, the DC **voltage polarity** at both ends is reversed (rectifier becomes inverter and vice versa).
- **12-pulse** converters (two bridges fed from Y–Y and Y–Δ transformers) cancel the 5th and 7th harmonics.
- Control: rectifier usually on constant current, inverter on constant extinction angle.
```

## FACTS (brief)

Flexible AC transmission systems use power electronics to control AC line power flow and voltage: **SVC** and **STATCOM** (shunt), **TCSC** (series), **UPFC** (both). See the AC controllers and SVC chapter for details.

## How the exam asks it

```remember
- HVDC: no reactance limit, no charging current, no skin effect, fewer conductors, can link grids of **different frequencies** (asynchronous).
- Converters are costly, make **harmonics** and need **reactive power** (filters and capacitors at both ends).
- Break-even distance: about 500 to 800 km overhead, about 30 to 50 km for cables.
- Monopolar (earth return), bipolar (most common), homopolar.
- FACTS: SVC and STATCOM (shunt), TCSC (series), UPFC (both).
```

**Typical GATE-style question:** *"HVDC transmission is preferred over HVAC mainly for…"* **Long distances, submarine cables and linking asynchronous grids.**
