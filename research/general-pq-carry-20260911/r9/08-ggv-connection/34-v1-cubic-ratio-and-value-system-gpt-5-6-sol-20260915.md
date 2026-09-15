# R9-08: v=1 reduces to a cubic equation for A/B plus one B^3 value equation

Status: AUTHOR DERIVATION / exact elimination refinement of checkpoint 31. No all-k exclusion is claimed in this checkpoint.

Retain

    theta^2=k,
    s=2k-2,
    A=L_s^(theta-s-1)(delta),
    B=L_s^(theta-s)(delta),
    q=A/B.                                                (1)

The contact equation of checkpoint 31 gives

    C=1-2theta-2(delta/theta)(3k-2)-2q,
    r=(C-2delta/theta)/C.                                (2)

For denominator-free algebra define

    M=theta*B*(1-2theta)-2delta*B*(3k-2)-2theta*A,
    N1=M-2delta*B,
    X=delta*B-theta*A.                                   (3)

Then

    C=M/(theta B),
    r=N1/M,
    gamma=X/A.                                            (4)

All displayed denominators are structural units on a full solution.

## 1. Root equation

Multiply the residual cubic K by A to remove gamma's denominator and substitute r=N1/M. Clearing M^3 gives

    M^3 A K(r)=-2 B delta^2 Q(A/B,delta),                (5)

up to the harmless common factor B^3 implicit when Q is written in the ratio q=A/B.

Since B delta is nonzero, the actual quotient-root condition is exactly

    Q(q,delta)=0,                                         (6)

where Q is cubic in q. An explicit coefficient presentation is:

    Q=16 theta^3 q^3

      +[120 delta theta^4-64 delta theta^2
        +8theta^4-4theta^3+8theta^2] q^2

      +[288 delta^2 theta^5-312 delta^2 theta^3+80 delta^2 theta
        +48delta theta^5-24delta theta^4+16delta theta^3
        +20delta theta^2-32delta theta
        -16theta^5+16theta^4+4theta^3-4theta^2] q

      +216delta^3theta^6-360delta^3theta^4+192delta^3theta^2-32delta^3
       +72delta^2theta^6-36delta^2theta^5-48delta^2theta^4
       +48delta^2theta^3-36delta^2theta^2-16delta^2theta+24delta^2
       -24delta theta^6+24delta theta^5+18delta theta^4
       -16delta theta^3-10delta theta^2+6delta theta
       -8theta^6+12theta^5-6theta^4+theta^3.              (7)

The formula is obtained before any specialization of k other than k=theta^2.

For local work it is preferable to put

    p=theta q=theta A/B.                                  (8)

Then modulo the divisor theta=0, the cubic has the clean factorization

    Q = -8 (delta-p)
          [4delta^2-6delta p-3delta+2p^2+p]
          + theta*(...).                                  (9)

This is a prediction surface for valuations, not a specialization theta=0 of an actual complex solution.

## 2. Source/origin value equation

The accessory-free scalar equation of checkpoint 31 clears to

    12(4theta^2-3) delta^3 X B^4
      =theta^2 N1^2.                                     (10)

Divide by B^2 and use p=theta A/B. Since

    X/B=delta-p,
    N1/B=-6delta theta^2+2delta-2p-2theta^2+theta,

(10) is exactly

    12(4theta^2-3) delta^3 (delta-p) B^3
      =theta^2[-6delta theta^2+2delta-2p-2theta^2+theta]^2. (11)

Thus the complete v=1 accessory elimination has the same qualitative form as the already-closed extreme bands:

- a fixed algebraic condition on the logarithmic ratio `p=theta A/B`;
- one equation fixing the value `B^3`.

The Laguerre contiguous identity gives

    p=delta B'/B+theta-s,                                 (12)

so (7),(11) are a logarithmic-derivative/value system for a single generalized Laguerre polynomial.

## 3. Exact finite reconnaissance, no promotion

Exact gcd computations over Q(theta) for k=2,3,4,5 give gcd 1 between the cleared univariate root and value equations. This is falsification evidence only. No finite cutoff exists, and no resultant value is used as a theorem.

The useful structural observation from p-adic reconnaissance is that after removing the known structural factor `B delta^2` from the root equation, the common Newton clusters become much smaller. At primes ramified through theta^2=k, the remaining clusters are governed by (9), not by the spurious B-factor.

No all-k inference is made from those finite polygons.

## 4. Next proof route

Equation (12) lets every local branch of the cubic (9) be converted into an initial value for `delta B'/B`. The differentiated Laguerre equation then propagates that value to `B^(s)/B=(-1)^s/B`, exactly the mechanism that closed the hard v=0 and v=2 collision clusters.

The next target is therefore not a growing Sylvester determinant:

1. choose a valuation place above a prime divisor of k;
2. classify the finitely many branches of (9);
3. propagate each branch with the Laguerre derivative recurrence;
4. compare the resulting v(B) with the forced value (11).

If no single prime works uniformly, split square/nonsquare k rather than claim a universal 3-adic argument.

## Persistence decision

**FOLLOW THROUGH.** Start with an odd prime divisor of k, where `s=2k-2` is a unit and the theta=0 initial cubic (9) is particularly clean. Record all exceptional primes 2,3,5 instead of dividing their coefficients. The square-power exceptional arithmetic, if any, will be a separate branch rather than silently removed.
