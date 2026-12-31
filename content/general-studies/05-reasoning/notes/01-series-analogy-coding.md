A series question is a small detective story. Somebody made the numbers with a rule and then hid the rule. You don't need to be clever. You need to **ask the same questions in the same order**, as a good detective does. In this lesson Ila, a trainee in a police station, learns the order from her senior, Inspector Dutta.

## Part 1: The first question, "how big is each step?"

> Dutta writes: 2, 6, 12, 20, 30, ?
>
> "Don't look at the numbers," he says. "Look at the **gaps**."

The gaps are 4, 6, 8, 10. Now it is easy: the next gap is 12, so 42.

Why gaps first? Because most people who make such questions start from a simple rule on the gaps. If the gaps don't speak, take the **gaps of the gaps**.

```example The missing first number (AEGCL 2023)
?, 19, 37, 61, 91, 127, 169
:::given six numbers, the first one hidden
:::find the first number
:::idea The rule is the same in both directions. Find the gaps and then walk back.
:::step Gaps from 19 onwards.
18, 24, 30, 36, 42
:::step The gaps grow by 6 each time. So the one before 18 is 12.
12
:::step Walk back from 19.
19 − 12 = 7
:::answer **7**
:::remember If the hidden number is at the start, go backwards. Don't be afraid of it.
```

APGCL 2023 gave a falling one: **17, 13, 11, 7, 5, ?** The gaps are 4, 2, 4, 2, so the next is 4 and the answer is **1**. *These numbers are also primes, and by that rule the next would be 3. But 3 was not in the options.* When two rules fit, **the options decide**.

## Part 2: The gaps run too fast

> Next: 4, 9, 19, 39, ?
>
> Ila takes the gaps: 5, 10, 20. "They double!"
>
> "Then the numbers themselves are being doubled by somebody," says Dutta. "Check."

4 × 2 + 1 = 9. 9 × 2 + 1 = 19. 19 × 2 + 1 = 39. So the next is **79** (APGCL 2023).

This is the second question: **does each number come from the one before by × and a small + or −?** You ask it when the numbers become about double or triple each time.

```example Double and something (AEGCL 2023)
12, 32, 72, 152, ?, 632
:::given a series with one hole
:::find the missing number
:::idea The numbers are a little more than double each time. So guess ×2 and see how much is left over.
:::step 12 × 2 = 24, and 32 is 8 more.
+8
:::step 32 × 2 = 64, and 72 is 8 more. The same.
rule: ×2 + 8
:::step 152 × 2 + 8
312
:::step Check with the last: 312 × 2 + 8.
632 ✓
:::answer **312**
:::remember When a number is given *after* the hole, always use it to check. It is free.
```

## Part 3: The numbers that talk to their neighbours

> 5, 3, 8, 11, ?, 30.
>
> The gaps are −2, 5, 3. Nothing. Doubling? No.

Third question: **is each number made from the two before it?** 5 + 3 = 8. 3 + 8 = 11. So 8 + 11 = **19**, and 11 + 19 = 30 ✓ (AEGCL 2023).

*A sign to notice:* the series goes down a little at the start, and then grows quietly.

## Part 4: The strange families

Sometimes the numbers belong to a family, and you either recognise the family or you don't.

- **Squares**: 1, 4, 9, 16, 25. Often dressed up: 2, 5, 10, 17, 26 is *square plus one*.
- **Cubes**: 1, 8, 27, 64, 125, 216, 343.
- **Primes** (nothing divides them): 7, 11, 13, 17, 19, **23** (APGCL 2023).
- **Two series in one**: 5, 10, 8, 16, 14, 28. Read it as a dance: ×2, −2, ×2, −2.

And one that surprised everyone in 2023:

> 17, 44, 62, 53, ?
>
> No order at all! Up, up, down.

When numbers have **no order**, the secret is *inside* each number. 1 + 7 = 8. 4 + 4 = 8. 6 + 2 = 8. 5 + 3 = 8. So the next is the one whose digits add to 8: **26**.

> **Ila's card, in order:** gaps → times → two before → family → inside the digits.

## Part 5: Letters are only numbers in a costume

A is 1, B is 2, up to Z, 26. You can't count from A each time, so keep five pegs in the wall: **E J O T Y = 5, 10, 15, 20, 25.** R? It is two before T, so 18.

> "And after Z?" 
>
> "It is a round track, like a clock. After Z comes A again."

```example Two letters jump together (AEGCL 2023)
LNPR : TVXZ :: NPRT : ? Options: FHJL, FLJH, VXZB, JLHF
:::given the first pair, and NPRT
:::find its partner
:::idea See how far each letter jumped in the first pair. Do the same jump.
:::step L (12) to T (20).
+8
:::step N to V, P to X, R to Z. All +8.
rule: +8
:::step N → V, P → X, R → Z, and T (20) + 8 = 28. The track has 26, so 28 − 26 = 2.
B
:::answer **VXZB**
:::remember Only one option begins with V. Often the first letter is enough.
```

