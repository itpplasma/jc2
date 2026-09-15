# R9-03 consolidated theorem: all H9 boundary sectors enter source contact

Status: **AUTHOR PROOF on the worker branch** `worker/r9-03-h9-boundaries-20260915`. No project-level status is promoted here.

Base truth: `main` SHA `2eee20e8262c66033c8242ba76061f175d71436d`.

## Theorem

Let `(F,G)` be an actual complete marked pair in the reviewed H6 Laurent atlas, with coprime powers `1<m<n`, exact nonzero Keller source, all original polynomial-image/rectangle/face marks, all zero strata, the H6 deck data, and the opposite-end record retained.

Then every state omitted by the old positive-defect/large-slope H9 continuation—specifically

- a selected root with `Z=(p+1)E-W<=0`, including `Z=0`;
- a positive-defect first edge with slope `theta<=1`, including `theta=1`;
- zero-row boundary strata;
- repeated/nonprimitive effective-root faces;

admits a finite sequence of exact marked valuation transitions ending in an **entered complete source contact**

```
D>0,
T>0,
(m+n)D=T,
J(H,K)=C t^p,
C!=0,                                            (1)
```

where `H,K` are the actual complete initial faces of the same original marked pair under the composite selected valuation. No root quotient, endpoint reversal, deleted Laurent tail, F-only exclusion, or finite-catalogue extrapolation is used.

After the one-time `Z<=0` root selection, every nonterminal transition strictly decreases the positive integer `EW`. Therefore the process cannot cycle or continue indefinitely.

The terminal object (1) is exactly in the domain of the parallel entered-contact lane R9-02. This theorem does not claim R9-02's separate contact exclusion/collapse, which is currently OPEN.

## Proof

### 1. Nonpositive selected defect is not a terminal sector

In the H6 spectral chart

```
F=M(u)^m t^(mW)+lower,
G=M(u)^n t^(nW)+lower,
J(F,G)=-h*kappa t^p,
M=u^r0 product_i (u^h-lambda_i)^e_i,
p=rho-h-1,
W=rho*r0-h*s0>0.
```

The actual H6 face has `0<=s0<r0`, at least one `lambda_i!=0`, and hence at least two distinct roots of `M` counting the toric root and a nonzero root.

The reviewed complete source-face theorem applied to `A=M^m` yields a polynomial `V`, divisible by `rad(M)`, with

```
W V'-(p+1)(M'/M)V=C0,
C0!=0.                                           (2)
```

If every root `alpha` satisfied

```
Z_alpha=(p+1)ord_alpha(M)-W<=0,
```

then

```
Psi=V^W/M^(p+1)
```

would have no finite pole. Since `deg rad(M)>=2`, the top coefficient of (2) forces

```
W deg V=(p+1)deg M,
```

so there is no pole at infinity either. `Psi` would be constant, contradicting

```
Psi'/Psi=C0/V!=0.
```

Thus some root has positive defect. At `u=0`,

```
Z_0=h(s0-r0)<0,
```

so a positive-defect root is nonzero. Selecting it changes only the residue place of the same exact pair. No equation is divided by `Z`.

### 2. Every positive face, including slope <=1, has positive source order

For a positive-defect state `Z>0` and any actual positive face normal `(-a,b)`,

```
D=bW-aE>0.
```

Then

```
b/a>E/W>1/(p+1),
T=(p+1)b-a>0.                                   (3)
```

At `theta=1`, `a=b=1`; `D=W-E>0` and `Z>0` force `p>=1`, so `T=p>=1`. The full tied face is retained. This removes the old `theta>1` gate.

### 3. Exact contact slope

Put

```
L=m+n,
B0=LW-p-1.
```

Initially `B0>=1`: the top common-power rows bracket to zero, so a nonzero source contribution must use at least one lower spectral row and has `p<=LW-2`.

After a strict transition positivity of the next `B0` is inherited algebraically below, so it is never rederived from a false top-row assumption after a slide.

Define

```
w_c=(LE-1)/B0.                                  (4)
```

Then

```
W w_c-E=Z/B0>0.                                 (5)
```

For `w=b/a`,

```
D=bW-aE,
T=(p+1)b-a,
Delta=LD-T,
Delta/a=B0(w-w_c).                              (6)
```

Hence `w_c>0` is exactly the positive source-contact equality.

### 4. An actual first event is attained

Exact root recentering can create an infinite lower Laurent tail; literal finite support is not assumed. Coefficients remain regular at the selected root and the upper spectral degree remains finite.

For a lower row `j<W` with valuation `eta_j>=0`, a tie at slope at least `epsilon>0` requires

```
(E-eta_j)/(W-j)>=epsilon
=> j>=W-E/epsilon.                              (7)
```

Thus only finitely many lower rows can tie above any positive threshold. Higher rows are finite in number; after a lower-endpoint slide they cannot re-enter a downward slope sweep because

```
phi_w(W,E)-phi_w(j,eta)
=(eta-E)-(j-W)w
```

strictly increases as `w` decreases when `j>W`.

Taking `epsilon=w_c`, there is a first actual break at or above `w_c`. If there were none, the faces at `w_c` would be singleton proportional monomials and have zero bracket, while every other bracket term would have weight below

```
LD+a-b=pb.
```

