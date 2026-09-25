# Signed marked-divisor valuations of the source factors

25 September 2026. **AUTHOR-PROOF + exact polynomial control.** For any actual
source pair with the seven marked boundary maps, the two total valuations of
`G(P,Q)` are zero and therefore the multiplicity-weighted factor ledgers sum
to zero. Exact source membership does not make each factor regular on both
charts. An explicit polynomial lift of the same seven boundary maps has an
irreducible factor `x` with signed valuation `(-2,-2)`; the lift fails the
exact Keller equation (`J(0,0)=0`). This isolates the exact-J condition as the
missing premise for any proposed factorwise sign rule. No actual Keller
counterexample or factorwise exact-J criterion is proved.

## Frozen claim and source scope

The two marked divisors are the chart divisors `M_i=(t=0)` in the actual
source substitutions
\[
t=xy,\quad D=x^3y^2,\quad
D_0=1+t^2w_0,\quad D_1=1+t+t^2w_1,
\quad (x,y)=(D_i/t^2,t^3/D_i).
\]
Write `nu_i(F)=ord_t F(D_i/t^2,t^3/D_i)`. The valuation field is
`C(w_i)((t))`. The frozen source-ring theorem gives, for source polynomials,
\[
\nu_0(F)=\min_{c_{m,a}\ne0}(m+2a),\qquad
\nu_1(F)=\min_{h_{n,b}\ne0}(n+b),
\]
from the unique finite Laurent form `F=sum_m t^m P_m(D)`, expanded at
`D=1`, and the corresponding chart-one coefficient regrouping. These are
signed integer orders; no regular-chart hypothesis is included. In
particular, `nu_i(FG)=nu_i(F)+nu_i(G)` for nonzero source polynomials.

For `G(P,Q)=Q^2-P(P+1)^2`, the prescribed boundary maps are
\[
(P,Q)|_{M_0}=(w_0^2,w_0^3-3w_0/4),\qquad
(P,Q)|_{M_1}=(w_1^2+1,w_1^3+3w_1/4).
\]
Direct substitution gives
\[
G|_{M_0}=-\tfrac7{16}w_0^2(8w_0^2+1),\qquad
G|_{M_1}=-\tfrac1{16}(56w_1^4+119w_1^2+64).
\]
The first has multiplicities `(2,1,1)` and the second has four simple roots
(the quadratic in `w_1^2` has discriminant `-175`, and neither root is zero).
Both restrictions are nonzero, so `nu_0(G(P,Q))=nu_1(G(P,Q))=0`.

Thus for the complete factorization in `C[x,y]`,
\[
G(P,Q)=c\prod_{j=1}^N f_j^{m_j},\quad f_j\text{ pairwise nonassociate irreducibles},
\]
the full signed two-column ledger is
\[
\begin{array}{c|c|c}
\text{factor}&M_0&M_1\\\hline
f_j&m_j\nu_0(f_j)&m_j\nu_1(f_j)\\\hline
\text{sum over all }j&0&0
\end{array}
\]
with each entry evaluated by the source coefficient formulas above. This is
the exact product/sum-zero identity; it leaves individual entries signed.

## Exact source-polynomial control

Use the reviewed source polynomials (all in `C[x,y]`)
\[
e_1={D(D-1)\over t},\quad
a={D(D-1)\over t^2}-{D^2(D-1)^2\over t^3},\quad
b=-{D^2(D-1)^2\over t^3}+{D^2(D-1)^3\over t^4},
\]
and set `e_0=1-e_1`, `u_0=a+b+e_1`, `u_1=b`. The cited source calculation
proves their restrictions are `e_1=(0,1)`, `e_0=(1,0)`,
`u_0=(w_0,0)`, `u_1=(0,w_1)`. Define
\[
P=u_0^2+u_1^2+e_1,\qquad
Q=u_0^3-\tfrac34u_0+u_1^3+\tfrac34u_1.
\]
Then `P,Q` are source polynomials and have exactly the two displayed
boundary maps. They therefore satisfy the weaker source-membership and
seven-root premises, including the double-root multiplicity, without any
assumption that individual factors lie in the chart intersection.

Exact expansion and factorization over `Q[x,y]` give
\[
G(P,Q)=-{1\over16}x^2(D-1)R(x,y),\qquad D=x^3y^2,
\]
where `R` is the explicitly reproducible quotient
`R=-16*G(P,Q)/(x^2*(x^3*y^2-1))`. It has bidegree `(61,34)` and 267
nonzero terms; exact rational factorization finds it irreducible over
`Q[x,y]`. The factors `x` and `D-1` are irreducible over `C[x,y]`.
Their signed valuations, computed directly from the source substitutions,
are
\[
\begin{array}{c|r|r|r}
\text{factor}&\text{multiplicity}&\nu_0&\nu_1\\\hline
x&2&-2&-2\\
D-1&1&2&1\\
R\text{ (as a cofactor)}&1&2&3\\\hline
\text{total}& &0&0
\end{array}
\]
Indeed, `x=D_i/t^2` has order `-2` on each chart; `D_0-1=t^2w_0`
has order 2 and `D_1-1=t(1+tw_1)` has order 1. The boundary restrictions
above give total order zero, hence the residual cofactor has orders `(2,3)`.
If `R` splits over `C`, its complex irreducible factors have
multiplicity-weighted valuation sums `(2,3)`; that splitting is immaterial
to the counterexample because the explicitly irreducible source factor `x`
already violates both the proposed individual nonnegativity and zero rules.

This is a polynomial control, not a Keller pair: exact differentiation gives
`J(P,Q)(0,0)=0`. It meets source-polynomial membership and all seven boundary
root/contact data, while failing the missing full-J condition. It does not
falsify the corresponding claim under exact `J=1`.

## Conclusion and first gap

**Result:** the full two-valuation product ledger is `(0,0)`; individual
factor valuations need not be nonnegative or zero under source membership
and the complete seven-root boundary premises. The tempting factorwise rule
cannot be obtained from those weaker premises. The exact-J case remains open.

**First gap:** use `J(P,Q)=1` on the original source ring to rule out, or
realize, the explicit signed factor pattern. The factorization identity
`dG(P,Q) wedge dP = -2Q dx wedge dy` is a necessary exact-J relation, but
the present control violates it and yields no factorwise inequality for an
actual Keller pair. No chart-jet or whole-intersection surjectivity argument
closes this gap.

**Scope:** literal two marked charts and the seven-root m=9 boundary maps.
No global prime partition, retained-map adapter, normalizer exhaustion,
m=9 exclusion, or JC2 conclusion is obtained.
