# Luna bounded repair: corrected `Lambda_3` coefficient

20 September 2026. Exact local calculation at `main@bb5bc1c7e7ca16e43e556ff0ddad747d001bfa64`.
The paired `Lambda_2` calculation is already refuted and is not repeated here.

## Functional and exact no-go identity

Work in the formal `s^4` lift, with

```text
theta=(a0+a1*s+a2*s^2+a3*s^3)dt
      +(b0+b1*s+b2*s^2)ds  (mod s^4).
```

Since `d(s^4)=4*s^3 ds=0`, quotienting by exact differentials gives

```text
Lambda_3(theta) = a3 - (1/3)*partial_t(b2).
```

For `P=sum_{i=0}^3 p_i(t)s^i` and `Q=sum_{i=0}^3 q_i(t)s^i`, direct
coefficient expansion gives the exact identity

```text
Lambda_3(P dQ) = -(1/3)*[s^2](dP wedge dQ).
```

Both sides equal

```text
-p0'*q3 -(2/3)*p1'*q2 -(1/3)*p2'*q1
 +(1/3)*p1*q2' +(2/3)*p2*q1' +p3*q0'.
```

Thus the `s^2` Jacobian row forces `Lambda_3(P dQ)=0`.  In a Keller
chart `dP wedge dQ=dx wedge dy=s^3*u(t,s) dt wedge ds`, so this row is
indeed zero.  This is an exact no-go identity, not a nonvanishing bridge.

## Corrected source-chart computation

Use `x=z^(-2)`, `y=z^(-3)+z+z^6*w`, with `t=V,s=W`.  The corrected inverse
through the needed order is

```text
z=s-2*t*s^2+9*t^2*s^3+O(s^4)
w=t/2-(t^2/2)*s+2*t^3*s^2-11*t^4*s^3+O(s^4).
```

Substitution into `alpha=x*dy-dR0`, `R0=3*x*y/5-8*y*H/5`, gives

```text
alpha_dt = 8/5 -(16/5)*t*s +(96/5)*t^2*s^2 -(704/5)*t^3*s^3+O(s^4),
alpha_ds = -(8/5)*t^2 +(64/5)*t^3*s
           +(24/5-(528/5)*t^4)*s^2+O(s^3).
```

Therefore `Lambda_3(alpha)=0`.  For the requested controls, with
`beta=P*dQ-alpha`, the exact values are

```text
Lambda_3(beta_c)=0,
Lambda_3(beta_*)=10*t^2,
```

where `P_c=H+V`, `Q_c=H^2/4+W*H^2*(28+27*H^2)` and `P_*=L,Q_*=H`.
The nonzero value is a non-Keller defect: `(P_*,Q_*)` has a critical divisor.

Equivalently, in the completed differential quotient, the displayed forms
have `(s^3 dt)` components `(0,0,10*t^2)` for `alpha`, `beta_c`, `beta_*`.
The first control is invisible at this coefficient, while the second is
detected precisely because it is non-Keller.

## Collision and formal scope

At `V=0`, the collision ring is `C[[t,s]]/(t*s^3)` with differential
relation `s^3 dt+3*t*s^2 ds=0`.  `Lambda_3` is a functional on the formal
`s^4` lift, not an intrinsic functional on the collision quotient: the
coefficient rule does not respect all collision relations.  Separately,
`t*[s^3 dt]=0` in the collision quotient, so the displayed
`10*t^2*[s^3 dt]` control class is killed there.  The collision stratum
therefore supplies no nonzero alpha value or Keller contradiction from this
calculation.
A genuine obstruction would have to begin at the next row, where the source
volume's `s^3` coefficient is present, or use a global conductor/infinity
functional not captured by this local coefficient.

**First unsupported implication:** no new implication is obtained beyond the
exact statement `J=1 => Lambda_3(P dQ)=0`; proving a global coefficient
adapter or a nonzero next-row/global value remains open.
