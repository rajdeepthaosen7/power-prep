**Answer: (B) 7.**

### The idea, as a story
In the 1970s each firm had its own network: an IBM machine couldn't talk with a DEC machine. The standards office **ISO** drew a common plan (1984): cut the big job into **seven** small ones, one above the other. Each layer only talks to its neighbours. If you change the cable, the e-mail program doesn't notice.

OSI = **O**pen **S**ystems **I**nterconnection.

### This question
→ **7**. Option **(B)**.

### Why not the others
- **(C) 4**: the **TCP/IP** model, which the internet really uses. The main trap. (Some books draw it with **5**: option (D).)
- **(A) 6**: nobody's.

### The seven, from below
**P**hysical, **D**ata link, **N**etwork, **T**ransport, **S**ession, **P**resentation, **A**pplication

*"**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way."*

### What does each do?
| No. | Does |
|---|---|
| 7 application | HTTP, SMTP, DNS |
| 6 presentation | encryption, compression, format |
| 5 session | opens and closes the talk |
| 4 transport | end to end, safe arrival: TCP, UDP |
| 3 network | finds the way: IP |
| 2 data link | from one device to the next: MAC |
| 1 physical | volts, light, plugs |

In TCP/IP the layers 5 to 7 are put together.

```remember
**OSI 7** (theory), **TCP/IP 4** (practice). "Please do not throw sausage pizza away."
```
