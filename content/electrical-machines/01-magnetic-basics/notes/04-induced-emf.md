## Magnetism makes electricity

A current makes a magnetic field. In 1831 Michael Faraday showed the reverse: a magnetic field can make a current, but **only while it is changing**. Push a bar magnet into a coil connected to a galvanometer (a sensitive meter for small currents, with its zero in the middle): the needle kicks. Hold the magnet still: the needle returns to zero. Pull the magnet out: the needle kicks the other way. Push faster: the kick is bigger.

![Faraday's experiment: the meter moves only while the magnet moves](fig:em1-faraday-magnet)

This is **electromagnetic induction**. Every transformer and every generator works on it. Notice the three things the experiment tells us:

1. A **steady** flux, however strong, induces nothing.
2. A **changing** flux induces an EMF; faster change, bigger EMF.
3. The **direction** of the EMF depends on whether the flux is growing or falling.

The rest of this topic turns these three facts into exact laws.

## Flux linkage

A coil of $N$ turns with flux $\Phi$ passing through all of it "links" that flux $N$ times. Each turn is a separate loop of wire, each loop has the flux through it, and the EMFs of the turns add up because the turns are in series. So what matters is not just the flux but flux × turns.

```definition
**Flux linkage** (symbol **λ**, read "lambda", some books write $\psi$) is the flux multiplied by the number of turns it passes through: $\lambda = N\Phi$.

**Unit:** weber-turn (Wb-turn).

**Typical size:** a transformer coil of a few hundred turns on a core with a few milliwebers has a flux linkage of about 1 Wb-turn.
```

```example Flux linkage of a coil
A coil of $\given{500}$ turns has a flux of $\given{2\ \text{mWb}}$ passing through every turn. Find its flux linkage.
:::given $N = 500$, $\Phi = 2\ \text{mWb}$
:::find flux linkage $\lambda$
:::idea The same flux goes through each of the 500 turns, and each one counts it.
:::step Change the flux to webers.
$\Phi = 2\ \text{mWb} = 0.002\ \text{Wb}$
:::step Multiply by the turns. $\fx{\lambda = N\Phi}$
$\lambda = 500 \times 0.002 = 1\ \text{Wb-turn}$
:::answer $\ans{\lambda = 1\ \text{Wb-turn}}$
**Sense check:** 500 turns each linking 2 mWb; $500 \times 2 = 1000$ mWb-turn $= 1$ Wb-turn. ✓
:::remember **λ = N · Φ.**
```

## Faraday's laws and Lenz's law

```remember
**Faraday's first law:** whenever the flux linking a coil changes, an EMF is induced in it. (If the coil is part of a closed circuit, a current flows.)

**Faraday's second law:** the size of the induced EMF equals the rate of change of flux linkage:

$$e = N\dfrac{d\Phi}{dt} = \dfrac{d\lambda}{dt}$$

**Lenz's law:** the induced EMF always acts in a direction that **opposes the change** that produces it. (If the flux is growing, the induced current tries to make flux in the opposite direction; if the flux is falling, it tries to keep it up.)

Faraday's and Lenz's laws together are written with a minus sign:

$$\fx{e = -N\dfrac{d\Phi}{dt} = -\dfrac{d\lambda}{dt}}$$

The minus sign is Lenz's law. In numericals we usually work out the size and fix the direction by Lenz's law.
```

What does $\dfrac{d\Phi}{dt}$ mean in plain words? "How many webers the flux changes by, per second". If the flux changes steadily by $\Delta\Phi$ in a time $\Delta t$, the rate is simply $\Delta\Phi / \Delta t$. (The Greek capital Δ, "delta", means "change in".) If the change is not steady, $\Delta\Phi/\Delta t$ gives the **average** EMF over that time.

Check the unit: Wb/s. Since 1 Wb = 1 V·s, a weber per second is a volt. ✓

![Lenz's law: the induced current makes the coil push back against the magnet](fig:em1-lenz)

Look at the picture. When the N pole is pushed in, the near face of the coil becomes an N pole and pushes the magnet away. When it is pulled out, the near face becomes an S pole and pulls it back. Either way you have to work to move the magnet, and that work is what appears as electrical energy in the circuit.

Lenz's law is really the law of **conservation of energy**. If the induced current helped the change instead of opposing it, the flux would grow by itself and give energy for nothing.

```example Worked example 1: average induced EMF
The flux linking a coil of $\given{400}$ turns falls steadily from $\given{3\ \text{mWb}}$ to $\given{1\ \text{mWb}}$ in $\given{0.02\ \text{s}}$. Find the EMF induced.
:::given $N = 400$, $\Phi_1 = 3\ \text{mWb}$, $\Phi_2 = 1\ \text{mWb}$, $t = 0.02\ \text{s}$
:::find the induced EMF $e$
:::idea Not the flux makes voltage, but its **change**. How much per second, times the turns.
:::step Find the change in flux.
$\Delta\Phi = 3 - 1 = 2\ \text{mWb} = 2 \times 10^{-3}\ \text{Wb}$
:::step Find the rate of change of flux. $\fx{\Delta\Phi \div \Delta t}$
$\Delta\Phi \div \Delta t = (2 \times 10^{-3}) \div 0.02$
$= 0.002 \div 0.02$
$= 0.1\ \text{Wb/s}$
:::step Multiply by the turns. $\fx{e = N\,\Delta\Phi/\Delta t}$
$e = 400 \times 0.1$
$= 40\ \text{V}$
:::answer $\ans{e = 40\ \text{V}}$
**Direction (Lenz):** the flux is falling, so the induced current flows the way that would keep the flux up.
:::remember **e = N · ΔΦ/Δt.**
```

```example Flux reversed by a magnet turned round
A coil of $\given{250}$ turns sits on a magnet that sends $\given{0.8\ \text{mWb}}$ through it. The magnet is turned end to end in $\given{0.05\ \text{s}}$, so the same flux now passes the other way. Find the average EMF.
:::given $N = 250$; flux goes from $+0.8\ \text{mWb}$ to $-0.8\ \text{mWb}$; $\Delta t = 0.05\ \text{s}$
:::find the average EMF
:::idea Turning the magnet round first takes the flux away, then puts it in backward. So the change is twice the flux.
:::step Change in flux (from plus to minus, so the change is twice the flux).
$\Delta\Phi = 0.8 - (-0.8) = 1.6\ \text{mWb} = 1.6 \times 10^{-3}\ \text{Wb}$
:::step Rate of change.
$1.6 \times 10^{-3} \div 0.05 = 0.032\ \text{Wb/s}$
:::step Multiply by the turns. $\fx{e = N\,\Delta\Phi/\Delta t}$
$e = 250 \times 0.032 = 8\ \text{V}$
:::answer $\ans{e = 8\ \text{V}}$ (average)
**Watch out:** a **reversal** changes the flux by **twice** its value. Using 0.8 mWb would give a wrong 4 V. ✓
:::remember **Reversal: 2Φ.**
```

## Two ways to change the flux linkage

```remember
**1. Statically induced EMF:** the coil and the core do not move; the **flux itself changes** because the current making it changes (AC). This is how a **transformer** works.

- **Self-induced EMF:** the changing current of a coil induces EMF in the **same** coil.
- **Mutually induced EMF:** the changing current of one coil induces EMF in a **second** coil that shares its flux.

**2. Dynamically induced EMF:** the flux is steady but a **conductor moves** through it and "cuts" the lines of force. This is how a **generator** works.
```

Both are the same law, $e = d\lambda/dt$. In the first, λ changes because Φ changes; in the second, λ changes because the conductor's loop grows or turns while Φ per square metre stays put.

### Dynamically induced EMF: e = Blv

A straight conductor of length $l$ moves with speed $v$ through a uniform field $B$. If $B$, $l$ and $v$ are all at right angles to one another, the conductor sweeps an area $l \times v$ every second, so the flux it cuts per second is $B \times l \times v$. That is the EMF.

![A rod sliding on rails: the loop grows by l × v every second](fig:em1-blv)

The picture makes it exact. The rod slides on two rails joined by a resistor, so rod, rails and resistor form a loop. As the rod moves, the loop gets bigger by $l \times v$ square metres every second, so the flux through the loop grows by $B \times l \times v$ webers every second. By Faraday's law that rate is the EMF of the loop (one turn), and the EMF sits in the rod, the only part that moves.

```formula
$$\fx{e = B\,l\,v} \qquad \text{(B, l and v mutually perpendicular)}$$

If the conductor moves at an angle $\theta$ to the field lines: $e = B\,l\,v\sin\theta$. Moving **along** the lines ($\theta = 0$) cuts no flux and gives no EMF.

- $B$ in tesla, $l$ in metre, $v$ in metre per second, $e$ in volt.
```

Why $\sin\theta$? Only the part of the velocity **across** the field lines cuts them. That part is $v\sin\theta$. Sliding along the lines is like running a knife along the grain of a loaf: nothing is cut.

**Direction: Fleming's right-hand rule** (for generators). Stretch the thumb, first finger and second finger of the right hand at right angles to one another. **F**irst finger = **F**ield (N to S), thu**M**b = **M**otion of the conductor, se**C**ond finger = induced **C**urrent (EMF).

```example Worked example 2: conductor moving in a field
A conductor of length $\given{0.5\ \text{m}}$ moves at $\given{20\ \text{m/s}}$ at right angles to a uniform field of $\given{0.8\ \text{T}}$. Find the EMF.
:::given $l = 0.5\ \text{m}$, $v = 20\ \text{m/s}$, $B = 0.8\ \text{T}$
:::find EMF $e$
:::idea A wire sweeping through a field cuts lines. The longer, the quicker, the denser: the more.
:::step All three are at right angles, so use $\fx{e = Blv}$.
$e = 0.8 \times 0.5 \times 20$
$0.8 \times 0.5 = 0.4$
$0.4 \times 20 = 8$
:::answer $\ans{e = 8\ \text{V}}$
:::remember **e = Blv, all at right angles.**
```

```example A conductor cutting the field at a slant
A conductor $\given{0.4\ \text{m}}$ long moves at $\given{15\ \text{m/s}}$ through a field of $\given{0.6\ \text{T}}$. Its direction of motion makes $\given{30°}$ with the field lines (the conductor itself is at right angles to both). Find the EMF.
:::given $l = 0.4\ \text{m}$, $v = 15\ \text{m/s}$, $B = 0.6\ \text{T}$, $\theta = 30°$
:::find EMF $e$
:::idea Moving along the lines cuts none. Only the part of the speed **across** them counts.
:::step Only the part of the speed across the lines counts. $\fx{v\sin\theta}$
$\sin 30° = 0.5$
$v\sin\theta = 15 \times 0.5 = 7.5\ \text{m/s}$
:::step EMF. $\fx{e = Blv\sin\theta}$
$e = 0.6 \times 0.4 \times 7.5$
$0.6 \times 0.4 = 0.24$
$0.24 \times 7.5 = 1.8\ \text{V}$
:::answer $\ans{e = 1.8\ \text{V}}$
**Sense check:** at right angles it would be $0.6 \times 0.4 \times 15 = 3.6$ V; at 30° it is half of that. ✓
:::remember **v · sin θ.**
```

```example Worked example 3: a conductor going round in a circle
A conductor $\given{0.5\ \text{m}}$ long is held parallel to an axis at a distance $\given{0.2\ \text{m}}$ from it and is turned round the axis at $\given{300\ \text{rpm}}$. The field is radial (pointing straight out from the axis) with $\given{B = 0.5\ \text{T}}$ where the conductor is. Find the EMF.
:::given $l = 0.5\ \text{m}$, $r = 0.2\ \text{m}$, $N = 300\ \text{rpm}$, $B = 0.5\ \text{T}$ (radial)
:::find EMF $e$
:::idea In a radial field the wire always moves square to the lines. So find its speed on the circle and use e = Blv.
:::step The conductor moves along a circle, so its velocity is along the circle: at right angles to the radial field and to its own length. So $e = Blv$ applies directly. First change rpm to revolutions per second.
$300\ \text{rpm} = 300 \div 60 = 5\ \text{rev/s}$
:::step Angular speed. $\fx{\omega = 2\pi \times \text{rev/s}}$
$\omega = 2\pi \times 5 = 10\pi\ \text{rad/s}$
:::step Linear speed of the conductor. $\fx{v = \omega r}$
$v = 10\pi \times 0.2 = 2\pi\ \text{m/s}$
$2\pi = 6.283\ \text{m/s}$
:::step EMF. $\fx{e = Blv}$
$e = 0.5 \times 0.5 \times 6.283$
$0.5 \times 0.5 = 0.25$
$0.25 \times 6.283 = 1.571$
:::answer $\ans{e \approx 1.57\ \text{V}}$
**Turned the other way round:** to get a given EMF, find $v = e/(Bl)$, then $\omega = v/r$, then rpm $= 60\,\omega/(2\pi)$.
:::remember **v = ωr. Rev/s, not rpm.**
```

### A coil turning in a uniform field gives a sine wave

Turn a flat coil of $N$ turns and area $A$ at a steady angular speed $\omega$ in a uniform field $B$. ($\omega$, read "omega", is the angle turned per second, in radian per second; one full turn is $2\pi$ radians.) Measure the angle $\omega t$ between the field and the line standing straight out of the coil's face (its "normal").

![A coil turning in a uniform field: the flux through it goes as cos ωt](fig:em1-rotating-coil)

The flux through the coil is $\Phi = BA\cos\omega t$: biggest ($BA$) when the coil faces the field, zero when it is edge-on. By Faraday's law, step by step:

$e = -N\dfrac{d\Phi}{dt}$

$\quad = -N\dfrac{d}{dt}(BA\cos\omega t)$

$\quad = -NBA \times (-\omega\sin\omega t)$ (the rate of change of $\cos\omega t$ is $-\omega\sin\omega t$)

$\quad = N B A \omega \sin\omega t$

Read the result with the picture. When the coil faces the field the flux is largest but, at that instant, hardly changing, so the EMF is zero. When the coil is edge-on the flux is zero but changing fastest, so the EMF is largest.

```formula
$$\fx{e = E_m \sin\omega t, \qquad E_m = N\,B\,A\,\omega = N\,\Phi_m\,\omega}$$

where $\Phi_m = BA$ is the largest flux through the coil and $\omega = 2\pi f$. **This is how an AC generator makes a sinusoidal voltage.** The same idea, turned round, gives the EMF equation of a transformer (topic *EMF equation*).
```

```example Worked example 4: peak EMF of a rotating loop
A single-turn circular loop of radius $\given{0.5\ \text{m}}$ turns at $\given{120\ \text{rpm}}$ about a diameter, in a uniform field $\given{B = 0.2\ \text{T}}$ at right angles to the axis of turning. Find the peak EMF.
:::given $N = 1$, $r = 0.5\ \text{m}$, speed $= 120\ \text{rpm}$, $B = 0.2\ \text{T}$
:::find peak EMF $E_m$
:::idea The flux through a turning loop goes up and down like a cosine; its change is largest when the loop lies along the field.
:::step Area of the loop. $\fx{A = \pi r^2}$
$A = \pi \times 0.5^2 = \pi \times 0.25 = 0.785\ \text{m}^2$
:::step Angular speed.
$120\ \text{rpm} = 120 \div 60 = 2\ \text{rev/s}$
$\omega = 2\pi \times 2 = 4\pi = 12.57\ \text{rad/s}$
:::step Peak EMF. $\fx{E_m = NBA\omega}$
$E_m = 1 \times 0.2 \times 0.785 \times 12.57$
$0.2 \times 0.785 = 0.157$
$0.157 \times 12.57 = 1.97$
:::answer $\ans{E_m \approx 1.97\ \text{V}}$
**Without a calculator:** $E_m = 0.2 \times \pi \times 0.25 \times 4\pi = 0.2\pi^2 \approx 0.2 \times 9.87 \approx 1.97$ V.
**Watch out:** if the field is given as H (A/m) in air, first find $B = \mu_0 H$.
:::remember **E_m = NBAω.** Turned about its diameter: whole area.
```

The same sum works whether the coil turns in a still field (a generator) or the coil stands still while the flux through it rises and falls as a sine wave (a transformer). In both, the flux through the coil goes as a cosine, and the EMF comes out as a sine: a quarter-cycle (90°) away from the flux.

![Flux and the emf it induces: the emf leads the flux by 90°](fig:em1-emf)

```remember
**A sinusoidal flux induces an EMF 90° away from it.** The EMF is zero when the flux is at its peak and largest when the flux passes through zero. With the signs of $e = +N\,d\Phi/dt$ (the voltage across the coil), the EMF **leads** the flux by 90°; with Lenz's minus sign it lags by 90°. Either way the two are a quarter-cycle apart.
```

## Self-inductance

When the current in a coil changes, its own flux changes, so an EMF is induced **in the same coil**, opposing the change of current (Lenz). A coil "resists" any change in its current, just as a heavy body resists any change in its speed. This property is **self-inductance**.

```definition
**Self-inductance** (symbol **L**) of a coil is the flux linkage per ampere of its own current: $L = \dfrac{N\Phi}{I}$.

**Unit:** henry (H). 1 H = 1 Wb-turn per ampere.

The induced EMF is $e = L\dfrac{di}{dt}$ (in size).
```

Where does $e = L\,di/dt$ come from? If L is constant, the flux linkage is $\lambda = Li$, so when $i$ changes, $\lambda$ changes $L$ times as fast: $e = d\lambda/dt = L\,di/dt$.

```example EMF of self-induction
The current in a $\given{2\ \text{H}}$ coil rises steadily at $\given{5\ \text{A/s}}$. Find the EMF of self-induction.
:::given $L = 2\ \text{H}$, $di/dt = 5\ \text{A/s}$
:::find the self-induced EMF $e$
:::idea A coil fights any change of its own current with a voltage.
:::step $\fx{e = L\,di/dt}$
$e = 2 \times 5 = 10\ \text{V}$
:::answer $\ans{e = 10\ \text{V}}$, acting against the rise of current.
**Sense check:** 1 H gives 1 V for every ampere per second; 2 H at 5 A/s gives 10 V. ✓
:::remember **1 H: 1 V for each A/s.**
```

### Inductance from the magnetic circuit

The definition $L = N\Phi/I$ is fine, but it hides **what decides** L. The magnetic circuit of the topic *Magnetic circuits* tells us. Put it into the definition, step by step:

$\Phi = \dfrac{NI}{S}$ (magnetic Ohm's law)

$N\Phi = \dfrac{N \times NI}{S} = \dfrac{N^2 I}{S}$

$L = \dfrac{N\Phi}{I} = \dfrac{N^2}{S}$

Why $N^2$ and not $N$? The turns act **twice**. Once to make the flux (more turns, more MMF, more flux), and once to link it (more turns, each linking that flux). Double the turns: double the flux, and each of twice as many turns links it, so four times the linkage.

```formula
$$\fx{L = \dfrac{N^2}{S} = \dfrac{\mu_0\,\mu_r\,N^2\,A}{l}}$$

- Inductance grows as the **square** of the turns: double the turns, four times the inductance.
- An iron core multiplies L by $\mu_r$. But as iron saturates, $\mu_r$ falls, so the inductance of an iron-cored coil **falls at large currents**. With a non-magnetic core ($\mu_r = 1$), L does not depend on the current at all.
- A **long solenoid** (length much bigger than its diameter) in air: $L = \dfrac{\mu_0 N^2 A}{l}$, with $A = \pi d^2/4$.
```

```example Worked example 5: inductance of an air-cored coil
A coil of $\given{500}$ turns is wound uniformly on a ring of non-magnetic material. The ring has a mean circumference of $\given{400\ \text{mm}}$ and a cross-section of $\given{400\ \text{mm}^2}$. Find the inductance.
:::given $N = 500$, $l = 400\ \text{mm}$, $A = 400\ \text{mm}^2$, $\mu_r = 1$
:::find inductance $L$
:::idea Inductance: how much flux linkage per ampere. Turns count twice: they make the flux and they catch it.
:::step Change to SI units.
$l = 400\ \text{mm} = 0.4\ \text{m}$
$A = 400\ \text{mm}^2 = 400 \times 10^{-6} = 4 \times 10^{-4}\ \text{m}^2$
:::step Square the turns.
$N^2 = 500 \times 500 = 250\,000 = 2.5 \times 10^{5}$
:::step Top of the formula: $\mu_0 N^2 A$.
$\mu_0 N^2 A = 4\pi \times 10^{-7} \times 2.5 \times 10^{5} \times 4 \times 10^{-4}$
$4 \times 2.5 \times 4 = 40$
$10^{-7} \times 10^{5} \times 10^{-4} = 10^{-6}$
$\mu_0 N^2 A = 40\pi \times 10^{-6}$
:::step Divide by the length. $\fx{L = \mu_0 N^2 A \div l}$
$L = 40\pi \times 10^{-6} \div 0.4$
$= 100\pi \times 10^{-6}$
$= 314 \times 10^{-6}\ \text{H}$
:::answer $\ans{L \approx 314\ \mu\text{H}}$
**Note:** with a non-magnetic core the inductance is the same whatever the current. A question that gives "the magnetising current" for such a coil is giving you an unneeded number.
:::remember **L = μN²A/l.**
```

```example Changing the turns and adding a gap
A choke has $\given{300}$ turns on a core of reluctance $\given{1.5 \times 10^{6}\ \text{AT/Wb}}$. (a) Find L. (b) The turns are raised to $\given{600}$. (c) Then a gap is cut that doubles the reluctance. Find L each time.
:::given $N = 300$, $S = 1.5 \times 10^{6}\ \text{AT/Wb}$; then $N = 600$; then $S$ doubled
:::find L in the three cases
:::idea Double the turns: four times. Double the reluctance: half.
:::step (a) $\fx{L = N^2 / S}$
$N^2 = 300^2 = 90\,000 = 9 \times 10^{4}$
$L = 9 \times 10^{4} \div (1.5 \times 10^{6}) = 6 \times 10^{-2} = 0.06\ \text{H}$
:::step (b) Twice the turns, so four times the L.
$L = 4 \times 0.06 = 0.24\ \text{H}$
:::step (c) Twice the reluctance, so half the L.
$L = 0.24 \div 2 = 0.12\ \text{H}$
:::answer $\ans{(a)\ 0.06\ \text{H};\ (b)\ 0.24\ \text{H};\ (c)\ 0.12\ \text{H}}$
**Why cut a gap at all?** The gap's reluctance does not change with current, so the choke's L stays steady instead of falling as the iron saturates. ✓
:::remember **L = N²/S.** The gap keeps L steady at large currents.
```

## Energy stored in an inductor

To build up the current in a coil from 0 to $I$, the source must push against the self-induced EMF. The work it does is stored in the magnetic field and comes back when the current falls.

Let us find how much. At any instant the current is $i$ and it is rising, so the coil's EMF $e = L\,di/dt$ opposes it. The source must supply power $p = e \times i$ to push current in against this EMF. In a short time $dt$ it delivers energy:

$dW = p\,dt = \left(L\dfrac{di}{dt}\right) i\,dt = L\,i\,di$

Add these up as $i$ grows from 0 to $I$. A graph of $L i$ against $i$ is a straight line through the origin, so the total is the area of a triangle of base $I$ and height $LI$:

$W = \tfrac{1}{2} \times I \times LI = \tfrac{1}{2}LI^2$

This is just like the kinetic energy $\tfrac12 mv^2$ of a moving body: inductance plays the part of mass, and current plays the part of speed.

```formula
$$\fx{W = \tfrac{1}{2} L I^2} \qquad \text{(joule)}$$

Valid when L is constant (no saturation). The energy sits in the magnetic field, mostly in any air gap (topic *Force and energy*).
```

```example Energy stored in a coil
A coil of $\given{0.5\ \text{H}}$ carries a steady current of $\given{4\ \text{A}}$. Find the energy stored.
:::given $L = 0.5\ \text{H}$, $I = 4\ \text{A}$
:::find stored energy $W$
:::idea Energy is stored in the field like in a rolling cart.
:::step Square the current.
$I^2 = 4^2 = 16$
:::step $\fx{W = \tfrac12 L I^2}$
$W = 0.5 \times 0.5 \times 16$
$= 0.25 \times 16 = 4\ \text{J}$
:::answer $\ans{W = 4\ \text{J}}$
**Sense check:** doubling the current to 8 A would store four times as much, 16 J, since W goes as $I^2$. ✓
:::remember **½LI².**
```

```watchout
A steady current through an inductor stores energy but does **not** use it up: with no change of current there is no EMF, so no power flows into the field. The only steady loss is $I^2R$ in the wire. Breaking the circuit suddenly makes $di/dt$ huge, and the stored energy comes out as a large voltage spike (the spark at a switch).
```

## Mutual inductance

Two coils on the same core share flux. A changing current $i_1$ in coil 1 changes the flux through coil 2 and induces an EMF in it. That is the whole principle of the transformer.

```definition
**Mutual inductance** (symbol **M**) is the flux linkage in coil 2 per ampere of current in coil 1: $M = \dfrac{N_2 \Phi_{12}}{I_1}$, where $\Phi_{12}$ is the part of coil 1's flux that passes through coil 2.

**Unit:** henry (H). The EMF in coil 2 is $e_2 = M\dfrac{di_1}{dt}$.

**Coefficient of coupling:** $k = \dfrac{M}{\sqrt{L_1 L_2}}$, between 0 and 1. $k = 1$ when all the flux of each coil passes through the other (no leakage); $k = 0$ when they share no flux.
```

![Two coils on one core: self-inductance of each and mutual inductance between them](fig:em1-self-mutual)

If both coils are on one closed core of reluctance $S$ with no leakage, coil 1 makes $\Phi = N_1 I_1 / S$ and all of it passes through coil 2:

$M = \dfrac{N_2 \Phi}{I_1} = \dfrac{N_2 \times N_1 I_1 / S}{I_1} = \dfrac{N_1 N_2}{S}$

The answer is the same if we start from coil 2 and look at coil 1, since $N_1 N_2 = N_2 N_1$: **M is the same both ways**.

```formula
$$\fx{M = \dfrac{N_1 N_2}{S}} \qquad \text{(both coils on one core, no leakage)}$$

**Where on the core the coils sit does not matter**, as long as the flux goes round the same single closed path: the reluctance $S$ of that path is the same, so $M$ is the same.
```

Why is $k = 1$ with no leakage? Multiply the two self-inductances: $L_1 L_2 = \dfrac{N_1^2}{S} \times \dfrac{N_2^2}{S} = \left(\dfrac{N_1 N_2}{S}\right)^2 = M^2$. So $M = \sqrt{L_1 L_2}$, and $k = 1$. With leakage, only part of each coil's flux reaches the other, M is smaller, and $k < 1$.

```example Worked example 6: L and M of two coils on a ring
Two coils of $\given{200}$ and $\given{400}$ turns are wound on an iron ring of reluctance $\given{4 \times 10^{5}\ \text{AT/Wb}}$. Assume no leakage. Find $L_1$, $L_2$, $M$ and $k$.
:::given $N_1 = 200$, $N_2 = 400$, $S = 4 \times 10^{5}\ \text{AT/Wb}$
:::find $L_1$, $L_2$, $M$, $k$
:::idea Both coils share one ring and so one reluctance. Without leakage the coupling is perfect.
:::step $\fx{L_1 = N_1^2 / S}$
$N_1^2 = 200^2 = 40\,000 = 4 \times 10^{4}$
$L_1 = (4 \times 10^{4}) \div (4 \times 10^{5}) = 0.1\ \text{H}$
:::step $\fx{L_2 = N_2^2 / S}$
$N_2^2 = 400^2 = 160\,000 = 16 \times 10^{4}$
$L_2 = (16 \times 10^{4}) \div (4 \times 10^{5}) = 0.4\ \text{H}$
:::step $\fx{M = N_1 N_2 / S}$
$N_1 N_2 = 200 \times 400 = 80\,000 = 8 \times 10^{4}$
$M = (8 \times 10^{4}) \div (4 \times 10^{5}) = 0.2\ \text{H}$
:::step $\fx{k = M / \sqrt{L_1 L_2}}$
$L_1 L_2 = 0.1 \times 0.4 = 0.04$
$\sqrt{0.04} = 0.2$
$k = 0.2 \div 0.2 = 1$
:::answer $\ans{L_1 = 0.1\ \text{H},\ L_2 = 0.4\ \text{H},\ M = 0.2\ \text{H},\ k = 1}$
**Sense check:** with no leakage $k$ must be 1, so $M = \sqrt{L_1 L_2}$. ✓
:::remember **M = N₁N₂/S = √(L₁L₂).**
```

```example Mutually induced EMF
Two coils have a mutual inductance of $\given{0.15\ \text{H}}$. The current in coil 1 falls steadily from $\given{6\ \text{A}}$ to $\given{2\ \text{A}}$ in $\given{0.02\ \text{s}}$. Find the EMF induced in coil 2.
:::given $M = 0.15\ \text{H}$, $i_1$: $6 \to 2\ \text{A}$ in $0.02\ \text{s}$
:::find $e_2$
:::idea Coil 2 has no current, but the change in coil 1 passes through it.
:::step Rate of change of $i_1$.
$\Delta i_1 = 6 - 2 = 4\ \text{A}$
$di_1/dt = 4 \div 0.02 = 200\ \text{A/s}$
:::step $\fx{e_2 = M\,di_1/dt}$
$e_2 = 0.15 \times 200 = 30\ \text{V}$
:::answer $\ans{e_2 = 30\ \text{V}}$
**Sense check:** coil 2 carries no current of its own, yet it gets 30 V; the energy comes through the shared flux. ✓
:::remember **e₂ = M · change of i₁ per second.**
```

## Summary of this topic

- $e = -N\,d\Phi/dt = -d\lambda/dt$ (Faraday + Lenz). The minus sign = Lenz = opposition = conservation of energy.
- Statically induced EMF (transformer): self and mutual. Dynamically induced EMF (generator): $e = Blv\sin\theta$, direction by Fleming's right-hand rule.
- A coil turning in a uniform field: $e = NBA\omega\sin\omega t$, peak $N\Phi_m\omega$. A sinusoidal flux induces an EMF 90° away from it.
- $L = N\Phi/I = N^2/S = \mu_0\mu_r N^2 A/l$; $e = L\,di/dt$; energy $\tfrac12 LI^2$ (from $\int L i\,di$).
- $M = N_1N_2/S$ on a common core (position of the coils on one closed core does not matter); $k = M/\sqrt{L_1L_2} \le 1$.

## How the exam asks it

```remember
$e = -N\,d\Phi/dt$; the emf is 90° from the flux and largest when the flux passes zero. $k = M/\sqrt{L_1L_2}$, never more than 1.
```

```watchout
- L goes as $N^2$, M as $N_1 N_2$: doubling the turns of one coil doubles M but quadruples that coil's L.
- A flux **reversal** is a change of $2\Phi$, not $\Phi$.
```

**Typical GATE-style question:** *"Two coils have $L_1 = 4$ H, $L_2 = 9$ H and $k = 0.5$. The mutual inductance is…"* $0.5\sqrt{36} =$ **3 H**.
