# First transverse endpoint-tail control

12 September 2026. PROVED HERE / EXACT HOSTILE CONTROL. Original unrestricted
JC2 remains OPEN.

This is a scoped family obstruction to cancelling a first transverse tail row
with Magnus constants. It is not a Keller pair and does not prove universal
normal rank.

## Exact model

For every `beta>=3`, take

    (p,q,Delta)=(6,9,1),
    H=w^beta+w,
    E=(1+w^(beta-1))^3+1,
    G=w^3 E=H^3+w^3,
    U=w^(beta-1) E.

Use the exact transverse model

    Ahat=G^2+x^(beta+1) U,
    Dhat=H,
    Shat=sum_(r<=9) c_r x^(9-r) Ahat^(r/6),
    c_9=1.

At order `x^(3*(beta+1))`, the binomial expansion can receive contributions
only from the four pairs

    r=6-3*beta, 7-2*beta, 8-beta, 9,
    n=0,          1,        2,    3,

because `9-r+n*(beta+1)=3*(beta+1)`. Since `U/G=w^(-1)`, the contribution
from a pair `(r,n)` is

    c_r binom(r/6,n) w^(r-4n) E^(r/3-n).

The `n=3` term is

    -1/16 w^(-3),

because `binom(3/2,3)=-1/16`. The other three terms start at the following
strictly smaller Laurent exponents:

    n=2: -beta-(beta-1)(beta-2),
    n=1: 3-2*beta-2(beta-1)(beta-2),
    n=0: -3*beta*(beta-2).

All three are below `w^(-beta)` for `beta>=3`. Since

    w^(-3) = w^(beta-3) H^(-1) + terms below w^(-beta),

canonical division by `H` gives

    **[x^(3*(beta+1))] R_1 = -1/16 w^(beta-3),**

independently of all `c_r`. Constants outside the four displayed columns do
not reach this order, and the other three displayed columns cannot alter the
first canonical row. The required pre-scalar equation `R_1=0` fails for the
whole family.

## Scope

The model keeps the exact hatted endpoint, the monic approximate root, and all
Magnus columns capable of reaching the tested order. It is a one-order,
one-end hostile control for every `beta>=3`. It does not address later
nonlinear forcing, the source-character cover, the opposite endpoint, or
original-plane polynomial descent. It only shows that this transverse
obstruction cannot be removed by the available Magnus constants in this
family.
