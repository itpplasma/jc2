# Exclusion of the beta=5, g=20, s=11, deg R=10 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF; independent review pending. This continues the
finite square system after the half-boundary exclusion. Original unrestricted
JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J,

with

    beta=5, d=4, g=20, s=11,
    R in C[t^5], deg R=10.

The degree-collapse theorem gives

    deg H_z <= 3s-g-deg R =3.

Source-root symmetry therefore gives

    H=t^20+p15 t^15+p10 t^10+p5 t^5+p0
      +h3 t^3+h2 t^2+h1 t+h0,                           (1)

where p15,p10,p5,p0 are complex constants.

Write

    N=u t^11+n10 t^10+n9 t^9+...+n0,
    u!=0,
    a=n10/u,
    b=n9/u.                                               (2)

The source characters are

    a(zeta z)=zeta^alpha a(z),
    b(zeta z)=zeta^(2alpha)b(z),                          (3)

for zeta^5=1 and gcd(alpha,5)=1.

## 2. High Euclidean coefficients

Since H is monic of degree 20 and deg N=11, division of N^2 by H gives

    Q=u^2 t^2+2n10 u t+(n10^2+2n9u).                     (4)

The coefficients t^19,...,t^11 of N^2-HQ must vanish.  They determine
n8,...,n0 successively.  Substitute those exact triangular solutions into the
remaining coefficients.

Because R has only t-degrees 10,5,0, its coefficients at t^9,t^8,t^7,t^6
vanish.  After removing nonzero scalar factors, the first two equations are

    E9:=
      -16a^9+192a^7b-504a^5b^2+4a^4p15
      +336a^3b^3-8a^2bp15-42ab^4+b^2p15=0,              (5)

    E8:=
      -72a^10+960a^8b-2940a^6b^2+16a^5p15
      +2520a^4b^3-40a^3bp15-525a^2b^4
      +10ab^2p15+12b^5+4p10-p15^2=0.                    (6)

The t^7 equation is linear in p5 after (6).  Solving (6) for p10 and the t^7
equation for p5 uses only the nonzero rational constants 4 and 8.  After those
substitutions, the t^6 equation is, up to a nonzero scalar factor,

    E6:=
      -512a^12+6272a^10b-15888a^8b^2+128a^7p15
      +7392a^6b^3-288a^5bp15+2016a^4b^4
      +32a^3b^2p15-480a^2b^5-3b^6=0.                   (7)

No coefficient parameter is divided out in obtaining (5)-(7).

The t^10 remainder coefficient has an overall factor b.  Since deg R=10, its
leading coefficient is nonzero, hence

    b!=0.                                                 (8)

## 3. A constant invariant ratio

Both E9 and E6 are linear in p15.  Eliminating p15 by the elementary
cross-product of their two linear equations gives

    b^2 P_hom(a,b)=0,                                    (9)

where

    P_hom=
      6080a^12-31360a^10b+51312a^8b^2-33504a^6b^3
      +7188a^4b^4-456a^2b^5-3b^6.                       (10)

By (8), put

    x=a^2/b.

Then

    P(x):=6080x^6-31360x^5+51312x^4-33504x^3
          +7188x^2-456x-3=0.                             (11)

Thus x is algebraic over C and lies in C(z), so

    x in C.

Moreover P(0)=-3, hence

    x in C*.                                             (12)

## 4. The second invariant forces a^5 constant

Rewrite E9 using x and

    y=a b^2.

Equation (5) becomes

    p15(4x^2-8x+1)
      -2y(8x^4-96x^3+252x^2-168x+21)=0.                 (13)

The two constant polynomials

    P(x),
    F(x)=8x^4-96x^3+252x^2-168x+21

are coprime.  An exact resultant is

    Res_x(P,F)=13476740069290378788864 !=0.              (14)

Therefore F(x)!=0 at every root of P.  Equation (13), with x and p15
constant, forces

    y in C.                                              (15)

Because x!=0 and b!=0, also a!=0 and y!=0.  Finally

    a^5=x^2 y in C*.                                     (16)

Hence a is a nonzero complex constant.

## 5. Source-character contradiction

But (3) gives the nontrivial source character

    a(zeta z)=zeta^alpha a(z),

and gcd(alpha,5)=1.  No nonzero complex constant has this character.
Contradiction.

Therefore:

**The beta=5,s=11,r=10 stratum is empty.**

The proof uses only the exact square Euclidean equation, the previously proved
degree collapse, source-root symmetry and constant remainder sparsity.  It does
not use finite-field sampling and does not set any post-scalar tail to zero.

A companion exact checker should replay the triangular division, equations
(5)-(7), cross-product (9), and resultant (14); such replay is self-check only,
not independent review.
