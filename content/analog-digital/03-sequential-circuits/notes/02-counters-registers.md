## Counters

A counter is a group of flip-flops that steps through a fixed sequence of states, one step per clock pulse.

```definition
**Modulus (MOD):** the number of different states a counter goes through before repeating. $n$ flip-flops give at most $2^n$ states.
A MOD-$N$ counter divides the clock frequency by $N$: $f_{out} = f_{clk}/N$.
```

```remember
- **Cascading** counters **multiplies** their moduli: MOD-2 followed by MOD-5 = MOD-10 (decade counter, e.g. IC 7490).
- Flip-flops needed for MOD-$N$: smallest $n$ with $2^n \ge N$.
```

```example Cascaded counters
:::given
Three identical MOD-5 counters in cascade.
:::find
Overall modulus.
:::idea The second counter moves once for each full round of the first.
:::step Moduli multiply
$5\times5\times5$
:::answer
**MOD-125.**
:::remember **Cascade: moduli multiply.**
```

## Asynchronous (ripple) counter

Only the first flip-flop gets the clock; each later flip-flop is clocked by the output of the previous one. The change "ripples" through.

```formula
Worst-case settling time $= n\,t_{pd}$ ($n$ stages).
$$f_{max} = \frac{1}{n\,t_{pd}}$$
```

```example Maximum clock of a ripple counter
:::given
4-stage ripple counter; each flip-flop delay 20 ns.
:::find
Maximum clock frequency.
:::idea The carry runs from stage to stage, like falling dominoes. The next clock must wait.
:::step Total delay $= 4\times20$
$80$ ns
:::step $f_{max} = 1/80$ ns
$12.5$ MHz
:::answer
**12.5 MHz.**
:::remember **f_max = 1/(n·t).** Synchronous: only one delay.
```

![A 3-bit ripple counter counting 0 to 7](fig:ad3-ripple)

## Synchronous counter

All flip-flops share the same clock, so they switch together. Faster ($f_{max}$ set by one flip-flop delay plus the gate delay), but needs more logic. Designed with excitation tables.

## Reading counter outputs

```example 16-bit counter with ORed MSBs
:::given
16-bit synchronous up-counter; the two MSBs are ORed to give Y; Y is high for 24 ms in each period.
:::find
Clock frequency.
:::idea The two highest bits are both 0 only in the first quarter of the count.
:::step Y = 0 only when both MSBs are 0: first quarter of the count. Y high for
$\tfrac34\times2^{16} = 49\,152$ clock periods
:::step $49152\,T = 24$ ms → $f = 49152/0.024$
$2.048\times10^6$ Hz
:::answer
**$f_{CLK} \approx 2.05$ MHz.**
:::remember **Y high: ¾ of 2¹⁶ clocks.**
```

## Shift registers

A chain of D flip-flops, each passing its bit to the next on every clock.

| Type | In | Out |
|---|---|---|
| SISO | serial | serial (delay line) |
| SIPO | serial | parallel (serial-to-parallel) |
| PISO | parallel | serial |
| PIPO | parallel | parallel (storage) |

An $n$-bit SISO register delays data by $n$ clock periods.

```definition
**Shift-register counters:**
- **Ring counter:** last output fed back to the first input; one 1 circulates. $n$ flip-flops → **MOD-$n$**.
- **Johnson (twisted ring) counter:** **inverted** last output fed back. $n$ flip-flops → **MOD-$2n$**.
```

## Sequence detectors (state machines)

A sequence detector watches a serial input and outputs 1 when a given pattern appears. With **overlapping** allowed, the end of one match can be the start of the next.

```example Detecting 101 with overlap
:::given
Input bits 1,1,0,1,0,0,1,1,0,1,0,1,1,0; output after each group of 3 bits (12 outputs).
:::find
Output sequence.
:::idea Slide a window of three bits over the stream. A 1 can end one hit and begin the next.
:::step 3-bit windows
110, 101, 010, 100, 001, 011, 110, 101, 010, 101, 011, 110
:::step Output 1 for each 101
0,1,0,0,0,0,0,1,0,1,0,0
:::answer
**0,1,0,0,0,0,0,1,0,1,0,0** (three detections; the last two overlap).
:::remember **Overlap: do not start afresh after a hit.**
```

```remember
- **Moore machine:** output depends only on the present state.
- **Mealy machine:** output depends on state **and** input (usually needs fewer states).
```

## How the exam asks it

```remember
- An n-bit counter has up to $2^n$ states; a mod-N counter needs $\lceil\log_2 N\rceil$ flip-flops.
- Each ripple stage divides the frequency by 2.
- Ripple counter delay = n × one flip-flop delay; a synchronous counter's delay is one flip-flop delay.
- Ring counter with n flip-flops: n states; Johnson (twisted-ring) counter: 2n states.
```

**Typical GATE-style question:** A 4-bit Johnson counter has (A) 4 states (B) 8 states (C) 16 states (D) 15 states. Answer: (B)
