## Switching an AC source onto an RL circuit

A sinusoidal source $v = V_m\sin(\omega t + \theta)$ is switched onto series R–L at $t = 0$ (initial current zero). The angle $\theta$ tells **where on the voltage wave** the switch closes.

The solution is the steady-state AC current plus a decaying term that makes the total start at zero:

```formula
$$i(t) = \frac{V_m}{Z}\sin(\omega t + \theta - \phi) - \frac{V_m}{Z}\sin(\theta - \phi)\,e^{-Rt/L}$$
$$Z = \sqrt{R^2 + \omega^2L^2}, \qquad \phi = \tan^{-1}\frac{\omega L}{R}$$
```

The second term is the **DC offset**. Its size depends on $\sin(\theta - \phi)$:

```remember
- **No DC offset** when $\theta = \phi$: the switch closes exactly where the steady current would be passing through zero anyway.
- **Maximum DC offset** when $\theta - \phi = \pm90^\circ$. For a highly inductive circuit ($\phi \approx 90^\circ$) this means closing at **voltage zero** ($\theta \approx 0$ or 180°).
- With maximum offset and a small $R/L$, the first current peak is nearly **twice** the steady AC peak (the **doubling effect**). This is why circuit breakers have a **making current** rating ≈ 2.55 × rms breaking current.
```

```example Angle for maximum DC offset
:::given
$R = 3.77\ \Omega$, $L = 10$ mH, $v = 150\sin(377t + \theta)$.
:::find
$\theta$ for no offset and for maximum offset.
:::step $\omega L = 377\times0.01$
$3.77\ \Omega$
:::step $\phi = \tan^{-1}(3.77/3.77)$
$45^\circ$
:::step No offset: $\theta = \phi$
$45^\circ$
:::step Maximum: $\theta = \phi - 90^\circ$
$-45^\circ$ (or $\phi + 90^\circ = 135^\circ$)
:::answer
No offset at 45°; maximum offset at −45° (or 135°).
```

## The same idea elsewhere

```remember
- **Power system faults:** a fault on a line behaves like closing an RL circuit; the asymmetric fault current is this DC offset (Power Systems, symmetrical faults).
- **Transformer inrush:** switching a transformer at voltage zero makes the core flux swing to nearly twice its normal peak (the flux version of the doubling effect), saturating the core.
- **Capacitor switching:** an AC source switched onto a capacitor at voltage peak gives a huge current spike (capacitor voltage cannot jump).
```

## How the exam asks it

```remember
- DC offset $\propto \sin(\theta - \phi)$, decays with $\tau = L/R$.
- No offset at $\theta = \phi$; maximum at $\theta - \phi = \pm90^\circ$.
- Doubling effect: first peak up to 2× steady peak.
```

```watchout
- $\phi$ is the circuit's impedance angle; $\theta$ is the switching angle on the voltage wave.
```

**Typical GATE-style question:** An RL circuit is switched onto $V_m\sin(\omega t + \theta)$. There is no transient if the switching angle θ equals (A) 0 (B) 90° (C) the impedance angle $\phi = \tan^{-1}(\omega L/R)$ (D) 180°. Answer: (C).
