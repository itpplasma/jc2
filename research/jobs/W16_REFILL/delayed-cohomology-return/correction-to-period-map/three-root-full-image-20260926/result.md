# Three-root period image: first full-row blocker

**Disposition: precise unresolved full-array image.** Consumer `W16_INTEGRALITY`;
assigned capsule `W16_REFILL/delayed-cohomology-return/correction-to-period-map`.
Base commit: `787e9a8cf043b12a1e2fedf00d590361be97f4c6`.

## Frozen source scope and established edge

Keep the selected `q_chart=1` source ring
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`, and one unchanged
finite pair with `P,Q in I`, `J_st(P,Q)=kappa in C*`, and all finite arrays
for `B^2-A^3=z^D G`. The branch under study has `p=3d`, `q=2d`,
`A0=R^2`, `B0=R^3`, `deg R=3d`, three distinct roots, nonpower `T^d=R`,
`d>=4`, `delta>=2`, `D>=3`. All coefficient arrays and literal membership
conditions remain on this same pair.

The reviewed first-return obstruction is the class of

    omega = T*((p-1)*a^2/(2*p^2)-b/p) ds,  a=A1/A0, b=A2/A0,

in the full character-T meromorphic exactness quotient. The exact quotient has
dimension `n-1=2`; both reciprocal-chart endpoint rows force zero infinity
residues, leaving a one-dimensional zero-infinity quotient. For
`H=Delta A2`, the correction map is
`H -> [-T*H/(p*R^2) ds]`. Actual `I`-lifts with degree at most `3(d-2)` span
that remaining scalar, while preserving both memberships and the order-two
power row. This advances only the unrestricted membership/order-two map.

## Full-row image calculation and first blocker

The spanning lifts are paired as
`Delta P=3*C0^2*V`, `Delta Q=2*C0*V`, where `C0=L_d(R)` and
`V=L_(d-2)(S)` are in the same literal source ring. This is a valid exact
membership and order-two power calculation. It is not a direction in the
required locus: for the known common-polynomial control the outputs are
functions of one polynomial, so `J_st(P,Q)=0`. It fails the first required
Jacobian row `J_st=kappa!=0` outright.

For an arbitrary nonzero-J finite array, the coefficient of the Jacobian
row changed by a proposed `Delta A2` correction depends on the still-free
lower and higher coefficients of that *same* pair. Neither the quotient
calculation nor the endpoint identities determine those coefficients. No
exact elimination or finite solution of the coupled coefficient equations
was obtained; replacing the nonlinear finite locus by its tangent, or
importing the zero-J family, would give a false image result. Thus the scalar
image of the complete nonzero-J locus is undetermined, and no exclusion or
existence claim follows.

## Hostile falsifier and remaining gap

The falsifier to any claimed universal miss is an explicit three-root
same-source finite pair satisfying every coefficient of `B^2-A^3=z^D G`,
the exact Jacobian row(s) with `kappa!=0`, and both full membership
conditions, whose scalar first-return class is nonzero. The falsifier to a
claimed full image is an exact full-row relation forcing its scalar to zero.
An independent behavioral oracle must substitute a proposed explicit pair
into the complete polynomial identities and both chart substitutions; no
such pair was found here, so this oracle was not run.

Remaining same-source gap: compute the image of the complete nonlinear
finite-array locus in the one-dimensional zero-infinity quotient, retaining
all actual coefficients, nonzero Jacobian, and both endpoints. This is the
first unresolved bridge. No q=1-to-q>1 or source-to-cover transfer is used.

## Provenance

Exact source rows used: frozen `endpoint-uniform-restriction-20260926/result.md`
and its reviewed reconstruction `astra-xhigh-20260926T013522Z/review-astra-xhigh-period/review.md`;
the former is the assigned base input, while the latter records the already
reviewed quotient, endpoint, and zero-J correction statements. This result
adds no computational claim and ran no verifier.
