Think of driving to a stop line. **P** looks at how far you are from the line now and brakes in proportion. **I** remembers how long you have been short of it and keeps nudging until the gap is truly zero. **D** watches how fast the gap is closing and eases off early so you don't overshoot.

A PID controller is these three habits added together. The drawing below shows what each one buys you.

## Controller actions

```formula
$$u(t) = K_pe(t) + K_i\int e\,dt + K_d\frac{de}{dt}, \qquad G_c(s) = K_p + \frac{K_i}{s} + K_ds$$
```

| Action | Adds | Effect |
|---|---|---|
| **P** | gain | faster, smaller error, but more overshoot; cannot remove error for type-0 step |
| **I** | pole at origin (type +1) | **removes steady-state error** for a step; slower and less stable (more overshoot) |
| **D** | zero | **more damping**, less overshoot, **shorter settling time**; anticipates error; no effect on steady-state error; amplifies noise |
| **PI** | pole at 0 + zero | like a lag compensator |
| **PD** | zero | like a lead compensator |
| **PID** | both | best of both (lag-lead) |

![Same plant, three controllers: P leaves an error, PI removes it, D calms the overshoot](fig:ct6-pid)

```remember
- Integral action raises the **type** of the system by 1.
- Derivative action alone is never used (it ignores a constant error).
- On/off (two-position) control is the simplest (home thermostats).
```

```example PI control of an unstable plant
:::given
Plant $G(s) = \dfrac{1}{s - 1}$, PI controller $3 + \dfrac1s$, unity feedback, unit step reference.
:::find
Final plant output and final controller output.
:::step Open loop $\dfrac{3s + 1}{s(s - 1)}$; characteristic equation $s(s - 1) + 3s + 1$
$s^2 + 2s + 1 = 0$ → stable (double pole at −1)
:::step Integral action → zero steady-state error
$y(\infty) = 1$
:::step Plant at DC: $y = G(0)u = -u$
$u(\infty) = -1$
:::answer
**Plant output 1, controller output −1.**
```

```example Effect of D on a second-order loop
:::given
$G(s) = \dfrac{4}{s(s + 1)}$ with unity feedback; then a PD controller $1 + 0.5s$ is added.
:::find
Damping ratio before and after.
:::step Before: $s^2 + s + 4$
$\omega_n = 2$, $2\zeta\omega_n = 1$ → $\zeta = 0.25$
:::step After: $s(s + 1) + 4(1 + 0.5s) = s^2 + 3s + 4$
$2\zeta\omega_n = 3$ → $\zeta = 0.75$
:::answer
**ζ rises from 0.25 to 0.75** ($\omega_n$ unchanged): much less overshoot.
```

## How the exam asks it

```remember
- I raises the type by 1 → removes step error; adds overshoot.
- D adds damping (a zero), no effect on steady-state error; amplifies noise.
- PI ≈ lag; PD ≈ lead; PID ≈ lag–lead.
```

**Typical GATE-style question:** Adding derivative action to a second-order loop mainly (A) removes steady-state error (B) increases damping (C) increases type (D) reduces bandwidth. Answer: (B).
