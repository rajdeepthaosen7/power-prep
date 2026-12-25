**Answer: (C) for a given cross-section, the radius of the conductor is increased.**

### The idea
Air is a good insulator, but only up to a limit. When the electric field in air goes above about **30 kV/cm (peak)**, the air breaks down. Around a high-voltage conductor this happens first in the thin layer of air that touches its surface, because the field is strongest there. We hear a hissing sound, see a faint violet glow and smell ozone. This is **corona**. It wastes power, so we call it corona loss.

To stop it we must make the **field at the surface** weaker.

### Why a fatter conductor has a weaker field
The field at the surface of a conductor of radius $r$ is

```formula
$$E_{surface} = \frac{V}{r\,\ln(d/r)}$$
$V$ is the voltage to neutral, $d$ is the distance between the conductors.
```

In the bottom, $r$ matters most. The $\ln(d/r)$ changes only slowly. So if $r$ goes up, $E$ at the surface goes down.

You can also feel it without a formula. Field lines leave the conductor from its surface. On a thin wire they are squeezed into a small surface, so they are crowded and strong. On a thick conductor they spread over a larger surface, so they are weaker. That is also why a sharp point sparks first.

![The field is strongest at the surface. Air breaks down only where it is above about 30 kV/cm.](fig:sol-jmaegcl-2023-61)

### Why hollow?
We could simply use a thicker solid conductor, but that needs more metal, so more cost and more weight. A **hollow** conductor puts the same amount of metal into a bigger tube:
- same cross-section of metal, so the same resistance,
- bigger outer radius, so a weaker field at the surface and less corona.

This is exactly what option **(C)** says.

### Why not the others
- **(A) current density:** the cross-section is the same and the current is the same, so the current density is the same.
- **(B) eddy current:** a hollow conductor does reduce the skin effect a little, but corona is caused by **voltage**, not by current.
- **(D) ventilation:** cooling has nothing to do with the breakdown of air.

```remember
Corona depends on the voltage and the radius, not on the load current. Two ways to get a "bigger radius" cheaply: hollow (or ACSR) conductors and **bundled** conductors.
```
