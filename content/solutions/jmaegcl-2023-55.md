**Answer: (C) both supply voltage and rotor excitation voltage.**

### The idea
Stator field and rotor field pull at each other like two magnets joined by a rubber band. How strong can the pull be at most? That depends on **both** magnets: the one made by the supply ($V$) and the one made by the dc field ($E_f$). And on how stiff the band is ($X_s$).

```formula
$$P = \frac{E_fV}{X_s}\sin\delta \qquad\Rightarrow\qquad P_{max} = \frac{E_fV}{X_s}$$
```

The sine can be at most 1, at δ = 90°. So nothing of δ is left in the maximum.

![The power grows with the angle and is largest at 90 degrees](fig:sol-jmaegcl-2023-55)

### This question
$P_{max}$ depends on $V$ **and** $E_f$. Option **(C)**.

### Why not the others
- **(D)** is the main trap: it adds "maximum value of load angle". But this is always 90° (cylindrical rotor). It is a fixed number, not something that one can choose.
- **(A)** and **(B)** each forget one partner.

### What does it mean in practice?
If the motor is near falling out of step, **strengthen the field**: $E_f$ rises, and the motor can bear more load. If the mains voltage sinks by 10%, the maximum also sinks by 10%. That is better than in an induction motor, where it goes with $V^2$ and sinks by 19%.

```remember
Synchronous: $P_{max} \propto V E_f$ (first power of V). Induction: $T_{max} \propto V^2$. More field = more stability.
```

**Asked before (APSC):** JM AEGCL 2023 Q55.
