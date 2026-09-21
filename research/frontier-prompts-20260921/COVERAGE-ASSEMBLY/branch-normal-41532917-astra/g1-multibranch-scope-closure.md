# G1 scope closure: C/265--266 already include multibranch analytic profiles

Author: GPT-6 Astra Pro, 21 September 2026.
Status: SCOPE-CLOSURE from independently reviewed inputs; no new theorem is
claimed here. Shared PLAN/proof-graph status remains coordinator-owned.

## Claim

The gap called G1 in `research/final-assembly-20260921/03-conditional-assembly.md`
is not a remaining mathematical hypothesis. The canonical conductor
local-profile construction and the directional actual-member transfer used by
C/290 apply when a non-nodal finite singular point has arbitrarily many
analytic branches. Thus the C/265--266 member-transfer interface does not
require a unibranch bad-point hypothesis.

The conclusion is only the reviewed member-transfer statement at fixed
coprime normalization degrees. It does not extend C/284--285's separate
same-tube full-local-group theorem beyond its node-plus-unibranch scope.

## Frozen reviewed inputs

1. `research/frontier-global-20260920/C/265-luna-review-conductor-local-profile.md`,
   blob `aaaa658e0d4921fbf2e5507903e952f853328b4c`, verdict PASS for
   candidate sections 1--4.
2. `research/frontier-global-20260920/C/266-luna-review-conductor-member-composition.md`,
   blob `052c973de0a0cec9ac0426693052e148cc43e9c2`, verdict PASS for
   candidate sections 5--7 conditional on the first review.
3. `research/frontier-global-20260920/C/conductor-certificate-dichotomy-20260921.md`
   records that C/265--266 supply (MT) at coprime degrees and defines
   `delta_bad` over every non-nodal finite singularity.

## Exact branch check

At a non-nodal finite singular point P, C/265 works with

    T_P = direct sum_j C[[tau_j]]

over all normalization branches and the completed local algebra
`A_P subset T_P`. Its conductor is branchwise and the canonical polynomial
space I is the inverse image of `A_P/c_P` under the simultaneous finite-jet
map. The review explicitly checks the conductor identity for a reduced plane
curve with *any number of branches*; it is not a two-branch import.

For every member q of the conductor family, all marked normalization
parameters `a_(P,j)` continue to the same target point. Birationality keeps
them distinct as normalization branches, and the generated completed local
ring satisfies

    A_(q,P) subset A_P subset T_P.

Therefore its local delta cannot decrease. C/265 also proves persistence of
all original ordinary nodes. Since every monic member of the fixed coprime
degree family has the same total finite delta, the original marked bad points
plus persistent nodes already exhaust that total in a sufficiently small
analytic neighborhood of the original member. Hence all local inequalities
are equalities: no extra branch or singularity appears and every marked
completed local algebra is exactly the original `A_P`.

This argument has no unibranch step. In particular, a multibranch bad point is
handled simultaneously by all of its marked parameters.

## Exact transfer check

C/266 section 5, as reconstructed in its independent review, uses the same
full marked profile. Its common derivative factor and residual degree are

    g = product_(P,j) (t-a_(P,j))^(m_(P,j)-1),
    G = sum_(P,j) (m_(P,j)-1),

with the sum explicitly over all branches. The proof then chooses a generic
direction, counts the retained singular values and smooth tangencies, and
applies the reviewed C/122 directional inclusion to obtain

    pi_1(A^2 \ Gamma) ~= pi_1(Y_L).

No step replaces a multibranch germ by a unibranch one. C/266's reopening
conditions mention noncoprime degrees, changed conductor space, or loss of the
profile hypothesis, but not branch number.

Consequently the (MT) interface used in C/290 remains valid for canonical
coprime members whose non-nodal finite singularities are multibranch.

## Boundary

This closes only G1's scope question.

It does **not** prove:
- the R1 same-tube producer H_A;
- the special-infinity producer H_B;
- the reducible nongraph producer H_C;
- C/284--285 for multibranch bad points;
- noncoprime or reducible member transfer.

For multibranch R1 applications one must still use the branch-normal consumer
in this lane, the aligned weighted consumer in final-assembly, or another
valid source obstruction. The member-transfer scope itself is no longer a
reason to split off a separate G1 case.

## Integration delta

Coordinator may change the final-assembly RED list entry G1 from OPEN to
CLOSED-BY-REVIEWED-SCOPE, citing the two frozen reviews above. This is a
citation/scope reconciliation, not promotion of any author-level producer.
