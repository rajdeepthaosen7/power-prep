## Two magnetic fields in one machine

At no load, only the **field winding** makes flux. This main flux goes straight across from each N pole to the next S pole, evenly spread under the pole faces. The line exactly midway between two poles, where a conductor cuts no flux, is the **magnetic neutral axis (MNA)**. At no load it coincides with the **geometrical neutral axis (GNA)**, the line drawn midway between the poles. The brushes are placed so that they short the coils lying on this axis, where the coil emf is zero.

When the machine is loaded, the **armature** carries current too. A current-carrying armature is itself an electromagnet: it makes its own flux, called the **armature flux**. Its axis lies along the brush axis, i.e. at 90° (electrical) to the main field.

```definition
**Armature reaction** is the effect of the armature flux on the main field flux.
```

## The two effects of armature reaction

Add the two fluxes under a pole: on one half of each pole face the armature flux **helps** the main flux, on the other half it **opposes** it.

1. **Cross-magnetising (distorting) effect.** The flux is crowded towards one tip of each pole and thinned at the other. The resultant field is twisted, so the **magnetic neutral axis shifts**:
   - in a **generator**, forward (in the direction of rotation);
   - in a **motor**, backward (against the direction of rotation).
2. **Demagnetising effect.** The crowded tip saturates, so it cannot gain as much flux as the other tip loses. Net result: the total flux per pole **falls a little**. (If the brushes are shifted off the neutral axis, part of the armature mmf directly opposes the main field and the demagnetising effect becomes larger.)

```remember
- Armature reaction **distorts** the field and **weakens** it.
- Weaker flux → generator voltage falls a little on load; motor speed rises a little on load.
- The neutral axis moves **forward in a generator, backward in a motor**.
```

## Calculating the armature ampere-turns

If the brushes are shifted by $\theta_m$ **mechanical degrees** from the GNA (usually to follow the MNA), the armature ampere-turns split into two parts:

```formula
$$\text{Demagnetising AT per pole} = Z\,I_c\,\frac{\theta_m}{360}$$
$$\text{Cross-magnetising AT per pole} = Z\,I_c\left(\frac{1}{2P} - \frac{\theta_m}{360}\right)$$
$Z$ = total conductors, $I_c$ = current in **one conductor** $= I_a/A$, $P$ = poles.
```

```example Demagnetising AT (APDCL question)
:::given
4-pole wave-wound armature, 880 conductors, delivers 120 A; brushes shifted 3° (mechanical).
:::find
Demagnetising AT per pole.
:::step Paths (wave)
$A = 2$
:::step Conductor current
$I_c = 120/2 = 60$ A
:::step $\theta_m/360 = 3/360$
$1/120$
:::step $Z I_c = 880\times60$
$52800$
:::step Divide by 120
$52800/120 = 440$
:::answer
440 AT per pole. (Using 120 A instead of 60 A would give the wrong 880.)
```

```example Cross-magnetising AT
:::given
Same machine.
:::find
Cross-magnetising AT per pole.
:::step $\dfrac{1}{2P} = \dfrac18$
$0.125$
:::step $\theta_m/360 = 1/120$
$0.00833$
:::step Bracket
$0.125 - 0.00833 = 0.1167$
:::step Times $ZI_c = 52800$
$52800\times0.1167 = 6160$
:::answer
6160 AT per pole.
```

## Commutation: why brushes spark

**Commutation** is the reversal of current in a coil while its two ends are shorted by a brush. In the short time $T_c$ (a millisecond or so) the coil current must change from $+I_c$ to $-I_c$.

But the coil has **self-inductance** $L$. A changing current induces a **reactance voltage** $L\,\dfrac{2I_c}{T_c}$ that opposes the change. If the current has not fully reversed when the segment leaves the brush, the leftover current jumps across as a **spark**. Sparking burns the commutator and brushes.

Two cures:
- **Resistance commutation:** use carbon brushes (high contact resistance), which force the current to divide properly.
- **EMF (voltage) commutation:** induce in the commutating coil a small emf that **cancels** the reactance voltage. This is done by shifting brushes (old method) or, better, by **interpoles**.

## Interpoles (commutating poles)

```definition
**Interpoles** are small, narrow poles fixed to the yoke **midway between** the main poles. Their winding is in **series with the armature**.
```

- They act only on the coils under commutation (in the neutral zone).
- They **neutralise the armature reaction in the commutating zone** and induce an emf that cancels the reactance voltage → **sparkless commutation**.
- Because they carry armature current, their strength rises with load automatically, exactly as needed.
- Polarity: in a **generator**, an interpole has the polarity of the **next main pole ahead** (in the direction of rotation); in a **motor**, of the **main pole just behind**.

## Compensating winding

```definition
A **compensating winding** is placed in slots cut in the **faces of the main poles** and connected in **series with the armature**, with current opposite to the armature conductors facing it.
```

- It cancels the armature reaction **under the pole faces**, so the field is no longer distorted.
- Without it, in a large machine with a heavy or suddenly changing load, the distorted field raises the voltage between adjacent commutator segments under the crowded pole tip. This can strike an arc right round the commutator: **flashover**. The compensating winding prevents it.
- It is costly, so it is used only in **large** machines and in machines with heavy, fluctuating loads (rolling mills).

```formula
| | Interpoles | Compensating winding |
|---|---|---|
| Where | between main poles (on the yoke) | in slots in the main pole faces |
| Connected | in series with armature | in series with armature |
| Cancels armature reaction | in the commutating zone only | under the pole faces |
| Main purpose | **sparkless commutation** | prevent **flashover**, keep field undistorted |
| Used in | almost all DC machines | large / heavy-duty machines only |
```

## When a motor becomes a generator

Interpoles, compensating winding and any **series field** all carry **armature current**. If a machine changes from motor to generator (same direction of rotation, same terminal polarity), the armature current **reverses**. So all three reverse by themselves:
- interpole polarity becomes correct for generator action **without** any rewiring;
- a **differentially** compounded motor becomes a **cumulatively** compounded generator (and vice versa), because only the series field reversed.

## Quick revision

```remember
- Armature reaction: cross-magnetising (distortion, MNA shift) + demagnetising (flux falls).
- MNA moves forward in a generator, backward in a motor.
- Demag AT/pole $= ZI_c\theta_m/360$; cross AT/pole $= ZI_c(1/2P - \theta_m/360)$; $I_c = I_a/A$.
- Sparking comes from the reactance voltage during commutation.
- Interpoles → commutation (neutral zone). Compensating winding → flashover (under poles).
- Both are in series with the armature, so they self-adjust and self-reverse.
```

```watchout
- Use conductor current $I_c$, not $I_a$, in the AT formulas.
- Sparking at brushes → interpoles; flashover at commutator → compensating winding.
- $\theta_m$ is in **mechanical** degrees in these formulas.
```
