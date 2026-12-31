## Why commutation is needed

Think of a ball that has rolled into a hollow. A push started it rolling, but no push from the same side will lift it out again: you have to go round and lift it from below. A conducting SCR is like that ball. The gate pulse put it into conduction, and the gate cannot take it out. Something in the **main circuit** must do it.

Why can the gate not turn it off? Recall the two-transistor model of the SCR (lesson 3). Once on, each inner transistor supplies the base current of the other. The gate current is no longer needed, so taking it away changes nothing. The loop only breaks when the anode current falls so low that the two transistors can no longer feed each other: below the **holding current** $I_H$.

Bringing the current to zero is only half the job. Just after the current stops, the middle junction $J_2$ is still full of carriers (stored charge). If a forward voltage came back at once, these carriers would turn the SCR straight on again. So the circuit must also hold a **reverse voltage** across the SCR for a short time, while the carriers recombine and $J_2$ regains its blocking power.

Turning an SCR off in this way is called **commutation**: (1) bring the anode current below $I_H$ (in practice to zero), then (2) keep a reverse voltage on it long enough.

```definition
- **Commutation**: turning off a conducting thyristor by bringing its anode current below the holding current and then holding a reverse voltage across it.
- **Device turn-off time** $t_q$: the time from the instant the anode current reaches zero until the SCR can again block a forward voltage without turning on. It is a property of the SCR (about 10 to 200 μs).
- **Circuit turn-off time** $t_c$: the time **for which the SCR is reverse biased by the commutation circuit** (after its current has become zero). It is a property of the circuit.
- Reliable turn-off needs $t_c > t_q$ (with a safety margin).
```

```remember
The SCR decides $t_q$; the circuit decides $t_c$. If the circuit gives less time than the SCR needs ($t_c < t_q$), the SCR turns on again by itself when the forward voltage returns. This is a **commutation failure**.
```

```example Worked example 1: is the circuit turn-off time enough?
An SCR has a turn-off time of 40 μs. A commutation circuit keeps it reverse biased for 25 μs. Will it turn off? What should be done?
:::given $\given{t_q = 40\ \mu\text{s}}$, $\given{t_c = 25\ \mu\text{s}}$
:::find whether turn-off succeeds
:::idea The SCR needs rest to forget. If the voltage returns too early, it goes on again.
:::step Compare.
$t_c = 25 < t_q = 40$
:::step The stored charge is not gone when the forward voltage returns.
the SCR turns on again
:::answer $\ans{\text{No. Increase } t_c \text{ (larger capacitor) or use a faster SCR}}$
:::more **A tired guard:** when the current has gone, the inside is still full of charge. It needs 40 µs of quiet. If the voltage knocks after 25, the door opens by itself: no gate pulse needed.

**Wrong turns**
- Comparing the other way.
- "Current is zero, so it is off."

**Two times, two owners:** $t_q$: property of the **device** (data sheet). $t_c$: given by the **circuit**. The circuit must be the more patient one: $t_c > t_q$, usually 1.5 to 2 times.

**Two classes of thyristors:** converter grade ($t_q$ 50 to 200 µs, for 50 Hz) and inverter grade (5 to 50 µs, dearer).

**In a line-commutated inverter** $t_c$ is the margin angle: $\gamma/\omega$: at 5° and 50 Hz: 278 µs. If it gets too small: commutation failure: a real trouble in HVDC.
:::remember **t_c > t_q, with margin.**
```

## Natural and forced commutation

There are two ways the current can be brought to zero.

**On an ac supply** the supply does it for us. Every half cycle the supply voltage reverses. The current in the SCR falls to zero by itself, and then the reversed supply voltage keeps the SCR reverse biased for the rest of the half cycle. Nothing extra is needed. This is **natural** or **line commutation**.

**On a dc supply** the current never falls to zero by itself, because the supply never reverses. An extra **commutation circuit** (usually a capacitor and an inductor, sometimes an auxiliary SCR) must force the current to zero. This is **forced commutation**.

