# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

## Terminal contract and evidence boundary

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Keep `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, and `OPEN` separate. A fixed-degree certificate is never unrestricted JC2, and a normalized carrier witness is never an actual source-support theorem.

Primary graph: `docs/proof-graph-r26.yaml`.
Primary notes:

```text
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md
research/r26-degree125-frontier/01-f2-toric-recurrence-crosswalk.md
```

Scoped exact regressions:

```text
research/r26-degree125-frontier/check_frontier_reset.py
research/r26-degree125-frontier/check_f2_first_resonance_crosswalk.py
```

## Conditional degree reset

GGHV 2022 leaves `(72,108)` (up to reversal) as the only degree pair below maximum degree `125`. More precisely, the paper discards its `(9,27)` degree-108 standard-pair row and reduces the remaining `(8,28)` row in Proposition 4.3 to two Laurent/Newton systems.

A 2026 exact-certificate artifact excludes both transcribed systems. A separate public adjudication reports a different-platform replay, independent first-block reconstruction, independent replay of the hard and unit identities, transcription checks, and audits of normalization/case/division/layer loss modes.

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
```

up to pair/order conventions. Current public work remains OPEN and identifies the actual-standard-pair-to-source/carrier attachment as a principal gap.

## Banked R26 source theorem: K1--K4 and first resonance are forced

For the normalized F2 edge

```text
w=x y^5,
t=y,
x=w t^-5,
p=t^15 P,
q=t^25 Q,
```

the literal Keller equation is

```text
E_k=sum_{i+j=k}[(i-15)p_i q_j'+(25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

With

```text
p_0=lambda_P R^3,
q_0=lambda_Q R^5,
deg R=4,
```

the common-power particular is `PH^5=QH^3`. If rows below depth `d` agree with it, a rational residual `h` at row `d` satisfies

```text
5 R h'-(25-d)R' h=0.
```

For `d=1,2,3,4`, a nonzero rational solution would force every root multiplicity of the degree-four polynomial `R` to be divisible by five. Hence no such rational residual exists. The actual literal rows therefore equal the rational common-power particulars through depth four.

Since the actual Q bands are polynomial, this forces the original-ring divisibilities

```text
K2: R | P14^2,
```

```text
K3: R^4 |
    27 lambda_P^2 R^6 P12
  + 18 lambda_P R^3 P13 P14
  - P14^3,
```

```text
K4: R^7 |
    81 lambda_P^3 R^9 P11
  + 54 lambda_P^2 R^6 P12 P14
  + 27 lambda_P^2 R^6 P13^2
  - 9 lambda_P R^3 P13 P14^2
  + P14^4.
```

Thus K1--K4 are consequences of the literal Keller equation **once the normalized F2 support packet has been legally reached**. They are not independent carrier assumptions.

At depth five the homogeneous kernel is exactly

```text
span(R^4).
```

The corrected native support shifts there. With

```text
a_5=P10/(lambda_P w R^3),
Q20=lambda_Q w R^5 b_5,
```

the resonance contribution is

```text
Q20(tau_1)-Q20(0)
=-tau_1 lambda_Q^2 R^4/(3 lambda_P^2),
```

which is polynomial. Therefore literal polynomiality does **not** kill the resonance scalar; the invariant datum is the quotient modulo `span(R^4)`. The current scoped symbolic checker replays 22 exact identities. This node remains `AUTHOR-PROOF` pending independent review.

## Primary open producer: actual-support standardization

The recurrence, K1--K4 source divisibility, and the location/nature of the first resonance are no longer the gap. The first unsupported implication is now:

```text
actual degree-(75,125) F2 Keller pair
  => legal standardization lands in exactly the normalized literal support packet
     with every nonzero guard and quotient datum consumed later.
```

### Exact next action

1. Import the primary F2 `j=1` complete chain and every legal coordinate change.
2. Track each support vertex/band and nonzero coefficient through those changes.
3. Identify `R,P14,P13,P12,P11` and the depth-five quotient intrinsically on the standardized actual pair.
4. Carry the quotient class modulo `R^4`, not a chosen shear representative, into the corrected K5/K7 Hermite conditions.
5. Identify the first later condition invariant under every allowed standardization choice.

A useful result is either a proved attachment allowing an exact K5/K7 obstruction to consume an **actual** standardized Keller survivor, a typed refusal theorem giving a new global source constraint, or a fully consistent reconstruction that becomes an exact counterexample lane. A carrier-only contradiction is not success.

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

Use this only if the global F2 standardization lane stalls.

## Assets and stop list

Reuse R23/R24 methods: rootwise nonsplitting, global divisibility, original-ring native support, resonant kernels, and strict separation of formal recentering from legal polynomial moves. Reuse R17's compiler/mixed rows only after the F2 support packet is fixed. R25 collision/conductor/monodromy/infinity work remains a control and `(2,3)` fallback; it does not transfer automatically to `(3,5)`.

Do not repeat: `g=36` decorated source trees as primary work; raw full `St(75,125)`/high-memory Groebner before the F2 attachment; target-only node counting; pair-only source trees; finite-flat rank surplus; pure permutation closure; unsupported cyclic-kernel generation; selected-component Kummer extraction; Heitmann 2.25 as a proved theorem; or any claim that the corrected depth-five resonance scalar vanishes by polynomiality.

## Branch audit

All four R22 worker tips remain strict ancestors of `main`. The R16 controller has one stale pre-R24 checkpoint commit ahead of its old merge base and is over one hundred commits behind current `main`; its mathematical evidence was already consumed. No worker contains a new mathematical delta worth merging.

## Ranked tactics

1. **Primary:** prove/refute the actual F2 support standardization through depth five.
2. **Then:** transport the quotient modulo `R^4` into corrected K5/K7 and consume only invariant conditions.
3. **Parallel review:** independently replay/audit the `(72,108)` chain enough to decide whether to promote the conditional degree-125 reset internally.
4. **Fallback:** continue the `g=42`, `(10,32,53)` packet from `(116,1,117,118)` only if F2 stalls.
5. **Constructive symmetry:** reconstruct every exact survivor rather than dismissing it.

## Stop condition

Stop only for an explicit polynomial inverse with all four identities, or an explicit characteristic-zero Keller pair with exact nonzero Jacobian and rigorous independently checkable noninvertibility.
