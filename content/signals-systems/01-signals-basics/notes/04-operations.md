## Two kinds of operations

We can change a signal in two ways:

- change its **values** (the vertical axis): multiply by a number, add a constant, add or multiply two signals;
- change its **time** (the horizontal axis): shift it, reverse it, squeeze or stretch it.

Think of a song played on a music app. Turning the volume up changes the **values** (every sound gets louder) but the song still plays at the same times. Pressing "play 3 seconds later", "play backwards" or "play at double speed" changes the **time**. The first kind is easy. The second kind causes most mistakes in exams, so we go slowly and **reason** every rule instead of memorising it.

Throughout this lesson we use a pulse that is easy to follow: it jumps up to 1 at $t = 0$ and falls in a straight line to 0 at $t = 2$. Because its two ends look different (a sharp jump and a slow fall), you can always see which way round it is.

## Operations on the values

```definition
- **Amplitude scaling:** $y(t) = A\,x(t)$. Every value is multiplied by $A$. ($A = -1$ turns the graph upside down.)
- **Adding a constant:** $y(t) = x(t) + c$ lifts the graph by $c$.
- **Addition** of two signals: $y(t) = x_1(t) + x_2(t)$, added point by point.
- **Multiplication** of two signals: $y(t) = x_1(t)\,x_2(t)$, multiplied point by point. Multiplying by $u(t)$ switches a signal on at $t = 0$.
```

![The pulse x(t), then 2x(t) (twice as tall), −x(t) (upside down) and x(t) + 0.5 (lifted by 0.5). The jump stays at t = 0 and the end stays at t = 2 in every panel](fig:sg1-value-ops)

Notice in the picture that the **times** never move: the jump is at 0 and the end is at 2 in all four panels. A value operation only works on the number $x(t)$ **after** it has been found; it never touches the $t$ inside the bracket. That is the clue to tell the two kinds apart: if the change is **outside** the bracket of $x(\ )$, it is a value operation; if it is **inside**, it is a time operation.

```example Reading values after a value operation
The pulse above has $x(0.5) = 0.75$ and $x(3) = 0$. Find $y(0.5)$ and $y(3)$ for $y(t) = 3 - 2x(t)$.
:::given $x(0.5) = 0.75$, $x(3) = 0$
:::find $y(0.5)$, $y(3)$
:::idea Work outside the bracket moves values up and down, never in time.
:::step At $t = 0.5$. $\fx{y = 3 - 2x}$
$y(0.5) = 3 - 2 \times 0.75 = 3 - 1.5 = 1.5$
:::step At $t = 3$.
$y(3) = 3 - 2 \times 0 = 3$
:::answer $\ans{y(0.5) = 1.5,\ y(3) = 3}$
The graph of $y$ is $x$ flipped, doubled and lifted by 3; its corners are still at $t = 0$ and $t = 2$ ✓.
:::more **Two kinds of changes:** those **outside** x(…) work on the height, those **inside** on the time. Never mix them.

**Wrong turns**
- "3 − 2x" read as a time shift by 3.
- Where x is zero, y is **3**, not 0: also far away from the pulse: so y never ends: x had finite energy, y has not!

**Order for heights:** first multiply (−2), then add (3): like in normal algebra.

**Backwards:** given y, find x: $x = \dfrac{3 - y}{2}$: y = 1.5: 0.75 ✓.

**An op-amp does just this:** inverting amplifier with gain −2 and an offset of 3 V.

**Is this system linear?** No: because of the added 3: input 0 gives output 3. The straight line does not pass the origin: the same trap as with v = 5i + 2.
:::remember **Outside: height. Inside: time.**
```

## Time shift

```definition
$y(t) = x(t - t_0)$ is $x(t)$ **shifted** by $t_0$ seconds.
- $t_0 > 0$: the graph moves **right**: a **delay**. Whatever $x$ did at time 0, $y$ does at time $t_0$.
- $t_0 < 0$: the graph moves **left**: an **advance**.
```

