These are the "small facts" questions: divisibility, remainders, the angle between clock hands, the day of the week on a date, and areas with margins or paths. Each has one rule, and each rule comes from a short piece of reasoning shown here.

## Divisibility rules (and why they work)

Any number can be written from its digits. For example $472 = 4\times100 + 7\times10 + 2$.

- **By 3 and 9:** $10 = 9 + 1$, $100 = 99 + 1$, so every power of 10 leaves remainder 1 when divided by 9 (or 3). So $472$ leaves the same remainder as $4 + 7 + 2 = 13$. A number is divisible by 3 or 9 when its **digit sum** is.
- **By 2, 4, 8:** $1000$ is divisible by 8, and $100$ by 4. So only the last three digits (for 8) or last two digits (for 4) matter.
- **By 11:** $10 = 11 - 1$, so the powers of 10 leave remainders $+1, -1, +1, -1, \ldots$ when divided by 11. Take the digits from the right with alternate signs: the number is divisible by 11 when that alternating sum is 0 or a multiple of 11 (e.g. 2541: $1 - 4 + 5 - 2 = 0$ → divisible).
- **By 6:** by 2 and by 3. **By 12:** by 3 and by 4 (two numbers with no common factor).

```remember
- Digit sum → 3, 9. Last 2 digits → 4. Last 3 digits → 8. Alternating sum → 11.
- Number of factors of $N = p^a q^b r^c$: $(a + 1)(b + 1)(c + 1)$. E.g. $72 = 2^3\cdot3^2$ has $4\times3 = 12$ factors.
- HCF × LCM of two numbers = product of the numbers.
- Sum of the first $n$ natural numbers $= \frac{n(n + 1)}2$; of the first $n$ odd numbers $= n^2$.
```

**HCF × LCM = product.** Write $a = hx$ and $b = hy$ where $h$ is the HCF and $x$, $y$ share no factor. Then LCM $= hxy$, and HCF × LCM $= h\cdot hxy = (hx)(hy) = ab$.

## Clocks

The minute hand goes round (360°) in 60 minutes: **6° per minute**. The hour hand goes 30° in 60 minutes: **½° per minute**. So the minute hand gains $6 - \frac12 = 5\frac12$° on the hour hand every minute.

At $H$ o'clock the hour hand is at $30H$ degrees; after $M$ more minutes it is at $30H + \frac M2$. The minute hand is at $6M$. The angle between them is

$$\theta = \left|30H - \frac{11}{2}M\right|\ \text{degrees}$$

(if this is more than 180°, the smaller angle is $360° - \theta$).

```example Angle at 3:40
:::given
Time 3:40.
:::find
Angle between the hands.
:::step $\left|30\times3 - \frac{11}{2}\times40\right| = |90 - 220|$
130°
:::answer
**130°.**
```

```remember
- The hands overlap **11 times** in 12 hours (22 times a day), every $65\frac5{11}$ minutes, not every 60 minutes.
- They are at right angles 22 times in 12 hours (44 times a day) and in a straight line (opposite) 11 times in 12 hours.
- Mirror image of a clock time: subtract it from 11:60 (e.g. 3:40 → 8:20).
```

## Calendars: odd days

A week has 7 days, so only the **remainder** of days after whole weeks changes the weekday. These leftover days are called **odd days**.

- A normal year has 365 days $= 52$ weeks $+ 1$ day → **1 odd day**.
- A leap year has 366 days → **2 odd days**.
- A year is a leap year if it is divisible by 4; a century year (1900, 2000) only if divisible by **400**. So 2000 was a leap year and 1900 was not.

So the same date moves forward by **1 weekday** in a year after a normal year, and by **2** across a 29 February.

```example A date next year
:::given
15 August 2025 was a Friday.
:::find
The weekday of 15 August 2026.
:::step Days between them: 365 (no 29 February in between)
1 odd day
:::answer
**Saturday.**
```

```remember
Months' odd days: 31-day month → 3, 30-day month → 2, February → 0 (or 1 in a leap year).
```

## Areas and perimeters

```formula
- Rectangle $L\times W$; square $a^2$; triangle $\frac12 bh$; circle $\pi r^2$ (circumference $2\pi r$).
- Margin $m$ all round inside a sheet $L\times W$: picture $(L - 2m)(W - 2m)$.
- Path of width $w$ **outside** a field $L\times W$: path area $= (L + 2w)(W + 2w) - LW$.
- If every side grows by $x\%$, area grows by $2x + \frac{x^2}{100}$ % (it is two successive $x\%$ changes).
```

**Why the margin is subtracted twice:** the margin is on both the left and the right (and both the top and the bottom), so each side loses $2m$.

```example Picture with margins
:::given
Sheet 8.5 in × 10 in; 1.5 in margin all around.
:::find
Picture area.
:::step Width $8.5 - 2\times1.5$
5.5 in
:::step Height $10 - 2\times1.5$
7 in
:::step Area $5.5\times7$
38.5 sq in
:::answer
**38.5 square inches** (APGCL 2023, Q46).
```

## How the exam asks it

```remember
- Divisibility: digit sum (3, 9), last two digits (4), alternating sum (11).
- Clock angle $|30H - 5.5M|$; hands meet every $65\frac5{11}$ min.
- Odd days: normal year 1, leap year 2; 1900 not leap, 2000 leap.
- Margin inside: subtract $2m$ from each side; path outside: add $2w$.
```

**Typical APSC question:** What is the angle between the hands of a clock at 3:40? (A) 120° (B) 130° (C) 140° (D) 125°. Answer: (B)
