## Adding up the echoes

Stand in a big hall and clap once. You hear the clap, then a train of echoes that get weaker. Now talk in the same hall. Every syllable starts its own train of echoes, and what reaches your ear at any moment is the **sum** of the echoes of everything you said in the last second or two: the newest syllable loud, older ones weaker, very old ones gone.

That sum is **convolution**. In lesson 1 we saw it in discrete time: each input sample starts its own copy of the impulse response $h[n]$, and the output is the sum of all the copies,

$$y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$$

This lesson does three things:
1. builds the same formula for **continuous time**, from the same idea;
2. shows how to **compute** it by "flip and slide", with pictures, for continuous and discrete signals;
3. derives the **properties** that let you skip most of the computing in the exam.

## From kicks to an integral

A continuous input $x(t)$ is a smooth curve, not a row of separate kicks. So we cut it into kicks ourselves.

**Step 1: chop the input into thin strips.** Choose a small width $\Delta$ (seconds). Replace $x(t)$ by a staircase of thin rectangles, each $\Delta$ wide. The strip that starts at time $k\Delta$ ($k = 0, \pm1, \pm2, \dots$) has height $x(k\Delta)$.

**Step 2: a thin strip acts like an impulse.** The strip is so narrow that the system cannot "see" its shape; only its **area** matters, just as a quick tap and a slightly slower tap of the same strength sound alike to a bell. The area of the strip is height × width $= x(k\Delta)\,\Delta$. So the strip is, very nearly, an impulse of strength $x(k\Delta)\,\Delta$ placed at $t = k\Delta$:

$$\text{strip}_k \approx x(k\Delta)\,\Delta\;\delta(t - k\Delta)$$

**Step 3: the response to one strip.** By time invariance, an impulse at $k\Delta$ gives $h(t - k\Delta)$. By linearity, a strength $x(k\Delta)\Delta$ scales it:

$$\text{response to strip}_k \approx x(k\Delta)\;h(t - k\Delta)\;\Delta$$

**Step 4: add the responses to all strips** (linearity again):

$$y(t) \approx \sum_{k} x(k\Delta)\;h(t - k\Delta)\;\Delta$$

**Step 5: make the strips infinitely thin.** As $\Delta \to 0$, the staircase becomes the true $x(t)$, the "≈" becomes "=", and a sum of (height × width) becomes an area, that is, an integral. Write $\tau$ for the strip's time $k\Delta$ and $d\tau$ for its width $\Delta$:

![The input cut into thin strips; one strip (red) acts as a kick of area x(kΔ)Δ and starts its own copy of h](fig:ss2-staircase)

```formula
**Convolution integral:**
$$y(t) = x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau$$
**Convolution sum (discrete):**
$$y[n] = x[n] * h[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k]$$
The star $*$ means "convolve", not "multiply".
```

Read every symbol in plain words:
- $t$: **now**, the moment at which we want the output.
- $\tau$: the moment at which one small piece of input arrived (it runs over all moments, past and future, and the integral adds them all).
- $t - \tau$: **how long ago** that piece arrived.
- $h(t - \tau)$: how much of a kick given $t - \tau$ seconds ago is **still felt now**. For the hall, it is how loud an echo of that age still is.
- $x(\tau)\,d\tau$: the strength of that piece of input.

So: **output now = sum over all past pieces of (strength of the piece) × (how much of it is still felt).**

## Flip and slide: computing the integral by pictures

Look at $h(t - \tau)$ as a function of $\tau$, with $t$ held fixed. Two things have happened to $h$:
- the minus sign in front of $\tau$ **flips** it left-right ($h(-\tau)$ is the mirror image of $h(\tau)$);
- the $t$ **slides** the flipped copy so that its "zero point" sits at $\tau = t$.

Why flip? Because the newest input (at $\tau$ close to $t$) must meet $h(0)$, the fresh part of the echo, and older input (smaller $\tau$) must meet the later, weaker part of $h$. Flipping lines them up that way round.

```remember
**Flip and slide, step by step**
1. Draw $x(\tau)$ on a $\tau$ axis.
2. Draw $h(-\tau)$: the mirror image of $h$.
3. Slide it to $h(t - \tau)$: move it right by $t$ (left if $t$ is negative).
4. Multiply the two curves point by point and find the **area under the product**. That area is $y(t)$.
5. Repeat for every $t$. Mark the values of $t$ where the overlap starts, changes shape, and ends; between these the formula stays the same.
```

