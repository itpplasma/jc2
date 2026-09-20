# B0: native toric ramification capacity

20 September 2026. **AUTHOR PROOF; independent review required.**

This sharpens the ordinary-degree upper bound in B0/45 by using the literal
RNS rectangle.

Let the squarefree cancellation have native corner

    T=gamma x^(kp)y^(kq)+lower rectangle,

and factor `T=prod_i T_i`.  Put

    A_i=deg_x T_i,       B_i=deg_y T_i.

Exact additivity of degrees in a polynomial product gives

    sum_i A_i=kp,        sum_i B_i=kq.                     (1)

The closure of `T_i=0` in `P1 x P1` is an integral divisor of bidegree
`(A_i,B_i)`, so its arithmetic genus is `(A_i-1)(B_i-1)`.  It contains the
same `f_i` affine `(r,s)` cusps used in B0/45.  With
`M=(r-1)(s-1)`, therefore

    2g_i <= 2(A_i-1)(B_i-1)-f_i M.                        (2)

Every point omitted from the affine plane lies over `x=infinity` or
`y=infinity`.  The total intersection multiplicity with those two boundary
divisors is `A_i+B_i`, hence

    n_inf,i <= A_i+B_i.                                   (3)

Substituting (2)--(3) into

    R_fin,i=2g_i-2+f_i+n_inf,i

gives

    R_fin,i
      <=2A_iB_i-A_i-B_i-f_i(M-1).                         (4)

After summing, use `sum f_i=mu` and

    sum_i A_iB_i <= (sum_i A_i)(sum_i B_i)=k^2pq.

Thus

    R_fin <= 2k^2pq-k(p+q)-mu(M-1).                       (5)

Combine (5) with B0/45's generic lower bound

    R_fin >= (s-1)(mu-1)

to obtain the native necessary inequality

    mu (r(s-1)-1)
      <= 2k^2pq-k(p+q)+s-1.                               (6)

This is no weaker than the ordinary-degree inequality of B0/45 because
`2pq<=(p+q)^2`; equality occurs in the minimal case `k=p=q=1`, so no strict
improvement is claimed there.

There is also an exact factorization deficit:

    (kp)(kq)-sum_i A_iB_i=sum_(i!=j) A_iB_j.              (7)

If there are at least two factors and all have positive degree in both
variables, (7) gives a strict cross-factor improvement. No such positivity or
multi-factor hypothesis is silently assumed here; axis-degree-zero and
irreducible one-factor cases must be kept until excluded by the literal source
equations.

Equation (6) is a genuine all-degree RNS obstruction, but it does not exclude
arbitrarily large `k`.  Universal closure still requires a bound on the
surviving corner exponent or the cross-factor adjunction sign.
