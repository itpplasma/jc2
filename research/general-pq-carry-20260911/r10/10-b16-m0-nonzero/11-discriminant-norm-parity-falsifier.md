# R10-10: discriminant-norm parity collapses to an explicit square

Decision: PIVOT. This file falsifies the hoped-for standalone parity obstruction in note 10; it does not weaken the source theorem.
Status: AUTHOR PROOF of the exact square-root identity below.

Retain note 07 notation

    Delta=L^2+6yD',
    U=8yA'-12A+L,
    U^2-Delta=-8A(3B+2yB'),                               (1)

and the selected quartic algebra

    T_H=S[z]/(H),
    y=P(z),
    q=2xi C(z),

with `xi,z,C,P` units in `T_H`. Note 07 gives

    Delta(P)=4xi^4 C^2 J          in T_H,                  (2)

where

    J=S0^2+(12/xi)z C R'.                                 (3)

## The explicit square root

Since `A(P)=0` in `T_H`, (1) gives

    U(P)^2=Delta(P).                                      (4)

Combining (2)--(4) and using the unit `2xi^2 C` gives the literal identity

    J = [ U(P)/(2xi^2 C) ]^2            in T_H.           (5)

Thus the local square condition from the differential discriminant does not
merely imply that the norm of `J` is a square: it supplies an explicit square
root inside the complete, possibly nonreduced selected-factor algebra.
No discriminant, `H'`, `R'`, `Res(H,K)`, or root-separation hypothesis has
been inverted.

Taking the finite-algebra norm gives

    Nm_H(J)
      = [ Nm_H(U(P)) /
          ((2xi^2)^(2d) Nm_H(C)) ]^2.                     (6)

The denominator is a unit.  Indeed `C` is a unit modulo `H`: if `C=0`, then
`P=zC=0`, contradicting the already proved `Res(H,P)!=0`.

Equation (6) is valid scheme-theoretically and includes discriminant-zero and
repeated-root fibres.

## Prediction audit

Prediction 1 of note 10: PASS -- the `R'` term is exactly the fixed-point
multiplier defect already derived in note 07.

Prediction 2, in the form needed for a parity contradiction: FAILS AS A
MECHANISM.  Before any resultant factorization is attempted, (5) already
explains the square norm.  An odd discriminant/resultant valuation cannot be
asserted merely from (3), because the complete equation supplies the square
root that would force all such valuations to cancel in any correct global
formula.

Prediction 3 therefore triggers: do not continue a standalone
`Disc(H)`/`Res(H,K)` parity attack.  Such resultants may still be useful if an
independent formula for `Nm_H(U(P))` is obtained, but local squareness itself
contains no contradiction.

## Stronger information retained for the next route

The useful content is not lost.  Equation (5) is equivalently

    U(P) = 2xi^2 C * W_H                                 (7)

for the explicit element `W_H=U(P)/(2xi^2 C)` of `T_H`, and

    W_H^2=S0^2+(12/xi)z C H'K            mod H.           (8)

The next attack must use the **linear choice of square root** in (7), not
only its square.  Two viable consumers are:

1. the selected fixed-index/residue sum, where the sign/linear value of
   `U(P)` enters; or
2. a second exact divisibility relation on the `q=0` algebra, which can be
   paired with the quartic factor split without taking a norm of a square.

PERSISTENCE DECISION: PIVOT to the q-root differential factor / selected
residue route.  The discriminant-norm parity route is blacklisted unless a
new independent formula for `Nm_H(U(P))` is proved.
