# Uniform exclusion of every one-drop actual m0=0 source

Status: AUTHOR PROOF; independent review pending. This is an actual-source EXCLUSION theorem, not an equivalent norm system and not an extrapolation from fixed degrees. It does not close the multisupport m0=0 sector.

## Theorem

For every integer d>=5 and either retained leading root xi, the complete actual-source m0=0 B16 equations have no solution in which q has at most one nonzero monomial below its monic leading term.

Precisely: there are no source solutions with q=y^d, or with

    q=y^d+a*y^(d-r), a in C^*, 1<=r<=d-2.

No reality, sign, or squarefreeness assumption is imposed on q or A. The theorem uses the actual b=xi^2 and c=[y^2]A=-3b, not arbitrary ODE sources.

## 1. Source-independent descending reconstruction, including its last pivot

Keep the exact source/leading convention of note 02:

    theta=+-sqrt(d/3), lambda=1/[4(2theta+1)], b=xi^2!=0.

The full residual expanded without q-derivatives is

    E=6(A-q^2/4)^2-4y*A*A_y-2byA+(3/2)by*q^2-6b^2*y^3.    (1)

All terms containing the explicit source b have degree at most 2d+1. Thus rows y^(4d-n), 1<=n<=2d-2, determine [y^(2d-n)]A from q alone, starting from lambda. Their linear pivot is

    D_n=2lambda*(2n+6-8d)-3
       =(n-4d-6theta)/(2theta+1).                          (2)

It never vanishes in this range. For theta=t>0 this is immediate. For theta=-t with d=3t^2,

    4d+6theta-(2d-2)=6t^2-6t+2>0.

Also 2theta+1!=0 for d>=5.

Assign weight r to a. Induction in the descending rows shows that [y^j]A, j>=2, is a polynomial in a of weight 2d-j: the row is homogeneous and its only division is by the scalar unit D_n. Since [y^2]A=c!=0, necessarily

    r divides 2d-2.                                       (3)

The next row, of degree 2d+1, must be treated with its explicit b terms retained. Its coefficient multiplying b=A'(0) is

    ((8-8d)lambda-3)+(-2lambda+3/2)
       =(6-8d)lambda-3/2=-3theta!=0.                       (4)

All other terms in that row have weight 2d-1 in a. Therefore b is a polynomial in a of that weight. Since b!=0,

    r divides 2d-1.                                       (5)

Equations (3)-(5) force r=1. For q=y^d there are no positive-weight monomials at all, so the same nonzero pivot (4) forces b=0, already a contradiction.

This proves that it remains only to exclude q=y^d+a*y^(d-1), a!=0. No support-gcd theorem from an unregistered note is needed.

## 2. Five high coefficients at the only surviving drop

Put x=a/y and write A=y^(2d)F(x) at infinity, with F(0)=lambda. The source-independent part of (1), divided by y^(4d), is

    4x F F_x+(6-8d)F^2-3(1+x)^2F+(3/8)(1+x)^4=0.         (6)

Let K_n=[x^n]F. For n<=5 these are actual high rows: 4d-5>2d+1 for d>=5. Define K_0=lambda, K_negative=0 and B_n=binom(4,n) for 0<=n<=4, zero otherwise. Then

    a_n=2n+6-8d,
    D_n K_n=6K_(n-1)+3K_(n-2)
               -a_n*sum_(i=1)^(n-1)K_i*K_(n-i)-(3/8)B_n. (7)

Thus, exactly,

    [y^(2d-j)]A=K_j*a^j, j=3,4,5.                        (8)

The important combination, obtained from (7) in Q(theta), is

    K_4^2-K_3*K_5 = 9(2theta+1)^2 H(theta) / D(theta),     (9)

where

    D(theta)=16(4theta^2+2theta-1)^2
               *(6theta^2+3theta-2)^2
               *(6theta^2+3theta-1)^4
               *(12theta^2+6theta-5)
               *(12theta^2+6theta-1)^8,

