# Y2 conormal recurrence replay

20 September 2026. This is a bounded exact replay of the finite conormal
repair packet, not a global Keller construction. The controller base is
main@4f118bfa2c47d15bad87d3893b56ce3afce0abd5.

## Claim and source

Use the reviewed source generators

    H=y^2-x^3-2x,  K=xH-1,  L=xK^2,  U=yK^3,
    V=yHK,  W=yH^2

and the surface relation

    W^2=H((1+K)^3+2(1+K)H^2+H^4),  WV=K((1+K)^3+2(1+K)H^2+H^4).

In the formal boundary chart with coordinates W,V, solve
K=VH/W and the first finite jet of H from the displayed relation. The
candidate correction uses

    P0=H+V + RP,       Q0=H^2/4+WH^2(28+27H^2) + RQ,

where

    RP=L-V^2+H(K+2L^2-U),
    RQ=-U+V^3-3HLU.

Add the displayed finite corrections

    dP=2V^3W+(V^3-11V^4)W^2
       +(66V^5-6V^4-V)W^3
       +(-438V^6+39V^5+8V^2)W^4,

    dQ=-3V^4W+18V^5W^2-115V^6W^3
       +(792V^7-2V^3)W^4
       +(1280/43)HW^3-(2484/43)W^5
       -(9/10)VW^5-V^4(5757V^4-28)W^5.

## Exact replay

The checker recursively solves the chart relation through W^7 and computes

    D=(dP/dW)(dQ/dV)-(dP/dV)(dQ/dW).

The corrected rows are exactly

    [W^0]D=[W^1]D=[W^2]D=0,
    [W^3]D=-1,
    [W^4]D=12V.

Thus the finite correction reproduces the claimed conormal recurrence through
the first repaired rows. It also verifies that every correction is an element
of the displayed source-generator algebra, that the uncorrected source-plane
control has H^2 dividing its original Jacobian, and that the recurrence is a
formal chart calculation rather than an assertion that the original-plane
Jacobian is one.

On the central normalization

    x=z^(-2), y=z^(-3)+z, H=z^2, K=0, W=z+z^5, V=0,

the correction has dP=0 and its dQ contribution has zero action and zero
tangent determinant modulo a^4+1. Therefore the two conductor-node values
and tangent tests remain unchanged. Since dP and dQ vanish modulo H on the
disjoint curve CH, the stated congruence modulo H is also preserved.

## Evidence boundary

This is an exact finite formal recurrence and conductor-control replay. It
does not prove convergence or polynomial completion of the recurrence, does
not produce P,Q in the source algebra with J(P,Q)=1, and does not exclude a
genuine Keller pair with nonconstant boundary image.

The first unsupported implication remains:

    compatible finite conormal recurrences
        -> an impossible exact polynomial pair in S,

or, equivalently, a source-global obstruction beyond every finite W-jet. The
localized/formal controls therefore remain negative controls against finite
jet arguments, not JC2 counterexamples.
