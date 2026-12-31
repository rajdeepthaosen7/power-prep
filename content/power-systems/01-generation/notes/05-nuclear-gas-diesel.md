## Nuclear power plants

### Where the energy comes from: fission

When a slow neutron hits a nucleus of **uranium-235**, the nucleus splits (**fission**) into two smaller nuclei. If you weigh the pieces, they come to a little **less** than the uranium and neutron you started with. That "missing" mass has become a huge amount of heat, by Einstein's $E = mc^2$.

**How huge?** $c = 3\times10^8$ m/s, so $c^2 = 9\times10^{16}$. Losing just **one gram** of mass ($10^{-3}$ kg) gives $9\times10^{13}$ J, about 25 million kWh. A coal fire also loses mass when it burns, but so little that we never notice; in fission the lost fraction is about a million times bigger.

One kilogram of U-235 gives about as much heat as roughly 2–3 million kilograms of coal. That is why a nuclear station needs very little fuel.

### The chain reaction

Each fission also throws out **2 or 3 new neutrons**. These can split more U-235 nuclei, which give more neutrons, and so on: a **chain reaction**, like one rumour told to three people, each of whom tells three more.

![One neutron splits a U-235 nucleus and frees 2 or 3 new neutrons, each of which can split another nucleus](fig:c-ps1-chain)

Engineers describe this with one number, the **multiplication factor $k$**: the number of neutrons in one "generation" divided by the number in the generation before.

```definition
- $k < 1$ (subcritical): the reaction dies out.
- $k = 1$ (critical): each fission causes exactly one more fission; the heat output is **steady**. This is how a reactor runs.
- $k > 1$ (supercritical): the reaction grows; the power rises (used for a short time when raising the power).
```

Out of the 2–3 neutrons born in each fission, some escape from the core, some are absorbed by other materials, and exactly one (on average) must go on to cause the next fission. The parts of the reactor are designed to keep this balance.

### Why the neutrons must be slowed down

The neutrons are born very fast (about 20 000 km/s). A fast neutron rushes past a U-235 nucleus without being caught, like a cricket ball flung so fast past a fielder that he cannot hold it. A **slow** ("thermal") neutron lingers near the nucleus and is far more likely to be captured and cause fission. So most reactors **slow the neutrons down** with a **moderator**.

