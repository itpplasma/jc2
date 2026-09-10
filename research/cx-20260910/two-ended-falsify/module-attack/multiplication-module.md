# A bounded annihilator for the actual tail Jacobian module

AUTHOR PROOF; independent review pending. All permitted Magnus parameters
are retained. This is a necessary module constraint, not JC2 exclusion.

Let B=C[x], h=n-1, a=Lp, b=Lq, kappa the constant marking, and write
A=Ahat(x,w), Bp=Bhat(x,w) to avoid confusing the second polynomial with
the coefficient ring. Let M=(partial G_l/partial U_j) on the full branch.
Put f=A_w/n, a monic polynomial of degree h, and

    E=C[x,w]/(f).

## Exact equivalence to multiplication

Use the descending basis w^(h-1),...,1 of E. Let C be multiplication by
Bp_w in this basis. Let R send a polynomial remainder r of degree<h
to the coefficients of w^-1,...,w^-h in r/A_w.
Expansion of 1/A_w at infinity shows that R is triangular with all
diagonal entries 1/n. Its entries and inverse entries lie in C[x].
In particular R is unimodular.

The scaled formal series has all lower Magnus coefficients nu_i*X^(i/beta).
At fixed X its derivative with respect to U_j is the ordinary tail
derivative for these coefficients. The original negative-coefficient
identity, with the vanished early tails, therefore gives

    M_(l,j)=[w^-l](Bp_w/A_w)*w^(n-j),
    M=R C.                                                 (1)

Indeed division of Bp_w*w^(n-j) by A_w changes this Laurent expression
only by a polynomial, invisible to the negative coefficients. No lower
Magnus coefficient has been removed. The first n-3 vanished tails are
already enough for (1).

Consequently coker M is isomorphic over C[x] to coker C, with exactly
the same Smith exponents. This equivalence is over the polynomial ring,
not just its fraction field.

## The logarithmic Jacobian gives a matrix factorization

Original descent reads

    A=x^a P(x,(w-kappa)/x),
    Bp=x^b Q(x,(w-kappa)/x).

For constant nonzero original Jacobian c, direct differentiation gives

    V Bp_w - W A_w=c*x^(a+b),
    V=x A_x-a A,  W=x Bp_x-b Bp.                           (2)

Modulo f, (2) yields an identity of multiplication matrices

    C_V C=c*x^H I_h,       H=a+b=L(p+q).                   (3)

Both matrices have polynomial entries. Thus

    x^H coker M=0.

If the Smith exponents at zero are lambda_1,...,lambda_h, every one
satisfies 0<=lambda_i<=H, and

    N=sum lambda_i <= hH.                                 (4)

Since Delta=gamma*x^N, all invariant factors are powers of x up to units.
In fact the Smith exponents of C_V are the complementary multiset
H-lambda_i. The equality of total determinant valuations is

    v_x(det C_V)=hH-N.                                    (5)

This uses the full logarithmic Jacobian, so it is unavailable for the
arbitrary marked-jet polynomial controls which fail the full equations.

## A rank refinement from the actual zero fiber

Suppose the zero fiber has the proved common-power form with A0=A(0,w)
of degree n. Let r0 be the number of distinct roots of A0. Since a>0,

    V(0,w)=-a A0(w).

The kernel dimension of multiplication by A0 on C[w]/(A0') is
deg gcd(A0,A0')=n-r0. Therefore at least n-r0 Smith exponents of C_V
are positive, giving

    N <= hH-(n-r0).                                       (6)

Equivalently, at least n-r0 Smith exponents of M are at most H-1.
If A0=D^u, with deg D=g, this gives the weaker but convenient bound
N<=hH-(n-g). This conclusion does not assume D squarefree.

At this same fiber, the stronger derivative divisibility A0'|Bp0'
gives C(0)=0, hence all lambda_i>=1. This is compatible with (6)
and does not itself force an impossible interval.

## Consequence and limitation for the extra trace-dual term

Combining (6) with the independently proved accounting identity gives

    e <= hH-(n-r0)-(L-1)-2d.

This may be combined with the existing degree bound N<=h(m-1) by
taking the smaller upper bound. The new bound improves that elementary
upper bound only in parameter ranges where its numerical value is smaller.
It is not a universal exclusion and no contradiction is claimed.

The stronger content is the componentwise Smith constraint and matrix
factorization (3), which disallow arbitrary thickening of the displayed
equations at fixed H while retaining the exact original Jacobian identity.
They do not make e intrinsic to the selected order.

No identification of coker M with O/(Delta O^vee) is proved or used.
The latter is an R=C[X] quotient, and x need not belong to O. It would
be invalid to transfer the annihilator x^H directly to that quotient
merely from equality of their determinant-related lengths.

Original polynomial descent supplies detailed coefficient divisibilities
in (2), but does not justify dividing V globally by x: its specialization
is -a A0, which is generally nonzero even modulo A0'. Any further
uniform improvement of H needs another argument. The marked-row value
V(x,kappa)=x^(a+1)P_x(x,0) is a pointwise divisibility in w, not a
divisibility of the whole multiplication matrix.

No external proof prose or implementation is used in this direct
coefficient/module calculation. No target-normalization or inverse-sheet
claim is made.
