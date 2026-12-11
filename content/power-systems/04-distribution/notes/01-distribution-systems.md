## The last mile

Transmission lines bring power at 132 kV or 400 kV to a substation near a town. From there, **distribution** takes it the last few kilometres to every house, shop and factory. This part of the system is huge (it has far more wire than transmission) and it is where most of the losses and most of the complaints about voltage happen. So the questions here are practical: how is the network arranged, and how do we keep the voltage good at the far end?

## Feeder, distributor and service mains

Picture a tree. The trunk carries everything, the branches carry less, and the leaves take what they need.

```definition
- **Feeder:** carries power from the substation to an area. **No consumer is tapped from it**, so the current is the same all along. It is sized for **current-carrying capacity** (heating).
- **Distributor:** runs along the street with consumers tapped off along its length. Its current changes from point to point. It is sized for **voltage drop**: the consumer at the end must still get a voltage within the legal limit (about ±6 %).
- **Service mains:** the short cable from the distributor into a consumer's premises.
```

The pair "feeder → current, distributor → voltage drop" is asked very often. A feeder never has a far-end customer to worry about; a distributor always does.

## Voltage levels

```remember
- **Primary distribution:** 11 kV (sometimes 33 kV), 3-phase, 3-wire.
- **Secondary distribution:** **400/230 V, 3-phase, 4-wire**. 400 V between lines for motors, 230 V line to neutral for lights and fans.
```

The 4th wire (neutral) is what lets single-phase houses and 3-phase motors share the same distributor.

## How the network is laid out

![Radial and ring main systems](fig:c-ps4-schemes)

**Radial system.** Each distributor is fed from one end only, like the branches of a tree. It is the simplest and cheapest. But it has two weaknesses: a fault anywhere cuts off **every consumer beyond it**, and the consumer at the far end sees the **lowest and most fluctuating voltage**.

**Ring main.** The distributors form a closed loop, so every consumer is fed from **two sides**. If one section fails, it is isolated and the supply comes round the other way. The voltage is also steadier. It costs a little more.

**Interconnected (mesh) system.** A ring fed from more than one substation. The most reliable and the most expensive; used in big cities.

| Scheme | Reliability | Voltage at the far end | Cost |
|---|---|---|---|
| Radial | lowest | poor, fluctuates | cheapest |
| Ring main | high | better | moderate |
| Interconnected | highest | best | highest |

## AC or DC distribution?

AC is used almost everywhere for one reason: a **transformer** can raise or lower its voltage cheaply. DC distribution survives where DC is needed anyway: electric traction, electrolysis, battery charging and, more and more, data centres and solar systems.

## Distribution transformers: built for all-day efficiency

A distribution transformer stays switched on 24 hours a day, but it is fully loaded for only a few evening hours. Its **core loss** goes on all day; its **copper loss** is large only at peak hours. So it is designed with a **small core loss** (smaller than the full-load copper loss), which puts its maximum efficiency at about half to three-quarter load. The figure of merit is the **all-day efficiency** (energy out ÷ energy in over 24 hours).

```example Worked example 1: all-day efficiency (exam type)
A $\given{100\ \text{kVA}}$ distribution transformer has core loss $\given{1\ \text{kW}}$ and full-load copper loss $\given{2\ \text{kW}}$. In a day it supplies full load at unity pf for $\given{6\ \text{h}}$ and half load at unity pf for $\given{10\ \text{h}}$, and no load for the rest. Find the all-day efficiency.
:::given 100 kVA, $P_i = 1$ kW, $P_{cu,fl} = 2$ kW
:::find $\eta_{\text{all-day}}$
:::step Output energy
$100 \times 6 + 50 \times 10 = 1100$ kWh
:::step Core loss runs all 24 hours
$1 \times 24 = 24$ kWh
:::step Copper loss goes as (load)²: full load $2 \times 6$, half load $2 \times 0.25 \times 10$
$12 + 5 = 17$ kWh
:::step $\fx{\eta = \text{out} / (\text{out} + \text{losses})}$
$1100 \div (1100 + 24 + 17) = 1100 \div 1141$
:::answer $\ans{\eta_{\text{all-day}} \approx 96.4\ \%}$
```

## How the exam asks it

```remember
- Feeder: sized for **current**; distributor: sized for **voltage drop**.
- Secondary distribution: **3-phase, 4-wire, 400/230 V**.
- Ring main is more reliable than radial; radial is the cheapest.
- Distribution transformers: **core loss less than full-load copper loss**; judged by **all-day efficiency**.
```

**Typical GATE-style question:** *"The main criterion for choosing the size of a distributor in a radial system is…"* **Voltage drop.**
