## Why this subject

Every electrical engineer handles quantities that change with time: the voltage of a supply, the current in a motor, the reading of a sensor, the output of a relay, the readings stored by a digital meter. **Signals and Systems** gives one common language for all of them. Once we know this language, a filter, a control loop, a protection relay and a digital meter can all be studied with the same few tools.

Think of music. A song is a sound that changes with time. A loudspeaker, an amplifier and a recording app all "do something" to that sound. In this subject the song is a **signal**, and the speaker, the amplifier and the app are **systems**. The same two words describe a 50 Hz supply and the relay that watches it.

This first chapter needs no other subject. It teaches the words, the basic signals, the simple operations on signals, how "big" a signal is (energy, power, average and RMS), and the properties a system can have. Chapter 2 onwards (convolution, Fourier, Laplace) stands on these words, so it pays to learn them slowly and well.

## What a signal is

Look at three things an engineer may watch on a screen:

![Three everyday signals: the mains voltage swinging up and down, the speed of a motor rising after switch-on, and the temperature of a transformer changing over a day](fig:sg1-signal-examples)

Each picture has **time** along the bottom and **some quantity** going up. The quantity changes as time goes on, and the way it changes tells us something: the voltage tells us the supply frequency, the speed curve tells us how quickly the motor starts, the temperature curve tells us when the transformer is loaded. That "something it tells us" is the **information**. A quantity that never changes tells us almost nothing new; a changing one does.

```definition
A **signal** is any quantity that changes with time (or with some other variable) and carries information.

**Examples:** the voltage across a resistor, the speed of a motor, the temperature of a transformer, the sound in a microphone, the list of readings stored by a data logger every second.

We write a signal as a function: $x(t)$ is "the value of the signal $x$ at the time $t$".
```

**Reading the notation.** In $x(t)$, the letter $x$ is the **name** of the signal (like the name of a person) and $t$ is the **time** in seconds. The whole thing $x(t)$ is a **number**: the value at that time. For the mains voltage $v(t) = 325\sin(100\pi t)$ V, at $t = 0.005$ s we get $v(0.005) = 325\sin(0.5\pi) = 325 \times 1 = 325$ V, the peak. So "$v(0.005) = 325$" just means "at 5 ms the voltage is 325 V".

## Continuous-time and discrete-time signals

Now look at the same wave in two ways.

![Left: a continuous-time signal x(t), a smooth curve with a value at every instant. Right: a discrete-time signal x[n], only dots at n = 0, 1, 2, ..., taken from the dashed curve](fig:sg1-ct-dt)

On the left, the curve has a value at **every** instant. Pick any time, even $t = 1.2345$ s, and the curve gives a value. On the right we have only **dots**: one value at $n = 0$, one at $n = 1$, one at $n = 2$, and nothing in between. Between two dots the signal is **not zero**; it simply **does not exist**. Think of film: a film camera takes 24 separate pictures each second. The real scene went on between the pictures, but the film holds only the pictures.

```definition
A **continuous-time (CT) signal** $x(t)$ has a value at **every** instant $t$. The time $t$ is a real number. Example: the mains voltage $v(t) = 325\sin(100\pi t)$ V.

A **discrete-time (DT) signal** $x[n]$ has values only at separate instants, numbered by an **integer** $n$ (..., −2, −1, 0, 1, 2, ...). It is a list of numbers. Example: the voltage read by a digital meter once every second: $x[0] = 230$, $x[1] = 231$, $x[2] = 229$, ...

**Notation:** round brackets $x(t)$ for continuous time, square brackets $x[n]$ for discrete time. Some books (and ESE papers) write $x(n)$ for a discrete signal; the meaning is the same.
```

**What is $n$?** It is the **sample number**: "the 0th reading, the 1st reading, the 2nd reading". It is a counting number, so it has **no unit**, and it can never be 1.5. That is why $x[1.5]$ has no meaning, while $x(1.5)$ is perfectly fine.

### Making a discrete signal by sampling

