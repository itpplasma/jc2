# Joint scalar test for the residual Jacobian rows

**Disposition: precise narrowing; the uniform band remains open.** For each fixed
same-pair polynomial (P), all remaining Jacobian and endpoint-membership
conditions reduce to affine linear equations in the single constant (b). This
keeps the cancellations in (V+bU) intact. I do not prove that no (P) in
the residual band satisfies this joint system.

## Fixed setup

Keep (I=mathbb C[s,t]\cap\mathbb C[u,c]), (u=1/s), (c=s^3t+s),
(P,Q\in I), (J(P,Q)=\kappa\in\mathbb C^*\), and the complete mate
spectrum in the assigned full-Kummer case:

\[
 U=[\sqrt P]_+,\quad V=[P^{3/2}]_+,\quad
 Q=V+aP+bU+c_0,\quad a,b,c_0\in\mathbb C.
\]

Since (P,1\in I), only (W_b=V+bU) needs a membership test. For
(H=P-U^2), put (r=\deg_tH\). The unsolved range is
\(\lceil d/2\rceil\le r\le d-1\), with
\[
 V=U^3+\tfrac32UH+\tfrac38[H^2/U]_+.
\]
No column is tested separately.

## Exact affine equations for one fixed (P)

Write the (C(s)[t]) coefficients as
\[
 P=\sum_{i=0}^{2d}p_i(s)t^i,\quad U=\sum_{j=0}^{d}u_j(s)t^j,
 \quad V=\sum_{j=0}^{3d}v_j(s)t^j,
 \quad W_b=\sum_{j=0}^{3d}(v_j+bu_j)t^j,
\]
padding (u_j=0) above (d). First-chart polynomiality of (W_b) means each
rational coefficient v_j+bu_j has zero principal part at every finite pole
in the s-line. For fixed P there are finitely many such poles, and clearing a
common denominator gives an equivalent finite set of affine coefficient
equations. For the second chart, the coefficient of (c^n) after substituting
(s=1/u,t=u^3c-u^2) is
\[
 M_n(u;b)=u^{3n}\sum_{j=n}^{3d}{j\choose n}(-1)^{j-n}u^{2(j-n)}
                  (v_j(1/u)+bu_j(1/u)).
\]
Thus W_b belongs to I exactly when every negative Laurent coefficient of
every M_n(u;b) at u=0 vanishes, together with first-chart polynomiality. Once
the first-chart equations hold, each M_n is a Laurent polynomial, so there are
no other finite u-poles to test. These are finite affine equations in b; they
are formed from the combined coefficient before any pole test.

For (k\ge0), define
\[
 A_k=[t^k]J(P,V),\qquad B_k=[t^k]J(P,U).
\]
Then the full Jacobian test is
\[
 A_k+bB_k=0\quad(1\le k\le2d-2),\qquad
 \kappa=A_0+bB_0\ne0.
\]
The coefficients above (2d-2) vanish identically for both columns: writing
(S=\sqrt P=U+E) and (S^3=V+F), with (E,F\in t^{-1}C(s)[[t^{-1}]]),
gives (J(P,V+bU)=-J(P,F+bE)), of degree at most (2d-2) for every
constant (b). This does not remove any of the displayed lower rows.

## Scalar consistency criterion and stopping point

Collect all source-polynomiality equations, all negative coefficients of
(M_n), and the positive-degree Jacobian rows into a single family
\[
 C_\lambda+bD_\lambda=0.
\]
For this fixed (P), an admissible (b) exists exactly when (i) every row
with (D_\lambda=0) has (C_\lambda=0), and (ii) all rows with
(D_\lambda\ne0) prescribe the same value (b=-C_\lambda/D_\lambda).
If every (D_\lambda=0), (b) remains free. In either case one must still
have (A_0+bB_0\ne0). This criterion is necessary and sufficient for the
combined membership and Jacobian conditions at that (P); it includes exact
equal-valuation cancellation rather than a semigroup approximation.

For the (w=2d) branch the prior leading-profile analysis already sets
(b=0). Its test is therefore the simultaneous vanishing of every membership
constant (C_\lambda) and every (A_k) for (1\le k\le2d-2), with
(A_0\ne0). For (w=3d,4d,5d), the criterion permits a nonzero (b), but
that same scalar must satisfy both the endpoint equations and every lower
Jacobian row. I have no uniform argument that one of these equations must
fail for arbitrary (P) with (\lceil d/2\rceil\le r\le d-1), and no
complete compatible array to list missing primes for.

The remaining falsifier is an actual full (P)-array in the band for which
all affine rows agree on (b) and (A_0+bB_0\ne0). A uniform exclusion must
instead show, from the nonlinear same-(P) definitions of (U,V), that this
affine consistency test fails for every such array. The q=1 source frame,
full-Kummer (e=d), complete endpoints, and literal same-pair equations are
retained; there is no transfer to (q>1) or from source to cover.
