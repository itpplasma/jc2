# Return-band top-row cancellation

**Disposition: precise block.** In the requested full-Kummer `(h,k)=(2,3)` test, the first apparent high-degree Jacobian obstruction cancels identically once the return `C=[H^2/U]_+` is included. A semigroup or leading-valuation argument therefore excludes no part of the surviving band. I did not obtain a whole-band incompatibility or a complete compatible pair.

## Fixed setup and exact test

Retain the assigned capsule's same pair and chart rings: `P,Q in I=C[s,t] intersect C[u,c]`, with `u=1/s`, `c=s^3*t+s`, and `J(P,Q)=kappa in C*`. Assume `p=2d`, `q=3d`, `e=d`, with normalized leading terms `R^2,R^3`. The complete polynomial mate spectrum gives

\[
U=[\sqrt P]_+,\qquad V=[P^{3/2}]_+,\qquad Q=V+aP+bU+c_0,
\]

where `a,b,c0 in C`. Only the combined expression `V+bU` is tested for polynomiality and membership in `I`. Put `H=P-U^2`, `r=deg_t(H)`. The reviewed termination argument leaves

\[
\lceil d/2\rceil\le r\le d-1.
\]

In this band the complete polynomial-part identity is

\[
C=[H^2/U]_+,\qquad V=U^3+\tfrac32UH+\tfrac38C,
\]
\[
\kappa=(\tfrac32H+b)J(H,U)+\tfrac38J(P,C).
\]

## Exact cancellation in the candidate top row

Write the leading terms over `C(s)` as

\[
U=Rt^d+O(t^{d-1}),\quad H=ht^r+O(t^{r-1}),\quad
C=(h^2/R)t^{2r-d}+O(t^{2r-d-1})
\]

when `2r-d >= 0`. The two contributions to the apparent degree `d+2r-1` row are

\[
[t^{d+2r-1}]\tfrac32H J(H,U)
=\tfrac32h(dRh'-rhR'),
\]
\[
[t^{d+2r-1}]\tfrac38J(U^2,C)
=\tfrac32h(rhR'-dRh').
\]

They sum to zero identically. The remaining `bJ(H,U)` and `J(H,C)` terms have lower `t`-degree because `r<d`. At equality `2r=d`, the same cancellation holds; the leading coefficient of `C` is then in `C(s)`. Thus no relation such as `h^2 proportional to R^3` follows. This accounts for the equal-valuation cancellation flagged by the capsule falsifier.

A formal Laurent-tail identity explains all such high-row cancellations at once. Let `S=P^(1/2) in C(s)((t^-1))` and write

\[
S=U+E,\qquad S^3=V+F,
\]

where `E,F in t^-1 C(s)[[t^-1]]` are the complete negative tails. Since `J(P,S)=J(P,S^3)=0`,

\[
J(P,V+bU)=-J(P,F+bE).
\]

The right side has Laurent degree at most `2d-2`: `P_s` has degree at most `2d` and `(F+bE)_t` at most `-2`, while `P_t` has degree at most `2d-1` and `(F+bE)_s` at most `-1`. The left side is a polynomial in `t` over `C(s)`, so all its terms above that bound vanish. This is a cancellation identity, not an incompatibility. Constant Jacobian still requires all remaining coefficients to cancel down to `kappa`; I derived no consequence of the two chart-membership conditions that accomplishes this.

## Precise unresolved test

The remaining equations are exactly

\[
J(P,V)+bJ(P,U)=\kappa,\qquad V+bU\in I,
\]

alongside `P in I`, the normalized full-Kummer profile, and `ceil(d/2) <= r <= d-1`. Coefficient poles of `U,V,C` cannot be rejected separately. I found no complete finite `P,Q` arrays and hence no actual missing-prime list for a residual candidate. No q=1-to-q>1 or source-to-cover transfer is made.

The finite-mate reduction and exclusion of `r<d/2` are in `../astra-xhigh-20260926T013522Z/result.md`; the exact arithmetic controls are in `../astra-xhigh-20260926T013522Z/verify.py`; the bounded independent review is in `../astra-xhigh-20260926T013522Z/review-astra-xhigh-termination/review.md`. Those controls establish the earlier identities and adversarial examples, not this full-band incompatibility. This continuation is author-level algebra, not fresh independent Luna certification.
