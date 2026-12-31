Speed questions look like twenty different types: trains, boats, races, a monkey on a pole. They are one idea wearing twenty shirts. In this lesson we follow Dhruba, who delivers parcels on a scooter, and each day gives him one new problem that yesterday's idea could not solve.

## Part 1: What does "40 km/h" really say?

It says: *in one hour, 40 km go by.* That is all. So in 3 hours, 40 + 40 + 40. From this one picture you get

$$\text{distance} = \text{speed}\times\text{time}$$

You don't need to learn the other two forms. If 120 km went by at 40 in every hour, you ask how many forties are in 120. That is time. If 120 km went by in 3 hours, you share it among 3 hours. That is speed.

**First trouble: units.** Dhruba's speed is in km/h, but the length of a train is in metres. They cannot talk to each other. So bring both to one language. One km is 1000 m, one hour is 3600 s, so

$$1\ \text{km/h} = \frac{1000}{3600} = \frac{5}{18}\ \text{m/s}$$

*Which way round?* A car at 36 km/h moves 10 m each second. **The number in m/s is always smaller.** So going to m/s, multiply by the small fraction $\frac5{18}$. Coming back, multiply by $\frac{18}5$. Keep **36 ↔ 10** and **72 ↔ 20** in your head as a check.

Minutes too: 40 min is $\frac{40}{60}=\frac23$ hour.

```example Letters in place of numbers (AEGCL 2023)
In A hours and B minutes a man travels C miles. Find his speed in miles per hour.
:::given A hours, B minutes, C miles
:::find miles in one hour
:::idea Letters frighten us, but the job is the same. The answer must be *per hour*, so first turn the whole time into hours.
:::step B minutes in hours.
$\dfrac{B}{60}$
:::step Total time.
$A + \dfrac{B}{60} = \dfrac{60A + B}{60}$ hours
:::step Speed = distance ÷ time. Dividing by a fraction turns it over.
$\dfrac{60C}{60A + B}$
:::answer $\dfrac{60C}{60A + B}$
:::remember If letters confuse you, put easy numbers: A = 1, B = 30, C = 45 must give 30.
```

## Part 2: Half the journey is gone. What now?

> Dhruba must reach a town 500 km away in 10 hours. He drives the first 3 hours at 60. Then the road is bad, and he does the next 200 km at 50. He stops for petrol and thinks: how fast must I go now?

He does not think about the past speeds any more. He asks two things only: **how much road is left, and how much time is left?**

```example Two things left (APGCL 2023)
500 km in 10 hours. First 3 hours at 60 km/h, next 200 km at 50 km/h. What speed is needed for the rest?
:::given total 500 km in 10 h; two parts already done
:::find speed for the last part
:::idea Speed for the rest = road left ÷ time left.
:::step First part: 3 hours at 60.
180 km gone, 3 h gone
:::step Second part: 200 km at 50.
200 km gone, 4 h gone
:::step Left: 500 − 380 and 10 − 7.
120 km, 3 h
:::step 120 ÷ 3
40 km/h
:::answer **40 km/h**
:::remember Make two small columns, *km* and *hours*. Fill each part. Then subtract from the total.
```

AEGCL asked the same thing in 2023 with a cyclist: 30 miles at 15 mph takes 2 hours, the full trip is $2\frac12$ hours, so only half an hour is left for 30 miles, and the speed must be **60 mph**.

## Part 3: The average that is not the middle

Dhruba goes to a village at 40 km/h and comes back at 60. What is his average speed? Everyone says 50. **It is not 50.**

Why? Because he spent **more time** being slow. Say the village is 120 km away. Going takes 3 hours, coming takes 2 hours. So for 3 hours out of 5 he was slow. The average is pulled towards 40.

$$\frac{\text{total distance}}{\text{total time}} = \frac{240}{5} = 48$$

That is the only true meaning of average speed: **total road ÷ total time**. For two equal distances at speeds $a$ and $b$, do the same with letters, with distance $d$ each way:

$$\frac{2d}{\frac da + \frac db} = \frac{2ab}{a+b}$$

Check: $\frac{2\times40\times60}{100}=48$.

