# Exclusion of the beta=7, g=21, s=12, deg R=14 primitive lambda=0 stratum

11 September 2026. AUTHOR PROOF; independent review pending. This uses the
beta-step integral ladder plus exact Euclidean sparsity. Original unrestricted
JC2 remains OPEN.

## 1. Setup

Keep

    N^2=H Q+R,
    [N,Q]-2H_zR_t=(8/3)J,

with

    beta=7, d=3, g=21, s=12,
    R in C[t^7], deg R=14.

The degree-collapse theorem gives

    h=3s-g-deg R=1,
    deg H_z<=1.

Thus

    H=t^21+p14 t^14+p7 t^7+h1 t+h0,                     (1)

where p14,p7 are complex constants.

Write

    N=u t^12+n11 t^11+n10 t^10+n9 t^9+n8 t^8+n7 t^7
      +n6 t^6+...+n0,
    u!=0,

and normalize the first six lower coefficients by

    a=n11/u, b=n10/u, c=n9/u, d=n8/u, e=n7/u, f=n6/u.    (2)

## 2. The beta-step integrals fix the top six ratios

Here

    M=3s-g-1=14,
    3s ==1 mod 7.

For j=2,...,6 one has j>h and j is not the exceptional congruence, so the
beta-step top-integral theorem gives

    C2=C3=C4=C5=C6=0.                                    (3)

Solving these triangular cubic-convolution equations gives

    b=-a^2,
    c=(5/3)a^3,
    d=-(10/3)a^4,
    e=(22/3)a^5,
    f=-(154/9)a^6.                                       (4)

Equivalently, the first seven normalized coefficients of N are the degree-six
truncation of the cube-root series whose cube has only constant and linear
terms.

## 3. The first Euclidean zero row forces a=0

Put N=u M_N.  Divide M_N^2 by the monic H.  Using (4), the quotient begins

    Q/u^2=t^3+2a t^2-a^2 t+(4/3)a^3.                    (5)

Because deg R=14, every remainder coefficient in t-degrees 20,...,15 is zero.
The coefficient at t^20 is already

    **[t^20](M_N^2-H(Q/u^2))=-(7/3)a^4.**                (6)

Therefore

    a=0.                                                  (7)

Equation (4) then gives

    b=c=d=e=f=0.                                         (8)

## 4. Exact a=0 normal form

With (8), monic division and the zero rows above degree fourteen give

    N=u(t^12+(p14/2)t^5+m t^2),                          (9)

for one coefficient-field element m, and

    Q=u^2 t^3.                                           (10)

The zero t^10 row gives

    p7=p14^2/4.                                          (11)

The exact remainder is then

    R=u^2 t^3(
       -h0-h1 t+m^2 t+m p14 t^4+2m t^11).               (12)

Since R belongs to C[t^7], the forbidden t^4 and t^3 coefficients in (12)
force

    **h1=m^2,**
    **h0=0.**                                             (13)

Thus

    R=u^2(2m t^14+m p14 t^7).                            (14)

In particular deg R=14 implies m!=0 and

    2u^2m in C*.                                         (15)

## 5. The top integral forces a source-character contradiction

At j=0 the beta-step integral is homogeneous because the only exceptional
congruence is j=1.  With g=21, r=14 and leading remainder coefficient
c14=2u^2m, it reads

    7u^3+28 c14 h1=0.                                    (16)

Using (13),(15),

    u+8m^3=0.                                             (17)

Hence

    c14=2u^2m=128 m^7 in C*.                             (18)

Since m belongs to C(z), equation (18) implies m is a nonzero complex
constant.  But the source-root action gives

    m(zeta z)=zeta^(3alpha)m(z),
    zeta^7=1,                                             (19)

because m=n2/u and gcd(alpha,7)=1.  This character is nontrivial.  No nonzero
complex constant can satisfy (19). Contradiction.

Therefore:

**The beta=7,d=3,g=21,s=12,deg R=14 nonconstant remainder stratum is empty.**

No endpoint nonvanishing, resultant parity, finite-field computation, or
post-scalar zero-tail assertion is used.