**Why a minus sign means "later".** Take $y(t) = x(t - 3)$ and ask what $y$ does at a few times:

| time $t$ | 0 | 3 | 4 | 5 |
|---|---|---|---|---|
| $y(t) = x(t - 3)$ | $x(-3)$ | $x(0)$ | $x(1)$ | $x(2)$ |

At $t = 3$, $y$ shows what $x$ showed at time 0. At $t = 4$, it shows what $x$ showed at time 1. Every value of $x$ turns up in $y$ **3 seconds later**. Like an echo: you hear the shout 3 s after it was made. So the whole graph slides **right** by 3.

![The dashed pulse x(t) and the solid pulse x(t − 3): the jump that x makes at t = 0 appears at t = 3, and the point at t = 1 appears at t = 4; every point moves 3 s to the right](fig:sg1-shift-why)

**The safe way to think:** ask "when does $y$ do what $x$ did at $t = 0$?" Set the bracket equal to 0: $t - t_0 = 0$ gives $t = t_0$. So $x(t - 3)$ does at $t = 3$ what $x$ did at $t = 0$: a delay of 3 s.

```watchout
The minus sign fools people: $x(t - 3)$ moves **right** (later), $x(t + 3)$ moves **left** (earlier).
```

## Time reversal

```definition
$y(t) = x(-t)$ is the mirror image of $x(t)$ about the vertical axis. What $x$ did at $t = 2$, $y$ does at $t = -2$.
```

**Why.** At $t = -2$ we get $y(-2) = x(-(-2)) = x(2)$. At $t = -1$ we get $x(1)$. Each value of $x$ at time $t_x$ appears in $y$ at time $-t_x$, so the graph is flipped left-to-right about $t = 0$. Like playing a recording backwards: the end of the song comes first. In our pulse, the sharp jump (at 0) stays at 0, but the slow fall now happens on the **left**, from $-2$ up to 0.

## Time scaling

```definition
$y(t) = x(at)$ with $a > 0$:
- $a > 1$: the signal is **compressed** (squeezed) towards $t = 0$; it happens faster. $x(2t)$ at $t = 1$ has the value $x(2)$.
- $0 < a < 1$: the signal is **expanded** (stretched); it happens slower. $x(t/2)$ at $t = 4$ has the value $x(2)$.
- A point of $x$ at time $t_x$ moves to time $t_x/a$.
```

**Why "times 2" means "faster".** In $y(t) = x(2t)$, at $t = 1$ the bracket is already 2, so $y$ shows at 1 s what $x$ showed at 2 s. $y$ gets everywhere **twice as early**: it is $x$ played at double speed. In general, $y$ shows $x$'s value from time $t_x$ when the bracket equals $t_x$: $at = t_x$, so $t = t_x/a$. With $a = 2$ every time is halved (compressed); with $a = \tfrac12$ every time is doubled (stretched). Notice that the point at $t = 0$ stays at $0/a = 0$: scaling squeezes or stretches **about the origin**.

![A pulse x(t) on 0 to 2 s, and the same pulse delayed x(t − 1), reversed x(−t) and compressed x(2t)](fig:sg1-operations)

