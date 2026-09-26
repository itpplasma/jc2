# Weighted exact-J residue tower: exact reduction, no added W16 row

## Frozen scope and result

Freeze: base `bb3bd1a3ab9a2deb78917c37715110999ae7828f` (HEAD matched when
started). Fix one unchanged source pair \(P,Q\in S=\mathbb C[x,y]\) with
\(J(P,Q)=\kappa\ne0\). Use the reviewed finite normalization
\(A=\overline{\mathbb C[P,Q]}^{\,K_{\rm source}}\), with
\(K_{\rm source}=\mathbb C(x,y)\), and its complete actual missing
height-one primes \(M_1,\ldots,M_r\). No Kummer cover is substituted for
\(K_{\rm source}\).

For every \(g\in\mathbb C[X,Y]\), set
\[
 U_g(X,Y)=\int_0^Xg(v,Y)\,dv,\qquad
 H_g(x,y)=\int_0^xg(P(s,y),Q(s,y))\,ds.
\]
Then
\[
 \alpha_g:=U_g(P,Q)\,dQ-\kappa H_g\,dy=dT_g
 \quad\text{for one }T_g\in S.
 \tag{W1}
\]
On a resolution \(\widetilde Y\to\operatorname{Spec}(A)\) isomorphic over
\(X=\operatorname{Spec}(S)\), with complete SNC boundary \(E\) containing
the strict transforms of every \(M_i\) and every boundary exceptional
component, (W1) gives
\[
 [\kappa H_gdy]_E=-[dT_g]_E,\qquad
 \operatorname{Res}_{E_a}(H_gdy)=0\quad\text{for every component }E_a\subset E.
 \tag{W2}
\]
The same source polynomial \(H_g\), and the same \(T_g\), serve all actual
primes. This is a genuine all-prime identity, including exceptional
components, but the cases \(g=P,Q\) do **not** cut the full admitted
same-source exact-J solution arrays further: their residue rows reduce to
the full Jacobian residual, followed by polynomial exactness on \(\mathbb A^2\).

## Exact reduction to the recorded Jacobian rows

The fundamental theorem of calculus gives \((H_g)_x=g(P,Q)\). Hence, before
assuming exact-J,
\[
 d\alpha_g
 =g(P,Q)\bigl(J(P,Q)-\kappa\bigr)\,dx\wedge dy.
 \tag{W3}
\]
This is the row-level reduction: every coefficient of the weighted closure
defect is a polynomial multiple/convolution of the recorded full source
Jacobian-defect coefficients. Once those rows vanish, \(\alpha_g\) is a
closed polynomial 1-form. It is exact in \(\mathbb C[x,y]\); explicitly, if
\(\alpha_g=C_gdx+D_gdy\), then
\[
 T_g(x,y)=\int_0^x C_g(s,y)\,ds+\int_0^yD_g(0,t)\,dt
\]
is polynomial and \(dT_g=\alpha_g\). This supplies an algebraic reduction
from the complete source coefficient system, rather than an assertion that
residue vanishing follows from the already-extracted \(g=1\) row alone.

For the selected admitted chart, write
\[
 x=u^{-1},\quad y=u^3c-u^2,\quad
 A=P(u^{-1},u^3c-u^2),\quad B=Q(u^{-1},u^3c-u^2),
\]
so the unchanged source polynomials lie in the reviewed intersection
\(I=\mathbb C[t,st,s^2t,c]\) (with \(s=x,t=y,c=s^3t+s\)), hence
\(A,B\in\mathbb C[u,c]\). With Jacobian order \((u,c)\),
\(\mathcal J:=J_{u,c}(A,B)=-\kappa u\). Since
\(dx\wedge dy=-u\,du\wedge dc\), pulling (W3) back gives the especially
explicit reductions
\[
 d\alpha_P=A(\mathcal J+\kappa u)\,du\wedge dc,\qquad
 d\alpha_Q=B(\mathcal J+\kappa u)\,du\wedge dc.
 \tag{W4}
\]
Here \(U_P=X^2/2\), \(U_Q=XY\), so the actual chart forms are
\[
 \alpha_P=\tfrac12 A^2dB-\kappa H_Pdy,\qquad
 \alpha_Q=ABdB-\kappa H_Qdy.
\]
Thus their closure equations are multiples of the **full local exact-J
rows** \(\mathcal J+\kappa u=0\); source membership \(A,B\in I\) makes the
pulled \(H_P,H_Q\) the Laurent expansions of source polynomials. Polynomial
exactness then removes the possible local \(u^{-1}du\) class. The reviewed
\(g=1\) residue forces \(b_2=0\) before normalization; in the selected
\(\beta=w\) chart it is already zero. It alone does not imply (W4), but
adding (W4)'s residue consequences to the full exact-J and membership rows
does not change their solution set.

## First nontrivial chart residues

