## Why computers count with two fingers

We count in tens because we have ten fingers. A machine has no fingers. It has switches, and a switch knows only two states: open or closed, high voltage or low.

Could we build a machine with ten voltage levels, 0 V, 0.5 V, 1 V and so on, one for each digit? People tried. A little noise on the wire, and 1.0 V becomes 1.3 V. Is that a 2 or a 3? With only two levels, far apart, noise does no harm: 4.1 V is still clearly "high". So the machine's number system has only the two digits **0 and 1**. All the rest of this lesson is about living with that choice: how to write numbers with two digits, how to write them shorter, and how to write a minus sign when you have no sign to write.

## Positional number systems

Look at 347. The 3 is worth three hundred, only because of **where** it stands. Each place is worth ten times the place on its right:

$$347 = 3\times10^2 + 4\times10^1 + 7\times10^0$$

Ten is called the **base** (or radix), and we have ten digits, 0 to 9. When a place is full at 9, we put it back to 0 and carry 1 to the left.

Now take the base 2. There are two digits, 0 and 1, and each place is worth **two** times the place on its right:

$$1011_2 = 1\times8 + 0\times4 + 1\times2 + 1\times1 = 11$$

After the point, each place is worth half of the one before it: $\tfrac12, \tfrac14, \tfrac18$. So $0.101_2 = \tfrac12 + \tfrac18 = 0.625$.

![The same quantity, eleven, written with place values in base 10 and in base 2](fig:ad1-places)

The rule is the same for every base $r$: digits 0 to $r - 1$, place values $r^0, r^1, r^2, \dots$ to the left and $r^{-1}, r^{-2}, \dots$ to the right.

Base 16 needs sixteen digits. After 9 we have run out of signs, so we borrow letters: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

```definition
| System | Base | Digits | Example |
|---|---|---|---|
| Binary | 2 | 0, 1 | $1011_2 = 8 + 2 + 1 = 11$ |
| Octal | 8 | 0 to 7 | $17_8 = 8 + 7 = 15$ |
| Decimal | 10 | 0 to 9 | |
| Hexadecimal | 16 | 0 to 9, A to F | $2F_{16} = 2\times16 + 15 = 47$ |

- **Bit**: one binary digit. 4 bits = a **nibble**, 8 bits = a **byte**.
```

```example Worked example 1: which base is it?
In some base $r$, $41_r + 34_r = 105_r$. Find $r$.
:::given $\given{41_r + 34_r = 105_r}$
:::find $r$
:::idea Write each number with its place values. Then it is ordinary algebra.
:::step Write out the three numbers.
$(4r + 1) + (3r + 4) = r^2 + 0\times r + 5$
:::step Collect.
$7r + 5 = r^2 + 5$
:::step Solve.
$7r = r^2$, so $r = 7$
:::answer $\ans{r = 7}$. Check: the largest digit is 5, less than 7. In base ten: $29 + 25 = 54$, and $105_7 = 49 + 5 = 54$.
:::more **How does a different base look from inside?** To someone with seven fingers "105" is quite normal: one bag of 49 and 5 loose ones.

**Wrong turns**
- $41 + 34 = 75$ compared with 105 as decimal numbers.
- Solution r = 0 taken along: $r^2 = 7r$ has two: base 0 is no base.
- Forgetting that all digits must be below r: here r > 5.

**A shortcut:** look at the columns: units: 1 + 4 = 5: no carry. Next: 4 + 3 = 7, but written "10": so 7 is one full bag: r = 7 at once ✓.

**Change one thing:** $\sqrt{41_r} = 5$: $4r + 1 = 25$: r = 6. The same way for "$(121)_r$ is a square": always $(r + 1)^2$.

**In GATE:** quadratic equations whose roots are given in a strange base: write the sum and product of the roots in place values.
:::remember **Unknown base: write the place values.** Any digit must be smaller than the base.
```

## Conversions

### To decimal

Multiply each digit by its place value and add. You did it above.

### From decimal: why we divide again and again

Take 13 and ask for its last binary digit. The other places are worth 2, 4, 8, all even. So the last bit only says whether the number is **odd**. Divide by 2: the remainder (1) is the last bit. The quotient 6 is what the remaining bits are worth, with every place moved one step to the right. Ask the same question again for 6.

So each division gives one bit, and the **last bit comes first**. That is why the remainders are read from the bottom up.

