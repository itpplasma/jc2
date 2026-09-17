# Fixed depths (4,6) permit arbitrary-genus exact endpoint data

Date: 2026-09-16. Status: AUTHOR-PROOF / NEGATIVE-CONTROL; independent review pending.
This is a falsifier to an endpoint-only genus-zero argument, NOT a bracket-one pair and NOT a falsifier to JD on B_2.

## Construction and exact certificate

For every integer n>=2 set

    L=w^n(w-1),
    c=(n+1)^(n+1)/n^n,
    H=c+1/L,
    A=2H/H',
    R=A^2/H.

All three of L,A,R are polynomials, although H is rational. Explicitly, with ell=(n+1)w-n,

    A=-2w(w-1)(cL+1)/ell,
    R=4w^(n+2)(w-1)^3(cL+1)/ell^2.                    (1)

The polynomial cL+1 has an EXACT double root at alpha=n/(n+1). Its derivative is c*w^(n-1)*ell, and it has no root at w=0 or w=1. Every other root is simple. Thus

    E=(cL+1)/ell^2

is a polynomial of degree n-1, square-free, with E(0)E(1)E(alpha)!=0. This proves the polynomial claims in (1), deg A=n+2 and deg R=2n+4.

Since R=A^2/H and A=2H/H', direct logarithmic differentiation proves

    2R A'-R'A=2R.                                      (2)

For zeta^2=R, equation (2) is exactly

    d(A/zeta)=dw/zeta.                                 (3)

It is the required exact algebraic differential from note 01, with common bottom gcd g=2.

## Arbitrarily large genus, calculated on the normalized root curve

Up to a nonzero constant and a square, R equals

    w^(n mod 2) (w-1) E(w).

This square-free polynomial has n+(n mod 2) distinct roots, an even number. The normalized projective double cover with function field C(w,zeta), zeta^2=R, is branched exactly at those finite roots, and not at infinity. Riemann-Hurwitz therefore gives

    genus = [n+(n mod 2)-2]/2 = floor((n-1)/2).          (4)

Consequently (3) holds on curves of arbitrarily large genus. An exact MEROMORPHIC differential is not a nonzero holomorphic exact differential; there is no contradiction with the latter being impossible on a projective curve. The poles here are essential.

The first positive-genus example, n=3, is

    A=-2w(w-1)(4w-3)(16w^2+8w+3)/27,
    R=4w^5(w-1)^3(16w^2+8w+3)/27.

The square-free part has four distinct roots, so the normalized root curve has genus one. Both marked points 0 and 1 occur in R.

## Fixed negative depths and exact scope

For every n above the endpoint terms

    F_{-4}=q^{-4}R^2,
    G_{-6}=q^{-6}R^3

are regular elements of B_2. Their coefficient valuations at both w=0 and w=1 exceed the required T^2 and T^3 divisibilities. They satisfy the negative common-power equation and the full first forced exact-differential certificate (2).

Their mutual bracket is ZERO. They are endpoint data only. No positive rows or intervening rows completing the bracket to one have been supplied. In particular their existence does not contradict note 01's no-mate theorem for one-sided actual coordinates.

Thus even at the first surviving composite depths (4,6), regularity at both marked roots plus the first forced differential does not imply genus zero or bound the genus. A universal proof must use additional coupled coefficients of the same global pair, not a genus conclusion from these endpoint data alone.

## Exact remaining coefficient problem

For the actual top-weight (2,3) stratum, retain the complete top prefix and marked polynomial from one-shot Pluecker/Newton notes 03-04, not only the leading powers. Write every Laurent coefficient of F,G as f_i(w),g_j(w), with their original T^ceil(-i/2) and T^ceil(-j/2) divisibilities at negative indices. The simultaneous remaining equations are literally

    sum_{i+j=k-1} [ i f_i g_j' - j f_i' g_j ]
          = kappa if k=0, and 0 otherwise,              (5)

for EVERY weight k in the finite support of that SAME pair. The positive-end relations constrain R_+(w), A_+(w), C(w); equations (2)-(3) constrain the bottom root polynomial R_-(w). No identity in this packet identifies R_+ with R_- or solves (5). Such an identification would require proof.

The unrestricted JD problem also includes arbitrary actual positive weights (b,d), not just (2,3), and arbitrary composite bottom depths. Dividing weights by their gcd is not a legal polynomial reduction.

## Executed evidence

verify_weighted_jung.py directly checks (1)-(2), polynomial degrees, square-freeness, marked-root exclusions, literal B_2 membership and the branch count for n=2,...,9, alongside the independent ambient Poisson and descent checks. The written construction proves all n; the finite regressions are supplementary.

Verdict: positive-end JD OPEN; arbitrary-source JC2 OPEN.
