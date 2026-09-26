# All-row degree bound for the exceptional endpoint resultants

**Disposition: narrowing only.** This gives a uniform finite degree cap for each
endpoint-divided resultant. The cap is compatible with nonconstant polynomials,
so it does not force an affine critical point or exclude a source pair. It uses
the full literal membership equations to bound coefficients; the power and
exact-J equations are used only for the exact factorization and endpoint setup
already recorded in `result.md`.

Assume the frozen finite source pair and write

\[
 P=\sum_{j=0}^{2d}p_j(s)t^j,\qquad
 Q=\sum_{i=0}^{3d}q_i(s)t^i.
\]
For either \(F=P\) or \(F=Q\), let \(N=\deg_tF\), with coefficient
\(f_j(s)\). Its complete membership conditions are
\[
 \sum_{m\ge j}\binom mj(-1)^{m-j}
 u^{2m+j}f_m(1/u)\in\mathbb C[u]
 \quad(0\le j\le N).
\]
They imply the following coefficientwise consequence:
\[
 \deg_s f_j\le N+2j. \tag{1}
\]
Indeed the top row gives \(\deg f_N\le3N\). Descending in \(j\), suppose
(1) holds above \(j\). In row \(j\), a negative power contributed by a
higher coefficient \(f_m\) has pole order at most
\[
 \deg f_m-(2m+j)\le (N+2m)-2m-j=N-j.
\]
The \(m=j\) term is \(u^{3j}f_j(1/u)\), whose pole order is
\(\deg f_j-3j\). Since the whole row has no negative powers, this pole
order cannot exceed \(N-j\), yielding \(\deg f_j\le N+2j\). (If the
higher terms cancel among themselves, the bound only improves.) In particular,
\[
 \deg p_j\le2d+2j,\qquad \deg q_i\le3d+2i. \tag{2}
\]
This argument uses all rows in descending order; using only the top row would
not justify (2) for lower coefficients.

Set \(g_\pm=P-r_\pm\). Constants affect only coefficient zero, so
\(\deg_s(g_\pm)_j\le2d+2j\) for every \(j\), including \(j=0\). The
resultant \(D_\pm(s)=\operatorname{Res}_t(Q,g_\pm)\) is homogeneous of
degree \(2d\) in the coefficients of \(Q\) and degree \(3d\) in the
coefficients of \(g_\pm\). Every determinant monomial therefore contains
\(2d\) coefficients from \(Q\) and \(3d\) from \(g_\pm\). Under
simultaneous scaling \(t\mapsto\lambda t\), the total coefficient-index
weight in each monomial is \((2d)(3d)=6d^2\). Applying (2), the degree in
\(s\) of every monomial is at most
\[
 (2d)(3d)+(3d)(2d)+2(6d^2)=24d^2.
\]
Hence
\[
 \deg_s D_\pm\le24d^2. \tag{3}
\]
The retained leading terms \(R^3,R^2\) vanish at both endpoints, so the
fixed-degree resultants have the forced factors \(s(s-1)\). Thus the
polynomials
\[
 \widehat D_\pm=D_\pm/[s(s-1)]\in\mathbb C[s]
\]
are well-defined and satisfy \(\deg\widehat D_\pm\le24d^2-2\) when
nonzero.

This is the full consequence of the present argument. It does not improve the
unknown endpoint multiplicities, and (3) supplies no lower bound or identity
forcing \(\widehat D_\pm\) to have a non-endpoint root. The exact same-pair
Jacobian still gives
\[
 \operatorname{Res}_t(Q,3P^2+1)=3^{3d}D_+D_-,
\]
but its product structure and the degree cap allow both divided factors to be
constant or to have only endpoint roots. The remaining task is still to use
additional coupled power/Jacobian rows to constrain either full divided
resultant, or to certify an affine common zero directly.

**Status:** hand-derived narrowing; no computational verifier was needed or
run. No fresh independent Luna reconstruction/review has been performed, so
this is not a decisive result and does not support promotion.
