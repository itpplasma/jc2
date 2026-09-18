# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

## Terminal contract and evidence boundary

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` separate. A fixed-degree certificate is never unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.
Primary notes:

```text
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md
research/r26-degree125-frontier/01-f2-toric-recurrence-crosswalk.md
research/r26-degree125-frontier/02-f2-primary-attachment-k5-k7.md
```

Scoped exact regressions:

```text
research/r26-degree125-frontier/check_frontier_reset.py
research/r26-degree125-frontier/check_f2_first_resonance_crosswalk.py
research/r26-degree125-frontier/check_f2_actual_k5_k7_frontier.py
```

## Conditional degree reset

GGHV 2022 leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`. Its remaining `(8,28)` row is reduced to two Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems, with an independent public adjudication/replay.

Repository status:

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
degree (72,108) impossible             CONDITIONAL on GGHV exhaustiveness
```

Do not promote this to `PROVED HERE` without an internal frozen replay/review. But do not spend the primary frontier budget rebuilding `g=36` source trees while the stronger exact exclusion exists.

## Global first fixed-degree frontier: `(75,125)` Family F2

Conditional on the published complete-chain classification plus the audited `(72,108)` closure, the first maximum-degree-125 row is

```text
(deg P,deg Q)=(75,125),
gcd=25,
(r,s)=(3,5),
Family F2, j=1,
A0=(5,20),
A0'=(1,0),
A1=(7/5,2).
```

The primary source interfaces consumed in R26 are the standard-pair/common-power results of Guccione--Guccione--Valqui and the complete-chain theorem/census of Guccione--Guccione--Horruitiner--Valqui. These remain literature inputs; R26 proves only their explicit consequences for the literal source rows.

## Corrected literal F2 recurrence

Put

```text
w=x y^5,
t=y,
x=w t^-5,
p=t^15 P,
q=t^25 Q.
```

Then

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

The primitive first-edge polynomial is

```text
R0=x r(w),
deg r=4,
r(0)!=0,
```

so the **raw** leading toric coefficients are

```text
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

This corrects an earlier R26 normalization that silently dropped the `w^3,w^5` factors. For depths `1..4`, the same factors cancel from the normalized band ratios. The exact literal formulas and divisibilities K2--K4 therefore remain valid:

```text
K2: r | P14^2,
```

```text
K3: r^4 |
    27 lambda_P^2 r^6 P12
  + 18 lambda_P r^3 P13 P14
  - P14^3,
```

```text
K4: r^7 |
    81 lambda_P^3 r^9 P11
  + 54 lambda_P^2 r^6 P12 P14
  + 27 lambda_P^2 r^6 P13^2
  - 9 lambda_P r^3 P13 P14^2
  + P14^4.
```

Rational uniqueness through depths `1..4` is now cleaner: the raw homogeneous residual is `(w r)^((25-d)/5)`, and the simple zero at `w=0` forbids a nonzero rational residual for `d=1..4`.

At depth five the first admissible lattice points shift, giving

```text
p5=w^2 P10,
q5=w^4 Q20,
a5=P10/(lambda_P w r^3),
b5=Q20/(lambda_Q w r^5).
```

The raw kernel is `span((w r)^4)`, hence the literal quotient is exactly

```text
Q20 modulo span(r^4).
```

No far depth-five band endpoint is assumed without later support data. Literal polynomiality does **not** kill the resonance scalar.

## New R26 producer: actual F2 attachment through K5/K7

The previous main blocker was “attach the carrier packet to an actual F2 pair.” That was too broad. The first edge and the first decisive later rows can be attached without a full second-edge carrier theorem.

### 1. The published complete chain forces a double root

For the F2 type-II.b step,

```text
A1=(k0/(m l0),0)+(m_lambda/m)(-sigma/rho,1),
```

with `(rho,sigma)=(5,-1)`, `l0=1`, `m=3`, `A1=(7/5,2)`. Hence

```text
m_lambda=6,
k0=3.
```

Because the first edge is `[x r(xy^5)]^3`, the selected nonzero edge root corresponds to a root of `r` of multiplicity exactly two. Thus the quartic root partition is only

```text
[2,2] or [2,1,1].
```

### 2. Global K5 on the actual pair

The literal depth-five row is

```text
Q20=(5/3)(lambda_Q/lambda_P) r^2 P10
    +w N5/r^10
    +gamma r^4,
```

with

```text
N5 =
 - 7/729 (lambda_Q/lambda_P^5) P14^5
 +20/243 (lambda_Q/lambda_P^4) P14^3 P13 r^3
 - 5/27  (lambda_Q/lambda_P^3)(P14^2 P12+P14 P13^2) r^6
 +10/9   (lambda_Q/lambda_P^2)(P14 P11+P13 P12) r^9.
```

Since `Q20` is polynomial and `gcd(w,r)=1`, every actual standardized F2 pair satisfies

```text
r^10 | N5.
```

### 3. Double-root classification

At any double root, set

```text
A=ord(P14), B=ord(P13), C=ord(P12).
```

K3 gives `A>=3`. The `A=3` K4 branch satisfies

```text
27 Z^2-9Z+1=0,
```

while the first K5 coefficient reduces modulo this quadratic to `15Z-2`; they cannot vanish simultaneously. Hence `A>=4`, and K4 forces `B>=1`.

