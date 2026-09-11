# Zero-end top-coefficient valuation ladder

11 September 2026. AUTHOR PROOF under the corrected beta=9 first-five system,
the signed-strip polynomial descent theorem, and the already proved divisibility

    x^(4Delta+2) | Nhat,
    x^(4Delta+3) | Qhat.

Independent review pending. This is a coefficient-filtration lemma, not a
sector exclusion or unrestricted JC2 proof.

## 1. Top coefficients of the quotient chain

Keep p=6,beta=9,s=7. Write

    Dhat=w^9+d7(x)w^7+...,
    Lhat=l7(x)w^7+l6(x)w^6+... .                         (1)

There is no w^8 term in Dhat. Indeed the normalized A is depressed and
A=D^6+R with deg_t R=16<53, so the t^53 coefficient of A is six times the
t^8 coefficient of D and must vanish; the hatted rescaling preserves that
zero coefficient.

Define

    Pihat=(3/8)[Lhat^2/Dhat]_+,
    Nhat =[Lhat Pihat/Dhat]_+,
    Qhat =[Lhat Nhat/Dhat]_+.                            (2)

Monic long division at the highest w-degrees gives exactly

    [w^5]Pihat=(3/8)l7^2,
    [w^4]Pihat=(3/4)l7 l6,                               (3)

    [w^3]Nhat=(3/8)l7^3,
    [w^2]Nhat=(9/8)l7^2 l6,                              (4)

    [w^1]Qhat=(3/8)l7^4,
    [w^0]Qhat=(3/2)l7^3 l6.                              (5)

No lower coefficient of Dhat can enter these displayed terms: the only
possible obstruction would be its w^8 coefficient, which is zero.

## 2. Direct valuation consequences

Let v(f)=ord_x f, with v(0)=infinity. Since

    x^(4Delta+2)|Nhat,

(4) implies

    3v(l7)>=4Delta+2,                                    (6)
    2v(l7)+v(l6)>=4Delta+2.                              (7)

Likewise x^(4Delta+3)|Qhat and (5) imply

    4v(l7)>=4Delta+3,                                    (8)
    3v(l7)+v(l6)>=4Delta+3.                              (9)

In particular

    v(l7)>=ceil((4Delta+2)/3).                           (10)

The Q bound alone would give v(l7)>=Delta+1; (10) is at least as strong and is
strictly stronger for Delta>=2.

## 3. A stronger bound from the hatted first-five relation

The exact hatted relation is

    x^(7Delta)Ehat
      =A0 x^(8Delta)Lhat
       +B0 x^(4Delta)Pihat
       +C0 Nhat
       +D0 x^(13Delta),                                  (11)

with B0,C0 nonzero. Let q be any common lower divisibility of Lhat,Ehat; the
marked-multiplicity theorem gives the explicit q(Delta) table below.

Take the coefficient of w^5 in (11). Nhat has w-degree at most three and the
D0 term has no w dependence. Hence

    B0 x^(4Delta)[w^5]Pihat

is divisible by x^(7Delta+q). Therefore, by (3),

    2v(l7)>=3Delta+q.                                    (12)

Thus

    v(l7)>=ceil((3Delta+q)/2).                           (13)

The w^4 coefficient similarly gives

    v(l7)+v(l6)>=3Delta+q.                               (14)

These statements use no cancellation premise: the other two possible w^5 or
w^4 terms in (11) already carry the stated higher x powers.

## 4. Numerical beta=9 endpoint bounds

For the admissible coprime beta=9 slopes, the earlier remainder-slice theorem
gives

    Delta : 1  2  4  5  7  8
    q     : 1  1  2  3  4  4.

Equation (13) yields

    Delta :       1  2  4  5  7  8
    ord_x l7 >=   2  4  7  9 13 14.                     (15)

Thus the global w^7 coefficient of Lhat is pushed very deep into the x-adic
filtration in every steep endpoint case. In particular for Delta=7,8 it cannot
participate in any of the shallow first slices described by the current
root-correction dichotomy.

Equation (14) gives the companion relation

    ord_x l6 >= 3Delta+q-ord_x l7                        (16)

whenever l7 is nonzero; it is most informative when l7 occurs at or near its
minimal allowed order. If l7 vanishes identically, the global w-degree of Lhat
is already at most six.

## 5. Interpretation and next step

The quotient chain does not merely constrain the first visible x-slice. Its
highest w-coefficients form the pure-power ladder

    l7^2, l7^3, l7^4,

and the first-five tail relation propagates endpoint x-divisibility directly
back to the approximate-root correction itself.

The next coefficient layer is finite: equations (7),(9),(14) constrain l6,
while the marked first-remainder theorem constrains the entire first x-slice.
A useful continuation is to combine these conditions with the universal
endpoint-mode equation. No claim that all shallow slices are impossible is made
here.