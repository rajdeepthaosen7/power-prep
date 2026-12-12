## What stability means

```definition
- **BIBO stability:** every **bounded input** gives a **bounded output**.
- For an LTI system this holds exactly when **all poles of the closed-loop transfer function lie in the left half of the $s$-plane** (negative real parts).
```

Why: each pole $p$ adds a term $e^{pt}$ to the response (Time response, topic 1). If its real part is negative the term dies; if positive it grows without limit.

```formula
| Pole location | Term | System |
|---|---|---|
| All in left half | all die out | **stable** |
| Any in right half | grows | **unstable** |
| Simple poles on $j\omega$ axis (none in RHP) | constant or steady oscillation | **marginally stable** (not BIBO stable) |
| Repeated poles on $j\omega$ axis | $t\sin\omega t$, grows | unstable |
```

```remember
- Stability depends only on the **closed-loop poles** (roots of the characteristic equation $1 + G(s)H(s) = 0$), not on zeros or inputs.
- A marginally stable system oscillates for ever at the frequency of its $j\omega$-axis poles.
```

![Stability is decided by which side of the jω axis the closed-loop poles sit](fig:ct3-regions)

## Hidden instability: pole–zero cancellation

If an unstable pole is "cancelled" by a zero in a cascade (say $\dfrac{1}{s - 1}$ followed by $(s - 1)$), the overall transfer function looks stable, but the internal signal still grows. Any small mismatch, noise or second input entering between the blocks shows the instability. **Never cancel a right-half-plane pole with a zero.**

## A quick necessary test

```remember
For the characteristic polynomial $a_0s^n + a_1s^{n-1} + \cdots + a_n$ to have all roots in the left half, it is **necessary** that
- **no coefficient is missing** (zero), and
- **all coefficients have the same sign**.
If either fails, the system is **not stable** at once. If both hold, we still need the Routh test (topic 2) for order 3 and above.
```

```example Missing term
:::given
$3s^4 + 10s^3 + 5s^2 + 2 = 0$.
:::find
Stable?
:::step Coefficient of $s$
missing
:::answer
Not stable (in fact unstable: Routh shows two sign changes).
```

```example Second order
:::given
$s^2 + 4s + K = 0$.
:::find
Range of K for stability.
:::step For order 2, all coefficients positive is enough
$K > 0$
:::answer
$K > 0$.
```

## How the exam asks it

```remember
- Stable ⇔ all closed-loop poles in the left half plane.
- Marginal: simple poles on the $j\omega$ axis.
- Necessary: no missing terms, no sign changes in the coefficients.
- Do not cancel unstable poles.
```

```watchout
- Positive coefficients guarantee stability only for first- and second-order polynomials.
```

**Typical GATE-style question:** The system with characteristic equation $s^3 + 2s^2 - s + 5 = 0$ is (A) stable (B) marginally stable (C) unstable (D) cannot say without Routh. Answer: (C), a coefficient is negative.
