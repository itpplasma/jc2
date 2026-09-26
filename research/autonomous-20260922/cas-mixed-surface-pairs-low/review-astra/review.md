# Independent Astra Low review: constant odd-part family

VERDICT: PASS

REVIEWED SCOPE: On S=Spec C[x,v,w]/(x²w-v(v−1)), every
F=w²+x+x³w³+β(2v−1), β∈C*, has an actual critical point in D(x).
It therefore admits no regular mate with nonzero constant bracket, of any
degree. The independent certificate below also proves this for β=0.

FIRST BAD BRIDGE: none.

## Frozen inputs

Review base HEAD: `dd6f65e5a781ef523952dc18635db448064e4171`.
The candidate files were untracked. Their exact added-file patch is retained
as `frozen.patch`, SHA-256
`96179115d7dcc7e0cd0d1dafd613b187c2ef3424fdc8a8fdb4f901f627a341d7`.
It contains `report.md` and `constant_odd.py`, with respective SHA-256:

- `eed71d834c720a0f30d3297a80b69345fc9753108daa8c1bea04552348c31679`
- `c4eaa128b6eab99770676670478612dd3923047bcc713b59e2b5e52318064d20`

The reviewed claim is the final “Constant odd part” section, not the
independent correctness of the preceding 12+27 finite experiments.
The existing affine-separated review was read for scope and reused without
reopening it; this proof imports none of its lemmas.

## Reconstruction and independent behavioral oracle

Put z=2v−1. The open surface D(x) is isomorphic to
Spec C[x,x^−1,z], with v=(z+1)/2 and w=(z²−1)/(4x²).
Thus ordinary differentiation in x,z tests the actual surface differential.
The surface itself is smooth: a simultaneous zero of the derivatives of
x²w−v(v−1) would require x=0 and v=1/2, incompatible with its equation.

The author checker was replayed successfully. Independently, `oracle.py`
substitutes this chart into F, differentiates, and eliminates z, without
importing E, Q, the intrinsic bracket, or author code. It obtains

    64x⁵ F_x = U = 64x⁵−3xz⁶+9xz⁴−9xz²+3x−16z⁴+32z²−16,
    32x⁴ F_z = V = 32βx⁴+3xz⁵−6xz³+3xz+8z³−8z,
    Res_z(U,V) = 150994944 x¹² P_β(x),

where P_β is exactly the polynomial displayed in the frozen report.
The oracle checks identically over QQ[β] that its degree in x is 19,
leading coefficient 5184, and constant coefficient −1024. For every
specialization β∈C, algebraic closedness gives a root α, and α≠0.
The z-leading coefficients of U,V are −3α and 3α. Neither vanishes, so
specialization preserves both degrees and resultant formation. A zero
resultant therefore gives a common finite root ζ∈C, with no root-at-infinity
exception. The chart denominators are powers of α and are nonzero.
Consequently (α,(ζ+1)/2,(ζ²−1)/(4α²)) is an actual point of S where dF=0.
This argument includes β=0; no parameter exception remains.

The author's alternate elimination was checked too:
E=x−4w²−3x³w³, A=2w+3x³w²,
Q=(1+4x²w)A²−4β²x⁴, and Res_w(E,Q)=9x¹⁰P_β.
At α≠0 their leading w coefficients −3α³ and 36α⁸ are nonzero.
For β≠0, Q=0 forces A≠0. Setting z=−2βα²/A recovers the unsquared
condition and z²=1+4α²w. Thus squaring introduced no unusable common
root in the reviewed parameter scope. No saturation or generic-parameter
argument is being substituted for all-specialization reasoning.

At z=0 the derivative F_z=β is nonzero for β≠0. Hence the old branch-curve
critical-point obstruction is indeed absent and supplies no premise here.
At any critical point of a regular function, its bracket with every regular
function vanishes, so it cannot equal a nonzero constant. This needs no
normalization theorem, rational-mate exclusion, or degree bound.

The independent oracle also checks gradients of submersion controls x and
x+βz, a function with a prescribed critical point, and a deliberate addition
of x removing that prescribed critical point. Both checker and oracle
completed with exit code zero; `oracle.log` contains exact output. These
behavioral controls supplement the universal symbolic certificate and are
not its proof.

REPLACEMENT ARGUMENT: none required. The direct-chart resultant above is
an independent stronger proof including β=0.

CONDITIONAL SUFFIX THAT SURVIVES: application to any transformed output
requires that the actual output belongs to this exact family on this carrier.

UNNECESSARY DEPENDENCIES: the finite 12+27 experiments, affine-separated
exclusion, variable-leading exclusion, branch-curve obstruction, and any
source-plane adapter are unnecessary to this theorem.

NON-CLAIMS: the 12+27 finite searches are not universal evidence and were
not audited here. No all-mixed-output exclusion, universal submersion
boundary-degree theorem, original Keller-source transfer, rational-mate
exclusion, unrestricted JC2 result, or literature novelty certification.
Both retained restrictions are w²±β, of degree two, but this one family
does not establish the full submersion-line-degree producer.

REOPENING CONDITION: changed family, carrier, or parameter range beyond
this statement requires a new audit. No Max escalation was needed.

Independent oracle SHA-256: `f421428d5b03337132d7e3d50bb976326cf77821aa3729bbd6fc40ee82ff31bc`.
