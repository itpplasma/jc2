# Two-ended endpoint-normal plane-jet control

12 September 2026. Exact hostile control. Original unrestricted JC2 remains
OPEN.

For coprime integers `2<=a<b` and even `d>=4`, put

    ell=ad-1, h=(b-a)d,
    S=X^d Y^(2d)+Y^d, T=S+X^d,

and define

    P0=T^a+Y^ell+X,
    P=P0+Y,
    Q=T^b+(b/a)S^(b-a)Y^ell
      +b/(a(h+1))*X^(h+1)-X+(b/a)X^hY.

The uncorrected first coordinate `P0` has

    (P0)_Y(X,0)=0,
    (P0)_X(X,0)=ad X^(ad-1)+1.

It therefore has `ad-1` critical points on `Y=0`, so no polynomial Keller
mate exists. The same critical points survive every correction divisible by
`Y^2`.

The displayed `P,Q` make the free `Y`-linear plane jet explicit. Direct
differentiation gives

    [P,Q](X,0)=1,

while

    [P,Q](0,Y)=1+adY^(ad-1)+(ad-1)Y^(ad-2)
      +bdY^(bd-1)+(b/a)(bd-1)Y^(bd-2),

which is nonconstant. Thus this is not a Keller pair despite the exact
affine-line Jacobian identity.

In the zero endpoint chart `x=X,w=XY`, the endpoint data are

    G=w^(2d)+w^d,
    U=w^ell,
    V=(b/a)G^(b-a)U.

Hence `aV-bG^(b-a)U=0`, but `G^(a-1)` does not divide `U`. The zero endpoint
is nonmonomial and not a proper power because `G=w^d(w^d+1)` has simple roots
from `w^d+1`. The opposite endpoint is represented by `Y^(2d)+1`, which is
nonmonomial and squarefree. Both endpoint models descend from the explicit
plane polynomials above.

This defeats the inference that two nonconstant endpoint powers, source/plane
descent, the scalar row, and even the Keller identity along one affine line
force a critical affine completion. The first unsupported implication is the
missing control of the `Y`-linear plane jet by the full global Keller equation.
Replay: `check_two_ended_endpoint_normal_plane_jet_control.py`.
