# Polynomial-chart Keller endpoint divisibility

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted plane JC2 remains OPEN.

Let `a,b` be coprime positive integers and `d>=1`. For polynomial plane data
`P,Q`, define

    A=x^(a*d) P(x,w/x),
    B=x^(b*d) Q(x,w/x),

and assume `A,B in C[x,w]` with

    A(0,w)=G(w)^a,       B(0,w)=G(w)^b.

Writing `A=sum_i x^i A_i(w)` and `B=sum_j x^j B_j(w)`, the identity
`J(P,Q)=1` is exactly

    (x A_x-a*d A) B_w-A_w (x B_x-b*d B)=x^(d*(a+b)).       (1)

Then

    G^(a-i) | A_i       (0<=i<a),
    G^(b-j) | B_j       (0<=j<b).                         (2)

## Proof

Fix a root `xi` of `G` of multiplicity `m`. If the first divisibility fails,
put

    k=max_i (a*m-ord_(w-xi)(A_i))/i > m.

With weights `wt(x)=k`, `wt(w-xi)=1`, let `F,H` be the lowest-weight parts
of `A,B`. The right side of (1) has strictly larger weight. Weighted Euler
identities reduce the lowest part of (1) to

    (a*m-k*a*d) F H_t +(k*b*d-nu) F_t H=0,

where `nu=wt(H)<=b*m`. Comparing highest `t`-degrees gives
`nu=deg_t(H)=b*m`, hence `a F H_t=b F_t H`. Since `a,b` are coprime,
factor comparison gives `F=c K^a`, `H=c' K^b`. Because `k>m`, weighted
homogeneity prevents `K` from containing `x`, making `F` a pure
`(w-xi)^(a*m)` power, contradicting the selected failure. Interchanging
`A,B` proves (2), root by root, including multiplicities.

This is a genuine full-Keller coupling in the polynomial chart. It does not
construct the chart from an arbitrary signed-strip branch, identify later
normal defects, or prove the four inverse identities by itself.

Replay: `check_polynomial_chart_keller_endpoint_divisibility.py`.