### Example 1: two unit pulses

Let $x(t) = 1$ for $0 < t < 1$ (zero elsewhere), and $h(t)$ the same pulse. Flipping a pulse that sits on $0$ to $1$ gives a pulse on $-1$ to $0$; sliding by $t$ puts it on $t - 1$ to $t$.

![Flip and slide for two unit pulses: the flipped pulse (green) slides across x (blue); the shaded overlap is y(t)](fig:ss2-flip-slide-ct)

Now let the green pulse slide and watch the overlap:

- **$t < 0$:** the green pulse (from $t - 1$ to $t$) is completely to the left of the blue one. No overlap: $y = 0$.
- **$0 < t < 1$:** the green pulse has entered. The overlap runs from $0$ to $t$. Both heights are 1, so the area is $1\times1\times t$: $y = t$.
- **$1 < t < 2$:** the green pulse is leaving. The overlap runs from $t - 1$ to $1$, a width of $1 - (t - 1) = 2 - t$: $y = 2 - t$.
- **$t > 2$:** the green pulse has passed. $y = 0$.

So $y(t)$ rises in a straight line from 0 at $t = 0$ to 1 at $t = 1$, and falls back to 0 at $t = 2$: a **triangle** of base 2 and height 1. The peak is at full overlap.

![Convolving two equal rectangular pulses gives a triangle](fig:ss2-conv)

### Example 2: two decaying exponentials

```example Convolution of two exponentials, by the integral
:::given
$x(t) = e^{-t}u(t)$, $h(t) = e^{-2t}u(t)$.
:::find
$z = x * h$.
:::idea Turn one round, slide it over the other, and take the area where they overlap.
:::step Flip and slide: $x(\tau)$ lives on $\tau > 0$; $h(t - \tau)$ lives where $t - \tau > 0$, i.e. $\tau < t$
overlap is $0 < \tau < t$ (only when $t > 0$)
:::step Write the integral over the overlap
$z(t) = \displaystyle\int_0^t e^{-\tau}\,e^{-2(t - \tau)}\,d\tau$
:::step Open the second exponent: $e^{-2t + 2\tau} = e^{-2t}e^{2\tau}$. Take $e^{-2t}$ out (it does not depend on $\tau$)
$z(t) = e^{-2t}\displaystyle\int_0^t e^{-\tau}e^{2\tau}\,d\tau = e^{-2t}\int_0^t e^{\tau}\,d\tau$
:::step Integrate
$\displaystyle\int_0^t e^{\tau}\,d\tau = e^{t} - 1$
:::step Multiply by $e^{-2t}$
$e^{-2t}(e^{t} - 1) = e^{-t} - e^{-2t}$
:::answer
$\ans{z(t) = (e^{-t} - e^{-2t})\,u(t)}$.
Sense check 1: $z(0) = 1 - 1 = 0$. The overlap at $t = 0$ has zero width, so the output must start at 0 ✓.
Sense check 2: area of $z$ $= 1 - \tfrac12 = \tfrac12$, and area of $x$ × area of $h$ $= 1\times\tfrac12 = \tfrac12$ ✓ (the area rule, derived below).
:::more **Two leaking tanks one after the other:** the second fills from the first and leaks itself: up, then down again.

**In s in one line:** $\dfrac{1}{(s + 1)(s + 2)} = \dfrac{1}{s + 1} - \dfrac{1}{s + 2}$ ✓. In an exam always this way; the integral is for understanding.

**Wrong turns**
- $e^{-3t}$: multiplied.
- Limits 0 to ∞: h(t − τ) is zero for τ > t.
- u(t) forgotten.

**Highest point:** slope zero: $e^{-t} = 2e^{-2t}$: t = ln 2 = 0.69 s: value 0.25.

**If both are equal** ($e^{-t} * e^{-t}$): the formula gives 0/0: the answer is $te^{-t}$: from $\dfrac{1}{(s + 1)^2}$.

**With a step:** $u * e^{-2t}u = \frac12(1 - e^{-2t})$: b = 0 in the formula ✓.

**Order does not matter:** x * h = h * x: flip the simpler one.
:::remember **e^(−at) * e^(−bt) = (e^(−at) − e^(−bt))/(b − a).**
```

![For t > 0 the flipped h (green) overlaps x (blue) only between 0 and t: those are the limits of the integral](fig:ss2-flip-exp)

