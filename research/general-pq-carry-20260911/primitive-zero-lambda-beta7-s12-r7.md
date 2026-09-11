# Exclusion of the beta=7, g=21, s=12, deg R=7 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF with exact elimination; independent review
pending. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,

with

    beta=7, d=3, g=21, s=12,
    R in C[t^7], deg R=7.

The degree-collapse theorem gives `deg H_z<=8`, so

    H=t^21+p14 t^14+h8 t^8+h7 t^7+h6 t^6+...+h0,

where p14 is complex constant. Write

    N=u t^12+n11 t^11+n10 t^10+n9 t^9+...+n0,
    u!=0,

and

    a=n11/u, b=n10/u, c=n9/u.

Then

    Q/u^2=t^3+2a t^2+(a^2+2b)t+(2ab+2c).

## 2. Triangular high rows and beta-step integrals

The zero remainder rows t^20,...,t^12 determine n8,...,n0 successively with
nonzero rational pivots. The first three normalized solutions are

    n8/u=-(2ac+b^2)/2,
    n7/u=(2a^2c+ab^2-2bc)/2,
    n6/u=-(2a^3c+a^2b^2-4abc-b^3+c^2)/2.

The normalized cubic top coefficients are

    C2=3(a^2+b),
    C3=a^3+6ab+3c,
    C4=(3/2)(2a^2b+2ac+b^2),
    C5=(3/2)b(ab+2c),
    C6=-(b^3-3c^2)/2.

Here the only exceptional source-character congruence is j=1. Hence j=2,...,6
are homogeneous and

    h6=h8 C2,
    h5=h8 C3,
    h4=h8 C4,
    h3=h8 C5,
    h2=h8 C6.

The genuine zero rows t^11,t^10 determine h8,h7 uniquely.

## 3. Weighted a!=0 elimination

Assume a!=0 and put

    X=b/a^2, Y=c/a^3, P=p14/a^7.

After the substitutions above, the genuine zero rows t^9,t^8,t^6,t^5 become
four equations

    A_i(X,Y)P+B_i(X,Y)=0,

linear in P. Eliminating P from the t^9 row against the t^8,t^6,t^5 rows gives
polynomials L98,L96,L95. Exact resultants satisfy

    gcd(Res_Y(L98,L96),Res_Y(L98,L95))
      = C X^35 P13(X),

where C in Q* and

    P13(X)=
      243X^13-669384X^12-3578580X^11+11457360X^10
      +27079344X^9-141496704X^8+202144512X^7
      -110159616X^6-11448576X^5+42695680X^4
      -18633728X^3+1884160X^2+532480X-98304.

Thus X is algebraic over C and hence X in C.  The first eliminant has Y-degree
eight with constant leading coefficient -320, so Y in C as well.

The four P-coefficients have exact Groebner basis

    9X^4+4X^3+4X^2+8Y,
    X^5.

Hence, except at X=Y=0, one equation determines P in C.  The t^11 solution and
the allowed leading remainder have weighted forms

    h8=a^13 Z(X,Y,P),
    [t^7](N^2-HQ)/u^2=a^17 C7(X,Y,P).

Thus Z,C7 are complex constants, with C7!=0 because deg R=7.

Put U=u/a^2 and A0=a^7.  The actual leading remainder coefficient is

    c7=U^2 A0^3 C7 in C*.

The homogeneous j=0 integral gives

    U^3+2c7 Z A0=0.

Hence Z!=0, A0 is a constant multiple of U^3, and substitution in c7 gives

    U^11 in C*.

Therefore U and A0 are nonzero complex constants, so a is constant.  This
contradicts

    a(zeta z)=zeta^alpha a(z), zeta^7=1,

with gcd(alpha,7)=1.

At the special corner X=Y=0 (so b=c=0, a!=0), the exact t^11 row gives h8=0,
contradicting the homogeneous j=0 integral with u!=0 and c7!=0.

## 4. Exact a=0 audit — no saturation

Now set a=0 before any division.  The high rows t^20,...,t^12 still solve
triangularly.  The beta-step relations become

    h6=3b h8,
    h5=3c h8,
    h4=(3/2)b^2 h8,
    h3=3bc h8,
    h2=-(b^3-3c^2)h8/2.

The t^11 and t^10 zero rows determine h8,h7.  The remaining genuine zero rows
at t^9,t^8,t^6,t^5 are all linear in p14.  Eliminating p14 from the t^9 row
against the other three gives, up to nonzero rational factors,

    2079 b^12+1260 b^9c^2+504 b^6c^4-7072 b^3c^6-320 c^8=0,

    b(231 b^12-6356 b^9c^2+11004 b^6c^4
      -4484 b^3c^6+592 c^8)=0,

    c(1323 b^12-9828 b^9c^2+12360 b^6c^4
      -2416 b^3c^6+248 c^8)=0.

If b=0, the first equation forces c=0; then the t^11 row gives h8=0, contrary
to the j=0 integral.  If c=0 and b!=0, the t^8 equation is already nonzero.
Thus b,c are both nonzero.  Put

    Z0=c^2/b^3.

The three equations reduce to the quartics

    2079+1260Z0+504Z0^2-7072Z0^3-320Z0^4,
    231-6356Z0+11004Z0^2-4484Z0^3+592Z0^4,
    1323-9828Z0+12360Z0^2-2416Z0^3+248Z0^4.

Their exact gcd over Q is 1 (for example the first-two and first-third
resultants are respectively
`2740300463790455324853878784` and
`6708090378007249599984537600`).  Hence no common Z0 exists.

Therefore the a=0 stratum is empty without saturation.

## 5. Conclusion

**The beta=7,d=3,g=21,s=12,deg R=7 nonconstant remainder stratum is empty.**

Together with `primitive-zero-lambda-beta7-s12-r14.md`, beta=7,s=12 has no
nonconstant first-intermediate remainder branch. A t-constant R remains only in
the previously identified lower-degree Keller-descent branch.

The resultant/Groebner equalities are exact characteristic-zero computations and
should be retained with executable replay before external use. They are
self-check evidence, not independent review.
