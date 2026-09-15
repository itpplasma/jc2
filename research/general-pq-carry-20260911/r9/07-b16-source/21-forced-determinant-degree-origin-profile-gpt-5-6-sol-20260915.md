# R9-07 degree and marked-origin profile of the forced determinant

Status: AUTHOR PROOF of exact degree/origin formulas for the determinant forcing in checkpoint 20. No emptiness theorem.

Assume the FULL actual-source equation and retain

    h=q-m,
    U=A+m^2/4,
    D=U/y,
    S=h/y,

with

    c=[y^2]U=-3b,
    m!=0.                                                  (1)

Write the local jets

    h=q2*y^2+q3*y^3+...,
    U=b*y-3b*y^2+u3*y^3+u4*y^4+....                       (2)

The determinant identity is

    det M(z)=2m C_m(y),                                   (3)

where

    C_m=[qR2+h y(b-U')]/y^3,                              (4)

and

    R2=-3U+yU'+3h^2/4+2by-3by^2.                         (5)

## 1. Exact marked-origin order

From (2),(5),

    R2=(u4+3q2^2/4)y^4+O(y^5),                            (6)

while

    y(b-U')=6b y^2-3u3 y^3-4u4 y^4+O(y^5).               (7)

Therefore

    C_m(y)
      =[m(u4+3q2^2/4)+6bq2] y + O(y^2).                  (8)

The coefficient `[y^4]E=0` of the ORIGINAL corrected full equation is

    -72b^2+24bm q2-24b u3+3m^2 q2^2+4m^2 u4=0.           (9)

Combining (8)-(9) without dividing by any jet variable gives

    m [y]C_m = 6b(u3+3b).                                 (10)

Since `m,b!=0`, the determinant has a simple zero at `y=0` exactly when

    u3 != -3b.                                            (11)

If instead `u3=-3b`, then `y^2|C_m`, so both cover endpoints `z=+/-1` are rank-one points of multiplicity at least two in the even determinant polynomial. No claim is made that this second stratum is empty.

Thus the zero-source marked value

    [y^3]U=-3b                                             (12)

reappears in the nonzero-source problem as the exact endpoint-multiplicity boundary of the prescribed-determinant matrix.

## 2. Exact degree at infinity

Let

    lambda=[y^(2d)]U=[y^(2d)]A.                           (13)

Then

    h=y^d+lower,
    U=lambda y^(2d)+lower.                                (14)

The leading coefficient of `R2` is

    (2d-3)lambda+3/4,                                     (15)

and the leading coefficient of

    h y(b-U')

is `-2d lambda`. Consequently the numerator of (4) has degree exactly `3d` with leading coefficient

    (2d-3)lambda+3/4-2d lambda
      =3(1/4-lambda).                                     (16)

The legal leading roots never have `lambda=1/4`, because the leading equation

    (6-8d)lambda^2-3lambda+3/8=0                          (17)

has value `-d/2` at `lambda=1/4`. Hence

    deg_y C_m = 3d-3,                                     (18)

    lc_y(C_m)=3(1/4-lambda) !=0.                          (19)

Therefore

    deg_y det M = 3d-3,
    lc_y(det M)=6m(1/4-lambda).                           (20)

On the quadratic cover `y=(z^2-1)/4`,

    deg_z det M = 6d-6.                                   (21)

This is a genuine degree deficit: the two separate terms

    3P(z)P(-z),    2D(y)T(y)

have natural `y`-degree `4d-3`, but their top `d` degrees cancel in every full solution, leaving (18). The cancellation is exactly part of the high residual content and is not inferred from a finite sample.

## 3. Consequence for rank-one points

Counting multiplicity over C, the nonzero-source cover matrix has exactly

    6d-6

zeros of its determinant in the finite `z`-line. The marked endpoints `z=+/-1` contribute at least one each; they contribute at least two each precisely on the stratum (12). Every additional determinant zero is a cover point at which `M(z)` drops rank.

This count alone is not contradictory: a polynomial matrix of the stated degrees can have that many rank drops. A successful continuation needs a second restriction on the kernel directions, not merely the determinant divisor.

## PERSISTENCE DECISION

FOLLOW THROUGH. The determinant divisor is now exact. Next executable step: derive the kernel direction at a rank-drop point from the two rows of `M`, differentiate it, and use the differential definition of `T` to obtain a Bethe/Stieltjes-type equation. The goal is to show the prescribed `6d-6` rank-drop divisor cannot carry the required kernel-direction data together with the two fixed endpoints. If the resulting sum rule collapses to the leading equation, record that failure and pivot back to the source relation module.
