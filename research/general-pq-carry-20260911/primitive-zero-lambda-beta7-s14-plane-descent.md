# Plane-polynomial descent for the beta=7,s=14 higher-band core

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This consumes `primitive-zero-lambda-higher-band-variable-tail.md` at the cleanest first higher-band tuple `(alpha,beta,p,q)=(5,7,6,9)`. It removes every fixed positive t-part of the remainder, excludes all negative Laurent powers of the remaining t-constant coefficient, and then uses the universal quartic identity to descend H,N,Q to the original polynomial plane.

## 1. Setup

Take

    alpha=5, beta=7, d=3, Delta=2, g=21, s=14.

The square core is

    A=H^2+N,
    N^2=H Q+R,
    B=H^3+(3/2)HN+(3/8)Q,
    [N,Q]-2[H,R]=(8/3)J !=0.                            (1)

The higher-band variable-tail theorem gives

    R=P(t^7)+r(x),                                       (2)

where x=z^7, P has degree at most two in T=t^7, and r is source-root invariant.

All coefficients of A in the `(z,t)` source-root chart are Laurent polynomials in z. The monic approximate-root recursion, polynomial arithmetic, and monic Euclidean division preserve the Laurent coefficient ring. Therefore every coefficient of H,N,Q,R lies in C[z,z^-1]. Source-root invariance makes exponents multiples of seven. Hence

    **r in C[x,x^-1].**                                  (3)

Absorb the ordinary complex constant term of r into the constant term of P. From now on r has no x^0 term.

Use the actual signed-strip variables

    w=z^Delta t,

and hatted objects

    Hhat=x^6 H,
    Nhat=x^12 N,
    Qhat=x^18 Q,
    Rhat=x^24 R.                                         (4)

At x=0,

    Hhat(0,w)=G(w),
    deg G=21,

with G primitive and monic.

Let

    rho=ord_x Nhat.                                      (5)

Whenever `2rho<a`, where a is the first x-order of Rhat, one has

    Nhat=x^rho n(w)+...,
    Qhat=x^(2rho)q0(w)+...,
    n^2=G q0,                                             (6)

with `deg n<=14`, `deg q0<=7`.

## 2. A constant-in-w leading remainder before x^24 is impossible

Suppose the first term of Rhat has order

    a<24

and nonzero coefficient c independent of w. This is exactly what happens if a negative Laurent power of r leads before every fixed t-part.

If `2rho>=a`, then the H,R term in the scalar bracket is uniquely more singular than the N,Q term. Its leading coefficient is a nonzero multiple of

    (24-a)c G',

impossible because `a<24` and G is nonconstant.

Hence `2rho<a`, so (6) holds.

If `3rho>a`, the H,R term is again uniquely more singular and gives the same contradiction.

If `3rho<a`, the N,Q leading coefficient must vanish. The standard logarithmic derivative calculation gives

    rho=6*(2-m/21),
    m=deg n.                                              (7)

Since `m<=14`, (7) gives `rho>=8`, hence `3rho>=24>a`, contradiction.

It remains to consider `3rho=a<24`. At any root of G let A be its multiplicity in G and B its multiplicity in q0. From `n^2=Gq0`, `ord n=(A+B)/2`.

The H,R leading term has order `A-1`. The N,Q term has order `(A+3B)/2-1` and leading coefficient proportional to

    (18-2rho)A-6B.                                      (8)

If `A<3B`, H,R is earlier, impossible. If `A>3B`, N,Q is earlier; killing its coefficient by (8) would give

    A/B=6/(18-2rho)<3

because `rho<8`, again impossible. Therefore `A=3B` at every root of G. Since `deg G=21` and `deg q0<=7`, this forces

    G=constant*q0^3,

contradicting primitivity.

Thus:

**no constant-in-w leading term of Rhat can occur at order a<24.** (9)

## 3. A nonconstant fixed t-part is impossible