```remember
- **Natural (line) commutation**: on an ac supply the anode current falls to **zero** by itself every half cycle, and the supply then applies a reverse voltage. Used in controlled rectifiers, ac voltage controllers and cycloconverters. Natural commutation happens when the **anode current becomes zero**.
- **Forced commutation**: on a dc supply the current never falls to zero by itself, so an extra **commutation circuit** (capacitor, inductor, auxiliary SCR) forces it to zero. Used in choppers and thyristor inverters. A force-commutated **current source inverter** uses **capacitors** for commutation.
```

Books sort commutation circuits into six classes, by **what** brings the current to zero. The table gives the idea of each in one line; classes A and B are worked out step by step in the next sections, C and D after them, and F is the natural commutation just described. GATE and APSC both ask which class is which.

```remember
| Class | Name | How it works |
|---|---|---|
| A | Self (load) commutation, by resonating the load | series LC with the load; the current rings to zero |
| B | Self commutation by an LC circuit (resonant pulse) | LC across the SCR rings and reverses the current through it |
| C | Complementary commutation | firing one SCR turns off another through a capacitor |
| D | Impulse (auxiliary SCR) commutation | a charged capacitor switched across the SCR by an auxiliary SCR |
| E | External pulse commutation | a pulse from an outside source |
| F | Line (natural) commutation | the ac supply |
```

```watchout
"Commutation" also means something else in dc machines: reversing the current in a coil as it passes the brushes. There, **interpoles** help commutation. A matching question that mixes machines and power electronics may want this meaning.
```

## Series LC turn-off (class A): how long does the SCR conduct?

Put an SCR in series with an inductor $L$ and a capacitor $C$ on a dc source $V$, with the capacitor uncharged. Fire the SCR at $t = 0$. What current flows, and for how long?

**Step 1, write the loop equation.** With the SCR on (taken as a short):

$$V = L\frac{di}{dt} + v_C,\qquad v_C = \frac{1}{C}\int_0^t i\,dt$$

**Step 2, differentiate once** to remove the integral ($V$ is constant, so its derivative is zero):

$$0 = L\frac{d^2i}{dt^2} + \frac{i}{C}\quad\Rightarrow\quad \frac{d^2i}{dt^2} = -\omega_0^2\,i,\qquad \omega_0 = \frac{1}{\sqrt{LC}}$$

A quantity whose second derivative is minus a constant times itself is a sine or a cosine: $i = A\sin\omega_0t + B\cos\omega_0t$.

**Step 3, use the starting values.** At $t = 0$ the inductor current is zero, so $B = 0$. Also at $t = 0$ the capacitor is uncharged, so all of $V$ appears across $L$: $L\,di/dt = V$. Since $di/dt = A\omega_0$ at $t = 0$, we get $A = V/(\omega_0L) = V\sqrt{C/L}$.

```formula
$$i(t) = V\sqrt{\frac{C}{L}}\,\sin\omega_0t,\qquad \omega_0 = \frac{1}{\sqrt{LC}},\qquad v_C = V(1 - \cos\omega_0t)$$
- The current returns to zero at $\omega_0t = \pi$, after $t = \pi\sqrt{LC}$. It cannot reverse through the SCR, so the SCR turns off.
- Peak current $V\sqrt{C/L}$; the capacitor ends charged to $2V$.
- After turn-off the capacitor (at $2V$) is above the supply ($V$), so the SCR sees a reverse voltage of $V$: it is commutated.
```

