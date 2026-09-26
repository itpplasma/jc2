# Independent Luna review: Kummer endpoint source-polynomiality

**Disposition: PASS WITH SCOPE.** I found no invalid bridge in the scoped
source-polynomiality exclusion or in the distinction between the rational
control shear and legal polynomial target shears.

## Reconstruction

Fix $n\ge3$, and write $M=n-1$. The named endpoint data in the original
boundary chart are
\[
 v(u)=M,\qquad v(\xi)=v(y/x)=n-2=M-1,\qquad
 A_E=2n-3=M+(M-1).
\]
The center is the closed point $(u,\xi)=(0,0)$, and $u,\xi$ are regular
parameters there. For a divisorial valuation over a smooth surface point,
$A_E\ge v(u)+v(\xi)$, with equality precisely for the monomial valuation
in these parameters with the given weights. Thus equality here licenses the
monomial valuation conclusion in the original $(u,\xi)$ chart.

For $P\in\mathbb C[x,y]$, use $x=u^{-1}$, $y=\xi u^{-1}$. A source
monomial becomes
\[
 x^i y^j=u^{-(i+j)}\xi^j,
 \qquad v(x^iy^j)=-(i+j)M+j(M-1)=-Mi-j.
\]
For every $(i,j)\ne(0,0)$, this is strictly negative. Under the monomial
valuation, distinct Laurent monomials have linearly independent initial
monomials in the associated graded ring, including when their weights agree;
therefore cancellation among least-weight terms cannot raise the value. Any
nonconstant polynomial consequently has $v(P)<0$ (a constant summand has
value zero and does not change this). A finite nonconstant restriction
$P|_E$ instead requires $v(P)=0$: finiteness gives $v(P)\ge0$, and a
nonconstant residue is nonzero, excluding $v(P)>0$. This is a contradiction.

For a polar $Q$, $v(Q)<0$. If $H\in\mathbb C[z]$ has positive degree $d$,
then $v(H(Q))=d\,v(Q)<0$. When $P|_E$ is finite, $v(P)\ge0$, so
$P+H(Q)$ remains polar and cannot preserve finite restriction. Constant $H$
is legal and preserves finiteness. By contrast, $P+1/Q$ is not a polynomial
target shear: $1/Q$ is not a polynomial in $Q$. Since $v(1/Q)>0$, it can
leave a finite residue unchanged in a rational control, but it does not
establish a legal shear of a polynomial source pair.

## Scope and caveats

This verifies only the named unequal-pole Kummer endpoint for $n\ge3$,
assuming the stated endpoint data and the standard log discrepancy in the
smooth boundary chart. It excludes that valuation pattern for an actual
polynomial source with finite nonconstant $P|_E$. It does not establish a
universal divisorwise sign, treat $n=2$ or other unequal/equal-pole
profiles, or promote UFC_SIGN globally.

## Provenance

I independently checked the frozen base, scoped patch, candidate, and input
hashes before reading the candidate. I read `docs/agent/mathematical-contract.md`
and reconstructed the valuation and shear steps directly. I did not rely on
prior review artifacts. Exact frozen hashes and status are recorded in
`freeze.json`.
