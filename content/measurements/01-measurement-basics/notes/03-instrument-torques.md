A pointer meter has no screen and no battery. A current flows, a needle turns, and it stops at exactly the right number. Two puzzles hide in that sentence. Why does the needle **stop** at all, instead of spinning on like a motor? And why does it stop **quickly**, instead of swinging for a minute like a swing in the park? The answers are the three torques, and they are the same in every pointer meter you will read about in this chapter.

## Kinds of instruments

First, a quick family tree.

The earliest instruments gave a current from pure geometry. In a **tangent galvanometer** you measure the size of a coil and the angle of a compass needle, and you calculate the current. Nothing has to be calibrated. These are **absolute** instruments. They are slow and need careful hands, so today they live only in standards laboratories.

For daily work people wanted to look and read. So they built meters that are checked once against a standard, get a scale painted on, and then show the value directly. These are **secondary** instruments. Almost every meter you will touch is one.

Secondary instruments come in three kinds, by what they do with the value:

- **Indicating**: show the value at this moment (ammeter, voltmeter, wattmeter).
- **Recording**: write the value on paper as time passes (a recorder in a control room).
- **Integrating**: add the value up over time (the **energy meter**, or watt-hour meter, in your home; an ampere-hour meter).

```remember
- **Absolute**: value from its own dimensions, no calibration (tangent galvanometer, Rayleigh current balance).
- **Secondary**: calibrated first. Indicating (ammeter), recording (recorder), **integrating (watt-hour meter)**.
```

## The three torques of an indicating instrument

Build a meter in your head. Put a coil on a spindle and let the current push it round. With nothing else there, **any** current, small or large, would turn the pointer right to the end of the scale and hold it there. The meter could only say "there is a current". It could not say how much.

Now fix a spring to the spindle. As the pointer turns, the spring winds up and pushes back harder and harder. At some angle the spring's push equals the current's push, and the pointer stops there. A bigger current needs a bigger push-back, so it stops further round. **The spring turns "how strong is the push" into "how far did it turn".**

![The pointer stops where the two torques are equal](fig:me1-balance)

One problem is left. The pointer reaches the right place while it is still moving fast, so it overshoots, comes back, overshoots again. A third torque is needed, a brake that works only while the pointer is moving.

```definition
1. **Deflecting torque** $T_d$: made by the quantity being measured. It moves the pointer.
2. **Controlling torque** $T_c$: grows with the deflection, so the pointer stops where $T_c = T_d$; it also brings the pointer back to zero.
3. **Damping torque**: acts **only while the pointer moves** (proportional to its speed) and kills the swinging. It is zero at rest, so it does not change the reading.
```

## Controlling torque: spring control and gravity control

Two ways have been used to push back.

**First came gravity.** A small weight hangs from the spindle. When the pointer turns by $\theta$, the weight swings out to the side and tries to fall back, with torque $mgl\sin\theta$. It is cheap, and it never ages. But look at $\sin\theta$: it rises quickly at first and then flattens near 90°. So equal steps of current do not give equal steps of angle, and the scale is not uniform. Worse, it works only when the meter stands exactly **upright**.

**Springs solved both problems.** A flat spiral hair spring of **phosphor bronze** pushes back in exact proportion to the angle, $T_c = k\theta$, in any position. Phosphor bronze is used because it is non-magnetic, has low resistance and does not tire easily. Two springs are fitted, wound in opposite directions, so that when heat makes both grow, their effects cancel and the zero does not shift.

```formula
- **Spring control**: $T_c = k\theta$. If $T_d \propto I$, then $\theta \propto I$: **uniform scale**. Works in any position.
- **Gravity control**: $T_c = mgl\sin\theta$. If $T_d \propto I$, then $\sin\theta \propto I$: scale not uniform. Works only **vertical**.
```

### What happens when a spring breaks?

In a moving-coil meter the coil turns, so you cannot simply solder wires to it. The two springs are metal, and they are already joined to the coil. So they are given a **second job**: the current enters the coil through one spring and leaves through the other. (You will see this in the picture of the PMMC in the next lesson.)

Now two different faults have two different results. Follow the current each time.

- The spring **snaps**. The road for the current is cut. No current reaches the coil, so there is no push at all: the meter reads **zero**.
- The spring is **weak or faulty but still joined**. Current still flows and still pushes, but almost nothing pushes back. Even a small current drives the pointer to the **end of the scale**.

```remember
- Spiral springs do **two** jobs in a moving-coil meter: they give the controlling torque **and** lead the current to the coil.
- Snapped spring in a PMMC: reading **zero**. Faulty (weak) spring, still connected: pointer stuck at **full scale**.
```

## Damping torque

Push a door that has no closer and it swings back and forth. Fit a very stiff closer and it creeps shut. The best closer lets it shut quickly and stop. A pointer behaves the same way.

![Pointer position after switching on: under-damped (overshoots and swings), critically damped (fastest without overshoot) and over-damped (slow, creeps up)](fig:me1-damping)

Makers choose slightly **under-damped**: the pointer arrives fast, passes the mark by a hair, and settles.

How do you brake something that turns by a few microwatts, without touching it? Three ways, and each meter picks the one that suits it.

- **Eddy-current damping.** Move a piece of aluminium through a magnet's field and currents are born inside it. By Lenz's law they oppose the motion that made them, so the metal feels as if it is moving through honey. Stop, and the drag vanishes. This is the best method, but it needs a strong magnet. A PMMC already has one, so it uses this.
- **Air-friction (pneumatic) damping.** A light vane moves in a closed box and pushes air through a narrow gap. Moving-iron and dynamometer meters work with a **weak** field of their own. A damping magnet near them would spoil the reading, so they use air.
- **Fluid-friction damping.** The vane moves in oil. The drag is strong, but the meter must stay upright and oil leaks. It is found in some large, fixed instruments.

```remember
- **Eddy-current** damping: PMMC (its aluminium coil former) and the energy meter (brake magnet).
- **Air-friction = pneumatic** damping: **moving-iron and dynamometer** meters, because a damping magnet would disturb their weak field.
- Fluid friction: some large vertical instruments. Best setting: slightly under-damped.
```

## Torque, weight and friction

The moving part rests on jewel bearings, like a watch. The heavier it is, the more friction in the bearings, and friction stops the pointer a little short of the true place. So a good meter has a **big push on a light body**: a high **torque-to-weight ratio**. A meter with a high ratio responds even to a small change, so the ratio is taken as a sign of the instrument's **sensitivity**.

There is one more enemy, the **stray field** from a nearby magnet or a heavy cable. It adds to the meter's own field. It does most harm when the two fields are **parallel** (they add or subtract fully) and least when they are at right angles.

Two special cases follow from this lesson.

- A **fluxmeter** measures a change of flux. It is a moving-coil meter made on purpose with almost **no controlling torque**: its coil simply stays where the change left it.
- In an **induction ammeter** both working fluxes come from the same current, so at a fixed frequency its torque is proportional to $I^2$.

## How the exam asks it

- Three torques: deflecting, controlling, damping. Damping acts only during motion.
- Spring: $T_c = k\theta$. Gravity: $T_c \propto \sin\theta$, instrument vertical.
- Snapped spring in a PMMC: zero. Faulty but connected: full scale.
- Eddy currents for PMMC; air (pneumatic) for moving iron and dynamometer.
- Torque/weight ratio: sensitivity. Watt-hour meter: integrating. Fluxmeter: no controlling torque.

**Typical GATE-style question:** Eddy current damping is used in (A) moving-iron meters (B) PMMC meters (C) electrostatic meters (D) hot-wire meters. Answer: (B)
