# Luna review: all-fibre polynomial differential interpolation

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Theorem DI is a valid denominator-free strengthening of the older generic
`h(P)`-multiplier lemma under exactly its stronger hypotheses: `P` is
affine-critical-point-free, every closed fibre `P=c` is irreducible, and `M`
is finite free and base-saturated over `C[P]`.

## Proof audit

Saturation keeps a basis independent on every closed fibre. For a nonzero
constant combination `f` of the basis, irreducibility prevents `P-c` dividing
`f`; smoothness and projective Bezout then give

\[
\operatorname{ord}_z(f|_{P=c})\le \deg(P)\deg(f).
\]

On a smooth fibre `D=v(w)partial_w` with `v(0) != 0`, vanishing of the first
`N+1` `D`-jets is equivalent to order greater than `N`. Hence the jet matrix
has rank equal to the module rank at every source point. Its maximal minors
have no common zero in `C^2`; Nullstellensatz and the adjugate construction
give a polynomial left inverse, so `L_i(f_j)=delta_ij` exactly, with no base
denominator.

The powers-of-`y` automorphism confirms the order bound is sharp. The
nonsaturated module and reducible-fibre `P=x+x^2y` controls correctly show
that both hypotheses are load-bearing.

## Boundary

The theorem is not a bounded-connection or E/C0/JC2 closure. It applies to
`M_F` or `M_star` only after their finite freeness and base saturation over
`C[P]` are separately verified. No claim covers reducible special fibres or
an arbitrary generic-only module.

Finite checks: replay saturation on each module used by packet15, the Bezout
contact bound, matrix orientation/adjugate identity, and the two failure
controls.
