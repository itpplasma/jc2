# Complete exclusion of the beta=5,s=12,r=5 Cantor e=1 branch

11 September 2026. AUTHOR PROOF with exact characteristic-zero elimination
certificates; independent review pending. Original unrestricted JC2 remains
OPEN.

This continues `primitive-zero-lambda-beta5-s12-r5-e1-v2zero.md` and closes the
first surviving finite Cantor class in the live game.

## 1. Square-core and Cantor data

Keep

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    beta=5, d=4, g=20, s=12,
    R=c5 t^5+c0,
    c5*c0!=0.

For the Cantor e=1 class write

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    V=v2 t^2+v1 t+v0,
    v0^2=c0,

and

    R-V^2=c5 t U.                                       (1)

The preceding zero-stratum theorem proves

    v1*v2!=0.                                            (2)

In particular none of the normalizations below is a saturation that loses an
actual branch.

## 2. Constant normalization and source-invariant coordinates

There is a harmless constant rescaling preserving monicity and the square-core
form.  For a in C* set

    H~(z,T)=a^-20 H(z,aT),
    N~(z,T)=a^-40 N(z,aT),
    Q~(z,T)=a^-60 Q(z,aT),
    R~(T)=a^-80 R(aT).                                   (3)

Then

    N~^2=H~ Q~+R~,

and the scalar bracket is multiplied by the nonzero constant a^-99.  Source
characters are unchanged.  Choosing a^40=v0 lets us assume

    v0=1,
    R=c t^5+1,       c!=0.                               (4)

Choose q in C* with q^3=c.  Put

    X=v2/v1^2,
    Y=u/v1^2,
    Z=v1^5,

and introduce the constant-rescaled variables

    x=X,
    y=q^2 Y,
    z=Z/q^3,
    p=q^3 p15,
    M=q^8 in C*.                                         (5)

Here p15 in C is the coefficient of t^15 in H.  Since q is constant, z is
constant if and only if Z=v1^5 is constant.

## 3. Four exact top equations

Solve the eight high Euclidean rows of `N^2=H Q+R` monically for the eight
coefficients of the degree-eight polynomial K.  Insert the result in the
homogeneous j=0,2,3,4 members of the beta-step top-integral ladder.

After (5) the four resulting polynomial equations will be denoted

    E0=E2=E3=E4=0.                                      (6)

They are recorded exactly in
`check_beta5_s12_r5_e1_certificate.py`.  The only structural facts needed in
the paper argument are the following direct coefficient identities.

First, E0 is linear in p and in

    T:=y^3.                                              (7)

Its p-coefficient is, up to a nonzero rational scalar,

    F(x,z)=
      35 x^8 z^3+240 x^5 z^2+192 x^3 z+288 x^2 z+128.   (8)

On F!=0 eliminate p using E0.  The remaining three equations have exactly the
form

    y(A_i(x,z)+B_i(x,z)T)+M C_i(x,z)=0,
    i=2,3,4,                                             (9)

with A_i,B_i,C_i in Q[x,z] independent of M.

Thus all dependence on the nonzero spectral modulus is confined to the single
factor M in (9).

## 4. Generic factor: no curve survives for any M

Eliminate y pairwise from (9).  The two resulting equations are linear in T.
The determinant of their T-coefficients factors, up to Q*, as

    z^2 S F^3 H,                                         (10)

where

    S=x^3 z+2,                                           (11)

and H in Z[x,z] is primitive as a polynomial in z and satisfies

    deg_z H=16.                                          (12)

Since v1*v2!=0, xz!=0.  In the present subsection also assume S F!=0.  Then

    H(x,z)=0.                                            (13)

Let the first of the two linear T-equations be

    a(x,z) T+b(x,z)=0.                                   (14)

Using y^3=T in the first equation of (9), without dividing by a, gives a
second necessary equation

    K_M(x,z)=M^3 A(x,z)-B(x,z)=0,                        (15)

for explicit A,B in Z[x,z].  The construction is polynomial, so it remains
valid on the zero strata of a and b.

