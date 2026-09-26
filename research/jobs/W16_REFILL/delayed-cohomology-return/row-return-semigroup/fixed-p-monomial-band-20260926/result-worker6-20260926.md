# Exact fixed-P exclusion for monomial return-band arrays

**Disposition: genuine narrowing; the arbitrary-array discriminator remains open.**
For the subfamily with (U=A(s)t^d) and (H=B(s)t^r), the complete return
calculation leaves only two Jacobian powers. Across the requested band, both
powers are positive for every (d\ge3), so no scalar (b) can produce a
nonzero constant Jacobian. The exceptional monomial case (d=2,r=1) reduces
to two scalar conditions but remains unresolved under the exact chart rows.

## Same-P calculation

Keep (P=U^2+H=A^2t^{2d}+Bt^r), with (A,B\in\mathbb C(s)^*),
(d\ge2), and (\lceil d/2\rceil\le r\le d-1). Assume the branch and
normalization for which (U=[\sqrt P]_+=At^d); this is the full same-(P)
polynomial-part definition, not an independent choice of (U). Write

\[
 l=2r-d\ge0,\qquad D=B^2/A,\qquad C=[H^2/U]_+=Dt^l.
\]
The complete polynomial part is
\[
V=[P^{3/2}]_+=U^3+\tfrac32UH+\tfrac38C,
\]
because every subsequent binomial term has degree at most (3r-3d<0).
Thus the single tested member remains (W=V+bU).

For (J(F,G)=F_sG_t-F_tG_s), direct differentiation gives
\[
J(H,U)=(dAB'-rBA')t^{d+r-1},
\]
\[
J(H,C)=(lB'D-rBD')t^{r+l-1},
\]
and
\[
J(U^2,C)=(2lAA'D-2dA^2D')t^{2d+l-1}.
\]
Substitute into the exact identity
\[
J(P,W)=(\tfrac32H+b)J(H,U)+\tfrac38J(P,C).
\]
Since (D=B^2/A) and (l=2r-d), the coefficient of
(t^{d+2r-1}=t^{2d+l-1}) cancels identically between
\(\tfrac32H J(H,U)\) and \(\tfrac38J(U^2,C)\). The exact remainder is
\[
J(P,W)=b(dAB'-rBA')t^{d+r-1}
+\tfrac38(lB'D-rBD')t^{3r-d-1}.
\]
These exponents are distinct: their difference is (2(d-r)>0). The
calculation does not impose membership on (U,H,C) separately; it only uses
their definitions from the same (P). Consequently it remains valid when the
actual chart membership tests are imposed on (P) and the combined (W).

For (d\ge3), the band gives
\[
3r-d-1\ge3\lceil d/2\rceil-d-1\ge1,
\]
and (d+r-1\ge1). Both terms therefore have strictly positive (t)-degree
(or vanish), so their sum cannot equal any nonzero scalar (\kappa\). This
proves failure of the fixed-(P) consistency criterion throughout this
monomial subfamily for every (d\ge3), regardless of the endpoint equations
or the value of (b).

At (d=2,r=1), the formula instead reads
\[
J(P,W)=b(2AB'-BA')t^2-\tfrac38BD'.
\]
A nonzero constant requires \(b(2AB'-BA')=0\) and
\(BD'\in\mathbb C^*\). The second-chart coefficient of \(c^4\) in P is
\(u^{12}A(1/u)^2\), so regularity gives only \(\deg A\le6\). Its
coefficient of \(c^0\) is \(u^8A(1/u)^2-u^2B(1/u)\); negative powers from
these summands can cancel, so this row alone does not bound \(\deg B\).
The first-chart condition makes A and B polynomials, but I have no argument
that rules out \(BD'\in\mathbb C^*\) with the actual remaining membership
rows. Thus d=2,r=1 remains open. Arrays with lower (t)-coefficients in U,H
also remain open.

## Scope

This is a same-pair Jacobian obstruction for a restricted coefficient shape,
not a full-band theorem: general (U,H) contain lower powers of (t), whose
Jacobian coefficients can contribute to degree zero after the leading return
cancellation. No actual Keller pair or missing-prime list is claimed. The
complete Kummer profile, original pair, endpoints, and actual chart equations
remain required outside this subfamily; there is no transfer to (q>1) or
between source and cover.
