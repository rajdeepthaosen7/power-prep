## Why this subject

Every electrical engineer handles quantities that change with time: the voltage of a supply, the current in a motor, the reading of a sensor, the output of a relay, the samples stored by a digital meter. **Signals and Systems** gives one common language for all of them. Once we know this language, a filter, a control loop, a protection relay and a digital meter can all be studied with the same few tools.

This first chapter needs no other subject. It teaches the words, the basic signals, the simple operations on signals, how "big" a signal is (energy, power, average and RMS), and the properties a system can have.

## What a signal is

```definition
A **signal** is any quantity that changes with time (or with some other variable) and carries information.

**Examples:** the voltage across a resistor, the speed of a motor, the temperature of a transformer, the sound in a microphone, the list of readings stored by a data logger every second.

We write a signal as a function: $x(t)$ is "the value of the signal $x$ at the time $t$".
```

## Continuous-time and discrete-time signals

```definition
A **continuous-time (CT) signal** $x(t)$ has a value at **every** instant $t$. The time $t$ is a real number. Example: the mains voltage $v(t) = 325\sin(100\pi t)$ V.

A **discrete-time (DT) signal** $x[n]$ has values only at separate instants, numbered by an **integer** $n$ (..., −2, −1, 0, 1, 2, ...). It is a list of numbers. Example: the voltage read by a digital meter once every second: $x[0] = 230$, $x[1] = 231$, $x[2] = 229$, ...

**Notation:** round brackets $x(t)$ for continuous time, square brackets $x[n]$ for discrete time. Some books (and ESE papers) write $x(n)$ for a discrete signal; the meaning is the same.
```

A discrete signal is often made by **sampling** a continuous one: read $x(t)$ every $T_s$ seconds, so $x[n] = x(nT_s)$. $T_s$ is the **sampling period** (seconds between samples).

```example Worked example 1: samples of a ramp
The signal $x(t) = 2t$ is sampled every $\given{T_s = 0.5\ \text{s}}$. Write $x[0]$, $x[1]$, $x[2]$ and $x[3]$.
:::given $x(t) = 2t$, $T_s = 0.5$ s
:::find $x[n] = x(nT_s)$ for $n = 0, 1, 2, 3$
:::step Time of each sample. $\fx{t = nT_s}$
$n = 0$: $t = 0 \times 0.5 = 0$ s
$n = 1$: $t = 1 \times 0.5 = 0.5$ s
$n = 2$: $t = 2 \times 0.5 = 1$ s
$n = 3$: $t = 3 \times 0.5 = 1.5$ s
:::step Value of $x(t) = 2t$ at each time.
$x[0] = 2 \times 0 = 0$
$x[1] = 2 \times 0.5 = 1$
$x[2] = 2 \times 1 = 2$
$x[3] = 2 \times 1.5 = 3$
:::answer $\ans{x[n] = \{0, 1, 2, 3, \dots\}}$, that is $x[n] = n$ for $n \ge 0$.
**Check:** the samples rise by $2 \times 0.5 = 1$ each step, as a line of slope 2 sampled every 0.5 s should.
```

## Analog and digital

These two words are about the **values**, not the time.

```remember
- **Analog** signal: the value can be any number in a range (continuous amplitude).
- **Digital** signal: the value can be only one of a fixed set of levels (for example 0 and 1, or the 256 levels of an 8-bit converter).

So there are four kinds: CT analog (mains voltage), DT analog (samples not yet rounded), DT digital (output of an ADC), and CT digital-looking (a logic waveform). In this subject "discrete" always means discrete **time**.
```

## What a system is

```definition
A **system** is anything that takes an input signal and produces an output signal.

We draw it as a box: input $x(t)$ goes in, output $y(t)$ comes out, and we write $y(t) = T\{x(t)\}$ ("the system $T$ acting on $x$").

**Examples:**
- a resistor: input current $i(t)$, output voltage $v(t) = R\,i(t)$;
- a capacitor: input current, output voltage $v(t) = \tfrac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau$;
- an amplifier with gain 10: $y(t) = 10\,x(t)$;
- a delay line: $y(t) = x(t - 2)$ (the output is the input 2 s late);
- a running sum in a computer: $y[n] = x[0] + x[1] + \dots + x[n]$.
```

A system is described by its **input-output relation**, such as $y(t) = x(t)\cos t$ or $y[n] = x[n] - x[n-1]$. Many exam questions give only this relation and ask which properties the system has (Topic 7 of this chapter).

```remember
**Words to keep straight**
- $t$: continuous time (seconds); $n$: sample number (an integer, no unit).
- $\tau$ (tau): a "dummy" time used inside an integral, such as $\int_{-\infty}^{t} x(\tau)\,d\tau$. It runs over all times up to $t$.
- Input $x$, output $y$; a system turns $x$ into $y$.
```

## How the exam asks it

- A signal is a quantity that changes with time; $x(t)$ for continuous time, $x[n]$ for discrete time.
- Sampling: $x[n] = x(nT_s)$.
- Analog/digital is about the values; continuous/discrete is about the time.
- A system turns an input signal into an output signal: $y = T\{x\}$.

**Typical GATE-style question:** A signal defined only at integer values of time n, but able to take any real value, is (A) analog (B) digital (C) discrete-time (D) continuous-time. Answer: (C)
