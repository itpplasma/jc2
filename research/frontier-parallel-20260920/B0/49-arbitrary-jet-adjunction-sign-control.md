# B0: arbitrary-jet polynomial control for the adjunction sign

20 September 2026. **AUTHOR PROOF; independent review required.**

This is an exact polynomial control for the remaining pointwise-sign route.
It preserves literal RNS rectangles, the allowed central cancellation, an
actual factor of the cancellation polynomial, and arbitrarily many
transverse jets of the Keller equation along that factor.  The desired sign
still fails.  The control is not Keller: its Jacobian fails away from the
factor.

## 1. Construction

Put

    f=x^12 y^2/4-(1-x^2)^3,
    A=x^10 y^2/4+3-3x^2+x^4.

Then `x^2 A=1+f`.  For every integer `n>=1`, define

    B_n=A sum_(j=0)^n (-f)^j-1,
    h_n=4^(n+1) x y^2 f^(n+1),
    a_n=B_n+h_n,
    b_n=-x^3 y/2+h_n,
    P_n=h_n^2+a_n,
    Q_n=h_n^3+(3/2)h_n a_n+b_n,
    T_n=Q_n^2-P_n^3.                                     (1)

All displayed expressions are polynomials in `C[x,y]`.

## 2. Literal RNS support and central cancellation

The northeast term of `h_n` is

    H_n=x^(12n+13)y^(2n+4).

The northeast corner of `B_n` is `(12n+10,2n+2)`, strictly below that of
`H_n` in both coordinates.  Hence

    (P_n)_NE=H_n^2,             (Q_n)_NE=H_n^3,           (2)

with every other monomial in the corresponding closed rectangle minus the
northeast corner.  Thus (1) is literal RNS with `(r,s,beta)=(2,3,1)`.

For arbitrary `h,a,b`,

    (h^3+3ha/2+b)^2-(h^2+a)^3
      =2h^3b-3h^2a^2/4+3hab+b^2-a^3.                     (3)

The first two terms in (3) have combined northeast coefficient
`2-3/4=5/4`; all other terms have smaller corner.  Therefore

    (T_n)_NE=(5/4)H_n^4.                                  (4)

If `H_n=M^d` with `M` primitive, the B0/01 exponent is `k=4d`, which lies
in the permitted interval `d+1<=k<=6d-1`.

## 3. Arbitrarily deep Keller jets

Work first in `R_x=C[x,x^-1,y]` and put

    p_0=x^-2-1,              q_0=-x^3y/2.

Then `J(p_0,q_0)=1`.  The finite geometric series gives

    x^2(B_n+1)=1+(-1)^n f^(n+1),

so

    P_n-p_0 in f^(n+1)R_x,
    Q_n-q_0 in f^(n+1)R_x.                                (5)

Differentiation lowers `f`-adic order by at most one.  Thus

    J(P_n,Q_n)-1 in f^n R_x.

Since `gcd(x,f)=1`, contraction to `C[x,y]` proves

    J(P_n,Q_n)=1 mod f^n.                                 (6)

At `(0,0)`, however, `h_n=dh_n=dq_0=0`, hence `dQ_n=0` and

    J(P_n,Q_n)(0,0)=0.                                    (7)

Equation (7) is the precise failed Keller condition.

## 4. Actual factor and complementary product

One has

    q_0^2-p_0^3=x^-6 f.

Using (5),

    T_n=x^-6 f+f^(n+1)C_n

in `R_x`.  Consequently `f` divides `T_n` in `C[x,y]`, with multiplicity
one, and for `H_(f,n)=T_n/f`,

    H_(f,n)|_(f=0)=x^-6.                                  (8)

Because `f(0,y)=-1`, `x` is invertible on `f=0`; (8) also shows that this
factor is disjoint in the affine plane from every complementary factor.

The polynomial `f` is irreducible: over `C(x)` its quadratic equation in
`y` would split only if `(1-x^2)^3` were a square.  Gauss's lemma applies.

## 5. Positive finite-missing adjunction defects

The normalization of `f=0` is

    x^2+w^2=1,        x!=0,        y=2w^3/x^6.

Put `z=-w/x`.  Then on the normalization

    P_n=z^2,                 Q_n=z^3,
    z^2+1=x^-2.                                         (9)

On the smooth projective conic `X^2+W^2=Z^2`, the two points `Z=0` have
finite values `z=+i,-i`.  With local parameter `t=1/x=Z/X`,

    z^2+1=t^2,              dz=(t/z)dt,

so both missing points have ramification index two.

Furthermore

    y=-2z^3x^-3,            f_y=-z^3x^9,
    eta_f=dx/f_y=t^7z^-3 dt,
    H_(f,n)=x^-6=t^6.                                     (10)

Thus at each of the two finite missing points

    ord(eta_f)=7,       ord(H_(f,n))=6,
    ord(eta_f)-ord(H_(f,n))=1>0.                          (11)

The reviewed common-source identity holds exactly:

    H_(f,n) dz=z^2 eta_f.

Hence the positive defect is genuine, not caused by choosing an unrelated
rational differential.

## 6. Consequence

No argument using only literal RNS support, the permitted central corner,
the actual complementary product on one factor, and any fixed finite order
of the Keller equation along that factor can prove

    ord_p(eta_i)<=ord_p(T/T_i).

The missing input must use the global equation `J(P,Q)=1` away from the
selected factor, or an equivalent simultaneous relation among all factors
and all source boundary divisors.  This control is polynomial and
source-plane faithful up to exactly that named failure; it is not a Keller
counterexample.

