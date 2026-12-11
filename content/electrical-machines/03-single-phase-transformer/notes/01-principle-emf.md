## What a transformer is for

Power is generated at about 11 to 25 kV, sent over long lines at 132, 220 or 400 kV, and used in homes at 230 V. Why change it so many times? Because power $P = VI$. For the same power, a **higher voltage** means a **smaller current**, and a smaller current means much less $I^2R$ loss in the line. So we step the voltage **up** for sending and **down** for using. The machine that does this is the **transformer**.

```definition
**Transformer:** a **static** machine (no moving parts) that transfers AC power from one circuit to another by **mutual induction**, at the **same frequency**, usually changing the voltage up or down.
```

Chapter 1 ("The transformer: principle", "The ideal transformer") introduced the idea. Here we build the full working picture, the one the exam asks about.

## What it is made of

![Core-type and shell-type transformers](fig:em3-construction)

A transformer has just three main parts:

1. **The core.** A closed path of iron for the flux. It is built from thin sheets called **laminations** (about 0.35 to 0.5 mm thick), insulated from each other by varnish or oxide. The sheets are made of **cold-rolled grain-oriented (CRGO) silicon steel**.
   - Silicon steel has a thin hysteresis loop → low **hysteresis** loss.
   - Thin insulated sheets break up the paths of eddy currents → low **eddy-current** loss.
2. **The primary winding** ($N_1$ turns): connected to the supply.
3. **The secondary winding** ($N_2$ turns): connected to the load.

The two windings are **not connected electrically**. The only link between them is the **magnetic flux** in the core.

### Core type and shell type

Look at the figure.

- **Core type (a):** the windings surround the core. The core is a simple rectangle with one window; the windings are placed on the two side limbs (in practice half of each winding sits on each limb, LV inside, HV outside, to cut leakage). Simple to build and easy to repair. Used for **high voltage** transformers.
- **Shell type (b):** the core surrounds the windings. Both windings sit on the **central** limb; the flux splits and returns through the two outer limbs, so each outer limb carries half the flux. Better mechanical strength and less leakage. Used for **low voltage, high current** transformers.

```remember
- Core: **laminated CRGO silicon steel**. Silicon → less hysteresis loss. Laminations → less eddy-current loss.
- **Core type:** windings surround the core; one magnetic path. **Shell type:** core surrounds the windings; two parallel magnetic paths, central limb twice as wide.
- The **LV winding is placed next to the core** (inside) and the HV winding outside it, because the LV winding needs less insulation from the earthed core.
```

### Why ratings are in kVA, not kW

The losses that heat a transformer are the **copper loss** (depends on **current**) and the **iron loss** (depends on **voltage**). Neither depends on the power factor of the load. So the heating, and the safe limit, is set by **volts × amps**, i.e. **VA**, whatever the power factor. That is why a transformer is rated in **kVA** (or MVA), not in kW.

### Other parts you may be asked about

- **Transformer oil:** cools the windings (carries heat to the tank walls and radiators) and insulates them.
- **Conservator:** a small drum on top of the tank. The oil expands and contracts with temperature; the conservator takes up the change so the main tank stays full.
- **Breather:** connected to the conservator. Air entering it passes through **silica gel**, which removes moisture, so the oil stays dry.
- **Buchholz relay:** a gas-actuated relay in the pipe between the tank and the conservator. A slow internal fault produces gas, which collects in it and gives an **alarm**; a severe fault gives a surge of oil that **trips** the breaker. Used only on oil-filled transformers with a conservator (usually above about 500 kVA).

## How it works

