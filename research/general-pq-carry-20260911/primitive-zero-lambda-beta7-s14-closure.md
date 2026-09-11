# Complete exclusion of the beta=7,s=14 higher-band branch

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This consumes `primitive-zero-lambda-beta7-s14-plane-descent.md`. That note reduces every live s=14 branch at `(alpha,beta,p,q)=(5,7,6,9)` to actual plane polynomials

    H,N,Q in C[x,y],
    R=r(x) in x C[x],

with

    N^2-HQ=r(x),
    [N,Q]-2[H,r(x)] in C*.                               (1)

We now show that even this final one-variable determinant is impossible.

## 1. The one-variable determinant is a square

Take resultants with respect to the original plane variable y. From

    N^2=H Q+r(x),                                        (2)

multiplicativity and reduction modulo H give

    Res_y(H,N)^2
      =Res_y(H,N^2)
      =Res_y(H,r(x))
      =r(x)^(deg_y H).                                   (3)

The plane descent theorem preserves the t/y degree

    deg_y H=21.                                          (4)

Therefore

    Res_y(H,N)^2=r^21.                                   (5)

The UFD C[x] has the property that if an odd power is a square, the base itself is a square up to a unit. Every nonzero complex unit is a square. Hence

    **r(x)=s(x)^2**                                      (6)

for some `s in C[x]`.

Because `r in x C[x]` is nonzero, s is nonconstant.

## 2. The top scalar-bracket coefficient is a polynomial Catalan equation

Return briefly to the source-root `(z,t)` chart. Let u(z) be the coefficient of `t^14` in N. Since beta=7 and s=14, u has trivial source character and belongs to C(x).

The leading coefficient of Q is u^2. Therefore the coefficient of `t^20` in `[N,Q]` is exactly

    -7 (u^3)'.                                           (7)

Here prime denotes z-derivative. Since `R=r(x)` is t-independent,

    [H,R]=-H_t R_z,

and the t^20 coefficient is

    -21 r'.                                              (8)

The t^20 coefficient of the scalar bracket (1) must vanish, giving

    -7(u^3)'+42r'=0.

Thus

    **u^3-6r=K in C.**                                   (9)

Equation (9) and (6) give

    **u^3-6s^2=K.**                                      (10)

Because the right side of (9) is a polynomial in x and `u in C(x)`, UFD valuations show u has no denominator:

    u in C[x].                                           (11)

## 3. Mason-Stothers eliminates K!=0

Assume K is nonzero. Any common polynomial divisor of u and s divides the nonzero constant K, so `u^3`, `-6s^2`, and `-K` are pairwise coprime.

Let

    m=deg u,
    n=deg s.

Since s is nonconstant, so is u, and cancellation of the top degree in (10) gives

    3m=2n=:L.                                            (12)

Polynomial Mason-Stothers applied to

    u^3+(-6s^2)=K

would give

    L <= deg rad(us)-1 <= m+n-1 = 5L/6-1,

impossible. Hence

    **K=0.**                                              (13)

## 4. The K=0 power parametrization

From

    u^3=6s^2                                             (14)

and unique factorization, there are constants a,b in C* and a nonconstant polynomial T in C[x] such that

    u=a T^2,
    s=b T^3,
    a^3=6b^2.                                            (15)

Since `r=s^2` belongs to `x C[x]`, T vanishes at x=0. Put

    h=ord_x T>=1.                                        (16)

In signed-strip coordinates, the coefficient of w^14 in Nhat is `x^8 u`, so

    rho:=ord_x Nhat <= 8+2h.                             (17)

Also

    Rhat=x^24 r

has first order

    a_R=24+6h=3(8+2h).                                  (18)

## 5. Endpoint orders below the top coefficient are impossible

Suppose first

    rho<8+2h.                                             (19)

Then

    3rho<a_R.

The H,R bracket starts later, so the first N,Q bracket term controls unless its x-order is already positive.

