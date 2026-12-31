## The whole chapter on one page

### The chain of ideas

1. p and n touch. Free charges meet and vanish, fixed ions stay and build a **wall** of 0.7 V.
2. A battery can lower the wall (current grows as an exponential) or raise it (only $I_S$ is left).
3. For circuits: a diode is on or off. **Guess, solve, test.**
4. Let one half of a sine through: **rectifier**. Hold a level: **clipper**. Add a capacitor: **clamper**, **doubler**.
5. Push hard in reverse: breakdown. Used well, it is a **Zener regulator**.

![The chapter as one map](fig:ad5-map)

### Formulas

```formula
- $I = I_S(e^{V/\eta V_T} - 1)$, $V_T = 26$ mV; $r_d = \eta V_T/I$; 60 mV for each factor of 10.
- Half wave $V_m/\pi$, full wave $2V_m/\pi$. Ripple $\Delta V = I\,t/C$.
- PIV: half wave with $C$ and centre tap $2V_m$, bridge $V_m$.
- $I_s = (V_{in} - V_Z)/R_s = I_Z + I_L$.
- Series regulator: $V_o = V_Z - V_{BE}$, loss $(V_{in} - V_o)I_L$, $\eta = V_o/V_{in}$.
```

### Traps

```watchout
- A negative current in an "on" diode: the guess was wrong.
- A clipper fence stands at the output. The question may ask for the input.
- A branch with a resistor does not hold; it shares.
- Test whether the Zener reaches $V_Z$ before you use it.
- Sign of a doubler: follow the arrows.
```
