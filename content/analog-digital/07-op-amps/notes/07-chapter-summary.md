## The whole chapter on one page

### The chain of ideas

1. A huge gain is useless alone. With **negative feedback** the op-amp keeps its two inputs equal.
2. So: no input current, $v_+ = v_-$. Every linear circuit follows from these two.
3. Resistors: amplify, add, subtract. A capacitor: integrate, differentiate, filter.
4. **Positive feedback** in step: a sine oscillator. Snapping: a Schmitt trigger, square and triangle waves.

![The chapter as one map](fig:ad7-map)

### Formulas

```formula
- Inverting $-R_f/R_1$, $R_{in} = R_1$. Non-inverting $1 + R_f/R_1$, $R_{in} = \infty$.
- Difference $\dfrac{R_2}{R_1}(v_2 - v_1)$. Instrumentation $1 + \dfrac{2R}{R_G}$.
- Finite gain: ideal ÷ $\left(1 + \dfrac{1 + R_f/R_1}A\right)$. Slew rate: $f = \dfrac{SR}{2\pi V_p}$.
- Integrator $-\dfrac1{RC}\int v_i\,dt$. Differentiator $-RC\,\dfrac{dv_i}{dt}$. All-pass $\dfrac{1 - sRC}{1 + sRC}$.
- Low-pass $f_c = \dfrac1{2\pi R_fC}$. Wien $\dfrac1{2\pi RC}$, gain 3. Phase shift $\dfrac1{2\pi\sqrt6RC}$, gain 29.
- Time $= \tau\ln\dfrac{\text{start distance}}{\text{end distance}}$. Astable $T = 2RC\ln\dfrac{1 + \beta}{1 - \beta}$.
- 555: $f = \dfrac{1.44}{(R_A + 2R_B)C}$, monostable $1.1RC$.
```

### Traps

```watchout
- Virtual short in a comparator: no.
- Feedback to + with an inverter in the loop is negative.
- Answer above the supply: the answer is the rail.
- Integrator with dc runs to the rail.
- $C$ in the feedback is not always a low-pass: test the two ends.
```
