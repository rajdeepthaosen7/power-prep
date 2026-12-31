**Answer: (D) Compiler.**

### The idea, as a story
A speech in Japanese. Two ways to translate:

- The **translator** takes the whole text home, works, and brings the finished Assamese book. It took long, but then everybody reads fast. → **compiler**
- The **interpreter** stands beside the speaker: a sentence, translated, a sentence, translated. You start at once, but it's always slower. → **interpreter**

### This question
*Whole program at once* → **Compiler**. Option **(D)**.

### Why not the others
- **(A) Interpreter**: line by line. The main trap.
- **(B) Assembler**: translates **assembly** language (MOV A, B) into machine code.
- **(C) Loader**: carries the finished program into the memory. It translates nothing.

### Compare
| | Compiler | Interpreter |
|---|---|---|
| errors | all in a list at the end | stops at the **first** |
| running | fast | slow |
| makes a file (.exe)? | yes | no |
| examples | C, C++ | Python, JavaScript |

**Java** does both: compiled to *bytecode*, then run by the JVM.

### The whole way of a program
source code → **compiler** → object code → **linker** (joins the libraries) → **loader** → runs

### Levels of language
machine (0, 1) → assembly (mnemonics) → high-level (C, Java) → 4GL (SQL)

```remember
Whole book = **compiler**. Sentence by sentence = **interpreter**. MOV = assembler.
```