```example Worked example 2: conduction time of a series LC circuit
An SCR in series with $L = \dfrac{100}{\pi}\ \mu\text{H}$ and $C = \dfrac{100}{\pi}\ \mu\text{F}$ is fired once on 15 V dc. The capacitor starts uncharged and the latching and holding currents are zero. How long does it conduct?
:::given $\given{L = (100/\pi) \times 10^{-6}}$ H, $\given{C = (100/\pi) \times 10^{-6}}$ F
:::find conduction time
:::idea L and C swing by themselves; after a half swing the current is zero and the SCR goes off.
:::step $LC$.
$\left(\dfrac{100}{\pi}\right)^2 \times 10^{-12}$
:::step $\sqrt{LC}$.
$\dfrac{100}{\pi} \times 10^{-6}$ s
:::step Half cycle $\pi\sqrt{LC}$.
$\pi \times \dfrac{100}{\pi} \times 10^{-6} = 100 \times 10^{-6}$ s
:::answer $\ans{100\ \mu\text{s}}$
The 10 μs gate pulse and the 15 V do not change the time.
:::more **A swing:** the time for one swing does not depend on how high you start. So the 15 V are unimportant, only L and C count.

**Wrong turns**
- $2\pi\sqrt{LC}$ = 200 µs: a full cycle: but the SCR stops at the first zero of the current: half.
- Working with π numerically: the numbers are chosen so that π cancels.

**What is left?** The capacitor ends at 30 V: twice the source. Then the SCR sees −15 V: it is turned off safely. Peak current: $V\sqrt{C/L} = 15$ A.

**Self-commutation (class A):** the load itself brings the current to zero. Used in series inverters for heating: frequency above 1 kHz.

**Why is the gate pulse not important?** The current passes the latching current after some µs, then the gate is no longer needed.
:::remember **t = π√(LC).** The voltage does not matter.
```

## An LC circuit across a conducting thyristor (class B)
<!-- exam: gate -->

Now the SCR is already carrying a steady load current $I$, and a charged capacitor with an inductor is connected **across** it (by closing a switch, or by firing an auxiliary SCR). This is how a resonant-pulse (class B) circuit turns an SCR off.

The key idea: the SCR is (almost) a short, so the LC loop through the SCR is a loop of its own. The ringing current of that loop **adds to or subtracts from** the load current in the SCR.

**Step 1, the ringing current.** A capacitor charged to $V_0$ discharging through $L$ (inductor current zero at the start) gives, by the same working as above,

$$i_{LC} = V_0\sqrt{\frac{C}{L}}\,\sin\omega_0t = I_p\sin\omega_0t$$

**Step 2, its direction through the SCR.** Follow the current out of the capacitor's **positive** plate. If it enters the SCR at the cathode (against the load current), the SCR current is $I - I_p\sin\omega_0t$. If it enters at the anode, the SCR current is $I + I_p\sin\omega_0t$.

**Step 3, find when the SCR current first reaches zero.**

```formula
- Ringing opposes the load current: $i_T = I - I_p\sin\omega_0t = 0$ at $\sin\omega_0t = \dfrac{I}{I_p}$ (first time, in the first half cycle).
- Ringing aids the load current first: $i_T = I + I_p\sin\omega_0t = 0$ at $\sin\omega_0t = -\dfrac{I}{I_p}$, i.e. at $\omega_0t = \pi + \sin^{-1}\dfrac{I}{I_p}$ (in the second half cycle).
- Turn-off needs $I_p > I$: the ring must be bigger than the load current.
```

```example Worked example 3: ringing against the load current
An SCR carries a steady 5 A. A capacitor of 10 μF charged to 100 V, in series with a 1 mH inductor, is switched across it so that its discharge current flows through the SCR from cathode to anode. How long after the switch closes does the SCR turn off?
:::given $\given{I = 5}$ A, $\given{C = 10\ \mu\text{F}}$, $\given{L = 1}$ mH, $\given{V_0 = 100}$ V
:::find time to turn off
:::idea The ringing current runs against the load current. When both are equal the SCR has none left.
:::step Ringing frequency.
$\omega_0 = 1/\sqrt{10^{-3} \times 10^{-5}} = 1/10^{-4} = 10^4$ rad/s
:::step Peak ringing current.
$I_p = 100\sqrt{10^{-5}/10^{-3}} = 100 \times 0.1 = 10$ A
:::step It opposes the load current.
$i_T = 5 - 10\sin(10^4t)$
:::step Zero when $\sin(10^4t) = 0.5$, first at $10^4t = \pi/6$.
$t = \dfrac{\pi/6}{10^4} = 52.4 \times 10^{-6}$ s
:::answer $\ans{\approx 52\ \mu\text{s}}$
:::more **A counter-stream:** 5 A flow down. A wave of up to 10 A comes up. When it reaches 5, nothing is left in the SCR.

**Wrong turns**
- Waiting for the peak (90°): 157 µs.
- $\sin^{-1}(0.5) = 30$: degrees and rad/s mixed: use π/6.

**Condition for success:** $I_p > I$: here 10 > 5 ✓. If the load took 12 A, it would never turn off: overload is dangerous for forced commutation: the time when one needs it most.

**Will it rest long enough?** The capacitor has at this moment still $100\cos30° = 86.6$ V: this lies backwards across the SCR and then falls, as the load current discharges it: about $\dfrac{CV}{I} = \dfrac{10^{-5}\times86.6}{5} = 173$ µs ✓ more than enough.
:::remember **I_p sin ωt = I. I_p = V√(C/L).**
```

