# Independent review: generic-centre exclusion of the all-degree-one branch

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed packet:
`research/frontier-parallel-20260920/B0/35-generic-centre-all-fi1-exclusion.md`.
Base reviewed: `f6de2eaaee6cfdb869c3e19444c3d06b2216cf9f`.

## Verdict

The generic-centre argument is correct at its stated source scope.  For a
hypothetical non-birational literal RNS Keller pair, one may legally recenter
so that the special target cusp meets every irreducible component of the
actual nonproper set at finite smooth transverse points, away from component
collisions.  In that frame the alternative

    f_i=1 for every irreducible component of T=0

is impossible.  Hence some `f_i>1`, and the already reviewed finite
ramification lower bound is nonzero.

This removes the split branch; it does not close B0.

## Checks

For an irreducible nonproper component `D_alpha`, the difference map

    D_alpha^sm x C_beta^sm -> A2,   (y,z) |-> y-z

is dominant.  If its differential had rank at most one everywhere, the
tangent directions of the two independently varying curves would be equal
everywhere.  Both would then have constant tangent direction and be affine
lines.  The curve `V^r-beta^r U^s=0` is not a line for coprime `1<=r<s`,
including `r=1`.  Generic smoothness and removal of finitely many translated
bad curves therefore give simultaneous finite transverse intersections with
all `D_alpha`.  Intersecting this open set with the finite-etale centering
open is legitimate.

Packet 25's source translation plus target recentering preserves the literal
RNS rectangles: translating a supported monomial introduces only coordinatewise
smaller exponents, and the northeast coefficients remain `1` and `beta`.
Thus this generic target translate is a legal RNS frame.

If every `f_i=1`, each normalized component has degree one over the normalized
cusp.  After deleting `A_F cap C_beta`, the finite-etale pullback is therefore
the disjoint union of `mu` degree-one covers, so its sheet monodromy is trivial.
At a transverse smooth intersection with `D_alpha`, the puncture loop on the
cusp is a conjugate of a positive component meridian, not a proper power.
It follows that every component meridian acts trivially.  These meridians
normally generate the affine curve-complement group, so the full sheet action
is trivial.  Connectedness makes that action transitive; hence `mu=1`, contrary
to the non-birational branch.

## Scope and remaining gap

The conclusion is available after one generic legal recentering.  It does not
assert that a distinguished nongeneric RNS frame has an `f_i>1` component.
The factorization of `T`, the components `C_i`, and their degrees `f_i` may
change under recentering.

The surviving branch satisfies

    some f_i>1,
    R_fin,total >= mu - #(components of T=0) >= 1.

No reviewed upper bound contradicts this.  In particular, the false
unweighted comparison `R_fin<=I_fin` is not revived.  The next source question
is the exact generic-centre ramification/contact ledger, including all missing
weights and horizontal residue degrees.