**The quick way (Laplace, Chapter 5).** Convolution in time becomes multiplication of transforms: $\dfrac{1}{s+1}\cdot\dfrac{1}{s+2} = \dfrac{1}{s+1} - \dfrac{1}{s+2}$, which inverts to $e^{-t} - e^{-2t}$. Same answer. The common wrong answer, $e^{-3t}$, comes from **multiplying** the two signals instead of convolving them.

### Example 3: convolving with a pulse is a moving area

When one signal is a plain pulse of height 1, the flip and slide becomes very simple: the flipped pulse is a **window**, and the output is just the **area of the other signal inside the window**. This is the moving average you see on share-price charts.

```example Where is the convolution largest?
:::given
$x(t) = 1$ for $-0.5 < t < 0.5$ (a unit pulse of width 1 centred at 0). $y(t) = t - 2$ for $0 < t < 4$, zero elsewhere.
:::find
The time $t$ at which $z = x * y$ is largest, and the largest value.
:::idea The pulse is a window. Slide it to where it catches most.
:::step Use $z(t) = \int y(\tau)\,x(t - \tau)\,d\tau$. $x(t - \tau) = 1$ when $-0.5 < t - \tau < 0.5$
window: $t - 0.5 < \tau < t + 0.5$
:::step So $z(t)$ is the area of $y$ inside a window of width 1 centred at $t$
$z(t) = \displaystyle\int_{t - 0.5}^{t + 0.5} y(\tau)\,d\tau$
:::step $y$ is negative on $0$ to $2$ and positive on $2$ to $4$, largest near 4, and zero after 4. Best window: all positive, as far right as possible without leaving the signal
window $3$ to $4$, centre $t = 3.5$
:::step Area there: $\int_3^4 (\tau - 2)\,d\tau = \left[\dfrac{(\tau - 2)^2}{2}\right]_3^4$
$\dfrac{2^2}{2} - \dfrac{1^2}{2} = 2 - 0.5 = 1.5$
:::step Check a window a little to the left, centre 3.4 (from 2.9 to 3.9)
$\dfrac{1.9^2 - 0.9^2}{2} = \dfrac{3.61 - 0.81}{2} = 1.4$
:::step Check a little to the right, centre 3.6 (from 3.1 to 4.1; $y = 0$ after 4)
$\dfrac{2^2 - 1.1^2}{2} = \dfrac{4 - 1.21}{2} = 1.395$
:::answer
Largest at $\ans{t = 3.5}$, value $\ans{1.5}$. Moving the window left brings in smaller values; moving it right loses part of the window past the end of $y$.
:::more **Looking through a window of a moving train:** where is the view best?

**Wrong turns**
- t = 4: "y is largest at 4": then half of the window hangs over the edge: 0.875.
- t = 2: the middle.
- Largest value 2: the height of y, not an area.

**Most negative:** at t = 0.5: −1.5: by symmetry. Zero at t = 2.

**Range of z:** from −0.5 to 4.5: starts add, ends add ✓.

**Total area:** area x × area y = 1 × 0 = 0 ✓.

**The rule behind it:** convolution with a unit pulse = moving average. With a very narrow pulse of area 1 one gets y itself back: so δ is the "ideal window".

**Discrete example of the same:** best sum of three neighbours in a row of numbers.

**In GATE** such questions look heavy ("find the maximum of the convolution") but need only one drawing and one small area.
:::remember **Pulse * y = area of y in the window.**
```

![A window of width 1 slides along y(t) = t - 2; the output is the shaded area in the window, largest when the window sits on 3 to 4](fig:ss2-moving-window)

## Discrete convolution by hand

The discrete sum works the same way, with stems instead of curves and a sum instead of an area. Take

$$x[n]:\ x[0] = 1,\ x[1] = 2,\ x[2] = 3; \qquad h[n]:\ h[0] = 1,\ h[1] = 1$$

(zero elsewhere). Flip $h$: $h[-k]$ has stems at $k = 0$ and $k = -1$. Slide by $n$: $h[n - k]$ has stems at $k = n - 1$ and $k = n$. At each $n$, multiply the stems that line up and add.

![Discrete flip and slide: the flipped h (green stems) moves one step at a time under x (blue stems)](fig:ss2-flip-slide-dt)

