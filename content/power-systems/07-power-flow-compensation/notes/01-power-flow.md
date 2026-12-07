## Power flow over a line

Take a short lossless line of reactance $X$ between a sending bus $V_S\angle\delta$ and a receiving bus $V_R\angle0$.

```formula
Real power (same at both ends, no loss): $$P = \frac{V_SV_R}{X}\sin\delta$$
Reactive power sent from the sending end: $$Q_S = \frac{V_S^2 - V_SV_R\cos\delta}{X}$$
Reactive power received: $$Q_R = \frac{V_SV_R\cos\delta - V_R^2}{X}$$
```

```remember
- **Real power** flows from the bus with the **leading angle** to the lagging one; it depends mainly on $\delta$.
- **Reactive power** flows from the bus with the **higher voltage** to the lower one; it depends mainly on $|V_S| - |V_R|$.
- So: **P–δ** and **Q–V** are coupled (basis of decoupled load flow and of frequency/voltage control).
```

```example Power between two buses
:::given
$V_1 = 100\angle30^\circ$ V, $V_2 = 100\angle0^\circ$ V, joined by $j5$ Ω.
:::find
Real and reactive power supplied by bus 1.
:::step $P = \dfrac{100\times100}{5}\sin30^\circ$
$2000\times0.5 = 1000$ W
:::step $Q_1 = \dfrac{100^2 - 100\times100\cos30^\circ}{5}$
$\dfrac{10000 - 8660}{5} = 268$ VAr
:::answer
**1000 W and 268 VAr** (sent by bus 1).
```

## Maximum power transfer (steady-state stability limit)

```formula
$$P_{max} = \frac{V_SV_R}{X}\ \text{at}\ \delta = 90^\circ$$
- $P_{max} \propto V^2$: halving the voltage cuts it to one quarter.
- With line resistance, the receiving-end limit is **less** than $V_SV_R/X$: $P_{R,max} = \dfrac{V_SV_R}{|Z|} - \dfrac{V_R^2R}{|Z|^2}$.
```

```example Effect of voltage
:::given
An 800 kV line can transfer at most P. It is run at 400 kV with the same reactance.
:::find
New maximum.
:::step $P \propto V^2$: ratio $(400/800)^2$
$0.25$
:::answer
**0.25P.**
```

## Ways to raise power transfer

```remember
- Raise the **voltage** (most effective, $\propto V^2$).
- Reduce **X**: series capacitors, bundled conductors, parallel lines.
- Hold voltages up with shunt compensation (SVC, STATCOM, synchronous condensers).
- HVDC for very long distances.
```
