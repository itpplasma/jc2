# Source/Rees-compatible higher-band countercontrol

12 September 2026. AUTHOR PROOF / EXACT NEGATIVE CONTROL; independent review
pending. Original unrestricted JC2 remains OPEN.

This family strengthens the existing higher-band Rees-failure control. It has
source-root compatibility, a pure-monomial opposite endpoint, marked support,
and successful marked Rees descent, but its first intermediate bracket row is
nonzero before scalar depth.

## 1. Exact family

For every integer `M>=1`, put

    delta=4M,  m=M+1,  rho=2m,
    T=w^(2M)+1,
    E=w^(5M-1)(w+1),

and, with `gamma^3=36`, define

    G=T^5 E^2,
    r=T^2 E^2,
    q=gamma*T^3 E^2,
    n=(gamma^2/6)*T^4 E^2.

The exact one-step lift is

    U=n+x^m T E,
    Qbar=q+(gamma^2/3)x^m E,

and satisfies

    U^2=G Qbar+x^(2m)r.                                (1)

The degrees of `(G,n,q,r)` are `(20M,18M,16M,14M)`. The factors `T` and `E`
are coprime, and the factor multiplicities `5` and `2` make `G` primitive.
The marked factor `w^(4M)` divides `G`.

## 2. Source and Rees checks

Use the primitive source chart

    x=z^5,  w=z t,

with source action `z -> zeta*z`, `t -> zeta^4*t`, `zeta^5=1`. Every displayed
polynomial is invariant because `x` and `w` are invariant. The opposite
infinity leading forms are pure monomials.

At marked order, the normalization is `Rhat=x^(3rho)r=x^(6m)r`. Then

    x^(-16M)Rhat(x,xy)=x^(-16M+6m)r(xy).

The lowest `w`-degree of `r` is `10M-2`, so the lowest resulting `x`-power is

    -16M+6(M+1)+(10M-2)=4.                           (2)

Thus this family has no marked Rees pole.

## 3. The surviving transport obstruction

For the normalized balanced bracket, the leading row vanishes exactly. The
first intermediate row is

    [x^m]B
      =7*gamma*T^3*E^2*((3*delta-5*m)*E*T'
                        +(delta-2*m)*T*E').              (3)

It is nonzero for every `M`: otherwise a logarithmic derivative identity would
force an impossible constant relation among the coprime factors `T` and `E`.
The row is before the scalar depth

    5*delta-3*rho=14M-6>m.

Therefore the implication

    source character + opposite monomial endpoint + marked Rees descent
      => higher-band bracket closure

is false for this natural one-step class. The family is not a full Keller
branch and does not satisfy all higher rows or the four inverse identities.
It is an exact mechanism discriminator, not a JC2 counterexample.

Replay:

    check_higher_band_source_rees_countercontrol.py
