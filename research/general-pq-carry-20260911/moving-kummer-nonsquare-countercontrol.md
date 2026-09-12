# Moving spectral Kummer law does not force an ambient square

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The global Kummer identity is necessary but is not, by itself, an ambient
polynomial-square theorem. An exact nonzero-resultant family makes the gap
explicit. For `m>=1`, choose `gamma^3=36` and set

    D=1+w^(10m),  T=w^(10m),  z=x^(8m),  rho=16m,
    H=D*T^3+(gamma/3)z*D*T+z^2/gamma,
    U=(gamma^2/6)D*T^2+z*D,
    Qbar=gamma*D*T,  V=D.                              (1)

Direct expansion gives

    U^2-H*Qbar=z^2*D=x^rho V.                             (2)

Hence `V` is a square in every spectral function field `H=0`, while `V=D` is
squarefree and not a square in `C[x,w]`. No component is discarded: modulo
`D`, `H=x^(16m)/gamma`, so `gcd(H,V)=1` and the resultant is nonzero.

The degree data are

    deg_w(H)=40m,  deg_w(U)=30m,  deg_w(V)=10m=3*(30m)-2*(40m),

and the zero endpoint is the primitive saturated power
`G_0=D*T^3=w^(30m)(1+w^(10m))`. Define the associated hatted square-core
pair

    Ahat=H^2+x^rho U,
    Bhat=H^3+(3/2)x^rho H U+(3/8)x^(2rho)Qbar.             (3)

For `(alpha,beta,d)=(3,4,10m)`, the substitutions

    P=X^(-20m) Ahat(X,XY),
    Q=X^(-30m) Bhat(X,XY)

are plane polynomials by direct monomial divisibility. Their opposite endpoint
has a separate common root `v^(40m)`. This family therefore survives Kummer,
marked descent, sharp remainder degree and nonzero resultant. It is not a
Keller pair: both `P_Y(X,0)` and `Q_Y(X,0)` vanish.

The exact remaining requirement is the full intermediate bracket/scalar
transport, or a divisor theorem supported at the endpoint fibers. Replay:
`check_moving_kummer_nonsquare_countercontrol.py`.