```example Range after a squeeze
A signal $x(t)$ is non-zero only for $0 < t < 9$. Where is $x(3t)$ non-zero? And $x(t/3)$?
:::given $x$ on $(0, 9)$
:::find the ranges of $x(3t)$ and $x(t/3)$
:::idea Three times inside: the film runs three times faster.
:::step $x(3t)$: a point at $t_x$ moves to $t_x/3$. $\fx{t = t_x/a}$
$0 \to 0/3 = 0$
$9 \to 9/3 = 3$
:::step $x(t/3)$: here $a = 1/3$, so $t_x$ moves to $t_x \div (1/3) = 3t_x$.
$0 \to 0$
$9 \to 27$
:::answer $\ans{x(3t): 0 < t < 3;\ \ x(t/3): 0 < t < 27}$
Sense check: "times 3 inside" plays 3 times faster, so it lasts a third as long; "divided by 3" plays 3 times slower ✓.
:::more **A film of 9 minutes:** with triple speed it is over after 3. At a third of the speed it lasts 27.

**Wrong turns**
- x(3t) → 27: the most common mistake of this chapter: larger number inside = **shorter**.

**Test with a point:** at t = 3 the bracket of x(3t) is 9: the end ✓. If you are unsure, always test one point.

**What about the height?** Unchanged. Area: one third. Energy: one third.

**In frequency:** faster film: higher voices: the spectrum is stretched by 3. "Short in time, wide in frequency": this law decides how fast data can be sent.

**For sequences:** x[3n] throws away two of three samples: they are lost for ever. x(3t) loses nothing.
:::remember **x(at): divide the times by a.**
```

## Shift and scale together: $x(at + b)$

Here people get it wrong most often, because the order matters. Let us find **where each point of $x$ goes**, which never fails.

$y(t) = x(at + b)$ shows the value that $x$ had at time $t_x$ exactly when the bracket equals $t_x$:

$$at + b = t_x \quad\Rightarrow\quad at = t_x - b \quad\Rightarrow\quad t = \frac{t_x - b}{a}$$

Read the last step as two moves: first **subtract $b$** (a shift), then **divide by $a$** (a scale). That is the reason the safe order is "shift first, then scale".

![Top row: x(t) on 0 to 4; shift first, v(t) = x(t − 2) on 2 to 6; then squeeze by 2, y(t) = v(2t) = x(2t − 2) on 1 to 3. Bottom row (wrong): squeeze first, x(2t) on 0 to 2, then move 2 right, on 2 to 4, which is really x(2t − 4)](fig:sg1-shift-scale-steps)

**Why "scale first, then shift by $b$" goes wrong.** After squeezing, $v(t) = x(2t)$. Shifting $v$ by 2 means replacing **every** $t$ in $v$ by $t - 2$: $v(t - 2) = x(2(t - 2)) = x(2t - 4)$. The 2 inside got multiplied by the scale too. To reach $x(2t - 2)$ from $x(2t)$ you must shift by only $b/a = 1$: write the bracket as $2(t - 1)$ and the shift is 1.

```remember
**Method 1: move the key points (best for MCQs).** A point of $x$ at time $t_x$ appears in $y(t) = x(at + b)$ at the time $t$ where the bracket equals $t_x$:
$$at + b = t_x \quad \Rightarrow \quad t = \frac{t_x - b}{a}$$
Do this for the start, the end and every corner of $x$.

**Method 2: shift first, then scale.** Write $v(t) = x(t + b)$ (shift by $-b$), then $y(t) = v(at)$ (scale). Never scale first unless you write the bracket as $a(t + b/a)$.
```

