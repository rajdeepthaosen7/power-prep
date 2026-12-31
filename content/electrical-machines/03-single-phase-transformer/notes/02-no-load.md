## Even an unloaded transformer draws current

Connect the primary to the supply and leave the secondary open (no load). In an ideal transformer, with a perfect core, no current would flow at all. A real transformer draws a small current, the **no-load current** $I_0$, about **2 to 5 %** of rated current. Why? Because the real core asks for two things.

1. **To set up the flux.** Iron is very permeable, but not infinitely. Some mmf (ampere-turns), and so some current, is needed to magnetise it. This part is the **magnetising current** $I_\mu$.
2. **To make up the iron loss.** Every cycle, the iron loses a little energy as hysteresis and eddy-current loss (Chapter 1, "Core losses"). That energy has to come from the supply. The current that carries this real power is the **working (core-loss) current** $I_w$.

Think of a bicycle with a slightly stiff chain. Even with nobody pushing the pedals for useful work, you must spend a little effort just to keep the chain moving (that is the loss part), and you must first get the wheel spinning at all (that is the magnetising part).

```definition
- **Magnetising component $I_\mu$** (also $I_m$): sets up the core flux. It is **in phase with the flux**, so it **lags $V_1$ by 90°**. It takes no real power (it is reactive).
- **Working (core-loss) component $I_w$**: supplies the **iron loss**. It is **in phase with $V_1$** (real power).
$$I_0 = \sqrt{I_\mu^2 + I_w^2}\qquad I_w = I_0\cos\phi_0\qquad I_\mu = I_0\sin\phi_0$$
$\phi_0$ = the angle by which $I_0$ lags $V_1$; $\cos\phi_0$ = **no-load power factor**.
```

### Why the two parts are at right angles

Each direction comes from a reason, not from memory.

- **$I_\mu$ lags $V_1$ by 90°.** The magnetising current makes the flux, so it rises and falls **with** the flux: it is in phase with $\phi$. And in lesson 1 we saw that the supply voltage is what **pushes the flux along**: the flux is biggest when the voltage has finished a whole half cycle of pushing, that is, a quarter cycle after the voltage peak. So the flux lags $V_1$ by 90°, and $I_\mu$ with it. (This is just the behaviour of any pure inductor.)
- **$I_w$ is in phase with $V_1$.** It carries real power, the iron loss. Real power $= VI\cos\phi$ is largest when $\cos\phi = 1$, i.e. when current and voltage are in step. A current that only carries real power must be in step with the voltage, just like the current in a heater.

Since one part is along $V_1$ and the other at 90° to it, they add like the two sides of a right-angled triangle. That is why $I_0 = \sqrt{I_\mu^2 + I_w^2}$, and never $I_\mu + I_w$.

The real power taken on no load is $V_1I_0\cos\phi_0$. The copper loss in the primary on no load is tiny ($I_0$ is tiny, and copper loss goes as current squared), so almost all of this power is iron loss:

```formula
$$\text{Iron (core) loss} = V_1 I_0\cos\phi_0 = V_1 I_w$$
```

## The no-load phasor diagram

In a transformer the **flux is common to both windings**. So it is the natural **reference** phasor: we draw it first, along the horizontal, and place everything else relative to it. Build it one arrow at a time.

![Building the no-load phasor diagram in three steps: the flux and the magnetising current first, then the emfs 90° behind and the supply voltage 90° ahead, then the loss current along the voltage and the total I0](fig:em3-noload-steps)

1. **Step 1.** Draw the flux $\phi$ along the horizontal. This is the reference. $I_\mu$ makes the flux, so draw it **along** $\phi$.
2. **Step 2.** $E_1$ and $E_2$ are induced by the flux and **lag it by 90°** (lesson 1): draw them straight down. $E_2$ is shorter or longer than $E_1$ by the turns ratio. The supply voltage must balance the induced emf, so $V_1 = -E_1$ (ignoring the tiny drop in the primary on no load): straight up, **90° ahead** of the flux.
3. **Step 3.** $I_w$ is in phase with $V_1$: a short arrow up. Add $I_\mu$ and $I_w$ as phasors (complete the rectangle) to get $I_0$. It lags $V_1$ by $\phi_0$, which is close to 90°.

