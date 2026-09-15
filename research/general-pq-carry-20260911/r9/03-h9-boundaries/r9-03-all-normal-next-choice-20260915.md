# R9-03 lemma: all-normal positive-defect next choice, with repeated effective roots

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## 1. Strict-edge setup

Take a complete marked state with exposed common vertex

```
(mW,mE), (nW,nE),
1<m<n, gcd(m,n)=1,
J(F,G)=c(delta)t^p + lower t rows,
c(0)!=0,
Z=(p+1)E-W>0.
```

Let the first joint edge have primitive normal `(-a,b)`, `a,b>0`, positive face weight

```
D=bW-aE>0,
T=(p+1)b-a>0
```

(the positivity of `T` for **every** such face, including `b<=a`, is `r9-03-slope-boundary-gate-20260915.md`). Put

```
Delta=(m+n)D-T.
```

Assume `Delta>0`; `Delta=0` is already a source contact.

The maximal possible weight of the bracket of the two faces is

```
(m+n)D+a-b,
```

whereas the leading source `c(0)t^p` has weight `bp`. Their difference is exactly `Delta`. Hence the bracket of the two full faces vanishes. Weighted Euler identities imply their quotient powers are constant; unique factorization with `gcd(m,n)=1` gives

```
H=lambda Q^m,
K=mu Q^n                                  (1)
```

for one polynomial weighted-homogeneous `Q`, after harmless nonzero scalar normalization. Because this is an **attained first break**, `Q` is nonmonomial.

Every monomial `delta^r t^s` of `Q` has `-a r+b s=D>0` and `r>=0`, hence `s>=1`. Therefore there are integers

```
k>=0, l>=1, R>=1
```

and a polynomial `psi`, `psi(0)!=0`, `deg psi=R`, such that

```
Q=delta^k t^l psi(delta^b t^a),
W=l+aR,
E=k+bR,
D=bl-ak.                                      (2)
```

No squarefreeness or primitive effective-root hypothesis is imposed.

## 2. Reconstruct the complete source ODE

Use the actual angular substitution

```
delta=tau^(-a),
t=tau^b v,
h(v)=v^l psi(v^a).                            (3)
```

The complete transformed pair has top `tau` rows proportional to

```
h(v)^m tau^(mD), h(v)^n tau^(nD).
```

The coordinate determinant shifts the nonzero source so its top `tau` row is a nonzero scalar times

```
v^p tau^(T-1).
```

Apply the complete source-face theorem (R3-H9 Theorem 1) to the transformed **whole pair**, with coefficient variable `v`, spectral variable `tau`, top coefficient `h^m`, spectral degree `mD`, and source parameter `T`. Writing its radical polynomial as `Z_h=rad(h)` and then setting `V=Z_h R_source` gives the undivided polynomial equation

```
D V' - T (h'/h)V = C v^p,   C!=0,            (4)
```

with

```
rad(h) | V.                                    (5)
```

This derivation retains every lower/negative mode and every repeated factor. It is written directly for `Q`; no extraction `Q=B^g`, no cyclic trace and no deck quotient occurs.

## 3. Defects of the two exact continuations

Define the lower-vertex defect

```
Z0=(p+1)k-l.                                   (6)
```

For a nonzero root `gamma` of `h` of multiplicity `r`, the exact recentered root transition has

```
(W',E',p')=(D,r,T-1),
```

so its new defect is

```
Z_gamma = T r-D.                               (7)
```

## 4. Next-choice theorem

**Theorem.** At least one of the following holds:

```
Z0>0,                                           (A)
```

or there is a nonzero root `gamma` of `h` with

```
Z_gamma=T r-D>0.                               (B)
```

### Proof

Assume the contrary:

```
Z0<=0,
T r-D<=0 for every nonzero root of h.           (8)
```

Consider

```
Psi=V^D/h^T.                                    (9)
```

At a nonzero `r`-fold root `gamma` of `h`, the right side of (4) is nonzero. If `q=ord_gamma V`, the least local coefficient is proportional to

```
D q-T r.
```

Therefore `q=1` and `D-Tr!=0`. Under (8),

```
ord_gamma Psi=D-Tr>0.                          (10)
```

At zero write `q0=ord_0 V>=1`. The least left order in (4) is `q0-1`. Hence exactly one of the following occurs:

- `q0<=p` and the pre-source coefficient must cancel, so `D q0=T l`;
- `q0=p+1`, with the coefficient at the source order allowed to be nonzero.

A larger `q0` cannot produce `v^p`. In the first case `ord_0 Psi=0`. In the second,

```
ord_0 Psi=D(p+1)-T l
             = -a Z0 >=0.                      (11)
```

Every extra root of `V` away from `h=0` contributes a positive zero to `Psi`, never a pole.

Let `N=deg V`. Since the left side of (4) is polynomial after (5), `N<p+1` cannot produce a degree-`p` right side. Thus `N>=p+1`.

If `N=p+1`, then

```
T W-DN=T W-D(p+1)=a Z>0,                       (12)
```

so `Psi` has a zero at infinity. If `N>p+1`, the coefficient of `v^(N-1)` in (4) must cancel, giving

```
D N=T W,                                        (13)
```

so `Psi` has order zero at infinity.

Equations (10)--(13) show that `Psi` has no pole anywhere on `P^1`; hence it is constant. But (4) divided by `V` gives

```
Psi'/Psi = D V'/V-T h'/h = C v^p/V !=0,        (14)
```

contradiction. QED.

## 5. Nonprimitive/equality strata retained

The proof never assumes `Q` is primitive. If `Q=B^g` with `g>1`, all repeated prime multiplicities remain inside `h` and appear through the actual root multiplicities `r`. Therefore the theorem covers every effective-root content `g` without a quotient and cannot annihilate a source character.

The proof also makes no use of `b>a`. At `b=a=1` the full tied unit-slope face is kept, `T=p>=1`, and equations (1)--(14) apply unchanged. Zero coefficients are retained because the first edge and `Q` are formed from the actual nonzero support only; no generic coefficient is inverted.

## Persistence decision

**FOLLOW THROUGH.** Every strict positive-defect first edge now has a positive-defect exact successor at either the lower common vertex or a nonzero root, for all slopes and all effective-root contents. Next prove that each successor strictly decreases a positive integer complexity and that the first-break/contact construction always supplies either such a strict edge or a genuine source contact.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
