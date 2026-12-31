A wattmeter tells you how fast energy is being used at this moment. The electricity company does not care about this moment. It wants the total for the month. Someone could stand there writing down watts every minute and adding them up. The energy meter does that job by itself with a turning disc: **the faster you use energy, the faster it turns, and it simply counts its own turns**.

## Power vs energy

Power is like the speed of a car. Energy is like the distance on its odometer. A 100 W bulb for 10 hours and a 1000 W heater for 1 hour travel the same "distance": 1 kilowatt-hour, or one **unit** on your bill.

```formula
$$\text{Energy (kWh)} = P\,(\text{kW})\times t\,(\text{h}), \qquad 1\ \text{kWh} = 1\ \text{unit} = 3.6\times10^6\ \text{J}$$
```

An instrument that adds up over time is an **integrating** instrument.

## Construction

![Parts of the induction energy meter](fig:me3-energy-build)

What do we need? Something that turns with a push proportional to power, and something that holds it back in proportion to speed. Look for these two in the picture.

```definition
- **Shunt magnet** (pressure coil): many fine turns **across** the supply. Its flux follows $V$.
- **Series magnet** (current coil): a few thick turns in **series** with the load. Its flux follows $I$.
- **Aluminium disc** between them: light, not magnetic, but a good conductor.
- **Brake magnet**: a permanent magnet gripping the rim of the disc.
- **Register**: gears on the spindle that count the turns in kWh.
```

## How it works

**The push.** Nothing touches the disc, and aluminium is not attracted by a magnet. So what turns it? The two fluxes are alternating, so each one makes **eddy currents** in the disc. The eddy currents of one flux lie in the field of the other, and a current in a field feels a force. The two fluxes are at slightly different places and reach their peaks at different times, so together they act like one flux sweeping across the disc, and they drag it along. This is the same idea as the induction motor.

How strong is the drag? For two fluxes it is proportional to $\phi_p\,\phi_c\,\sin(\text{angle between them})$. If they were in step there would be no sweep, and no torque.

![Why the torque is proportional to the power](fig:me3-energy-phasor)

The series flux is in step with $I$. The shunt coil is highly inductive, so its flux is 90° behind $V$. The angle between the two is therefore $90° - \phi$. And $\sin(90° - \phi) = \cos\phi$. So the push is proportional to $VI\cos\phi$, the **power**. Notice the need: the shunt flux must lag $V$ by **exactly 90°**. The copper shading band is there to set this.

**The hold-back.** With only a push the disc would go faster and faster. But its rim passes through the brake magnet, and there the motion itself makes eddy currents that oppose it. This braking torque grows with the **speed**.

**The balance.** The disc settles at the speed where push = hold-back. So speed ∝ power. Turns = speed × time, so turns ∝ power × time = **energy**.

```remember
Driving torque ∝ **power**; braking torque ∝ **speed**; so speed ∝ power, and **revolutions ∝ energy**. The induction meter works on **ac only** and is the meter used everywhere for ac kWh.
```

## Meter constant problems

The maker prints on the meter how many turns make one kWh. This is the **meter constant** $K$.

```formula
$$K = \frac{\text{revolutions}}{\text{kWh}}, \qquad \text{revolutions} = K\times P\,(\text{kW})\times t\,(\text{h})$$
**Without a calculator:** first find the turns in **one hour**, then $\text{kW} = \dfrac{\text{turns per hour}}{K}$.
```