![13 divided by 2 again and again: the remainders, read from the bottom up, are 1101](fig:ad1-divide)

For the part after the point we go the other way. Multiply by 2: the point moves one place to the right, and the first digit after the point jumps in front of it. So the whole-number parts give the digits, and the **first digit comes first**.

```example Worked example 2: 13.375 to binary
Convert 13.375 to binary.
:::given $\given{13.375}$
:::find binary
:::idea Treat the two sides of the point separately: divide on the left, multiply on the right.
:::step 13 ÷ 2.
6, remainder 1
:::step 6 ÷ 2.
3, remainder 0
:::step 3 ÷ 2.
1, remainder 1
:::step 1 ÷ 2.
0, remainder 1. From the bottom up: 1101
:::step 0.375 × 2.
0.75, whole part 0
:::step 0.75 × 2.
1.5, whole part 1
:::step 0.5 × 2.
1.0, whole part 1. From the top down: .011
:::answer $\ans{1101.011_2}$. Check: $8 + 4 + 1 + \tfrac14 + \tfrac18 = 13.375$.
:::more **Weighing with weights 8, 4, 2, 1, ½, ¼, ⅛:** 13.375: 8 on (rest 5.375), 4 on (1.375), 2 off, 1 on (0.375), ½ off, ¼ on (0.125), ⅛ on ✓: for small numbers quicker than dividing.

**Wrong turns**
- Remainders read from top to bottom: 1011 = 11.
- The fraction read from bottom to top: .110 = 0.75.
- Dropping the first 0 behind the point: .11.

**Not every fraction ends:** 0.1 gives 0.0001100110011 and so on without end: a computer can only store it nearly: that is why 0.1 + 0.2 is not exactly 0.3 in Java. It ends only if the denominator is a power of 2 (0.375 = 3/8 ✓).

**To hex:** 1101.0110 → D.6: groups of four from the point. **To octal:** 1 101.011 → 15.3.
:::remember **Left: divide, read up. Right: multiply, read down.**
```

A warning: a short decimal may have no end in binary. Try 0.1: ×2 gives 0.2, 0.4, 0.8, 1.6, 1.2, 0.4, … and it goes round for ever. This is why computers sometimes show 0.30000000000000004.

### Between hex, octal and binary: no arithmetic at all

$16 = 2^4$. So one hex digit runs from 0 to 15, and four bits run from 0000 to 1111, also 0 to 15. They match exactly. **One hex digit is just a short name for four bits.** In the same way $8 = 2^3$, so one octal digit is a short name for three bits.

So hex and octal are not new number systems for the machine. They are shorthand for people who do not want to write long rows of 0 and 1. To go from hex to octal, write out the bits and cut them again in threes.

Always start cutting **at the point** and work outwards. If the last group is not full, add zeros on the outside, where they change nothing.

```example Worked example 3: hexadecimal to octal (GATE 2007)
Convert $AB.CD_{16}$ to octal.
:::given $\given{AB.CD_{16}}$
:::find octal
:::idea Hex packs the bits in fours, octal in threes. So unpack and pack again.
:::step Each hex digit to 4 bits.
$A = 1010,\ B = 1011,\ C = 1100,\ D = 1101$
:::step In a row.
$10101011.11001101$
:::step Left of the point, groups of 3 going left. Add one 0 in front.
$010\ 101\ 011 = 2\ 5\ 3$
:::step Right of the point, groups of 3 going right. Add one 0 at the end.
$110\ 011\ 010 = 6\ 3\ 2$
:::answer $\ans{253.632_8}$
:::more **Packing boxes again:** eggs in boxes of four are put into boxes of three. Nobody goes through single decimal numbers.

**Wrong turns**
- Cutting from the left end: 101 010 11: always start **at the point**.
- The zero of the last group put in front: 001 = 1 instead of 010 = 2: 253.631: such an option is always there.
- Going over decimal: 171.80: long and with rounding.

**Check by value:** $AB_{16} = 171$; $253_8 = 128 + 40 + 3 = 171$ ✓. $0.CD = \dfrac{205}{256}$; $0.632 = \dfrac{410}{512}$ ✓ the same.

**Backwards** (octal → hex): each digit three bits, regroup in fours.

**Numbers of digits:** 8 bits: 2 hex or 3 octal digits. This is why one writes memory addresses in hex: exactly four digits for 16 bits.
:::remember **Cut from the point outwards. Pad with zeros outside.**
```

