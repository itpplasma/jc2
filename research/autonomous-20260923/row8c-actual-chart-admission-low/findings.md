# Actual row-8c admission to the global plane chart

23 September 2026. Owner: row8c_actual_chart_admission_low. Reader: controller.
Status: OPEN bridge; no new exclusion and no counterexample to chart admission.
Inspected base: `6b1ee7350d5b2f354d60b539eead9a9ae99e4567`.

The desired implication is from an actual Keller finite normalization
`X=A2 -> Y -> A2`, with the marked (N)/(1,9) cable-cover datum, to a
completion of the SAME X containing
`Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N`, with E1,E2,E3 of full boundary valence
two and the prescribed M and N markings. The reviewed NQ reconstruction
then supplies global coordinates `C[f,u]` and `y'=c f^5 u+beta(f)`.
Consumers are NQ, AM reduction, and E1 pole-degree transfer. This task
does not reopen their chart-scoped proofs.

The first unsupported implication is identification of the marked covering
Seifert piece with a literal chain in the full algebraic boundary, after
allowed modifications relative to M and N. The actual-source interface
C/201 supplies a full SNC blowup tree, its S3 boundary, and the same finite
normalization. It supplies neither this marked simplification nor its
valence conclusion.

The source of the proposed identification is
`research/coord-20260922/fable-row8c/advice.md`, section 1.2(A), explicitly
AUTHOR-READING. Its appeal to normal-form plumbing and JSJ uniqueness does
not provide a sequence of algebraic contractions relative to M and N.
The `bb2-r8c-A-plumbing-check/proof.md` final paragraph expressly certifies
only the chain arithmetic on its ansatz. Conversely,
`bb3-r8c-keller-leading-forms/review-opus/review.md`, card and section 2,
assumes full valence two and uses it to force the four blowups on Gamma.
Thus there is no checked entrance theorem between these endpoints.

## Boundary blowup test

There is a modification compatible with every actual source, conditional
on that source having the requested twig. Blow up a free point of E2,
away from every other boundary component and every marked curve germ.
Retain the exceptional curve H in the FULL boundary. E2 becomes a (-3)
curve of valence three, H is a (-1) leaf, and Mbar, E1, E3 and N retain
their self-intersections and divisorial valuations. The original affine
plane is untouched. Any existing resolved map to the target remains a
morphism after composition with this blowup; its finite normalization
and covering data are unchanged. The full plumbing boundary remains S3
by the local boundary-blowup argument of C/201.

For a rational function S of generic order v along E2, the new exceptional
valuation is v if the point avoids its residual zero/pole locus. For the
source two-form its order is kappa(E2)+1. These statements follow directly
from local coordinates E2={t=0}, the blowup t=a,z=a b, and
`dt wedge dz=a da wedge db`. They require no numerical search.

This tests the quantifier: full valence two cannot be demanded of an
arbitrary chosen source resolution. It does NOT refute existence after
allowed modifications, since contracting H exactly reverses the test.
Nor is this a realized residual Keller source. The closest explicit source
tree control remains the bb2 Morrow/Ramanujam construction, whose pair has
Jacobian zero; it cannot be upgraded to an actual-source countermodel.

The unresolved checkpoint is a relative simplification theorem: every
extra branch meeting the M-to-N corridor must be removable by algebraic
boundary modifications while retaining X and both markings, and the
result must have the stated weights and pole data. A topology-only
normal-form move is insufficient. No proof or fully actual-source
countermodel was obtained. The dimension-two content is the boundary
curve intersection/plumbing structure; the three-dimensional control in
`docs/control-normalization.md` has no such marked curve corridor, so
these implications do not assert its invertibility.