```example Discrete flip and slide
:::given
$x = 1, 2, 3$ at $n = 0, 1, 2$; $h = 1, 1$ at $n = 0, 1$.
:::find
$y[n] = x[n] * h[n]$.
:::idea Slide and add up, sample by sample.
:::step $n = 0$: flipped $h$ covers $k = -1, 0$; only $k = 0$ meets $x$
$y[0] = x[0]\times1 = 1$
:::step $n = 1$: covers $k = 0, 1$
$y[1] = 1\times1 + 2\times1 = 3$
:::step $n = 2$: covers $k = 1, 2$
$y[2] = 2\times1 + 3\times1 = 5$
:::step $n = 3$: covers $k = 2, 3$; only $k = 2$ meets $x$
$y[3] = 3\times1 = 3$
:::step $n = 4$ and beyond: no stems meet
$y = 0$
:::answer
$\ans{y = 1, 3, 5, 3}$ at $n = 0, 1, 2, 3$. Length $= 3 + 2 - 1 = 4$ ✓. Sum of $y$ $= 12$, and (sum of $x$) × (sum of $h$) $= 6\times2 = 12$ ✓.
:::more **Paper-strip method:** write x on one strip, h turned round on the other, slide.

**Quicker: multiply like numbers without carrying:** 123 × 11 = 1353 ✓: y = 1, 3, 5, 3! It works for all short sequences; if a column gets above 9, just write it without a carry.

**Wrong turns**
- The second copy not shifted: 2, 4, 6.
- Length 5.

**Circular convolution** is something else: with N = 3: the tail (n = 3) falls back on n = 0: 1 + 3 = 4: 4, 3, 5. GATE mixes the two words: linear or circular (DFT)? With N ≥ 4 both agree.

**What does h = 1, 1 do?** Sum of neighbours. Three times in a row: 1, 3, 3, 1: Pascal's triangle: repeated averaging comes near to a bell curve: a deep fact of statistics in a small example.
:::remember **Length N + M − 1; sum of y = product of the sums.**
```

**A shortcut: long multiplication without carries.** Write the samples as digits and multiply: $123\times11 = 1353$. The digits 1, 3, 5, 3 are exactly our $y$. This is no accident. In long multiplication each digit of one number is multiplied by the whole other number, shifted one place for each position, and the rows are added: that is precisely "each sample starts a shifted, scaled copy, and the copies are added". The only difference is that convolution never carries (if a column adds to 12, the sample is simply 12).

```example Signals that start before zero
:::given
$x[-1] = 2$, $x[0] = -1$; $h[0] = 1$, $h[1] = 2$, $h[2] = 1$ (zero elsewhere).
:::find
$y = x * h$.
:::idea The starts add, and then it is the same.
:::step Start index: (start of $x$) + (start of $h$)
$-1 + 0 = -1$
:::step Length: $2 + 3 - 1$
$4$ samples, $n = -1$ to $2$
:::step Copy from $x[-1] = 2$: $2\times(1, 2, 1)$ placed from $n = -1$
$2, 4, 2$ at $n = -1, 0, 1$
:::step Copy from $x[0] = -1$: $-1\times(1, 2, 1)$ placed from $n = 0$
$-1, -2, -1$ at $n = 0, 1, 2$
:::step Add column by column
$y[-1] = 2$
$y[0] = 4 - 1 = 3$
$y[1] = 2 - 2 = 0$
$y[2] = -1$
:::answer
$\ans{y = 2, 3, 0, -1}$ at $n = -1, 0, 1, 2$. Sum check: $(2 - 1)\times(1 + 2 + 1) = 4$, and $2 + 3 + 0 - 1 = 4$ ✓.
:::more **Start times add like departure and travel time:** the train leaves at −1, the trip begins at once: first arrival −1.

**Wrong turns**
- Output written from n = 0: 2, 3, 0, −1: right numbers, wrong place: a favourite option.
- Length 5.

**With an arrow:** mark n = 0 in each sequence: x = {2, −1↑}, h = {1↑, 2, 1}. In y the arrow stands under the second number: number of samples before the arrow adds: 1 + 0 = 1 ✓.

**As polynomials with z⁻¹:** $(2z - 1)(1 + 2z^{-1} + z^{-2}) = 2z + 3 + 0 - z^{-2}$ ✓: the powers keep the places by themselves: the safest way.

**In continuous time too:** x from −1 to 2, h from 3 to 5: y from 2 to 7.

**A shift of one input** by k shifts the output by k: so you may first shift everything to 0 and put it right at the end.
:::remember **Start = start of x + start of h.**
```

