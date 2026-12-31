This lesson has four small rooms: numbers, clocks, calendars and areas. Each has a rule that people learn like a mantra and forget in the hall. We will visit each room with Haren, the night watchman of a school, who has a lot of time to wonder *why*.

## Part 1: How to see inside a number without dividing

Haren counts 472 chairs. Can they be put in rows of 9 with nothing left?

He thinks of 472 as notes and coins: 4 notes of 100, 7 of 10 and 2 of 1. From each 100 he makes rows of 9: 99 chairs go, **1 is left**. From each 10: 9 go, **1 is left**. So every note, big or small, leaves exactly **one** chair. How many are left in all? 4 + 7 + 2 = 13. From 13 one more row goes, and 4 are left. Not divisible.

That is why we **add the digits** for 9, and for 3 too. It is not magic. *10, 100 and 1000 are all just one more than a pile of nines.*

**For 4 and 8, look only at the tail.** 100 can be divided by 4 with nothing left. So all the hundreds go away by themselves, and only the last **two** digits matter. For 8 it is 1000 that goes away, so the last **three** digits matter.

**For 11, the digits fight.** 10 is one *less* than 11, but 100 is one *more* than 99. So the digits help and spoil in turn. Give them + and − by turns. For 2541: 1 − 4 + 5 − 2 = **0**. So 11 divides it. (0 or any multiple of 11 is fine.)

**For 6 and 12, use two keys.** 6 = 2 × 3, so check both. 12 = **3 × 4** and not 2 × 6. The two keys must have nothing in common, or you check the same thing twice.

```example Which one can 9 divide?
Which is divisible by 9? (A) 4521 (B) 7326 (C) 8135 (D) 9014
:::given four numbers
:::find the one that 9 divides
:::idea Every note leaves one chair, so add the digits.
:::step 4+5+2+1 = 12, no.
out
:::step 7+3+2+6 = 18, and 9 divides 18.
yes
:::step 8+1+3+5 = 17 and 9+0+1+4 = 14, no.
both out
:::answer **(B) 7326**
:::remember While adding, throw away any 9 or a pair that makes 9. In 7326: 7+2 is 9, 3+6 is 9. Nothing left.
```

## Part 2: Factors, HCF and LCM

**How many numbers divide 72?** Break it into its smallest bricks: $72=2^3\times3^2$. To build a factor, you choose how many 2s to take: 0, 1, 2 or 3, that is **4 ways**. And how many 3s: 0, 1 or 2, **3 ways**. So 4 × 3 = **12** factors. That is why we add one to each power: *taking none is also a choice*.

**HCF and LCM.** Two bells ring every 12 minutes and every 18 minutes. When do they ring together again? The first time common to both, **36**: that is the LCM. Two ropes are 12 m and 18 m, and you want to cut equal pieces, as long as possible, with nothing wasted: **6 m**, the HCF.

- *Meet again, next time together* → **LCM**.
- *Largest piece, biggest tile, cut equally* → **HCF**.

And they are tied together: 6 × 36 = 12 × 18. **HCF × LCM = product of the two numbers.** Because the common part goes once into HCF and once into LCM, exactly as it was in both numbers. So if HCF is 12, LCM is 360 and one number is 60, the other is $\frac{12\times360}{60}$ = **72**.

**Two sums to know.** Adding 1 to 10: pair the ends, 1 + 10, 2 + 9 … five pairs of 11, that is 55. So $\frac{n(n+1)}2$. And the odd numbers 1, 3, 5, 7 make squares: 1, 4, 9, 16. Each new odd number is an L-shaped border around the old square. So the first 20 odd numbers add to $20^2$ = **400**.

## Part 3: Two runners on a round track

At night Haren watches the clock. He sees not two hands but **two runners on a round track** of 360°.

- The **minute hand** is fast: the full round in 60 minutes. That is **6° a minute**.
- The **hour hand** is lazy: from 3 to 4, only 30°, in 60 minutes. That is **½° a minute**.

They run in the same direction. So, as in the speed lesson, *subtract*. The fast one gains **5½°** each minute.

Now any angle can be found. At 3:40 where are they?

```example The angle at 3:40
Find the angle between the hands at 3:40.
:::given 3 hours 40 minutes
:::find the angle
:::idea Find the place of each runner from 12. Then see the gap.
:::step Minute hand: 40 × 6.
240° from 12
:::step Hour hand: at 3 it stood at 90°. In 40 minutes it moved 20° more.
110°
:::step Gap: 240 − 110.
130°
:::answer **130°**
:::remember The common mistake is to keep the hour hand at 3. It is lazy, but it moves.
```

In one line this is $\left|30H-\frac{11}2M\right|$. If it comes out more than 180, take it away from 360. For 7:20: $210-110=$ **100°**.

