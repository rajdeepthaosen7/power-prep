Almost every speed question is the same story told in a new costume: two things moving, and you need when or where they meet. Fix one formula in your head, convert units before anything else, and draw a quick line diagram. Most of these can then be done in under a minute.

## The one formula

```formula
$$\text{Distance} = \text{Speed}\times\text{Time}$$
- km/h → m/s: multiply by $\frac{5}{18}$; m/s → km/h: multiply by $\frac{18}{5}$.
- Minutes → hours: divide by 60 (40 min = $\frac23$ h; 1 h 40 min 48 s = 1.68 h).
```

## Average speed

```formula
Average speed = **total distance ÷ total time** (never the plain average of speeds).
Same distance at $a$ and $b$: $$v_{avg} = \frac{2ab}{a + b}$$
```

```example Speed to finish on time
:::given
500 km in 10 h. First 3 h at 60 km/h, next 200 km at 50 km/h.
:::find
Speed for the rest.
:::step Distance in first part $= 60\times3$
180 km
:::step Time for next 200 km $= 200/50$
4 h
:::step Used: 7 h and 380 km; left
3 h and 120 km
:::step Speed $= 120/3$
40 km/h
:::answer
**40 km/h.**
```

## Relative speed

```remember
- Moving in **opposite** directions (towards or away): speeds **add**.
- Same direction: speeds **subtract**.
- Train passing a **pole/man**: distance = length of train. Passing a **platform/bridge**: distance = train + platform.
- Two people start together from A and B towards each other; after meeting they take $t_1$ and $t_2$ to finish: $$\frac{v_A}{v_B} = \sqrt{\frac{t_2}{t_1}}$$
```

```example After meeting
:::given
A (Jammu → Delhi) and B (Delhi → Jammu) start together. After meeting, A takes 361 h and B 289 h to finish.
:::find
$v_A : v_B$.
:::step $\dfrac{v_A}{v_B} = \sqrt{\dfrac{t_B}{t_A}} = \sqrt{\dfrac{289}{361}}$
$\dfrac{17}{19}$
:::answer
**17 : 19.**
```

![Relative speed: subtract for the same direction, add for opposite directions](fig:gs4-relspeed)

## Same distance, two speeds (late/early)

```example How far is the bank?
:::given
At 30 km/h Rohan is 20 min late; at 45 km/h he is 8 min late.
:::find
Distance.
:::step Time difference between the two trips
$20 - 8 = 12$ min $= 0.2$ h
:::step $\dfrac{d}{30} - \dfrac{d}{45} = 0.2$; LCM 90
$\dfrac{3d - 2d}{90} = 0.2$
:::step Solve
$d = 18$ km
:::answer
**18 km.**
```

## Races and proportional speed

```remember
- If a car runs at $\frac57$ of its speed, it takes $\frac75$ of the time — speed and time are **inversely** proportional for a fixed distance.
- Race: when the faster runner finishes, the others have covered (their speed ÷ winner's speed) × race length.
```

```example Cycle race
:::given
4500 m race. P is twice as fast as Q; R is ⅓ as fast as Q; R takes 45 min.
:::find
Where is Q when P finishes?
:::step R's speed $= 4500/45$
100 m/min
:::step Q = 3 × R; P = 2 × Q
Q = 300, P = 600 m/min
:::step P finishes in $4500/600$
7.5 min
:::step Q covers $300\times7.5$
2250 m → 2250 m from the finish
:::answer
**2250 m from the finish.**
```

## Climbing with slip

```example Monkey on a pole
:::given
12 m pole; climbs 1 m in a minute, slips 0.5 m the next minute.
:::find
Time to reach the top.
:::step Net gain per 2 minutes
0.5 m
:::step The last climb of 1 m needs no slip; it must start from 11 m: $11/0.5$ cycles
22 cycles = 44 min
:::step Final minute of climbing
44 + 1 = 45 min
:::answer
**45 minutes** (not 48 — the last climb has no slip).
```

## Trains and boats

**Trains.** A train of length $L$ has passed a pole when its **back** reaches the pole, so it covers its own length $L$. To pass a platform of length $P$, the front must go from the start of the platform until the back leaves the far end: $L + P$. Two trains passing each other cover $L_1 + L_2$ at their **relative** speed.

```formula
- Pole or man: $t = \dfrac{L}{v}$. Platform or bridge: $t = \dfrac{L + P}{v}$.
- Two trains, lengths $L_1$, $L_2$: $t = \dfrac{L_1 + L_2}{v_1 \pm v_2}$ (+ opposite directions, − same direction).
```

**Boats and streams.** A boat with speed $b$ in still water, on a stream flowing at $s$, goes downstream at $b + s$ (the water helps) and upstream at $b - s$ (the water pushes back). Adding and subtracting these two:

$$b = \frac{\text{down} + \text{up}}{2},\qquad s = \frac{\text{down} - \text{up}}{2}$$

```example Train crossing a platform
:::given
A 150 m train at 54 km/h crosses a 300 m platform.
:::find
Time taken.
:::step Speed $54\times\frac5{18}$
15 m/s
:::step Distance $150 + 300$
450 m
:::answer
**30 seconds.**
```

## How the exam asks it

```remember
- Distance = speed × time; km/h × 5/18 = m/s.
- Average speed for equal distances at a and b: 2ab / (a + b).
- Same direction: subtract speeds; opposite: add.
```

**Typical APSC question:** A man goes to a place at 40 km/h and comes back at 60 km/h. His average speed is (A) 50 km/h (B) 48 km/h (C) 45 km/h (D) 52 km/h. Answer: (B)
