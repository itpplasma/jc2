# UFD transport obstruction for all half-remainder one-step square lifts

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This extends `one-step-saturated-square-lift-bracket.md` from `S=1` to the
full saturated UFD factor form. It closes the frozen-`H/R`, half-remainder
one-step square-lift class, but does not close arbitrary higher jets or the
opposite endpoint.

## 1. General square-lift setup

Let `delta>0` and `m>=1` be integers, put

    rho=2m,
    k=5delta-6m,

and assume `m<k`, equivalently `7m<5delta`. Let

    G=D*T^3,
    r=D*S^3,
    q=gamma*D*T*S^2,
    n=(gamma^2/6)*D*T^2*S,

where `gamma^3=36`, `gcd(T,S)=1`, and `G` is nonconstant and primitive
(not a proper power). Assume a polynomial `E` satisfies

    D*S^3=T^2*E^2.                                    (1)

The exact one-step lift is

    Hhat=G,
    Nhat=x^rho*(n+x^m*T*E),
    Qhat=x^(2rho)*(q+x^m*(gamma^2/3)*S*E),
    Rhat=x^(3rho)*r.                                   (2)

The square identity `Nhat^2=Hhat*Qhat+Rhat` follows from (1), the saturated
leading identities and `rho=2m`.

## 2. Exact first bracket row

Use the normalized balanced bracket from the preceding note, with

    U=n+x^m*T*E,
    Qbar=q+x^m*(gamma^2/3)*S*E.

The order-zero row is the saturated leading balance. Direct expansion of the
first correction, followed by (1), gives

    [x^m]B
      =7*gamma*D*E*S^2*T^2 * (
          (3delta-5m)*T'/T
          +(3m-2delta)*S'/S
          +(delta-2m)*E'/E )                          (3)

or, without fraction-field notation,

    [x^m]B
      =7*gamma*D*S*T * (
          (3delta-5m)*E*S*T'
          +(3m-2delta)*E*T*S'
          +(delta-2m)*S*T*E').                         (4)

Since `m<k`, this row must vanish on an actual normalized branch before the
scalar carrier appears.

## 3. Primewise obstruction

For an irreducible polynomial `pi`, write

    t=ord_pi(T),  e=ord_pi(E),  s=ord_pi(S).

The coprimality `gcd(T,S)=1` gives `t*s=0`. Equation (1) gives

    ord_pi(D)=2t+2e-3s >=0,                           (5)

and the vanishing of (4) gives

    (3delta-5m)t +(delta-2m)e +(3m-2delta)s=0.          (6)

The exponent of `pi` in `G` is

    ord_pi(G)=5t+2e-3s.                                (7)

The sign ranges forced by `7m<5delta` now give a complete divisor check.

### `0<m<delta/2`

The first two coefficients in (6) are positive and the third is negative.
Thus `T` has no root. At a root of `S`, put

    g0=gcd(delta-2m, 2delta-3m).

Then (6) gives `e=(2delta-3m)u/g0` and `s=(delta-2m)u/g0`, while (5) gives

    ord_pi(G)=delta*u/g0.

Here `g0|delta` because
`2(2delta-3m)+3(delta-2m)=delta`, and `g0<delta`: equality would imply
`delta|2m` and `delta|3m`, hence `delta|m`, impossible. Every root of `G`
therefore has multiplicity divisible by `delta/g0>=2`; `G` is a proper
power, contrary to primitivity.

### `m=delta/2`

Equation (6) forces `T` and `S` to be constant. Any remaining root comes
from `E` and has `ord_pi(G)=2e`, so `G` is a proper square.

### `delta/2<m<3delta/5`

The last two coefficients in (6) are negative, so `S` has no root. At a
root of `T`, put

    g1=gcd(3delta-5m, 2m-delta).

Then `t=(2m-delta)u/g1`, `e=(3delta-5m)u/g1`, and (7) gives

    ord_pi(G)=delta*u/g1.

Again `g1|delta` because
`2(3delta-5m)+5(delta-2m)=delta`, and `g1<delta` would fail only if
`delta|5m` and `delta|2m`, which would imply `delta|m`. Thus all roots of
`G` have multiplicity at least a common factor `delta/g1>=2`, giving a
proper power.

### `m=3delta/5`

The equation forces `E` and `S` to be constant. Roots of `T` occur in `G`
with multiplicity five, so `G` is a proper fifth power.

### `3delta/5<m<2delta/3`

All three coefficients in (6) are negative. No root of `T` or `S` is
possible, and a root of `E` away from them is also impossible. Hence `G` is
constant, contrary to the setup.

### `m=2delta/3`

The same conclusion follows: `T` is impossible, `S` would violate (5), and
the remaining coefficient forces `E` constant. Thus `G` is constant.

### `2delta/3<m<5delta/7`

Only the `S` coefficient has positive sign. A putative root of `S` would
give

    e=(3m-2delta)u/g2,
    s=(2m-delta)u/g2,

with `g2=gcd(3m-2delta,2m-delta)`, but then (5) gives

    ord_pi(D)=-delta*u/g2<0,

impossible. No root remains and `G` is constant.

All possible sign ranges lead to a proper power or a constant `G`. Therefore
the bracket row (3) cannot vanish:

    **[x^m]B !=0.**                                   (8)

This closes every primitive saturated half-remainder one-step square lift
with frozen `Hhat` and `Rhat`, including nonconstant `S`.

## 4. Exact boundary

The result uses the square relation (1), the half-remainder timing `rho=2m`,
and the absence of `H`/`R` corrections at relative order `m`. It does not
control general saturated lifts with extra `H`/`R` jets, several simultaneous
normal corrections, a nonsquare first remainder, or the opposite proper-power
endpoint. Those remain the first unresolved two-ended transport cases.

Replay:
`check_one_step_saturated_square_lift_ufd_transport.py`.

