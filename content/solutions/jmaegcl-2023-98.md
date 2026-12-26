**Answer: (B) obtaining controlled DC power supply.**

### The idea
Open a phone charger or the power supply of a computer: there is an **SMPS** in it (*Switched Mode Power Supply*). From the uneven mains it makes a clean, fixed **dc** voltage: 5 V, 12 V.

How? Not by burning the surplus in a resistor, as the old ones did, but by quick **switching**:
1. mains → rectifier → rough dc
2. a MOSFET chops it, 50 000 times a second
3. a tiny transformer brings it down
4. rectifier and filter make it smooth
5. a controller measures the output and changes the ON time (duty ratio), so that it stays constant

![Short pulses, smoothed by coil and capacitor, give a steady dc voltage](fig:sol-jmaegcl-2023-98)

### This question
Controlled **DC** power supply. Option **(B)**.

### Why not the others
- **(A) controlled AC** is the main trap: for this one takes an inverter or an ac voltage controller (dimmer).
- **(C) storage of DC** is what a **battery** does. An SMPS cannot store anything.

### Why is it better than the old linear supply?
| | Linear | SMPS |
|---|---|---|
| Efficiency | 30 to 50% | 80 to 95% |
| Transformer | heavy, 50 Hz | tiny, 50 kHz |
| Drawback | heat | radio noise |

```remember
SMPS = **regulated dc**, light, efficient, MOSFET at high frequency. Out: dc. If the output is ac: inverter.
```

**Asked before (APSC):** JM AEGCL 2023 Q98.
