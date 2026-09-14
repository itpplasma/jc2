# Endpoint normal control: original-plane obstruction

12 September 2026. PROVED-HERE scoped exact obstruction. Original unrestricted
JC2 remains OPEN.

Start with the nonmonomial endpoint control

    G=w^4-4w+3,
    K=G+x^2,
    U=(w-1)^3,
    V=(3/2)G U,
    A=K^2+xU,
    B=K^3+xV.                                        (1)

Use the marked chart

    X=x,       Y=(w-1)/x.

Then `G=x^2(T-1)`, `K=x^2T`, where

    T=1+6Y^2+4XY^3+X^2Y^4,

and the descended polynomials are

    P=X^(-4)A(X,1+XY)=T^2+Y^3,
    Q=X^(-6)B(X,1+XY)=T^3+(3/2)(T-1)Y^3.             (2)

Their exact Jacobian is

    [P,Q]=-9Y^5(XY+2)(2T+Y^3).                       (3)

In particular `P(X,0)=Q(X,0)=1` and both first partials of `P` vanish on
`Y=0`; the descended first coordinate has a critical line. No polynomial Keller
mate can exist for this `P`.

The failure is already visible before descent in the hatted bracket. With
`u=4,v=6`,

    E=(x A_x-4A)B_w-A_w(x B_x-6B)
      =-9x^2(w-1)^5(w+1)(U+2xK).                    (4)

Therefore

    [x^2]E=-9(w-1)^8(w+1) != 0.                     (5)

Corrections to `A` and `B` beginning at `x^3` cannot change this row. This
rules out the displayed natural completion of the endpoint normal discriminator,
not every completion with the same first endpoint jet. Replay:
`check_endpoint_normal_original_plane_obstruction.py`.
