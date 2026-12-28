## Positional number systems

In a **positional** system each digit is multiplied by a power of the **base** (radix) $r$ according to its position. In decimal ($r = 10$), $347 = 3 \times 100 + 4 \times 10 + 7 \times 1$.

```definition
| System | Base | Digits | Example |
|---|---|---|---|
| Binary | 2 | 0, 1 | $1011_2 = 8 + 0 + 2 + 1 = 11$ |
| Octal | 8 | 0–7 | $17_8 = 8 + 7 = 15$ |
| Decimal | 10 | 0–9 | |
| Hexadecimal | 16 | 0–9, A(10), B(11), C(12), D(13), E(14), F(15) | $2F_{16} = 32 + 15 = 47$ |

- A **bit** is one binary digit; 4 bits make a **nibble**, 8 bits a **byte**.
- Digits after the point have negative powers: $0.101_2 = \tfrac12 + 0 + \tfrac18 = 0.625$.
```

## Conversions

```formula
- **Any base → decimal**: multiply each digit by its place value and add.
- **Decimal integer → base $r$**: divide by $r$ again and again; the **remainders read from bottom to top** are the digits.
- **Decimal fraction → base $r$**: multiply the fraction by $r$ again and again; the **integer parts read from top to bottom** are the digits.
- **Hex ↔ binary**: each hex digit is exactly 4 bits. **Octal ↔ binary**: each octal digit is exactly 3 bits. Group from the point outwards (left for the integer, right for the fraction), padding with zeros.
- Hex → octal: go through binary.
```

```example Worked example 1: hexadecimal to octal
Convert $AB.CD_{16}$ to octal.
:::given $\given{AB.CD_{16}}$
:::find octal
:::idea Hex and octal are only shorthand for bits: four in a pack or three. So go through binary.
:::step Each hex digit to 4 bits.
$A = 1010,\ B = 1011,\ C = 1100,\ D = 1101$
:::step The binary number.
$10101011.11001101$
:::step Integer part, groups of 3 from the point leftwards (pad with a 0).
$010\ 101\ 011 = 2\ 5\ 3$
:::step Fraction part, groups of 3 from the point rightwards (pad with a 0).
$110\ 011\ 010 = 6\ 3\ 2$
:::answer $\ans{253.632_8}$
:::remember **Group from the point outward, pad with zeros.**
```

```example Worked example 2: decimal to binary
Convert 13 to binary.
:::given $\given{13}$
:::find binary
:::idea Each division by two asks: odd or even? The first remainder is the last bit.
:::step $13 \div 2$.
$6$ remainder $1$
:::step $6 \div 2$.
$3$ remainder $0$
:::step $3 \div 2$.
$1$ remainder $1$
:::step $1 \div 2$.
$0$ remainder $1$
:::answer $\ans{1101_2}$ (remainders from the last to the first)
Check: $8 + 4 + 0 + 1 = 13$. ✓
:::remember **Read the remainders from the bottom up.**
```

## Complements and signed numbers

```definition
- **1's complement** of a binary number: change every 0 to 1 and every 1 to 0.
- **2's complement** = 1's complement + 1. Shortcut: copy the bits from the right up to and including the first 1, then invert all the rest.
- In **2's complement** form, an $n$-bit number has its **MSB as the sign** (0 positive, 1 negative); its value is $-b_{n-1}2^{n-1} + \sum_{i=0}^{n-2} b_i2^i$. Range: $-2^{n-1}$ to $2^{n-1} - 1$ (for 8 bits, −128 to +127).
- Subtraction $A - B$ = $A$ + (2's complement of $B$), ignoring the final carry.
- 9's and 10's complements are the decimal versions (10's = 9's + 1).
```

```example Worked example 3: reading a 2's complement number
What decimal number does the 8-bit 2's complement number 11100101 represent?
:::given $\given{11100101}$ (MSB 1: negative)
:::find value
:::idea A 1 in front means negative: this bit counts −128, all others plus.
:::step Take the 2's complement to get the size: invert.
$00011010$
:::step Add 1.
$00011011$
:::step Convert.
$16 + 8 + 2 + 1 = 27$
:::answer $\ans{-27}$
Check with weights: $-128 + 64 + 32 + 4 + 1 = -27$. ✓
:::remember **Invert + 1 gives the size.**
```

## Codes

```remember
- **BCD (8421)**: each decimal digit as 4 bits, 0000 to 1001. The six codes **1010 to 1111 are invalid**. Example: $59 = 0101\ 1001$ in BCD.
- **Excess-3**: BCD + 3 (0011); self-complementing.
- **Gray code**: successive values differ in **one bit only** (used in shaft encoders, K-map ordering). Binary → Gray: MSB same, then each Gray bit = XOR of adjacent binary bits.
- **ASCII**: 7-bit code for characters.
- **Parity bit**: added to make the number of 1s even (even parity) or odd (odd parity), to detect single-bit errors.
```

## How the exam asks it

- Place values; conversions by repeated division (integers) and multiplication (fractions).
- Hex = 4 bits, octal = 3 bits per digit.
- 2's complement = invert + 1; MSB is the sign; 8 bits: −128 to +127.
- BCD uses 0000–1001 only; Gray code changes one bit at a time.

**Typical GATE-style question:** The 2's complement of the 8-bit number 0000 0110 (decimal 6) is (A) 1111 1001 (B) 1111 1010 (C) 1000 0110 (D) 0000 0101. Answer: (B)
