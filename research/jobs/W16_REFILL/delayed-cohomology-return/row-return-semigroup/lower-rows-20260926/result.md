# Lower Jacobian rows on the return band

**Disposition: precise block.** For the unchanged same-source pair and full-Kummer compression, I wrote the remaining Jacobian equations coefficientwise and checked the first surviving return row against the combined second-chart membership equations. The leading band row cancels identically, including when `2r=d`. The remaining finite row system has not yielded a uniform contradiction for arbitrary `d` and arbitrary coefficients of `P` in `ceil(d/2)<=r<=d-1`.

## Hypothesis and exact row system

Keep one actual pair `P,Q` in both source charts, with `J(P,Q)=kappa in C*`, `deg_t P=2d`, leading coefficient `R(s)^2`, `deg_t Q=3d`, leading coefficient `R(s)^3`, and full Kummer degree `e=d`. Let

    U=[sqrt(P)]_+,  V=[P^(3/2)]_+,
    Q=V+aP+bU+c0,  H=P-U^2.

All columns and endpoints are those of this same pair. The effective Jacobian member is `W=V+bU`; no membership of `U`, `H`, `V`, or the summands separately is assumed. The prior uniform exclusion gives `H=0` or `r=deg_t(H)` in the full band `ceil(d/2)<=r<=d-1`.

Write `P=sum_i p_i(s)t^i` and the actual combined polynomial `W=sum_j w_j(s)t^j`, after forming `V+bU`. Its exact Jacobian rows are

    [t^m]J(P,W) = sum_(i+j=m+1) (j*p_i'(s)*w_j(s) - i*p_i(s)*w_j'(s)).

Because `P=(U+E)^2` and `P^(3/2)=(U+E)^3=V+F` with `deg_t E,deg_t F<=-1`, one has

    J(P,W) = -J(P,F+bE).

Since `deg_t P=2d`, the right side has degree at most `2d-2`. Therefore the full remaining row requirements are the displayed sums equal to `kappa` at `m=0`, and zero for `1<=m<=2d-2`; rows `m>=2d-1` vanish identically. This uses the negative tails of the actual Kummer expansions and does not truncate either polynomial part.

In the second chart, `s=1/u`, `t=u^3c-u^2`. The exact coefficient of `c^n` in the same combined member is

    M_n(u)=u^(3n)*sum_(j=n)^(3d) binom(j,n)*(-1)^(j-n)*u^(2(j-n))*w_j(1/u).

Membership `W in C[u,c]` is equivalent to the vanishing of every negative Laurent coefficient of every `M_n`. The binomial sum precedes the pole test, so cancellations across `V+bU` and across powers of `t` are retained. The same full test applies to `P` using its actual coefficients `p_i`.

## Why the first band row gives no separator

For `H!=0`, let `h=h_r(s)` be its leading coefficient and `l=2r-d`. The full approximate-square return is

    V=U^3+(3/2)UH+(3/8)C,   C=[H^2/U]_+.

On the entire band, `C` has leading term `(h^2/R)t^l`; at equality `2r=d`, this is a nonzero `t^0` term. In

    J(P,W)=(3/2 H+b)J(H,U)+(3/8)J(P,C),

the possible coefficient of degree `d+2r-1` from the `H` term is

    (3/2)*(d*R*h*h' - r*h^2*R').

The coefficient of that same degree from `J(P,C)` is `(3/8)*(2(l+d)h^2R' - 4dRhh')`. Since `l+d=2r`, the two expressions sum to zero identically. This is exactly the equal-valuation cancellation excluded by neither the numerical semigroup nor the lower-degree bound. The scalar term `bJ(P,U)` is an additional contribution to this row unless its coefficient happens to vanish; leading data alone do not settle it. Its nominal top coefficient at degree `3d-1` does vanish, since `d*(R^2)'R-2d*R^2R'=0`, but that does not control its lower coefficients. The displayed `H/C` cancellation therefore supplies no obstruction, and the `b` contribution leaves the lower-row problem open.

Thus the `H/C` contribution to the top candidate row cannot exclude any point of the band by itself. Lower rows involve derivatives and products of all the lower coefficients `p_i`, `h_i`, `u_i`, and the quotient coefficients of `C`; the chart equations involve the full `w_j`. I found no identity forcing the constant row to vanish, no contradiction in all positive rows, and no uniform ideal-membership argument eliminating those coefficient arrays. No finite `d` calculation would close this uniform gap.

## Scope and exact W16 bridge

The source hypothesis is a polynomial Keller pair in the unchanged common source ring, with both literal chart memberships, full Kummer degree `d`, and the complete polynomial-part endpoints. Under those assumptions the calculation narrows the exact nonzero-Jacobian elimination to the above finite lower-row system plus the combined Laurent pole equations. It does not create a second pair or move from `q_chart=1` to `q_chart>1` or from a chart cover to a source ring.

For `W16_INTEGRALITY`, this is a same-pair necessary-condition reduction only. Even a solution of these equations would still have to establish that the actual pair is admitted by W16 and produce literal-ring integrality or lawful descent. No such bridge is proved here. The first missing implication within this capsule is a uniform incompatibility (or a full compatible array) for all lower Jacobian rows together with the combined membership operator across the band.

No candidate coefficient array was found, so there are no missing-prime/end-point exceptions to list. The next hostile falsifier is a family with `r=d/2` for even `d`, where `C` is a nonconstant-in-`s` degree-zero return, and with `V` and `bU` having equal Laurent pole orders in at least one `M_n`; any proposed lower-row obstruction must retain both cancellations. This evidence is an author-level continuation, not independent Luna certification.
