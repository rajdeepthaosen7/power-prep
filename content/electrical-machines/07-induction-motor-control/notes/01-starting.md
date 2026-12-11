## The starting problem

Switch on a big cage motor and watch the station lights dip. At the instant of starting the rotor is still, the slip is 1, and the motor is a **transformer with a short-circuited secondary**. It draws **5 to 7 times** its full-load current, at a poor power factor. On a weak supply that current pulls the voltage down and disturbs everything else on the bus. A boiler feed pump motor of several megawatts started this way could trip other drives.

So we have two goals that pull against each other:

1. **Keep the starting current low**, to protect the supply.
2. **Keep enough starting torque**, to get the load moving.

Every starter is a different trade-off between these two.

```formula
At standstill, with reduced voltage:
$$I_{start} \propto V, \qquad T_{start} \propto V^2$$
If the motor voltage is cut to a fraction $x$ of rated, the motor current falls to $x$ and the starting torque to $x^2$ of their direct-on-line (DOL) values.
```

That $x^2$ is the price of every reduced-voltage starter: **halve the voltage and you keep only a quarter of the torque**.

## 1. Direct-on-line (DOL) starter

Full voltage, straight away. Simple, cheap, and it gives the **highest starting torque**. Used for small motors (up to about 5 kW) and wherever the supply is stiff enough to take the current. The starter is really a contactor with overload and no-volt protection.

## 2. Star–delta starter

![Star at start, delta at run](fig:em7-star-delta)

A motor built to **run in delta** is connected in **star** for starting, then switched to delta near full speed.

In star each winding gets $V_L/\sqrt3$ instead of $V_L$. So the winding current, and the torque, both drop. The line current drops even more, because in delta the line current is $\sqrt3$ times the winding current, while in star it equals the winding current.

```formula
Compared with starting the same motor direct on line in delta:
- Starting **torque** $= \dfrac13$ of DOL torque.
- Starting **line current** $= \dfrac13$ of DOL line current.
- It behaves exactly like an autotransformer starter with tap $x = \dfrac{1}{\sqrt3} = 0.577$ (58 %).
```

```example Worked example 1: star–delta starting torque
A motor gives $\given{300\ \text{N·m}}$ starting torque with a DOL starter. Find its starting torque with a star–delta starter.
:::given $T_{DOL} = 300$ N·m
:::find $T_{start}$ with star–delta
:::step Star–delta cuts torque to $\fx{1/3}$ of DOL
$300 \div 3 = 100$ N·m
:::answer $\ans{100\ \text{N·m}}$
```

```watchout
Star–delta works only for a motor that **runs in delta** and has all **six** winding ends brought out. And it gives only one third of DOL torque, so it suits loads that start light, like fans and pumps, not a loaded conveyor.
```

## 3. Autotransformer starter

A 3-phase autotransformer feeds the motor at a tap $x$ of line voltage (often 50, 65 or 80 %) for starting, then the motor is switched to full voltage.

```formula
- Motor current $= x\,I_{DOL}$.
- **Line current** $= x^2\,I_{DOL}$, because the autotransformer steps the current down again (from the motor side to the line side by the ratio $x$).
- Starting torque $= x^2\,T_{DOL}$.
So the **torque per ampere of line current is the same as DOL**: you lose torque and line current in the same proportion.
```

```example Worked example 2: choosing an autotransformer tap
A motor's DOL starting current is $\given{6\ \text{pu}}$ and its DOL starting torque $\given{1.8\ \text{pu}}$. The line current at start must not exceed $\given{2\ \text{pu}}$. Find the tap and the starting torque.
:::given $I_{DOL} = 6$ pu, $T_{DOL} = 1.8$ pu, line limit 2 pu
:::find tap $x$ and $T_{start}$
:::step Line current $\fx{= x^2 I_{DOL}}$, set equal to 2
$x^2 \times 6 = 2$, so $x^2 = 0.333$
:::step Tap
$x = \sqrt{0.333} = 0.577$ (58 %)
:::step $\fx{T_{start} = x^2 T_{DOL}}$
$0.333 \times 1.8 = 0.6$ pu
:::answer $\ans{58\ \%\ \text{tap; starting torque 0.6 pu}}$ (60 % of full-load torque)
```

## 4. Stator resistance or reactance starter

Resistors or reactors in series with the stator drop part of the voltage at start, and are shorted out as the motor speeds up.

```watchout
Here the **line current equals the motor current**, so it falls only as $x$, while the torque falls as $x^2$. The **torque per ampere of line current is the poorest** of all methods. Used only for small motors or where a smooth, cheap start matters more than torque.
```

## 5. Rotor resistance starter (slip-ring motors)

![Cutting out rotor resistance step by step during starting](fig:em7-rotor-start)

External resistance is added to the rotor through the slip rings, and cut out step by step as the motor speeds up.

```remember
- It **reduces the starting current and increases the starting torque at the same time**: the only method that does both. Extra rotor resistance pushes the torque peak towards standstill without lowering it.
- Maximum torque at starting when $R_2 + R_{ext} = X_2$.
- Possible only with **wound-rotor (slip-ring)** motors. Used for cranes, hoists, crushers and mills that must start under heavy load.
```

## Comparing the starters

```remember
| Method | Line current (× DOL) | Torque (× DOL) | Torque per line ampere |
|---|---|---|---|
| DOL | 1 | 1 | best |
| Star–delta | 1/3 | 1/3 | same as DOL |
| Autotransformer (tap $x$) | $x^2$ | $x^2$ | same as DOL |
| Stator resistor or reactor (tap $x$) | $x$ | $x^2$ | **poorest** |
| Rotor resistance | reduced | **increased** | best of all (slip-ring only) |
```

Today, large drives often use **soft starters** (thyristors that raise the voltage smoothly) or a **variable frequency drive**, which can start the motor at rated torque with almost rated current.

## Reversing and plugging

Swap any two supply lines to reverse the rotation.

**Plugging** means doing this **while the motor is running**. The field reverses at once, but the rotor is still turning the old way, so the slip jumps to nearly **2**. A large braking torque stops the motor quickly. The supply must be **cut at zero speed**, or the motor starts running backwards. Plugging is fast but very hard on the motor: the rotor copper loss during braking is about three times the stored kinetic energy.

## How the exam asks it

```remember
**One-liners that keep coming:**
- $I_{st} \propto V$, $T_{st} \propto V^2$.
- Star–delta: torque and line current both **1/3** of DOL; equivalent to a 58 % autotransformer tap.
- Autotransformer tap $x$: line current $x^2$, torque $x^2$.
- Stator reactor: line current $x$, torque $x^2$ → worst torque per ampere.
- Rotor resistance: **less current and more torque** at start; slip-ring motors only.
- Plugging: swap two lines while running; slip about 2.
```

**Typical GATE-style question:** *"An induction motor started with a star–delta starter has starting torque T. If started direct on line in delta, the starting torque would be…"* The answer is $3T$.
