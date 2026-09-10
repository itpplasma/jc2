# Exact Smith factors of the full-tail control

AUTHOR DERIVATION and exact replay; independent review pending. This control
is outside the admissible residual sector: beta=2, L=3>beta, and deg U3=5>3.
It is a genuine fixed-constant full-tail branch, not an original plane
Keller counterexample.

At U2=-2x^2, U3=x^5, U4=x^4 and X=x^3, differentiation of the three G rows
in ../../finite-order.md gives

    J = [[ 3x^7/4,       0,       3x^5/4],
         [-3x^10/16,  3x^7/4,       0   ],
         [ 3x^9/4,  -3x^10/16,   3x^7/4]].

The gcds of all minors of sizes 1,2,3, made monic, are respectively
x^5, x^12, x^25. Thus the Smith elementary divisors over C[x] are

    x^5, x^7, x^13.                                       (1)

The determinant is 27x^25/1024. The total module length is 25, while the
smallest annihilating power of x is x^13. In particular the largest Smith
exponent is below L(p+q)=15. A bound on the annihilator exponent does not
bound the total length by the same number.

## Independent derivative-ideal presentation

Put W=w^2-x^2 and

    Ahat=W^2+x^5 w,
    Bhat=W^3+(3/2)x^5 w W+(3/8)x^10.

Modulo Ahat_w, multiplication by Bhat_w on the ordered basis (1,w,w^2)
has matrix

    M = [[0,       -3x^10/4,      0     ],
         [0,        3x^7,       -3x^10/4],
         [3x^5,     0,           3x^7   ]].

Its determinantal divisors give the same Smith factors (1), independently
of the displayed tail differentiation. Moreover

    x^13 M^-1 = [[16x^2/3, 4x^5/3, x^8/3],
                 [-4x^3/3, 0,      0    ],
                 [-16/3,  -4x^3/3, 0    ]].

All these entries are polynomial, whereas x^12 M^-1 contains -16/(3x).
This directly verifies both annihilation by x^13 and its sharpness, with no
division by a nonunit disguised as a permissible row operation.

At x=0, Ahat_w=4w^3 and Bhat_w=6w^5. The derivative module has only one
point of support in that special fiber, w=0. All length 25 is concentrated
there. Splitting by distinct geometric support points cannot improve this
control: there are no distinct points to split. Its fiber dimension is
three, consistent with three nontrivial Smith factors.

## What exact original descent would additionally provide

For an actual admissible polynomial Keller pair use w=kappa+xy,
Ahat=x^(Lp)P and Bhat=x^(Lq)Q. In the original source chart one has

    Ahat_w -> x^(Lp-1)P_y,
    Bhat_w -> x^(Lq-1)Q_y.

The unit Jacobian gives (P_y,Q_y)=(1), with the explicit combination
P_x Q_y-Q_x P_y=c. Consequently, after extending the derivative ideal to
C[x,y] by w=kappa+xy, it contains

    c x^(Lq-1)
      =P_x Bhat_w-x^(L(q-p))Q_x Ahat_w.                    (2)

Thus this extended module is annihilated by x^(Lq-1), which is stronger
than x^(L(p+q)). But the substitution C[x,w]->C[x,y] is a blowup chart,
not a faithfully flat extension at x=0. One cannot contract (2) back with
the same exponent. The coefficients P_x,Q_x are polynomials in x,y; when
written in x,w they can have negative x powers. Clearing them recovers the
known log-Jacobian bound x^(L(p+q)), not the proposed stronger bound.

Precisely, define

    E_A=x Ahat_x+(w-kappa)Ahat_w-Lp Ahat,
    E_B=x Bhat_x+(w-kappa)Bhat_w-Lq Bhat.

Then P_x=x^(-Lp-1)E_A and Q_x=x^(-Lq-1)E_B. Multiplication of (2) by
x^(Lp+1) gives

    E_A Bhat_w-E_B Ahat_w=c x^(L(p+q)),

the already known identity. Original descent implies extra vanishing of
E_A,E_B in the ideal (x,w-kappa), but not divisibility by x in C[x,w].
Replacing that ideal-adic information by an x factor is the first
unsupported step in a putative improved Smith-exponent bound.

The exact full-tail control above does not satisfy the original descent
hypotheses, so it neither proves nor refutes the stronger bound Lq-1 for
actual admissible branches. A new contraction estimate incorporating all
marked descent jets would be needed. No such estimate is proved here.
