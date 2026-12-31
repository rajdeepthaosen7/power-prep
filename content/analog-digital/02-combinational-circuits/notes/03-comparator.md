## The idea: which number is larger?

Which is larger, 582 or 579? You did not subtract. You looked at the first digits: 5 and 5, equal. Then the next: 8 against 7. Decided. You did not even look at the last digit.

A digital comparator works in the same way. That is the whole lesson: **begin at the highest bit, go down only while the bits are equal.**

## Magnitude comparator

```definition
A **magnitude comparator** compares two binary numbers $A$ and $B$. It has three outputs: $A > B$, $A = B$, $A < B$. Exactly one of them is 1.
```

## One-bit comparator

With one bit each there is not much to say. $A$ is larger only if $A = 1$ and $B = 0$. It is smaller only if $A = 0$ and $B = 1$. In the other two cases they are equal.

```formula
$$(A > B) = A\bar B, \qquad (A < B) = \bar AB$$
$$(A = B) = AB + \bar A\bar B = \overline{A\oplus B}\quad\text{(XNOR)}$$
```

So **XNOR is the "are they equal?" gate**, and XOR is the "are they different?" gate.

## Two-bit comparator

$A = A_1A_0$ and $B = B_1B_0$. Say it in words first. $A$ is larger if

- the high bit of $A$ is larger, **or**
- the high bits are equal **and** the low bit of $A$ is larger.

Now replace the words by gates ($\odot$ is XNOR):

```formula
$$(A > B) = A_1\bar B_1 + (A_1\odot B_1)A_0\bar B_0$$
$$(A = B) = (A_1\odot B_1)(A_0\odot B_0)$$
```

![Compare the high bits first; go down only if they are equal](fig:ad2-compare)

For more bits just go on: three bits need "first two equal and the third larger". And you never need all three outputs separately: if it is not equal and not larger, it must be smaller.

```example Worked example 1: how often is A larger? (GATE 2012)
$A$ and $B$ are 2-bit numbers. For how many input combinations is $A > B$?
:::given $\given{A, B = 0, 1, 2, 3}$
:::find number of rows with $A > B$
:::idea Think of all pairs in a square. The diagonal is "equal". The rest is split in two equal halves.
:::step All pairs.
$4\times4 = 16$
:::step Take away the equal ones and halve.
$(16 - 4)/2 = 6$
:::answer $\ans{6}$
:::remember **$n$ bits: $\dfrac{4^n - 2^n}{2}$.** For 3 bits: $(64 - 8)/2 = 28$.
```

```example Worked example 2: two numbers through XNOR gates (GATE 2004 idea)
Each bit pair $A_i, B_i$ of two 4-bit numbers goes into an XNOR gate. The four outputs go to a NAND gate with output $Y$. When is $Y = 0$?
:::given $\given{4\ \text{XNOR gates}},\ \given{\text{NAND}}$
:::find condition for $Y = 0$
:::idea Read each gate as a question. XNOR asks "are these two bits equal?". NAND is 0 only if all answers are yes.
:::step NAND = 0 needs all its inputs at 1.
all four XNOR outputs are 1
:::step So all four pairs are equal.
$A = B$, for example $1010$ and $1010$
:::answer $\ans{Y = 0 \text{ only when } A = B}$
:::remember **XNOR gates into an AND: equality test.**
```

### Comparing by subtracting

A processor has no separate comparator. It subtracts and looks at the result. For numbers without sign: a borrow means $A < B$, a zero result means $A = B$. This is exactly what the CMP instruction does.

## Comparators in analog-to-digital conversion

There is another device with the same name. Don't mix them up. An **analog comparator** compares two **voltages**. It is an op-amp without feedback. Its gain is so large that even a tiny difference drives the output to one end: high if $V_+ > V_-$, low if $V_+ < V_-$.

![An analog comparator answers only yes or no: is the input above the reference?](fig:ad2-analog)

So a smooth voltage goes in, and one yes-or-no answer comes out. That is **one bit**. So the analog comparator is a **1-bit quantizer**, the smallest ADC.

Now how do we get more bits? Ask more questions at once. For 2 bits we must tell 4 levels apart. To tell 4 levels apart you need 3 marks, just as 3 fences divide a field in 4 parts. In general