**How often do they meet?** You would say once an hour, so 24 times a day. But at 12 they are together, and the next meeting is not at 1:00. By then the lazy one has moved on. The fast one must gain a full round, 360° at 5½° a minute, and it takes $65\frac5{11}$ minutes. So in 12 hours they meet only **11** times, and in a day **22**.

They are **opposite** also 11 times in 12 hours. They make a **right angle** twice between two meetings, so 22 times in 12 hours and **44** in a day.

*Between 4 and 5, when are they together?* At 4:00 the lazy one is 120° ahead. To gain 120 at 5½ a minute: $\frac{120}{5.5}=21\frac9{11}$ minutes. So **4:21** and a little.

**In the mirror.** Haren sees the clock in a mirror: it shows 3:40. In a mirror left and right change, so the real time is what is left up to 12: take it from **11:60**. 11:60 − 3:40 = **8:20**.

## Part 4: Why your birthday moves by one day

Haren was on duty on 15 August 2025, a Friday. He looks at 2026: Saturday. Why always one day later?

A year has 365 days. That is 52 full weeks, 364 days, and **one day left**. Full weeks change nothing: after 7 days Friday is Friday again. Only the left-over day pushes. It is called an **odd day**.

- Normal year: 1 odd day → the date moves **one** weekday.
- Leap year: 366 days → **two**, if 29 February comes in between.

**Why do we have leap years?** Because the earth takes about 365 days *and a quarter* to go round the sun. Four quarters make a day, so one day is added every fourth year. **Its limit:** the quarter is really a little less than a quarter. So in 400 years we would add 3 days too many. The repair: a century year is a leap year only if **400** divides it. So **2000 was a leap year, and 1900 was not**. 2100 will not be.

```example A day in the same month
1 January 2026 was a Thursday. What day was 26 January 2026?
:::given 1 January is a Thursday
:::find the weekday of 26 January
:::idea Throw away full weeks. Only the rest pushes the day.
:::step Days from the 1st to the 26th.
25
:::step 25 = 3 weeks (21) and 4 more.
4 odd days
:::step Thursday + 4: Friday, Saturday, Sunday, Monday.
Monday
:::answer **Monday**
:::remember Count the **gap** (26 − 1 = 25), not 26.
```

Months in the same way: 31 days leave **3**, 30 days leave **2**, and February leaves **0** (1 in a leap year). So 1 March and 1 February fall on the same weekday in a normal year.

## Part 5: The photo and the path

The principal gives Haren a sheet of paper and a photo. "Leave a margin all around."

People take away the margin **once**. But look at the sheet: there is a margin on the **left and on the right**. And at the top and at the bottom. So each side loses it **twice**.

```example Margin on every side (APGCL 2023)
A picture is copied onto a sheet 8.5 inches by 10 inches. A margin of 1.5 inch is left all around. What area does the picture cover?
:::given sheet 8.5 × 10, margin 1.5 on all sides
:::find area of the picture
:::idea Two margins cut each side.
:::step Width: 8.5 − 3.
5.5
:::step Height: 10 − 3.
7
:::step 5.5 × 7
38.5
:::answer **38.5 square inches**
:::remember A margin eats from **both** ends. A path outside adds at both ends.
```

**A path outside** a garden is the same story the other way: 40 × 30 with a path of 2 m all around. The big rectangle is 44 × 34 = 1496. The garden is 1200. The path is what is between: **296 m²**.

**Every side grows by 10%.** How much does the area grow? Not 10, and not 20. Length grows by 10 and *then* breadth grows by 10. It is two changes, one after the other: $10+10+\frac{100}{100}$ = **21%**. The small 1% is the new corner piece, which belongs to both.

**From a wire to a circle.** The circumference is 44 cm. With $\pi=\frac{22}7$: $2\pi r=44$ gives $r=7$, and the area is $\pi r^2$ = **154 cm²**. The pair *radius 7: 44 and 154* comes again and again.

## Short summary for the exam

```remember
- 3, 9: digit sum. 4: last two digits. 8: last three. 11: + and − by turns. 6 = 2 and 3. 12 = 3 and 4.
- Factors: add 1 to each power and multiply ($72=2^3\cdot3^2$ → **12**).
- *Meet again* → LCM. *Largest piece* → HCF. HCF × LCM = product.
- 1 to $n$: $\frac{n(n+1)}2$. First $n$ odd numbers: $n^2$.
- Clock: 6° and ½° a minute. Angle $\left|30H-\frac{11}2M\right|$.
- Together 22 times a day, opposite 22, right angle **44**. Every $65\frac5{11}$ min. Mirror: 11:60 − time.
- Odd days: year 1, leap year 2; months 3, 2, 0. Century needs **400**: 1900 no, 2000 yes.
- Margin inside: − 2m on each side. Path outside: + 2w.
- Each side +10% → area **+21%**. Circle with r = 7: 44 and 154.
```

**Typical APSC question:** What is the angle between the hands of a clock at 3:40? (A) 120° (B) 130° (C) 140° (D) 125°. Answer: (B)
