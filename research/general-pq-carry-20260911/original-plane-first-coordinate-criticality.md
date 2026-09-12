# Criticality of the aligned first-coordinate deformation

12 September 2026. PROVED HERE; scoped exact obstruction. Original unrestricted
JC2 remains OPEN.

This kills one tempting original-plane realization of the `c_*=2` endpoint
control. It does not classify a general second coordinate or close the
nonprimitive branch.

## 1. The first-coordinate family

Let integers `2<=a<b`, put `delta=b-a`, and define

    T=X^a*(Y^b+Y^(b-2))+Y^delta,
    P=T^4+lambda*X.                                  (1)

For `lambda=0`, `P=T^4` has zero gradient at the origin, so it has no
polynomial Keller mate.

## 2. Exact critical point for lambda nonzero

Assume `lambda!=0` and set

    C=a*Y^2+a-2,
    D=b*Y^2+b-2.

Define the univariate polynomial

    W(Y)=(4*a*delta)^a*Y^(4*a*delta+a-2)
          *C^(3*a)*(Y^2+1)^a
          +delta*lambda^a*D^(4*a-1).                    (2)

Its first summand has degree `4*a*delta+9*a-2`, while the second has degree
`8*a-2`; hence `W` is nonconstant and has a complex root `y`.

No root of `W` lies on `Y*C*D*(Y^2+1)=0`:

* at `Y=0`, `D(0)=b-2!=0`;
* `C` and `D` cannot vanish together, since `D-C=delta*(Y^2+1)` and
  `C` is `-2` when `Y^2=-1`;
* at `D=0`, the first summand is nonzero;
* at `Y^2+1=0`, the second summand is nonzero.

For such a root put

    x=(4*a*delta)*y^(4*delta)*C(y)^3*(y^2+1)/(lambda*D(y)^4).   (3)

Equation (2) gives

    x^a=-delta/(y^(a-2)*D(y)).                          (4)

Direct differentiation gives

    T_Y=Y^(delta-1)*(X^a*Y^(a-2)*D+delta),
    T_X=a*X^(a-1)*Y^(b-2)*(Y^2+1),
    T(x,y)=y^delta*C(y)/D(y).                            (5)

Equations (3)-(5) imply `T_Y(x,y)=0` and

    4*T(x,y)^3*T_X(x,y)+lambda=0.

Therefore

    P_Y(x,y)=0,
    P_X(x,y)=0.                                         (6)

Every polynomial `Q` has `[P,Q](x,y)=0`, so no `Q` can make the Jacobian a
nonzero constant.

## 3. Endpoint meaning and boundary

For coprime `alpha<beta` in the aligned family, the zero and infinity leading
symbols of `X^(4*(beta-alpha))*P` are both fourth powers, hence both are
squares after taking the `p=4` square-core presentation. With a planned
`q=6` companion this is the `d=2`, `c_*=2` endpoint index. The obstruction
shows that the simplest first-coordinate deformation cannot admit any Keller
mate, including the apparent row-repair ansatz.

It does not address a different first coordinate, a general second coordinate,
nonconstant endpoint jets beyond this ansatz, negative modes, or singular
spectral components.