Here is the finished diagram again, with the angle marked.

![The complete no-load phasor diagram: I0 lags V1 by nearly 90°](fig:em3-noload-phasor)

```remember
- The iron loss is small, but a fair amount of magnetising current is needed, so $I_\mu$ is much bigger than $I_w$.
- Hence $\phi_0$ is close to 90°, and the **no-load power factor is very low**, about **0.1 to 0.3 lagging**.
- It is low **because the magnetising component is large**, not because the loss component is large.
```

### Why the no-load power factor is so low, in numbers

Take a 10 kVA, 230 V transformer. Its rated current is $10\,000/230 = 43.5$ A. A typical no-load current is 3 % of that, about 1.3 A. A typical iron loss is about 1 % of the rating, 100 W, so $I_w = 100/230 = 0.43$ A. Then $I_\mu = \sqrt{1.3^2 - 0.43^2} = \sqrt{1.69 - 0.18} = 1.23$ A, nearly three times $I_w$. The power factor is $0.43/1.3 = 0.33$. A better core (less loss) would make $I_w$ smaller still, and the pf **lower**, not higher.

## The no-load equivalent circuit

Now turn the two currents into two circuit parts. Ask: what simple element draws a current **in phase** with the voltage? A **resistor**. And a current **90° behind** the voltage? A pure **inductor**. Both feel the same voltage $V_1$, so they sit **in parallel** across the supply.

![The no-load equivalent circuit: R0 draws Iw (core loss) and X0 draws Iμ (magnetising), side by side across V1; the current triangle on the right](fig:em3-noload-circuit)

- a **resistance $R_0$**, which draws $I_w$ and so stands for the **core loss** (its $I_w^2R_0 = V_1I_w$ is the iron loss);
- a **reactance $X_0$**, which draws $I_\mu$ and so stands for the **magnetising** action.

Ohm's law on each branch gives the values directly:

```formula
$$R_0 = \frac{V_1}{I_w}\qquad X_0 = \frac{V_1}{I_\mu}\qquad Z_0 = \frac{V_1}{I_0}\ \text{at an angle } \phi_0 \text{ (inductive)}$$
In admittance form (siemens): $G_0 = \dfrac{I_w}{V_1}$, $B_0 = \dfrac{I_\mu}{V_1}$, $Y_0 = \dfrac{I_0}{V_1} = \sqrt{G_0^2 + B_0^2}$.
```

(Do not try $Z_0 = R_0 + jX_0$: the two parts are in **parallel**, not in series. In parallel, the admittances add: $Y_0 = G_0 - jB_0$.)

```example Worked example 1: the two components
A transformer on no load takes $\given{0.5\ \text{A}}$ at a power factor of $\given{0.2}$ lagging from a $\given{230\ \text{V}}$ supply. Find the iron loss and the two components of the no-load current.
:::given $I_0 = 0.5$ A, $\cos\phi_0 = 0.2$, $V_1 = 230$ V
:::find iron loss, $I_w$, $I_\mu$
:::idea The no-load current does two jobs: a small part heats the iron, the large part makes the flux.
:::step Working component. $\fx{I_w = I_0\cos\phi_0}$
$0.5 \times 0.2 = 0.1$ A
:::step $\sin\phi_0$ from $\cos\phi_0$.
$0.2^2 = 0.04$
$1 - 0.04 = 0.96$
$\sqrt{0.96} = 0.98$
:::step Magnetising component. $\fx{I_\mu = I_0\sin\phi_0}$
$0.5 \times 0.98 = 0.49$ A
:::step Iron loss. $\fx{V_1I_w}$
$230 \times 0.1 = 23$ W
:::answer $\ans{\text{iron loss } 23\ \text{W},\ I_w = 0.1\ \text{A},\ I_\mu = 0.49\ \text{A}}$. Almost all of $I_0$ is magnetising.
:::more **A horse walking in a mill without corn:** a bit of sweat, much harness.

**Wrong turns**
- 230 × 0.5 = 115 W.
- I_μ = 0.4: subtraction 0.5 − 0.1.
- Copper loss added: 0.25 × R: negligible.

**Compare with full load:** a 5 kVA unit: 21.7 A: I₀ = 2.3% ✓ usual 1 to 5%.

**Energy per year:** 23 W × 8760 h = 201 kWh: 1,200 rupees: for a transformer that does nothing: chargers left in the socket on a large scale.

**Q:** 230 × 0.49 = 113 VAr: many idle transformers pull the pf of a town down at night.

**Real shape of I₀:** peaked, with third harmonic: the phasor stands for the equal sine.

**At higher voltage:** I_μ grows quickly (saturation), I_w slowly.

**A gap in the core:** I_μ grows, I_w not.
:::remember **I_w = I₀cos φ₀, I_μ = I₀sin φ₀.**
```