*When is the plain middle correct?* When the **times** are equal: one hour at 40 and one hour at 60.

> Short check in the hall: the answer must be a little **below** the middle, towards the slower speed.

## Part 4: Slower car, longer time

One day the engine is weak and the scooter runs at only $\frac57$ of its usual speed. How much longer will the same road take?

Think of a queue. If the counter works at half speed, the queue takes double the time. Half becomes double, one-third becomes three times. So $\frac57$ becomes $\frac75$. **For the same road, time turns the fraction upside down.**

```example A sick car (APGCL 2023)
Running at 5/7 of its real speed, a car covers 42 km in 1 h 40 min 48 s. Find the real speed.
:::given 42 km; time 1 h 40 min 48 s; running at 5/7
:::find the usual speed
:::idea Find today's speed first. Then the usual speed is bigger, so turn 5/7 over.
:::step Seconds to minutes: 48 s is 0.8 min, so 40.8 min. In hours: 40.8 ÷ 60 = 0.68.
1.68 h
:::step Today's speed: 42 ÷ 1.68
25 km/h
:::step 25 is five parts out of seven. One part is 5, seven parts are 35.
35 km/h
:::answer **35 km/h**
:::remember "5/7 is 25" → one part is 5 → full is 35. No formula needed.
```

The same idea solves AEGCL 2023: a car takes 50 minutes at 48 km/h. To do it in 40 minutes, the time becomes $\frac45$, so the speed becomes $\frac54$ of 48, that is **60 km/h**.

## Part 5: Always late, but by different amounts

> At 30 km/h Rohan reaches his bank 20 minutes late. Next day, at 45 km/h, he is still 8 minutes late.

We don't know the right time. It does not matter! Both days have the **same** right time, so look only at the **difference** between the two trips: 20 − 8 = **12 minutes**. The faster trip saved 12 minutes.

```example How far is the bank? (APGCL 2023)
30 km/h: 20 min late. 45 km/h: 8 min late. Find the distance.
:::given two speeds and two late times
:::find the distance
:::idea Take a road that both speeds divide easily, see how much time is saved on it, and then scale.
:::step Take 90 km. At 30 it needs 3 h, at 45 it needs 2 h.
saved 1 h = 60 min
:::step But the real saving is 12 min, which is one-fifth of 60.
so the road is one-fifth of 90
:::step 90 ÷ 5
18 km
:::answer **18 km**
:::remember **Late and late: subtract.** One day late and one day *early*: add the two, because the right time is in between.
```

## Part 6: Two things moving

Until now only Dhruba moved. Now a friend comes from the other side.

**Face to face.** You walk at 4 and your friend walks at 5 towards you. Each hour the gap becomes smaller by 4 *and* by 5. So the gap closes at **9**. It is the same if you walk **away** from each other: the gap grows at 9.

**Same direction.** A thief runs at 5 and a policeman at 8. The policeman comes nearer by 8 but the thief takes back 5. The gap closes at only **3**.

That is all of *relative speed*: **opposite, add; same direction, subtract.**

![Relative speed: subtract for the same direction, add for opposite directions](fig:gs4-relspeed)

In AEGCL 2023 two trains leave the same station in opposite directions at 30 and 50 mph. The gap grows at 80 in an hour, so 240 miles take **3 hours**.

**How far does a train go to "pass" something?** Sit at the window of the *last* coach. You have passed the pole when *you* pass it. So the train must move its whole length.

- A **pole** or a man: the train moves its own **length L**.
- A **platform** or bridge: the last coach must leave the far end, so **L + P**.
- **Another train**: both lengths, **L₁ + L₂**, at the relative speed.

```example The last coach
A 150 m train at 54 km/h crosses a 300 m platform. How long does it take?
:::given length 150 m, platform 300 m, speed 54 km/h
:::find the time in seconds
:::idea Stand in the last coach. How much road must it cover until it leaves the platform?
:::step Metres need m/s: 54 × 5/18
15 m/s
:::step Road: 150 + 300
450 m
:::step 450 ÷ 15
30 s
:::answer **30 seconds**
:::remember First ask *how many metres*, and only then divide.
```