## Properties of convolution, each with its reason

### 1. Commutative: $x * h = h * x$

Start from $y(t) = \int x(\tau)\,h(t - \tau)\,d\tau$ and change the counting variable to $\lambda = t - \tau$. Then $\tau = t - \lambda$ and $d\tau = -d\lambda$; as $\tau$ runs from $-\infty$ to $\infty$, $\lambda$ runs from $\infty$ to $-\infty$, and turning the limits round cancels the minus sign:

$$y(t) = \int_{-\infty}^{\infty} h(\lambda)\,x(t - \lambda)\,d\lambda = h(t) * x(t)$$

**Meaning:** the input and the impulse response play the same part. In flip and slide you may flip **whichever signal is easier** (usually the shorter or the more symmetric one).

### 2. Cascade: impulse responses convolve

Two LTI systems in a row (**cascade**): the output of the first is the input of the second. What is the impulse response of the pair? Just feed in $\delta(t)$ and follow it:
- the first block turns $\delta(t)$ into $h_1(t)$;
- the second block receives $h_1(t)$ as its input, so it gives $h_1(t) * h_2(t)$.

So the whole chain behaves like one system with $h = h_1 * h_2$. Written for any input, $(x * h_1) * h_2 = x * (h_1 * h_2)$: this is the **associative** property. And since $h_1 * h_2 = h_2 * h_1$, **the order of the blocks does not matter**.

### 3. Parallel: impulse responses add

Two LTI systems fed by the same input, with outputs added (**parallel**). Feed in $\delta(t)$: one branch gives $h_1$, the other $h_2$, and the adder gives $h_1 + h_2$. So $h = h_1 + h_2$. For any input, $x * (h_1 + h_2) = x * h_1 + x * h_2$: the **distributive** property. Its reason is simply that the integral of a sum is the sum of the integrals.

![Cascade: the impulse responses convolve (transfer functions multiply). Parallel: the impulse responses add](fig:ss2-cascade-parallel)

**Why transfer functions multiply in a cascade.** Lesson 4 shows that $e^{st}$ passes through an LTI system as $H(s)\,e^{st}$. Through two blocks it becomes $H_1(s)\,e^{st}$ and then $H_2(s)H_1(s)\,e^{st}$. So the gains **multiply**: $H = H_1H_2$. Convolution of impulse responses in time and multiplication of transfer functions in $s$ are the same fact seen two ways (Chapter 5 proves the transform rule in full).

```formula
$$\text{Cascade: } h = h_1 * h_2,\quad H = H_1H_2 \qquad\qquad \text{Parallel: } h = h_1 + h_2,\quad H = H_1 + H_2$$
$$x(t) * h(t)\ \leftrightarrow\ X(s)\,H(s)$$
```

```example Two rectangles in cascade
:::given
$g(t) = 1$ for $0 < t < 1$ (zero elsewhere). Two such blocks in cascade.
:::find
Peak of the overall impulse response.
:::idea Two equal boxes make a triangle.
:::step Overall $h = g * g$: two equal unit pulses give the triangle of Example 1, from 0 to 2
peak at $t = 1$
:::step Peak = area of full overlap $= 1\times1$
$1$
:::answer
$\ans{\text{Peak} = 1}$ (a triangle of base 2, height 1).
:::more **Two people with equal combs slide past each other:** the overlap grows evenly, then shrinks.

**Wrong turns**
- A box of width 2.
- Peak 2, or ½.
- Base 1.

**With other sizes:** heights A, B and width T: peak A·B·T. For g of height 1 and width 2: triangle with peak **2** and base 4. This is the usual change in the question.

**Unequal widths** (1 and 3): a trapezium: rises 1, flat 2, falls 1; height = the narrow width: 1.

**In the frequency world:** box ↔ sinc, triangle ↔ sinc²: chapter 4: therefore this example is worth remembering.

**With a third box:** still smoother, base 3, made of parabolas: each convolution makes a signal smoother and longer.

**Area check:** 1 × 1 = ½ × 2 × 1 ✓.
:::remember **Peak = full overlap; base = 2 widths.**
```

### 4. The impulse does nothing; a delayed impulse only delays

By the sifting property of Chapter 1 ($\int f(\tau)\,\delta(\tau - a)\,d\tau = f(a)$):

