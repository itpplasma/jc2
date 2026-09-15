# R9-07 results of the bounded gcd-two origin-jet probe

Status: EXACT symbolic low-jet computation plus AUTHOR interpretation. It proves only the displayed polynomial identities; it is not a uniform sector decision.

Checker: `check_r9_07_gcd2_origin_jet.py`.

## Setup

Use the parity coordinates

    q=m+r1*y^3+r2*y^5+r3*y^7+...,

    A=-m^2/4 + m*beta*y + eta*y^2
      +m*s1*y^3+p2*y^4+m*s2*y^5+p3*y^6
      +m*s3*y^7+p4*y^8+...,

with

    b=m*beta,
    mu1=-m*eta/3,
    mu0=b*eta/3.                                           (1)

The checker expands the ORIGINAL corrected square; no parity-pencil formula is assumed.

## Exact rows

The coefficients through `y^3` vanish identically. The next six rows are

    [y^4]E = -6*beta*m^2*s1 -2*eta^2 +m^2*p2,             (2)

    [y^5]E = -2m(5*beta*p2+eta*r1+4*eta*s1-m^2*s2),       (3)

    [y^6]E = -(56*beta*m^2*s2+48*eta*p2-12*m^2*p3
                -3*m^2*r1^2+12*m^2*r1*s1
                +24*m^2*s1^2)/4,                          (4)

    [y^7]E = -m(36*beta*p3+3*beta*r1^2+4*eta*r2
                 +32*eta*s2-8*m^2*s3+6*p2*r1
                 +32*p2*s1)/2,                            (5)

    [y^8]E = -(44*beta*m^2*s3+40*eta*p3+6*eta*r1^2
                -10*m^2*p4-3*m^2*r1*r2+6*m^2*r1*s2
                +6*m^2*r2*s1+40*m^2*s1*s2+20*p2^2)/2,    (6)

    [y^9]E = -m(104*beta*p4+12*beta*r1*r2+8*eta*r3
                 +96*eta*s3+12*p2*r2+96*p2*s2
                 +12*p3*r1+96*p3*s1-3*r1^3
                 +12*r1^2*s1)/4.                          (7)

These are identities in the free parity jet variables, not finite-degree specializations.

## Actual-source specialization

The source equation `eta=-3m beta` turns (2) into

    p2 = 6 beta s1 +18 beta^2.                             (8)

This is genuinely `m`-free, as required by the parity grading: `p2,beta,s1` are all coordinates in the even-drop reconstruction.

The next row becomes

    5 beta p2 -3m beta r1 -12m beta s1 -m^2 s2 =0.         (9)

Thus the fixed source DOES NOT produce an immediate unit residual. It begins a coupled relation in the source parameter `m` and the even-drop coordinates.

## Prediction audit

Prediction 1 — PASS: the marked rows through `y^3` vanish identically.

Prediction 2 — FAIL: the first nontrivial rows do not successively determine one new coefficient in a simple triangular chain independent of the next parity layer. Already (2) couples `s1` and `p2`; (3) then couples `p2,r1,s1,s2` and powers of `m`.

Prediction 3 — PASS: the generic parity rows have exactly the expected `m` parity. Even rows are even in `m`; odd rows have one overall factor `m`, before the nonhomogeneous actual-source equation is imposed.

Prediction 4 — PASS: no contradiction appears in this low jet; the outcome is a recurrence/relation system.

Prediction 5 — PARTIAL: there are nonzero scalar pivots, but no pivot alone eliminates the actual-source sector. No finite result is extrapolated.

## Consequence for strategy

The fixed-source section (previous checkpoint) is still valuable, but a low-origin triangular proof is not available in this gcd-two sector. Equations (8)-(9) should instead be combined with the HIGH reconstruction: `beta,s1,s2,p2,...` are not independent free jets there; they are weighted polynomials in the half-drop variables. Treating them as free would solve a relaxed ODE and violate the evidence contract.

A useful exact elimination is obtained by substituting (8) into (9):

    30 beta^2 s1 +90 beta^3
      -3m beta r1 -12m beta s1 -m^2 s2 =0.                (10)

No division by `beta` is needed in (10), although `beta!=0` on the source open.

## PERSISTENCE DECISION

PIVOT FROM PURE LOW-JET RECURRENCE TO THE HIGH-RECONSTRUCTION RELATION MODULE. Reason: the bounded exact probe shows no local unit obstruction and exposes precisely where relaxed jets would create false freedom. Next executable step: express the source equations (8),(10) and the parameter-free pencil identities `F1,F2` in actual half-drop coordinates, first checking whether the one-active-half-drop and boundary strata give a uniform nonzero coefficient; retain every rank-drop fibre.
