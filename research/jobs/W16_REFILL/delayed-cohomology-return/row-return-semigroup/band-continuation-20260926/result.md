# Return-band top-row cancellation

**Disposition: precise block.** In the requested full-Kummer `(h,k)=(2,3)` test, the first apparent high-degree Jacobian obstruction cancels identically once the return `C=[H^2/U]_+` is included. Thus a semigroup/leading-valuation argument does not exclude any part of the band. I did not obtain an incompatibility for the whole band or a complete compatible pair.

## Fixed setup and exact test

Retain the assigned capsule's same source pair and chart rings: (P,Q\in I=\mathbb C[s,t]\cap\mathbb C[u,c]), (u=1/s,c=s^3t+s), and (J(P,Q)=\kappa\in\mathbb C^*\). Assume (p=2d,q=3d,e=d) and normalized leading terms (R^2,R^3). The complete polynomial mate spectrum in the existing result gives
\[
 U=[\sqrt P]_+,\quad V=[P^{3/2}]_+,\quad Q=V+aP+bU+c_0,
\]
where (a,b,c_0\in\mathbb C). Only the *combined* (V+bU) is tested for polynomiality and membership in (I). Put (H=P-U^2), (r=\deg_tH\). The reviewed termination argument leaves
\[
 \lceil d/2\rceil\le r\le d-1.
\]
In this band the full polynomial-part identity is
\[
 C=[H^2/U]_+,\quad V=U^3+\tfrac32UH+\tfrac38C,\quad
 \kappa=(\tfrac32H+b)J(H,U)+\tfrac38J(P,C).
\]

## Exact cancellation in the candidate top row

Write the leading terms over `C(s)` as
\[
 U=Rt^d+O(t^{d-1}),\quad H=ht^r+O(t^{r-1}),\quad
 C=(h^2/R)t^{2r-d}+O(t^{2r-d-1})
\]
for `2r-d >= 0`. The two parts of the purported degree-`d+2r-1` row are:
\[
 [t^{d+2r-1}]\tfrac32H J(H,U)
 =\tfrac32h(dRh'-rhR'),
\]
\[
 [t^{d+2r-1}]\tfrac38J(U^2,C)
 =\tfrac32h(rhR'-dRh').
\]
They sum to zero identically. The remaining (bJ(H,U)) and (J(H,C)) terms have lower (t)-degree since (r<d). The equality case (2r=d) also has the same cancellation (where (C\)'s leading coefficient is in (\mathbb C(s))); it gives no exception. Hence no condition such as (h^2\propto R^3) follows. This explicitly accounts for the equal-valuation cancellation flagged by the capsule falsifier.

There is a simpler exact explanation for these cancellations that controls every apparent higher row at once. Let (S=P^{1/2}\in\mathbb C(s)((t^{-1}))), and split its Laurent expansions as
\[
 S=U+E,\qquad S^3=V+F,
\]
where (E,F\in t^{-1}\mathbb C(s)[[t^{-1}]]\) are the complete negative tails. Since (J(P,S)=J(P,S^3)=0) as formal Laurent identities,
\[
 J(P,V+bU)=-J(P,F+bE).
\]
The right side has Laurent degree at most `2d-2`: `P_s` has `t`-degree at most `2d` and `(F+bE)_t` at most `-2`, while `P_t` has degree at most `2d-1` and `(F+bE)_s` at most `-1`. The left side is an ordinary polynomial in `t` over `C(s)`, so all its terms above that bound vanish. This is a cancellation identity, not an obstruction: constant Jacobian still requires the remaining coefficients to cancel down to (\kappa), and no consequence of the two full chart memberships has been extracted here.

## Precise unresolved test

The remaining equations are still exactly
\[
 J(P,V)+bJ(P,U)=\kappa,\qquad V+bU\in I,
\]
alongside (P\in I), the full normalized Kummer profile and (\lceil d/2\rceil\le r\le d-1\). Coefficient poles of (U,V,C) cannot be rejected separately; the return formula and the Laurent-tail identity show why cancellations must be preserved. I found no complete finite (P,Q) arrays and hence no actual missing-prime list for a residual candidate. No q=1-to-q>1 or source-to-cover transfer is made.

The exact finite-mate reduction and the exclusion of (r<d/2) are recorded in `../astra-xhigh-20260926T013522Z/result.md`; the exact arithmetic controls are in `../astra-xhigh-20260926T013522Z/verify.py`, and the bounded independent review evidence is in `../astra-xhigh-20260926T013522Z/review-astra-xhigh-termination/review.md`. Those controls establish the old identities and hostile examples, not this full-band incompatibility. This return-band calculation is fresh author-level algebra only; it is not independent Luna certification.