Write

    P(T)=c2 T^2+c1 T+c0.

### Degree fourteen top term

Assume `c2!=0`. Its hatted order is

    a=20.

By Section 2, the Laurent tail cannot lead before order 20. If it also has order 20, the leading Rhat coefficient is

    r2(w)=c2 w^14+c,

otherwise it is simply `c2 w^14`. In either case `deg r2=14`.

Whenever the H,R leading coefficient is forced to vanish, its equation is

    3 G r2'-2 G' r2=0.                                  (10)

Hence `r2^3/G^2` is constant. Unique factorization and `deg G=21`, `deg r2=14` force G to be a proper cube (equivalently both arise from one degree-seven polynomial), contradicting primitivity.

Thus the H,R term can never be uniquely leading.

If N,Q is uniquely leading, its logarithmic relation (7) gives `rho>=8`, hence `3rho>=24>20`, so it cannot satisfy `3rho<20`. The boundary equality `3rho=20` is impossible for integer rho. Therefore

    **c2=0.**                                            (11)

### Degree seven top term

Now assume `c1!=0`. Its hatted order is

    a=22.

Again Section 2 prevents an earlier Laurent-tail term. At order 22 the leading polynomial has degree seven, `r1(w)=c1 w^7+c` if the tail ties.

Vanishing of the H,R leading coefficient gives

    3G r1'-G'r1=0,                                      (12)

so `r1^3/G` is constant; UFD again makes G a proper cube. The N,Q strict-leading alternative again has `rho>=8`, so `3rho>=24>22`, while boundary equality `3rho=22` is impossible.

Therefore

    **c1=0.**                                            (13)

The constant `c0` was already absorbed into r. Hence

    **R=r(x) in C[x,x^-1].**                             (14)

## 4. No negative Laurent powers survive

Suppose r has a negative Laurent exponent. Since its x^0 coefficient was normalized to zero, the first hatted term of `x^24 r(x)` has some order

    a<24

and is constant in w. Section 2 excludes this.

Thus r has no negative powers. With no x^0 term,

    **R=r(x) in x C[x].**                                (15)

If r=0, this is the scalar case already excluded by `scalar-remainder-complete-descent.md`. The genuinely new branch has r nonzero.

## 5. Quartic integrality descends H,N,Q to C[x,y]

The lambda=0 square-core identities imply for arbitrary R

    **H^4-6 A H^2+8 B H-3 A^2+3R=0.**                  (16)

By (15), every coefficient of (16) belongs to the original source ring

    S=C[x,y].

The element H lies in the source function field `Frac(S)` and satisfies the monic polynomial (16) over S. Since S is integrally closed,

    **H in C[x,y].**                                     (17)

Then

    N=A-H^2 in C[x,y],                                   (18)

and

    Q=(8/3)(B-H^3-(3/2)HN) in C[x,y].                   (19)

Thus the complete higher-band square-core triple has descended from the source-root coefficient chart to actual plane polynomials.

## 6. Exact remaining object

The live s=14 branch is now an original-plane polynomial system

    H,N,Q in C[x,y],
    R=r(x) in x C[x],                                    (20)

with

    N^2-HQ=r(x),                                         (21)

and

    [N,Q]-2[H,r(x)]=(8/3)[A,B] in C*.                   (22)

Equivalently the symmetric polynomial matrix

        [ H  N ]
        [ N  Q ]

has determinant `-r(x)`, a one-variable polynomial, while satisfying the inherited scalar Poisson-bracket constraint.

This is a substantially smaller global algebraic problem than the original Laurent-tail branch. The next mechanism should attack polynomial symmetric-matrix factorization / Poisson rigidity of (20)-(22), rather than reopen pole regularity.

## 7. Non-claims

This note does not prove r=0 or close the s=14 branch. It does not assert that `(N,Q)` is a Keller pair. It uses no identification of source-root and Keller-sheet covers and no retracted endpoint-linear theorem.