```example Worked example 1: which formula gives the shifted pulse
$f(t)$ is a pulse of height 1 from $t = 0$ to $t = 1$. $g(t)$ is a pulse of height 1 from $t = 3$ to $t = 5$. Which is right: $g(t) = f(2t - 3)$ or $g(t) = f\!\left(\dfrac{t}{2} - \dfrac{3}{2}\right)$?
:::given $f$ is 1 for $0 < t < 1$; $g$ is 1 for $3 < t < 5$
:::find the correct formula
:::idea Look first at the width, then at the start.
:::step Width: $g$ is 2 s wide and $f$ is 1 s wide, so $g$ is $f$ **stretched** by 2. Stretching needs $a = 1/2$, so the bracket must start with $t/2$.
$f(2t - 3)$ would squeeze, not stretch: reject
:::step Try $f\!\left(\tfrac{t}{2} - \tfrac{3}{2}\right)$: find when the bracket is 0 (start of $f$). $\fx{at + b = t_x}$
$\tfrac{t}{2} - \tfrac{3}{2} = 0$
$t = 3$ ✓ (start of $g$)
:::step When the bracket is 1 (end of $f$).
$\tfrac{t}{2} - \tfrac{3}{2} = 1$
$\tfrac{t}{2} = 2.5$
$t = 5$ ✓ (end of $g$)
:::answer $\ans{g(t) = f\!\left(\tfrac{t}{2} - \tfrac{3}{2}\right)}$
**Trap:** $f\!\left(\tfrac{t}{2} - 3\right)$ is also stretched, but its bracket is 0 at $t = 6$, so it is on from 6 to 8.
:::more **Set the bracket to the two ends** of the old pulse. This one method solves all such questions; no rules about "first shift or first scale" are needed.

**Wrong turns**
- f(2t − 3): on for 1.5 < t < 2: half a second long ✗.
- "3 later, so −3": the shift is written **after** the stretch: $\dfrac{t - 3}{2} = \dfrac t2 - \dfrac32$ ✓: factor out and it is plain.

**General form:** $f\left(\dfrac{t - t_1}{T}\right)$: starts at $t_1$, T times as long. Write it like this from the beginning: $t_1 = 3$, T = 2.

**With options in an exam:** put in t = 3 and t = 5: the right one must give 0 and 1. No other work.

**A third version:** turned round: $f\left(\dfrac{5 - t}{2}\right)$: for a symmetric pulse it is the same.
:::remember **Set the bracket to start and end.**
```

![f(t), a unit pulse on 0 to 1, and g(t), a unit pulse on 3 to 5](fig:q-gate2010-50)

```example Stretch and shift: where does the signal live?
$x(t)$ is non-zero only for $-2 < t < 6$. Where is $y(t) = x\!\left(\dfrac{t}{2} + 1\right)$ non-zero?
:::given $x$ on $(-2, 6)$; $a = \tfrac12$, $b = 1$
:::find the range of $y$
:::idea For each end solve "bracket = old time".
:::step Start point $t_x = -2$. $\fx{t = (t_x - b)/a}$
$t = (-2 - 1)/\tfrac12$
$= -3 \times 2 = -6$
:::step End point $t_x = 6$.
$t = (6 - 1)/\tfrac12$
$= 5 \times 2 = 10$
:::answer $\ans{-6 < t < 10}$
Sense check: $x$ lasts 8 s; stretched by 2 it should last 16 s, and $10 - (-6) = 16$ ✓.
:::more **Length first, place second:** length 8 × 2 = 16. Then find one end: −6; the other is 16 later: 10 ✓.

**Wrong turns**
- Shift by 1 only: −5 to 11: the old "+1" is stretched too: in real time the shift is $\dfrac{b}{a} = 2$ to the left: −4 → −6 ✓.
- Shift to the right because of the +.

**Order of work with words:** x(t) → shift left by 1 (−3 to 5) → stretch by 2 (−6 to 10) ✓. Or stretch first (−4 to 12), then shift left by **2** ✓. Both are right if the shift fits to the order. This is where most mistakes happen.

**The zero point:** the bracket is 0 at t = −2: there is the old x(0).
:::remember **t = (t_x − b)/a.** Check the length.
```

### Reversal with a shift: $x(b - t)$

A negative $a$ also reverses. In $x(3 - t)$ we have $a = -1$, $b = 3$, so a point at $t_x$ goes to $t = (t_x - 3)/(-1) = 3 - t_x$. Doing it in two moves: first **advance by 3**, $v(t) = x(t + 3)$; then **reverse**, $v(-t) = x(-t + 3) = x(3 - t)$ ✓.

![x(t) on −1 to 2; advanced by 3, x(t + 3) on −4 to −1; reversed, x(3 − t) on 1 to 4](fig:sg1-reverse-shift)

