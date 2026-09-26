# Independent Luna review of L5

**Verdict: PASS WITH SCOPE.** The lifted coefficient system is exactly equivalent
to the original bilinear Jacobian equations once the full affine offsets are
included and all rank-one minors are imposed with `z00=1`. The rank-two control
is valid. This is a conditional finite-support encoding; it does not supply
source-derived section spaces or prove that a chosen finite family covers all
actual sources.

For
\[
P=p_0+\sum_i a_i p_i,\qquad Q=q_0+\sum_j b_j q_j,
\]
the full expansion is
\[
J(P,Q)=J(p_0,q_0)+\sum_i a_iJ(p_i,q_0)+\sum_j b_jJ(p_0,q_j)
                 +\sum_{i,j}a_i b_jJ(p_i,q_j).
\]
Indexing the offsets by zero, take `a0=b0=1` and `z_ij=a_i b_j`.
Then the complete Jacobian coefficient map is
\(L(Z)=\sum_{i,j}z_{ij}J(p_i,q_j)\), including the offset and both
cross-terms; equating every coefficient to \(\kappa\) is exactly
\(L(Z)=\kappa\cdot1\).

With `z00=1`, the minors containing row/column zero give
\(z_{ij}=z_{i0}z_{0j}\), so \(Z=(z_{i0})_i(z_{0j})_j\) has rank one.
Conversely that factorization makes all minors vanish. Decoding
\(a_i=z_{i0}, b_j=z_{0j}\) recovers precisely the original two coefficient
vectors. Every original source equation must still be imposed after this
substitution, with its auxiliary variables and exceptional cases retained.

The saturation equation \(v\kappa\prod f=1\) encodes nonvanishing only for
factors actually required to be nonzero, with their definitions and any
denominators represented in the system. The encoding does not justify adding
extra factors.

For the control, take the identity linear map on 2-by-2 matrices and prescribe
the target matrix \(I\). Its only preimage is \(Z=I\), which has `z00=1` but
determinant one, so the rank-one equations reject it. Membership in the linear
image alone therefore cannot decode to a coefficient pair.

Before using an exact unit-ideal certificate globally, one must derive the
finite supports (or a valid uniform finite-module formulation) for both
sections from the actual source; prove the admitted support spaces and their
families cover every actual source case under the stated normalizations; and
retain all source relations, parameters, exceptional strata, and required
nonvanishing conditions. A guessed degree truncation does not establish this
coverage. No support theorem or family coverage is supplied by L5 itself.

This review accepts only the algebraic encoding and its rank-two control. It
does not release blocked source applications, establish UFC_SIGN, or infer
sign-to-degree-one. No invalid bridge was found inside L5 under its explicit
conditional hypotheses.
