## What a control system does

Every day you control things without thinking. You turn the shower knob until the water feels right. You press the accelerator a little more when the car slows on a slope. You hold a glass of tea level while walking. In each case there is **something you want** (warm water, 60 km/h, a level glass), and you keep adjusting until you get it.

A **control system** does the same job **automatically**. It makes some quantity follow the value we want, without a person turning knobs all day.

- A **geyser thermostat** keeps the water at about 60 °C.
- An **automatic voltage regulator (AVR)** keeps an alternator's terminal voltage at 11 kV while the load goes up and down.
- A **speed governor** keeps a turbine at 3000 rpm when the grid load changes.
- A **radar antenna** turns to keep pointing at a moving aeroplane.

This subject is about how such systems behave, and how to design them so that they are **fast**, **accurate** and **stable** (they settle down instead of swinging wildly).

## The parts and their names

Before we can talk about any control system, we need names for its parts. Let us take the geyser and name each piece.

![A geyser: the water is the plant, the heater is the actuator, the sensor bulb measures the temperature, and the thermostat compares it with the 60 °C knob and switches the heater; the plot shows the temperature rising and then staying between 58 and 62 °C](fig:ct1-geyser)

- The thing we want to control is the **water** in the tank. That is the **plant**.
- The quantity we care about is the **water temperature**. That is the **output**, or **controlled variable**. We write it $c(t)$: "c" for controlled, "(t)" because it changes with time.
- The knob set at 60 °C tells the system what we want. That is the **reference input**, or **set point**, written $r(t)$.
- The **sensor bulb** in the water measures the temperature. It is the **feedback element** (sensor).
- The **thermostat** compares the measured temperature with the knob setting and decides: heater ON or OFF. It is the **controller**.
- The **heater** is what actually changes the plant. It is the **actuator**.
- Someone opening the hot tap and letting cold water in is an unwanted push on the output. That is a **disturbance**.

```definition
- **Plant** (process): the thing being controlled, for example a motor, a boiler, a generator, the water in a geyser.
- **Controlled variable** (output) $c(t)$: the quantity we want to control (speed, voltage, temperature, position).
- **Reference input** (set point) $r(t)$: the value we want the output to have.
- **Error** $e(t) = r(t) - c(t)$: what we want minus what we have. The error is the signal that drives (actuates) the controller in a closed-loop system.
- **Controller**: the part that decides what to do to the plant (an amplifier, a relay, a thermostat, a PID circuit).
- **Actuator**: the part that applies the decision to the plant (heater, motor, valve, exciter).
- **Feedback element** (sensor): measures the output and sends it back for comparison.
- **Disturbance**: an unwanted input that pushes the output away (a load change, a gust of wind, cold water entering).
```

Look at the plot in the figure. The water starts at 25 °C. The heater stays ON and the temperature rises. Near 62 °C the thermostat switches OFF; the water cools slowly; at 58 °C it switches ON again. So the temperature stays in a narrow band around 60 °C **all by itself**. That is control.

## Open loop and closed loop

There are two ways to run any machine.

**Way 1: decide once and hope.** A toaster on a timer heats the bread for 2 minutes. It never looks at the bread. If the bread is thicker or frozen, it comes out pale; if it is thin, it burns. The toaster does not know and does not care. This is an **open-loop** system.

**Way 2: keep checking and correcting.** A good cook watches the bread and takes it out when it is golden. The cook measures the result (by eye), compares it with what is wanted, and acts on the difference. This is a **closed-loop** or **feedback** system.

![Open-loop system: input goes to the controller and plant, and the output is never checked. Closed-loop system: the output is measured and subtracted from the reference at a summing point to make the error that drives the controller](fig:ct1-open-closed)

The circle in the closed loop is a **summing point**. Its "+" input is the reference $r$, its "−" input is the measured output $c$, so what comes out is $r - c$, the error. Notice the word **loop**: the signal goes from the output back to the input and round again. Open loop means the loop is cut.

```definition
**Open-loop system:** the control action does **not** depend on the output. The controller acts according to the input alone and never checks the result.

Examples: an electric toaster on a timer, a washing machine on a fixed programme, a traffic signal on fixed timing, an electric fan on a regulator setting, an immersion rod without a thermostat.

**Closed-loop (feedback) system:** the output is measured and **fed back**; the controller acts on the **error** $e(t) = r(t) - c(t)$.

Examples: a thermostat-controlled geyser or room heater, an AVR, a turbine speed governor, a person driving a car while watching the road, a traffic signal that uses vehicle sensors.
```

