# Independent Luna review: D0 intermediate branch curves and curved-family closure

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** This reviews D0/15 at
its stated constructor scope. It does not prove unrestricted D0 coverage,
RNS coverage, or JC2.

Frozen repository base: `c9d7df96cc3213df5dfd6cddaf3ffcf69235e27a`.
Reviewed packet hash:

    research/frontier-parallel-20260920/D0/15-intermediate-branch-curves-and-curved-family-closure.md
      3a93780df58584262c77f65570300dba33788d534643636cd9521340b7c7b4ea

The independent exact controls are in
`research/frontier-parallel-20260920/D0/check_intermediate_branch_closure.py`
(SHA-256
`8ca947679b965799139bf067d8a1d8260825b2dbd8f332815dffb741edb5a306`).

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/D0/check_intermediate_branch_closure.py
    PASS: independent D0 intermediate-branch closure controls

## Intermediate-branch admissibility

Let `F=(P,Q)` be an actual polynomial Keller map and let
`C(P,Q) subset E subset C(x,y)` be a finite intermediate field. On the
properness complement of the nonproperness set, the restriction of `F` is
finite etale, so the source normalization is unramified over that open
target. Ramification indices multiply in the tower

    C(P,Q) subset E subset C(x,y).

Therefore a ramified height-one branch of the finite intermediate
normalization cannot lie in the properness open. Its target image is a
curve contained in the nonproperness set. The packet's use of the quoted
Jelonek polynomial-parametrization theorem then implies rationality of that
curve and excludes nonconstant units in its affine coordinate ring: a unit
pulls back to a unit in `C[z]`, hence is constant by dominance.

This is a conditional source-faithful adapter. The imported
nonproperness-parametrization theorem is used at its recorded qualitative
scope; this review does not expand it to arbitrary surfaces or replace its
source hypothesis. The adapter must not be applied to an auxiliary critical
curve until the field embedding and target-image identification are proved.

## Quartic family `g_lambda`

For

    g_lambda(p,t)=lambda*p*t^4 - t^3/2 - 2*lambda*p^2*t^2
                  + (3*p/2-1)*t + lambda*p^3,

the derivative equation is exactly the displayed quadratic in `p`, and its
discriminant is

    Delta=64*lambda^2*t^6-48*lambda*t^3-64*lambda*t+9.

The exact resultant of `Delta` and `dDelta/dt` is a nonzero scalar times

    lambda^14*(1600000*lambda^2+177147).

The repeated-root substitution gives
`lambda=(9*t^2+4)/(24*t^5)` and then
`27*t^2+10=0`; the second derivative is nonzero there. Thus the packet does
not discard the two exceptional nonzero parameter values. The squarefree
degree-six hyperelliptic normalization has genus two, while removing the
single double factor at an exceptional value leaves squarefree degree four
and genus one. The independent replay verifies the derivative, discriminant,
resultant and finite-branch critical-value data.

The birational step is also load-bearing and valid at scope. The critical
curve has degree three over `C(p)`. At `p=0`, the two finite critical roots
have `t^2=-2/3` and distinct critical values `-2t/3`; the third branch has
the stated `p^-1` pole and distinct critical value. Hence the critical value
generates the cubic function-field extension, so the critical curve and its
affine target branch image are birational. The positive genus therefore
belongs to the actual target branch curve, not merely to an auxiliary
discriminant. Generic second derivative nonvanishing gives ramification
index two.

Applying the intermediate-branch adapter excludes every scalar `lambda`,
including the two genus-one exceptional values, for the displayed quartic
family. The `lambda=0` case is separately valid because the cubic equation
for `T` is monic over the original source ring, so a rational `T` is
polynomial and the Keller factorization cannot have a nonconstant factor.

## Arbitrary polynomial curvature family

For

    U=t^2-h,
    V=A(U)*(t^3-3*U*t)-t+C(U),

direct differentiation gives

    J_(h,t)(U,V)=1-3*A(U)*h.

At a critical point of the intermediate `t`-map,

    t^2=H(p)/(3*A(p)),
    v-C(p)=-(2/3)*H(p)*t,
    H(p)=3*p*A(p)+1.

Elimination gives the actual branch equation

    27*A(p)*(v-C(p))^2=4*H(p)^3.

The identity

    A(p)*[(27/4)*(v-C(p))^2 - 9*p
          - 27*p^2*A(p) - 27*p^3*A(p)^2] = 1

holds in the branch coordinate ring. When `A` is nonconstant, `A(p)` is a
nonconstant unit. No nonconstant polynomial parametrization from `A^1` can
exist: its pullback would make `A(p(z))` a scalar, forcing `p(z)` and then
`v(z)` to be constant. The critical curve is irreducible because
`p+1/(3A(p))` has an odd pole at infinity, and the formula recovers `t`
rationally from `(p,v)`, so the branch curve is source-faithful and
birationally identified. This excludes the full arbitrary `A != 0`, arbitrary
`C` family, including repeated roots of `A`.

The `A=0` case is correctly retained as a positive control: the map has
Jacobian one and an explicit polynomial inverse after the target shear.
The rational branch example with a repeated square `H` still has two poles
in its normalization parameter; it is not a polynomial parametrization and
therefore does not evade the unit obstruction. The exact checker replays
these identities.

## Scope and first unsupported bridge

The review promotes the following scoped result:

    actual intermediate-field ramification
    + identified affine target branch curve
    + non-polynomially-parametrizable branch
    -> no embedding into an actual polynomial Keller pair.

It closes the displayed quartic constructor for every scalar curvature and
the changed arbitrary-profile cubic family. It does not show that every
nontrivial intermediate field of an arbitrary RNS source has one of these
branch curves, and it does not exclude all rationally parametrized branch
curves or construct a counterexample. The remaining D0 task is a genuinely
different constructor outside these families, together with the unit-power
restriction-degree bridge and all-family coverage.