```example Worked example 2: the shunt branch from example 1
Using the results of worked example 1, find $R_0$ and $X_0$.
:::given $V_1 = 230$ V, $I_w = 0.1$ A, $I_\mu = 0.49$ A
:::find $R_0$, $X_0$
:::idea Draw each job as a branch: a resistor for the heat, a reactor for the flux.
:::step $\fx{R_0 = V_1/I_w}$
$230 \div 0.1 = 2300\ \Omega$
:::step $\fx{X_0 = V_1/I_\mu}$
$230 \div 0.49 = 469\ \Omega$
:::answer $\ans{R_0 = 2300\ \Omega,\ X_0 \approx 469\ \Omega}$. Check: $R_0$ takes $230^2/2300 = 23$ W, the iron loss ✓. $R_0$ is much bigger than $X_0$, because the loss current is much smaller than the magnetising current.
:::more **Two side doors in front of the shop:** a little goes in there, whether customers come or not.

**Wrong turns**
- Series connection: R₀ + jX₀.
- Z₀ = 460 Ω divided into R = Z cos φ = 92 and X = 451: this is the **series** form: another circuit: not used.
- Values of the other side not referred: × a².

**In per unit:** on 5 kVA, 230 V: Z_b = 10.6 Ω: R₀ = 217 pu, X₀ = 44 pu; the series branch has 0.02 to 0.05 pu: a factor of 1000: that is why one may shift the shunt branch to the front or leave it out.

**Parallel check:** 1/√(1/2300² + 1/469²) = 460 Ω = 230/0.5 ✓.

**With 10% more voltage** X₀ falls (saturation), R₀ stays about the same.

**Induction motor:** the same circuit, but X₀ only 2 to 4 pu because of the air gap ✓.
:::remember **R₀ = V/I_w, X₀ = V/I_μ.**
```

```example Worked example 3: magnetising branch from waveforms (APSC-type)
A voltage $v = \given{325\sin314t}$ is applied to a transformer on no load. The no-load current is $i_0 = \given{1.3\sin(314t - 80°)}$. Find the magnetising branch impedance and the iron loss.
:::given $V_m = 325$ V, $I_m = 1.3$ A, current lags by $80°$
:::find $Z_0$ and the iron loss
:::idea Peak over peak gives the impedance, the shift in time its angle.
:::step Magnitude: ratio of peaks (the same as the ratio of rms values). $\fx{|Z_0| = V_m/I_m}$
$325 \div 1.3 = 250\ \Omega$
:::step The current lags the voltage by 80°, so the impedance angle is $+80°$ (inductive).
$Z_0 = 250\angle 80°\ \Omega$
:::step No-load power factor.
$\cos 80° = 0.174$
:::step Rms values: divide each peak by $\sqrt2$.
$325 \div 1.414 = 230$ V
$1.3 \div 1.414 = 0.919$ A
:::step Iron loss. $\fx{V I_0\cos\phi_0}$
$230 \times 0.919 = 211$
$211 \times 0.174 = 36.7$ W
:::answer $\ans{Z_0 = 250\angle80°\ \Omega}$; no-load pf 0.174 lagging; iron loss about 37 W. (Shortcut for the power: $\tfrac12V_mI_m\cos\phi = 0.5 \times 325 \times 1.3 \times 0.174 = 36.8$ W ✓.)
:::more **Two waves on a screen:** compare heights and moments, and you know the box.

**Wrong turns**
- 80° taken as +: capacitive.
- Peak × peak × cos = 73 W: ½ forgotten.
- 314 used as frequency.
- Series R = 43.4 Ω and X = 246: right as series values.

**Shunt form:** R₀ = 250/cos 80° = 1440 Ω; X₀ = 250/sin 80° = 254 Ω: note: division, not multiplication, for the parallel pair ✓: 325²/(2 · 1440) = 36.7 W ✓.

**I_w = 0.16, I_μ = 0.905 A** rms.

**Harmonics:** if i₀ also had 0.4 sin(942t): no additional power (v has no third), but rms 0.96 A.

**Time shift:** 80° = 4.4 ms.

**In APSC** this comes with "ideal inductor + resistor equivalent": read whether series or parallel is wanted.
:::remember **Power: ½·V_m·I_m·cos φ.**
```

