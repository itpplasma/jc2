# Global exclusion of the finite one-boundary immersive sector

20 September 2026. **AUTHOR-PROOF; independent review required.**
This is a precise consumer of the already reviewed Euler/missing-sheet
machinery, with a direct proof of the zero-excess input. It is not a
rediscovery of the Euler identity and is not an unrestricted JC2 proof.
It replaces a failed isolated-endpoint contradiction by a same-source
finite-map contradiction at a clearly specified scope.

## 1. Exact theorem

Let Y be a smooth connected complex affine surface, let

    X=Y minus E be isomorphic to A2,
    E be a single smooth affine line,
    pi:Y -> A2 be finite and dominant of degree N.

Assume pi is etale on X and that its critical divisor is exactly
(e-1)E, with e>=2. Assume also that pi restricted to E is immersive at
EVERY finite point: its derivative along E never vanishes.

Then

    N=e+1,
    #(E intersect pi^-1(p)) <= 1 for every finite p.       (1)

Consequently such a map cannot have a multibranch boundary image whose
normalization identifies two distinct points of E.

All source, boundary, and finite-map hypotheses belong to the same Y.
There is no comparison between Euler characteristics of different models.

## 2. Every local missing fiber has length exactly e

Fix q in E. Immersivity allows a target linear coordinate A such that
its derivative in the tangent direction of E is nonzero at q. A source
coordinate change preserving E then gives coordinates (u,v) with E=(u=0)
and A composed with pi=v. For a second target coordinate B, the critical-
divisor assumption becomes

    partial_u(B composed with pi)=u^(e-1) eta(u,v),
    eta(0,0) != 0.

Integrating the convergent power series in u gives

    B composed with pi=b(v)+u^e gamma(u,v),
    gamma(0,0)=eta(0,0)/e != 0.

Therefore the local fiber algebra at q is a unit multiple of
C[[u]]/(u^e), of length e. In particular its local excess is zero. This
holds at a point mapping to a target self-intersection as well: use the
branch parametrized by this particular source point. No normal-crossings
hypothesis on the complete target curve is needed.

This is the step that cannot be asserted at a critical boundary
parametrization, a rank-zero point, or a singular normalizer point.

## 3. Use the whole polynomial source

The finite dominant map is flat of constant rank N: Y is smooth, hence
Cohen--Macaulay, and the target is regular of the same dimension. Every
point of X has local fiber length one by the etale hypothesis. Section 2
therefore gives, pointwise on the target,

    #X_p = N-e #E_p.

Integrate this identity using compactly supported complex Euler
characteristic and a finite algebraic stratification of the finite map.
Since chi_c(X)=chi_c(A2)=1 and chi_c(E)=chi_c(A1)=1,

    1=N-e.

This proves N=e+1. If two distinct points of E mapped to the same p,
their local lengths alone would require N>=2e. But e+1<2e for e>=2.
This proves (1).

No projective intersection term has been dropped. This is an affine
finite-map fiber count, using compactly supported Euler characteristic;
all finite target points are included in the stratification. The theorem
would not apply to a quasi-finite Y that omits other pieces of the full
normalizer, or to a localized source with a different Euler characteristic.

## 4. Exact consequence for the fixed nonmonic source algebra

Use the reviewed S=C[H,K,L,U,V,W] and smooth Y from note 03 here and
from the independently reviewed nonmonic-surface theorem. Suppose a
hypothetical P,Q in S satisfy J_(x,y)(P,Q)=1, with nonconstant boundary
image. The reviewed surface volume gives critical divisor 3E.

If S is finite over C[P,Q] and the boundary parametrization is immersive,
the theorem applies with e=4 and forces N=5 and an injective E image.
In particular, if the actual finite-identification input supplies a
multibranch value, its two normalization points in E would require N>=8,
a contradiction.

Thus, conditional on that actual nonproper-cycle input at its reviewed
scope, the nonmonic endgame reduces to

    either S is NOT the full finite normalization (other missing
    components occur outside this open surface),

    or the actual boundary parametrization has a critical point.   (2)

The condition in (2) is a genuine residual alternative, not a theorem
that either alternative can occur for a Keller pair. In the first case
one must track the additional missing components of the same actual
normalizer. In the second, non-Morse/rank-zero/cuspidal and higher strata
must retain their local fiber excess rather than use zero-excess formulas.

## 5. Relation to the new exact control and existing reviewed results

The finite nodal family in note 03 has this same Y, E=A1, e=4, and the
immersive self-identifying parametrization (t^2,t^3-t). It has degree 6M,
not five. It therefore MUST have a retained critical locus, independently
of the explicit source-Jacobian computation. The explicit nonconstant
Jacobian and its exceptional boundary zeros identify the actual failure
of the etale/critical-divisor hypotheses rather than a failure of
polynomial-plane realization or of retained symbolic ideals.

This is also why note 02's automatic local all-power containment cannot
produce this contradiction: it knows neither the full finite degree nor
the absence of retained ramification. The contradiction uses both on the
same complete source.

Reviewed dependencies kept at their scopes:

- ../frontier-essential-jets-20260920/06-global-euler-missing-sheet-identity.md
- ../frontier-essential-jets-20260920/165-y2-global-euler-repair-review/165-y2-global-euler-repair-review.md
- ../frontier-essential-jets-20260920/09-astra-nonmonic-surface-and-exact-volume.md
- ../frontier-essential-jets-20260920/09-astra-nonmonic-surface-and-exact-volume-luna-review.md
- ../frontier-survivor-gluing-20260919/154-y2-retained-missing-endpoint-review/154-y2-retained-missing-endpoint-review.md

The theorem itself does not need the cycle theorem: it excludes any
self-identification directly. The cycle is needed only to ensure such
an identification for the intended hypothetical Keller application.

## 6. Scope controls and exact unresolved implication

Automorphisms have no E and do not satisfy this theorem's nonempty-boundary
premise. Localized cyclic node examples have the wrong source Euler
characteristic. The quadratic non-Keller normalization and note 03 have
retained ramification, so the pointwise source-fiber identity used here
is false for them. Singular normalizer or nonimmersive-boundary controls
are not assigned local length e without a separate proof. Tangent or
higher multibranch target identifications ARE covered whenever the stated
source immersion and critical-divisor hypotheses hold.

The first unsupported generalization is precisely the implication that an
arbitrary surviving Keller source must reach this complete one-boundary
immersive sector, or that both alternatives in (2) are impossible. No
proof of either assertion is supplied. No fresh independent review or
repository gate PASS is claimed.
