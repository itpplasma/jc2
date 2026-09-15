# R9-03 exhaustive sector partition

Status: worker-branch theorem partition; no project status promotion.

The partition is of **actual complete marked H6/U1 solutions**, not of an enlarged F-only source equation.

Let the current selected top root have state `(W,E,p)` and

```
Z=(p+1)E-W.
```

At a positive-defect exposed vertex put `L=m+n`, `B0=LW-p-1` and

```
w_c=(LE-1)/B0.
```

The finite marked pair determines an actual first event as the slope decreases from the current exposing interval toward `w_c`.

## Sector A: selected root has Z <= 0

This includes both `Z<0` and the equality boundary `Z=0`.

The complete-source equation for the original H6 top polynomial `M` proves that some **nonzero root of the same M** has positive defect. Select that root. This is an invertible coefficient translation of the SAME complete pair; the source, original polynomial image, all deck data and the U1 opposite endpoint are unchanged.

Transition:

```
A: Z<=0  --->  B: Z>0.
```

No division by `Z` and no local-pole argument occurs.

## Sector B: Z > 0

For every actual positive face normal `(-a,b)` with `D=bW-aE>0`, positive defect forces

```
T=(p+1)b-a>0.
```

Thus all three first-edge slope sectors enter the same complete face equation:

```
B_< : 0<theta<1,
B_= : theta=1,
B_> : theta>1.
```

At `theta=1`, primitivity gives `a=b=1` and necessarily `p>=1`, so `T=p>=1`. All tied terms are retained.

Zero coefficients form no additional genericity sector: a zero row is absent from the actual finite support and is never inverted; every nonzero tied row remains in the complete face.

## First-event partition inside B

The source-contact slope satisfies `W w_c-E=Z/B0>0`. Finite support and the nonzero source force a first actual event `w_*>=w_c`.

### B1: w_* = w_c — entered source contact

Then

```
D>0,
T>0,
Delta=(m+n)D-T=0,
J(H,K)=C t^p, C!=0
```

for the **complete tied faces**. This is exactly the entered positive-contact sector. The original marked pair and all transported marks are retained.

### B2: w_* > w_c — strict common-power face

Then `Delta>0`; the complete face bracket above the source vanishes. The two actual faces have

```
H=lambda Q^m,
K=mu Q^n
```

for one nonmonomial polynomial face

```
Q=delta^k t^l psi(delta^b t^a),
R=deg psi>=1,
W=l+aR,
E=k+bR,
D=bl-ak>0.
```

No primitive-effective-root hypothesis is made.

The complete source equation is

```
D V'-T(h'/h)V=C v^p,
rad(h)|V,
h=v^l psi(v^a),
C!=0.
```

It gives an exhaustive successor dichotomy.

#### B2a: lower-vertex successor

If

```
Z0=(p+1)k-l>0,
```

select the lower common vertex `(l,k)`. It remains positive defect and

```
k*l < E*W.
```

#### B2b: nonzero-root successor

Otherwise some nonzero root `gamma` of `h`, of its **actual multiplicity** `r`, satisfies

```
T r-D>0.
```

The exact recentered pullback gives

```
(W',E',p')=(D,r,T-1),
Z'=Tr-D>0,
rD<EW.
```

Repeated/nonprimitive content is retained directly in `r`; no root extraction or deck quotient is performed.

## Well-founded exhaustion

Use the lexicographic complexity

```
C=(b,EW),
```

where `b=1` only before the one-time Sector-A root switch and `b=0` afterward.

- A -> B strictly decreases `b`.
- B2a strictly decreases `EW`.
- B2b strictly decreases `EW`.
- B1 is terminal for this boundary lane and is the exact positive-contact interface.

Hence no cycle or infinite boundary chain exists. Every actual marked solution belongs to exactly one sign sector for `Z`; after the root switch, every first event is exactly contact or strict; every strict event has exactly the exhaustive next-choice alternative above. Therefore no `Z<=0`, slope `<=1`, zero-row, equality or nonprimitive sector remains as a renamed hypothesis.

## Endpoint partition is not needed

The actual opposite transition `s=t^-1` sends the source to exponent `-p-2` and the old positive normal to a mixed-sign weight. It is therefore not a reciprocal-slope H9 state transition. The successful partition stays at the same endpoint and transports the original opposite-end record as marked equations.

## Persistence decision

**FOLLOW THROUGH to proof audit and delivery.** All mission sectors are partitioned and routed. The remaining work is adversarial verification of the load-bearing source theorem scope, common-power lift, first-event argument, and exact contact handoff; any failed inference must be repaired before delivery.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