The N,Q bracket order is

    -30+3rho.                                             (20)

- If `rho<10`, this order is negative. Its leading coefficient must vanish. The logarithmic derivative relation then expresses the primitive endpoint root G as a proper power, by the strict-leading primitive obstruction (equivalently factor `n^B/q^A=const` with `rho>dDelta`), contradiction.
- If `rho=10`, the N,Q term is at scalar order zero, while H,R is later when h>=2. Its coefficient is `-2(n q)'`. It cannot be a nonzero constant because `deg(nq)=21`. If h=1, rho=10 is not strict and is handled in Section 6.
- If `rho>10`, both first bracket contributions occur at positive x-order, so there is no source for the nonzero scalar right side.

Thus no strict inequality (19) survives.

Consequently the only possible endpoint order is

    rho=8+2h.                                             (21)

If h>1, then the common first bracket order is

    a_R-30=6h-6>0,

again impossible because the right side of (1) has x-order zero. Hence

    **h=1 and rho=10.**                                  (22)

## 6. The sole apparent boundary case forces G to be a cube

Under (22), write the leading hatted data as

    Nhat=x^10 n(w)+...,
    Qhat=x^20 q0(w)+...,
    Hhat=G(w)+...,
    Rhat=c x^30+...,

where

    deg n=14,
    deg q0=7,
    deg G=21,
    c=b^2,

and the leading coefficients of n and q0 are respectively a and a^2 from (15).

The square relation gives

    n^2=G q0.                                             (23)

At x-order zero, the scalar bracket is

    -2(n q0)'+12c G'=C                                   (24)

for one nonzero complex constant C. Integrating in w gives

    n q0-6c G=L(w),
    deg L<=1.                                             (25)

Normalize

    n0=n/a,
    q1=q0/a^2.

Since `a^3=6c`, equations (23),(25) become

    n0^2=G q1,                                           (26)
    n0 q1-G=l(w),
    deg l<=1.                                             (27)

Let

    d0=gcd(n0,q1),
    n0=d0 n1,
    q1=d0 q2,
    gcd(n1,q2)=1.

Equation (26) gives

    d0 n1^2=G q2.

Thus q2 divides d0; write `d0=h0 q2`. Then

    q1=h0 q2^2,
    n0=h0 q2 n1,
    G=h0 n1^2.                                           (28)

Substitute (28) in (27):

    **h0 n1(h0 q2^3-n1)=l(w).**                          (29)

Since `deg q1=7` and `deg G=21`, equations (28) give

    deg n1>=7.                                           (30)

If the last factor in (29) is nonzero, the left side has degree at least seven, contradicting `deg l<=1`. Therefore

    n1=h0 q2^3.                                          (31)

But `gcd(n1,q2)=1`, so q2 is constant. Then `deg h0=7` and

    G=h0 n1^2=constant*h0^3,

which is a proper cube, contradicting the primitive endpoint hypothesis.

Thus the apparent boundary case is impossible.

## 7. Conclusion

Every branch in the beta=7,d=3,g=21,s=14 higher lambda=0 band is impossible. Therefore:

**the complete primitive lambda=0 s=14 branch at `(alpha,beta,p,q)=(5,7,6,9)` is empty.**

The proof uses four mechanisms in sequence: endpoint pole removal and plane descent, odd resultant parity, polynomial Mason-Stothers, and one exact endpoint UFD factorization. No finite coefficient search is used.

## 8. Frontier effect

The primitive lambda=0 frontier at the second-cheapest tuple moves to s>=15. Before opening a new coefficient campaign, apply the higher-band variable-tail theorem at each s and look for another Euclidean/resultant descent. In parallel, diversification to primitive lambda!=0, nonprimitive endpoints and the arbitrary-p,q digit producer remains mandatory after two stalled higher-band cycles.

## 9. Non-claims

This does not close s>=15, primitive lambda!=0, nonprimitive endpoints or arbitrary-p,q digit defects.
