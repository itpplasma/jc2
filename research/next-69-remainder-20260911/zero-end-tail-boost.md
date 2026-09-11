# Tail-enhanced zero-end divisibility

11 September 2026. AUTHOR PROOF conditional on the signed-strip descent packet
and the corrected beta=9 first-five reduction; independent review pending.
This strengthens `zero-end-divisibility.md` using an actual tail equation.

## 1. Inputs

At p=6,beta=9,s=7 let

    Delta=beta-alpha,
    E=A0 L+B0 Pi+C0 N+D0,                               (1)

where A0,B0,C0,D0 are coefficient-field constants coming from the valid
first-five quadratic relation. The corrected top-remainder theorem gives

    B0!=0,        C0=1/(6 eta)!=0.                       (2)

Use the signed-strip hatted objects

    Lhat =x^(5Delta) L(z,w/z^Delta),
    Ehat =x^(6Delta) E(z,w/z^Delta),
    Pihat=x^(9Delta) Pi(z,w/z^Delta),
    Nhat =x^(13Delta)N(z,w/z^Delta),
    Qhat =x^(17Delta)Q(z,w/z^Delta).                     (3)

The exact x=0 sixth-power argument already proves

    x | Lhat,
    x | Ehat,
    x^2 | Pihat.                                         (4)

All hatted objects are polynomials in C[x,w].

## 2. Hatted first-five relation

Multiply (1) by x^(6Delta). Using (3),

    Ehat=A0 x^Delta Lhat
         +B0 x^(-3Delta) Pihat
         +C0 x^(-7Delta) Nhat
         +D0 x^(6Delta).                                 (5)

Multiplying by x^(7Delta) removes every negative exponent:

    x^(7Delta)Ehat
      =A0 x^(8Delta)Lhat
       +B0 x^(4Delta)Pihat
       +C0 Nhat
       +D0 x^(13Delta).                                  (6)

Because C0 is a nonzero complex scalar, (6) is an exact divisibility relation
for Nhat.

## 3. Improved N,Q,R3 divisibility

From (4), the four terms in (6) other than C0 Nhat are divisible respectively
by

    x^(7Delta+1),
    x^(8Delta+1),
    x^(4Delta+2),
    x^(13Delta).                                         (7)

For every integer Delta>=1 the minimum exponent is

    4Delta+2.                                            (8)

Therefore

    x^(4Delta+2) | Nhat.                                 (9)

The quotient definition

    Q=[L N/D]_+

is monic polynomial division over C[x]. Since Dhat is monic and the numerator
Lhat*Nhat is divisible by x^(4Delta+3), C[x]-linearity of Euclidean division
gives

    x^(4Delta+3) | Qhat.                                 (10)

Finally

    R3hat=Lhat*Nhat-Dhat*Qhat

has both terms divisible by x^(4Delta+3), so

    x^(4Delta+3) | R3hat.                                (11)

This is stronger than the purely endpoint-composition bound x^4|R3hat.

## 4. Improved Laurent support of r0

The w^0 coefficient of R3hat is

    x^(18Delta) r0(x).

Equation (11) yields

    ord_x r0 >= -18Delta+(4Delta+3)
               = -14Delta+3.                            (12)

The previously proved upper support remains

    exponent_x(r0) <=18alpha.                            (13)

Hence

    supp_x(r0) subset [-14Delta+3, 18alpha].             (14)

For example, at (alpha,beta)=(5,9), Delta=4, the possible lower exponent moves
from -68 after the bare endpoint argument to -53 after using the first-five
tail relation.

## 5. Interpretation

The improvement (12) is a genuine interaction of original polynomial descent
and the scalar-tail equations. Euclidean division alone gives neither the
x^(4Delta+2) factor in Nhat nor the resulting R3 bound.

The next useful zero-end question is whether the remaining terms in (6),
together with the marked leading polynomial

    G(w)=(w-kappa)^(3Delta) J(w)^3

forced by the small t-remainder, make the inequality (9) strict. Any additional
strict x-adic gain propagates immediately to Qhat and R3hat and removes another
block of negative Laurent coefficients of r0.

No such further gain or terminal contradiction is claimed here.
