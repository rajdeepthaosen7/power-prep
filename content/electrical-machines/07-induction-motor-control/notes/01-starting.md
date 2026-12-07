## Why special starters?

At the moment of starting, slip $s = 1$, the rotor sees the full supply frequency and the motor behaves like a **short-circuited transformer**. A cage motor started directly draws **5–7 times** its full-load current. This causes a big voltage dip on the supply, which disturbs other loads. So larger motors are started at **reduced voltage** (cage) or with **added rotor resistance** (slip-ring).

```formula
Key relations (at standstill):
$$I_{start} \propto V, \qquad T_{start} \propto V^2$$
So if the voltage is reduced to a fraction $x$, starting current falls to $x$ and starting torque to $x^2$ of their direct-on-line (DOL) values.
```

## 1. Direct-on-line (DOL) starter

Full voltage directly. Simple and cheap; gives the **highest starting torque**. Used for small motors (up to about 5 kW) and wherever the supply is stiff.

## 2. Star–delta starter

The motor (normally delta-connected for running) is connected in **star** at start, then switched to delta near full speed.

```formula
In star, each phase gets $\dfrac{V_L}{\sqrt3}$ instead of $V_L$.
- Starting **torque** $= \dfrac13$ of DOL torque.
- Starting **line current** $= \dfrac13$ of DOL line current.
It is the same as an autotransformer starter with $x = \dfrac{1}{\sqrt3} = 0.577$ (58 % tap).
```

```example Star–delta starting torque
:::given
A motor gives 300 N m starting torque with a DOL starter.
:::find
Starting torque with a star–delta starter.
:::step Torque falls to $1/3$
$300\times\dfrac13$
:::step Result
$100$ N m
:::answer
**100 N m.**
```

## 3. Autotransformer starter

A 3-phase autotransformer gives a tap $x$ (e.g. 50 %, 65 %, 80 %) of line voltage at start.

```formula
Motor current $= x\,I_{DOL}$, but the **line** current is $x^2I_{DOL}$ (the autotransformer steps the current down again).
Starting torque $= x^2T_{DOL}$.
So torque per ampere of **line** current is the same as DOL.
```

## 4. Stator resistance / reactance starter

Resistors or reactors in series with the stator drop part of the voltage.

```watchout
Here the **line current** falls only as $x$ while the torque falls as $x^2$. So the **torque per ampere of line current is the poorest** of all methods. Rarely used except for small motors.
```

## 5. Rotor resistance starter (slip-ring motors)

External resistance is added to the rotor through slip rings, and cut out step by step as the motor speeds up.

```remember
- It **reduces starting current** and **increases starting torque** at the same time (moves maximum torque towards $s = 1$).
- Maximum torque at starting when $R_2 + R_{ext} = X_2$.
- Possible only with **wound-rotor** motors.
```

## Comparing starters

| Method | Line current (× DOL) | Torque (× DOL) | Torque per line ampere |
|---|---|---|---|
| DOL | 1 | 1 | best |
| Star–delta | 1/3 | 1/3 | same as DOL |
| Autotransformer (tap $x$) | $x^2$ | $x^2$ | same as DOL |
| Stator reactor (tap $x$) | $x$ | $x^2$ | **poorest** |

```example Autotransformer starter tap
:::given
DOL starting current 6 times full-load (6 pu), DOL starting torque 1.8 pu. Line current at start must not exceed 2 pu.
:::find
Tap of the autotransformer and the starting torque.
:::step Line current $= x^2\times6 = 2$
$x^2 = 0.333$
:::step Tap
$x = 0.577$ (58 %)
:::step Torque $= x^2\times1.8$
$0.6$ pu
:::answer
**58 % tap; starting torque 0.6 pu** (60 % of full-load torque).
```

## Reversing and plugging

Swap any two supply lines to reverse rotation. **Plugging** means doing this while running: the slip becomes nearly 2 and a large braking torque stops the motor quickly (supply must be cut at zero speed, else it runs backwards).