```example Load power from disc speed
:::given
$K = 1200$ rev/kWh; 5 revolutions in 75 s.
:::find
Load power.
:::idea The disc counts energy: so many turns for one unit. Turns per hour then tell the power.
:::step Energy for 5 revs: $5/1200$
$0.004167$ kWh
:::step Hours: $75/3600$
$0.02083$ h
:::step Power = energy ÷ time
$0.004167/0.02083 = 0.2$ kW
:::answer
200 W. Without a calculator: revs per hour $= 5\times3600/75 = 240$; $240/1200 = 0.2$ kW ✓.
:::more **Count the turns of a water wheel** and you know how much water flows.

**Wrong turns**
- 1200 per hour taken as speed.
- 75 s as 0.75 min or 1.25 h.
- 0.2 kWh as answer: energy per hour = power.

**One formula:** P(kW) = 3600·n/(K·t) = 3600 × 5/(1200 × 75) = 0.2 ✓.

**At home:** the red LED of an electronic meter: "3200 imp/kWh": time 10 blinks: 11.25 s: 1 kW: switch single appliances on and off: you measure each one with a phone's stopwatch.

**Full load of this meter** (10 A, 230 V): 46 rev/min: easily seen by eye; at 10 W only 1 turn in 5 minutes: starting current and creep become important.

**Monthly:** 200 W all day: 144 units.

**Error test:** if a wattmeter shows 210 W: meter runs 4.8% slow: (200 − 210)/210.
:::remember **kW = revs per hour/K.**
```

```example Meter constant
:::given
10 revolutions in 100 s with a 450 W load.
:::find
$K$ (rev/kWh).
:::idea How far would it turn in an hour, and how many units is that?
:::step kW
$0.45$
:::step Hours: $100/3600$
$0.02778$ h
:::step Energy: $0.45\times0.02778$
$0.0125$ kWh
:::step $K = 10/0.0125$
$800$
:::answer
800 rev/kWh. Without a calculator: in 1 hour (36 × 100 s) it would make 360 rev for 0.45 kWh; $360/0.45 = 800$ ✓.
:::more **How many steps make a kilometre for this walker?**

**Wrong turns**
- 10/(450 × 100): W·s: units.
- 0.45 × 100.
- 1/K.

**Formula turned:** K = 3600n/(P·t) = 36000/45 = 800 ✓.

**In joules:** one turn = 4500 J; 3.6 MJ/4500 = 800 ✓: a pretty check.

**Compare with the plate:** if it says 750: the disc makes too many turns: +6.7% fast: customer pays too much.

**Adjusting:** full load: brake magnet moved outward → slower? A magnet farther out brakes **more**: slower ✓; light load: shading loop for friction; low pf: shading ring.

**Creep:** disc turns without load, as friction compensation is too strong: two holes in the disc stop it.

**Accuracy of the test:** time ±0.5 s in 100: 0.5%: take more turns for a finer result.
:::remember **K = revs/kWh.**
```

```example Meter constant from current and time
:::given
230 V, 20 A, unity pf; 2300 revolutions in 2 hours.
:::find
$K$.
:::idea First the units: kW times hours. Then turns per unit.
:::step Power: $230\times20$
$4600$ W $= 4.6$ kW
:::step Energy in 2 h
$4.6\times2 = 9.2$ kWh
:::step $K = 2300/9.2$
$250$
:::answer
250 rev/kWh.
:::more **First the bill, then the turns.**

**Wrong turns**
- 2300/4.6 = 500: the two hours forgotten.
- 4600 × 2 in Wh, K = 0.25.
- pf ignored: at pf 0.8: 7.36 kWh: 312.5.

**Speed of the disc:** 1150 rev/h = 19 rev/min.

**Typical continuation:** "Then in 5 hours 1712 turns at 230 V, 5 A: pf?" units = 1712/250 = 6.848; VIt = 5.75 kWh: a pf above 1: impossible: so such numbers must be checked; with 1150 turns: 4.6/5.75 = 0.8 ✓: the real exam pattern: K from the first part, pf from the second.

**Ampere-hour type:** a meter that only counts current (dc): 40 Ah here.

**Half load, half speed:** the torque is proportional to power, the brake to speed ✓: equilibrium: speed ∝ power: principle of the induction meter: driving torque = braking torque: no spring.
:::remember **K = 2300/9.2.**
```

Sometimes the question asks for units used in an hour. Same recipe: a 600 rev/unit meter that makes 500 turns in 30 s makes $500 \times 120 = 60\,000$ turns in an hour, so $60\,000/600 = 100$ units.

## Errors and adjustments