```formula
- Any base to decimal: digit × place value, and add.
- Decimal to base $r$: whole part, divide by $r$, remainders from the **bottom up**. Fraction, multiply by $r$, whole parts from the **top down**.
- Hex digit = 4 bits, octal digit = 3 bits. Group from the point outwards.
```

## Complements and signed numbers

### The problem: there is no minus sign

A memory cell holds only bits. How do we store −27?

**First idea: use the first bit as a sign.** 0 for plus, 1 for minus. Then $+27 = 00011011$ and $-27 = 10011011$. It is easy to read, but it has two faults. There are two zeros, $+0$ and $-0$. And adding no longer works by itself: to add a plus and a minus number, the machine must first compare the sizes, then subtract. That needs more hardware.

**Better idea: go backwards on the clock.** Think of a car's distance meter with 3 digits. It shows 000. Drive backwards by 1 km and it shows **999**. So on this meter, 999 behaves like −1. Check it: $999 + 5 = 1004$, but the meter has only 3 digits and shows 004. And $-1 + 5 = 4$. It works, without any special rule for minus!

An 8-bit register is a meter that goes round after $2^8 = 256$. So −1 is $256 - 1 = 255 = 11111111$, and $-27$ is $256 - 27 = 229 = 11100101$. This is **2's complement**: $-N$ is stored as $2^n - N$.

![A 4-bit register as a clock: going back from 0000 gives 1111, which stands for −1](fig:ad1-clock)

### Why "invert and add 1" gives it

Subtracting from 256 by hand is a nuisance, with many borrows. But subtracting from $255 = 11111111$ is easy: $1 - 0 = 1$ and $1 - 1 = 0$. No borrow ever, **every bit just flips**. That flipped number is the **1's complement**. And $256 - N = (255 - N) + 1$. So: flip all bits, then add 1.

**A shortcut.** Copy the bits from the right up to and including the first 1. Flip all the rest. (The zeros at the end flip to ones, and the +1 runs through them and turns them back.)

### What the first bit means now

In $n$ bits, the patterns that begin with 0 stand for 0 up to $2^{n-1} - 1$. The patterns that begin with 1 stand for minus numbers. A number that begins with 1 has $2^{n-1}$ in it as its first place, and we then take off $2^n$. Together that is $-2^{n-1}$. So **the first bit has a negative place value**, all others are positive:

$$11100101 = -128 + 64 + 32 + 4 + 1 = -27$$

The range is $-2^{n-1}$ to $2^{n-1} - 1$. For 8 bits: −128 to +127. There is one more minus number than plus numbers, because zero took one of the "plus" patterns.

```formula
- **1's complement**: flip every bit $= (2^n - 1) - N$.
- **2's complement**: flip and add 1 $= 2^n - N$. This is how $-N$ is stored.
- Value of an $n$-bit 2's complement number: first bit × $(-2^{n-1})$, the others as usual.
- Range: $-2^{n-1}$ to $2^{n-1} - 1$.
- To subtract, add the 2's complement: $A - B = A + (2^n - B)$. The carry out of the last place is dropped (that is the $2^n$).
```

```example Worked example 4: reading a 2's complement number
What decimal number does the 8-bit 2's complement number 11100101 stand for?
:::given $\given{11100101}$
:::find its value
:::idea It begins with 1, so it is negative. The first place is worth −128, all others are plus.
:::step Add the places that hold a 1.
$-128 + 64 + 32 + 4 + 1$
:::step Work it out.
$-128 + 101 = -27$
:::answer $\ans{-27}$
Second way: flip to 00011010, add 1 to get 00011011 = 27. So it is −27.
:::more **A debt and some coins:** −128 is a big debt, the other ones pay it back: 101 paid: 27 left.

**Wrong turns**
- 229: read as unsigned.
- −101: "sign bit and size": 1 | 1100101: another code (sign-magnitude).
- −26: only flipped (1's complement).

**The three codes for the same bits 1110 0101**

| code | value |
|---|---|
| sign-magnitude | −101 |
| 1's complement | −26 |
| 2's complement | −27 |

**Unsigned 229 − 256 = −27** ✓: the quickest way.

**Range with n bits:** $-2^{n-1}$ to $2^{n-1} - 1$: 8 bits: −128 to +127: one more on the minus side, as zero sits with the plus numbers.

**Making it longer:** 16 bits: 1111 1111 1110 0101: repeat the sign: value unchanged: asked often.
:::remember **First bit counts minus.**
```

