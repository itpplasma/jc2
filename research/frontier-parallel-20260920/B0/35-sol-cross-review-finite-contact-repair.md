# Sol cross-model review: finite contact capacity

20 September 2026. **REPAIR.**

The Sol review independently checked B0/33 against B0/30.  The projective
capacity portion is sound, but the original local derivation is too quick.

## Exact defect

The implication from the generic DVR equation

\[
u=\text{unit}\cdot w^{e}
\]

to the closed-point analytic model \(w^e=t^I\) is not justified by generic
codimension-one data alone.  A second branch divisor, horizontal residue
ramification, or singular intersection can invalidate that reduction.

## Required repair

Restrict to a clean smooth target point: one branch divisor \(D=(u=0)\),
smooth cusp branch of contact \(I\), characteristic zero/tame cover, and
horizontal residue degree represented by distinct points.  Apply the tame
local-cover theorem (equivalently Abhyankar after adjoining an \(e\)-th root
of \(u\)) over the completed strictly henselian regular local ring.  After
unit roots, pullback to the cusp gives \(w^e=t^I\).  Its normalization has
\(g=\gcd(e,I)\) branches, each of index \(e/g\), hence total ramification
\(f(e-g)\).

This repair preserves the exact conclusions \(e\mid I\) for zero
ramification and \(\rho(m_\alpha)^I=1\) in the all-\(f_i=1\) split branch.
It does not restore either rejected inequality from B0/30.

## Cross-model verdict

The finite polynomial degree/contact capacity is a valid reviewed input.  The
clean-point base-change formula is usable only after the added hypotheses and
fresh Luna review of that repair.  No global B0 or JC2 closure follows.

**First unsupported implication in the original packet:** generic DVR
ramification data alone imply the completed closed-point model \(w^e=t^I\).