```example Worked example 4: ringing that first aids the load current
A 100 V supply feeds a 4 Ω load through a thyristor T. A 1 μF capacitor and a 4 μH inductor in series are connected across T. In steady state with T off, the capacitor is charged to 100 V with its positive plate on T's anode. T is fired at $t = 0$. How long does it conduct?
:::given $\given{V = 100}$ V, $\given{R = 4\ \Omega}$, $\given{C = 1\ \mu\text{F}}$, $\given{L = 4\ \mu\text{H}}$
:::find conduction time
:::idea Here the ring first adds to the load current. Only in its second half does it work against it.
:::step Load current once T is on.
$I = 100/4 = 25$ A
:::step Ringing frequency.
$\omega_0 = 1/\sqrt{4 \times 10^{-6} \times 10^{-6}} = 1/(2 \times 10^{-6}) = 5 \times 10^5$ rad/s
:::step Peak ringing current.
$I_p = 100\sqrt{10^{-6}/(4 \times 10^{-6})} = 100 \times 0.5 = 50$ A
:::step The capacitor's positive plate is on the anode, so its discharge first flows anode to cathode: it **aids** the load current.
$i_T = 25 + 50\sin(5 \times 10^5t)$
:::step Zero when $\sin\omega_0t = -0.5$; the first time is $\omega_0t = \pi + \pi/6 = 7\pi/6$.
$t = \dfrac{7\pi/6}{5 \times 10^5} = 7.33 \times 10^{-6}$ s
:::answer $\ans{7.33\ \mu\text{s}}$
The resistor does not change the ring: the LC loop closes through T itself.
:::more **First with the wind, then against it:** half a turn helping: up to 75 A; then the ring turns round and pulls the current down.

**Wrong turns**
- π/6 at once: 1.05 µs: that is the case of the example before. Always ask first: which plate is +, and which way does the first current run?
- Letting the load current swing too: it is fixed by 100 V and 4 Ω while T is on.

**Largest current in T:** 75 A: three times the load: the device must be chosen for this.

**Condition:** 50 > 25 ✓.

**Picture:** draw a sine on a pedestal of 25: where does it first touch zero? At 210°: ✓ 7π/6.

**This is class B (resonant pulse):** T turns itself off after a fixed time: a chopper with fixed on-time and variable frequency.
:::remember **Aids first: 180° + sin⁻¹(I/I_p).**
```

## Complementary and impulse commutation: the turn-off time
<!-- exam: gate -->

These two classes keep the SCR reverse biased by a capacitor whose voltage has to swing from $-V$ through zero. The **circuit turn-off time** $t_c$ is how long that swing takes to reach zero.

**Class D, impulse commutation (constant load current).** A capacitor charged to $V$ is put across the main SCR, with its polarity reverse biasing it. The load current $I$ (held steady by an inductive load) now flows through the capacitor instead. A constant current changes a capacitor's voltage at a steady rate $I/C$. The voltage must fall from $V$ to zero:

$$t_c = \frac{CV}{I}$$

**Class C, complementary commutation (resistive loads).** Two SCRs each feed their own resistor $R$, with a capacitor between their anodes. Firing one SCR puts the capacitor voltage $-V$ across the other. The capacitor then charges through $R$ towards $+V$ with time constant $RC$:

$$v(t) = V - 2Ve^{-t/RC}$$

It crosses zero when $e^{-t/RC} = \tfrac12$:

$$t_c = RC\ln 2 \approx 0.693\,RC$$

