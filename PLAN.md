# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

## Terminal contract and evidence boundary

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, terminal success means either polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` separate. A fixed-degree certificate is never unrestricted JC2.

Primary graph: `docs/proof-graph-r26.yaml`.

Current R26 notes:

```text
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md
research/r26-degree125-frontier/01-f2-toric-recurrence-crosswalk.md
research/r26-degree125-frontier/02-f2-primary-attachment-k5-k7.md
research/r26-degree125-frontier/03-f2-k6-deep-elimination-robust-normal-form.md
research/r26-degree125-frontier/04-f2-second-q18-hermite.md
```

Scoped exact checkers:

```text
research/r26-degree125-frontier/check_frontier_reset.py
research/r26-degree125-frontier/check_f2_first_resonance_crosswalk.py
research/r26-degree125-frontier/check_f2_actual_k5_k7_frontier.py
research/r26-degree125-frontier/check_f2_k6_robust_normal_form.py
research/r26-degree125-frontier/check_f2_second_q18_hermite.py
```

## Conditional degree reset

GGHV's published complete-chain/census work leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`. Its remaining `(8,28)` case is reduced to two Laurent/Newton systems. A 2026 exact-certificate artifact excludes both transcribed systems and has an independent public replay/audit.

Repository status:

```text
GGHV reduction / Proposition 4.3        QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
degree (72,108) impossible             CONDITIONAL on GGHV exhaustiveness
```

The degree-125 strategy is therefore conditional on those imported interfaces. Do not promote them to `PROVED HERE`, but do not spend the primary frontier budget rebuilding the retired `g=36` source trees.

## Global first fixed-degree frontier: `(75,125)` Family F2

Conditional on the published classification plus the audited `(72,108)` closure, the first maximum-degree-125 candidate is

```text
(deg P,deg Q)=(75,125),
gcd=25,
(m,n)=(3,5),
Family F2, j=1,
A0=(5,20), A0'=(1,0), A1=(7/5,2).
```

The direct primary-source check of GGHV Theorem 2.20 confirms the type-II.b formula used by the repository: a nonzero root `lambda` of the edge polynomial has multiplicity `m_lambda`, and

```text
A1=(k0/(m l0),0)+(m_lambda/m)(-sigma/rho,1).
```

For `(rho,sigma)=(5,-1), l0=1, m=3, A1=(7/5,2)`, this gives `m_lambda=6`, `k0=3`. Since the first edge is `[x r(xy^5)]^3`, the selected nonzero root of the quartic `r` has multiplicity exactly two.

## Literal F2 recurrence and established reductions

Use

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

The primitive first-edge factor is

```text
R0=x r(w), deg r=4, r(0)!=0,
p0=lambda_P (w r)^3,
q0=lambda_Q (w r)^5.
```

The corrected literal rows imply K1--K4 and the depth-five quotient modulo `span(r^4)`. The first resonance scalar is genuine and is not killed by polynomiality.

The actual-pair K5/K7 analysis and the corrected K6 calculation now give:

```text
- the tuned double-root branch is impossible at Q18;
- the deep double-root branch is impossible already at Q19;
- hence every double root is robust;
- r^2 | P14 and r | P13.
```

Write

```text
P14=r^2 h,   deg h<=3,
P13=r s,     deg s<=7.
```

Only the root partitions

```text
S22 : [2,2],
S211: [2,1,1]
```

remain.

## Robust cusp normal form

Define

```text
U = 3 lambda_P s - h^2,
V = 27 lambda_P^2 P12 - h^3,
W = V - 3 h U,
sigma = rad(r).
```

The corrected `Q19` and first `Q18` residues are

```text
F6 = W^2 - 3 U^3,
F7 = h F6 + 3 U^2 W.
```

Their common zero is only `U=V=W=0`. Consequently every actual F2 survivor satisfies the global original-source congruences

```text
sigma | U,
sigma | V,
sigma | W.
```

This supersedes the older four `RR,DR,Rss,Dss` frontier.

## New exact producer: second Q18 Hermite layer

Separate the double and simple roots by

```text
d   = product of the double roots,
tau = product of the simple roots,
sigma=d tau,
r=d^2 tau,
gcd(d,tau)=1.
```

Thus `deg d=2,tau=1` in `S22`, while `deg d=1,deg tau=2` in `S211`.

Write

```text
U=d tau u,
W=d tau v.
```

The full corrected `Q18` numerator has the exact decomposition

