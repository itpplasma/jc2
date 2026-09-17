# Predictions before the angular-residue bridge calculation

Date: 2026-09-16.
Branch checkpoint: descendants of `877c3d5cc8822cd13e72557437bfe57d7cf0b4d7`.
Status: predictions only; no H10 promotion.

Use the terminal chart

    x=A(t)+z*t^R, y=t^-H,
    P=h(z)t^(mD)+lower,
    Q=k(z)t^(nD)+lower,
    R-H=(m+n)D,
    D*(n h'k-m h k')=-H*kappa.

Choose integers `a,b` with `a*m+b*n=1`, put

    V=mP partial_P+nQ partial_Q,
    W=-bP partial_P+aQ partial_Q,

and define the ACTUAL rational source scalar

    g_raw=W(y)/y=(b P Q_x+a Q P_x)/(kappa*y).          (P1)

R12-04's algebraic logarithmic scalar is

    ghat=W(Yhat)/Yhat=g0(Z),
    g0(z)=(a h'k+b h k')/kappa.                         (P2)

## P1. Same terminal residue

Because at fixed y the chart has `partial_x=t^-R partial_z`, the leading
term of (P1) should have t-degree

    (m+n)D-R+H=0

and exact residue

    res(g_raw)=g0(z).                                    (P3)

Thus the unknown algebraic constant and a completely rational source function
have the same leading angular residue, although only the first is V-constant.

## P2. Descent to the actual source residue field

For the exact auxiliary deck quotient of R12-08, put `u=z+A_R` and let q be
the residue-cover degree.  The residue field of the ORIGINAL source field at
the terminal valuation is

    C(u^q).

Since g_raw belongs to the original field, (P3) should force

    g0(z) in C(u^q).                                      (P4)

Equivalently g0 is invariant under `u -> omega*u`, `omega^q=1`.
This is a genuine branch-sensitive descent statement, stronger than merely
knowing g0 in C(z).

## P3. Exact two-value factorization

Writing `c=H/D`, the Wronskian and Bezout relation should solve exactly to

    h'k=kappa*(m*g0-b*c),
    h k'=kappa*(n*g0+a*c),                               (P5)

and therefore, with

    chi=(m*n/c)*(g0+a*c/n),

    chi= m*h*k'/(c*kappa),
    1-chi= -n*k*h'/(c*kappa).                            (P6)

Hence every root of h maps to chi=0 and every root of k maps to chi=1.

## P4. This should reproduce, not improve, the cyclic quotient arithmetic

For q>1 the fixed point `u=0` of the residue deck action cannot be an
unramified point of psi=k^m/h^n, because a nonconstant invariant has local
degree divisible by q.  Therefore it is a root of h or k.  Squarefreeness
then gives the already-known alternatives

    q | n and q | (mE-1),
    or
    q | m and q | (nE-1),                               (P7)

up to the convention exchanging 0/infinity in psi.
The invariance of g0/chi is expected to encode the same character relation
`q | ((m+n)E-1)`, not a new universal contradiction.                      (P8)

## Decision rule

If P3--P8 hold, preserve (P4) as a useful exact bridge but do NOT claim scalar
globalization.  The gap is then precisely

    g0 in original residue field C(u^q)
      versus
    g0 notin invariant residue field C(psi).

The complete H10 marks would have to force the V-constant lift, not merely
produce another rational function with the same residue.
