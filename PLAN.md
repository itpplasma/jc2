# JC2 — R26 audited degree-125 frontier

18 September 2026. **OPEN.** Work directly on `main`. No polynomial inverse and no genuine plane Keller counterexample has been obtained.

The primary frontier is no longer the R25 `g=36` source-passport campaign. Two changes drive the reset: the degree pair `(72,108)` now has exact external exclusion certificates with an independent replay/audit, and the first source-level crosswalk for the next `(75,125)` Family-F2 frontier has now been derived directly from the literal toric Keller equation.

## Terminal contract and evidence boundary

For arbitrary `P,Q in C[x,y]` with `J(P,Q)=kappa in C*`, either produce polynomial `A,B` with

```text
A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V,
```

or an explicit characteristic-zero polynomial Keller counterexample with an independently checkable noninvertibility certificate.

Keep evidence grades separate: `PROVED HERE`, `QUOTED-CHECKED`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED`, `AUTHOR-PROOF`, `CONDITIONAL`, `OPEN`. A fixed-degree certificate is never unrestricted JC2, and a normalized carrier witness is never an actual source-support theorem.

Primary graph: `docs/proof-graph-r26.yaml`.
Primary notes:

```text
research/r26-degree125-frontier/00-72-108-external-audit-and-reset.md
research/r26-degree125-frontier/01-f2-toric-recurrence-crosswalk.md
```

Exact arithmetic/symbolic regressions:

```text
research/r26-degree125-frontier/check_frontier_reset.py
research/r26-degree125-frontier/check_f2_first_resonance_crosswalk.py
```

## Conditional degree reset: `(72,108)`

GGHV 2022 leaves one sub-125 degree pair, `(72,108)` up to reversal. More precisely, its two degree-108 standard-pair rows are `(8,28)` and `(9,27)`; the paper discards `(9,27)` and reduces the remaining `(8,28)` case in Proposition 4.3 to two explicit Laurent/Newton systems.

A 2026 exact-certificate artifact excludes both transcribed systems. A separate public adjudication reports a different-platform replay, independent first-block reconstruction, independent replay of the hard and unit identities, transcription checks, and explicit audits of normalization/case/division/layer loss modes.

Repository status:

```text
GGHV reduction / Prop. 4.3             QUOTED-CHECKED external input
both transcribed systems impossible    EXTERNAL-EXACT-INDEPENDENTLY-AUDITED
degree (72,108) impossible             CONDITIONAL on GGHV exhaustiveness
```

Do not promote this to `PROVED HERE` until this repository performs its own frozen replay/review. But do not spend the primary mathematical budget rebuilding `g=36` source trees while the stronger exact exclusion exists.

## `(r,s)=(2,3)` fallback after the reset

In the standing R25 sector `deg P=2g`, `deg Q=3g`, `g=u+v`; hence `g=36` is exactly `(72,108)`. Under the audited external chain, all five old R25 `g=36` packets become controls.

The next sector gcd is `g=42`, with packets

| `(u,v)` | `e=2v-u-1` | `mu` range |
|---|---:|---:|
| `(10,32)` | 53 | `106..116` |
| `(12,30)` | 47 | `94..116` |
| `(14,28)` | 41 | `82..116` |
| `(16,26)` | 35 | `70..116` |
| `(18,24)` | 29 | `58..116` |
| `(20,22)` | 23 | `46..116` |

For `(10,32,53)`, `mu=114,115,116` forces one other multiplier-one cubic and `A_inf=117`; at `mu=116` the unique generic-infinity packet is

```text
(e_inf,f_inf,a_inf,k_inf)=(116,1,117,118).
```

This remains the sector-specific fallback, not the globally first fixed-degree target.

## Global degree-125 frontier: Family F2

Conditional on the complete-chain classification plus the audited `(72,108)` closure, the first maximum-degree-125 row is

```text
(deg P,deg Q)=(75,125),
gcd=25,
(r,s)=(3,5),
Family F2, j=1,
A0=(5,20),
```

up to pair/order conventions. Public work on this case remains OPEN and explicitly identifies the actual-standard-pair-to-source/carrier attachment as a principal gap.

## New banked theorem: exact F2 toric recurrence

For the F2 edge

```text
w=x y^5,
t=y,
x=w t^-5,
```

define

```text
p=t^15 P,
q=t^25 Q.
```

Then `det d(x,y)/d(t,w)=-t^-5`, so the literal Keller equation is exactly

```text
E_k = sum_{i+j=k}[(i-15)p_i q_j' + (25-j)p_i' q_j],
E_k=0 for k<36,
E_36=-kappa.
```

Thus the first nonzero Keller endpoint is row `36` for structural reasons, not a carrier convention.

With leading edge

```text
p_0=lambda_P R^3,
q_0=lambda_Q R^5,
deg R=4,
```

the common-power particular is the binomial law

```text
PH^5=QH^3.
```

Its first bands include

```text
Q24=(5/3)(lambda_Q/lambda_P) R^2 P14,

