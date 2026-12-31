## The whole chapter on one page

### The chain of ideas

1. A thin base lets 99 of 100 electrons fall through: a small current commands a large one. **BJT.**
2. Base asks, collector circuit gives: the **smaller** one is the current.
3. $R_E$ holds the Q point: the circuit corrects itself.
4. Wiggle it: $g_m$ turns voltage into current, $R_C$ turns current into voltage.
5. No base current at all: a field through glass. **MOSFET.**
6. Bring a part of the output back: **negative feedback** makes a wild amplifier exact.

![The chapter as one map](fig:ad6-map)

### Formulas

```formula
- $I_C = \beta I_B$, $I_E = (\beta + 1)I_B$, $\alpha = \beta/(1 + \beta)$.
- $I_B = \dfrac{V_{BB} - 0.7}{R_B + (\beta + 1)R_E}$.
- $g_m = I_C/V_T$, $r_\pi = \beta/g_m$, $A_v = -g_mR_C$, or $-R_C/R_E$.
- MOSFET flat part: $I_D = \tfrac12k(V_{GS} - V_{TH})^2$, $g_m = k(V_{GS} - V_{TH})$, $A_v = -g_mR_D$.
- Class B: $\eta = \dfrac\pi4\dfrac{V_p}{V_{CC}}$. dB: $10\log$ (power), $20\log$ (voltage).
- $A_f = A/(1 + A\beta)$. Series ×, shunt ÷ by $(1 + A\beta)$.
```

### Traps

```watchout
- $\beta I_B$ without the saturation test.
- A weak divider: take Thevenin.
- Is $R_E$ bypassed?
- "Saturation": closed switch in a BJT, amplifier in a MOSFET.
- $\beta$ is the current gain in one place and the feedback share in another.
- The ½ in the square law.
```
