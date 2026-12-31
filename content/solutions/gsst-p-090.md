**Answer: (A) 128.**

### The idea, as a story
When the internet was small, somebody chose **32** bits for the address: $2^{32} = 4.3$ thousand million. "Enough for ever!" Then came phones, watches, fridges; and there are eight thousand million people. In 2011 the last large block was given away. The new one was made with room to spare: **128** bits: $2^{128}$ = a number with 39 digits. Every grain of sand could have its own address.

### This question
**IPv6** → **128 bits**. Option **(A)**.

### Why not the others
- **(B) 32**: IPv**4**. The main trap.
- **(C) 64**: half of it; the first 64 bits name the network, the last 64 the device.
- **(D) 256**: length of an encryption key (AES-256).

It's **four** times as long as IPv4 in bits; the number of addresses isn't four times, but $2^{96}$ times as large!

### How are they written?
| | Look | Parts |
|---|---|---|
| IPv4 | 192.168.1.1 | 4 × 8 bits, **decimal**, dots |
| IPv6 | 2001:db8::1 | 8 × 16 bits, **hexadecimal**, colons |

In IPv4 no part can be more than **255**. "192.300.1.1" is wrong at first sight: a favourite question.

### And MAC?
**48** bits, burnt into the network card: 6 pairs of hex digits.

```remember
v4 = **32**, v6 = **128**, MAC = **48** bits.
```