$$x(t) * \delta(t) = \int x(\tau)\,\delta(t - \tau)\,d\tau = x(t)$$

because $\delta(t - \tau)$ is an impulse at $\tau = t$, and it picks out $x(t)$. So $\delta$ is the "1" of convolution: a plain wire. In the same way, $\delta(t - t_0)$ is an impulse at $\tau = t - t_0$ and picks out $x(t - t_0)$:

$$x(t) * \delta(t - t_0) = x(t - t_0)$$

A system whose impulse response is $\delta(t - t_0)$ is a pure delay. Two such delays in cascade add their delays: $\delta(t - a) * \delta(t - b) = \delta(t - a - b)$. More generally, if $x * h = y$, then $x(t - a) * h(t - b) = y(t - a - b)$ (delay the input by $a$, then the system adds a further $b$). The same holds for sequences: $\delta[n - a] * \delta[n - b] = \delta[n - a - b]$.

```example Cascade of two discrete systems
:::given
$h_1[n] = \delta[n - 1] + \delta[n + 1]$, $h_2[n] = \delta[n] + \delta[n - 1]$.
:::find
Overall impulse response.
:::idea Impulses only shift, so multiply out like brackets.
:::step Cascade: $h = h_1 * h_2$. Spread it out like a product of brackets (distributive rule)
$\delta[n-1]*\delta[n] + \delta[n-1]*\delta[n-1] + \delta[n+1]*\delta[n] + \delta[n+1]*\delta[n-1]$
:::step Shifts add in each term: $(1 + 0),\ (1 + 1),\ (-1 + 0),\ (-1 + 1)$
$\delta[n - 1] + \delta[n - 2] + \delta[n + 1] + \delta[n]$
:::answer
$\ans{h[n] = \delta[n-2] + \delta[n-1] + \delta[n] + \delta[n+1]}$.
:::more **Two echoes one after another:** each copy of the first is copied again.

**As polynomials:** $(z^{-1} + z)(1 + z^{-1}) = z^{-1} + z^{-2} + z + 1$ ✓ four ones from −1 to 2.

**Wrong turns**
- $\delta[n - 1]\cdot\delta[n + 1] = 0$: multiplied instead of convolved.
- Shifts multiplied.
- h₁ + h₂: that is for **parallel** systems.

**Is it causal?** No: it has a value at n = −1, from h₁. In a cascade a delay could repair it: with one more δ[n − 1] all is ≥ 0.

**Step response in the end:** 4 = 2 × 2 ✓ product of the dc gains.

**Cascade:** convolve h, multiply H. **Parallel:** add both. **Order in a cascade:** free, as long as both are LTI: a point which is asked with a trap: a squarer and a delay-gain may not be exchanged.
:::remember **δ[n − a] * δ[n − b] = δ[n − a − b].**
```

```watchout
- Never **multiply** impulse responses for a cascade; multiply **transfer functions**, or convolve impulse responses.
- $\delta[n]\cdot\delta[n - 1] = 0$ (a product: the two spikes never sit at the same $n$), but $\delta[n] * \delta[n - 1] = \delta[n - 1]$ (a convolution: a delay of 1).
```

### 5. Where the result starts and ends (width rule)

Let $x$ be non-zero only from $a_1$ to $b_1$, and $h$ only from $a_2$ to $b_2$. In flip and slide, the product $x(\tau)\,h(t - \tau)$ is non-zero only where **both** are non-zero:
- $x(\tau) \ne 0$ needs $a_1 \le \tau \le b_1$;
- $h(t - \tau) \ne 0$ needs $a_2 \le t - \tau \le b_2$, that is $t - b_2 \le \tau \le t - a_2$.

The two ranges overlap only if the second does not lie wholly to the left or wholly to the right of the first:
- not wholly left: $t - a_2 \ge a_1$, so $t \ge a_1 + a_2$ (**first touch**);
- not wholly right: $t - b_2 \le b_1$, so $t \le b_1 + b_2$ (**last touch**).

```formula
If $x$ lives on $[a_1, b_1]$ and $h$ on $[a_2, b_2]$, then $y = x * h$ lives on
$$[a_1 + a_2,\ b_1 + b_2]$$
**Start = sum of starts, end = sum of ends, width = sum of widths.**
Discrete: lengths $N_1$ and $N_2$ give length $N_1 + N_2 - 1$.
```

