# Common-Magnus moving-D carrier countercontrol

12 September 2026. REFUTED-SCOPED / exact algebraic source-root control.
Original unrestricted plane JC2 remains OPEN.

## Frontier packet

The remaining G0 hope after the carry-flux identity was that the common
Magnus generating series itself might force the scalar carrier to vanish once
the preceding canonical rows vanish. It does not. A single common Magnus
expression can have `R_1=0` and a nonzero permitted source carrier in `R_2`
on an algebraic source-root branch, with the next retained row nonzero.

## Exact control

Set `p=2`, `beta=3`, `q=3`, use `x=z^3`, and let `u` be the source-root
coordinate on

```text
3*x*u^7 + 8*u^4 - 18 = 0.
```

Take

```text
D=t^3 + (2/(z*u^3))*t,
C_0=z*u*t^2 + u^(-2) - 2/3,
A=D^2+C_0,
S=A^(1/2)+A^(3/2).
```

Exact canonical division of the complete binomial expansion gives

```text
R_1=-(3*z^3*u^7+8*u^4-18)/(48*u^4),
R_2=(z^2/16)*t.
```

Therefore the source-root branch has `R_1=0` while the scalar carrier
`R_2=(z^2/16)t` is nonzero. Its source character is the permitted `z^2*t`
character for `beta=3,alpha=1`. The next retained row is

```text
R_3 = c*(45*f^2+60*f+32)*t^2/576 - f^2*(f+2)/16,
c=z*u,  f=u^(-2)-2/3,
```

after imposing the branch equation. Thus this is not a full pre-scalar
survivor: it records exactly where the next equation must exclude the
carrier.

The source action `(z,t)->(epsilon*z,epsilon*t)`, `epsilon^3=1`, fixes `A`.
The half-integral binomial tails are retained; no post-scalar tail is set to
zero. The control is algebraic in the source-root variable, so it is not a
bounded numerical or finite-row sample.

## Boundary

This falsifies the bridge

```text
common Magnus origin + moving D + first pre-scalar row => zero carrier.
```

The exact remaining producer theorem must use the later pre-scalar rows,
endpoints, and original-plane descent to eliminate this Laurent/source-root
component. It cannot rely on common Magnus origin, source covariance, or the
first canonical row alone. This is a hostile control, not a Keller pair or a
JC2 resolution.

Replay: `check_g0_common_magnus_moving_d_carrier_countercontrol.py`.