```formula
- Impulse (class D), constant current $I$: $t_c = \dfrac{CV}{I}$, so $C = \dfrac{It_c}{V}$.
- Complementary (class C), resistive load $R$: $t_c = RC\ln 2$, so $C = \dfrac{t_c}{R\ln 2}$.
- In both, choose $C$ so that $t_c$ exceeds the SCR's turn-off time $t_q$ with a margin.
```

```example Worked example 5: capacitor for complementary commutation
Two SCRs feed two 10 Ω resistors from a dc supply and commutate each other through a capacitor. Each SCR has a turn-off time of 20 μs. What is the smallest capacitor that works?
:::given $\given{R = 10\ \Omega}$, $\given{t_q = 20\ \mu\text{s}}$
:::find smallest $C$
:::idea The capacitor holds the voltage reversed until it has come up to zero.
:::step Set $t_c = t_q$.
$RC\ln2 = 20 \times 10^{-6}$
:::step Solve.
$C = \dfrac{20 \times 10^{-6}}{10 \times 0.693} = 2.89 \times 10^{-6}$ F
:::answer $\ans{\approx 2.9\ \mu\text{F}}$ (a larger value in practice, for a margin)
:::more **Where does ln 2 come from?** The capacitor goes from −V towards +V. It is at zero when half of the way 2V is done: $e^{-t/RC} = \frac12$: t = RC ln 2 ✓. During this time the old SCR has reverse voltage.

**Wrong turns**
- $C = t/R = 2$ µF: ln 2 forgotten: too small by 30%.
- Using both resistors: only the one through which C is charged.

**With margin 2:** 5.8 µF: take 6.8.

**Note:** the supply voltage does not appear: so it works at every voltage. But at higher **load current** (smaller R) the time gets shorter: this circuit too suffers from overload.

**Where used?** The oldest SCR flip-flop: turning one on kills the other: static switches and flashers. Class C.
:::remember **t_c = RC ln 2 = 0.693RC.**
```

## Anti-parallel diode across a thyristor

If a diode is connected in anti-parallel with an SCR, the reverse voltage across the SCR during turn-off is only the diode's forward drop (about 1 V). With so little reverse voltage the stored charge is pulled out slowly. So the **turn-off time increases**, but the reverse current, and with it the **turn-off power loss, decrease**.

```remember
- Anti-parallel diode: reverse voltage on the SCR only about 1 V.
- Turn-off time goes **up**; turn-off loss goes **down**.
- Such an SCR (an asymmetric or reverse-conducting thyristor) is used in inverters, where a diode across each switch is needed anyway.
```

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC asks the definitions, almost word for word.

- Commutation = turning a thyristor off: bring its current below $I_H$ and hold a reverse voltage.
- **Circuit turn-off time**: the time for which the SCR is reverse biased by the commutation circuit. It must be more than the device turn-off time.
- Natural (line) commutation happens when the anode current becomes zero, on an ac supply. Forced commutation is needed on dc (choppers, inverters).
- A gate pulse cannot turn a conducting SCR off.

**Typical APSC-style question:** Circuit turn-off time of an SCR is defined as the time (A) taken by the SCR to turn off (B) required for the SCR current to become zero (C) for which the SCR is reverse biased by the commutation circuit (D) for which the SCR is reverse biased to reduce its current below the holding current. Answer: (C).

### What GATE asks
<!-- exam: gate -->

GATE gives an LC circuit and asks for a time.

- Series LC from an uncharged capacitor: conducts for $\pi\sqrt{LC}$; peak $V\sqrt{C/L}$; capacitor ends at $2V$.
- LC across a conducting SCR: write $i_T = I \mp I_p\sin\omega_0t$, find the first zero. Check the capacitor's polarity to choose the sign.
- Impulse: $t_c = CV/I$. Complementary: $t_c = RC\ln2$.
- Anti-parallel diode: turn-off time up, turn-off loss down.

**Typical GATE-style question:** An SCR in series with an uncharged 1 μF capacitor and a 1 mH inductor is fired from a dc source. It conducts for about (A) 31.4 μs (B) 99 μs (C) 157 μs (D) 314 μs. Answer: (B); $\pi\sqrt{LC} = \pi \times 31.6\ \mu\text{s} \approx 99\ \mu\text{s}$.
