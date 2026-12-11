## The problem with dependent sources

A **dependent (controlled) source** gives a voltage or current that depends on some other current or voltage in the circuit (Chapter 1, topic 9). For example, a current-controlled voltage source $v = 3i_1$ gives 3 volts for every ampere of $i_1$.

When we find $R_{Th}$, we switch off the **independent** sources. But a dependent source cannot be switched off: it is part of how the circuit behaves, like a resistor is. So the simple "look in and combine resistors" method no longer works. We use one of two methods.

```formula
| Method | How | When |
|---|---|---|
| **$V_{oc}/I_{sc}$** | find the open-circuit voltage and the short-circuit current with all sources (independent and dependent) in place; $R_{Th} = V_{oc}/I_{sc}$ | when the circuit has independent sources |
| **Test source** | switch off only the independent sources; apply a test current $I_t$ (or voltage $V_t$) at a–b; find the other; $R_{Th} = V_t/I_t$ | always works; the only way if there is no independent source |
```

## Worked example: a CCVS in the path

```example Thevenin with a dependent source
:::given
A 5 A current source and a 10 Ω resistor are in parallel between node P and ground (b). From P, a 2 Ω resistor and a dependent voltage source $3i_x$ are in series up to terminal a. $i_x$ is the current flowing **into** terminal a and down through 2 Ω, the source and 10 Ω. The source's voltage $3i_x$ adds to the drop in the same direction as the 2 Ω drop.
:::find
$V_{Th}$ and $R_{Th}$ at a–b.
:::step Open circuit: nothing flows into a
$i_x = 0$, so the dependent source gives 0 V and the 2 Ω has no drop
:::step All 5 A flows through 10 Ω
$V_P = 5\times10 = 50$ V
:::step $V_{Th} = V_a = V_P$
$50$ V
:::step Test source: open the 5 A source (keep the $3i_x$ source!), push a test current $I$ into a
$i_x = I$
:::step Voltage at a = drops along the path
$V = 2I + 3I + 10I$
:::step Add
$V = 15I$ → $R_{Th} = V/I = 15\ \Omega$
:::answer
50 V in series with 15 Ω. If you wrongly switch off the dependent source you get only $2 + 10 = 12\ \Omega$ — exactly the trap set in GATE 2021 Q4, whose answer (65 V, 15 Ω) is found the same way.
```

Look at the last step carefully: the dependent source $3i_x$, with $i_x = I$, behaves exactly like a **3 Ω resistor**. This is a useful picture:

```remember
- A CCVS $v = k\,i_x$ where $i_x$ is the current **through the source itself** acts like a resistance of $k$ ohms.
- A VCCS $i = g\,v_x$ where $v_x$ is the voltage **across the source itself** acts like a conductance $g$ (resistance $1/g$).
- A dependent source can make $R_{Th}$ **negative** (the network can give out power).
- A network with **only** dependent sources and resistors has $V_{Th} = 0$: it is just a resistance.
```

## An op-amp as a current source

Thevenin/Norton thinking also explains an op-amp circuit: a load placed **inside** the feedback loop of an op-amp with a resistor $r$ from the − input to ground.

```example Op-amp current source
:::given
$V$ is divided by $R_1$ and $R_2$ and fed to the + input. The load is in the feedback path (output to − input); a resistor $r$ goes from the − input to ground.
:::find
What the circuit is, seen by the load.
:::step + input voltage (divider)
$V_+ = \dfrac{R_2}{R_1 + R_2}V$
:::step Virtual short: the − input is also at $V_+$, so the voltage across $r$ is
$V_+$
:::step Current in $r$ (no current enters the op-amp input, so this current comes through the load)
$I = \dfrac{V_+}{r} = \dfrac{R_2}{R_1 + R_2}\cdot\dfrac{V}{r}$
:::answer
The load current does not depend on the load: the circuit is a **current source** of $\dfrac{R_2V}{(R_1+R_2)r}$ (Norton form with $R_N = \infty$).
```

## How the exam asks it

```remember
- Never switch off a dependent source.
- $R_{Th} = V_{oc}/I_{sc}$, or by test source $V_t/I_t$.
- CCVS controlled by its own current → acts as a resistance.
- Only dependent sources → $V_{Th} = 0$.
```

```watchout
- With a test source, the controlling variable ($i_1$ here) must be written in terms of the test current.
- Watch the sign: an opposing dependent source subtracts and can give a negative resistance.
```

**Typical GATE-style question:** To find $R_{th}$ of a circuit with only dependent sources, you (A) short all sources (B) apply a test source and find $V_t/I_t$ (C) use $V_{oc}/I_{sc}$, which is always defined (D) open all sources. Answer: (B); here $V_{oc} = I_{sc} = 0$.
