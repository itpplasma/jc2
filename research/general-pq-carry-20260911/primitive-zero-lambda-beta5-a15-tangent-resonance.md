# Pre-scalar tangent resonance at beta5 a=15

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This sharpens the `a=15,rho=5` obstruction.  The pre-scalar square and bracket
equations do not leave arbitrary normal freedom: modulo the scalar/remainder
row, every departure from the saturated twisted-cubic locus is forced into one
single tangent resonance

    N Q - 6 H R = lambda x H  (mod x^5).

That resonance is genuine.  It has an exact bracket-zero realization for
arbitrary polynomial/formal factors `D(x,w),T(x,w)`.  Thus more pre-scalar local
rows cannot close `a=15`; a successful proof must use the scalar/remainder row,
opposite-end transport, or another global constraint.

## 1. Shifted a=15 system

For beta5 one has `delta=4`.  At `a=15,rho=5` write

    Hhat = H,
    Nhat = x^5 N,
    Qhat = x^10 Q,
    Rhat = x^15 R.                                      (1)

The square equation becomes

    N^2 = H Q + x^5 R.                                  (2)

Hence through relative order four,

    **N^2 = H Q  (mod x^5).**                           (3)

The weighted bracket divided by its common `x^15` factor is

    B = (x N_x-3N) Q_w - N_w (x Q_x-2Q)
        -2[(x H_x-4H) R_w - H_w (x R_x-R)].             (4)

Every coefficient of `B` below relative order five vanishes, because the
nonzero scalar Jacobian appears first at total hatted order twenty.  Thus

    **B = 0  (mod x^5).**                               (5)

No post-scalar row is used here.

## 2. Exact transport identity

Put

    **Z = N Q - 6 H R.**                                (6)

On the determinant-zero locus (3), direct differentiation gives the exact
identity

    **3 H B
      = (x H_x-4H) Z_w - H_w x Z_x + 5 H_w Z**         (7)

modulo `x^5`.

This is a linear first-order transport equation for the single normal
coordinate `Z`.  It packages all four pre-scalar bracket rows at once and is
not a continuation of the falsified unbounded coefficient recursion.

At `x=0` the saturated balance has

    H(0,w)=G(w),
    N(0,w)=n(w),
    Q(0,w)=q(w),
    R(0,w)=r(w),
    nq=6Gr,                                              (8)

so `Z(0,w)=0`.

## 3. Indicial classification

Assume the first nonzero coefficient of `Z` below scalar depth is

    Z = x^m z_m(w) + O(x^(m+1)),    1<=m<=4.            (9)

Taking the first coefficient of (7) gives

    **-4 G z_m' + (5-m) G' z_m = 0.**                   (10)

Therefore

    **z_m = C G^((5-m)/4)**                             (11)

in the function field, with `C in C*` if `z_m` is nonzero.

The endpoint root `G` is primitive, hence not a proper power.  Unique
factorization therefore excludes

    m=2: exponent 3/4,
    m=3: exponent 1/2,
    m=4: exponent 1/4.                                  (12)

The sole possible pre-scalar first departure is

    m=1,    z_1=lambda G.                               (13)

Moreover `xH` lies in the exact kernel of the transport operator in (7):

    (x H_x-4H)(xH)_w - H_w x(xH)_x +5H_w(xH)=0.         (14)

Subtracting `lambda xH` from `Z` leaves a solution whose order is at least two;
applying (10)-(12) again kills orders two, three and four.  Hence the complete
pre-scalar normal form is

    **Z = lambda x H  (mod x^5),**                      (15)

or equivalently

    **NQ-6HR=lambda xH  (mod x^5).**                    (16)

This includes `lambda=0`; no coefficient-zero stratum is discarded.

## 4. The resonance is genuinely integrable

Fix `gamma^3=36` and take arbitrary nonzero polynomial/formal functions
`D(x,w),T(x,w)`.  Set

    H = D T^3,
    N = (gamma^2/6) D T^2,
    Q = gamma D T,
    R = D - (lambda/6)x.                                (17)

Then

    N^2=HQ                                               (18)

identically and

    NQ-6HR=lambda xH.                                   (19)

Substitution into the full weighted expression (4) gives

    **B=0 identically**                                 (20)

for arbitrary `D,T`.  Thus (15) is not an artifact of the indicial argument:
it is the tangent direction of an exact bracket-zero family.

This is only a pre-scalar control.  It does **not** solve the full square
equation (2), whose `x^5 R` term first enters at the same depth as the scalar
Jacobian.  In particular (17) is not asserted to be a Keller branch.

## 5. Frontier consequence

The earlier `h5 mod U` countercontrol showed that the scalar row has a fresh
carrier invisible to the remainder-bearing square row at roots of the cubic
factor.  The present theorem identifies the preceding geometry more sharply:
all pre-scalar normal motion is either zero or the single integrable tangent
mode (15).

Therefore a valid closure of beta5 `a=15` must show that the relative order-five
square/scalar equations, opposite proper-power endpoint, or a global
source/degree condition obstructs continuation of this tangent mode.  Extending
pre-scalar local rows cannot do so.

Exact symbolic replay:
`check_beta5_a15_tangent_resonance.py`.
