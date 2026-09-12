# Higher-band leading data do not imply plane descent

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This records a family-level hostile control for the higher lambda=0 bands. It
defeats the tempting implication from leading saturation, the factor lattice,
and a marked endpoint multiplicity to the original-plane Rees descent
condition. It is not a full higher-band lift and not a Keller pair.

## 1. Exact family outside the excluded tuple

For `M>=1` and `0<=k<=4M`, put

    d=3M,       g=21M,
    s=15M+k,    h=3M+3k,
    T=w^(2M)(w^(4M-k)+1),
    D=w^h+2,

and choose `gamma^3=36`. Define the saturated leading data

    G=D*T^3,
    r=D,
    q=gamma*D*T,
    n=(gamma^2/6)*D*T^2.                                (1)

Their degrees are

    (deg G,deg n,deg q,deg r)=(21M,15M+k,9M+2k,3M+3k).

The factor data are coprime, `G` is primitive because `D` is squarefree and
occurs to exponent one, and `ord_(w=0)G=6M=2d`, so the marked endpoint
multiplicity survives. Direct expansion gives

    n^2=G*q.                                             (2)

At

    delta=6M,  rho=7M,

the complete leading balanced scalar row also vanishes identically:

    (rho-2delta)nq'
      +(3delta-2rho)n'q
      +2delta*G*r'
      -2(4delta-3rho)G'*r=0.                            (3)

For `M>=2` the total degree pair is `(72M,108M)`, so this is an infinite
family beyond the externally excluded `(72,108)` regression tuple.

## 2. Exact Rees failure

The hatted remainder is

    Rhat=x^(3rho)D=x^(21M)D.

At the marked source chart `w=xy`, plane descent at the required order
`4delta=24M` would require `x^(-24M)Rhat` to be polynomial. Instead,

    x^(-24M)Rhat|_(w=xy)
      =x^(3k)y^(3M+3k)+2x^(-3M).                       (4)

The pole `2x^(-3M)` is exact. In Rees notation, the constant term has weight
`21M<24M`, so `Rhat` is not in the required Rees ideal. Therefore

    leading factor lattice + marked multiplicity
      does not imply original-plane polynomial descent.                  (5)

## 3. Boundary and next target

This family satisfies only the leading square/UFD/scalar and marked-endpoint
conditions. It does not satisfy the full higher `j>=2` bracket rows, both
endpoint jets, source-equivariant higher jets, or all four inverse identities.
It is consequently a mechanism discriminator, not a counterexample.

The missing repair must use higher bracket rows, full source-equivariant jets,
the opposite endpoint, or a stronger marked-descent theorem. Existing
`j=2/j=4` higher-band replays do not establish the needed `T`-adic stability.

Replay:
`check_higher_band_rees_descent_countercontrol.py`.