A discrete signal is often made by **sampling** a continuous one: read $x(t)$ every $T_s$ seconds. The $n$-th reading is taken at the time $t = nT_s$ (the 0th at 0, the 1st at $T_s$, the 2nd at $2T_s$, and so on). So the $n$-th sample is simply the value of $x(t)$ at that time:

```formula
$$x[n] = x(nT_s)$$
$T_s$ = **sampling period** (seconds between two samples). $f_s = 1/T_s$ = **sampling frequency** (samples per second, Hz).
Example: a meter that reads every $T_s = 1$ ms takes $f_s = 1/0.001 = 1000$ samples per second.
```

![The line x(t) = 2t (dashed) sampled every 0.5 s: dots of height 0, 1, 2, 3 at n = 0, 1, 2, 3](fig:sg1-sampling-ramp)

```example Worked example 1: samples of a ramp
The signal $x(t) = 2t$ is sampled every $\given{T_s = 0.5\ \text{s}}$. Write $x[0]$, $x[1]$, $x[2]$ and $x[3]$.
:::given $x(t) = 2t$, $T_s = 0.5$ s
:::find $x[n] = x(nT_s)$ for $n = 0, 1, 2, 3$
:::idea A camera takes a picture every half second. The n-th picture shows the moment n·T.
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
:::more **Round and square brackets:** $x(t)$: any moment. $x[n]$: only numbered moments. Between $x[1]$ and $x[2]$ there is not "zero", there is **nothing**: no picture was taken.

**Wrong turns**
- $x[3] = 2\times3 = 6$: n used as time.
- Starting to count at 1: the first sample is number 0.

**Change one thing:** T = 0.1 s: $x[n] = 0.2n$: more points, smaller steps. The same line, seen more finely.

**Can one get x(t) back from the samples?** For this line yes. In general only if one samples fast enough: more than twice per period of the highest frequency: the sampling theorem of Chapter 6.

**Where you meet it:** a CD takes 44 100 samples a second; a digital energy meter some thousands; your phone when you speak: 8000.
:::remember **x[n] = x(nT_s).**
```

Notice one small thing in the answer: the continuous signal was $2t$, but the discrete one is $n$. The "2" disappeared because each step of $n$ is 0.5 s, and $2 \times 0.5 = 1$. **A discrete signal does not remember $T_s$**; it is just a list. If someone hands you only the list $0, 1, 2, 3$, you cannot tell whether it came from $2t$ sampled every 0.5 s or from $t$ sampled every 1 s.

```example Sampling the mains voltage
The voltage $x(t) = \given{10}\sin(100\pi t)$ is sampled every $\given{2.5}$ ms, starting at $t = 0$. Find $x[0]$ and $x[1]$.
:::given $x(t) = 10\sin(100\pi t)$, $T_s = 2.5$ ms $= 0.0025$ s
:::find $x[0]$, $x[1]$
:::idea First the time, then the angle, then the sine.
:::step Sample 0 is at $t = 0$. $\fx{x[n] = x(nT_s)}$
$x[0] = 10\sin(0) = 0$
:::step Sample 1 is at $t = 1 \times 0.0025$ s. The angle there:
$100\pi \times 0.0025 = 0.25\pi = \pi/4$ rad (that is 45°)
:::step Value.
$x[1] = 10\sin(45°) = 10 \times 0.707 = 7.07$
:::answer $\ans{x[0] = 0,\ x[1] \approx 7.07}$
**Sense check:** one cycle of 50 Hz lasts 20 ms; 2.5 ms is one eighth of it, so the angle has moved one eighth of 360°, which is 45° ✓.
:::more **The short way:** what part of a period is 2.5 ms? $\dfrac{2.5}{20} = \frac18$ → 45°.

**Wrong turns**
- Calculator in degrees with π in it: sin(0.785°) = 0.0137: the angle in this formula is in **radian**.
- ms not changed.

**Go on:** x[2]: 90°: 10; x[3]: 7.07; x[4]: 0; x[5]: −7.07 … after 8 samples all starts again: $N = 8$. As $\Omega = \dfrac{\pi}{4}$: $\dfrac{\Omega}{2\pi} = \frac18$ ✓ N = 8.

**The trap for later:** sampled every 20 ms one always gets 0: the samples say "there is no voltage": this is aliasing: too slow a camera sees a turning wheel standing still.

**Peak and rms:** 10 V is the peak; rms 7.07 V.
:::remember **2.5 ms of 20 ms = 45°.**
```