**Why the "$-1$" in discrete time.** A sequence of length $N_1$ starting at $n_1$ ends at $n_1 + N_1 - 1$. So $y$ runs from $n_1 + n_2$ to $(n_1 + N_1 - 1) + (n_2 + N_2 - 1)$. Counting the points from start to end inclusive: $(N_1 - 1) + (N_2 - 1) + 1 = N_1 + N_2 - 1$. In continuous time we add widths (gaps); in discrete time we count points (posts of a fence), and a fence with $N$ gaps has $N + 1$ posts. Check: lengths 3 and 2 gave length 4 above ✓.

### 6. Area rule

Find the total area of $y$ by integrating over $t$, and swap the order of the two integrals:

$$\int y(t)\,dt = \int\!\!\int x(\tau)\,h(t - \tau)\,d\tau\,dt = \int x(\tau)\left[\int h(t - \tau)\,dt\right]d\tau$$

The inner integral is the area of $h$ slid by $\tau$, and sliding does not change area. So it is just $A_h$, the area of $h$, a constant that comes out:

$$\int y(t)\,dt = A_h\int x(\tau)\,d\tau = A_x\,A_h$$

```formula
$$\text{Area of } (x * h) = (\text{area of } x)\times(\text{area of } h) \qquad\text{Discrete: } \sum y = \Big(\sum x\Big)\Big(\sum h\Big)$$
```

It is a fast check on any answer: the triangle of two unit pulses has area $\tfrac12\times2\times1 = 1 = 1\times1$ ✓.

### 7. Time scaling

Let $z(t) = x(t) * y(t)$ and let $c$ be a positive constant. What is $z(ct)$? From the definition,

$$z(ct) = \int x(\tau)\,y(ct - \tau)\,d\tau$$

Put $\tau = c\sigma$ (so $d\tau = c\,d\sigma$):

$$z(ct) = \int x(c\sigma)\,y(ct - c\sigma)\,c\,d\sigma = c\int x(c\sigma)\,y\big(c(t - \sigma)\big)\,d\sigma$$

The last integral is the convolution of $x(ct)$ with $y(ct)$. So

```formula
$$z(ct) = c\,\big[x(ct) * y(ct)\big], \qquad c > 0$$
```

Sense check with the two unit pulses: squeeze both by $c = 2$ (pulses of width $\tfrac12$). Their convolution is a triangle of base 1 and height $\tfrac12$ (full overlap area $= 1\times\tfrac12$). The rule says it equals $\tfrac12 z(2t)$: $z(2t)$ is the original triangle squeezed to base 1 with height 1, and half of it has height $\tfrac12$ ✓.

### 8. A signal convolved with its own mirror is even

Let $g(t) = x(t) * x(-t)$. Writing the mirror image $x(-t)$ into the definition, $g(t) = \int x(\tau)\,x(\tau - t)\,d\tau$. Now look at $g(-t)$:

$$g(-t) = \int x(\tau)\,x(\tau + t)\,d\tau$$

Put $\sigma = \tau + t$: this becomes $\int x(\sigma - t)\,x(\sigma)\,d\sigma$, which is exactly $g(t)$. So $g(-t) = g(t)$.

```remember
$x(t) * x(-t)$ is always **even**. It is the **autocorrelation** of $x$: it measures how well $x$ matches a copy of itself shifted by $t$, and a shift of $+t$ matches exactly as well as a shift of $-t$.
```

### 9. Using the step response for any input made of steps

Because the system is linear and time-invariant, an input built from steps gives an output built from the **same** steps of the step response. A pulse of width $T$ is $u(t) - u(t - T)$, so its output is $s(t) - s(t - T)$. A delayed step $u(t - 1)$ gives $s(t - 1)$.

