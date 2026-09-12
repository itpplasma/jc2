# One-step saturated square lifts have a nonzero intermediate bracket row

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a family-level closure of one explicitly defined one-step square-lift
class inside the saturated primitive 2:3 balance. It is not a closure of all
higher jets, and it is not a Keller pair.

## 1. Saturated square subfamily

Let `delta>0` and `m>=1` be integers, and take the one-step timing

    rho=2m,
    k=5delta-3rho=5delta-6m.

Assume `m<k`, so the first bracket row at relative order `m` is strictly
before the scalar Jacobian row.

Take coprime nonconstant polynomials `T,E` in `C[w]`, and set

    G=T^5 E^2,
    r=T^2 E^2,
    q=gamma*T^3 E^2,
    n=(gamma^2/6)*T^4 E^2,

where `gamma^3=36`. This is the saturated UFD form with

    D=T^2 E^2,  S=1.

Define the exact one-step hatted square lift

    Hhat=G,
    Nhat=x^rho*(n+x^m*T*E),
    Qhat=x^(2rho)*(q+x^m*(gamma^2/3)*E),
    Rhat=x^(3rho)*r.                                  (1)

The relation `rho=2m` makes the square identity exact, not merely valid
through order `m`:

    Nhat^2=Hhat*Qhat+Rhat.

Indeed the leading square and the order-`m` cross term use `gamma^3=36`,
and the order-`2m` term is `(T E)^2=r`; its hatted order is
`2rho+2m=3rho`.

## 2. First intermediate bracket coefficient

For normalized variables `U=n+x^m T E` and
`Qbar=q+x^m(gamma^2/3)E`, use the balanced bracket

    B=(x U_x-(2delta-rho)U) Qbar_w
      -U_w (x Qbar_x-(3delta-2rho)Qbar)
      -2((x G_x-delta G)r_w
         -G_w(x r_x-(4delta-3rho)r)).                    (2)

The order-zero coefficient is the saturated leading balance and vanishes.
The exact coefficient of `x^m` is

    [x^m]B = 7*gamma*T^3*E^2 * (
       (3delta-5m)*E*T'
       +(delta-2m)*T*E').                                (3)

Write

    A=7*(3delta-5m),
    B0=7*(delta-2m).

These two coefficients cannot both vanish because

    2*A-5*B0=7delta !=0.                                (4)

If the right side of (3) vanished, then

    A*E*T'+B0*T*E'=0.                                   (5)

This says that the logarithmic derivative of `T^A E^B0` is zero. Since
`T` and `E` are coprime and both nonconstant, a valuation at a root of `T`
forces `A=0`, and a valuation at a root of `E` forces `B0=0`. This contradicts
(4). Therefore

    **[x^m]B !=0.**                                     (6)

Because `m<k`, this nonzero row occurs before the scalar row and rejects the
entire displayed one-step lift class.

For the pure-monomial hostile family in
`pure-monomial-infinity-balance-countercontrol.md`, take
`delta=4M`, `rho=2M`, `m=M`; (3) becomes

    7M*gamma*T^3*E^2*(7E*T'+2T*E'),

recovering its first intermediate bracket row as a special case.

## 3. Exact boundary

The result assumes the square defect has the square form `r=(TE)^2`, the
first normal correction is exactly `TE` at the half-remainder timing
`rho=2m`, and `Hhat` and `Rhat` have no correction at relative order `m`.
General saturated data with `S!=1`, extra `H`/`R` jets, multiple simultaneous
corrections, other remainder timings, or `m>=k` are not covered.
Those are the remaining two-ended transport problem. The theorem therefore
closes a reusable natural lift class and gives a logarithmic divisor test for
the next broader family, but makes no unrestricted JC2 claim.

Replay:
`check_one_step_saturated_square_lift_bracket.py`.
