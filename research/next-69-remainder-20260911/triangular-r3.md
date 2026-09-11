# Triangular determination of R3 up to one constant

11 September 2026. AUTHOR PROOF; independent review pending. This continues
the corrected forced-scalar formulation in `proof.md` and
`top-remainder-constraints.md`. Original unrestricted JC2 remains OPEN.

## 1. Exact affine equation for R3

At (beta,s)=(9,7), retain

    Pi=(3/8)[L^2/D]_+, N=[L Pi/D]_+, Q=[L N/D]_+,
    R3=L N-D Q,

and the valid first-five forms

    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q,
    gamma=3C/4 !=0.

From the surviving identity in `degree-drop.md`, write

    J=J0-gamma R3,                                      (1)

where

    J0=-alpha R1-beta1 R2
       -(2a_4/3)E-(3D0/4+a_3/2)L-a_-2                  (2)

contains no R3.

Put

    T3=[L R3/D]_+,
    X10=[L J0/D]_+.

Then

    X1=[LJ/D]_+=X10-gamma T3.                            (3)

Also write

    Omega=o_N N+o_Q Q,
    o_N=-A/6-8a_8/243,
    o_Q=-B/16.

Using DQ=LN-R3 gives

    18 Omega D
      =18o_N D N+18o_Q L N +(9B/8)R3.                   (4)

Therefore the corrected sixth carrier

    E6=18Omega D+LH+E Pi+X1+Y1-18Z7

has the exact form

    E6=(9B/8)R3-gamma T3+G,                              (5)

where

    G=18o_N D N+18o_Q L N+LH+E Pi
       +X10+Y1-18Z7.                                    (6)

Every term in G is determined before R3 is introduced as a new Euclidean
state. Equation (5) is exact, not a degree congruence.

The forced scalar system gives

    E6=-18(sigma t+rho),       sigma!=0.                 (7)

## 2. B is nonzero

The degree-eight calculation in `top-remainder-constraints.md` gives

    B[t^8]R3+C[t^8](LQ)=0.                               (8)

Because C=1/(6eta) is nonzero and

    [t^8](LQ)=(3/8)lc(L)^5 !=0,

one has

    B!=0.                                                (9)

Hence the coefficient of R3 in (5), 9B/8, is invertible in the coefficient
field.

## 3. Euclidean triangularity lemma

Write

    D=t^9+d8 t^8+...+d0,
    L=l7 t^7+...+l0,       l7!=0,
    R3=sum_(j=0)^8 r_j t^j,
    T3=sum_(k=0)^6 q_k t^k.

**Lemma.** For each k=0,...,6, q_k depends only on

    r_(k+2), r_(k+3), ..., r_8,                          (10)

and on the coefficients of D,L. In particular it is independent of
r_0,...,r_(k+1).

Proof. Long division of L R3 by the monic degree-nine D proceeds from degree
15 downwards. The coefficient q_k is chosen from degree k+9. A product term
L_i r_j t^(i+j) can reach degree k+9 only if i<=7 and hence j>=k+2.
Corrections from already chosen q_(k+1),...,q_6 involve only still higher r_j
by downward induction. This proves (10).

For example

    q_6=l7 r_8.                                         (11)

## 4. Descending determination

Write G=sum g_j t^j. Since E6 has degree one, equations (5),(7) give for
j=8,...,2

    (9B/8) r_j-gamma q_j+g_j=0,                          (12)

with q_8=q_7=0 by deg T3<=6.

At j=8, (12) is the top equation already used in (8). Since B!=0 it fixes r_8.
At j=7 it fixes r_7. Descending induction now applies: when j<=6, q_j depends
only on r_(j+2),...,r_8, which have already been fixed. Thus (12) uniquely
fixes r_j for every

    j=8,7,...,2.                                        (13)

At j=1 the right side is the prescribed forced scalar:

    (9B/8)r_1-gamma q_1+g_1=-18 sigma,                   (14)

so r_1 is uniquely fixed as well.

At j=0 one has

    (9B/8)r_0-gamma q_0+g_0=-18 rho,                     (15)

but rho is the unconstrained constant term of [D^6S_-]_+. Hence this last
equation does not independently determine r_0.

**Conclusion.** Under the valid first-five reduction plus the zero tails up to
6 beta-2 and the prescribed nonzero final scalar, the nonconstant part of R3
is uniquely determined by the earlier quotient state and the forced scalar:

    R3 = r_0 + R3^*(t),                                  (16)

where R3^*(0)=0 is fixed by D,L, the fixed Magnus data and sigma. The only
remaining new Euclidean freedom at this level is one coefficient-field scalar
r_0.

This is substantially sharper than the earlier statement that R3 was a free
polynomial remainder, and it does not use the retracted s-1 degree drop.

## 5. Interpretation and next target

The p=6,beta=9 degree-16 frontier now has the state

    Pi,N,Q + one scalar carry r_0,                        (17)

rather than Pi,N,Q plus an arbitrary degree-eight remainder.

For an actual source-descending branch, every coefficient in (16) has its
source-root character and sigma is the prescribed monomial in z. The next
paper target is therefore finite-dimensional:

1. compute the constant equation (15) together with the next still-zero tail
   rows below the forced-scalar carrier;
2. determine whether r_0 is forced to be constant/fixed-power data and compare
   that with its source character; or
3. show that (16) forces a composition/degree reduction.

No terminal contradiction is asserted here. The point is the exact reduction
from a polynomial remainder to one scalar carry without crossing the
forced-scalar order incorrectly.