**A quick test to classify any system:** ask "if the output goes wrong, will the system notice by itself?" If yes, there is feedback (closed loop). If no, it is open loop. The fan regulator sets a voltage, but if the fan slows because of dust, nothing notices, so it is open loop.

### Driving a car: a loop with a human in it

Driving is the best everyday picture of feedback. You want the car in the **centre of the lane** (reference). Your **eyes** see where the car actually is (sensor). Your **brain** works out how far off you are (error) and decides how much to turn (controller). Your **hands and the steering** turn the wheels (actuator). The **car** moves (plant).

![Driving as a feedback loop: lane centre as reference, brain as controller, hands and steering as actuator, car as plant, eyes as sensor in the feedback path](fig:ct1-driving)

Close your eyes and the loop is cut. You can still steer "from memory" for a second or two, but any small slope in the road or gust of wind pushes the car off the lane, and you do not correct it. That is exactly the weakness of an open-loop system.

### The AVR: a loop inside a power station

An alternator's terminal voltage falls when the load current rises (more current, more internal drop). The AVR stops this.

![AVR block diagram: set point 11 kV compared with the measured terminal voltage; the error drives the AVR amplifier, the exciter and the alternator; the load change enters the alternator as a disturbance; a PT and rectifier measure the voltage and feed it back](fig:ct1-avr)

Follow the loop in words: load rises → terminal voltage dips → measured voltage is now below 11 kV → error becomes positive → AVR amplifier raises the exciter output → more field current → more flux → the terminal voltage climbs back to 11 kV. No operator touches anything.

```example Worked example 1: open loop or closed loop?
Classify each, with the reason: (a) a geyser whose heater runs for a fixed 20 minutes; (b) a water tank with a float valve that shuts the inlet when the tank is full; (c) a ceiling fan on a step regulator; (d) a turbine speed governor.
:::given
Four systems.
:::find
Open or closed loop, and why.
:::idea Ask only this: does the result come back and change the input?
:::step (a) Does the timer look at the water temperature?
No. It switches off after 20 minutes whatever the temperature.
open loop
:::step (b) The float rises with the water level (it senses the output) and closes the valve when the level is high.
The output acts back on the input valve.
closed loop
:::step (c) The regulator sets a voltage. If the fan slows (dust, low supply), does anything notice?
No.
open loop
:::step (d) The governor measures the shaft speed and opens or closes the steam valve to correct it.
closed loop
:::answer
(a) open, (b) closed, (c) open, (d) closed.
Sense check: the float valve has no electronics, yet it is closed loop. Feedback means "the output affects the action", not "it has a computer".
:::more **Two questions that settle every case:**
1. What is the output that we care about? (temperature, level, speed)
2. Is **this** measured and used?

A timer measures time, not temperature: so the geyser is open loop, however modern its display is.

**Wrong turns**
- "Automatic, so closed loop": a washing machine with a fixed programme is automatic and open loop. One that measures the dirt in the water is closed.
- "A person is not a control system": you driving a car **are** a closed loop: eye, brain, hand.

**More for practice:** traffic light with fixed times: open. Fridge, iron with thermostat: closed. Toaster: open. Cruise control: closed. Your body's 37 °C: closed.

**Which is better?** Open loop is cheap, simple and can never swing. Closed loop is exact, but can become unstable. That is the price which the rest of this subject deals with.
:::remember **Output is looked at → closed loop.** Electronics are not needed.
```

## How feedback fights a disturbance

The real reason we pay for feedback is **disturbances**. Picture a motor running at the speed we want. Suddenly a heavier load is put on its shaft.

![Two plots of output against time. Open loop: after the load is added the output falls and stays low. Closed loop: the output dips a little and the loop pulls it back close to the wanted value](fig:ct1-disturb-ol-cl)

- **Open loop:** the controller does not know the load came on. It keeps giving the same input. The speed falls and **stays** low.
- **Closed loop:** the speed falls a little, so the error $r - c$ becomes positive. The controller sees the error and pushes harder. The speed comes back almost to the wanted value.

Let us put numbers on this. We use only plain multiplication: no calculus yet.

