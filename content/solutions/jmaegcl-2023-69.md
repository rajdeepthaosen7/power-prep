**Answer: (B) Translay relay.**

### The idea
A **feeder** is a line or cable that carries power from one station to the next. The best protection compares the current at both ends: what goes in must come out. If not, the fault is on the feeder.

For a transformer this is easy, because both ends are a few metres apart. For a feeder the ends are **kilometres** apart. How can one relay see both?

**The answer, translay:** put a relay at **each** end and join them with two thin **pilot wires**. Each relay turns its current into a small voltage. The two voltages are set **against** each other.

![Two relays, one pair of pilot wires](fig:sol-jmaegcl-2023-69)

- **Healthy feeder:** same current at both ends → equal voltages, opposite → **no** current in the pilot wires → no trip.
- **Fault on the feeder:** the currents differ → the voltages do not cancel → a current flows in the pilot wires → **both** relays trip.

This is a differential relay with balanced **voltages**. The name comes from "trans(former) + (re)lay", because the relay's magnet also works as a small transformer.

```formula
Translay = differential protection for **feeders**, over pilot wires.
```

Option **(B)**.

### Why not the others
Match each relay with its machine:
- **(D) Buchholz relay:** oil-filled **transformers**. It hears gas bubbles.
- **(C) Thermal relay:** **motors**, against overload. A bimetal strip bends with heat.
- **(A) Under-voltage relay:** mostly motors, so that they do not restart by themselves when the supply returns.

A motor or transformer relay cannot protect a feeder. And under-voltage appears everywhere at once, so it cannot tell **which** feeder is ill.

```remember
Feeder: **translay**, distance (mho), directional over-current. Transformer: **Buchholz**, differential. Motor: **thermal**. Generator: differential, negative sequence, loss of field.
```
