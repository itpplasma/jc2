# Split-face components obstruct the common weighted-loop identification

24 September 2026. AUTHOR-PROOF; independent review required.
Owner: row8c_fibre_adapter. Base ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6.

## Exact conditional result

Assume the actual original-plane Keller source satisfies the split first-free
face and complete same-coordinate projection hypothesis of
`research/autonomous-20260923/row8c-index-placement-max/application.md`,
Sections 1 and 3. Let the two first exceptional missing primes have DISTINCT
image components C0,C1, both nodal. They have e=3,f=1 by that reviewed result.
Let h_i be the reviewed positive component-knot fibre, with its component
normalization traversed once. Define eta to be a large common weighted (2,3)
loop in the SAME output coordinates, at a generic offset from their common
weighted leading curve.

Then eta and h_i are not conjugate in the complete target complement, for
either i. In particular there is no annulus in that complement identifying
these oriented loops, and no based connector can make them the same loop.
This is a conditional statement ON an actual source, not a construction of
one and not a refutation of the existence of the stated carrier.

It retires only the proposed direct identification with this particular
common weighted loop. It does not identify eta with the Q54 fibre; it does
not rule out equality of restricted monodromy actions of distinct loops.

Beyond the closest reviewed Kummer linking control, the additional input is
that the actual split face itself forces matching weighted leading equations.
The consumer is the proposed source-preserving Q54 fibre adapter. The first
checkpoint is its complete-link winding, already decisive for the indicated
loop-identification route.

## Proof

Write the common output coordinates as X=P,Y=Q. At the roots s=0 and s=1,
the first-blowup parameter w gives, from the ENTIRE regular restrictions,

    X_i(w)=w^2+a_i*w+b_i,
    Y_i(w)=epsilon_i*lambda*w^3+c_i*w^2+d_i*w+e_i,
    epsilon_0=-1, epsilon_1=+1, lambda != 0.

The quadratic and cubic leading terms follow from the reviewed regularity
argument: lower negative Laurent layers contribute strictly lower parameter
degrees. The source primes are birational to their image curves.

Shift w separately for each normalization to v=w+a_i/2. Its equations become

    X=v^2+B,
    Y=L*v^3+C*v^2+D*v+E,       L=epsilon_i*lambda.

Put Z=Y-C*(X-B)-E. Eliminating v gives the exact defining polynomial

    g_i(X,Y)=Z^2-(X-B)*(L*(X-B)+D)^2.                 (1)

Indeed Z=v*(L*(X-B)+D), so the formula vanishes; conversely the rational
inverse v=Z/(L*(X-B)+D) proves that (1) defines the irreducible image curve.
The denominator is a nonzero polynomial because L!=0. The displayed monic
quadratic in Y is irreducible also directly: X-B is not a square in C(X).

Give X,Y weights 2,3. The unique weight-six part of g_i is

    Y^2-lambda^2*X^3.                              (2)

All other terms have weight at most five. Consequently

    I_ij := deg_w g_j(X_i(w),Y_i(w)) <= 5,          (3)

because its degree-six terms cancel. The substituted polynomial is not zero:
otherwise irreducibility would make Ci=Cj, contrary to hypothesis. Thus
I_ij is a nonnegative integer, including degree zero if the polynomial is a
nonzero constant. No target intersection isolation is assumed.

Choose a parameter circle outside its finite zeros. A sufficiently thin
parallel section of Ci along that circle has winding I_ij around Cj, by
the argument principle and a small normal homotopy avoiding Cj. The thin
component torus's positive meridian has zero winding about Cj. The component
fibre h_i has longitudinal degree one, so adding its meridional framing does
not change this coordinate. Hence

    link_Cj(h_i)=I_ij<=5.                          (4)

This only uses the other-component coordinate of linking; no choice of
self-framing or section formula affects it.

Choose A != 0 with A^2 != lambda^2 and define

    eta(theta)=(R^2*exp(2i*theta), A*R^3*exp(3i*theta)).

The leading term of each g_i(eta) is
(A^2-lambda^2)*R^6*exp(6i*theta), so for sufficiently large R,

    link_C0(eta)=link_C1(eta)=6.                    (5)

For the complete divisor D, choose A also outside the finitely many zeros of
all other reduced components' nonzero weighted initial forms at (1,A).
Then their dominant terms likewise ensure eta avoids D for sufficiently
large R. The other components do not alter (4) or (5).

Winding under g_j is a homomorphism from the fundamental group of the complete
complement to Z. It is unchanged by conjugation. Equations (4) and (5)
therefore forbid the asserted conjugacy or annulus. This proves the claim.

## What survives for a monodromy adapter

The reviewed nodal transport still gives rho(h_i)|S_i=rho(m_i)|S_i, a
3-cycle, on each actual prime's separately transported cluster. The present
proof does NOT imply rho(eta)|S_i differs from this action. Monodromy can
kill a loop difference with nonzero integral linking, and eta has not even
been shown to preserve S_i.

To transfer ACTION rather than the loop, a candidate must first prove eta
preserves the same S_i and then prove the based difference eta*h_i^{-1}
acts pointwise trivially there (with a fixed convention for composition).
The C/126 trivial-meridian statements only concern the precise conjugates
selected by the component tube. They cannot be applied to arbitrary
conjugates: their conjugating path may transport S_i to a different cluster.
Neither the degree bound above nor abelian linking provides that information.

A genuine Q54 adapter may instead identify its fibre with a different
peripheral slope or a different JSJ piece. Its cable presentation alone
specifies no embedding into this actual complete target complement. Thus
this proof leaves Q54 placement and row 8c OPEN.

## Source-pinned dependencies

- Split producer: research/autonomous-20260923/row8c-index-placement-max/application.md,
  Sections 1 and 3; review-astra/review.md in that directory.
- Actual same-prime action: research/coord-20260922/bp1-row8c-nodal-transport-repair/proof.md
  and review-luna-max/review.md.
- Closest linking control: research/coord-20260922/bp1-row8c-full-link-fibre-control/proof.md
  and review-luna-low/review.md.
- Q54 scope: research/autonomous-20260923/row8c-two-level-transport-low/proof.md.

No computation or new literature import is needed for this symbolic proof.
No authority, shared index, commit, push, or other worker file was changed.
