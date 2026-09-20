# Polar correspondence: incorporation of the scoped review

20 September 2026. **AUTHOR-REPAIR of the two requested clarifications.**
This addendum is read WITH note 02; its original frozen bytes are preserved.
No new independent review, CAS, gate or Lean execution is claimed.

The independent review `03-luna-review-polar-correspondence.md` arrived on
main at `076895369d0772262918f72d4f19596453e851ed`, blob
`73059f6e426dae36cf4814be669012e5b411d720`, with verdict
**INDEPENDENT-PASS-WITH-SCOPE / REPAIR**. It passes the nonzero actual polar
correspondence, invariant-two-form vanishing and dual-type exclusion, with
two explicit clarifications required before reuse. They are supplied below.

## 1. Saturate the effective horizontal pole divisor

In note 02 Section 3, Ebar means the scheme-theoretic horizontal closure of
the generic EFFECTIVE pole divisor E=(q)_infinity, saturated with respect
to every base parameter. On the smooth surface C0 x Gamma it is the effective
Cartier divisor with precisely those horizontal prime components and their
generic pole multiplicities. No vertical or embedded component is retained.
Over a base DVR with parameter u,

    (I_Ebar : u^infinity) = I_Ebar.

Thus its coordinate module is u-torsion free. Every horizontal projective
curve component has finite fibres over Gamma, so Ebar is finite over Gamma.
Torsion freeness over each base DVR then proves flatness; its degree is mu.

This construction concerns Ebar, not the signed degree-zero divisor
D=(2g-2)E-mu div(dq). The review's horizontal-closure sentence is understood
in this effective-pole-divisor sense. D is the separate non-torsion/norm
object and is not asserted to define a finite flat effective subscheme.

## 2. Keep the base factor for a constant Picard map

Let psi:Gamma->Pic^mu(C0) be the map of the actual pole line bundle. If psi
is constant with value [L0], then

    O(Ebar) ~= pr_1^* L0 tensor pr_2^* M

for some line bundle M on Gamma. Choose a complex point p0 of C0. Tensor
O(Ebar) by pr_1^*L0^(-1) and then by the inverse pullback of its restriction
to {p0} x Gamma. The resulting rigidified line bundle represents the zero
Picard map and is trivial. Undoing the tensor products gives the displayed
base factor. This is the rigidified Picard functor used in Stacks 0B9R.

At the generic base point, M becomes a one-dimensional K-vector space and
hence a trivial line bundle on Spec K. Therefore a constant psi would make
O(E)_K constant in exactly the sense excluded by note 02 Section 2. The
base factor cannot evade the balanced-divisor norm contradiction. No global
trivialization of M on Gamma has been assumed.

## 3. Effective review scope and unchanged gap

These additions make explicit the saturation and base factor already intended
by note 02's horizontal closure and Picard construction. They introduce no
new source hypothesis or new substantive theorem. The recorded review is a
scoped pass WITH these clarifications, not an unrestricted E pass and not a
separate independent review of this addendum.

The excluded sector is compact isotriviality with dual-stable holomorphic
G-type support under the ORIGINAL rational-field, constant-unit and affine
coframe hypotheses. The general compact-isotrivial survivor may have an
unpaired complex type. The non-isotrivial generic-curve branch is untouched.
One must not rewrite the remaining gap as an assertion that every Keller
map, including a genus-zero automorphism, has a genus-at-least-two generic
curve. It is the hypothetical remaining noninvertible high-genus branch
that needs further exclusion or a new source-forced compact hypothesis.

The integration note 03 preserves the historical pre-review status and its
verified file hashes. The delivery record now also includes the arriving
review's exact blob, this incorporation, and the final live main. No shared
review or dashboard is overwritten, and the original two theorem files
remain available at the reviewed frozen hashes.
