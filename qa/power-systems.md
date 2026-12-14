# Power Systems: doubts

## 14 Dec 2026: Step wave hitting a reactor (travelling waves)

**Question** (GATE EE 2010 Q16, 1 mark; asked again word for word as APGCL 2023 Q96):
Consider a step voltage wave of magnitude 1 pu travelling along a lossless transmission line that terminates in a reactor.
The voltage magnitude across the reactor at the instant the travelling wave reaches the reactor is
(A) −1 pu (B) 1 pu (C) 2 pu (D) 3 pu

**Answer: (C) 2 pu**, verified (official GATE key).

### 1. Simple picture
Think of water rushing down a long pipe. At the end of the pipe there is a heavy valve that cannot open in an instant.
The water slams into it, has nowhere to go, and the pressure at the valve jumps to **double**. That pressure jump is called "water hammer".
- The voltage wave is the pressure.
- The reactor (an inductor, i.e. a coil) is the heavy valve: a coil **refuses any sudden change in current**.
- So in the first instant the coil lets no current through. To the wave it looks like the line just ends (an **open end**), and the voltage doubles: 1 pu becomes **2 pu**.

### 2. Deeper: why it doubles
- **Surge impedance** $Z_c$ (ohms): the ratio voltage ÷ current that a wave carries while it travels on the line.
  A wave of voltage $V$ always carries a current $I = V/Z_c$ with it.
- **Reflection coefficient** $\Gamma$ (no unit): the fraction of the wave that bounces back at the end,
  $\Gamma = \dfrac{Z_L - Z_c}{Z_L + Z_c}$, where $Z_L$ is the impedance at the end of the line.
- Voltage at the end = arriving wave + reflected wave = $V + \Gamma V = (1+\Gamma)V$.
- **Coil at the first instant:** $v = L\,\dfrac{di}{dt}$. The current in a coil cannot jump, so at $t = 0^+$ it is still 0.
  Zero current with some voltage means infinite impedance: an **open circuit**, $Z_L \to \infty$.
- So $\Gamma = +1$ and the end voltage $= (1+1)\times 1 = 2$ pu.
- In plain words: at an open end the current has to become zero. The reflected wave brings a current of $-I$ to cancel the $+I$ that arrives. A backward wave with current $-I$ has voltage $+V$, so the voltages **add**: $V + V = 2V$.

### 3. What happens after that first instant (not asked, but this is the full story)
The coil slowly lets current build up. After a long time a coil is just a plain wire for DC (a **short circuit**), so the voltage across it falls to 0.
$v_L(t) = 2V\,e^{-t Z_c/L}$: it starts at 2 pu and falls to 0.
Handy trick: the line, seen from its end, behaves like a source of **$2V$ in series with $Z_c$**. Connect any load to that and solve it as a simple circuit.

### 4. Summary table (memorise this)
| End of line | Voltage at the end | Why |
|---|---|---|
| Open | $2V$ | $\Gamma = +1$ |
| Short | $0$ | $\Gamma = -1$ (current doubles instead) |
| Matched ($Z_L = Z_c$) | $V$ | $\Gamma = 0$, no reflection |
| **Inductor** | $2V$ at $t=0$, falls to $0$ | open first, short later |
| Capacitor | $0$ at $t=0$, rises to $2V$ | short first, open later |

Inductor and capacitor are opposites: **L = open at first; C = short at first.**

### 5. Why the other options are wrong
- **(A) −1 pu**: the **reflected** wave at a **short** end ($\Gamma = -1$). Wrong end type, and it is the reflected wave only, not the total voltage.
- **(B) 1 pu**: what you get if you forget reflection, i.e. a matched end. A coil is not matched at $t = 0$.
- **(D) 3 pu**: no single reflection gives this. With passive loads the end voltage is never more than $2V$ ($\Gamma$ is at most +1).

### 6. Why this is asked (APSC angle)
- Real purpose: lightning and switching surges travel along lines. A transformer winding looks like an inductor to a surge, and an open breaker is an open end. Either way the voltage **doubles** at that point. That is why insulation is stressed most at the line end, and why **surge arresters are fitted right at the transformer terminals**.
- APGCL 2023 copied this GATE question word for word, so expect the family: open / short / matched / L / C ends, and "voltage at t = 0 versus after a long time".
- No calculator needed: it is a 5-second question if you know "L = open at first → 2V".
