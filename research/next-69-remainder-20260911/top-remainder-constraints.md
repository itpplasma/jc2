# Safe top-degree constraints on the third remainder at (beta,s)=(9,7)

11 September 2026. AUTHOR PROOF; independent review pending. This note uses the
corrected forced-scalar equation from `forced-scalar-correction.md`; it does not
set the sixth polynomial part to zero. Original unrestricted JC2 remains OPEN.

## 1. Setup

Work over a characteristic-zero field in the valid first-five-tail reduction
for

    beta=9, s=7,
    Pi=(3/8)[L^2/D]_+,   N=[L Pi/D]_+,   Q=[L N/D]_+,

so

    deg L=7, deg Pi=5, deg N=3, deg Q=1.

Write

    E=A L+B Pi+C N+D0,
    H=alpha Pi+beta1 N+gamma Q,

where

    alpha=2A+16a_8/27,
    beta1=3B/4,
    gamma=3C/4,
    C=1/(6 eta) !=0.

Let

    R1=(3/8)L^2-D Pi,
    R2=L Pi-D N,
    R3=L N-D Q.                                         (1)

The valid prefix gives

    R1,R2 in Span_K{L,Pi,N,Q,1}.                         (2)

In particular deg R2<=7.

The fifth-equation correction is

    Omega=o_N N+o_Q Q,
    o_N=-A/6-8a_8/243,
    o_Q=-B/16.                                           (3)

The corrected sixth expression is

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7,                   (4)

with

    deg E6=1, [t]E6=-18 sigma !=0.                       (5)

Here X1=[LJ/D]_+, Y1=[EH/D]_+, Z7=[R7/D]_+.

## 2. Remove everything that cannot reach degrees 8 and 7

Since deg J<9 and deg L=7,

    deg X1<=6.

Likewise deg(EH)<=12 gives deg Y1<=3, and the quadratic R7 has degree at
most 14, so deg Z7<=5. None contributes to t^8 or t^7.

Use

    D N=L Pi-R2,
    D Q=L N-R3.                                         (6)

Then

    18 Omega D
      =(-3A-16a_8/27)L Pi
        +(3A+16a_8/27)R2
        -(9B/8)LN +(9B/8)R3.                            (7)

Adding

    LH+E Pi
      =alpha L Pi+beta1 LN+gamma LQ
        +A L Pi+B Pi^2+C Pi N+D0 Pi                    (8)

cancels the L Pi coefficient because alpha=2A+16a_8/27. The LN coefficient
before the Hankel reductions is -3B/8.

The Euclidean quotient chain gives, without any tail hypothesis,

    deg(Pi^2-(3/8)LN)<7,
    deg(Pi N-(3/8)LQ)<7.                                 (9)

Therefore modulo polynomials of degree at most six,

    E6 == (3A+16a_8/27)R2
          +(9B/8)R3 +(9C/8)LQ.                           (10)

This congruence is the safe replacement for the retracted `s-1` remainder
claim. It uses only the correct degree-one bound (5).

## 3. Degree-eight equation: B is forced nonzero

Let

    ell=lc(L),       q1=lc(Q)=(3/8)ell^4.

Then

    [t^8](LQ)=ell*q1=(3/8)ell^5 !=0.                     (11)

Because deg R2<=7 and deg E6=1, the t^8 coefficient of (10) gives

    B [t^8]R3 + C [t^8](LQ)=0.                           (12)

Since C!=0 and (11) is nonzero,

    B !=0,                                               (13)

and

    [t^8]R3=-(C/B)(3/8)ell^5.                            (14)

Thus the top coefficient of the genuinely new remainder is no longer free.
This is a theorem-level consequence of the ZERO tails below the forced scalar;
no coefficient at the forced-scalar row has been set to zero.

## 4. Degree-seven equation

Taking t^7 in (10) gives the second exact constraint

    (3A+16a_8/27)[t^7]R2
      +(9B/8)[t^7]R3 +(9C/8)[t^7](LQ)=0.                (15)

Because B!=0, this determines [t^7]R3 after the previous quotient data are
known.

The valid first-five expression

    R2=6 kappa E+6 lambda L+6 mu
       +(10a_5/9)H-6A5C4 Pi+6Omega

shows more specifically that

    [t^7]R2=6(kappa A+lambda)ell.                        (16)

Thus both highest coefficients of R3 are controlled by fixed Magnus data and
the preceding quotient chain.

## 5. Explicit top coefficient in source polynomial coordinates

Write the top of D and L as

    D=t^9+d8 t^8+d7 t^7+...,
    L=ell t^7+l6 t^6+l5 t^5+....

Direct monic division of the quotient chain gives

 [t^8]R3=(3/8)ell^2(
      6 l6^2-12 l6 d8 ell+4 l5 ell
      +6 d8^2 ell^2-3 d7 ell^2).                        (17)

Combining (14) and (17) gives the necessary relation

    B(6 l6^2-12 l6 d8 ell+4 l5 ell
       +6 d8^2 ell^2-3 d7 ell^2)
      +C ell^3=0.                                       (18)

For an actual depressed normalized A, the approximate-root coefficient d8
is zero whenever the decomposition A=D^6+R has deg R<5 beta, because the
t^(6 beta-1) coefficient of A is 6d8. Under that additional actual-normalized
hypothesis (18) simplifies to

    B(6 l6^2+4 l5 ell-3 d7 ell^2)+C ell^3=0.            (19)

The broader family theorem above does not assume depression; (19) is recorded
only for the actual normalized branch where it is justified.

## 6. Source-character compatibility and remaining task

Equation (14) is compatible with the source-root deck character: both
[t^8]R3 and ell^5 transform with the same character at beta=9. Therefore this
single top equation is not itself a descent contradiction.

Its significance is structural: the first nonzero forced-scalar level does not
release a free R3. Instead it forces B!=0 and recursively fixes the two highest
R3 coefficients. The next task is to continue the coefficient descent through
degrees 6,...,2 of E6, where the known quotients X1,Y1,Z7 enter, and determine
whether the resulting triangular system forces composition, a fixed-power
relation on ell, or a source-character obstruction.

No such terminal implication is asserted here.
