Many equations, such as $x^3 - x - 1 = 0$ or $e^x = 3x$, have no neat formula for their roots. A **numerical method** finds the root step by step, getting closer each time, until it is as accurate as we need. This chapter is short, and GATE usually asks one plain question from it: one step of a method, or how many steps are needed.

## First, find where the root is

```definition
- **Root** of $f(x) = 0$: a number $r$ with $f(r) = 0$. On a graph it is where the curve cuts the $x$-axis.
- **Iteration:** one round of a method. It turns the old guess $x_n$ into a new guess $x_{n+1}$.
- **Absolute error:** $|x_n - r|$, the distance of the guess from the true root.
- **Bracket:** an interval $[a, b]$ that is known to hold a root.
```

```formula
- **Sign-change rule:** if $f$ is **continuous** on $[a, b]$ and $f(a)\cdot f(b) < 0$, then $f(x) = 0$ has **at least one** root between $a$ and $b$.
- Put the other way round: if a continuous $f$ has **no** root in $[a, b]$, it never crosses zero there, so $f(a)$ and $f(b)$ have the same sign and $f(a)\cdot f(b) > 0$.
- $f(a)\cdot f(b) = 0$ means $a$ or $b$ is itself a root.
```

```example Worked example 1: show that a root is there
Show that $x^3 - x - 1 = 0$ has a root between 1 and 2.
:::given $f(x) = x^3 - x - 1$, a polynomial, so continuous
:::find the signs at the ends
:::idea Below the river at one end, above it at the other: a bridge must be between.
:::step $f(1) = 1 - 1 - 1 = -1 < 0$ and $f(2) = 8 - 2 - 1 = 5 > 0$.
The product $f(1)f(2) = -5$ is negative, so the curve must cross zero in between.
:::answer $\ans{\text{a root lies in } (1, 2)}$
:::remember **Signs differ → a root.**
```

```example Worked example 2: a positive product does not prove "no root"
Take $f(x) = x^2 - \tfrac14$ on $[-1, 1]$.
:::given $f(-1) = \tfrac34$ and $f(1) = \tfrac34$
:::find what the product tells us
:::idea Same signs say nothing: it may have crossed twice.
:::step $f(-1)f(1) = \tfrac{9}{16} > 0$, yet $x = -\tfrac12$ and $x = \tfrac12$ are both roots inside.
The curve went below zero and came back, so the two crossings cancelled out in the sign test.
:::answer $\ans{\text{"no root" forces } f(a)f(b) > 0 \text{, but } f(a)f(b) > 0 \text{ does not force "no root"}}$
:::remember **f(a)f(b) > 0 proves nothing.**
```

## The bisection method

Keep cutting the bracket in half, and keep the half where the sign still changes.

```formula
- Start with $f(a)f(b) < 0$. Find the middle $c = \dfrac{a + b}{2}$.
- If $f(a)f(c) < 0$, the root is in $[a, c]$: set $b = c$. Otherwise set $a = c$.
- After $n$ halvings the bracket width is $\dfrac{b - a}{2^n}$, so the error is at most $\dfrac{b - a}{2^n}$.
- **Number of iterations** for accuracy $\varepsilon$: the smallest $n$ with $\dfrac{b - a}{2^n} \le \varepsilon$, that is $n \ge \log_2\dfrac{b - a}{\varepsilon}$.
- Bisection always works once you have a bracket, but it is slow: each step gains only one binary digit.
```

```example Worked example 3: three steps of bisection
Use bisection on $x^3 - x - 1 = 0$ in $[1, 2]$ for three steps.
:::given $f(1) = -1$, $f(2) = 5$
:::find the bracket after three steps
:::idea Always look in the middle and keep the half with the change of sign.
:::step $c = 1.5$: $f(1.5) = 3.375 - 1.5 - 1 = 0.875 > 0$. New bracket $[1, 1.5]$.
$c = 1.25$: $f(1.25) = 1.953 - 1.25 - 1 = -0.297 < 0$. New bracket $[1.25, 1.5]$.
$c = 1.375$: $f(1.375) = 2.600 - 1.375 - 1 = 0.225 > 0$. New bracket $[1.25, 1.375]$.
:::answer $\ans{[1.25,\ 1.375]}$, so the next guess is $1.3125$. (The true root is $1.3247$.)
:::remember **Slow, but sure.**
```