```example Worked example 5: subtraction by adding
Work out $9 - 13$ with 5-bit 2's complement numbers.
:::given $\given{9 = 01001},\ \given{13 = 01101}$
:::find $9 - 13$
:::idea Turn "minus 13" into a number, then just add.
:::step Flip 01101.
10010
:::step Add 1. This is −13.
10011
:::step Add it to 9.
$01001 + 10011 = 11100$
:::step Read the result: it begins with 1.
$-16 + 8 + 4 = -4$
:::answer $\ans{11100_2 = -4}$
:::more **Clock again:** 13 hours back on a clock with 32 hours is 19 forward: 9 + 19 = 28 = 11100, and 28 − 32 = −4 ✓.

**Wrong turns**
- With 4 bits: 13 does not fit (largest +7).
- A carry out of the last place is simply dropped: for example 13 − 9: 01101 + 10111 = 1 00100: 4 ✓, the carry is no mistake.
- Reading 11100 as 28.

**When is the result wrong?** Overflow: two plus numbers give a minus, or two minus numbers a plus. Plus and minus together never overflow. Test in hardware: carry into the last place ≠ carry out: XOR.

**Example:** 9 + 13 with 5 bits: 01001 + 01101 = 10110 = −10: wrong: 22 > 15.

**Why do all computers use this?** One adder does both adding and subtracting: just XOR gates at B and a carry-in of 1.
:::remember **Subtract = add the 2's complement.**
```

### Overflow

Add $+100$ and $+50$ in 8 bits. The answer 150 does not fit, as the largest is 127. The meter has gone past the top of the plus side and shows a minus number (−106). This is **overflow**. It can only happen when both numbers have the **same sign**, and you see it at once: plus and plus gave minus, or minus and minus gave plus. A plus and a minus number can never overflow, as the sum lies between them.

**More bits for the same number.** To write a 4-bit −3 (1101) in 8 bits, repeat the first bit: 11111101. This is called sign extension. It works because $-8 = -128 + 64 + 32 + 16 + 8$.

## Codes

Numbers are not the only thing a machine must hold. And sometimes plain binary is a bad choice even for numbers. Each code below was made to solve one problem.

**BCD: when people must read the display.** A calculator shows decimal digits. Changing binary to decimal takes divisions. So keep each decimal digit in its own four bits: $59 \to 0101\ 1001$. Four bits have 16 patterns but only 10 are needed. So **1010 to 1111 never occur**. They are invalid. The price is wasted space: 8 bits hold 0 to 255 in binary, but only 00 to 99 in BCD.

```example Worked example 6: adding in BCD
Add 8 and 5 in BCD.
:::given $\given{8 = 1000},\ \given{5 = 0101}$
:::find the BCD sum
:::idea Four bits go round after 16, but a decimal digit must go round after 10. The six unused patterns are in the way, so jump over them.
:::step Add as binary.
$1000 + 0101 = 1101$ (13, not a valid BCD digit)
:::step Add 6 to jump over the unused six.
$1101 + 0110 = 1\ 0011$
:::step Read it as two digits.
$0001\ 0011$
:::answer $\ans{0001\ 0011 = 13}$
:::more **An egg counter with 16 places which must stop at 10:** the six empty places have to be skipped.

**Wrong turns**
- Leaving 1101: D is no decimal digit.
- Adding 6 always: 3 + 4 = 7 must stay.
- Only looking at "above 9": 9 + 8 = 1 0001: the four bits show 1, but there was a carry: also add 6: 1 0111 = 17 ✓.

**The circuit:** correction if carry or $S_3S_2$ or $S_3S_1$: a GATE question: $K + S_3S_2 + S_3S_1$.

**In the 8085:** DAA does exactly this, with AC for the lower digit.

**With two digits:** 48 + 35: 8 + 5 → 13 → 3, carry 1; 4 + 3 + 1 = 8: 83 ✓.

**Excess-3 code:** each digit 3 more: then the carry comes by itself at 10; afterwards ±3 to correct. And its 9's complement is just the flipped bits.
:::remember **Above 9, or a carry: add 6.**
```

**Excess-3: BCD with 3 added.** Digit 2 is stored as 0101. Why? Take 9 minus a digit: flip all its bits and you have it. $2 \to 0101$, flipped 1010 = 10, which is $7 + 3$, so 7. Such a code is **self-complementing**. It made subtraction easy in old decimal machines.

