# Exact onset of R3 in the shallow degree-five endpoint branch

11 September 2026. AUTHOR PROOF under the corrected beta=9 first-five system
and the zero-end dichotomies already recorded in this directory. Independent
review pending. This is an endpoint-state reduction, not a full sector
exclusion or unrestricted JC2 proof.

## 1. Shallow degree-five hypotheses

Keep p=6,beta=9 and Delta=beta-alpha. Let

    a=ord_x Lhat,
    Lhat=x^a U(w)+O(x^(a+1)),

and assume the genuinely shallow degree-five branch

    deg U=5,
    a<ceil((3Delta+1)/2).                                (1)

The root-correction theorem then gives

    b:=ord_x Pihat=2a,
    deg Pi_b=1,                                          (2)

where Pi_b is the first nonzero x-slice of Pihat.

The zero-end quotient dichotomy gives exactly

    ord_x Nhat=b+4Delta=2a+4Delta,                        (3)

and

    C0 N_(2a+4Delta)=-B0 Pi_b,                           (4)

with B0,C0 nonzero. Therefore N_(2a+4Delta) is nonzero and linear in w.

## 2. The first possible Q quotient vanishes

Consider

    Qhat=[Lhat Nhat/Dhat]_+,
    R3hat=Lhat Nhat-Dhat Qhat.

The first nonzero x-slice of the numerator Lhat*Nhat occurs at

    r=3a+4Delta                                           (5)

and equals

    U(w) N_(2a+4Delta)(w).                               (6)

Its w-degree is

    5+1=6<9=deg_w Dhat(0,w).                             (7)

Since Dhat is monic of w-degree nine, the polynomial quotient of the slice
(6) by its x=0 divisor H=Dhat(0,w) is zero. No lower x-slice of the numerator
exists. Hence

    ord_x Qhat > 3a+4Delta,                              (8)

while

    R3hat_(3a+4Delta)=U N_(2a+4Delta) !=0.               (9)

Thus

    **ord_x R3hat=3a+4Delta**,                           (10)

and its first slice has w-degree exactly six.

This is stronger than the general divisibility
x^(4Delta+3)|R3hat whenever a>1.

## 3. Consequences for the remaining invariant scalar r0

At p=6,beta=9,

    R3hat=x^(18Delta)R3(z,w/z^Delta),

so its w^0 coefficient is

    x^(18Delta) r0(x).                                   (11)

Equation (10) implies the support bound

    ord_x r0 >= 3a-14Delta                               (12)

in every shallow degree-five branch. This may be stronger than the generic
first-five bound

    ord_x r0 >= -14Delta+3.

For example, in the sharp Delta=7,a=4 case,

    ord_x R3hat=40,
    ord_x r0>=-86,                                       (13)

improving the previous lower bound -95.

## 4. The Delta=7,a=4 one-scalar slice

The first-remainder-shape theorem gives in this case

    Rhat_4=c (w-kappa)^14,       c!=0.                   (14)

Write u=w-kappa and

    H=Dhat(0,w)=u^7 J(u),
    J(u)=u^2+A u+B                                      (15)

with J monic. Polynomial division gives

    U=c quo_u(u^7,J),                                    (16)

which has degree five. A direct monic division identity then gives

    quo_u(U^2,H)=c^2(u-3A).                              (17)

Therefore

    Pi_8=(3/8)c^2(u-3A).                                 (18)

Since H is depressed as a polynomial in w, its w^8 coefficient vanishes. From
H=u^9+A u^8+B u^7 and u=w-kappa,

    A=9kappa.                                            (19)

Hence the first quotient slice is explicitly

    Pi_8=(3/8)c^2(w-28kappa).                            (20)

Equation (4) then fixes the first Nhat slice at x^36 to be the same linear
polynomial up to the nonzero constant -B0/C0.

The first R3hat slice occurs at x^40 and is their product with U, as in (9).
Thus the entire leading shallow endpoint state at Delta=7,a=4 is controlled by
one scalar c together with the marked quadratic factor J (equivalently kappa
and its constant coefficient).

## 5. Verification of the division identity

For completeness, if J=u^2+A u+B and U0=quo(u^7,J), then ordinary long
division gives

    quo(U0^2, u^7 J)=u-3A.                               (21)

This is a polynomial identity in A,B; it can be checked by multiplying the
right side by u^7J and observing that the remainder has u-degree below nine.
No root factorization or genericity assumption is used. Multiplying U0 by c
produces (17).

## 6. Next target

The Delta=7,a=4 branch is now finite-dimensional at its leading endpoint:

    R_4=c u^14,
    Pi_8=(3/8)c^2(u-3A),
    N_36=-(B0/C0)Pi_8,
    R3_40=U N_36.

The universal endpoint-mode theorem also says that the order-four B correction
is composition-tangent because 7 does not divide 4. The next useful calculation
is to insert these explicit slices into the first non-tangent order, r=7, and
compare the resulting H^8 mode with the fixed Magnus coefficient and original
descent. No such contradiction is asserted here.