```example Worked example 4: how many steps?
A root lies in $[0, 1]$. How many bisection steps make sure the error is at most $0.01$? And for a root in $[1, 2]$ with error at most $0.001$?
:::given width $1$ in both cases
:::find the smallest $n$
:::idea Each step halves the doubt.
:::step First case: $\dfrac{1}{2^n} \le 0.01$, so $2^n \ge 100$. $2^6 = 64$ is too small and $2^7 = 128$ is enough.
Second case: $2^n \ge 1000$. $2^9 = 512$ is too small and $2^{10} = 1024$ is enough.
:::answer $\ans{7 \text{ steps and } 10 \text{ steps}}$
:::remember **(b − a)/2ⁿ ≤ error.**
```

## The false position (regula falsi) method

```formula
- Join $(a, f(a))$ and $(b, f(b))$ by a straight line and take where it cuts the $x$-axis:
- $c = \dfrac{a\,f(b) - b\,f(a)}{f(b) - f(a)}$.
- Then keep the half where the sign changes, as in bisection. It is usually faster than bisection.
```

```example Worked example 5: one step of false position
Do one step of false position for $x^3 - x - 1 = 0$ in $[1, 2]$.
:::given $f(1) = -1$, $f(2) = 5$
:::find $c$
:::idea In place of the middle take where the straight line crosses.
:::step $c = \dfrac{1 \cdot 5 - 2 \cdot (-1)}{5 - (-1)} = \dfrac{7}{6}$.
:::answer $\ans{c \approx 1.1667}$. Since $f(1.1667) = -0.579 < 0$, the new bracket is $[1.1667, 2]$.
:::remember **c = (a f(b) − b f(a))/(f(b) − f(a)).**
```

```remember
- First check that $f$ is continuous and that $f(a)f(b) < 0$. Only then does a root have to be inside.
- Bisection error after $n$ steps $\le \dfrac{b - a}{2^n}$. Learn $2^{10} = 1024 \approx 1000$.
- Each bisection step halves the error; it never fails, but it is slow.
```

```watchout
- No root in $[a, b]$ gives $f(a)f(b) > 0$, not $< 0$. The sign change is the sign of a root.
- $f(a)f(b) > 0$ can still hide two (or any even number of) roots.
- When you count steps, round **up**: $n \ge 9.97$ means $n = 10$, not 9.
- The sign rule needs continuity: $f(x) = 1/x$ on $[-1, 1]$ changes sign but has no root.
```

## Exercise 7A

1. Show that $x^3 - 4x + 1 = 0$ has a root between 0 and 1.
2. Between which two whole numbers does the positive root of $x^2 - 7 = 0$ lie?
3. $f$ is continuous, $f(2) = 3$ and $f(5) = -4$. What can you say about a root in $(2, 5)$?
4. A continuous $f$ has no root in $[0, 3]$ and $f(0) = -2$. What is the sign of $f(3)$?
5. Do two steps of bisection on $x^2 - 3 = 0$ in $[1, 2]$. Give the final bracket.
6. How many bisection steps are needed to get a root in $[2, 3]$ with error at most $0.01$?
7. How many steps for a bracket of width 4 and error at most $0.001$?
8. Do one step of false position for $x^2 - 3 = 0$ in $[1, 2]$.

**Answers:** 1. $f(0) = 1 > 0$, $f(1) = -2 < 0$ 2. 2 and 3 3. at least one root lies in $(2, 5)$ 4. negative 5. $[1.5, 2]$ then $[1.5, 1.75]$ 6. 7 7. 12 ($2^{12} = 4096 \ge 4000$) 8. $c = \tfrac{1 \cdot 1 - 2 \cdot (-2)}{1 - (-2)} = \tfrac53 \approx 1.667$
