# Full scalar/remainder closure at beta5 a=15

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The pre-scalar tangent-resonance theorem leaves one mode
`Z=lambda*x*H`, where `Z=NQ-6HR`.  At the scalar/remainder order, the exact
transport identity converts the nonzero Jacobian into a divisibility condition
which is impossible for the beta5 odd saturated factor degrees.  This closes
the primitive lambda=0 beta5 `a=15,rho=5` branch.

## 1. Normalized a=15 equations

Use the beta5 scales

    Hhat=H,
    Nhat=x^5 N,
    Qhat=x^10 Q,
    Rhat=x^15 R.                                      (1)

The exact square equation and normalized bracket are

    N^2=H Q+x^5 R,

    B=(xN_x-3N)Q_w-N_w(xQ_x-2Q)
      -2((xH_x-4H)R_w-H_w(xR_x-R)).                    (2)

The scalar row is the first nonzero bracket row, so

    [x^5]B=(8/3)J,       J!=0.                         (3)

The odd-balance factor theorem supplies

    G=D U^6,
    r=D,
    n=kappa D U^4,
    q=gamma D U^2,
    kappa=gamma^2/6,                                    (4)

with `deg D=2`, `deg U=3`, and `kappa!=0`.  Here
`H(0,w)=G`, `N(0,w)=n`, `Q(0,w)=q`, and `R(0,w)=r`.

## 2. The pre-scalar normal form

Set

    Z=NQ-6HR.                                           (5)

The preceding pre-scalar tangent-resonance theorem proves, through relative
order four,

    Z=lambda*x*H+x^5 z5+O(x^6),                         (6)

for a polynomial `z5(w)` and a constant `lambda`.  This includes the zero
stratum `lambda=0`; no coefficient is saturated away.  The direction `xH` is
an exact kernel of the transport operator below:

    L_H(Y)=(xH_x-4H)Y_w-H_w*xY_x+5H_wY,
    L_H(xH)=0.                                          (7)

## 3. Exact transport identity with the remainder

Let

    Sigma=N^2-HQ,

so the square equation says `Sigma=x^5R`.  A direct expansion in the
fraction field gives

    3H B=L_H(Z)+K,                                      (8)

where

    K=1/H * (
      3xH N_w Sigma_x -3xH N_x Sigma_w
      -xN H_w Sigma_x+xN H_x Sigma_w
      +2x Sigma H_w N_x-2x Sigma H_x N_w
      +5HN Sigma_w-10H Sigma N_w ).                    (9)

This identity is exact; the division by `H` is only an identity in the
coefficient function field, not a polynomial descent assertion.

Because `Sigma=x^5R`, the coefficient of `x^5` in `K` only uses the leading
terms in (4), and is

    [x^5]K=5(r n'+n r'-n r G'/G).                        (10)

The `lambda*xH` part of (6) contributes zero to (8) by (7), while

    [x^5]L_H(x^5 z5)=-4G z5'.                           (11)

Using (3), (8), (10), and (11) gives

    8JG=-4G z5'+5(r n'+n r'-n r G'/G).                  (12)

## 4. The beta5 divisibility contradiction

Substitute (4) into the parenthesis in (12):

    r n'+n r'-n r G'/G
      =kappa D U^3(D'U-2DU').                           (13)

Therefore (12), after cancelling the nonzero polynomial `D`, becomes

    5*kappa*(D'U-2DU')=4U^3(2J+z5').                   (14)

Thus `U^3` divides `D'U-2DU'`.  But `deg D=2` and `deg U=3`, so the leading
coefficient of `D'U-2DU'` is `(2-6)` times the product of the leading
coefficients of `D` and `U`; it is nonzero.  Consequently

    deg(D'U-2DU')=4 < 9=deg(U^3),                       (15)

which is impossible.

Hence the primitive lambda=0 beta5 `a=15,rho=5` branch is empty.  This
argument uses the scalar/remainder row and the pre-scalar transport normal
form; it does not use the opposite endpoint, a quotient modulo `U`, or any
post-scalar row.

This is a branch closure only.  The unrestricted JC2 target, arbitrary-`p,q`
digit-defect production, nonprimitive endpoints, beta7 higher bands, and the
remaining global two-ended producer problem remain open.
