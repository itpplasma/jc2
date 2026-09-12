# Higher-band factor-tail countercontrol

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This is a second higher-band hostile family. It retains a nonconstant
`S`-factor in the saturated UFD data and a pure-monomial opposite endpoint,
while showing that leading saturation and marked support do not imply the
required plane descent or higher-band closure.

## 1. Family and leading saturation

For integers `M>=1` and `0<=f<M`, put

    T=w^(2M)-1,
    E=w^(2M)(w^(3M)-2),
    F=w^f+3,

and set

    G=T^5 E^2,
    r=T^2 E^2 F^6,
    q=gamma*T^3 E^2 F^4,
    n=(gamma^2/6)*T^4 E^2 F^2,                         (1)

where `gamma^3=36`. The saturated identities are

    n^2=Gq,
    q^3=36Gr^2.                                        (2)

The factor-lattice presentation is

    D=T^2E^2,
    S=F^2,
    G=T^3D,
    r=S^3D.

The degrees are

    (deg G,deg n,deg q,deg r)
      =(20M,18M+2f,16M+4f,14M+6f).

The marked factor is `w^(4M)|G`; `G` is primitive, and `F` is nonconstant
when `f>0`, so this tests a genuinely nontrivial `S`-factor rather than the
constant-`S` control.

## 2. Exact one-step lift and bracket

Take

    U=n+x^M*T*E*F^3,
    Qbar=q+(gamma^2/3)*x^M*E*F^5,
    H=G,
    R=r.                                                (3)

Then

    U^2=H*Qbar+x^(2M)*R.                                (4)

At `delta=4M`, `rho=2M`, the normalized leading bracket row vanishes. The
first intermediate row is

    [x^M]B
      =7M*gamma*T^3*E^2*F^6
        *(7EFT'-4ETF'+2E'FT).                           (5)

The parenthesis cannot vanish for nonconstant coprime `T,E,F`: if it did,
then `(T^7 E^2/F^4)'=0`, forcing a nonconstant rational function with the
displayed coprime divisor to be constant. The constant-`F` specialization
is also nonzero. Thus the first intermediate row is a genuine obstruction
for every member of the family.

## 3. Exact Rees failure

With the normalized variables

    Nhat=x^(2M)U,
    Qhat=x^(4M)Qbar,
    Rhat=x^(6M)R,

the marked plane descent at order `4delta=16M` would require
`x^(-16M)Rhat(x,xy)` to be polynomial. Instead,

    x^(-16M)Rhat(x,xy)=x^(-10M)r(xy),

and `ord_(w=0)r=4M`, so the constant term of `F^6` gives a nonzero
`x^(-6M)` pole. This is an exact Rees obstruction, not a leading-degree
heuristic.

## 4. Boundary

The family is not a full higher-band lift or a Keller pair. It does not solve
the higher bracket rows, both endpoint jets, source-equivariant transport, or
all four polynomial inverse identities. It refutes only the proposed
shortcut

    leading saturation + nonconstant factor lattice + marked endpoint
    + pure-monomial opposite endpoint => plane descent/closure.

The remaining universal problem is to control arbitrary higher jets and
source-equivariant two-ended transport strongly enough to force an obstruction
for every full lift.

Replay:
`check_higher_band_factor_tail_countercontrol.py`.
