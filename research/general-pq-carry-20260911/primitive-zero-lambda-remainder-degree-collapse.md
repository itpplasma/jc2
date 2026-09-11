# Degree collapse from the constant Euclidean remainder

11 September 2026. AUTHOR PROOF; independent review pending. This continues
`primitive-zero-lambda-intermediate-band.md` in the primitive lambda=0 branch.
It gives a genuine dichotomy: either the remaining Euclidean remainder forces a
strict lower-degree Keller pair immediately, or both the remainder degree and
the z-dependent part of the approximate square root are sharply bounded.

## 1. Setup

Keep the exact square reduction

    A=H^2+N,
    N^2=HQ+R,

with

    deg_t H=g,
    deg_t N=s,
    g/2 <= s < 2g/3,

and the exact identity

    [N,Q]-2[H,R]=(8/3)J,                                  (1)

where J is a nonzero coefficient-field scalar. The preceding theorem proves

    R in C[t^beta],   deg_t R<g.                          (2)

If R is t-constant then [H,R]=0 and (1) already gives the lower-degree Keller
pair

    [N,Q]=(8/3)J !=0.                                     (3)

Hence only the case deg_t R=r>=beta is new.

## 2. Degree of H_z is forced down

Because R has constant coefficients,

    [H,R]=H_z R_t.                                        (4)

Also

    deg_t Q=2s-g,

so

    deg_t[N,Q] <= s+(2s-g)-1=3s-g-1.                     (5)

Put M=3s-g-1. In the present band M>=0 for the genuine residual degrees under
consideration.

If H_z is nonzero then, since R_t has nonzero leading coefficient and the
coefficient ring is a domain,

    deg_t(H_z R_t)=deg_t H_z+r-1.                         (6)

Equation (1) and (5) imply

    deg_t H_z+r-1 <= M,

hence

    **deg_t H_z <= 3s-g-r.**                              (7)

No leading-coefficient cancellation is possible in (6): it is an ordinary
product of two nonzero polynomials in t.

## 3. Divisibility-or-descent dichotomy

If

    r>3s-g,                                               (8)

then the right side of (7) is negative, so H_z=0. Equation (4) then gives
[H,R]=0, and (1) again yields the lower-degree polynomial Keller pair (3).

Therefore every branch which does NOT already descend to (N,Q) must satisfy

    **deg_t R <= 3s-g.**                                  (9)

Together with (2), a genuinely new remainder is restricted to

    R=sum_(1<=k<=floor((3s-g)/beta)) c_k t^(beta k)+c_0,
    c_k in C.                                             (10)

This improves the earlier finite d-coefficient bound to a band-dependent bound.

## 4. The square root is constant above a small t-degree

Assume now that the non-descent alternative (9) holds and put

    h=3s-g-r >=0.                                         (11)

Equation (7) says that every coefficient of H in t-degree greater than h has
zero z-derivative. Over C(z), such coefficients belong to C.

The actual source-root symmetry inherited by H is

    H(zeta z,zeta^alpha t)=H(z,t),
    zeta^beta=1,
    gcd(alpha,beta)=1.                                    (12)

A complex-constant coefficient of t^j can therefore be nonzero only when
beta divides j. Consequently H has the exact form

    **H=P(t^beta)+U(z,t),**                               (13)

where P in C[T] is monic of degree d=g/beta and

    **deg_t U <= h=3s-g-r.**                              (14)

All coefficient-field variation of H is confined to the low-degree polynomial
U. This is not a formal decomposition: it follows coefficient-by-coefficient
from (7) and the actual source character.

## 5. Cheap genuine frontier consequences

For beta=5,d=4,g=20 and 10<=s<=13, a non-descent branch obeys

    deg R <= 3s-20.

Thus:

- s=10: deg R<=10, so only c_1 t^5+c_2 t^10+c_0 can occur;
- s=11: deg R<=13, again only degrees 5 and 10;
- s=12: deg R<=16, only degrees 5,10,15;
- s=13: deg R<=19, only degrees 5,10,15.

For beta=7,d=3,g=21 and 11<=s<=13:

- s=11: deg R<=12, so only c_1 t^7+c_0;
- s=12: deg R<=15, only degrees 7 and 14;
- s=13: deg R<=18, only degrees 7 and 14.

In every listed case the variable part U is smaller still by (14).

## 6. Next exact target

The remaining lambda=0 primitive branch is now a finite constant-remainder
system plus a low-degree variable correction U:

    H=P(t^beta)+U,
    R in C[t^beta],
    deg U <= 3s-g-deg R,
    N^2=HQ+R,
    [N,Q]-2H_zR_t=(8/3)J.                                (15)

The next useful theorem is to compare the highest source-character component of
N^2=HQ+R with (15). If it forces U=0, then H_z=0 and the lower-degree Keller
pair (N,Q) follows. If it forces one coefficient of R to vanish, iterate (9)
downward.

No unrestricted JC2 conclusion is asserted here. The gain is that the first
intermediate square band no longer contains arbitrary coefficient-field
polynomials H and R: either it descends immediately, or all z-dependence is
confined to the explicit low-degree U in (13)-(14).
