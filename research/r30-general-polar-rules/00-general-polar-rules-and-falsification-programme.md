# R30 — General polar rules and falsification programme

18 September 2026. **AUTHOR-PROOF** only for the two elementary identities in
sections 1-2. **EXACT-COMPUTATION-SCOPED** for the finite symbolic tests.
The degree-uniform formulas and strict absorption gap are **OPEN research
hypotheses**. JC2 remains OPEN.

Base for this packet: main `6fe286b896dcd1246515881039d75885872f50d1`.
The fourfold audit is binding: `[4,2]` and `[4,1,1]` are open. The
`C0=0` chart omitted by notes 03/04 gives exact local intersections 7 and 9,
so no argument in this packet may assume that one weighted chart sees every
polar branch.

## 0. Scope

The current complete source cell `(u,v;r)=(2,3;2)` is a mechanism-testing
family, not itself an admissible minimal counterexample cell: the reviewed
global reduction requires `u+v>=16`, composite. The purpose here is to
extract rules that can be tested at higher weights and, if valid, replace
partition-by-partition calculations.

## 1. Branch-complete critical-value identity

Put

```text
Psi(s,v)=s^M P(1/s,v),   M=deg_x P,
F=Psi_v,
G=M Psi-s Psi_s.
```

Then `P_y=s^(-M)F` and `P_x=s^(1-M)G`. Let an irreducible local branch of
`F=0`, not contained in `s=0`, have normalized parametrization

```text
s=tau^n,  v=v(tau),
phi(tau)=Psi(tau^n,v(tau)).
```

Since `Psi_v=0` on the branch,

```text
G|branch = M phi-(tau/n) phi'
         = sum_k (M-k/n)c_k tau^k.
```

Hence exactly the coefficient with exponent `k=Mn` is Euler-resonant and
drops out. For finite intersection,

```text
I(F,G)=sum_gamma mult_gamma(F) ord_tau(G|gamma).
```

Every normalized branch must be counted exactly once. A chart that sends one
branch to infinity is incomplete unless a companion chart supplies it.

The companion checker replays the two fourfold audit witnesses:

```text
(a,d,e,b,C0,C1,C2,D0)=(0,0,1,1,0,0,0,1):  I=4+3=7,
(1,0,1,1,0,0,0,0):                     I=4+5=9.
```

**Use:** this is the preferred local accounting language for repairing the
fourfold route because it makes omitted branches visible.

## 2. Shared first-band zero budget

Assume `M>=2` and locally

```text
Psi=A(v)+s B(v)+s^2 C(s,v),
A(v)=alpha v^h+O(v^(h+1)), alpha!=0.
```

Two elementary local rules are:

```text
B(0)!=0, h>=2              => I(F,G)=h-1,
B(0)=0, B'(0)!=0, h>=3     => I(F,G)=h.
```

For the first, `G_s(0,0)=(M-1)B(0)!=0`, so the smooth `G=0` branch has
`s=O(v^h)`, while `F` starts with `h alpha v^(h-1)`.

For the second, `F_s(0,0)=B'(0)!=0`, so

```text
s=-(h alpha/B'(0))v^(h-1)+...
```

on `F=0`. Substitution into `G` gives the nonzero coefficient

```text
alpha [M-h(M-1)]
```

at order `v^h` for integer `M>=2,h>=3`.

Therefore, for a repeated root of multiplicity `h>=3`,

```text
I_a>h  => ord_a B>=2.
```

If `B` is nonzero of degree `D_B`, different repeated roots compete for
the same finite zero budget:

```text
sum_a ord_a B <= D_B.
```

In particular, if `H` counts multiplicity-at-least-three roots needing
`I_a>h_a`, and `D` counts double roots needing more than their generic
one-unit contribution, then a necessary first-band budget is

```text
2H+D <= D_B.
```

The stratum `B identically zero` is separate. The `h=2` simple-zero case
is deliberately not covered by the second rule.

This directly addresses the latest `[4,2]` audit: a quadratic `B` can spend
its double zero at the fourfold root, at the separate double root, or split
simple zeros. Those allocations must be treated together rather than by
independent local maxima.

## 3. Candidate degree-uniform primary polar formula

Consider the complete rectangle

```text
0<=i<=2r, 0<=j<=3r
```

with the exact local normalization

```text
x=t Z, y=t^-2 Z^-1, Z=1+t^4 W,
P(x,y)=W^r+lambda t+O(t^2), lambda!=0.
```

The conjectured selected-infinity contribution is

```text
I_primary(r)=10 r^2-6 r-1.                 (A)
```

If true, the required additional opposite contribution is

```text
B_r=(5r-1)^2-3r(3r-1)-I_primary(r)
   =6r^2-r+2.                              (B)
```

Predictions are

```text
r=2:  I_primary=27,  B_r=24
r=3:  I_primary=71,  B_r=53
r=4:  I_primary=135, B_r=94
r=5:  I_primary=219, B_r=147
```

Exact linear algebra generates the complete coefficient spaces with
`lambda=1`. Their dimensions are 12, 27 and 48 for `r=2,3,4`.
Deterministic dense samples using every free direction reproduce 27, 71 and
135 by exact projective resultants. These are finite tests, not an all-r proof
and not evidence that exceptional coefficient strata are harmless.

The proposed proof route is to normalize the two `U=+1,-1` polar clusters
and show that the complete branch ideal reduces, up to units, to

```text
(p_W, tau^5 p_tau),
```