1. The AC supply drives a small current through the primary.
2. This current sets up an **alternating flux** $\phi = \phi_m\sin\omega t$ in the core.
3. The core guides almost all this flux through **both** windings. This is the **mutual flux**.
4. A changing flux induces an emf in every turn it links (Faraday's law): $e = -\dfrac{d\phi}{dt}$ per turn.
5. Every turn, on either winding, links the **same** flux, so every turn gets the **same voltage**. The winding with more turns gets more total voltage.

```remember
- A transformer works **only on AC**. On **DC** the flux is constant, $d\phi/dt = 0$, so no emf is induced. With no back emf, only the small winding resistance limits the primary current, and the winding **burns**. Never connect a transformer to DC.
- The frequency of the secondary is the **same** as the primary. A transformer cannot change frequency.
- The induced emf **lags the flux by 90°**. With $\phi = \phi_m\sin\omega t$: $e = -N\omega\phi_m\cos\omega t = N\omega\phi_m\sin(\omega t - 90°)$.
```

## The EMF equation, step by step

Take one turn. The flux is $\phi = \phi_m\sin\omega t$.

1. The emf per turn is $-\dfrac{d\phi}{dt} = -\omega\phi_m\cos\omega t$.
2. Its **peak** value is $\omega\phi_m = 2\pi f\phi_m$.
3. For a sine wave, rms = peak ÷ $\sqrt2$. So rms emf per turn $= \dfrac{2\pi f\phi_m}{\sqrt2}$.
4. $\dfrac{2\pi}{\sqrt2} = \dfrac{6.2832}{1.4142} = 4.44$. So rms emf per turn $= 4.44f\phi_m$.
5. A winding of $N$ turns has $N$ such turns in series. Multiply by $N$.

```formula
$$E_1 = 4.44\,f\,N_1\,\phi_m\qquad E_2 = 4.44\,f\,N_2\,\phi_m\qquad \phi_m = B_m A_i$$
$f$ = frequency (Hz); $\phi_m$ = **peak** core flux (Wb); $B_m$ = peak flux density (T, i.e. Wb/m²); $A_i$ = net iron area (m²).
```

(Where does 4.44 come from in plain words? $4.44 = 4 \times 1.11$: the average emf per turn is $4f\phi_m$, and the rms of a sine wave is 1.11 times its average, the **form factor**.)

```example Worked example 1: number of turns
A $\given{230\ \text{V}}$, $\given{50\ \text{Hz}}$ primary is wound on a core of net area $\given{0.01\ \text{m}^2}$. The peak flux density is to be $\given{1.2\ \text{T}}$. How many turns are needed?
:::given $E_1 = 230$ V, $f = 50$ Hz, $A_i = 0.01$ m², $B_m = 1.2$ T
:::find $N_1$
:::step Peak flux. $\fx{\phi_m = B_mA_i}$
$1.2 \times 0.01 = 0.012$ Wb
:::step Volts per turn. $\fx{4.44f\phi_m}$
$4.44 \times 50 = 222$
$222 \times 0.012 = 2.664$ V per turn
:::step Turns. $\fx{N_1 = E_1/(4.44f\phi_m)}$
$230 \div 2.664 = 86.3$
:::answer $\ans{N_1 \approx 87\ \text{turns}}$ (round up so the flux density stays within 1.2 T)
```

## The transformation ratio

Divide $E_2$ by $E_1$. Everything cancels except the turns:

```formula
$$\frac{E_2}{E_1} = \frac{N_2}{N_1} = K\qquad(\text{voltage ratio = turns ratio})$$
For an ideal transformer, power in = power out, $V_1I_1 = V_2I_2$, so
$$\frac{I_2}{I_1} = \frac{N_1}{N_2} = \frac{1}{K}\qquad(\text{current ratio is the inverse})$$
```

```remember
- $K > 1$: **step-up** ($N_2 > N_1$). $K < 1$: **step-down**.
- The winding with **more turns** has **higher voltage** and **lower current**, so it uses **thinner** wire. The LV winding uses thick wire.
- **Volts per turn** is the same for both windings.
- The **ampere-turns** of the two windings balance: $N_1I_1 = N_2I_2$ (ideal).
```

```example Worked example 2: currents in a step-down transformer
A $\given{10\ \text{kVA}}$, $\given{2200/220\ \text{V}}$ transformer is at full load. Find the full-load currents and the turns ratio.
:::given $S = 10{,}000$ VA, $V_1 = 2200$ V, $V_2 = 220$ V
:::find $I_1$, $I_2$, $N_1/N_2$
:::step HV current. $\fx{I_1 = S/V_1}$
$10{,}000 \div 2200 = 4.55$ A
:::step LV current. $\fx{I_2 = S/V_2}$
$10{,}000 \div 220 = 45.5$ A
:::step Turns ratio. $\fx{N_1/N_2 = V_1/V_2}$
$2200 \div 220 = 10$
:::answer $\ans{I_1 = 4.55\ \text{A},\ I_2 = 45.5\ \text{A},\ N_1:N_2 = 10:1}$. Ten times the voltage, one tenth the current.
```

## Voltage and frequency: keep V/f constant

Turn the emf equation round: $\phi_m = \dfrac{V}{4.44fN}$. The turns $N$ are fixed, so

$$\phi_m \propto \frac{V}{f}$$

This one line answers a whole family of exam questions.

- Same $V/f$ → same flux → same magnetising current and roughly the same core loss.
- **Lower frequency at the same voltage** → **more flux** → the core goes into saturation → the magnetising current shoots up and the core overheats. (A 50 Hz transformer must not be put on 25 Hz at full voltage.)
- **Higher voltage at the same frequency** → the same trouble.
- Higher frequency at the same voltage → less flux; fine for the core.

```example Worked example 3: running at half frequency
The LV winding of a $\given{400/230\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer is to be fed at $\given{25\ \text{Hz}}$. What voltage should be applied to keep the magnetising current the same?
:::given $V_1 = 230$ V at $f_1 = 50$ Hz, $f_2 = 25$ Hz
:::find $V_2$ for the same flux
:::step Keep $V/f$ the same. $\fx{V_2 = V_1 \times f_2/f_1}$
$230 \times 25 \div 50 = 115$ V
:::answer $\ans{115\ \text{V}}$
```

```example Worked example 4: exciting from the other side (APSC-type)
A $\given{200/100\ \text{V}}$, $\given{50\ \text{Hz}}$ transformer is to be excited at $\given{40\ \text{Hz}}$ from the $\given{100\ \text{V}}$ side. For the same exciting current, what voltage should be applied?
:::given 100 V side rated at 50 Hz; new $f = 40$ Hz
:::find applied voltage
:::step Keep $V/f$ of the 100 V side. $\fx{V = 100 \times 40/50}$
$100 \times 0.8 = 80$ V
:::answer $\ans{80\ \text{V}}$
```

How the core losses change with $V$ and $f$:

```formula
$$P_h \propto f B_m^{1.6}\qquad P_e \propto f^2 B_m^2\qquad(B_m \propto V/f)$$
If $V/f$ is kept constant ($B_m$ fixed): hysteresis loss $\propto f$, eddy loss $\propto f^2$.
If $f$ is fixed and $V$ changes: eddy loss $\propto V^2$ (independent of $f$ when $V$ is fixed, since $f^2B_m^2 \propto V^2$).
```

## How the exam asks it

```remember
**One-liners that keep coming:**
- Transformer: static, AC only, **same frequency**, works by **mutual induction**.
- Core: laminated CRGO silicon steel (silicon → less hysteresis; laminations → less eddy loss).
- Rated in **kVA** because losses depend on V and I, not on power factor.
- $E = 4.44fN\phi_m$; $\phi_m \propto V/f$.
- $E_2/E_1 = N_2/N_1$; $I_2/I_1 = N_1/N_2$.
- The emf **lags the flux by 90°**.
- On DC: no emf, primary burns.
- Core type for HV; shell type for LV, high current.
- Buchholz relay → gas from internal faults; breather → silica gel to dry the incoming air; conservator → room for oil expansion.
```

```watchout
- 4.44 already includes the rms conversion; use the **peak** flux $\phi_m$.
- The current ratio is the **inverse** of the turns ratio.
- Lower frequency at the same voltage **increases** the flux.
```