```example Range of a reversed and shifted signal
$x(t)$ is non-zero only for $-1 < t < 2$. Where is $x(3 - t)$ non-zero?
:::given $x$ on $(-1, 2)$; $y(t) = x(3 - t)$
:::find the range of $y$
:::idea With a minus in front of t the start becomes the end.
:::step Point $t_x = -1$. $\fx{t = 3 - t_x}$
$t = 3 - (-1) = 4$
:::step Point $t_x = 2$.
$t = 3 - 2 = 1$
:::answer $\ans{1 < t < 4}$
The start of $x$ became the **end** of $y$ (4) and the end became the start (1): that is the reversal. The jump at $t_x = -1$ now sits at $t = 4$, as in the picture ✓.
:::more **Turned and pushed:** in convolution exactly this signal appears: $x(t - \tau)$ as a function of τ. So practise it now.

**Wrong turns**
- $-4$ to $-1$: only shifted, x(t + 3): the turning is forgotten.
- $-5$ to $-2$: turned, but then shifted the wrong way.
- Writing 4 < t < 1: after turning, order the ends again.

**In two steps:** turn: −2 to 1. Then shift right by 3: 1 to 4 ✓. (x(−(t − 3)): factor out the minus: the shift is **to the right**.)

**Where is the old x(0)?** At t = 3.

**A mirror picture:** x(3 − t) is x mirrored at the line t = 1.5: a point as far left of it goes as far right: −1 ↔ 4 ✓, 2 ↔ 1 ✓. Mirror line = half of the number.
:::remember **x(3 − t): t = 3 − t_x.**
```

## Operations on discrete signals

```definition
- **Shift:** $x[n - k]$ delays by $k$ samples ($k$ must be a whole number).
- **Reversal:** $x[-n]$.
- **Decimation (down-sampling):** $x[Mn]$ keeps only every $M$-th sample ($x[0], x[M], x[2M], \dots$). The samples in between are **lost**.
- **Interpolation (up-sampling):** $x[n/M]$ for $n$ a multiple of $M$, and 0 (or a filled-in value) otherwise. It spreads the samples apart.
```

**Why decimation loses samples.** In $y[n] = x[2n]$, the output asks for $x[0]$ at $n = 0$, $x[2]$ at $n = 1$, $x[4]$ at $n = 2$, and so on. It never asks for $x[1]$, $x[3]$, $x[5]$: no whole number $n$ makes $2n$ odd. Those samples are simply gone, and nothing can bring them back. In continuous time, $x(2t)$ loses nothing (every value is still there, just earlier); in discrete time it does.

**Why interpolation needs zeros.** In $y[n] = x[n/2]$, at $n = 1$ the bracket is $\tfrac12$, and $x[\tfrac12]$ does not exist. So we put 0 there (or fill in a value by some rule). The old samples spread out to every other place.

![Top left: x[n] with the odd-numbered samples in grey. Top right: x[2n] keeps x[0], x[2], x[4], x[6], x[8]; the grey ones are lost. Bottom: x[n/2] spreads the samples to even n and puts zeros at odd n](fig:sg1-decimation)

Because decimation throws samples away, the **order** of operations matters for discrete signals. Use Method 2 (shift first) and check by substitution.

