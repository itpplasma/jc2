# Luna review: A0-11 source-kernel matrix factorization

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`11-source-kernel-matrix-factorization-and-trace-transfer.md` at author
commit `3de7743abd70eda22bc4ce5b51d4d85ffc218209`.

The finite source-kernel construction is correct conditional on the reviewed
A0-10 divisorial-module theorem and its A0-05 source-open/codifferent inputs.
The identifications `L_a=I_(D_a)`, `J_a=aI_(D_a)`, finite freeness, and the
matrix factorization `MN=NM=aI` are consistent. Determinant/Fitting orders
correctly use `e_q f_q`, and the completed retained/missing factors are not
confused with branch counts. The Gram-determinant ratio gives the stated
`Tr(beta_a)=d log(b_a)` sign, while the reflexive-power and transfer-kernel
formulas preserve same-image branch relations. The controls are properly
scoped: the non-Keller example exposes the polynomial trace-dual failure,
and localized/automorphism examples do not certify the polynomial theorem.

## First unsupported implication

No result forces the resulting class `c_a` to have an
`Hsat_0`-valued polynomial primitive, nor derives a contradiction from the
source-kernel factorization. SK1--SK7 produce and measure a nonzero hull
class; they do not annihilate it, imply coordinate-trace regularity, or close
A0/JC2. The A0-05 saturation/source-open and A0-09/10 adapter hypotheses
remain prerequisites.

**Status:** independent pass with scope; useful producer and exact transfer
record, not a source-global annihilation theorem.
