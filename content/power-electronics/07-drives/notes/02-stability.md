A marble resting at the bottom of a bowl stays there: push it a little and it rolls back. A marble balanced on top of an upside-down bowl also rests, but the smallest push sends it rolling away. Both are at rest; only the first is **stable**. A drive running at steady speed is like the marble. The motor torque equals the load torque, so nothing changes. But the supply voltage flickers and the load torque wobbles all the time. Whether the drive returns to its speed after such a small push, or runs away from it, depends only on how the two torque curves cross. This note works that out from the torque balance of the previous note.

## Equilibrium: where the two curves cross

Draw the motor's torque-speed curve and the load's torque-speed curve on the same axes. At any speed, the gap between them is the accelerating torque $T - T_L$ (Drive basics, *The torque balance*):
- where the motor curve is **above** the load curve, $T > T_L$: the drive speeds up;
- where it is **below**, the drive slows down;
- where they **cross**, $T = T_L$: the speed does not change. Each crossing is an **equilibrium point** (an operating point).

A motor and a load can cross at more than one speed. An induction motor with a constant-torque load usually crosses twice. Which crossing does the drive really run at? The stable one.

## The small-push test

Let the drive run at an equilibrium speed $\omega_0$. Something pushes the speed up a little, to $\omega_0 + \Delta\omega$. Near the crossing each curve is almost a straight line, so:
- the motor torque becomes $T_0 + \dfrac{dT}{d\omega}\Delta\omega$;
- the load torque becomes $T_0 + \dfrac{dT_L}{d\omega}\Delta\omega$.

Put these in $T - T_L = J\,\dfrac{d\omega}{dt}$. The $T_0$ terms cancel (they were equal), and $\omega_0$ is constant, so:
$$J\frac{d(\Delta\omega)}{dt} = \Big(\frac{dT}{d\omega} - \frac{dT_L}{d\omega}\Big)\Delta\omega$$
This says: the rate of change of the extra speed is proportional to the extra speed itself.
- If the bracket is **negative**, a positive $\Delta\omega$ makes $d(\Delta\omega)/dt$ negative: the extra speed shrinks back to zero. The drive returns. **Stable.**
- If the bracket is **positive**, the extra speed grows: the drive runs away from $\omega_0$. **Unstable.**

(Mathematically the solution is $\Delta\omega = \Delta\omega_0\,e^{kt/J}$ with $k$ the bracket: it dies away only if $k < 0$.)

```formula
**Steady-state stability of an equilibrium point** (where $T = T_L$):
$$\frac{dT_L}{d\omega} > \frac{dT}{d\omega}$$
In words: if the speed rises a little, the **load** torque must become larger than the motor torque (so the drive slows back); if the speed falls a little, the **motor** torque must become larger (so it speeds back up).
```

![Two crossings of a motor curve and a load curve: at the stable one a speed rise makes the load win and pulls the speed back; at the unstable one a speed rise makes the motor win and the speed runs away](fig:pe7-stable)

**The arrow method.** You do not need to differentiate. Look just to the right of a crossing (a little more speed): if the load curve is above the motor curve there, an arrow of "slowing down" points back towards the crossing. Look just to the left (a little less speed): if the motor curve is above the load curve there, an arrow of "speeding up" points back towards it. Both arrows point inward: stable. If either points outward: unstable.

```watchout
- Only the **difference of slopes at the crossing** matters. "Both curves rising" or "both falling" can be stable or unstable.
- With two falling curves, "larger slope" means less negative: $-1$ is larger than $-3$.
- Many GATE figures put **speed on the vertical axis** and torque on the horizontal. Then "a little faster" means "a little higher", and you compare the torques side by side (left-right) at that height.
```

```example Worked example 1: a numerical check
:::given
A motor gives $T = 100 - 0.5\omega$ N m. Its load needs $T_L = 0.01\omega^2$ N m ($\omega$ in rad/s).
:::find
The operating speed and whether it is stable.
:::idea Give the speed a small push up. If the load then grows more than the motor, it falls back.
:::step Equilibrium: $100 - 0.5\omega = 0.01\omega^2$
$0.01\omega^2 + 0.5\omega - 100 = 0$, i.e. $\omega^2 + 50\omega - 10000 = 0$
:::step Positive root, $\omega = \dfrac{-50 + \sqrt{2500 + 40000}}{2}$
$\dfrac{-50 + 206.2}{2} = 78.1$ rad/s
:::step Motor slope
$dT/d\omega = -0.5$
:::step Load slope at 78.1 rad/s
$dT_L/d\omega = 0.02 \times 78.1 = 1.56$
:::step Compare
$1.56 > -0.5$
:::answer
**78.1 rad/s, stable.** A falling motor curve with a rising load curve is always stable.
:::more **A marble in a bowl:** push it, and it rolls back.

**Wrong turns**
- Negative root −128 ✓: no meaning.
- Slopes at 0.
- dT/dω > dT_L/dω as the condition.

**Finish:** ω = −25 + √(625 + 10,000) = 78.1; T = 61 N m ✓. Slopes: motor −0.5; load 0.02 · 78.1 = +1.56 ✓ stable.

**How fast does it return?** J/(1.56 + 0.5): J = 2: τ = 0.97 s ✓: typical follow-up.

**In rpm:** 746.

**Load doubles (0.02ω²):** 0.02ω² + 0.5ω − 100 = 0: 59.3 rad/s ✓.

**Rule in one line:** load slope > motor slope ✓.

**Steady state stability** only: small, slow pushes; big ones need the whole path.

**Constant torque + rising motor curve** (induction motor left of its peak): unstable ✓.
:::remember **Stable: dT_L/dω > dT/dω.**
```

