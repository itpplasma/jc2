# R9-03 source ledger: exact H9 boundary dictionary

Base truth read at `main` SHA `2eee20e8262c66033c8242ba76061f175d71436d`. This is a worker reconstruction; no project status is promoted.

## 1. Literal H6/U1 spectral chart and inverse marking

For an actual H6 corner with primitive normal `(rho,-h)`, `rho>h>=1`, use U1's spectral chart

```
x = u t^rho,   y = t^(-h),   p = rho-h-1 >= 0,
F = M(u)^m t^(mW) + lower,
G = M(u)^n t^(nW) + lower,
J_(u,t)(F,G) = -h*kappa t^p,
```

where `1<m<n`, `gcd(m,n)=1`,

```
M(u)=u^r0 product_i (u^h-lambda_i)^e_i,
W=rho*r0-h*s0>0.
```

The original polynomial monomial `x^i y^q` maps injectively to `u^i t^j` with

```
j=rho*i-h*q,
q=(rho*i-j)/h in Z_{>=0}.
```

The inverse polynomial marking is therefore not deck invariance alone: every retained monomial must satisfy the nonnegative inverse exponent and all transported source rectangle/face inequalities. This exact marked image is carried through every local transition below.

The deck group is `mu_h`. In `(u,t)` coordinates a deck element `zeta^h=1` acts as

```
(u,t) -> (zeta^(-rho) u, zeta t).
```

Thus the pulled-back scalar source has deck character `zeta^p`. No quotient by a deck subgroup is used in this lane; hence this source character is never projected away.

## 2. Root defect Z

Choose an actual root `alpha` of `M` and put

```
E = ord_alpha M >= 1,
Z = (p+1)E-W.
```

This `Z` is the H9 positive-defect variable of the R7 continuation, not a GGV ODE variable. At the toric root `alpha=0`, `E=r0` and

```
Z = (rho-h)r0-(rho*r0-h*s0)=h(s0-r0)<0.
```

So the toric root is always a negative-defect root.

## 3. Actual joint first-edge slope

At the chosen root set `delta=u-alpha`. For the complete pair write lower rows

```
F = sum_i f_i(delta) t^i,   nu_i=ord_delta f_i,
G = sum_j g_j(delta) t^j,   eta_j=ord_delta g_j,
```

with top data `(mW,mE)` and `(nW,nE)`. The attained joint slope is

```
theta = max { (mE-nu_i)/(mW-i), (nE-eta_j)/(nW-j) }
```

over every nonzero lower row with positive denominator; an empty set is `-infinity`. If an actual first edge has primitive normal `(-a,b)`, `a,b>0`, then `theta=b/a` and

```
D=bW-aE,
T=(p+1)b-a,
Delta=(m+n)D-T.
```

`D>0` is the positive face weight condition. The source-weight comparison gives `Delta>=0`. `Delta=0` is a source-contact face and must retain the complete inhomogeneous bracket. If `Delta>0`, the two complete faces commute and unique factorization with `gcd(m,n)=1` gives scalar multiples of `Q^m,Q^n` for one actual nonmonomial polynomial face `Q`.

Endpoint reversal is not used and no reciprocal-slope rule is assumed.

## 4. Nonprimitive effective root

For a strict common face write

```
Q = delta^k t^l psi(delta^b t^a),
psi(0)!=0,
W=l+aR,
E=k+bR,
D=bl-ak>0.
```

Equivalently one may factor `Q=B^g`, where `g` is the gcd of all prime multiplicities of `Q`; then `B` is primitive and `g|E,W`. The integer `g` is an effective-root content, not implied to be one by `gcd(m,n)=1` and not identified with the H6 deck degree `h`.

This lane does not descend through `B^(1/g)` or through any deck quotient. The complete source equation below is written directly for `Q`, so nonprimitive indices and all fibre multiplicities remain present.

## 5. Complete source equation at a strict face

In angular coordinates

```
delta=tau^(-a),
t=tau^b v,
h(v)=v^l psi(v^a),
```

the complete-source extraction yields a polynomial `V`, divisible by `rad(h)`, with

```
D V' - T (h'/h) V = C v^p,   C!=0.            (S)
```

No positive old approximate-root digit valuation is assumed. Every lower/negative mode remains in the complete pair; commuting corrections are auxiliary rational identities and never replace the marked `G`.

For a nonzero root `gamma` of `h` of multiplicity `r`, the exact recentered transition

```
delta=tau^(-a),
t=tau^b (gamma+delta_new)
```

updates the exposed source state to

```
(W',E',p')=(D,r,T-1).
```

The original pair is still exactly `(F_original o Phi,G_original o Phi)` for the composite injective pullback `Phi`; all polynomial-image marks and U1 endpoint equations are transported by that same `Phi`.

## 6. Opposite endpoint record

U1's opposite-end datum is an independent record

```
E_-=(ell=ord_t F, A_-=[t^ell]F, div(A_-), allowed bottom of G,
     all negative marks and, when needed, the low-row rank stratum).
```

The H6 starting face does not determine it. This lane therefore never assigns `E_-` to a rational correction and never infers a new endpoint type after a local root change. Since the boundary reduction below stays in the same complete pair and uses only injective pullbacks, no opposite-end chart reversal is required.

## 7. Provenance actually used

The displayed definitions are reconstructed from:

- `h6-uniform-coverage-astra-20260914.md`, section 3;
- `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`, sections 1--4;
- `r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md`, sections 13--14;
- `r7-h9-nonprimitive-gpt-6-astra-pro-20260915.md`, sections 1--5;
- `r7-h9-h10-positive-defect-machine-gpt-6-astra-pro-20260915.md`;
- `r7-h9-fractional-dichotomy-gpt-6-astra-pro-20260915.md`;
- `r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, complete source extraction.

The R7/R8 worker notes are treated as leads where unreviewed; the boundary theorem will reprove the needed all-normal inequalities rather than promote their status.

## Persistence decision

**FOLLOW THROUGH.** The exact dictionary is frozen. Next prove, without dividing by `Z`, that every actual H6 marked pair admits a nonzero root with `Z>0`; then prove that once such a root is selected every positive-face first edge, including `theta<=1` and `theta=1`, has `T>0` and enters a well-founded all-normal continuation with nonprimitive content retained.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