```example Worked example 2: the steps that make x[3 − 4n]
Starting from $x[n]$, which procedure gives $y[n] = x[3 - 4n]$? (i) advance by 3, keep every 4th sample, reverse; or (ii) keep every 4th sample, reverse, delay by 3.
:::given target $y[n] = x[3 - 4n]$
:::find the right procedure
:::idea In each step replace only n itself.
:::step Procedure (i): advance by 3.
$z_1[n] = x[n + 3]$
:::step Keep every 4th sample (replace $n$ by $4n$).
$z_2[n] = z_1[4n] = x[4n + 3]$
:::step Reverse (replace $n$ by $-n$).
$z_3[n] = z_2[-n] = x[-4n + 3] = x[3 - 4n]$ ✓
:::step Procedure (ii): keep every 4th, then reverse.
$v_1[n] = x[4n]$, then $v_2[n] = v_1[-n] = x[-4n]$
:::step Delay $v_2$ by 3 (replace $n$ by $n - 3$).
$v_2[n - 3] = x[-4(n - 3)] = x[12 - 4n]$ ✗
:::answer $\ans{\text{(i): advance by 3, keep every 4th sample, then reverse}}$
**Rule seen here:** each step replaces $n$ in the **current** signal; a later step acts on the whole bracket built so far.
:::more **The rule in one sentence:** at each step only the letter **n** is replaced, by what the step says, inside the bracket that is there.

**Wrong turns**
- (ii): the later delay is multiplied by 4 as well: 12.
- "Keep every 4th" read as stretching.

**A correct version of (ii):** scale and turn first: x[−4n]; then a delay by $\frac34$ would be needed: impossible with samples: so with sequences one **must** shift first.

**Test with one number:** n = 0: x[3]. n = 1: x[−1]. In (ii): n = 0: x[12] ✗: one test value is enough to reject.

**In continuous time** both orders are possible, with different shifts (3 or 3/4).

**What is lost?** Only x[3], x[−1], x[7] … survive: three of four samples are gone.
:::remember **Shift first by the full number, then scale, then turn.**
```

**A quick numerical check of (i).** At $n = 0$ the target is $x[3]$; at $n = 1$ it is $x[-1]$. In procedure (i): after advancing, $z_1[0] = x[3]$ and $z_1[-4] = x[-1]$. Keeping every 4th sample keeps $z_1[0]$ at $n = 0$ and $z_1[-4]$ at $n = -1$. Reversing moves the latter to $n = +1$. So $z_3[0] = x[3]$ and $z_3[1] = x[-1]$ ✓.

## How shifting and scaling change the size of a signal

Topics 5 and 6 measure how "big" a signal is (energy, power, average, RMS). The rules below follow from the pictures in this lesson, and Topic 5 derives the energy rule with an integral.

- A **shift** or a **reversal** moves the waveform without changing any height or any width. Every measure built from heights and widths stays the same.
- **Amplitude scaling** by $A$ multiplies every height by $A$. Energy and power are built from the **square** of the height, so they get $A^2$; the RMS is a square root of a square, so it gets $|A|$; the average is built from the height itself, so it gets $A$.
- **Time scaling** $x(at)$ keeps every height but changes every width by $1/|a|$. A one-off pulse then holds $1/|a|$ of its energy. A periodic signal has **all** its periods squeezed by the same factor, so its averages over one period do not change.

```remember
**How the operations change size measures** (used in Topics 5 and 6)
- Shift: energy, power, average and RMS do **not** change (the same waveform, only later).
- Reversal: they do not change either.
- Amplitude scaling by $A$: energy and power multiply by $A^2$; RMS by $|A|$; average by $A$.
- Time scaling $x(at)$: energy divides by $|a|$ (the signal lasts $1/|a|$ as long); for a periodic signal the average, RMS and power do **not** change.
```

## How the exam asks it

```remember
- $x(t - t_0)$: delay by $t_0$ (right); $x(-t)$: mirror; $x(at)$: compress if $a > 1$, stretch if $a < 1$; a point at $t_x$ goes to $t_x/a$.
- For $x(at + b)$: a point at $t_x$ moves to $t = (t_x - b)/a$. Or shift first, then scale.
- $x(b - t)$: advance by $b$, then reverse; a point at $t_x$ goes to $b - t_x$.
- Discrete: $x[Mn]$ keeps every $M$-th sample and loses the rest; order of operations matters; check by substituting.
```

**Typical GATE-style question:** If x(t) is nonzero only for 0 ≤ t ≤ 4, then x(2t − 2) is nonzero for (A) 0 ≤ t ≤ 2 (B) 1 ≤ t ≤ 3 (C) 2 ≤ t ≤ 6 (D) −1 ≤ t ≤ 1. Answer: (B)