## Reading the four classic pictures

```example Worked example 2: four pairs of curves
:::given
The electromagnetic torque $T_e$ of a drive and its load torque $T_L$ cross at points A, B, C and D (torque up, speed to the right). A: $T_e$ falls with speed, $T_L$ rises. B: both rise, and at B the $T_e$ curve is steeper. C: both rise, and at C the $T_L$ line is steeper than the $T_e$ curve (which is bending over). D: both fall, and at D the $T_e$ curve falls more steeply than the $T_L$ line.
:::find
The stable points.
:::idea Look only at what happens a little to the right of each crossing.
:::step A
$dT_L/d\omega$ positive, $dT_e/d\omega$ negative: load slope larger, stable
:::step B
$T_e$ rises faster: a small speed rise gives extra accelerating torque, unstable
:::step C
$T_L$ rises faster: stable
:::step D
$T_e$ falls faster, so its slope is more negative; $T_L$'s slope is less negative, hence larger: stable
:::answer
**A, C and D are stable; B is not.**
:::more **Look one step to the right of each crossing: who is on top?**

**Wrong turns**
- D "both fall: unstable" ✓: steepness counts.
- C "both rise: unstable".
- B stable since both alike.

**Test without slopes:** right of the crossing load above motor → pushed back ✓: works on every picture.

**Slopes with signs:** D: motor −3, load −1: −1 > −3 ✓.

**What real pairs could they be?** A: fan on a normal motor; C: fan on the starting part of an induction motor: works, but with high current ✓; B: hoist or weak fan there; D: winder on an induction motor.

**Neutral case:** same slope: any speed is possible: drifts.

**Time to answer:** 10 seconds per point.

**A sketch with small arrows** left and right of each point is the best protection.
:::remember **Load above motor there: stable.**
```

![The four cases A, B, C, D: motor torque Te and load torque TL near each crossing, with arrows showing which way the speed moves after a small push](fig:pe7-four-cases)

## Induction motor with a constant-torque load

The induction motor's torque-speed curve (Electrical Machines → *Equivalent circuit and torque*) rises from the starting torque at standstill to a peak (the breakdown torque) at slip $s_m$, then falls steeply to zero at synchronous speed. A constant load torque (a horizontal line) below the starting torque crosses it twice:

![An induction motor curve and a constant load torque: crossing U on the rising part (between standstill and peak torque) is unstable; crossing S on the falling part (between peak torque and synchronous speed) is stable](fig:pe7-im-stable)

- **On the falling part** (between the peak and synchronous speed): if the speed rises, the motor torque falls below the load, so the drive slows back. **Stable.** This is where an induction motor normally runs, at a small slip.
- **On the rising part** (between standstill and the peak): if the speed rises, the motor torque grows above the load and the drive speeds up further, all the way to the stable point. If the speed falls, the motor torque falls, the drive slows further and stalls. **Unstable.**

So the rule "an induction motor runs only between peak torque and synchronous speed" is really the stability test applied to a constant-torque load.

But the rule depends on the load. A load whose torque rises steeply with speed can cross the rising part of the motor curve and still be stable there, because its own slope is bigger.