It remains only to exclude a common curve component of H and K_M.  This has a
small exact certificate.  The z-degree of H remains 16 at x=1 and x=2.  Form

    R_1(m)=Res_z(H(1,z), m A(1,z)-B(1,z)),
    R_2(m)=Res_z(H(2,z), m A(2,z)-B(2,z)).                (16)

Here m=M^3.  Reduction modulo 1009 gives two degree-16 polynomials with leading
coefficients respectively

    320, 287,                                             (17)

and

    gcd(R_1 mod 1009, R_2 mod 1009)=1.                   (18)

The explicit reduced polynomials are frozen in the checker.  Because both
resultant degrees and leading coefficients survive modulo 1009, (18) is a
characteristic-zero certificate that the two resultants have no common complex
root.

If H and K_M shared a curve component, primitivity of H in z excludes an
x-only component.  Since the z-degree of H is preserved at both x=1 and x=2,
that component would specialize nontrivially at both values and force the same
m=M^3 to be a common root of the two resultants, contradicting (18).

Therefore H=K_M=0 is zero-dimensional for every M!=0.  Hence x and z are
constant on a rational coefficient-field branch.  In particular Z=q^3 z is
constant, so v1^5 is a nonzero complex constant.  This contradicts the
nontrivial source character of v1.

Thus no branch survives with

    F S !=0.                                             (19)

## 5. Special factor S=0

Now suppose

    S=x^3 z+2=0.                                         (20)

Since x!=0,

    z=-2/x^3.                                            (21)

After this substitution E0 and E2/y are linear in (p,T).  Their determinant is

    16384 x^2 D(x),
    D(x)=96x^2-688x+241.                                 (22)

If D=0, consistency would also require

    P5(x)=
      49152x^5-339968x^4+531968x^3
      -364768x^2+81228x-4041=0.                          (23)

But

    gcd(D,P5)=1.                                         (24)

So D!=0 and p,T are uniquely determined rationally by x.  Substituting them
into E3,E4 and eliminating y gives

    M x^5 D(x) P7(x)=0                                   (25)

up to a nonzero rational factor, where

    P7(x)=
      5603328x^7-34848768x^6+37057536x^5
      +16784640x^4-57581040x^3+36512933x^2
      -5134788x-272519.                                  (26)

Since MxD!=0, x is algebraic over C and hence constant on the rational branch.
Then z=-2/x^3 is constant, again contradicting the source character of v1.

Thus S=0 is empty.

## 6. Special factor F=0

Finally suppose

    F(x,z)=0.                                            (27)

Because z!=0, E0 now determines T=y^3 directly.  After that substitution the
three equations E2,E3,E4 are affine-linear in only

    y,   w:=p y.                                         (28)

Let G(x,z) be their augmented 3 by 3 determinant.  Consistency requires

    G(x,z)=0.                                            (29)

The polynomial F is primitive in z, has z-degree three, and keeps that degree
at x=1.  Modulo 1009,

    F(1,z)=35z^3+240z^2+480z+128,                        (30)

while reduction of G(1,z) modulo F(1,z) is

    -143z^2+368z-486.                                    (31)

The two polynomials in (30)-(31) have gcd 1 modulo 1009.  Hence F and G have no
common curve component in characteristic zero.  Their common zero set is
finite, so z is constant, yielding the same source-character contradiction.

Thus F=0 is empty.

## 7. Conclusion

The possibilities are exhaustive:

- v1=0 is impossible by the scalar bracket at t=0;
- v2=0 is excluded by the preceding zero-stratum theorem;
- for v1*v2!=0 the generic factor FS!=0 is impossible by Sections 3-4;
- S=0 is impossible by Section 5;
- F=0 is impossible by Section 6.

Therefore:

**The complete beta=5,d=4,g=20,s=12,deg R=5 Cantor e=1 branch is empty.**

Only the Cantor e=2 class remains in this degree-five remainder stratum.

The modular computations above certify exact characteristic-zero polynomial
nondivisibility statements; they are self-check evidence, not independent
mathematical review.
