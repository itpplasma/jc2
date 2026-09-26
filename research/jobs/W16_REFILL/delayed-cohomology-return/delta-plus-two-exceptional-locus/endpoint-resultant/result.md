# Endpoint factorization of the critical resultant

**Disposition: scoped narrowing; the endpoint factors do not yet force an affine critical point or a contradiction.** Assume the frozen source hypotheses in the parent packet: the same finite $P,Q\in I=\mathbb C[s,t]\cap\mathbb C[u,c]$, $J(P,Q)=\kappa\ne0$, all original power and Jacobian rows, and every literal membership row. In particular, the actual polynomial is $H=Q^2-P^3-P\in I$, with

\[
\deg_t(P,Q,H)=(2d,3d,d+1),\qquad
\operatorname{in}_t(H)=-\kappa s^{d+2}(s-1)^d t^{d+1}.
\]

This note uses no rational mate or zero-J control.

## Full membership rows remain coupled

Write any $F\in\mathbb C[s,t]$ as $F=\sum_m f_m(s)t^m$. Its literal membership in $I$ is equivalent to the complete set of conditions

\[
M_j^F(u):=\sum_{m\ge j}\binom mj(-1)^{m-j}
 u^{2m+j}f_m(1/u)\in\mathbb C[u]
\quad (0\le j\le\deg_tF),
\]

obtained by substituting $s=1/u$, $t=u^3c-u^2$ and taking the coefficient of $c^j$. Thus the statements below concern $P,Q,H$ satisfying all these rows, not just their leading terms.

From the retained forced coefficients, with $S=s(s-1)$,

\[
h_{d+1}=-\kappa R S,
\qquad h_d=-\kappa\frac{d+1}{2d}\frac{S A_1}{R}+\gamma R,
\qquad R=s^{d+1}(s-1)^{d-1}.
\]

The $j=d$ membership row of $H$ is
\[
-(d+1)u^{3d+2}h_{d+1}(1/u)+u^{3d}h_d(1/u)\in\mathbb C[u].
\]
It gives $A_1=(R/S)U$, $\deg U\le3d$, as established in the parent packet. The $j<d$ rows still involve the lower coefficients $h_0,\ldots,h_{d-1}$; they cannot be discarded when forming the resultants below. At the endpoints the leading coefficient $h_{d+1}$ vanishes to orders $d+2$ at $s=0$ and $d$ at $s=1$. These are the actual endpoint orders of the degree-$d+1$ member, not a claim about its lower rows.

## Exact exceptional-fibre and resultant identities

Let $h_+,h_-$ be the two roots of $27h^2+4=0$, and put $r_\pm=-3h_\pm/2$. Then $3r_\pm^2+1=0$, and the cubic factors exactly:

\[
X^3+X+h_\pm=(X-r_\pm)^2(X-3h_\pm).
\]

Consequently, in the original source ring,
\[
H-h_\pm=Q^2-(P-r_\pm)^2(P-3h_\pm).
\]
The exact-J identities give
\[
(H_s,H_t)=(Q,3P^2+1),\qquad
3P^2+1=3(P-r_+)(P-r_-).
\]
In particular the complete finite critical scheme is the disjoint union of the two schemes $(Q,P-r_+)$ and $(Q,P-r_-)$. Each is reduced because $J(P-r_\pm,Q)=\kappa$ is a unit. Every point in the first (respectively second) scheme lies on the actual fibre $H=h_+$ (respectively $H=h_-$).

Over $\mathbb C[s]$, take resultants in the unchanged variable $t$, with the actual finite $P,Q$. Multiplicativity gives the exact identity
\[
\operatorname{Res}_t(Q,3P^2+1)
 =3^{3d}\operatorname{Res}_t(Q,P-r_+)
             \operatorname{Res}_t(Q,P-r_-).
\]
Away from $s=0,1$, both leading coefficients used in each factor are nonzero, so a root there is precisely the $s$-coordinate of an affine point in the corresponding critical scheme. The two factors keep the exceptional correction separated; replacing them by a generic smooth fibre would lose the double factor in $H-h_\pm$.

At $s=0,1$, the retained leading terms satisfy
\[
\operatorname{lc}_t(Q)=R^3,\qquad
\operatorname{lc}_t(P-r_\pm)=R^2.
\]
Both vanish at each endpoint. Their homogenizations in $t$ therefore share the point at infinity there, so each fixed-degree resultant $\operatorname{Res}_t(Q,P-r_\pm)$ is divisible by $s(s-1)$. Hence the critical resultant has the forced factor $s^2(s-1)^2$. This factor records degree loss at infinity in the endpoint fibres; it does **not** prove an affine common zero at either endpoint. The known leading-coefficient orders alone do not determine the remaining resultant or its endpoint multiplicity.

## What this narrows, and the remaining gap

Any full source solution must produce two endpoint-divisible resultants whose product is the critical resultant and whose non-endpoint roots are exactly the projections of the two retained exceptional critical schemes. Each polynomial entering them must at the same time satisfy every row $M_j^P,M_j^Q$, including the rows below the retained endpoint leading orders. Formal/rational controls fail the finite-membership premise, while the known polynomial full-power control has $J=0$ and thus does not satisfy the reduced critical-scheme identities.

No contradiction follows yet: dominance alone does not establish that either exceptional target point is hit, and the forced endpoint factors can arise from roots at infinity. The unresolved step is an all-row bound or identity for the endpoint-divided resultant (or its two factors) that conflicts with the full source equations. Without that, this is a genuine resultant reformulation and endpoint narrowing, not source exclusion or W16 closure.