Each part of the picture has its own small screw or band, and each fault has a natural place to be cured.

**It runs when nothing is on: creeping.** To beat friction, makers give the disc a tiny extra push. If this push is a little too much, or the supply voltage is high, or the meter shakes, the disc turns slowly even with **no load**, because the shunt magnet is always energised. You would pay for nothing. Cure: **two small holes** on opposite sides of the disc. When a hole comes under the shunt magnet it breaks the eddy-current path, and the disc stops there. An ammeter, voltmeter or wattmeter cannot creep, because its spring stops it. So creeping belongs to **energy meters** alone.

**It is wrong at low power factor.** The shunt flux does not lag by exactly 90°. Move the **shading band** (lag adjustment). An example shows why this matters most at low pf.

```example Lag angle 85° in place of 90°
The shunt flux lags the voltage by only 85°. What is the error at unity pf and at pf 0.5 lagging?
:::given lag $\given{85°}$; $\phi = \given{0°}$ and $\given{60°}$
:::find percentage error
:::idea The disc needs exactly 90° between its fluxes. Five degrees short hardly shows at pf 1, but much at low pf.
:::step The disc now registers $VI\sin(85° - \phi)$ in place of $VI\cos\phi$. At unity pf:
$\sin85° = 0.996$ against $\cos0° = 1$: error $-0.4\%$
:::step At pf 0.5:
$\sin(85° - 60°) = \sin25° = 0.423$ against $\cos60° = 0.5$
:::step As a percentage.
$(0.423 - 0.5)/0.5 = -0.155$
:::answer $\ans{-0.4\%\ \text{and}\ -15.5\%}$
The same small fault is almost invisible at unity pf and large at low pf.
:::more **A handshake five degrees off:** nobody notices face to face, but sideways one misses the hand.

**Wrong turns**
- Error +: here −: the angle to be registered is smaller by 5°: for lagging loads too little; for leading loads too much.
- cos 85°.
- −15.5 read as absolute percentage points: 0.423 against 0.5.

**Check pf 0.5 leading:** sin(85 + 60) = sin 145° = 0.574: +14.7% ✓.

**Approximation:** error ≈ −tan φ × 5° in radians: 1.732 × 0.0873 = 15.1% (plus 0.4) ✓: the same law as for the wattmeter: tan φ · tan β.

**Who loses?** The electricity board at factories with lagging loads.

**How is it set right?** Copper shading ring on the middle limb: moved up or down, or its resistance changed: until at pf 0.5 the meter is right: "lag adjustment", "power factor adjustment", "quadrature adjustment": three names for one screw.

**At pf 0:** it registers −0.087·VI for lagging: it would even run backwards.
:::remember **Registers sin(Δ − φ) in place of cos φ.** Cured by the shading ring.
```

**It is slow at light load.** Friction matters most when the push is small. A small extra torque is added by a shading loop (light-load adjustment, done at unity pf).

**It is fast or slow at full load.** Move the **brake magnet**: further out from the centre, more braking, slower disc.

```remember
| Fault | Cure |
|---|---|
| **Creeping**: turns with no load | two **holes** in the disc |
| Wrong at low pf | **shading band** on the shunt magnet (lag adjustment, exactly 90°) |
| Slow at light load | extra torque (friction compensation) |
| Wrong speed at full load | move the **brake magnet** |
```

Like a wattmeter, an energy meter is tested by **phantom loading**. For dc, an old type called the mercury motor meter was used; for ac it has always been the induction type, and now electronic meters do the same job.

## How the exam asks it

- Integrating instrument; push ∝ power, brake ∝ speed, turns ∝ energy.
- $K$ in rev/kWh: go to turns per hour first.
- 1200 rev/kWh, 5 turns in 75 s: 240 turns an hour, so 0.2 kW = 200 W.
- Creeping: only in energy meters; holes in the disc.

**Typical GATE-style question:** An energy meter constant is 600 rev/kWh. With a 1 kW load for 1 hour the disc makes (A) 60 (B) 600 (C) 6000 (D) 10 revolutions. Answer: (B)