**The river does the same.** A boat goes 12 in still water. The stream runs at 4. Going down, the water helps: 12 + 4 = 16. Going up, it pushes back: 12 − 4 = 8. If a question gives 16 and 8, the boat is in the middle: $\frac{16+8}2=12$. The stream is half of the gap: $\frac{16-8}2=4$.

## Part 7: They met. Who reaches first?

> A starts from Jammu and B from Delhi at the same time, towards each other. After they meet, A walks 361 hours more and B 289 hours more. Who is faster?

Think before any formula. After meeting, A walks the piece that B has already done, and B walks A's piece. The faster one did a bigger piece before, so he has a *smaller* piece left, *and* he is faster on it. Both effects help him. So the difference in time comes **twice**, once from the road and once from the speed. That is why the times are like the **square** of the speeds. To come back to speeds we take the **square root**:

$$\frac{v_A}{v_B}=\sqrt{\frac{t_B}{t_A}}$$

```example After they meet (APGCL 2023)
After meeting, A takes 361 h and B takes 289 h. Find the ratio of speed of A to B.
:::given $t_A = 361$, $t_B = 289$
:::find $v_A : v_B$
:::idea The one who takes less time is faster. So B must have the bigger number. Then take square roots.
:::step Square roots: 361 = 19², 289 = 17².
19 and 17
:::step B took less time, so B gets 19 and A gets 17.
cross over
:::answer **17 : 19**
:::remember Take roots, then **cross**. The option 19 : 17 is always there as a trap.
```

## Part 8: The race and the pole

**A race.** When the winner touches the rope, the clock stops for everybody. All ran for the **same time**. So distances are like speeds.

```example Where is Q? (APGCL 2023)
A 4500 m race. P is twice as fast as Q, and R is 1/3 as fast as Q. R needs 45 minutes. When P finishes, how far is Q from the end?
:::given P = 2 × Q; R = Q ÷ 3; R's time is 45 min
:::find the road left for Q when P finishes
:::idea In the same time, somebody with half the speed covers half the road.
:::step Q is half as fast as P. P has done 4500, so Q has done half.
2250 m
:::step Left for Q: 4500 − 2250
2250 m
:::answer **2250 m**
:::remember R and the 45 minutes were not needed at all. Extra data is a common trick, so ask first what you really need.
```

**The monkey.** A pole is 12 m. In one minute the monkey climbs 1 m, in the next minute it slips ½ m. People say: ½ m in every 2 minutes, so 12 m needs 48 minutes. Wrong, and here is why. **When it touches the top, it does not slip any more.** So the last climb is different.

```example The last climb (AEGCL 2023)
12 m pole; up 1 m in one minute, down ½ m in the next. In how many minutes does it reach the top?
:::given climb 1 m, slip ½ m, in turns
:::find the minute when it first touches 12 m
:::idea Leave the last climb aside. First bring the monkey to the place from where one climb is enough.
:::step One climb is 1 m, so it must first be at 12 − 1.
11 m
:::step Gain is ½ m in 2 minutes. For 11 m it needs 22 such pairs.
44 min
:::step Now one last climb.
1 min
:::answer **45 minutes**
:::remember **Top minus one climb first, then add the last climb.** The same works for a frog in a well.
```

## Short summary for the exam

```remember
- Distance = speed × time. km/h → m/s: × 5/18 (**36 is 10, 72 is 20**).
- For the rest of a journey: **road left ÷ time left**.
- Average speed = total road ÷ total time. Equal distances: $\frac{2ab}{a+b}$, a little below the middle.
- Same road: speed $\frac57$ → time $\frac75$.
- Late and late: subtract the times. Late and early: add.
- Opposite directions: add speeds. Same direction: subtract.
- Train: pole → L. Platform → L + P. Another train → L₁ + L₂.
- Boat: half the sum of down and up. Stream: half the difference.
- After meeting: $\frac{v_A}{v_B}=\sqrt{\frac{t_B}{t_A}}$. Roots, then cross.
- Climb and slip: keep the last climb aside.
```

**Typical APSC question:** A man goes to a place at 40 km/h and comes back at 60 km/h. His average speed is (A) 50 km/h (B) 48 km/h (C) 45 km/h (D) 52 km/h. Answer: (B)