```remember
- A **flash (parallel) ADC** of $n$ bits needs $2^n - 1$ comparators and a priority encoder. It is the fastest ADC, because all ask at the same time.
- 3 bits: 7 comparators. 8 bits: 255.
```

## Parity generator and checker

A message of bits travels along a noisy line. One bit flips. How can the receiver notice? The idea: add one more bit, so that the number of ones is always **even**. If the receiver counts an odd number, something went wrong.

How do we count odd or even with gates? We already know a gate that says "odd": XOR. So put all bits through a chain of XOR gates.

![A chain of XOR gates tells whether the number of ones is odd](fig:ad2-parity)

```remember
- **Even parity bit:** $P = A\oplus B\oplus C\oplus\cdots$ (it is 1 when the data has an odd number of ones, and so makes the total even).
- **Odd parity bit:** the inverse of it.
- **Checker (even parity):** XOR of all received bits. 0 means fine, 1 means an error.
- Parity finds one wrong bit (or any odd number of them). It misses two wrong bits, and it cannot say **which** bit is wrong.
```

```example Worked example 3: find the parity bit
The data 1011010 is sent with even parity. Find the parity bit. Then the receiver gets 1001010 and the same parity bit. What does the checker say?
:::given $\given{\text{data } 1011010},\ \given{\text{even parity}}$
:::find $P$, and the checker output
:::idea Count the ones. The total must be even.
:::step Ones in the data: 4, already even.
$P = 0$
:::step Ones received: 1001010 has 3, plus $P = 0$.
3 is odd, so XOR gives 1
:::answer $\ans{P = 0;\ \text{the checker gives 1: error}}$
:::remember **XOR of everything = 1 means an odd number of ones.**
```

## Code converters: binary and Gray
<!-- exam: gate -->

In **Gray code** only one bit changes from one number to the next. Why would anybody want that? Think of a disc on a shaft, with contacts that read its angle in binary. From 3 to 4 the code goes from 011 to 100: three bits change. They never change at exactly the same moment, so for an instant the disc may read 111 or 000. With Gray code only one bit changes, so the reading is either the old or the new one, never nonsense.

A Gray bit says "has the binary changed from the bit on my left?". That is XOR.

```formula
- **Binary to Gray:** first bit the same, then $G_i = B_{i+1}\oplus B_i$ (each bit XOR its left neighbour).
- **Gray to binary:** first bit the same, then $B_i = B_{i+1}\oplus G_i$ (use the binary bit that you **just found**).
```

```example Worked example 4: both ways
Write binary 1011 in Gray code, and then go back.
:::given $\given{B = 1011}$
:::find Gray code
:::idea XOR each bit with its left neighbour. On the way back use the answer bits as you go.
:::step Binary to Gray: $1;\ 1\oplus0;\ 0\oplus1;\ 1\oplus1$.
$1, 1, 1, 0$
:::step Back: $1;\ 1\oplus1;\ 0\oplus1;\ 1\oplus0$.
$1, 0, 1, 1$
:::answer $\ans{1011 \to 1110 \to 1011}$
:::remember **Going back, each bit needs the one before it, so the delay ripples. Going to Gray, all bits are ready at once.**
```

## The reason behind each result

```remember
- **High bit first:** one high bit is worth more than all lower bits together.
- **XNOR:** 1 when equal. **XOR:** 1 when different, or when the count is odd.
- **$(4^n - 2^n)/2$:** all pairs less the equal ones, halved.
- **$2^n - 1$ comparators:** that many marks divide the scale into $2^n$ parts.
- **Gray code:** one change at a time, so no false reading.
```

## How the exam asks it

### What APSC asks

```remember
- 1-bit: $A\bar B$, $\bar AB$, XNOR.
- 2-bit comparator: 16 rows, 4 equal, 6 greater, 6 less.
- Analog comparator = 1-bit quantizer.
```

### What GATE asks

```remember
- Number of rows with $A > B$.
- What a set of XNOR gates and an AND or NAND does.
- Comparators in a flash ADC: $2^n - 1$.
- Binary and Gray code.
```

```watchout
- "A greater than B" for 2 bits is 6, not 10 (10 would be $A \ge B$).
```

**Typical GATE-style question:** For one-bit inputs A and B, the output A > B of a comparator is (A) A'B (B) AB' (C) A ⊕ B (D) (A ⊕ B)'. Answer: (B)
