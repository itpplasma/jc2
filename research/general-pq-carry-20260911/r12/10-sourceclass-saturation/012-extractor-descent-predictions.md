# Predictions before the global H6-extractor descent checker

Date: 2026-09-16. Status: frozen predictions only.

P1. In the H6 translated chart

    X=x-c=u*t^rho,  Y=y=t^-h,  v=X^h Y^rho=u^h,

write

    M(u)=u^r F(u^h),
    S(u)=u f(u^h).

The deck character of the H6 extractor makes

    A(X,Y)=X^r Y^s F(v),
    B(X,Y)=X Y f(v)

literal original-plane polynomials with
`M(u)t^W=A(X,Y)` and `S(u)t^(rho-h)=B(X,Y)`.

P2. The H6 sourced ODE

    W S'-(rho-h)(M'/M)S=C

is equivalent coefficientwise to the global Darboux-Jacobian identity

    J_(X,Y)(A,B)=(C/h) A.

P3. The constant source forces `ord_0 S=1`, so `f(0)` is a unit/nonzero scalar.
Together with `rad(M)|S`, this implies `rad(A)|B` (with a harmless extra Y
factor when the old face has s=0).

P4. Using the R12-07 arithmetic

    deg S=1+hq=alpha*g,
    beta-alpha=w0*q,
    rho=h+g*w0,

the top exponent of B is exactly

    (1+hq,1+rho*q)=(alpha*g,beta*g),

while its lowest exponent is (1,1).  Thus B is an actual original-plane
face polynomial on the same primitive ray and at the strict smaller scale
`g<d_T`.

P5. The checker will include examples with repeated nonzero roots and s=0.
It will NOT claim that B is a polynomial coordinate or that replacing the
current H6 state by B preserves the complete Keller/source/endpoint marks.
That state-realization implication remains the next theorem.
