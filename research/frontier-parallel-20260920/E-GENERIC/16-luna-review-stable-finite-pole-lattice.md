# Luna review: E-GENERIC stable finite-pole lattice

2026-09-20. **INDEPENDENT-PASS-WITH-SCOPE.** This reviews
15-stable-finite-pole-lattice-and-infinity-defect.md; it does not close E or
JC2.

## Passed local module calculation

At a missing height-one component \(E\) over a reduced target divisor, with
tame ramification index \(e_E\), the generic DVR calculation gives
\[
v_E(dP\wedge dQ)=e_E-1,\qquad
v_E(A^\vee)=-(e_E-1),\qquad v_E(I_M^{-1})=-1.
\]
Therefore
\[
v_E\!\left(I_M^{-1}(A^\vee)^2\right)=1-2e_E.
\]
The \(e=1\) and \(e=2\) controls agree with this formula. The idealizer
argument and trace-differentiation argument correctly give
\[
\mathscr H(I_M^{-1})\subset I_M^{-1},\qquad
\mathscr H(A^\vee)\subset A^\vee,
\]
and hence \(\mathscr H(\mathfrak M)\subset\mathfrak M\) for
\(\mathfrak M=I_M^{-1}(A^\vee)^2\).

Conditional on the actual open immersion, affine étaleness, and complete
horizontal-boundary coverage, the finite part of the generic-fibre lattices
\(\mathcal F,\mathcal A\) has exactly the common lower bound \(1-2e_b\); the
additional conditions are at the \(Q\)-poles at infinity. The valuation estimate
for \(\mathscr H=\Delta_QD_0-\Delta_PD_Q\) is also correct.

## Scope correction and first gap

E14's reviewed transport applies only to the first-visible-transverse sector.
E15's extension to every missing component is not supplied for constant
residues, no regular affine direction, both-polar strata, all branch
intersections, or complete infinity coverage. This is the first unsupported
global extension.

Even after that repair, finite-lattice stability does not imply preservation
of the infinity filtration or existence of a bounded correction. The exact
remaining implication is
\[
\boxed{
\mathscr H(\mathfrak M)\subset\mathfrak M
\Longrightarrow
\text{the distinguished E class lies in }
\mathcal F/(D_Q\mathcal A).
}
\]
This is not proved; \(\Delta_Q\)-stability cannot be silently divided into
full \(\mathscr H\)- or infinity-filtration stability.

## Required follow-up

Replay the DVR wedge/codifferent calculation for every boundary stratum,
including \(e=1,2\), cusps, intersections and localized hyperelliptic
controls; verify all affine support of \(A^\vee\); then compute the complete
infinity principal-part obstruction. No E or JC2 conclusion follows.
