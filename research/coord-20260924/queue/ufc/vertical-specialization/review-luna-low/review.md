# Independent review: UFC vertical specialization

**VERDICT: CONDITIONAL, with the core identities passing.** The total-surface intersection formula (VS), vertical fibre relation and equations (3)–(4), the branchwise contact formula (5), and the weighted-sum recovery of generic RH-P are valid with the scope and conventions below. The special-fibre RH identity (RH-p) also follows for each affine component. No source-global bound on (k_{D_0}) follows. The residual (7) is an exact rearrangement, but its claimed “equivalence” to a uniform upper bound requires care about which component (C) is selected and uniformity of the divisor (D_0\cdot C\).

## Freeze and provenance

Source/base commit: `d2fbad65182d5c23f27c9283e72b2b061eee94ea`.
The manifest was read from the uncommitted package. Recomputed SHA256 hashes match all 12 listed source inputs, the result (`8ee76d94cd2cf7afbad7011c44bd522c7b65f7a552226f7d1c77823a709d5a19`), and candidate patch (`95f49cf228a8f8783309699edccf0f09e437c49c3f93e34fe2a24fae7050db18`). The pinned source revision exists in the Git object database. The package/result itself is uncommitted at that pin, as declared in its manifest. No authoritative status is changed.

## Reconstruction and checks

Assume the stated actual polynomial Keller pair, smooth projective surface (X), and morphism (f:X\to\mathbb P^1) restricting to the identity over (U=\mathbb A^2). The relative dualizing line is (\omega_{X/\mathbb P^1}=\omega_X\otimes f^*\omega_{\mathbb P^1}^{-1}). The divisor (LC) is a divisor of a rational section of that line. For any complete-fibre component (C), degree of its restriction equals intersection with (C). Since (f(C)) is a point, the base canonical term has degree zero, hence

\[
\operatorname{div}(\eta)\cdot C=K_X\cdot C=2p_a(C)-2-C^2.
\]

This uses arithmetic adjunction on the smooth surface and remains true for a singular integral (C). It does not require (C) to be smooth. Thus (VS) follows from (LC), provided (k_D) and the other coefficients are the actual coefficients in that complete divisor identity.

For a vertical boundary component (V\subset F_p), (F_p=f^*(p)\) is a fibre divisor and is numerically trivial on components contained in the fibre, so (F_p\cdot V=0\). Expanding with its full scheme multiplicities gives exactly (2), including all affine closures and other vertical boundary curves. Substitution of the coefficient of (V) in (VS) gives (3); solving (2) for (-V^2) gives (4). No multiplicity has been dropped.

At a normalized branch (b\) of (D_0) mapping to (p), the pullback of the fibre equation (P-p) has order (e_b). Its intersection divisor is its sum of local intersection orders with all components of (F_p), counted with the fibre multiplicities. This proves (5) branchwise. If (D_0) is singular, one must sum this statement over the points of its normalization above the singular point; a single unlabelled “point (b) on the normalization” is one branch and is not the whole singular point. The supplied wording is compatible with that reading. The equality is an intersection-theoretic contact decomposition; it does not assert that the branch meets a vertical component.

For each affine component (A\) of (P^{-1}(p)\cap U), (P=p) is smooth along (U) since (dP\ne0), so its affine part is a smooth curve. It is nonempty and (Q|_A) is nonconstant: if constant, (dQ) would vanish on the tangent line, contradicting (dP\wedge dQ\ne0). On its smooth projective normalization, the induced map to \(\mathbb P^1_Q\) is finite. The differential is nonzero on the affine part; therefore finite-value ramification is supported on the normalization boundary. If its degree is (d_A), the number of distinct poles is (r_A), and the genus is (g_A), RH gives total ramification (2d_A+2g_A-2). Over infinity the sum is (d_A-r_A), even if pole orders differ. Subtraction gives (RH-p), with the sum over finite-valued boundary points. Points in the normalization boundary mapping to infinity are correctly excluded from that sum.

Finally, multiply (VS) for each component by its coefficient in (F_p) and sum. The right side is (K_X\cdot F_p). The vertical terms on the left sum to \(\sum_V c_V(V\cdot F_p)=0\), as (V\cdot F_p=0\). Each horizontal boundary divisor (T) intersects (F_p) in its degree over the base, so the remaining left side is

\[
\sum_D d_P(D)k_D-\sum_E d_P(E)(q_E+1).
\]

For a smooth fibration over a general point, the fibre is a smooth projective curve of genus (g\); adjunction (or the same RH-P degree computation) gives (K_X\cdot F_p=2g-2\). This agrees with the generic-fibre sum (2\sum_i(g_i-1)\) because the geometric generic fibre components have the corresponding genera and are geometrically disjoint. Hence (6) is recovered exactly. This weighted identity supplies no bound on any individual vertical coefficient.

## First bad bridge, scope, and surviving suffix

There is no bad bridge in (VS), (2)–(5), or the weighted cancellation once the model and branchwise conventions are as stated. The first unsupported step would be any inference from these equalities or (RH-p) to a uniform source bound on (k_{D_0}) or on the vertical coefficients. The packet makes no such inference.

Equation (7) itself is exact for any selected complete-fibre component with (D_0\cdot C>0). The assertion that bounding its right side is “equivalent” to bounding (k_{D_0}) is exact for that fixed choice (and a positive fixed denominator). For a family of sources/fibres, uniformity additionally needs control of the denominator and a consistent component-selection rule; a bound on one selected residual is sufficient only when its denominator is bounded below away from zero (here positive integral intersections give at least one), and necessary if the proposed route purports to bound (k_{D_0}) through that same equation. It should not be read as characterizing all possible ways to bound (k_{D_0}).

The valid suffix is: the full special-fibre canonical intersection constraints, the complete vertical incidence relation, the normalization-branch contact split, and (RH-p) are genuine source information; their multiplicity-weighted total recovers generic RH-P and erases all vertical corrections. Formula (7) identifies the still uncontrolled special-fibre residual. The rational strong-common control remains a lattice control only, not a polynomial source. No sign conclusion or JC2 result follows.