**Gray code: when only one bit may change.** A disc with black and white rings tells the angle of a shaft. Between 3 (011) and 4 (100) all three bits change. If one sensor is a hair late, for a moment the disc reads 111 or 000, which is completely wrong. In Gray code, neighbours differ in **one** bit, so the worst error is one step.

To make it: keep the first bit. Each next Gray bit is 1 if the binary bit differs from the one on its left (an XOR). Back again: keep the first bit, then each binary bit = the Gray bit XOR the binary bit you just wrote.

![A shaft disc read in binary changes three bits at once from 3 to 4; in Gray code it changes one](fig:ad1-gray)

```example Worked example 7: binary to Gray and back
Write 1011 in Gray code, and turn it back.
:::given $\given{1011}$
:::find its Gray code
:::idea Ask at each place: is this bit different from the one on its left?
:::step First bit stays.
1
:::step 1 and 0 differ; 0 and 1 differ; 1 and 1 are equal.
1, 1, 0
:::step Gray code.
1110
:::step Back: keep 1. Then $1\oplus1 = 0$, $1\oplus0 = 1$, $0\oplus1 = 1$.
1011
:::answer $\ans{1110}$
:::more **A turning disc:** a sensor reads its position. In binary 0111 → 1000 four bits change at once; if one is late, for a moment nonsense is read. In Gray only one changes.

**Wrong turns**
- Back from Gray with the neighbours of the **Gray** number: 1, 0, 0, 1.
- Adding with carry instead of XOR.

**The first eight Gray numbers:** 000, 001, 011, 010, 110, 111, 101, 100: just the order at the edge of a K-map (00, 01, 11, 10).

**Formula:** $G = B \oplus (B$ shifted right by one$)$: 1011 ⊕ 0101 = 1110 ✓.

**Gates needed for n bits:** n − 1 XOR gates in both directions; but back it takes longer, since each stage waits for the one before.

**Not a weighted code:** no place values: you cannot calculate with it.
:::remember **To Gray: compare neighbours of the binary. Back: use the last binary bit you wrote.**
```

**Parity: when a wire may lie.** Add one more bit so that the number of 1s is always even. If one bit flips on the way, the number becomes odd and the receiver knows something is wrong. It cannot say which bit. If two bits flip, it notices nothing.

**ASCII** gives each letter and sign a 7-bit number, for example A = 65 = 1000001.

```remember
- **BCD (8421)**: 4 bits for each decimal digit. 1010 to 1111 are invalid.
- **Excess-3** = BCD + 3, self-complementing.
- **Gray**: neighbours differ in one bit. Used for shaft encoders and for the edges of a K-map.
- **Parity bit**: finds one wrong bit, cannot repair it.
```

```watchout
- Read remainders from the bottom up, but the digits after the point from the top down.
- 2's complement of 0 is 0 again. The number $-2^{n-1}$ (like 1000) is its own 2's complement.
- An "n-bit 2's complement number" is not always negative. Only when its first bit is 1.
- 12 is 1100 in binary, but 0001 0010 in BCD.
```

## The reason behind each result

- **Two digits only:** two voltage levels are safe against noise.
- **Divide by 2, read upwards:** the first remainder tells odd or even, which is the last bit.
- **Hex = 4 bits:** $16 = 2^4$.
- **2's complement:** a register goes round after $2^n$, so $2^n - N$ acts like $-N$.
- **Flip and add 1:** $2^n - N = (2^n - 1 - N) + 1$, and subtracting from all ones just flips.
- **Add 6 in BCD:** jump over the six unused patterns.

## How the exam asks it

### What APSC asks
<!-- exam: apsc -->

- Convert between binary, octal, decimal and hex. Hex digit = 4 bits, octal digit = 3 bits.
- 2's complement = 1's complement + 1. Range of 8 bits: −128 to +127.
- Which code is unweighted or changes one bit: Gray. Invalid BCD codes: 1010 to 1111.

### What GATE asks
<!-- exam: gate -->

- Hex to octal through binary (2007). An invalid BCD state (2014).
- A made-up number system with other digits (2024). Write the place values, and it becomes easy.
- Reading a 2's complement number, also inside questions on converters and adders.

**Typical GATE-style question:** The 2's complement of the 8-bit number 0000 0110 (decimal 6) is (A) 1111 1001 (B) 1111 1010 (C) 1000 0110 (D) 0000 0101. Answer: (B)
