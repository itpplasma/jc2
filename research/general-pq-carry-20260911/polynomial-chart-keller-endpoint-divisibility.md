# Polynomial-chart Keller endpoint divisibility

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

Working packet:

    TERMINAL CLAIM: unrestricted JC2 over C, or an exact genuine plane Keller
      counterexample.
    ESTABLISHED: explicit polynomial chart, common endpoint powers, and the
      full Keller equation.
    FIRST GAP: whether endpoint normal data can be promoted to first-digit
      divisibility in an actual source/descent branch.
    FALSIFIER: a polynomial Keller pair in the chart with A_0=G^a,
      B_0=G^b but G^(a-1) not dividing A_1.

Let `a,b` be coprime positive integers and `d>=1`. For polynomial plane data
`P,Q`, define

    A=x^(ad) P(x,w/x),
    B=x^(bd) Q(x,w/x),

and assume `A,B` lie in `C[x,w]` with

    A(0,w)=G(w)^a,
    B(0,w)=G(w)^b.

Writing `A=sum_i x^i A_i(w)` and `B=sum_j x^j B_j(w)`, the Keller identity
`J(P,Q)=1` is exactly

    (x A_x-ad A) B_w-A_w (x B_x-bd B)=x^(d(a+b)).       (1)

The weighted endpoint argument gives the divisibilities

    G^(a-i) | A_i       (0<=i<a),
    G^(b-j) | B_j       (0<=j<b).                        (2)

Proof sketch. Fix a root `xi` of `G` with multiplicity `m`. If the first
divisibility fails, choose

    k=max_i (am-ord_(w-xi)(A_i))/i > m.

With weights `wt(x)=k`, `wt(w-xi)=1`, let `F,H` be the lowest-weight parts of
`A,B`. The right side of (1) has strictly larger weight. Weighted Euler
identities give

    (am-kad) F H_t +(kbd-nu) F_t H=0,

where `nu=wt(H)<=bm`. Comparing highest `t`-degrees forces
`nu=deg_t(H)=bm`, hence `a F H_t=b F_t H`. Coprimality of `a,b` then gives
`F=c K^a`, `H=c' K^b`. Since `k>m`, weighted homogeneity prevents `K` from
containing `x`, so `F` is a pure `t^(am)` monomial, contradicting the chosen
maximal `k`. Interchanging `A,B` proves both statements in (2).

Application to the two-ended hostile family in
`two-ended-endpoint-normal-plane-jet-control.md`: its zero endpoint has

    G=w^(2d)+w^d,
    A_1=w^(ad-1).

At every simple root `xi^d=-1` of `G`, `A_1(xi)!=0`; therefore
`G^(a-1)` does not divide `A_1`. No polynomial Keller completion can retain
that first endpoint jet, even if its free `Y`-linear plane jet is changed.

## Boundary row `i=a` when `d>1`

The first omitted row has a weaker, but still exact, local consequence. Fix a
root `xi` of `G` of multiplicity `m`, write `t=w-xi`, and use weights
`wt(x)=m`, `wt(t)=1`. For `d>1`, the lowest-weight part of (1) at the
boundary is

    b F_t H-a F H_t=0.                                  (3)

Thus the coprime factor comparison gives

    F=gamma (gamma_0 t^m+lambda_xi x)^a,
    H=gamma' (gamma_0 t^m+lambda_xi x)^b

on this Newton face (with nonzero scalar normalizations absorbed into
`gamma,gamma'`). In particular the boundary coefficients obey

    A_a(xi)^b=B_b(xi)^a.

This is not `G|A_a` or `G|B_b`; it is a shared-binomial constraint at each
root. The condition `d>1` is material. For `d=1`, the sharp pair
`P=X+Y^a+c`, `Q=Y` has `J(P,Q)=1` and chart data
`A=w^a+c x^a+x^(a+1)`, `B=w`, so no analogous boundary relation is forced.

The boundary face and this `d=1` sharpness check are replayed in
`check_polynomial_chart_keller_endpoint_divisibility.py`.

The theorem is a genuine full-Keller coupling result in this chart. Its
remaining scope is exact: the arbitrary source/descent problem must still
produce the chart hypotheses, and first-order tangency does not by itself
control later normal defects or the four inverse identities.

The normalized simple-root residual is replayed in
`check_polynomial_chart_keller_endpoint_divisibility.py`.