Q23=5 lambda_Q(3 lambda_P R^3 P13+P14^2)
    /(9 lambda_P^2 R),
```

so the first nontrivial source-polynomiality condition is exactly

```text
R | P14^2.
```

After subtracting a common-power particular, a depth-`d` homogeneous Q residual `h` obeys

```text
5 R h'-(25-d)R' h=0,
h=c R^((25-d)/5).
```

There is no nonzero polynomial mode for `d=1,2,3,4`; the first resonance is exactly

```text
d=5: h=c R^4.
```

This identifies the independently observed first-resonance kernel `span(R^4)` directly from the source Keller equation.

The corrected native support also shifts at depth five. With

```text
a_5=P10/(lambda_P w R^3),
Q20=lambda_Q w R^5 b_5,
```

the resonance contribution is

```text
Q20(tau_1)-Q20(0)
 = -tau_1 lambda_Q^2 R^4/(3 lambda_P^2),
```

which is polynomial. Therefore the resonance scalar is **not** killed by a `w=0` pole; the invariant datum is the quotient modulo `span(R^4)`. The exact checker passes 15/15 symbolic identities in the scoped replay. This theorem is `AUTHOR-PROOF`, not yet independently reviewed.

## What remains genuinely open in the F2 attachment

The recurrence itself and the location of the first resonance are no longer gaps. The load-bearing obligations are now:

1. import the primary F2 `j=1` standardization and every legal coordinate change exactly;
2. prove that an actual standardized `(75,125)` Keller pair has the literal depth-`1..5` support dictionary consumed by the recurrence;
3. prove the original-ring divisibility/polynomiality at depths `2..4` (`R|P14^2` and the K3/K4 successors), rather than assuming rational carrier formulas are polynomial;
4. carry the depth-five quotient class modulo `R^4`, not a chosen shear representative, into the later K5/K7 Hermite conditions;
5. identify the first later condition invariant under every legal standardization move.

### Success criterion

A useful next result is one of:

- a proved support/divisibility attachment, allowing existing exact F2 K5/K7 obstructions to consume an **actual** standardized Keller survivor;
- a typed refusal theorem identifying the first missing source coefficient/support condition and turning it into a new global constraint;
- a consistent full source reconstruction, promoted to an exact constructive counterexample lane.

A carrier-only contradiction is not success.

## Assets and controls

Reuse R23/R24 methods: rootwise nonsplitting, global divisibility, original-ring native support, and strict separation of formal recentering from legal polynomial moves. Reuse R17's compiler/mixed rows only after the F2 support packet is fixed. R25 collision/conductor/monodromy/infinity work remains a control and `(2,3)` fallback; it does not transfer automatically to `(3,5)`.

Do not repeat: `g=36` decorated source trees as primary work; raw full `St(75,125)`/high-memory Gröbner before the F2 attachment; target-only node counting; pair-only source trees; finite-flat rank surplus; pure permutation closure; unsupported cyclic-kernel generation; selected-component Kummer extraction; Heitmann 2.25 as a proved theorem; or any claim that the corrected depth-five resonance scalar vanishes by polynomiality.

## Branch audit

All four R22 worker tips remain strict ancestors of `main`. The R16 controller has one stale pre-R24 checkpoint commit ahead of its old merge base and is over one hundred commits behind current `main`; its mathematical evidence was already consumed. No worker contains a new mathematical delta worth merging.

## Ranked tactics

1. **Primary:** freeze the primary F2 `j=1` actual-source/support packet and prove the depth-`1..5` support dictionary under the legal standardization.
2. **Next:** attack `R|P14^2` and the K3/K4 polynomiality successors with R23/R24 original-ring divisibility methods.
3. **Then:** transport the depth-five quotient modulo `R^4` into the corrected K5/K7 Hermite system and consume only invariant conditions.
4. **Parallel review:** independently replay/audit the `(72,108)` exact certificate chain enough to decide whether to promote the conditional degree-125 reset inside this repository.
5. **Fallback:** continue the `(2,3)`, `g=42`, `(10,32,53)` packet from `(116,1,117,118)` only if the global F2 attachment stalls.

## Stop condition

Stop only for an explicit polynomial inverse with all four identities, or an explicit characteristic-zero Keller pair with exact nonzero Jacobian and rigorous independently checkable noninvertibility.
