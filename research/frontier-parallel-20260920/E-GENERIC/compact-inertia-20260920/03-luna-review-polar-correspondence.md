# Luna review: polar correspondence and dual-type exclusion

Status: `INDEPENDENT-PASS-WITH-SCOPE / REPAIR`.

## Reviewed statement

Assume the exact hypotheses of the author packet: (k=mathbf C(t)) is
relatively algebraically closed in (L=mathbf C(x,y)); the smooth projective
generic curve (C/k) has genus (gge2); (Usubset C) has
(mathcal O(U)^*=k^*); (qinmathcal O(U)) is nonconstant with (dq) nowhere
zero; and (C) is compact-isotrivial after a faithful minimal finite splitting
(K/k). After the legal all-(P-c)-irreducible reduction, let
(E=(q)_\infty) be the actual pole divisor.

Under these hypotheses the balanced divisor

\[
D=(2g-2)E-\deg(E)\,\operatorname{div}_C(dq)
\]

has degree zero and infinite order. Its horizontal closure on
(C_0\times\Gamma), after saturation, is finite flat over (Gamma); its
fiber classes define a nonconstant Picard map and hence a nonzero
(G)-equivariant correspondence

\[
\Phi_E=\sum_j n_j(\alpha_j)_*\beta_j^*:
\operatorname{Jac}(\Gamma)\longrightarrow\operatorname{Jac}(C_0).
\]

The induced nonzero differential map (T_E:H^0(C_0,\omega)\to
H^0(\Gamma,\omega)) and rationality of the total field imply

\[
(H^0(C_0,\omega)\otimes H^0(\Gamma,\omega))^G=0.
\]

Consequently every irreducible type in the image of (T_E) occurs in the
source Hodge space while its contragredient does not occur there. In
particular the compact-isotrivial sector is excluded whenever the occurring
source types are dual-stable (including self-dual and elementary-abelian-two
actions). The weighted Riemann--Hurwitz budget in the packet also forces at
least two finite rational fibers in the faithful splitting base.

## Review basis

- The positive coefficient of (D) at every pole of (q), together with
  (mathcal O(U)^*=k^*), proves non-torsion.
- Saturation is required before asserting finite flatness; after saturation,
  torsion-free modules over the base DVRs give flatness.
- The correspondence formula retains pole multiplicities and traces through
  collisions and ramification. The resulting Picard map is nonconstant, so
  its Jacobian homomorphism and differential are nonzero.
- The cyclic quotient local calculation shows invariant regular two-forms
  extend across the quotient resolution. A smooth resolution of the rational
  total field has no global regular two-form, proving the invariant-tensor
  vanishing.
- The representation-theoretic contragredient conclusion is valid without
  multiplicity equality; self-dual types give the direct contradiction.

## Exact scope and first unsupported implication

This is not a theorem for every Keller map. The first unsupported implication
is:

> Every polynomial Keller source lies in the compact-isotrivial, genus-at-least-two branch with the stated constant-unit/coframe and faithful-splitting hypotheses.

No boundary-preserving compactification, isotriviality, or genus-zero/one
coverage is supplied. The packet therefore gives a reviewed exclusion only for
the stated compact-isotrivial high-genus sector, not a JC2 closure.

## Required repair before reuse

When invoking the Picard step, explicitly state that a constant Picard map
trivializes the horizontal line bundle up to a factor pulled back from
(Gamma), and saturate the horizontal divisor before flatness. Keep the
Kummer/localized control separate: it has extra units and does not satisfy the
polynomial-plane source hypotheses.