```example Worked example 3: an unusual load on an induction motor
:::given
A 3-phase squirrel cage induction motor supplied from a balanced 3-phase source drives a load. The motor curve (solid) rises from standstill to its peak and falls to zero at synchronous speed. The load curve (dotted) crosses the motor curve at A, on the rising part, going up more steeply than the motor curve; it then peaks above the motor curve and comes down steeply to cross the motor curve again at B, on the falling part, reaching zero before synchronous speed.
:::find
The stability of A and B.
:::idea Do not trust the rule "left of the peak is stable". The load's slope counts too.
:::step Just below A
load below motor: the motor wins, the speed rises towards A
:::step Just above A
load above motor: the drive slows back to A, so A is stable
:::step Just below B
load above motor: the drive slows down, away from B
:::step Just above B
load below motor: the drive speeds up, away from B, so B is unstable
:::answer
**A is stable, B is unstable**, the opposite of the usual rule, because at A the load rises faster than the motor torque, and at B the load falls faster than the motor torque.
:::more **The rule of thumb meets a load that does not know it.**

**Wrong turns**
- "Rising part = unstable": only for constant torque ✓.
- B stable because on the normal side.

**Why is this question clever?** It tests if one learned the condition or the picture ✓.

**What load falls with speed?** Mixer with a tough dough: breaks loose; a winder; a mill that starts to roll.

**What happens at B in reality?** A small push up: runs away to near synchronous speed; a small push down: falls to A: and stays there with 4 to 5 times the current: burns ✓: motor "crawls" at A.

**So stable is not the same as good:** A is stable, yet the motor dies of heat ✓.

**Remedy:** more starting torque: star-delta is the wrong starter here.

**Between A and B** load above motor: cannot pass: hangs at A.
:::remember **Always compare both slopes.**
```

```example Worked example 4: axes turned round
:::given
Two cases, with **speed on the vertical axis** and torque on the horizontal. (a) $T_L$ is constant (a vertical line); $T_M$ is an induction-motor curve, zero torque at the top (synchronous speed), rising to a peak as the speed falls, then falling. P is the crossing on the upper part (near synchronous speed), Q on the lower part. (b) $T_M$ is a straight line through the origin; $T_L$ is a curve crossing it at R (lower speed) and S (higher speed); between R and S the $T_L$ curve is at smaller torque than the $T_M$ line, and outside R and S at larger torque.
:::find
The stable points.
:::idea With speed upward, look a little **above** the crossing.
:::step P
a little faster (higher on the graph) is towards synchronous speed, where $T_M$ falls below the constant $T_L$: the drive slows back; stable
:::step Q
a little faster is towards the peak, where $T_M$ grows above $T_L$: it speeds up further; unstable
:::step R
just above R, $T_M > T_L$ (between R and S the load is smaller): it speeds away; unstable
:::step S
just above S, $T_L > T_M$: it slows back; just below S, $T_M > T_L$: it speeds back up; stable
:::answer
**P and S.** With the axes turned, compare the torques left-right at a slightly higher speed.
:::more **A map turned by 90°:** first find north.

**Wrong turns**
- Slopes read as in the usual picture: everything reversed ✓.
- Q stable: same torque, but on the wrong side of the peak.

**Method that never fails:** go a little **up** (faster): is the load to the right (larger)? stable ✓.

**(a) in words:** hoist on an induction motor: only the right branch near synchronous speed works ✓.

**(b):** motor line through the origin (torque grows with speed) and a load curve bending: like a dc generator's build-up: field line and magnetisation curve ✓ the same mathematics.

**Between R and S** the motor wins: from R it runs to S: R is the threshold: below it the drive falls to zero ✓.

**Two crossings:** always one stable and one unstable in turn ✓ (smooth curves): good check.

**First act in each such question:** write names on the axes with a pencil.
:::remember **Load to the right of the motor: stable.**
```

## DC motors and stability

A separately excited or shunt dc motor has a torque-speed line that **falls** gently: more torque means a little less speed (Converter-fed dc drives, *The separately excited dc motor in one page*). With any load whose torque is constant or rises with speed, the load slope is larger: **always stable**.

There is one danger. Armature reaction weakens the field a little at heavy load. A weaker field makes the motor run faster. If this effect is strong, the motor's speed **rises** with torque, so its torque-speed curve tilts the wrong way. Against a constant load this can be unstable: the speed creeps up, the current rises, the field weakens more, and the speed rises further. Interpoles and compensating windings (Electrical Machines → *Armature reaction, commutation, interpoles*) prevent it.

A dc series motor's speed falls steeply with torque (nearly a rectangular hyperbola), so it is stable with ordinary loads. But at no load its speed rises without limit, which is why a series motor is never run unloaded or on a belt that can slip off.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

APSC has not set a stability picture yet. It asks the one-line version: "an operating point is stable when $dT_L/d\omega > dT/d\omega$", or "an induction motor runs stably between maximum torque and synchronous speed".

```remember
- Stable if $\dfrac{dT_L}{d\omega} > \dfrac{dT}{d\omega}$ at the crossing.
- Induction motor + constant load: stable on the falling (low-slip) part, unstable on the rising part.
- Separately excited dc motor: falling line, stable with ordinary loads.
```

### What GATE asks
<!-- exam: gate -->

GATE sets a figure with several crossings and asks which are stable (2007, 2009, 2014). Use the arrow method at each crossing.

```watchout
- Look at the slopes **at the crossing**, not at the overall shape.
- In 2009 the "usual rule" gives the wrong answer: the load rises faster than the motor curve on its rising part.
- In 2014 the speed axis is vertical.
```
