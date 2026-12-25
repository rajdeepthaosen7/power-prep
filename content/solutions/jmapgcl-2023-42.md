**Answer: (D) both generation and distribution are AC.**

### The idea
HVDC means **h**igh **v**oltage **d**irect **c**urrent. The name can mislead: not the whole system is DC. Only **one part** is.

Follow the power from the power station to your house:

![AC, then DC only in the middle, then AC again](fig:sol-jmapgcl-2023-42)

1. The generator makes **AC**, as always.
2. A transformer raises the voltage. It works only with **AC**.
3. A **rectifier** station changes AC to DC.
4. The long line carries **DC**.
5. An **inverter** station changes DC back to AC.
6. A transformer lowers the voltage, and the power is distributed as **AC**.

So generation: AC. Distribution: AC. Only the **transmission** between the two converter stations is DC. Option **(D)**.

```formula
generation AC → rectifier → **DC line** → inverter → distribution AC
```

### Why not DC everywhere?
Because of the transformer. Homes need 230 V, long lines need hundreds of kV. With AC a transformer changes the voltage simply and with 99% efficiency. DC has no such simple machine. That is why AC won the "war of the currents" around 1890, and why DC came back only when large valves and thyristors were invented.

### Why not the others
Each of (A), (B) and (C) puts DC at a place where it is not. **(B)** is the trap: one thinks "the line is DC, so what comes out is DC".

An Assam example: the ±800 kV line from **Biswanath Chariali** to Agra (about 1700 km) carries hydro power from the North-East as DC. At both ends it is AC.

```remember
In HVDC only the **H**ighway is DC. Both ends are AC.
```