and

    H(theta)=2985984theta^14+13436928theta^13
       +23887872theta^12+19533312theta^11+3913920theta^10
       -5668704theta^9-4778784theta^8-1342008theta^7
       +39096theta^6+105642theta^5+11139theta^4
       -8784theta^3-2702theta^2+198theta+123.

The standalone checker independently obtains K_1,...,K_5 by (7), substitutes them into the original coefficient expansion of (6), and verifies (9).

## 3. Exact positivity on BOTH leading branches

For d>=5, |theta|>1. Set theta=1+s or theta=-1-s, s>=0. The coefficients of H(1+s), in increasing powers of s, are

    52113232, 659277056, 3782482216, 13088979096,
    30594170229, 51191448354, 63324053424, 58896877896,
    41428058688, 21948477984, 8627311296, 2441166336,
    470292480, 55240704, 2985984.

The coefficients of H(-1-s), in the same order, are

    64, 4736, 108016, 1250880, 8774817, 40681854,
    130866624, 300185784, 497449728, 596344032,
    511655616, 305938944, 120932352, 28366848, 2985984.

Every displayed coefficient is strictly positive. These are symbolic polynomial-identity certificates valid for all s>=0, not a table of tested degrees.

The five distinct denominator factors in D have the following pairs of expansions under theta=1+s and theta=-1-s:

    4theta^2+2theta-1:  4s^2+10s+5, 4s^2+6s+1;
    6theta^2+3theta-2:  6s^2+15s+7, 6s^2+9s+1;
    6theta^2+3theta-1:  6s^2+15s+8, 6s^2+9s+2;
    12theta^2+6theta-5: 12s^2+30s+13, 12s^2+18s+1;
    12theta^2+6theta-1: 12s^2+30s+17, 12s^2+18s+5.

They are all strictly positive, as is (2theta+1)^2. Hence

    K_4^2-K_3*K_5>0                                      (10)

for BOTH retained roots and every d>=5.

## 4. The actual source forces the opposite inequality

Here ord_0 q=d-1. Therefore note 04's exactly justified source-free window extends through [y^(2d-3)]A and includes all three coefficients in (8). Put N=2d-5>=5. The source values are

    [y^(2d-3)]A=-3^(N+1) f_(N+1)b,
    [y^(2d-4)]A=-3^N     f_N b,
    [y^(2d-5)]A=-3^(N-1) f_(N-1)b.                        (11)

The middle coefficient is nonzero. Thus a and K_4 are nonzero, and dividing the product of the first and third coefficients by the square of the second is legitimate. Equations (8),(11) give

    K_3*K_5/K_4^2=f_(N-1)*f_(N+1)/f_N^2.                (12)

The left side is strictly less than 1 by (10); all K_j are real rational functions of the real theta, and K_4^2>0. The right side is strictly greater than 1 by the all-index moment theorem of note 04. This is impossible.

Crucially the complex parameter a cancels as a^8/a^8, and the nonzero scalar b cancels as b^2/b^2. No claim that a or the roots of q or A are real is used. This completes the theorem for every allowed one-drop support and both leading roots. QED.

## Scope, first remaining obstruction, and persistence decision

The support argument also gives a useful necessary condition on any remaining source: its active top drops generate both 2d-2 and 2d-1, hence their gcd is 1. The theorem above excludes the case of a single active drop, not arbitrary support of gcd 1.

The unresolved m0=0 sector consequently has at least two active lower monomials and must still satisfy the full marked P1/P2/P3 system. Low origin order, especially ord_0 q=2, supplies only a short source-free window; extending the strict moment inequalities beyond that window would discard the q-dependent rows.

PERSISTENCE DECISION: FOLLOW THROUGH by testing a source-preserving multi-drop Hankel/continued-fraction extension, while retaining the exact root/ramification system from note 02. This theorem is not promoted to PROVED HERE and is not reported as full B16 closure. The m0!=0 source sector is not covered.