K5 leaves only

```text
R: A>=4, B>=2,               robust
T: A=5, B=1, C=0,            tuned
D: A>=6, B=1, C>=1.          deep
```

The tuned branch has one exact K5 cancellation value for `P12`. The depth-seven literal `Q18` row has an unavoidable pole with nonzero coefficient

```text
rho * 25 c5 lambda_Q q1^3 /(486 lambda_P^4 r2^7),
```

and the transported depth-five resonance is regular there. Therefore **T is eliminated**. Every double root is now R or D.

### 4. Global quartic collapse

At every simple root K3/K4 force

```text
ord(P14)>=2,
ord(P13)>=1.
```

At every double root R/D gives `ord(P14)>=4`. Hence

```text
r^2 | P14.
```

Write

```text
P14=r^2 h.
```

The literal weight-14 degree bound gives `deg P14<=11`; since `deg r=4`,

```text
deg h<=3.
```

K4 further gives

```text
r | P13^2.
```

The entire actual F2 root geometry is therefore reduced to four global source strata:

```text
RR   : r has partition [2,2], both double roots robust; r|P13.
DR   : [2,2], exactly one deep root; h has a double zero there,
       P13 has orders (1,>=2), and P12 vanishes at the deep root.
Rss  : [2,1,1], the double root robust; r|P13.
Dss  : [2,1,1], the double root deep; h has a double zero there,
       P12 vanishes there, P13 contains the squarefree radical of r.
```

`DD` is impossible because two distinct deep roots would force at least four zeros of `h`, but `deg h<=3`.

The scoped checker replays the displayed algebra and valuation logic exactly; the repository-wide gate is not executable through the GitHub-only connector in this run, so these remain `AUTHOR-PROOF` nodes rather than `PROVED HERE`.

## Primary open producer: finite Hermite closure of `RR,DR,Rss,Dss`

The actual-pair first-edge attachment is no longer the sharp blocker. The next problem is finite and original-source:

```text
Can any of RR, DR, Rss, Dss satisfy the exact literal K4--K7 rows
and all band-degree constraints simultaneously?
```

### Exact next action

1. Substitute `P14=r^2 h`, `deg h<=3`, into the exact K4--K7 expressions.
2. Parameterize the four root strata with the forced Hermite jets of `P13,P12`.
3. Use the **actual literal degree bounds**, not a carrier over-approximation.
4. Form the first finite Hermite/cokernel matrix for each stratum and compute its determinant/resultant symbolically.
5. If a stratum is inconsistent, record the exact certificate. If it survives, reconstruct an exact band solution and march only that survivor to the next literal row.
6. Do not import a second-edge support cut unless its legal standardization map is proved at the coefficient level.

This is now much smaller than a raw `St(75,125)` system or an open-ended carrier attachment.

## `(r,s)=(2,3)` fallback

Under the audited `(72,108)` chain, `g=36` is retired as primary work. The next `(2,3)` gcd is `g=42`; the narrowest packet is

```text
(u,v,e)=(10,32,53),
106<=mu<=116.
```

For `mu=114,115,116`, the source-degree budget forces exactly one other multiplier-one cubic and `A_inf=117`. At `mu=116` the unique generic-infinity packet is

```text
(e_inf,f_inf,a_inf,k_inf)=(116,1,117,118).
```

Use this only if all four F2 Hermite strata stall for a genuinely new reason.

## Assets and stop list

Reuse R23/R24 methods: rootwise nonsplitting, global divisibility, original-ring native support, resonant kernels, exact Hermite cokernels, and strict separation of formal recentering from legal polynomial moves. Reuse R17's compiler/mixed rows only after a literal F2 survivor has been specified. R25 collision/conductor/monodromy/infinity work remains a control and `(2,3)` fallback.

Do not repeat: `g=36` decorated source trees as primary work; raw full `St(75,125)`/high-memory Groebner before the four F2 strata; target-only node counting; pair-only source trees; finite-flat rank surplus; pure permutation closure; unsupported cyclic-kernel generation; selected-component Kummer extraction; Heitmann 2.25 as a proved theorem; the false raw normalization `p0=lambda_P r^3,q0=lambda_Q r^5`; unsupported depth-five far endpoints; or any claim that the depth-five resonance scalar vanishes by polynomiality.

## Branch audit

The surviving worker refs are provenance lanes already behind `main`; no open issue or pull request carries a newer mathematical delta. `main` is the controller branch.

## Ranked tactics

1. **Primary:** close `RR,DR,Rss,Dss` by exact Hermite/divisibility calculations in the literal source bands.
2. **Then:** march only exact surviving strata through the next nontrivial literal row; avoid generic carrier sweeps.
3. **Parallel review:** independently replay/audit the `(72,108)` chain enough to decide whether to promote the conditional degree-125 reset internally.
4. **Fallback:** continue the `g=42`, `(10,32,53)` packet only if the F2 Hermite route reaches a proved structural dead end.
5. **Constructive symmetry:** reconstruct every exact survivor rather than dismissing it.

## Stop condition

Stop only for an explicit polynomial inverse with all four identities, or an explicit characteristic-zero Keller pair with exact nonzero Jacobian and rigorous independently checkable noninvertibility.