## Analog and digital

The words "continuous" and "discrete" were about the **time axis** (the bottom). There is a second, separate question about the **value axis** (the side): can the value be **any** number, or only some fixed numbers?

A mercury thermometer can show 36.84 °C or 36.85 °C or anything in between: its value can be **any** number in a range. A digital display with one decimal place can show only 36.8 or 36.9; anything in between is **rounded** to the nearest allowed level. Rounding to fixed levels is called **quantisation**.

```remember
- **Analog** signal: the value can be any number in a range (continuous amplitude).
- **Digital** signal: the value can be only one of a fixed set of levels (for example 0 and 1, or the 256 levels of an 8-bit converter).

So there are four kinds: CT analog (mains voltage), DT analog (samples not yet rounded), DT digital (output of an ADC), and CT digital-looking (a logic waveform). In this subject "discrete" always means discrete **time**.
```

![The four kinds side by side: time is continuous on the left and discrete on the right; the value is free on top and limited to fixed levels (dashed lines) at the bottom](fig:sg1-four-kinds)

Read the picture as a 2 × 2 table. Moving **right** (CT to DT) means "keep only the dots". Moving **down** (analog to digital) means "round every value to the nearest dashed level". An **ADC** (analog-to-digital converter) does both: it samples in time and rounds the value, so its output is a **DT digital** signal (bottom right).

**Why 256 levels for 8 bits?** Each bit is a 0 or a 1, so it has 2 choices. Eight bits give $2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2 = 2^8 = 256$ different patterns, so 256 levels.

```watchout
- "Discrete" in this subject means discrete **time** ($x[n]$), not discrete values. A signal defined only at whole-number times but free to take any value is **discrete-time** (and analog), not "digital".
- Continuous/discrete is about the **time** axis; analog/digital is about the **value** axis. They are two separate questions.
```

## What a system is

A signal alone does nothing. Something has to act on it: amplify it, delay it, filter it, measure it. That "something" is a system.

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

![A system drawn as a box from input to output, with three examples: a resistor, a 2 s delay and a running sum](fig:sg1-system-box)

**Why is the capacitor's output an integral?** A current is charge flowing per second, so the charge stored on the capacitor is the **sum of all the current that has flowed in until now**: $q(t) = \int_{-\infty}^{t} i(\tau)\,d\tau$. The voltage of a capacitor is $v = q/C$. Put the two together and you get the formula in the box. Like a water tank: the water level now depends on everything that has flowed in so far, not only on the flow at this instant.

**A note on $\tau$.** Inside $\int_{-\infty}^{t} i(\tau)\,d\tau$ we cannot use $t$ twice: $t$ is the "now" at which we want the voltage, fixed during the adding. The integral must run over **all earlier times**, so we give them another name, $\tau$ (tau). $\tau$ is a "dummy" time: it sweeps from $-\infty$ up to $t$ and then disappears from the answer.

A system is described by its **input-output relation**, such as $y(t) = x(t)\cos t$ or $y[n] = x[n] - x[n-1]$. Many exam questions give only this relation and ask which properties the system has (Topic 7 of this chapter). So we must be able to **read** a relation: put a value of $t$ (or $n$) in, and see which input values the output uses.

