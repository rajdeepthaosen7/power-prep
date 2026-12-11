## What a control system does

A **control system** makes some quantity follow the value we want, automatically. A geyser thermostat keeps the water at 60 °C; an automatic voltage regulator (AVR) keeps an alternator's terminal voltage at 11 kV; a governor keeps a turbine's speed at 3000 rpm while the load changes. This subject is about how such systems behave and how to design them so they are fast, accurate and stable.

```definition
- **Plant** (process): the thing being controlled, for example a motor, a boiler, a generator.
- **Controlled variable** (output, $c(t)$): the quantity we want to control (speed, voltage, temperature).
- **Reference input** ($r(t)$): the value we want the output to have (the set point).
- **Controller**: the part that decides what to do to the plant, for example an amplifier, a relay, a PID circuit.
- **Disturbance**: an unwanted input that pushes the output away (a load change, a gust of wind).
```

## Open-loop and closed-loop systems

```definition
**Open-loop system:** the control action does **not** depend on the output. The controller acts on the plant according to the input alone and never checks the result.

**Examples:** an electric toaster run on a timer, a washing machine on a fixed programme, a traffic signal on fixed timing, an electric fan on a regulator setting.

**Closed-loop (feedback) system:** the output is measured and **fed back**; the controller acts on the **error** $e(t) = r(t) - c(t)$, the difference between what we want and what we have.

**Examples:** a thermostat-controlled heater, an AVR, a speed governor, a person driving a car while watching the road.
```

![Open-loop system (input → controller → plant → output) and closed-loop system (the output is measured and subtracted from the reference at a summing point to make the error)](fig:ct1-open-closed)

```remember
| | Open loop | Closed loop |
|---|---|---|
| Uses the output? | No | Yes (feedback) |
| Accuracy | Depends on calibration; drifts | High; corrects itself |
| Effect of disturbances and parameter changes | Not corrected | Reduced |
| Stability | No stability problem from feedback | Can become unstable (oscillate) if badly designed |
| Cost and complexity | Simple, cheap | More parts (sensor, comparison) |
| Bandwidth (speed) | Lower | Higher |
```

The price of feedback is the risk of **instability**: if the system over-corrects, the output can swing more and more. Much of this subject (Routh, root locus, Bode, Nyquist) is about avoiding that.

## Servomechanisms and regulators

```definition
- **Servomechanism:** a feedback system whose output is a **mechanical position** (or its derivative, speed) that must follow a changing reference. Examples: a radar antenna tracking a plane, a robot arm.
- **Regulator:** a feedback system that keeps the output at a **constant** reference despite disturbances. Examples: AVR, speed governor, voltage stabiliser.
```

## Linear and time-invariant control systems

Almost all of this subject treats systems that are **linear** (superposition holds) and **time-invariant** (constant coefficients). For them we can use the Laplace transform and the **transfer function** (Topics 2 and 3). A real system is usually made linear by studying small changes around a working point.

## How the exam asks it

- Open loop: no feedback; simple but not self-correcting. Closed loop: acts on the error $r - c$; accurate, less sensitive, faster, but may become unstable.
- Plant, controller, reference, output, error, disturbance.
- Servomechanism: output follows a moving reference (position/speed). Regulator: output held constant.

**Typical GATE-style question:** Which is an advantage of a closed-loop system over an open-loop one? (A) cheaper (B) always stable (C) less sensitive to parameter changes (D) needs no sensor. Answer: (C).