The nonzero source term `c(0)t^p` has exactly weight `pb`, a contradiction.

### 5. Contact versus strict first event

If the first event occurs at `w_c`, all tied terms are included in complete faces `H,K`. Lower terms have smaller weight, so the weight-`pb` component of the exact Jacobian identity is

```
J(H,K)=C t^p,
C!=0,
LD=T,
D,T>0.                                          (8)
```

This is terminal source contact.

If the first event occurs above `w_c`, then `Delta>0`; its complete face bracket lies above the source and vanishes. The polynomial common-power lift proves

```
H=lambda Q^m,
K=mu Q^n,                                       (9)
```

with an actual nonmonomial polynomial face

```
Q=delta^k t^l psi(delta^b t^a),
R=deg psi>=1,
W=l+aR,
E=k+bR,
D=bl-ak>0,
k>=0,l>=1.                                      (10)
```

This uses UFD and both `m,n` face characters; no primitive effective root is extracted.

### 6. Complete-source next choice on a strict face

Under

```
delta=tau^(-a),
t=tau^b v,
h(v)=v^l psi(v^a),
```

the reviewed complete source theorem gives

```
D V'-T(h'/h)V=C v^p,
C!=0,
rad(h)|V.                                       (11)
```

Let

```
Z0=(p+1)k-l.
```

For a nonzero `r`-fold root `gamma` of `h`, define

```
Z_gamma=Tr-D.
```

At least one of

```
Z0>0                                             (12a)
```

or

```
Z_gamma>0 for some nonzero root gamma           (12b)
```

must hold. Otherwise `Psi=V^D/h^T` has no pole at finite roots or infinity and hence is constant, while (11) gives

```
Psi'/Psi=C v^p/V!=0.
```

The proof uses the undivided equation (11), including the zero-root source order, and retains repeated multiplicities.

### 7. Every strict successor decreases EW

If (12a) holds, select the lower common vertex `(l,k)`. Since `Z0>0`, `k>=1`; because `R>=1`,

```
k<E,
l<W,
kl<EW.                                           (13)
```

The new contact denominator is positive because

```
Delta=b(Ll-p-1)-a(Lk-1)>0
```

and `Lk-1>0` imply `Ll-p-1>0`.

If (12b) holds, use the exact nonzero-root adapter

```
delta=tau^(-a),
t=tau^b(gamma+z).                               (14)
```

The exact coordinate determinant gives new source order

```
p'=T-1>=0
```

with nonzero leading coefficient proportional to `c(0)gamma^p`. The successor is

```
(W',E',p')=(D,r,T-1),
Z'=Tr-D>0.                                       (15)
```

Since every nonzero root multiplicity of `v^l psi(v^a)` is at most `R`,

```
r<=R<=E/b,
D=bW-aE<bW,
rD<EW.                                           (16)
```

Also

```
B0'=LD-T=Delta>0.                                (17)
```

Thus every noncontact transition strictly decreases `EW`.

### 8. Well-founded termination

Use the lexicographic complexity

```
(badroot,EW),
```

where `badroot=1` only before the one-time `Z<=0` root switch and `0` afterward.

The root switch decreases the first entry. Every subsequent strict transition decreases the positive integer `EW`. Sections 3--4 produce a next event at every nonterminal state. Therefore the process terminates after finitely many steps at (8).

### 9. Exact original-pair transport

Every angular adapter is an injective exact field pullback. Its current spectral degree defines the actual composite valuation on the original field; the leading row is the true associated-graded initial form of the original element. Root recentering at `gamma!=0` keeps negative powers as complete regular rational/formal coefficients.

The new ramification deck group permutes the nonzero root orbit. The entire orbit and multiplicities are retained; one representative is selected only as a local place. No averaging, projector or quotient is used, so no source character is annihilated.

All original H6 polynomial-image, rectangle, face, zero-stratum, deck and endpoint marks remain attached to their exact preimage elements throughout the chain. Local regularity is never substituted for polynomial descent.

### 10. Opposite endpoint

Actual inversion `s=t^-1` sends the source exponent to `-p-2` and a weight `-ar+bj` to `-ar-bk`, `k=-j`. It does not give a reciprocal positive slope and is not used by the proof.

This completes the boundary theorem. QED at worker-author-proof scope.

## Evidence and repairs

The proof is decomposed in:

- `r9-03-root-defect-switch-20260915.md`;
- `r9-03-slope-boundary-gate-20260915.md`;
- `r9-03-common-power-lift-20260915.md`;
- `r9-03-all-normal-next-choice-20260915.md`;
- `r9-03-downward-face-monotonicity-20260915.md`;
- `r9-03-adapter-valuation-transport-20260915.md`;
- `r9-03-opposite-end-audit-20260915.md`;
- `r9-03-failed-finite-support-and-repair-20260915.md`;
- `r9-03-slide-higher-row-repair-20260915.md`;
- `r9-03-adversarial-audit-20260915.md`.

Predictions were committed before `check_r9_03_h9_boundaries.py` was run; the finite regression passed more than two million exact identity checks. It is not used to infer universality.

## Persistence decision

**FOLLOW THROUGH to repository delivery/integration proposal.** The R9-03 boundary mission is mathematically closed at worker-author-proof scope. The separate R9-02 entered-contact exclusion remains external and OPEN.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
