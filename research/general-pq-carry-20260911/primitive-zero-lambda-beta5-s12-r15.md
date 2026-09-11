# Exclusion of the beta=5, g=20, s=12, deg R=15 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF; independent review pending. This is the first
post-s=11 case played after the beta-step integral ladder. Original unrestricted
JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,

with

    beta=5, d=4, g=20, s=12,
    R in C[t^5], deg R=15.

The degree-collapse theorem gives

    h:=3s-g-deg R=1,
    deg H_z<=1.

Hence source-root symmetry gives

    H=t^20+p15 t^15+p10 t^10+p5 t^5+h1 t+h0,            (1)

where p15,p10,p5 are complex constants (and h0 contains the degree-zero
coefficient).

Write

    N=u t^12+n11 t^11+n10 t^10+n9 t^9+n8 t^8+...+n0,
    u!=0,

and normalize

    a=n11/u,
    b=n10/u,
    c=n9/u,
    d=n8/u.                                               (2)

## 2. The beta-step integral ladder fixes the top four ratios

Here

    M=3s-g-1=15.

For j=2,3,4 one has j>h, so the H coefficient in the beta-step integral is
zero.  Also the unique congruence allowing a nonzero integration constant is

    j == 3s ==1 mod 5.

Therefore the j=2,3,4 equations are homogeneous:

    C2=C3=C4=0.                                           (3)

For the normalized top coefficients of N,

    C2/u^3=3(a^2+b),
    C3/u^3=a^3+6ab+3c,
    C4/u^3=3(a^2b+2ac+b^2+d).

Thus

    **b=-a^2,**
    **c=(5/3)a^3,**
    **d=-(10/3)a^4.**                                    (4)

No variable coefficient is divided out.

## 3. Exact Euclidean zero rows

Put N=uM_N with M_N monic degree twelve.  Divide M_N^2 by the monic H.
Using (4), the quotient is exactly

    Q/u^2=t^4+2a t^3-a^2 t^2+(4/3)a^3 t-(7/3)a^4.        (5)

Because R has only t-degrees 15,10,5,0, the coefficients at t^19,t^18,t^17,
t^16 vanish.  They determine successively the coefficients m7,m6,m5,m4 of
M_N:

    m7=5a^5+p15/2,
    m6=a(-175a^5+9p15)/18,
    m5=a^2(365a^5-9p15)/18,
    m4=5a^3(-158a^5+3p15)/18.                            (6)

The zero rows at t^14,t^13,t^12,t^11 then determine m2,m1,m0,p10 uniquely in
terms of a,p15 and m3.  No coefficient parameter is inverted; the pivots are
nonzero rational integers.

The t^9 row determines p5.  After these substitutions, the remaining zero rows
at t^8 and t^7 reduce, up to nonzero rational factors, to

    780125 a^9+2640 a^4 p15+6408 m3=0,                  (7)

    2871800 a^9+16305 a^4 p15+27216 m3=0.               (8)

## 4. The a!=0 stratum is impossible

Assume a!=0.  Solving the two linear equations (7)-(8) gives

    p15=(1571882/18129)a^5,
    m3=-(68511815/435096)a^9.                            (9)

Substitute (9) into the t^6 zero row.  Exact simplification gives

    [t^6](N^2-HQ)/u^2
      =(18228224009512225/1703776762944) a^18.           (10)

The rational coefficient is nonzero, so (10) cannot vanish. Contradiction.

## 5. The a=0 stratum is also impossible

If a=0, equations (4) give

    b=c=d=0.                                              (11)

The triangular rows (6) and the t^14,...,t^11 equations simplify to

    m7=p15/2,
    m6=m5=m4=m2=m1=m0=0,
    p10=p15^2/4,                                         (12)

while m3 remains the coefficient controlling the possible degree-15 remainder.
The t^9 zero row gives p5=0.  The t^6 zero row then becomes

    **m3^2=0.**                                          (13)

Hence m3=0.  But the degree-15 remainder coefficient is

    [t^15](N^2-HQ)/u^2=2m3,                              (14)

so deg R=15 is impossible.

## 6. Conclusion

**The beta=5,d=4,g=20,s=12,deg R=15 nonconstant stratum is empty.**

The proof uses the beta-step top integral ladder and exact monic Euclidean
rows only. It does not use resultant parity, endpoint nonvanishing, finite-field
sampling, or any post-scalar zero-tail assertion.

The remaining beta=5,s=12 nonconstant degrees are 5 and 10.
