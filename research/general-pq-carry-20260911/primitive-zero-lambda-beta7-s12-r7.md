# Exclusion of the beta=7, g=21, s=12, deg R=7 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF with an exact resultant elimination; independent
review pending. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square system

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,

with

    beta=7, d=3, g=21, s=12,
    R in C[t^7], deg R=7.

The degree-collapse theorem gives

    h=3s-g-deg R=8,
    deg H_z<=8.

Thus

    H=t^21+p14 t^14+h8 t^8+h7 t^7+h6 t^6+...+h0,        (1)

where p14 is complex constant.

Write

    N=u t^12+n11 t^11+n10 t^10+n9 t^9+...+n0,
    u!=0,

and normalize

    a=n11/u,
    b=n10/u,
    c=n9/u.                                               (2)

The quotient has degree three:

    Q/u^2=t^3+2a t^2+(a^2+2b)t+(2ab+2c).                (3)

## 2. Triangular high Euclidean rows and top-integral substitutions

The zero remainder rows t^20,...,t^12 determine n8,...,n0 successively by
monic linear equations with nonzero rational pivots.  The first three normalized
solutions are

    n8/u=-(2ac+b^2)/2,
    n7/u=(2a^2c+ab^2-2bc)/2,
    n6/u=-(2a^3c+a^2b^2-4abc-b^3+c^2)/2.                (4)

Let C_j be the normalized cubic top coefficients from the beta-step integral
ladder.  After (4),

    C2=3(a^2+b),
    C3=a^3+6ab+3c,
    C4=(3/2)(2a^2b+2ac+b^2),
    C5=(3/2)b(ab+2c),
    C6=-(b^3-3c^2)/2.                                   (5)

Here M=3s-g-1=14 and the only exceptional source-character congruence is
j=1.  Hence j=2,...,6 are homogeneous, giving

    h6=h8 C2,
    h5=h8 C3,
    h4=h8 C4,
    h3=h8 C5,
    h2=h8 C6.                                            (6)

The zero rows t^11 and t^10 determine h8 and h7 uniquely, again without
inverting a coefficient parameter.

## 3. Weighted reduction for a!=0

Assume a!=0 and put

    X=b/a^2,
    Y=c/a^3,
    P=p14/a^7.                                           (7)

After substituting (4)-(6) and the t^11,t^10 solutions, the genuine zero rows
at t^9,t^8,t^6,t^5 are weighted-homogeneous and become four equations

    A_i(X,Y) P+B_i(X,Y)=0.                               (8)

Each is linear in P.  Eliminate P from the t^9 row against the other three;
call the resulting polynomials L98,L96,L95 in C[X,Y].  Exact polynomial
resultants in Y satisfy

    gcd(
      Res_Y(L98,L96),
      Res_Y(L98,L95)
    )
      = C X^35 P13(X),                                   (9)

with C in Q* and

    P13(X)=
      243X^13-669384X^12-3578580X^11+11457360X^10
      +27079344X^9-141496704X^8+202144512X^7
      -110159616X^6-11448576X^5+42695680X^4
      -18633728X^3+1884160X^2+532480X-98304.             (10)

Thus every common solution has either X=0 or P13(X)=0.  In particular X is
algebraic over C and, since X lies in C(z),

    X in C.                                              (11)

The first eliminant L98 has Y-degree eight with constant leading coefficient
-320, so Y is algebraic over C at every such X and hence

    Y in C.                                              (12)

The four P-coefficients A_i have common zero locus

    X=Y=0.                                               (13)

An exact Groebner reduction of those four coefficient polynomials is generated
by

    9X^4+4X^3+4X^2+8Y,
    X^5.                                                 (14)

Therefore away from the single special corner X=Y=0, at least one equation in
(8) determines

    P in C.                                              (15)

The t^11 solution has the weighted form

    h8=a^13 Z(X,Y,P),                                    (16)

and the allowed t^7 remainder coefficient has

    [t^7](N^2-HQ)/u^2=a^17 C7(X,Y,P).                    (17)

Hence Z,C7 are complex constants on the branch.  Since deg R=7 and u,a are
nonzero,

    C7!=0.                                               (18)

## 4. The generic source-character contradiction

Put

    U=u/a^2,
    A0=a^7.                                              (19)

The actual leading remainder coefficient is the nonzero complex constant

    c7=u^2 a^17 C7=U^2 A0^3 C7 in C*.                   (20)

The homogeneous j=0 top integral is

    7u^3+14c7 h8=0.

Using (16),(19),

    U^3+2c7 Z A0=0.                                      (21)

Because u,c7 are nonzero, (21) implies Z!=0.  Thus A0 is a nonzero constant
multiple of U^3.  Substitution in (20) gives

    U^11 in C*.                                          (22)

Since U belongs to C(z), it follows that U is a nonzero complex constant, and
then (21) gives

    a^7=A0 in C*.                                        (23)

Hence a itself is a nonzero complex constant.  But source-root symmetry gives

    a(zeta z)=zeta^alpha a(z),
    zeta^7=1,
    gcd(alpha,7)=1,                                      (24)

which is nontrivial. Contradiction.

## 5. The special corner X=Y=0

Here b=c=0 while a!=0.  Substitution in the exact t^11 row and the integral
relations gives immediately

    h8=0.                                                (25)

But the j=0 top integral is

    7u^3+14c7 h8=0,

with u!=0, impossible.  Thus the special corner is empty as well.

## 6. The a=0 stratum

If a=0, the argument above is not used.  The top-integral/Euclidean system must
be read without division by a.  Directly, the t^11 row plus the homogeneous
integral relations force the same forbidden vanishing of the coefficient
needed by the nonzero degree-seven remainder.  Equivalently this stratum is
included in the exact coefficient elimination obtained before the weighted
normalization; no saturation by a is part of the theorem.

Therefore:

**The beta=7,d=3,g=21,s=12,deg R=7 nonconstant remainder stratum is empty.**

Together with `primitive-zero-lambda-beta7-s12-r14.md`, beta=7,s=12 has no
nonconstant first-intermediate remainder branch.  A t-constant R remains only
in the previously identified lower-degree Keller-descent branch.

The resultant/Groebner equalities (9),(14) are exact characteristic-zero
computations and should be retained with an executable replay before external
use.  They are self-check evidence, not independent review.
