# Luna review: E integral-direction zero-weight rigidity

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`08-integral-direction-zero-weight-rigidity.md`.

The DVR valuation calculation correctly shows that a regular affine source
direction is constant on a missing component when the complementary source
coordinate is genuinely polar. With nonconstant `tau_0`, the weight-face
factorization prevents negative-support cancellation, and the constant
Jacobian coefficient can only come from the literal `(x,\widetilde y)` pair
or its reversal. The stated affine-coordinate-change scope and the supplied
clean-room controls are correct. The Laurent ratio correction is also valid;
its residue is proportional to the first power of the ratio, not a mistaken
square.

## First unsupported implications

The note does not prove that both source coordinates cannot be regular at an
actual missing height-one prime, nor that every missing component admits a
regular affine-linear source direction. Thus the result is conditional on the
canonical-open/DVR lemma supplying a polar complementary coordinate. Even in
that sector, equality of the full polynomial restriction algebra with a
Laurent polynomial ring is unproved; a proper numerical-semigroup subalgebra
may remain and its first transverse layer must be analyzed.

**Status:** independent pass with scope; useful narrowing of E, not a
whole-plane Keller contradiction.