In **EGIK : FILO :: FHJL : ?** the jump is not equal. E→F is 1, G→I is 2, I→L is 3, K→O is 4. Each letter jumps one more than the last. So F, H, J, L become G, J, M, P: **GJMP** (AEGCL 2023).

**Three letters together: read the columns.** KUZ, MOX, OIV, QET, ? looks mad. Put them one below the other and read **down**:

- First letters: K, M, O, Q → go up by 2 → **S**
- Second: U, O, I, E → the vowels *backwards* → **A**
- Third: Z, X, V, T → go down by 2 → **R**

**SAR** (APGCL 2023). The small square of EI 2024 is the same: P M J / Y V S / H E ? Each row goes back by 3, so **B**.

## Part 6: Pairs with the same relation

> *Light : Sun :: Heat : ?*

Don't look for a word that "goes with" heat. Many words go with heat. **Make a sentence from the first pair, and then put the second into the same sentence.**

"Light **comes from** the Sun." "Heat **comes from** ... **Fire**."

Now all the APSC ones fall:

- An odometer **measures** mileage. A compass **tells** ... **direction**.
- Bacteria are **seen through** a microscope. The Moon ... through a **telescope**.
- A pen is the **tool of** a poet. A needle ... of a **tailor**. (*Thread* and *sewing* also go with a needle, but they don't fit the sentence.)
- Exercise **is done in** a gym. Eating ... in a **restaurant**.
- An optimist is **by nature** cheerful. A pessimist ... **gloomy**.
- 27 and 125 are the **cubes of** 3 and 5. 64 is the cube of 4, and its partner is the cube of **6**: **216**. *(The number jumps by 2 each time: 3 to 5, 4 to 6.)*

```example Make the sentence tight
Pen : Poet :: Needle : ? (Thread, Button, Sewing, Tailor)
:::given pen and poet
:::find the partner of needle
:::idea A loose sentence lets in many answers. Make it tight until only one can pass.
:::step Loose: "A pen goes with a poet." Then thread, button and sewing also go with a needle.
too loose
:::step Tight: "A pen is the tool of the **person** called a poet."
a person is needed
:::step The only person among the options is the tailor.
Tailor
:::answer **Tailor**
:::remember If two options seem right, your sentence is loose. Add one more word to it.
```

## Part 7: Secret writing

Two friends in a class pass notes. The teacher must not read them. So they hide the words. There are only a few ways children (and examiners) do this.

**1. Push every letter.** NOIDA becomes OPJEB: each letter moves one step. So DELHI becomes **EFMIJ** (AEGCL 2023). Write the push below each letter: +1 +1 +1 +1 +1. If the pushes are not equal, look for a pattern in them, or for letters exchanged by the mirror, A↔Z, B↔Y. *Mirror pairs always add to 27.*

**2. Write it backwards.** PLUMBER : REBMULP. So LABREV read backwards is **VERBAL** (AEGCL 2023).

**3. Change the names of things.** This one is a trap for the mind.

```example The colour of grass (AEGCL 2023)
If air is called green, green is called red, red is called sea, sea is called blue, blue is called water and water is called pink, what is the colour of grass?
:::given a list: thing → its new name
:::find what these people would *say* for the colour of grass
:::idea First answer the question in the real world. Only then look at the list, **once**.
:::step Real world: grass is green.
green
:::step In the list: green is *called* red.
red
:::step Stop here. Don't go from red to sea.
one step only
:::answer **Red**
:::remember Real answer first. Then **one** step in the list.
```

## Part 8: Put it in order

*Infection, Consultation, Doctor, Treatment, Recovery.* Don't arrange words. **Tell it as your own day.** You catch an infection. You go to a doctor. You consult. You get treatment. You recover. So 1, 3, 2, 4, 5 (AEGCL 2023).

## Short summary for the exam

```remember
- **Series, in this order:** gaps → gaps of gaps → ×2 + k → sum of the two before → squares, cubes, primes → sum of digits.
- Two rules fit? **The options decide.** A number after the hole is a free check.
- No order at all → look inside the digits (17, 44, 62, 53, **26**).
- Letters: **EJOTY** = 5, 10, 15, 20, 25. After Z comes A. Mirror pairs add to 27.
- Groups of letters: write one below the other and read **down**.
- Analogy: make a **tight sentence** from the first pair and use it again.
- Code: find the push for each letter; or backwards; or changed names (real answer first, then one step).
- Order: tell it as your own day.
```

**Typical APSC question:** Find the next number: 2, 6, 12, 20, 30, ? (A) 40 (B) 42 (C) 44 (D) 36. Answer: (B); the gaps are 4, 6, 8, 10, 12.