In the selected chart,
\[
 dy=u^3dc+(3cu^2-2u)du.
\]
For \(h_g(u,c):=H_g(u^{-1},u^3c-u^2)=\sum_m h_{g,m}(c)u^m\), (W2) at
\(u=0\) reads
\[
 3c\,h_{g,-3}(c)-2h_{g,-2}(c)=0.                 \tag{W5}
\]
For \(g=1\), \(H_1=x=u^{-1}\), so both indicated coefficients vanish;
this is consistent with the reviewed \(b_2=0\) calculation.

Write source coefficients (finite support)
\[
 P(x,y)=\sum_{a,b\ge0}p_{ab}x^ay^b,\qquad
 Q(x,y)=\sum_{a,b\ge0}q_{ab}x^ay^b.
\]
Then
\[
 H_P=\sum_{a,b}\frac{p_{ab}}{a+1}x^{a+1}y^b,
 \qquad
 H_Q=\sum_{a,b}\frac{q_{ab}}{a+1}x^{a+1}y^b.
\]
The two coefficients of \(h_P\) appearing in (W5) are exactly
\[
 h_{P,-3}(c)=\sum_{b\ge0}\sum_{\ell=0}^b
 \frac{(-1)^{b-\ell}\binom b\ell}{2b+\ell+3}
 p_{2b+\ell+2,b}c^\ell,
\]
\[
 h_{P,-2}(c)=\sum_{b\ge0}\sum_{\ell=0}^b
 \frac{(-1)^{b-\ell}\binom b\ell}{2b+\ell+2}
 p_{2b+\ell+1,b}c^\ell,
\]
and the same two formulas with \(p\) replaced by \(q\) give
\(h_{Q,-3},h_{Q,-2}\). Thus the first weighted equations are the explicit
polynomial coefficient rows
\[
 3c\,h_{P,-3}-2h_{P,-2}=0,
 \qquad
 3c\,h_{Q,-3}-2h_{Q,-2}=0.                       \tag{W6}
\]
They are not consequences of the scalar \(g=1\) residue by itself. They
are, however, consequences of the full exact-J rows by (W3)--(W4) and the
source membership/exactness step above. Accordingly (W6) supplies no
independent same-array restriction once the recorded full system is imposed.
No claim is made that (W6) is a literal linear combination of the raw rows;
the precise statement is solution-set/algebraic reduction through the
displayed Jacobian defect identity and the explicit polynomial primitive.

## All actual primes and field distinction

For each actual \(M_i\), let its admitted per-prime chart have
\(q_i,e_i\ge1\), \(n_i=q_i+e_i\),
\[
 x=u_i^{-q_i},\qquad
 y=u_i^{n_i}(c_i-\beta_i(u_i^{-1})),\qquad
 \beta_i(w)=\sum_{j\ge1}b_{ij}w^j.
\]
On the complete resolution, (W2) applies to the strict transform of every
\(M_i\) and to every exceptional component; it does not select a single
prime. In the chart Laurent expansion
\(H_g(x(u_i),y(u_i,c_i))=\sum_m h_{i,g,m}(c_i)u_i^m\), the pulled-back normal
residue equality is
\[
 n_i c_i h_{i,g,-n_i}(c_i)
 -\sum_{j\ge1}b_{ij}(n_i-j)h_{i,g,j-n_i}(c_i)=0
 \quad\text{for every }i,g.                     \tag{W7}
\]
For \(g=1\), (W7) is \(-q_i b_{i,e_i}=0\), recovering the reviewed
\(b_{i,e_i}=0\) at every actual prime. For \(q_i>1\), (W7) is computed only
after extension to that chart's \(K_{{\rm cover},i}\); it is the pullback of
the zero residue over \(K_{\rm source}\), and does not put \(u_i\) in
\(K_{\rm source}\). The global statements (W1)--(W2) live in
\(K_{\rm source}\); chart formulas with \(q_i>1\) live in the stated
extension. No identification of these fields is used.

## Disposition, gap, and nonclaims

**Scoped result:** the weighted residue tower is valid on every actual
boundary component, but the first nontrivial selected-chart rows are
redundant on the solution set of the full same-source exact-J and membership
system. This is an exact no-go for obtaining a new coefficient obstruction
by merely adjoining \(g=P,Q\) (or further polynomial \(g\)) to that full
system. It is not a no-go for other global arguments, and it does not assert
existence of a nontrivial Keller pair or a compatible actual boundary
realization.

The missing input for a stronger source-side conclusion is an independent
global restriction on the joint principal-part/valuation vector of source
polynomials at the **complete** set of actual \(M_i\), including its
exceptional corrections, that conflicts with the forced vectors in (W2)/(W7).
Examples of the required type would be a proved source-ring valuation
semigroup/degree bound or a cross-prime principal-part image theorem. The
scalar canonical/different ledger, the \(g=1\) residue, and the local
exact-J rows contain no such additional datum.

No bounded computation, graph/queue/PLAN edit, promotion, commit, or push was
used. This is an author packet; it has not received fresh independent review.
