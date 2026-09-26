# Full nonzero-J image of the three-root period map: precise block

**Disposition: precise unresolved block.** Consumer: `W16_INTEGRALITY`.
Capsule: `W16_REFILL/delayed-cohomology-return/correction-to-period-map`.
Base: `4d967f008699ed1548b17e5db8da5bc41682c136`.

## Scope and exact scalar map

Retain one unchanged source pair in the selected `q_chart=1`, `e=2`,
`beta=s` carrier, with `I=C[s,t] intersect C[u,c]`, `u=1/s`,
`c=s^3*t+s`. Keep its complete finite coefficient arrays, both literal
membership conditions, exact `J(P,Q)=kappa` with `kappa!=0`, both chart
endpoints, and the full identity `B^h-A^k=z^D G`. This note makes no
source-to-cover transfer and no assertion that such an array exists.

In the retained nonpower `M=3d`, `d>=4`, `A0=R^2`, `B0=R^3`,
three-distinct-root stratum, let `T^d=R`, `eta=(T/R) ds`, and

    S(A1,A2) = (p-1)*(A1/A0)^2/(2*p^2) - (A2/A0)/p.

The first-return class is `[S(A1,A2)*T ds]` in the character-`T`
meromorphic exactness quotient after the endpoint condition has removed the
infinity-residue coordinate. This quotient is one-dimensional. Fix any
nonzero linear coordinate `lambda` on it. The requested image is exactly

    Im_full = { lambda([S(A1,A2)*T ds]) :
      (A_i,B_j,G_l) satisfy every coefficient of B^h-A^k=z^D G,
      every coefficient of J(P,Q)=kappa, both complete membership rows,
      A0=R^2, B0=R^3, and the retained endpoint conditions,
      for one and the same finite P,Q and some kappa in C* } subset C.

For the two-distinct-root `M=3d` stratum the target quotient is zero, so
this return's image is `{0}` on the complete locus, regardless of Jacobian
compatibility. That is an exact no-obstruction result for this return only.

## What the complete equations currently imply

Since `D>=3`, coefficient order two of the power identity is an exact row:

    h*B0^(h-1)*B2 + binom(h,2)*B0^(h-2)*B1^2
      = k*A0^(k-1)*A2 + binom(k,2)*A0^(k-2)*A1^2.

Together with the preceding rows it admits the common-root order-two
variation reviewed in `astra-xhigh-20260926T013522Z/review-astra-xhigh-period/review.md`:

    Delta A2 = h*R^(h-1)*V,   Delta B2 = k*R^(k-1)*V.

The two membership rows admit finite lifts of these variations at the stated
degree bounds, including both endpoints. These facts compute the image on the
membership-plus-order-two-power relaxation: it spans the one-dimensional
three-root quotient. They do not compute `Im_full`.

The supplied full-polynomial realization is proportional to a common
polynomial `C` in both outputs, so its Jacobian vanishes identically. It is
therefore outside the required `kappa!=0` locus. Moreover, for a general
nonzero-J pair the linearized Jacobian row on a correction `(X,Y)` is

    dJ_(P,Q)(X,Y) = X_s*Q_t + P_s*Y_t - X_t*Q_s - P_t*Y_s.

A tangent vector satisfying this row is only first-order admissible. It does
not establish a finite curve of arrays satisfying every higher power row,
Jacobian row, and membership row. Conversely, the zero-J common-root family
cannot show that the full scalar image is onto. The exact period coordinate
is affine-linear in `A2` only after `A0,A1` are fixed; the full locus can
constrain those same rows and coefficients jointly.

Thus neither `{0}` nor `C` (nor any other subset) has been proved for
`Im_full` in the three-root stratum. There is no new separating relation from
the full equations in this work. This is a block at the precise missing
implication, not a finite-prefix failure or a source counterexample.

## Next falsifier

Compute the image of the displayed scalar map on the *full same-array*
coefficient locus after localization at `kappa`, with both endpoint
membership maps imposed. A proof of `{0}` needs an exact relation among the
full rows forcing `lambda([S*T ds])=0`; a proof of `C` needs finite nonzero-J
families realizing arbitrary values while retaining all rows and endpoints.
A tangent-space rank, a zero-J family, a finite prefix, or a residue
calculation is insufficient. This return is already exhausted on the
specified two-root `M=3d` branch because its target is zero. No conclusion
here applies to reciprocal-integrality suffixes, `q>1`, other chart
parameters, or universal W16 coverage.
