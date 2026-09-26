# Fixed-P shear transport and first-coordinate relabelling

26 September 2026. **EXACT TARGET-COORDINATE TRANSPORT; cross-fibre component labels remain blocked.** No UFC_SIGN conclusion.

## Setup and exact statement

Let (F=(P,Q):\mathbb A^2\to\mathbb A^2) be a fixed polynomial Keller pair over \(\mathbb C\), and fix one common resolved source model for the pencil maps under discussion. Write target coordinates as \((p,q)\). The target automorphisms
\[
\tau_h(p,q)=(p,q+h(p)),\qquad \sigma_g(p,q)=(p+g(q),q)
\]
induce source pairs \(\tau_h\circ F=(P,Q+h(P))\) and \(\sigma_g\circ F=(P+g(Q),Q)\); both preserve the constant Jacobian.

For \(\tau_h\), on the fixed fibre \(P^{-1}(p)\), the map \(Q\mapsto Q+h(p)\) is a translation. It preserves the underlying fibre, its affine irreducible components, their intersections with every fixed source divisor, and the normalized points of any horizontal branch lying over \(p\). If a branch has finite Q-value \(q_b\), its relabelled value is exactly
\[
q_b^{\tau}=q_b+h(p),\qquad q_b=q_b^{\tau}-h(p).
\]
The ramification index of the branch over (p) is unchanged, and the differential along the fibre is unchanged: \(d(Q+h(P))|_{P=p}=dQ|_{P=p}\). Thus this shear cannot permute normalized branch points or affine component labels on a fixed (P=p) fibre. This statement concerns finite values on that fibre and source-point incidence; it does not say that a marked divisor defined by the global pole divisor of (Q) remains marked.

For \(\sigma_g\), the exact inverse relabelling is
\[
(p',q')\longmapsto (p'-g(q'),q').
\]
A labelled source point with old target value \((p,q)\) has new target value \((p+g(q),q)\); its old fibre labels are recovered only by applying the displayed inverse. In particular, the new fibre \(P+g(Q)=p'\) is generally not an old fixed fibre \(P=p\). One must not compare its affine components to a selected component of an old fibre by reusing the component name. On the common model, carry source points and all divisor/fibre incidences, then relabel target values by this inverse.

## Divisor and boundary labels

A target coordinate change is an isomorphism on the affine target and induces a birational map between the chosen pencil completions; to compare boundary data, take a common resolution of that map and retain the full pullback/total-transform divisor with multiplicities. The isomorphism preserves source points and their incidence, but need not preserve the chosen boundary divisor decomposition or the name of a marked component.

In particular, under \(Q\mapsto Q+h(P)\), the pole divisor of the new second coordinate is the pole divisor of the rational function \(Q+h(P)\), not by definition the old pole divisor of (Q). Along a boundary valuation where (P) has a pole, the pole order of (h(P)) can equal or exceed that of (Q); leading terms can cancel or the dominant term can change. Therefore any (D_0) whose definition uses being (Q)-polar must be reselected from the new complete divisor, with all old and new incidences recorded. On the fixed finite fibre (P=p), this issue does not arise for the translation of finite (Q)-values, but global pole labels are not covered by the fibrewise assertion.

For \(P\mapsto P+g(Q)\), the second coordinate (Q) and hence its pole divisor as a rational function are unchanged. Nevertheless, a marked divisor defined using the first-coordinate fibre structure or target-polar status must be re-evaluated for the new first coordinate; its incidence with the new fibres can change. On a common completion, retain every horizontal and vertical component, every pole, every fibre multiplicity, and every intersection correction. No component match is supplied merely by the target automorphism.

## Cross-critical selector test with polar-mark reselection

Allow the marked set to be recomputed after each target shear. On the common resolved model, first transport the normalized points of the chosen horizontal divisor and retain the full incidence relation with every component of each complete fibre. Then recompute which horizontal components are polar for the new second coordinate and record their complete pole multiplicities. This avoids the invalid assumption that the old Q-polar set is invariant under Q+h(P). It does not induce a matching of affine irreducible components between distinct critical fibres: the normalized branch carrier and its incidence relation identify branch points and their incidences, not an exclusive affine-component label. At a branch lying on a boundary intersection, the incidence relation is many-to-many; at a vertical-only or target-infinity point, the record supplies no affine assignment.

The proper Stein carrier of connected components of complete fibres is also too coarse for the requested selector. A connected special fibre can be reducible with several affine pieces, and the Stein label groups those pieces; moreover it does not certify that a boundary branch lies in the affine source. Reselecting the Q-polar mark repairs only the coordinate-dependent marked set. Retaining all horizontal and vertical terms and incidences still leaves the cross-critical affine-component matching and branch-to-affine transfer unconstructed. Thus this test narrows the safe transport to (i) identity of normalized points on the fixed carrier, (ii) the full fibre-local incidence relation, and (iii) recomputation of polar status from the new total-transform divisor. It yields no cross-critical affine selector or marked residual estimate.

## Scope and disposition

This proves the exact label transport on each fixed (P)-fibre for a second-coordinate shear, and gives the inverse target relabelling for a first-coordinate shear. It preserves the identity of normalized points on a fixed common carrier, while component names remain fibre-local at splitting values; vertical-only and target-infinity branches stay boundary incidences unless an independent source-valid theorem proves they are affine points.

The result provides no cross-critical-value affine-component selector, no branch-to-affine transfer, and no estimate on the complete marked residual. In the UFC_SIGN architecture, it proves neither T1 (the divisorwise (q_E\le M_E) inequality and its symmetric counterpart) nor T2 (a sign-to-degree-one implication). The \(\rho=1\) chart caveat remains separate: it blocks an unconditional \(\rho\ge2\) assertion only and does not settle a positive gap or T1. No UFC_SIGN exclusion, realization, or JC2 conclusion follows.

## Provenance

Task: `UFC/label-transport/fixed-P-shear-transport`; consumer `UFC_SIGN`. Base commit: `8f80d6be36f361b5f86190bea776a5c936a6eca6`. The four package evidence files and UFC_SIGN sections A–B were read from this checkout. This result is scoped to the assigned capsule; no shared graph, queue, plan, rule, other capsule, or promotion was changed. The exact uncommitted patch and result hashes are in `freeze.json`. No test or independent review is claimed.