**What makes a good moderator?** A neutron slows down by bouncing off nuclei. Think of snooker: when the white ball hits another ball **of the same weight** head-on, the white ball stops dead and gives all its speed away. If it hits a heavy steel ball, it just bounces back with nearly its full speed. So the best moderators have **light** nuclei (close to the neutron's mass): hydrogen in water, deuterium in heavy water, carbon in graphite, beryllium.

**Why can India's reactors use natural uranium?** Natural uranium has only about 0.7 % U-235; the rest is U-238, which does not fission with slow neutrons. With so little U-235, there are only just enough neutrons to keep $k = 1$, so we cannot afford to lose any. Ordinary water is a good moderator, but its hydrogen also **absorbs** quite a few neutrons. Heavy water (D₂O) slows neutrons nearly as well but absorbs **very few**. So with a heavy-water moderator, natural uranium can keep the chain going; with ordinary water, the uranium must first be **enriched** (more U-235 put in), which is costly.

### Parts of a nuclear reactor

![A pressurised water reactor: fuel and moderator in the core, control rods from above, the primary loop to the steam generator](fig:c-ps1-reactor)

| Part | Job | Materials |
|---|---|---|
| **Fuel** | Fissile material that splits | U-235 (natural or enriched uranium), Pu-239; thorium is *fertile* (becomes U-233) |
| **Moderator** | **Slows down** the fast neutrons so they can cause fission | Heavy water (D₂O), graphite, ordinary water, beryllium |
| **Control rods** | **Absorb** neutrons to control (or stop) the chain reaction | **Boron**, **cadmium**, hafnium |
| **Coolant** | Carries the heat from the core to the heat exchanger | Ordinary water, heavy water, CO₂ gas, liquid sodium |
| **Reflector** | Sends escaping neutrons back into the core | Beryllium, graphite |
| **Shielding** | Protects people from radiation | Thick concrete, lead, steel |

```remember
The moderator **slows** neutrons; the control rods **absorb** them. Pushing the rods deeper absorbs more neutrons, lowers $k$ and slows the reaction; pulling them out raises $k$ and speeds it up.
```

```watchout
Heavy water and beryllium are **moderators** (beryllium also a reflector), not control materials. Thorium is a **fuel** (fertile). Boron and cadmium are the control materials: they "swallow" neutrons greedily.
```

The heat from the coolant makes steam in a **heat exchanger (steam generator)**, and from there the plant is like a steam station: turbine, alternator, condenser. The water that passes through the core is kept in its own closed loop, so the radioactive water never reaches the turbine (in a PWR).

### Types of reactors (in short)

- **PWR (pressurised water reactor):** ordinary water as moderator and coolant, kept under high pressure (about 155 bar) so it does not boil even at about 320 °C; enriched uranium. A pressure cooker works the same way: higher pressure, higher boiling point.
- **BWR (boiling water reactor):** water boils in the core itself and the steam goes straight to the turbine. Simpler, but the turbine becomes slightly radioactive.
- **PHWR (pressurised heavy water reactor):** **natural uranium** with **heavy water** as moderator and coolant. Most Indian reactors are PHWRs (the first stage of India's three-stage nuclear programme).
- **FBR (fast breeder reactor):** **no moderator** (it uses fast neutrons), liquid **sodium** coolant (water would slow the neutrons, so it cannot be used). It "breeds" new fuel (Pu-239 from U-238) while working: the U-238 that is useless in other reactors catches fast neutrons and turns into plutonium.

### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Very little fuel; low fuel cost per unit | **Very high capital cost** |
| No smoke, no CO₂ | Radioactive waste; safety and radiation risk |
| Large output from a small site | Cannot change its output quickly; needs a steady load |
| Can be built far from coal mines | Needs skilled staff; must be away from towns |

A nuclear plant has very high fixed cost and very low running cost, and it should run steadily: it is a **base load** plant. (Why run it all the time? If you have paid a fortune for a machine whose running cost is almost nothing, every hour it stands idle wastes money.)

Note: uranium is a mineral that will run out, so nuclear energy is **not** a renewable source (even though it is low-carbon).

## Gas turbine power plants

A gas turbine works on the **Brayton (Joule) cycle**. A jet engine of an aeroplane is the same machine.

![Gas turbine on one shaft, and the combined cycle that uses its hot exhaust](fig:c-ps1-gas-turbine)

1. A **compressor** compresses air.
2. In the **combustion chamber**, fuel (natural gas or oil) burns in this air.
3. The very hot, high-pressure gases expand through the **turbine**, which drives both the compressor and the alternator.
4. The exhaust leaves at about 500–600 °C.

**Why is a simple gas turbine not very efficient?** Two reasons, both visible in the figure:

1. The compressor must squeeze **air**, a gas. As we saw for the steam plant, compressing a gas takes a lot of work: about **two-thirds** of the turbine's work goes straight back into the compressor. Only the remaining third is left for the alternator.
2. The exhaust leaves at 500–600 °C, carrying a lot of heat out into the air.

Features:

- **Starts very quickly** (a few minutes) and takes load fast: there is no big boiler to warm.
- Small, light, **low capital cost**, little water needed.
- **High fuel cost** (gas/oil) and low efficiency in simple (open) cycle, about 25–35 %.

So the open-cycle gas turbine is the classic **peak load** plant.

### Combined cycle, and why its efficiency adds up

The hot exhaust of the gas turbine goes to a waste-heat boiler (**HRSG**, heat recovery steam generator) to make steam for a steam turbine. Let us see what that does to the efficiency.

Take 100 units of fuel heat:

1. The gas turbine turns $\eta_1$ of it into work: $100\eta_1$.
2. The rest, $100(1 - \eta_1)$, leaves as hot exhaust (assume it all reaches the HRSG).
3. The steam cycle turns $\eta_2$ of **that** into work: $100(1-\eta_1)\eta_2$.

```formula
$$\eta_{\text{combined}} = \eta_1 + \eta_2(1 - \eta_1)$$
```

```example Combined-cycle efficiency
:::given
Gas turbine efficiency 35 %; the steam cycle turns 30 % of the exhaust heat into work.
:::find
Overall efficiency of the combined cycle.
:::idea The gas turbine's hot exhaust is a free gift. The steam cycle works with what was left over.
:::step Work from the gas turbine
0.35 of the fuel heat
:::step Heat left in the exhaust, then work from the steam cycle
(1 − 0.35) × 0.30 = 0.65 × 0.30 = 0.195
:::answer
η = 0.35 + 0.195 = **0.545, about 55 %**. Two modest machines in series beat either one alone, because the second one feeds on what the first threw away.
:::more **The second wringing of a cloth:** the first gets 35%, what is still in it is wrung once more: 30% of the remaining 65.

**Wrong turns**
- $35 + 30 = 65\%$: the second one works only with the rest.
- $0.35\times0.30 = 10.5\%$: that is for a chain in which the **work** passes on; here the **waste** passes on.

**Why does it work?** The gas turbine starts at 1300 °C and throws away at 600 °C: just the temperature at which a steam plant likes to begin.

**The best today:** 62%: 0.40 + 0.60 × 0.37.

**How do the powers divide?** 0.35 : 0.195: about two thirds from gas, one third from steam ✓: typical.

**In Assam:** the gas station at Lakwa and Namrup and the NEEPCO plant at Kathalguri use natural gas from the oil fields. In the exam: "combined cycle = Brayton + Rankine".
:::remember **η = η₁ + (1 − η₁)η₂.**
```

A combined-cycle plant can be used for base or intermediate load.

## Diesel power plants

A diesel engine drives an alternator. In a diesel engine, air is squeezed so hard in the cylinder that it gets hot enough to light the fuel sprayed into it: no spark plug is needed (compression ignition).

- **Quick start** (a minute or two), simple, small and easy to install anywhere.
- **Fuel (diesel oil) is costly**, and the capacity is small (a few MW).
- Used as **standby** and **emergency** supply (hospitals, factories, telephone exchanges), for **peak loads** in small systems, and for isolated places where there is no grid.

## Comparison at a glance

| Plant | Capital cost | Running cost | Starting time | Best use |
|---|---|---|---|---|
| Steam (coal) | Medium | Medium-high | Hours | Base load |
| Hydro (storage) | Very high | Very low | Minutes | Peak / base (season) |
| Nuclear | Highest | Lowest | Very slow | Base load |
| Gas turbine | Low | High | Minutes | Peak load |
| Diesel | Low | Highest | Minutes | Standby / peak (small) |

Read the table as one rule: **high capital + low running cost → run it all the time (base)**; **low capital + high running cost → run it only when needed (peak)**. The next topic shows why this is the cheapest way.

## Summary of this topic

- Fission of U-235 by slow neutrons; lost mass becomes heat ($E = mc^2$); chain reaction kept steady at $k = 1$.
- Moderator slows neutrons (light nuclei: heavy water, graphite, water); control rods absorb neutrons (boron, cadmium); coolant carries heat (water, CO₂, sodium).
- Heavy water absorbs few neutrons, so natural uranium works: India's PHWRs. FBR has no moderator and sodium coolant.
- Gas turbine: two-thirds of its work drives the compressor and the exhaust is hot, so 25–35 % alone; combined cycle $\eta = \eta_1 + \eta_2(1-\eta_1)$, about 50–60 %.
- Nuclear = base load; gas turbine and diesel = peak load / standby.

## How the exam asks it

```remember
- Moderator slows neutrons (graphite, heavy water); control rods absorb them (boron, cadmium).
- Fast breeder reactors need no moderator.
- Gas turbine: quick start, low efficiency alone, used for peak load; combined cycle uses its exhaust heat.
- Diesel: small, quick start, standby and emergency use.
```

**Typical GATE-style question:** *"Control rods in a nuclear reactor are made of…"* **Cadmium or boron** (they absorb neutrons).