```example Ramp impulse response with a delayed step
:::given
$h(t) = t\,u(t)$, input $u(t - 1)$.
:::find
Output.
:::idea First the answer to the plain step, then shift the whole.
:::step Step response (input $u(t)$): running area of $h$, $\int_0^t \tau\,d\tau$
$\dfrac{t^2}{2}u(t)$
:::step The input is delayed by 1, so delay the **whole** output (replace every $t$ by $t - 1$)
$\dfrac{(t - 1)^2}{2}\,u(t - 1)$
:::answer
$\ans{y(t) = \dfrac{(t-1)^2}{2}\,u(t - 1)}$. A common wrong answer delays only the $u$ and not the $t^2$.
:::more **A film started one minute later:** every scene comes one minute later, not only the first.

**Wrong turns**
- $\dfrac{t^2}{2}u(t - 1)$: it would start with a jump to ½.
- $t\,u(t - 1)$: not integrated.

**In s:** $\dfrac{1}{s^2}\cdot\dfrac{e^{-s}}{s} = \dfrac{e^{-s}}{s^3}$ ✓ → t²/2 delayed.

**Value at t = 3:** 2. By area: h from 0 to 2: ½ · 2 · 2 = 2 ✓.

**The same trap turned round:** $h = (t - 1)u(t)$ is **not** a delayed ramp: write it as $t\,u - u$: only $(t - 1)u(t - 1)$ is one. In Laplace questions this decides over right and wrong.

**Both delayed** (h by 2, x by 1): output delayed by 3: delays add.

**An input of a box from 1 to 2:** $\dfrac{(t - 1)^2}{2}u(t - 1) - \dfrac{(t - 2)^2}{2}u(t - 2)$: after 2 a straight line: t − 1.5.
:::remember **Every t becomes t − 1.**
```

```example A pulse into an RC-like system
:::given
$h(t) = e^{-t}u(t)$, input a unit pulse from 0 to 1, $x = u(t) - u(t - 1)$.
:::find
$y(1)$ and $y(2)$.
:::idea A pulse is step on, step off.
:::step Step response: running area of $e^{-t}$
$s(t) = (1 - e^{-t})\,u(t)$
:::step Output $= s(t) - s(t - 1)$. At $t = 1$ the second part is still zero
$y(1) = 1 - e^{-1} = 1 - 0.368 = 0.632$
:::step At $t = 2$
$y(2) = (1 - e^{-2}) - (1 - e^{-1})$
:::step Open the brackets
$y(2) = e^{-1} - e^{-2} = 0.368 - 0.135 = 0.233$
:::answer
$\ans{y(1) = 0.632}$, $\ans{y(2) = 0.233}$: the output charges up while the pulse is on, then decays.
:::more **A kettle switched on for one minute, then off:** it warms, then cools.

**Wrong turns**
- $y(2) = 1 - e^{-2}$: switch-off forgotten.
- After t = 1 decay from 1 instead of from 0.632.

**Shorter for t > 1:** $y = 0.632\,e^{-(t - 1)}$: y(2) = 0.632 × 0.368 = 0.233 ✓: start value × decay: like the transient chapter.

**Narrow pulse, same area:** width 0.1, height 10: y(0.1) = 0.95: nearly 1: and then as h(t): that is why a short pulse can replace an impulse in the laboratory: "short" compared with τ.

**Every box, staircase or triangle** can be built from steps and ramps: then only s(t) is needed. A periodic row of pulses: the same again and again until it repeats: chopper with RL load.

**Area check:** ∫y = 1 × 1 = 1: first part: 1 − 0.632 = 0.368; second 0.632 ✓.
:::remember **y = s(t) − s(t − 1).**
```

## How the exam asks it

```remember
- $y(t) = x(t) * h(t) = \int x(\tau)h(t - \tau)\,d\tau$; in Laplace: $Y(s) = X(s)H(s)$.
- Flip one signal, slide it, area of the product; flip the easier one (commutative).
- Two equal unit pulses → triangle of base 2, height 1. Convolving with a unit pulse = moving area.
- Start = sum of starts, end = sum of ends, width = sum of widths; area = product of areas.
- $x(t) * \delta(t - t_0) = x(t - t_0)$; delays add.
- Cascade: $h = h_1 * h_2$ ($H_1H_2$); parallel: $h = h_1 + h_2$.
- Discrete: length of $x[n] * h[n]$ = $N_1 + N_2 - 1$; "long multiplication without carries".
- $z(ct) = c\,[x(ct) * y(ct)]$; $x(t) * x(-t)$ is even.
```

```watchout
- Convolution is **not** multiplication: $e^{-t}u(t) * e^{-2t}u(t) \ne e^{-3t}u(t)$.
- When an input is delayed, delay the whole output: replace every $t$ by $t - t_0$, including inside powers and exponentials.
- The discrete length rule has a $-1$; the continuous width rule does not.
```

**Typical GATE-style question:** Two sequences of lengths 4 and 3 are convolved. The length of the result is (A) 7 (B) 12 (C) 6 (D) 4. Answer: (C)