## What happens when load is connected

Now connect a load. The secondary current $I_2$ flows, and its mmf $N_2I_2$ tries to **oppose** (weaken) the core flux (Lenz's law: an induced current always fights the change that made it).

But the flux cannot fall much. Lesson 1 showed that $\phi_m \approx V_1/(4.44fN_1)$ is **fixed by the supply**. So as soon as the flux starts to fall, the back emf $E_1$ falls a little, the gap $V_1 - E_1$ grows, and the primary draws **extra** current. This extra current, the **load component** $I_2'$, grows until its mmf exactly cancels the secondary's mmf:

$$N_1 I_2' = N_2 I_2\qquad\Rightarrow\qquad I_2' = \frac{N_2}{N_1}I_2$$

It is like a tug of war with a referee who insists the rope must not move. Whenever the secondary team (the load) pulls harder, the primary team (the supply) must at once pull harder by exactly the same amount. The rope (the flux) hardly moves.

![(a) The secondary's mmf pushes against the flux, and the primary's extra mmf cancels it. (b) The total primary current is the phasor sum of I0 and the load component I2′](fig:em3-primary-current)

The flux returns to (almost) its no-load value. So the primary current now has two parts: the old $I_0$, which still keeps the core magnetised and pays the iron loss, and the new $I_2'$, which balances the load. They point in different directions ($I_0$ lags $V_1$ by nearly 90°; $I_2'$ lags by the load's angle $\phi_2$), so they add as **phasors**:

```formula
$$\vec I_1 = \vec I_0 + \vec I_2'\qquad I_2' = \frac{N_2}{N_1}I_2 = K I_2$$
At full load $I_0$ is only 2 to 5 % of $I_1$, so $I_1 \approx I_2'$, and $I_1/I_2 \approx N_2/N_1$, the ideal current ratio.
```

This is the beautiful self-adjusting nature of a transformer: the primary takes from the supply just what the secondary gives to the load, plus the small $I_0$. Nobody has to turn a knob.

```example Worked example 4: primary current with a resistive load (APSC-type)
A transformer has a turns ratio $N_1:N_2 = \given{2:1}$. It feeds a purely resistive load taking $\given{4\ \text{A}}$. The magnetising current is $\given{1.5\ \text{A}}$. Neglect core loss and leakage. Find the primary current.
:::given $N_2/N_1 = 0.5$, $I_\mu = 1.5$ A, $I_2 = 4$ A (in phase with $V$)
:::find $I_1$
:::idea The load current is in phase with the voltage, the magnetising current 90° behind. Add them like the sides of a right triangle.
:::step Load component. $\fx{I_2' = (N_2/N_1)I_2}$
$0.5 \times 4 = 2$ A, in phase with $V$ (resistive load)
:::step No core loss, so $I_0 = I_\mu$, lagging $V$ by 90°.
$1.5$ A at $-90°$
:::step The two are at right angles, so use Pythagoras. $\fx{I_1 = \sqrt{I_2'^2 + I_\mu^2}}$
$2^2 + 1.5^2 = 4 + 2.25 = 6.25$
$\sqrt{6.25} = 2.5$ A
:::answer $\ans{I_1 = 2.5\ \text{A}}$, not $2 + 1.5 = 3.5$ A: currents at 90° do not add arithmetically.
:::more **East wind and north wind:** the kite flies in between.

**Wrong turns**
- 3.5; 2.
- 2 × 4 = 8: ratio turned: the high side has less current.
- 1.5 also divided by 2: it is already a primary value.

**pf at the primary:** 2/2.5 = 0.8 lagging, though the load is purely resistive ✓: the transformer always "costs" some lagging.

**With an inductive load** of 4 A at 0 pf: 2 + 1.5 = 3.5: now they add straight ✓; capacitive: 0.5 A.

**With core loss 0.3 A:** (2.3, 1.5): 2.75.

**3-4-5 again:** 1.5, 2, 2.5.

**No load → full load:** the flux stays the same: the primary draws just so much more as to cancel the secondary's ampere-turns: the self-regulation of a transformer.

**Practical size:** 1.5 A of 2 is a very bad (gapped) transformer: only for teaching.
:::remember **At 90°: Pythagoras, never plus.**
```

```example Worked example 5: primary current and pf with a lagging load
On no load a transformer takes $I_0 = \given{1\ \text{A}}$ at $\given{0.2}$ pf lagging. On load, the load component is $I_2' = \given{10\ \text{A}}$ at $\given{0.8}$ pf lagging. Find the primary current and its power factor.
:::given $I_0 = 1$ A, $\cos\phi_0 = 0.2$; $I_2' = 10$ A, $\cos\phi_2 = 0.8$; both lagging $V_1$
:::find $|I_1|$ and $\cos\phi_1$
:::idea Two currents at different angles. Split both into "along" and "behind", add each, then join.
:::step Split $I_0$: part along $V_1$ and part 90° behind.
$1 \times 0.2 = 0.2$ A along
$1 \times 0.98 = 0.98$ A behind
:::step Split $I_2'$ ($\sin\phi_2 = 0.6$).
$10 \times 0.8 = 8$ A along
$10 \times 0.6 = 6$ A behind
:::step Add the "along" parts.
$0.2 + 8 = 8.2$ A
:::step Add the "behind" parts.
$0.98 + 6 = 6.98$ A
:::step $\fx{|I_1| = \sqrt{8.2^2 + 6.98^2}}$
$8.2^2 = 67.24$
$6.98^2 = 48.72$
$67.24 + 48.72 = 115.96$
$\sqrt{115.96} = 10.77$ A
:::step $\fx{\cos\phi_1 = (\text{along part})/|I_1|}$
$8.2 \div 10.77 = 0.761$
:::answer $\ans{I_1 \approx 10.8\ \text{A at } 0.76\ \text{pf lagging}}$. Sense check: a little more than 10 A, and a little more lagging than the load (0.8), because $I_0$ is mostly lagging ✓.
:::more **Two ropes at slightly different angles:** split each into forward and sideways.

**Wrong turns**
- 11 A: simple sum: near, as the angles (78° and 37°) are not far apart.
- pf 0.8 unchanged.
- cos values added.

**By cosine rule:** √(1 + 100 + 2 · 10 · cos 41.6°) = 10.77 ✓.

**The method is for everything:** any number of loads on one bus: ΣP, ΣQ.

**Error if I₀ is ignored:** 7.7% here; for a usual 3% I₀ about 2%.

**With leading load** 0.8: along 8.2; behind 0.98 − 6 = −5.02: 9.6 A: smaller than 10!: the capacitor load feeds the magnetising current.

**Input power:** V × 8.2: at 230 V: 1886 W; of it 46 W iron loss.

**In exam** give two decimals only at the end.
:::remember **The magnetising current makes the pf a little worse.**
```

## Harmonics in the magnetising current

The supply voltage is a sine wave, so the flux must also be a sine wave (lesson 1: the flux is the area under the voltage curve, and the area under a sine wave grows as a sine wave). But the iron's flux-current curve **bends over** at high flux (saturation). To push the flux to its peak, the current must rise **much faster** near the peaks. So the magnetising current is not a sine wave: it is **peaky**.

![(a) The iron's flux-current curve bends over near the peaks. (b) To make a sine-wave flux, the current must have tall, narrow peaks](fig:em3-mag-current)

Why the **third** harmonic in particular? The peaky current is still the same shape in its positive and negative halves (a peak up, then the same peak down). A wave with this "mirror" symmetry between its two halves can contain only **odd** harmonics (3rd, 5th, 7th…). Of these, the 3rd is the biggest, because a tall narrow peak is made mostly by adding a 3rd harmonic in step with the fundamental at the peak. (A full Fourier proof is beyond GATE level; this symmetry argument is all you need.)

```remember
The **magnetising current is rich in the 3rd harmonic**, because of saturation (and hysteresis) of the core. The more the core is pushed into saturation (higher V/f), the more distorted the current. With an air core (no saturation) it would be a pure sine wave.
```

## Inrush current: the switching-on surge

Steady running is fine. Trouble can come in the first few cycles after switching on. Use the area idea from lesson 1: **the flux at any moment = the flux at the start + (area under the voltage curve since then) ÷ N**.

In steady running, the flux lags the voltage by 90°. So when the voltage passes through zero, the steady flux is at its peak, $+\phi_m$ or $-\phi_m$; and when the voltage is at its peak, the steady flux is zero. At the instant of switching, the core has no flux (or only a small leftover, the **residual flux** $\phi_r$). The flux cannot jump. So whether there is trouble depends on **where in the cycle** we close the switch.

![Flux after switching on: (a) at the voltage maximum the flux starts exactly on its normal path; (b) at the voltage zero it starts half a cycle "out", and climbs to about twice the normal peak](fig:em3-inrush)

**(a) Switched on at the voltage maximum.** At this instant the steady flux should be zero, and zero is exactly where it starts. From now on the voltage adds area just as it does in steady running, so the flux follows its normal path, $\pm\phi_m$, from the very first moment. **No offset, no inrush.**

**(b) Switched on at a voltage zero.** At this instant the steady flux "should" be at $-\phi_m$, but it starts at zero. Now the voltage begins a whole positive half cycle. That half cycle adds an area worth $2\phi_m$ of flux (lesson 1: one half cycle always moves the flux by $2\phi_m$). Starting from zero, the flux climbs to

$$0 + 2\phi_m = 2\phi_m$$

This is the **doubling effect**. In maths: with $v = V_m\sin\omega t$ from $t = 0$,

$$\phi(t) = \frac{1}{N}\int_0^t V_m\sin\omega t\,dt = \frac{V_m}{N\omega}(1 - \cos\omega t) = \phi_m(1 - \cos\omega t)$$

which swings between 0 and $2\phi_m$ instead of between $-\phi_m$ and $+\phi_m$. It is the normal sine flux plus a constant offset of $+\phi_m$, just like the DC offset when an RL circuit is switched on at the wrong moment.

**With residual flux.** If the core kept a residual flux $+\phi_r$ from the last time it was switched off, and the first half cycle pushes the same way, the flux starts at $\phi_r$ and climbs to $2\phi_m + \phi_r$.

**Why such a huge current?** The core is designed to work just below the knee at $\phi_m$ (lesson 1). At $2\phi_m$ or more it is deep in saturation, where the iron behaves almost like air. Each bit of extra flux needs an enormous current. So the first peaks of current can reach **6 to 10 times rated current** (in large transformers even more). The offset dies away slowly, because the winding resistance slowly eats it (like the DC offset in an RL circuit, with time constant $L/R$): over several cycles in small units, and up to seconds in large ones.

**Why the 2nd harmonic?** The inrush current flows in big peaks **one way only** (only when the flux is near $2\phi_m$), with almost nothing in the other half cycle. A wave whose two halves are **not** mirror images must contain **even** harmonics, and the biggest of them is the **2nd**. Steady load and fault currents are symmetrical and have almost no 2nd harmonic. Protection engineers use this difference: a **differential relay** sees inrush as current going in with none coming out, and would trip by mistake, so it is **blocked when the current has a large 2nd harmonic** ("2nd-harmonic restraint").

```remember
- **Maximum inrush:** switched on at **voltage zero** (flux up to about $2\phi_m$, or $2\phi_m + \phi_r$ with residual flux). **Minimum inrush:** switched on at **voltage maximum**.
- Residual flux in the same direction makes it worse.
- Inrush current can be **6 to 10 times rated current** and decays over several cycles.
- Inrush current is rich in the **2nd harmonic**. **Differential relays** use **2nd-harmonic restraint** so that they do not trip on inrush.
```

```example Worked example 6: peak flux on switching
A transformer normally runs at a peak flux density of $\given{1.5\ \text{T}}$. It is switched on at a voltage zero, with a residual flux density of $\given{0.4\ \text{T}}$ in the direction of the first half cycle. Find the highest flux density in the first cycle.
:::given $B_m = 1.5$ T, $B_r = 0.4$ T, switched at a voltage zero
:::find peak $B$ in the first cycle
:::idea At a voltage zero the flux has to swing twice its height from where it stands.
:::step The first half cycle adds a swing of $2B_m$.
$2 \times 1.5 = 3.0$ T
:::step It starts from the residual value. $\fx{B_{peak} = 2B_m + B_r}$
$3.0 + 0.4 = 3.4$ T
:::answer $\ans{\text{about } 3.4\ \text{T}}$ in theory. Real CRGO steel saturates near 2 T, so the iron cannot carry this: the extra flux is forced into the air paths, which needs a huge magnetising current. That is the inrush.
:::more **A swing let go at the wrong moment:** instead of ±1.5 it goes from 0.4 up to 3.4.

**Wrong turns**
- 1.9 = 1.5 + 0.4.
- 3.0 − 0.4: if the remanence is against it: 2.6: also possible: worst case is asked.
- Switched at the voltage **peak**: 1.5 (+0.4): almost no inrush: so the zero is worst: opposite to a capacitor.

**Size of the inrush:** 5 to 10 times the rated current, half waves on one side, with much 2nd harmonic (> 15%): so the differential relay is held back by it ✓.

**How long?** Dies out in 0.1 s to some seconds with L/R: large units longer.

**Ways against it:** point-on-wave switching, pre-insertion resistor, demagnetising.

**Not a fault,** but it may blow the wrong fuse: therefore slow fuses for transformers.
:::remember **2B_m + B_r: inrush.**
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- $I_0$ = 2 to 5 % of rated; components $I_\mu$ (lags $V$ by 90°, makes the flux) and $I_w$ (in phase with $V$, pays the iron loss).
- No-load pf is low (0.1 to 0.3) because the **magnetising component is large**.
- Phasor diagram reference: the **core flux** (common to both windings). $E$ lags the flux by 90°; $V_1 = -E_1$ leads it by 90°.
- $R_0 = V/I_w$ (core loss), $X_0 = V/I_\mu$ (magnetising), in **parallel**.
- On load, $N_1I_2' = N_2I_2$; $\vec I_1 = \vec I_0 + \vec I_2'$, added as phasors.
- Magnetising current: rich in the **3rd harmonic** (saturation). Inrush current: rich in the **2nd harmonic** (one-sided peaks).
- Switch on at **voltage maximum** for minimum inrush; at voltage zero the flux can reach $2\phi_m$ (plus residual).
```

```watchout
- Add $I_0$ and $I_2'$ as **phasors**, never arithmetically.
- A large **iron-loss** component would **raise** the no-load pf. It is the large magnetising component that keeps it low.
- Inrush is worst at **voltage zero**, not at voltage maximum.
- $R_0$ and $X_0$ are in **parallel**: $R_0 = V/I_w$, not $V/I_0$.
```

**Typical GATE-style question:** *"A transformer takes 0.4 A at 0.25 pf on no load from 200 V. Find the magnetising current."* $\sin\phi_0 = \sqrt{1 - 0.0625} = 0.968$, so $I_\mu = 0.4 \times 0.968 = $ **0.39 A**.
