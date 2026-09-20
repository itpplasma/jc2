# Astra candidate: boundary coefficient balance

20 September 2026. **AUTHOR-DERIVATION; FAIL WITH SCOPE review.** This note
records a clean-room refinement of the signed-factor route. It does not prove
JC2 or exclude a polynomial Keller source.

## Exact setup

At a generic smooth point of a boundary component (E), choose local
coordinates (s,t) with (E=(s=0)), and write

\[
f=h(P,Q)=s^4u(s,t),\qquad g=\ell(P,Q)=g_0(t)+O(s),
\]
\[
dx\wedge dy=s^3a(s,t),ds\wedge dt.
\]

For (j_{h,\ell}=h_U\ell_V-h_V\ell_U), a Keller pair satisfies
\[
df\wedge dg=j_{h,\ell}(P,Q),dx\wedge dy.
\]
The coefficient of (s^3ds\wedge dt) is therefore
\[
\boxed{4u_0(t)g_0'(t)=j_0(t)a_0(t)},
\qquad j_0=j_{h,\ell}(P,Q)|_E.
\tag{A1}
\]

If (f=c\prod_i\rho_i) in (B=\mathbf C[x,y]), with
\(a_i=\nu_E(\rho_i)) and \(\sum_i a_i=4), write
\(\rho_i=s^{a_i}r_i). On the normalization of (E), the leading
coefficients may be meromorphic, and (A1) gives the signed divisor
bookkeeping
\[
\sum_i\operatorname{div}(r_{i,0})+operatorname{div}(dg_0)
=\operatorname{div}(j_0)+\operatorname{div}(a_0).
\tag{A2}
\]
All terms at conductor points and infinity must be retained; an effective
pole divisor alone is incomplete.

The Keller Jacobian also gives the exact gradient-ideal identity
\[
\nabla f=
\begin{pmatrix}P_x&Q_x\\P_y&Q_y\end{pmatrix}
\nabla h(P,Q),
\qquad
\boxed{(f_x,f_y)=(h_U(P,Q),h_V(P,Q))}
\tag{B1}
\]
because the displayed matrix has determinant one.

## Candidate extensions and failure

The proposed extensions were:

1. use (A2) to exclude every signed factor record;
2. force a positive polar/Fitting defect from factor cancellation;
3. prove a conductor saturation statement sending a product section to each
   signed factor separately;
4. show the source-labelled meridian relation remains nonzero after filling.

None was derived. The fixed HK algebra has the exact squarefree family
\[
(-n,1,\ldots,1),\qquad n\ge1,
\]
from note 18, satisfying the finite valuation and conductor equations. The
localized Jacobian-one controls satisfy (A1)/(B1) while retaining missing
branches. Thus the first unsupported implication is
\[
\boxed{
\text{(A1), (A2), (B1), conductor data and signed infinity bookkeeping}
\Longrightarrow
\text{non-realizability by one actual polynomial Keller source}.
}
\]

No claim is made for singular target images, ramification points of (g_0),
unibranch cusps, other boundary components, or an actual global filling
quotient. Those are part of the open bridge, not silently genericized away.
