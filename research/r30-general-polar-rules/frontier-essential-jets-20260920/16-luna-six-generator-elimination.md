# Luna exact check: complete six-generator presentation

20 September 2026. Exact elimination at
`main@80a7537dbed078e1aee046d6de49cb106cb0a781`. This is an algebra
presentation check only; it makes no JC2 claim and does not complete the
global coefficient-adapter theorem.

## Complete kernel

Let phi map C[H,K,L,U,V,W] to C[x,y] by
`H=y^2-x^3-2x`, `K=xH-1`, `L=xK^2`, `U=yK^3`, `V=yHK`, `W=yH^2`.
Exact lexicographic elimination of x,y gives `ker(phi)=(r1,...,r8)`:

```text
r1 = K*U - L*V + U
r2 = H*V - K*W
r3 = H*U + K*V - L*W
r4 = H*L - K^3 - K^2
r5 = H*K^6 + 2*K^4*L + L^3 - U^2
r6 = H^3*K^2 + 2*H*K^3 + 2*H*K^2 + K^2*L + 2*K*L + L - V^2
r7 = H^4*K + 2*H^2*K^2 + 2*H^2*K + K^4 + 3*K^3 + 3*K^2 + K - V*W
r8 = H^5 + 2*H^3*K + 2*H^3 + H*K^3 + 3*H*K^2 + 3*H*K + H - W^2
```

The last three are the expanded V2, WV, and W2 identities; r5 is the
exact U2 identity. Every relation is visibly satisfied by the source
substitution, and the checker proves the reverse inclusion by reducing all
46 generators of the lexicographic elimination basis modulo these eight.

## Boundary and collision consequences

On `E=V(H,K)`, the presentation reduces exactly to
`S/(H,K) = C[V,W]/(W^2,VW)`, with `L=V^2` and `U=V^3`.
Thus the reduced boundary is the V-line, while the nilpotent W-layer is
supported at V=0. The completed local ring at that point is consistent
with `C[[t,s]]/(t*s^3)` after regular surface coordinates are chosen.

The residual K=0 component (the C-curve away from E) has
`L=U=V=0` and `W^2=H*(1+H^2)^2`. Its normalization is
`H=z^2`, `W=z*(1+z^4)`, with the conductor/infinity issue retained in the
non-polynomial inverse to `z=W/(1+H^2)`.

The residual H=0 component C_H lies on
`H=V=W=0`, `K=-1`, `U^2=L^3+2L`. It is disjoint from E (K=0); the
C-component meets E only at V=0. These equations include the exceptional
specializations exactly.

## What remains uncertified

The elimination result removes uncertainty about the defining ideal of S,
so a global coefficient-adapter argument may now work in this explicit
quotient. It does not supply normalization maps at infinity, the conductor
restriction lattice for C and C_H, or target-infinity gluing. In
particular it does not prove that every section has coefficients in a
claimed polynomial C[V]-module, nor boundary constancy for a Keller pair.

**First unsupported implication:** passing from this presentation and its
local V=0 equations to a global conductor/infinity coefficient adapter.

## Reproducible checker

`check_hk_elimination.py` invokes Singular 4.4.1 in characteristic zero,
constructs the source equations, eliminates x,y, and checks both ideal
inclusions. Expected output: `PASS_EXACT_SIX_GENERATOR_KERNEL`.