```text
I7 = 5 w F7 + r G7,
G7 mod r = -810 lambda_P^3 w P11 W.
```

Since the first layer already gives `r|F7`, the second layer is exactly

```text
r | F7/r - 162 lambda_P^3 P11 W.
```

Equivalently, with

```text
B = h(v^2-3 d tau u^3)+3 d tau u^2 v,
```

one obtains the double-root-only condition

```text
d^2 | B - 162 lambda_P^3 d P11 v.
```

This has two sharp consequences at every double root `alpha`:

1. if `h(alpha)!=0`, then

```text
u(alpha)=v(alpha)=0;
```

2. if `h(alpha)=0`, then either `v(alpha)=0`, or

```text
162 lambda_P^3 d'(alpha) P11(alpha)
 = h'(alpha)v(alpha)
   +3 d'(alpha)tau(alpha)u(alpha)^2.
```

Globally, if

```text
e=d/gcd(d,h),
```

then

```text
e|u,
e|v.
```

In particular the generic contact-free case `gcd(d,h)=1` upgrades the radical cusp congruences to the full quartic:

```text
r|U,
r|V,
r|W.
```

## Primary open producer: five finite h-contact classes

The live finite frontier is now indexed by the contact divisor

```text
g=gcd(d,h).
```

Only five degree classes remain:

```text
S22 : deg g=0,1,2,
S211: deg g=0,1.
```

On `d/g`, the common-power congruence automatically lifts to full multiplicity. On `g`, either the same lift occurs through `v=0`, or the exact `P11` Hermite value above is forced.

### Exact next action

1. Attack `gcd(d,h)=1` first; here `r|U,V,W` and the variables can be reduced before forming any matrix.
2. Substitute those full-order congruences into the first literal `Q17` residue and use the actual band-degree bounds.
3. Then treat the `h`-contact classes with the forced `P11` Hermite values.
4. Form only the resulting small Hermite/cokernel matrices or resultants; do not reopen a raw `St(75,125)` Groebner system.
5. Kill a class by an exact certificate or reconstruct an exact survivor and march only that survivor.
6. Keep the depth-five resonance parameter throughout unless an exact row removes it.

## `(r,s)=(2,3)` fallback

Under the audited `(72,108)` chain, the next `(2,3)` gcd is `g=42`. The narrowest packet is

```text
(u,v,e)=(10,32,53),
106<=mu<=116.
```

For `mu=114,115,116` the source-degree budget forces exactly one other multiplier-one cubic and `A_inf=117`; at `mu=116` the unique generic-infinity packet is `(e,f,a,k)=(116,1,117,118)`. Use this only if the F2 contact/Hermite route reaches a proved structural dead end.

## Assets, branch audit, and stop list

Reuse R23/R24 methods: rootwise nonsplitting, global divisibility, original-ring native support, resonant kernels, exact Hermite cokernels, and strict separation of formal recentering from legal polynomial moves. R25 collision/conductor/monodromy/infinity work remains a control and `(2,3)` fallback.

The four R22 worker refs remain strict ancestors of `main`. The R16 controller has one stale pre-R24 bookkeeping commit and is far behind current `main`; its mathematical evidence was already consumed. No merge is justified.

Do not repeat: `g=36` decorated source trees as primary work; raw full `St(75,125)`/high-memory Groebner before the finite contact classes; target-only node counting; unsupported cyclic-kernel generation; the false raw normalization dropping the `w` factor; unsupported later-band endpoints; or any claim that the depth-five resonance vanishes by polynomiality.

## Ranked tactics

1. **Primary:** close the `gcd(d,h)=1` F2 class using the full-quartic congruences and the first `Q17` residue.
2. **Then:** close the remaining four `h`-contact degree classes using the exact `P11` Hermite jets.
3. **Parallel review:** hostile-review notes 03--04 and replay the scoped exact checkers before promoting any node beyond `AUTHOR-PROOF`.
4. **External dependency review:** independently audit the `(72,108)` certificate chain if promotion of the conditional degree reset becomes strategically necessary.
5. **Fallback:** continue the `g=42` `(2,3)` packet only after a proved F2 structural dead end.
6. **Constructive symmetry:** reconstruct every exact survivor rather than dismissing it.

## Stop condition

Stop only for an explicit polynomial inverse with all four identities, or an explicit characteristic-zero Keller pair with exact nonzero Jacobian and rigorous independently checkable noninvertibility.
