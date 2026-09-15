# R9-03 lemma: higher spectral rows cannot re-enter a downward slope sweep

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## Statement

Let `(W,E)` be a currently exposed coefficient/spectral vertex for the weight

```
phi_w(j,eta)=w*j-eta,
w>0.
```

Assume it is strictly exposed at some slope `w0`. Let `(j,eta)` be any competing actual row with

```
j>W.
```

Then `(j,eta)` cannot tie or overtake `(W,E)` at any smaller slope `0<w<w0`.

Therefore when R9-03 sweeps the slope downward from an exposing interval, every **new** first face has the current vertex as its maximal spectral-degree endpoint and extends only to rows `j<W`.

## Proof

At `w0`, strict exposure means

```
phi_w0(W,E) > phi_w0(j,eta).
```

The difference is

```
Phi(w)
 = phi_w(W,E)-phi_w(j,eta)
 = (eta-E)-(j-W)w.                              (1)
```

Since `j-W>0`, `Phi(w)` strictly **increases** as `w` decreases. Hence for every `0<w<w0`,

```
Phi(w)>Phi(w0)>0.                               (2)
```

So the higher row never ties or overtakes. QED.

## Consequences

1. After a lower-endpoint slide, old higher spectral rows remain in the complete pair but are forever below the selected vertex during the continued downward sweep. They need not be deleted and cannot create a later face.
2. Local finiteness of future breaks needs only the infinite lower tail; the bound

```
(E-eta_j)/(W-j) <= E/(W-j)
```

leaves finitely many `j<W` capable of a tie at or above a positive threshold.
3. Every strict first face encountered in the sweep has the old vertex as its maximal `t` exponent. Hence the hypotheses of `r9-03-common-power-lift-20260915.md` are preserved after every slide.
4. A root lift resets the current spectral variable: the selected face becomes the top spectral row of the new chart, so the same orientation starts again automatically.

## Persistence decision

**FOLLOW THROUGH.** The face orientation required by the common-power lift survives every transition. Proceed to the consolidated adversarial audit and final delivery.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