with `p_W(0,W)` of multiplicity `r-1` and `p_tau(0,0)!=0`. The missing
obligation is the source-to-normal-form bridge with all branches and all legal
zero strata retained.

## 4. Broader toric seed formula

For positive integers `a,b,k` and `r>=2`, put

```text
H=y^k(x^a y^b-1),
P_*=H^r+lambda x,
M=ar, N=(k+b)r, D=M+N.
```

On this sparse seed, direct exact calculation gives the candidate pattern

```text
I_primary = M(D-k-1)-b,                    (C)
I_opposite_extra = (M-1)(N-1),
affine critical length = a k r+b.          (D)
```

The ramified local resonance dictionary predicts

```text
m=b,
Delta-1=ak+b-a,
q=1+a(k-1)/b
```

when the quotient is integral. This dictionary still requires a literal RNS
chart/descent review.

A larger-weight exact check uses

```text
(a,b,k,r)=(2,9,10,2),
(u,v)=(2,19), u+v=21, q=3,
M=4, N=38, D=42.
```

The predicted selected-infinity contribution is 115 and the exact projective
resultant gives 115. The sparse source has 49 affine critical points and is
not a Keller counterexample. This test only shows that the proposed local
formula survives a substantially different weight regime.

## 5. Open global mechanism: Hermite compatibility / absorption gap

The substantive conjecture is not that every repeated root has a universal
small local bound. It is that all repeated roots cannot simultaneously absorb
the required global polar budget because they share the same finite-degree
source bands.

For a band `B_j` of degree at most `D_j`, prescribed jets at distinct roots
form a confluent Vandermonde/Hermite evaluation map. If the demanded jet vector
is `v_j`, solvability is equivalent to the vanishing of every left-nullspace
compatibility expression.

**Conjectural mechanism:** the jets required to absorb the full opposite
budget force a nonzero compatibility expression proportional to the residual
parameter, or force `lambda=0`. Counting equations versus coefficients is
not enough; an explicit failed compatibility equation is required.

A chart-complete reference test is the norm/resultant

```text
rho(s)=Res_v(Psi_v, M Psi-s Psi_s).
```

When the leading v-degrees are stable and `Psi` is monic, a critical-point-free
source for `x!=0` requires

```text
rho(s)=c s^j, c!=0.
```

The line `x=0` is checked separately. An identically zero resultant means a
common polar component and is not success.

The strong research hypothesis is therefore a strict global absorption gap:
the sum of opposite-root contributions is less than the required budget for
every legal source in the relevant full native family. A critical-free
polynomial source would refute this P-only hypothesis without refuting JC2.

## 6. R28 fallback when a P-only gap fails

A source that survives the gradient test is not a Keller counterexample.
R28 separates:

1. affine critical points;
2. rational exactness of the canonical generic-fibre time
   `eta_P=-dx/P_y=dy/P_x`;
3. removal of vertical poles needed for polynomial descent.

Thus every exact critical-free survivor is sent first to the R28 Newton-edge
residue test, then to the full generic de-Rham class, and only after rational
exactness to the vertical polar class.

## 7. Bounded research tasks

- **U1:** make the branch-complete Euler identity a reference checker and use
  it to repair the open `C0=0` fourfold chart.
- **U2:** enumerate every quadratic-`B` zero allocation for `[4,2]`,
  including a double zero at the other repeated root and `B=0`.
- **U3:** prove or refute (A)-(D), first on the complete `r=3,4` coefficient
  spaces and then on a larger-weight literal native family. Exceptional
  specializations are mandatory.
- **U4:** use the norm/resultant as an all-branch reference calculation for
  candidate critical-free sources; reconstruct every survivor exactly.
- **U5:** derive the next native band's affine-linear jet requirements and
  compute the Hermite compatibility expressions. Retire a proposed
  obstruction if they vanish identically.

Each result must state all inverted factors and separate zero strata, chart
multiplicities, exact source constraints, and the effect on unrestricted JC2.
Independent Luna review is required before promotion.


## 8. Prior-art boundary and provenance

The polar/infinity philosophy is established prior art. Lê--Weber (1994)
pursue a geometric plane-JC approach at infinity; Cassou-Noguès--Dimca (1999)
use global polar curves to encode topology of smooth affine fibres;
Gwoździewicz--Płoski (2001, 2002) give global singularity-at-infinity formulas
and a discriminant-degree reformulation of plane JC; Joe (2010) gives a
sufficient polar/intersection criterion for invertibility; and
Teissier/García Barroso/Gwoździewicz/Płoski provide the classical local
polar-invariant/Jacobian-Newton-polygon framework. Artal
Bartolo--Cassou-Noguès--Maugendre (2003), Moh, McKay--Wang and Guccione et al.
supply further infinity/root/intersection-number restrictions.

The candidate R30-specific step is narrower: simultaneous high-contact jets at
different repeated roots must all be realized by the **same finite-degree
native coefficient bands**, so the required jets must satisfy explicit
confluent-Vandermonde/Hermite compatibility equations.

No verbatim theorem of that exact shape was located in the audit. This is a
negative search, not a novelty claim. The candidate formulas
`10r^2-6r-1` and `M(D-k-1)-b` likewise have no located prior occurrence,
but remain OPEN mathematical hypotheses.

Exact references, source/read depth, and publication-warning language are in
`research/r30-general-polar-rules/02-literature-prior-art-and-provenance.md`,
`docs/literature.md`, and
`docs/literature-provenance-crosswalk-20260915.yaml`.