```example Worked example 2: a load disturbance, open loop vs closed loop
A plant gives output $c = 10u - d$, where $u$ is the plant input and $d$ is a disturbance (load). We want $c = 10$.
Open loop: we set $u = 1$ and leave it.
Closed loop: a controller of gain $K = 50$ makes $u = K(r - c)$, with the reference $r$ chosen so that $c = 10$ when $d = 0$.
Find $c$ in each case when a load $d = 2$ comes on.
:::given
$c = 10u - d$; open loop $u = 1$; closed loop $u = 50(r - c)$; $d = 2$.
:::find
$c$ with the load, both ways.
:::idea In open loop no one notices the load. In closed loop the error grows a little and the controller at once gives more.
:::step Open loop, no load
$c = 10\times1 - 0 = 10$
:::step Open loop, load $d = 2$
$c = 10\times1 - 2 = 8$
:::step Open loop: change in output
$10 \to 8$, a fall of 20 %
:::step Closed loop: put $u = 50(r - c)$ into $c = 10u - d$
$c = 10\times50(r - c) - d$
$c = 500r - 500c - d$
:::step Bring the $c$ terms together
$c + 500c = 500r - d$
$501c = 500r - d$
:::step No load: choose $r$ so that $c = 10$
$501\times10 = 500r$
$r = 5010/500 = 10.02$
:::step With the load $d = 2$
$501c = 500\times10.02 - 2 = 5010 - 2 = 5008$
$c = 5008/501 = 9.996$
:::answer
Open loop: 10 → 8 (20 % fall). Closed loop: 10 → 9.996 (0.04 % fall).
Sense check: in the closed loop the disturbance was divided by 501, which is $1 + 10\times50$, "one plus the loop gain". You will meet this $1 + GH$ again and again in this chapter.
:::more **What happens inside, in slow motion?** The load presses the output down a little. The error grows from 0.020 to 0.024; the controller multiplies it by 50 and gives $u = 1.2$ instead of 1.0: just the 0.2 that the plant needs against d = 2 ($10\times0.2$) ✓. So a tiny error remains: it is needed, for without error the controller would give nothing more.

**Wrong turns**
- Expecting exactly 10: a plain gain always leaves a small error. Only an **integrator** removes it fully.
- $\frac{2}{500}$ instead of $\frac{2}{501}$: harmless here, but with small gain wrong: $1 + GK$.

**Change one thing:** K = 5: 1 + 50 = 51: the fall is 0.039: still 50 times better than open loop.

**So why not K = 1 000 000?** Real plants answer with delay: too much gain makes them swing. Chapter 3 and 5 tell how much is allowed.
:::remember **Disturbance ÷ (1 + GK).**
```

The same numbers show the second big benefit: **insensitivity to changes in the plant**. Suppose the plant ages and its gain falls from 10 to 9.

```example Worked example 3: the plant gain drifts
Same system as Worked example 2, no load. The plant gain falls from 10 to 9 ($c = 9u$). Find the new output both ways.
:::given
Plant $c = 9u$; open loop $u = 1$; closed loop $u = 50(r - c)$ with $r = 10.02$.
:::find
New $c$, and the per cent change.
:::idea The same with a tired plant: the loop makes up for it.
:::step Open loop
$c = 9\times1 = 9$, a fall of 10 %
:::step Closed loop: $c = 9\times50(r - c)$
$c = 450r - 450c$
$451c = 450r$
:::step Put $r = 10.02$
$451c = 450\times10.02 = 4509$
$c = 4509/451 = 9.998$
:::answer
Open loop: 10 % change. Closed loop: 0.02 % change.
Sense check: the closed loop cares about the plant gain only weakly, because the loop keeps correcting until the error is tiny. This is "reduced sensitivity" (topic 6 makes it exact).
:::more **Why so little?** If the plant gives less, the error grows, and the controller presses harder: u rises from 1.0 to 1.11: exactly what is missing ($9\times1.11 = 10$).

**With the formula:** sensitivity $\dfrac{1}{1 + GK} = \dfrac{1}{501}$: 10% ÷ 501 = 0.02% ✓.

**Wrong turns**
- Thinking that feedback makes the plant better: the plant is still tired; the loop only works around it.
- Changing r along with it.

**What if the sensor were wrong by 10%?** Then the loop would trust it, and the output would be wrong by nearly 10%. A captain with a false compass steers perfectly to the wrong place. So: cheap plant, good sensor.

**In practice** this is why amplifiers with transistors that differ by a factor of three still have a gain that is exact to 1%.
:::remember **Feedback: the plant hardly matters, H does.**
```

## Open loop vs closed loop: the table, with the reason for every row

Do not learn this table as words. Each row follows from one idea: **the closed loop watches its own output and acts on the error.**

