# Canonical-carry countercontrol for endpoint square defects

12 September 2026. PROVED-HERE scoped exact refutation of a false algebraic
bridge. Original unrestricted JC2 remains OPEN.

This note kills the claimed identification between naive square-convolution
relations on canonical `D`-adic digits and the actual Euclidean square
remainder. The failure is caused by quotient carries when products of digit
polynomials have `t`-degree at least `beta`.

## 1. Exact endpoint family

Fix `beta>=2`, put `p=6,q=9`, and work in `C[w]` with

    D=w^beta,
    U=u*w^(beta-1),
    V=0,
    G=D^3+U*D,                                      (1)

where `u` is nonzero. Then `deg U<beta`, `D` is the monic approximate
third root of `G`, and

    A_0=G^2,
    B_0=G^3.                                          (2)

Thus this is an exact proper-power endpoint with an actual polynomial square
root `G`.

The canonical sixth-root digits of `A_0` are obtained by dividing every
coefficient back into degree `<beta`. Since

    U^2=D*(u^2*w^(beta-2)),                              (3)

the exact digit expansion is

    A_0=D^6+2U*D^4+(u^2*w^(beta-2))*D^3.               (4)

In particular, with the canonical digit names `C_4,...,C_0`,

    C_4=2U,
    C_3=u^2*w^(beta-2),
    C_2=C_1=C_0=0.                                    (5)

## 2. Naive square-convolution defects do not vanish

The claimed p=6 endpoint relations were

    Psi_2=4C_2-C_4^2,
    Psi_1=2C_1-C_4*C_3,
    Psi_0=4C_0-C_3^2.                                  (6)

Substitution of (5) gives the exact nonzero values

    Psi_2=-4u^2*w^(2beta-2),
    Psi_1=-2u^3*w^(2beta-3),
    Psi_0=-u^4*w^(2beta-4).                             (7)

All three defects are nonzero although `A_0=G^2` exactly. Therefore the
implication

    endpoint polynomial square
      => naive canonical-digit square-convolution relations

is false for every `beta>=2`.

## 3. First failed inference and faithful repair

The invalid step treats `D` as an independent coefficient indeterminate when
comparing powers in

    A=D^6+C_4D^4+C_3D^3+C_2D^2+C_1D+C_0.

Here the coefficients lie in `C[t]_<beta`, not in a coefficient field for an
independent variable `D`. Products must be reduced by

    UV=D Q_D(U,V)+R_D(U,V),
    deg_t R_D(U,V)<beta.                               (8)

The missing term in (3) is precisely the carry `Q_D(U,U)`. It moves into the
next digit and breaks the naive relations without affecting the actual square
identity.

The faithful endpoint statement is weaker but exact: the canonical endpoint
digits are produced from the `d-1` gcd-root digits by a finite carry circuit
using `Q_D` and `R_D`. They are not given by ordinary convolution in the
canonical digit coordinates.

The actual square-core remainder `N` in a t-polynomial decomposition

    A=H^2+N,    deg_t N<deg_t H,

is a separate valid object. This countercontrol does not refute its
two-ended support theorem; it refutes only its identification with the naive
canonical-digit defect generators.

Exact replay:
`check_canonical_carry_square_defect_countercontrol.py`.
