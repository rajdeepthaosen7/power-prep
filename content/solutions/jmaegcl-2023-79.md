**Answer: (A) 234 MΩ.**

### The idea
In a cable the current should run along the core. A tiny part leaks **outwards** through the insulation to the sheath. The resistance on this way is the **insulation resistance**.

The usual formula $R = \dfrac{\rho l}{a}$ cannot be used at once, because the area is not constant. Near the core the current passes through a small circle, farther out through a bigger one.

### Where the formula comes from
Cut the insulation into thin tubes, like the rings of an onion.

![Thin rings, one around the other](fig:sol-jmaegcl-2023-79)

1. One ring at the radius $x$ has the thickness $dx$ (this is the **length** of the way) and the area $2\pi x\,l$.
2. Its resistance: $dR = \dfrac{\rho\,dx}{2\pi x\,l}$.
3. All rings are in series. Add them from the core radius $r$ to the outer radius $R$: $\displaystyle\int_r^R\frac{dx}{x} = \ln\frac Rr$.

```formula
$$R_{ins} = \frac{\rho}{2\pi l}\ln\frac Rr$$
The cable length $l$ stands **below**: longer cable, less resistance.
```

### This question, step by step
1. Conductor **diameter** 1 cm → radius $r = 0.5$ cm.
2. Outer radius $R = 0.5 + 0.4 = 0.9$ cm.
3. $\dfrac Rr = \dfrac{0.9}{0.5} = 1.8$, and $\ln1.8 = 0.588$ is given ✓. (This hint shows that you are on the right way.)
4. $l = 2$ km $= 2000$ m.
5. $\dfrac{\rho}{2\pi l} = \dfrac{5 \times 10^{12}}{6.283 \times 2000} = \dfrac{5 \times 10^{12}}{12\,566} = 3.98 \times 10^8$.
6. $R_{ins} = 3.98 \times 10^8 \times 0.588 = 2.34 \times 10^8$ Ω $= 234$ MΩ. Option **(A)**.

### Why not the others
- **(C) 468 MΩ** is the value for 1 km.
- **(B) 117 MΩ** is the value for 4 km. Someone took the length twice, or the 2 in $2\pi$ twice.
- **(D) 250 MΩ** is only a near number.

```remember
Diameter → **radius** first. Then add the thickness **once**. If the paper gives a logarithm, your ratio must fit it.
```
