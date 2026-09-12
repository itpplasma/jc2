# First transverse endpoint-tail control

12 September 2026. PROVED HERE / EXACT HOSTILE CONTROL. Original unrestricted
JC2 remains OPEN.

This is a scoped obstruction to cancelling a first transverse tail row with
Magnus constants. It is not a Keller pair and does not prove universal normal
rank.

## Exact model

Take

    (p,q,beta,Delta)=(6,9,3,1),
    H=w^3+w,
    E=(w^2+1)^3+1,
    G=w^3 E=H^3+w^3,
    U=w^2 E.

Use the exact transverse model

    Ahat=G^2+x^4 U,
    Dhat=H,
    Shat=sum_(r<=9) c_r x^(9-r) Ahat^(r/6),
    c_9=1.

At order `x^12`, the binomial expansion can receive contributions only from
the four pairs

    (r,n)=(-3,0),(1,1),(5,2),(9,3),

because `9-r+4n=12`. The corresponding negative Laurent contribution is

    [x^12] Shat_-
      = w^(-3) (
          -1/16
          -5/72 c_5 E^(-1/3)
          +1/6 c_1 E^(-2/3)
          +c_(-3) E^(-1)
        ).

The coefficients are the exact binomial values

    binom(3/2,3)=-1/16,
    binom(5/6,2)=-5/72,
    binom(1/6,1)=1/6,
    binom(-1/2,0)=1.

Since `E` is monic of degree six, the four displayed summands begin at
`w^(-3)`, `w^(-5)`, `w^(-7)`, and `w^(-9)`, respectively. Therefore canonical
division by `H=w^3+w` gives

    **[x^12] R_1 = -1/16,**

independently of `c_5,c_1,c_(-3)` and of all other Magnus constants, which do
not reach this order. The required pre-scalar equation `R_1=0` fails.

## Scope

The model keeps the exact hatted endpoint, the monic approximate root, and all
Magnus columns capable of reaching the tested order. It is a one-order,
one-end hostile control. It does not address later nonlinear forcing, the
source-character cover, the opposite endpoint, or original-plane polynomial
descent. It only shows that this transverse obstruction cannot be removed by
the available Magnus constants in this model.