```remember
| | Open loop | Closed loop | Reason |
|---|---|---|---|
| Uses the output? | No | Yes (feedback) | by definition |
| Accuracy | Depends on calibration; drifts with time | High; corrects itself | the loop keeps acting until the error is small, whatever the calibration |
| Effect of disturbances | Not corrected | Greatly reduced (divided by $1 + GH$) | a disturbance changes the output, the error sees it, the controller fights it (Worked example 2) |
| Effect of parameter changes (ageing, temperature) | Passed straight to the output | Reduced by $1 + GH$ | same reason (Worked example 3) |
| Stability | No stability problem from feedback | Can become unstable (oscillate) if badly designed | the correction arrives late or too strong and overshoots, again and again |
| Overall gain | Full plant gain | Reduced (divided by $1 + GH$) | part of the input is cancelled by the fed-back output |
| Bandwidth (speed) | Lower | Higher (faster response) | the loop pushes the system's pole further left (topic 6) |
| Cost and complexity | Simple, cheap | More parts (sensor, comparison) | you must measure the output |
```

## The price of feedback: instability

Feedback is not free. Think of a hotel shower where the hot water takes 5 seconds to arrive. The water is cold, so you turn the knob a lot towards hot. Nothing happens for 5 seconds, so you turn it more. Then scalding water arrives, so you turn it hard towards cold... and again you overshoot. Your corrections are **too big and too late**, and the temperature swings more and more.

![Two shower temperature curves: calm small corrections settle at the comfortable value; big late corrections make swings that grow with time](fig:ct1-overcorrect)

That growing swing is **instability**. An open-loop system cannot do this to itself (if the plant is stable, it stays stable), because there is no loop round which a correction can chase itself. A closed-loop system can. Much of this subject (Routh test, root locus, Bode and Nyquist plots) is about **using feedback without becoming unstable**.

```watchout
- A closed-loop system is **not** "always stable". Feedback can make a stable plant unstable (and can also make an unstable plant stable). This is the main disadvantage of closed loop.
- Feedback does **not** reduce bandwidth: it increases it. It does **not** increase sensitivity: it reduces it.
- A system with a human in the loop (driving, a cook watching toast) is closed loop. A system with a timer is open loop, however clever the timer.
```

## Servomechanisms and regulators
<!-- gate: skip -->

Closed-loop systems come in two flavours, depending on what the reference does.

![Left: a regulator holds a fixed set point and only small dips from load changes appear. Right: a servo's target keeps moving and the output follows close behind](fig:ct1-servo-regulator)

```definition
- **Regulator:** a feedback system that keeps the output at a **constant** reference despite disturbances. The main job is fighting disturbances. Examples: AVR, speed governor, voltage stabiliser, geyser thermostat.
- **Servomechanism (servo):** a feedback system whose output is a **mechanical position** (or its derivative, speed) that must **follow a changing reference**. The main job is tracking. Examples: a radar antenna tracking a plane, a robot arm, a gun turret, the rudder of a ship following the wheel.
```

Memory hook: a **regul**ator keeps things **regul**ar (constant); a **serv**o **serv**es a moving master.

## Linear time-invariant systems

To use the neat mathematics of this subject (Laplace transform, transfer function), the system must have two properties.

1. **Linear:** double the input, the output doubles; apply two inputs together, the output is the sum of the two separate outputs (this is **superposition**). A resistor is linear ($v = Ri$). A diode is not.
2. **Time-invariant:** the system behaves the same today as tomorrow. Its coefficients (mass, resistance, gain) do not change with time. A rocket burning fuel (its mass falling) is time-varying.

Real systems are rarely perfectly linear. A motor saturates, a valve has limits. We make them linear by studying **small changes around a working point**: for a small wobble, almost any smooth curve looks like a straight line. This is called **linearisation**.

```definition
**LTI system** (linear, time-invariant): superposition holds and the coefficients are constant. Only for LTI systems can we define a **transfer function** (topic 3). Topics 2 to 6 assume LTI throughout.
```

## How the exam asks it

```remember
- Open loop: no feedback; simple and cheap, but not self-correcting. Examples: toaster, washing machine on a programme, fixed-time traffic light, fan regulator.
- Closed loop: acts on the error $e = r - c$; accurate, less sensitive to parameter changes, rejects disturbances, faster (more bandwidth), but may become **unstable**. Examples: thermostat, AVR, governor, float valve, human driver.
- Parts: plant, controller, actuator, sensor (feedback element), reference, output, error, disturbance. The **error** actuates the controller.
- Regulator: constant set point, fights disturbances. Servomechanism: output (position or speed) follows a moving reference.
- Transfer-function methods need a linear, time-invariant system.
```

**Typical GATE-style question:** Which is an advantage of a closed-loop system over an open-loop one? (A) cheaper (B) always stable (C) less sensitive to parameter changes (D) needs no sensor. Answer: (C). Reason: the loop corrects any change in the plant, dividing its effect by $1 + GH$; (B) is the classic trap, since feedback can cause instability.
