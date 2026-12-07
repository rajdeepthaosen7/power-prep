## Joining the conductors: the armature winding

An armature has many conductors (often hundreds). They are joined into coils, and the coils are joined through the commutator into one closed winding. Between the brushes, this winding splits into a number of **parallel paths** $A$. Each path has the same number of conductors in series, and the brush voltage equals the emf of **one** path.

There are two ways to join the coils.

### Lap winding

The end of one coil goes to the commutator segment right **next to** its start, and the next coil starts there. The winding "laps" back over itself under each pair of poles. Result:

```formula
$$\text{Lap winding: } A = P \quad(\text{number of parallel paths = number of poles})$$
```

Many paths in parallel → each path carries a small share of the current → good for **large current, low voltage** machines. Lap windings need **equaliser rings** to share current evenly between paths.

### Wave winding

The end of one coil is carried forward to a coil under the **next** pair of poles, so the winding goes round the armature like a wave before it comes back. Result:

```formula
$$\text{Wave winding: } A = 2 \quad(\text{always, whatever the number of poles})$$
```

Only two paths → each path has many conductors in series → good for **high voltage, low current** machines. No equaliser rings are needed.

```formula
| | Lap | Wave |
|---|---|---|
| Parallel paths $A$ | $P$ | 2 |
| Brushes needed | $P$ | 2 (can be $P$) |
| Best for | high current, low voltage | high voltage, low current |
| Current per conductor | $I_a/P$ | $I_a/2$ |
| Equaliser rings | needed | not needed |
```

```example Current in each conductor
:::given
A 4-pole lap-wound motor draws $I_a = 40$ A at 600 rpm.
:::find
Current in one conductor, and how often it reverses.
:::step Parallel paths (lap)
$A = P = 4$
:::step Current per path (= per conductor)
$40/4 = 10$ A
:::step Speed in revolutions per second
$600/60 = 10$ rps
:::step Each revolution passes 2 pairs of poles, so cycles per second
$10\times2 = 20$ Hz
:::step Time for one cycle
$1/20 = 50$ ms, so +10 A for 25 ms and −10 A for 25 ms
:::answer
The conductor carries a ±10 A, nearly square (trapezoidal) wave of period 50 ms. The sloped parts are the short commutation periods.
```

## Deriving the EMF equation

We now find the brush voltage $E$ from the machine's data. Let:

```definition
- $P$ = number of poles
- $\phi$ = flux per pole (weber, Wb)
- $Z$ = total number of armature conductors
- $N$ = speed (revolutions per minute, rpm)
- $A$ = number of parallel paths
```

Step by step:
1. In one revolution a conductor cuts the flux of all $P$ poles: flux cut $= P\phi$.
2. Time for one revolution $= 60/N$ seconds.
3. Average emf in one conductor = flux cut ÷ time $= \dfrac{P\phi}{60/N} = \dfrac{P\phi N}{60}$.
4. Each parallel path has $Z/A$ conductors in series.
5. Brush emf = emf per conductor × conductors per path.

```formula
$$E = \frac{P\phi N}{60}\times\frac{Z}{A} = \frac{P\,\phi\,Z\,N}{60\,A}\ \text{volts}$$
```

For a given machine, $P$, $Z$ and $A$ are fixed, so

```formula
$$E = K\phi\omega \quad\text{with } \omega = \frac{2\pi N}{60}\ \text{rad/s}, \quad K = \frac{PZ}{2\pi A}$$
$$\text{or simply } E \propto \phi N$$
```

This last form is the one you will use most: **emf is proportional to flux and speed.**

```example Flux per pole (APSC question)
:::given
4-pole dynamo, wave-wound; 51 slots with 20 conductors each; $E = 357$ V at 8500 rpm.
:::find
Flux per pole.
:::step Total conductors
$Z = 51\times20 = 1020$
:::step Paths (wave)
$A = 2$
:::step Rearrange: $\phi = \dfrac{60\,A\,E}{P\,Z\,N}$
top and bottom separately
:::step Top
$60\times2\times357 = 42840$
:::step Bottom: $4\times1020$
$4080$
:::step Times 8500
$4080\times8500 = 34{,}680{,}000$
:::step Divide
$42840/34{,}680{,}000 = 0.001235$ Wb
:::answer
$\phi \approx 1.24$ mWb. Without a calculator: $42840 \approx 4.3\times10^4$ and $34.68\times10^6 \approx 3.5\times10^7$; $4.3/3.5 \approx 1.2$, and $10^4/10^7 = 10^{-3}$, so $\phi \approx 1.2\times10^{-3}$ Wb.
```

```example Same machine, lap instead of wave
:::given
A 4-pole machine gives 200 V when wave-wound.
:::find
Emf if the same conductors are lap-connected (same flux and speed).
:::step $E \propto 1/A$
ratio $= A_{wave}/A_{lap} = 2/4$
:::step New emf
$200\times\dfrac24 = 100$ V
:::answer
100 V. Lap halves the voltage here (more paths, fewer conductors per path) but doubles the current rating, so the power stays the same.
```

```example Using E ∝ φN
:::given
A generator gives 220 V at 1000 rpm.
:::find
Emf at 1200 rpm with flux reduced by 10 %.
:::step Speed ratio
$1200/1000 = 1.2$
:::step Flux ratio
$0.9$
:::step New emf
$220\times1.2\times0.9 = 237.6$ V
:::answer
237.6 V.
```

## Quick revision

```remember
- Lap: $A = P$, high current. Wave: $A = 2$, high voltage.
- $E = \dfrac{P\phi ZN}{60A}$; for one machine $E \propto \phi N$, or $E = K\phi\omega$.
- Conductor current $= I_a/A$; it reverses at $f = PN/120$.
```

```watchout
- Wave winding always has $A = 2$; do not put $A = P$.
- With $\omega$ in rad/s there is no "60" in the formula; with $N$ in rpm there is.
```