```example Reading an input-output relation
For $y[n] = x[n] - x[n - 1]$, with input $x[n] = \{\given{2, 5, 9}\}$ at $n = 0, 1, 2$ (zero elsewhere), find $y[0]$, $y[1]$, $y[2]$ and $y[3]$.
:::given $x[0] = 2$, $x[1] = 5$, $x[2] = 9$, all other samples 0
:::find $y[0]$ to $y[3]$
:::idea For each n just write down what the rule asks for.
:::step $n = 0$: needs $x[0]$ and $x[-1]$. $\fx{y[n] = x[n] - x[n - 1]}$
$y[0] = 2 - 0 = 2$
:::step $n = 1$.
$y[1] = x[1] - x[0] = 5 - 2 = 3$
:::step $n = 2$.
$y[2] = x[2] - x[1] = 9 - 5 = 4$
:::step $n = 3$.
$y[3] = x[3] - x[2] = 0 - 9 = -9$
:::answer $\ans{y = \{2, 3, 4, -9\}}$
This system gives the **change** from one sample to the next (a discrete "slope"). Sense check: the input rose by 3 then by 4, and the output shows exactly 3 and 4 ✓.
:::more **A diary of changes:** the bank account shows x; this system tells you what was paid in or out each day.

**Wrong turns**
- Stopping at y[2]: the last −9 comes, because x falls back to zero.
- $x[n-1]$ read as "minus one": it means the sample **before**.

**Check by the sum:** $2 + 3 + 4 - 9 = 0$: the sum of all changes is zero if it begins and ends at zero ✓. A useful test.

**The opposite system:** adding up (accumulator): fed with {2, 3, 4, −9} it gives back {2, 5, 9, 0} ✓. Difference and sum undo each other, like slope and area.

**In signal language:** impulse response $h = \{1, -1\}$: a high-pass: it stops the constant parts. In picture processing it finds edges.
:::remember **x[n] − x[n − 1]: the change.** One output more at the end.
```

```example The identity system
A system is $y(n) = x(n)$. The input is $x(n) = |n|$ for $-3 \le n \le 3$ and 0 elsewhere. Describe the output.
:::given $y(n) = x(n)$; $x(n) = |n|$ on $-3 \dots 3$
:::find $y(n)$
:::idea Output at n uses the input at the same n.
:::step Each output sample copies the input sample at the **same** $n$.
$y(-3) = x(-3) = 3$, $y(-2) = 2$, $y(-1) = 1$, $y(0) = 0$
$y(1) = 1$, $y(2) = 2$, $y(3) = 3$
:::answer $\ans{y(n) = \{3, 2, 1, 0, 1, 2, 3\}}$, exactly the input: no delay, no lead.
A delay would be $y(n) = x(n - 1)$ (output one sample late); a lead would be $y(n) = x(n + 1)$. This "do nothing" system is called the **identity** system, like a plain piece of wire.
:::more **Watch the zero mark:** in a list the arrow (or bold print) under one number shows where n = 0 is. Here the 0 in the middle. Without it, {3, 2, 1, 0, 1, 2, 3} could begin anywhere.

**Wrong turns**
- "As n is negative, |n| is negative": the bars make it positive.
- Delay and advance exchanged: $x(n - 1)$ is **later**: ask when the value x(0) comes out: at n = 1.

**What about memory?** None: y(n) needs only x(n). Causal, linear, time-invariant, stable: the simplest of all systems, but it has all good properties: a good test case for rules.

**In the z domain:** H(z) = 1. In the frequency domain: gain 1, phase 0. Impulse response δ(n). Convolution with δ changes nothing ✓.
:::remember **Identity: no delay.**
```

```remember
**Words to keep straight**
- $t$: continuous time (seconds); $n$: sample number (an integer, no unit).
- $\tau$ (tau): a "dummy" time used inside an integral, such as $\int_{-\infty}^{t} x(\tau)\,d\tau$. It runs over all times up to $t$.
- Input $x$, output $y$; a system turns $x$ into $y$.
- $T_s$: sampling period (s); $f_s = 1/T_s$: sampling frequency (Hz); $x[n] = x(nT_s)$.
```

## How the exam asks it

```remember
- A signal is a quantity that changes with time; $x(t)$ for continuous time, $x[n]$ for discrete time.
- Sampling: $x[n] = x(nT_s)$; the $n$-th sample is the value at time $nT_s$.
- Analog/digital is about the values; continuous/discrete is about the time. An ADC output is DT digital.
- A system turns an input signal into an output signal: $y = T\{x\}$. $y[n] = x[n]$ is the identity system (output = input).
```

**Typical GATE-style question:** A signal defined only at integer values of time n, but able to take any real value, is (A) analog (B) digital (C) discrete-time (D) continuous-time. Answer: (C)
