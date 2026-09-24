# Plane-curve compactification check for the retained m=9 mark

**Status: NARROWED / OPEN.** The plane-curve branch at the marked place is compatible with the prescribed valuations and with polynomial restrictions realizing the normalized cubic map. Thus compactification, Puiseux data, and polynomiality along the curve alone give no obstruction. The first missing condition in the control below is the ambient Keller identity (J(P,Q)=1).

## Frozen source facts and consumer

Use the reviewed actual-source adapter in `research/lane-depth/ROW8C_GEOMETRY/m9-incidence/residue-extensions/result-retained-classification-20260924.md` and its independent PASS audit `.../review-luna-retained-classification/review.md`. At each marked simple-root point, the relevant component (B_i) is retained, has ((\epsilon,I,e,T,\rho,\beta)=(1,1,3,0,2,0)), and residue degree at least three. In the original affine source coordinates its marked place has
\[
\operatorname{ord}_s(x)=-2,\qquad \operatorname{ord}_s(y)=3.
\]
The fixed target restriction is the normalization (\nu_3(z)=(z^2,z^3+z)) up to affine output coordinates, with (z-\alpha_i) of order three. The two marked primes may coincide. This result is for the retained marked incidence only; it does not use the excluded missing-prime crossing or infer a total-degree bound.

Consumer: `ROW8C_GEOM_CONSUMPTION`, specifically the question whether actual-source polynomiality can eliminate the remaining retained/no-crossing profiles.

## Branch calculation

At the place in the projective closure of an affine plane curve, use projective coordinates ([X:Y:Z]=[x:y:1]). Since (x) has pole order two and (y) has zero order three, the branch is centered at ([1:0:0]), and the local chart (X\ne0) has
\[
u=Z/X=1/x,\qquad v=Y/X=y/x.
\]
Their orders are (2) and (5), respectively. Thus the branch has multiplicity two and its first non-even Puiseux exponent is five. For a plane branch of multiplicity two with characteristic exponent five, its value semigroup is \(\langle2,5\rangle\) and its delta invariant is
\[
\delta_{\rm branch}=\frac{(2-1)(5-1)}2=2.
\]
This is a local singularity invariant, not the residue degree \(\delta_B\) used in the source ledger. In particular, it supplies no conflict with \(\delta_B\ge3\). Higher terms in the parametrization do not create another characteristic exponent after the gcd has already fallen to one.

## Explicit curve-level control

Let (t\in\mathbb C^*\), and take the closed affine curve
\[
B:\quad x^3y^2=1\subset\mathbb A^2,
\qquad x=t^{-2},\quad y=t^3.
\]
The displayed parametrization is its normalization on \(\mathbb C^*\). The omitted place (t=0) has exactly \((\operatorname{ord}x,\operatorname{ord}y)=(-2,3)\). Its projective branch is
\[
[X:Y:Z]=[1:t^5:t^2],
\]
so the local branch coordinates have orders \((2,5)\) and delta invariant two as above.

Choose polynomial outputs
\[
P(x,y)=y^2,\qquad Q(x,y)=y^3+y.
\]
On \(B\), with \(z=y=t^3\), these restrict exactly to
\[
(P,Q)=(z^2,z^3+z)=\nu_3(z).
\]
At the omitted place, \(z\) has order three, so the marked ramification is three. Both outputs are restrictions of polynomials in the same ambient coordinates (x,y), and (B) is closed in \(\mathbb A^2\). This realizes the branch and curve-map data at the level of a source curve and polynomial restrictions.

This is a sharp curve-only control, not a Keller counterexample: its ambient Jacobian is (J(P,Q)=0), since both outputs depend only on (y). It does not purport to realize the unchanged finite normalizer, the other marked component, or the all-root/DVR ledger.

## Exact first gap

The calculation rules out a plane-curve-only obstruction from the ((-2,3)) place, its Puiseux genus contribution, or the fact that both restricted outputs are polynomials in (x,y). The first unavailable bridge is from these one-dimensional restrictions to the transverse derivatives required by the ambient identity (J(P,Q)=1). The example violates precisely that ambient condition. A useful next lemma must constrain the transverse jets of (P,Q) along the whole closed curve while preserving the marked residue map and the actual normalizer/DVR data. Neither the adapter nor the curve compactification supplies such a constraint.

No conclusion is drawn about the actual Keller source, the equality (B_0=B_1), other primes over \(\Gamma_3\), or termination. Retain all roots and all other valuation terms in any attempted extension of this local calculation.
