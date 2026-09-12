# Affine Kummer pole countercontrol for G1 attachment

12 September 2026. REFUTED-SCOPED / exact hostile family. Original unrestricted
plane JC2 remains OPEN.

## Frontier packet

The proposed G1 bridge was

```text
complete source-compatible Kummer projector with a cover pole
  => an original-plane dicritical valuation.
```

This implication is false even on an automorphism base with exact source
covariance and proper-power endpoint orders. A cover pole can restrict to an
ordinary affine divisor of the original plane. The selected D-adic infinity
place can simultaneously have negative orders for both target coordinates, so
it is not a dicritical place either.

## Exact family

For integers `beta>=2`, `1<=alpha<beta`, `p>=2`, `k>=1`, `M>=1`, and
`a in C*`, set

```text
P=x+y^(beta*p),       Q=y+P^k,
J(P,Q)=1,
Y^beta=P,             R=Y/(P-a)^M,
T=Q+R.
```

Use the source chart

```text
x=z^beta,              y=z^(beta-alpha)t,
(z,t) -> (epsilon*z, epsilon^alpha*t),  epsilon^beta=1.
```

The chart action fixes `x,y,P,Q`, hence fixes `R` and `T` on the chosen
source-invariant lift of `Y`. At the zero end `t=0`,

```text
P=z^beta,              Q=z^(beta*k),
```

so both displayed endpoint leading terms are exact `beta`-th powers. At the
other end, with `u=t^(-1)` and `z!=0`,

```text
ord_u(P)=-beta*p,       ord_u(Q)=-beta*p*k=-beta*q,
ord_u(R)=p*(beta*M-1)>0.
```

Thus the complete negative expansion of `R` at this target-infinity chart is
regular and source-invariant. Nevertheless the Kummer deck action
`Y -> omega*Y`, `omega^beta=1`, gives

```text
Pi_1(T) = (1/beta)*sum_j omega^(-j) sigma^j(T) = R != 0.
```

## Where the pole goes

Because `(P,Q)` is a polynomial automorphism, use `(P,Q)` as coordinates on
the original plane. Along the affine divisor `E=(P-a)`, at its generic point,

```text
v_E(P-a)=1,
v_E(P)=v_E(Q)=v_E(x)=v_E(y)=0,
v_E(Y)=0,
v_E(R)=-M.
```

The residue of `Q` is free along `E` (equivalently, with
`xi=Q-a^k`, the residue of `y` is `xi`), so `E` is an ordinary affine fibre,
not a dicritical divisor: the target coordinates have order zero and no
nonconstant boundary map is supplied by a pole of `R`.

For example, `(beta,alpha,p,k,M,a)=(3,1,2,2,2,2)` has target-infinity orders
`(-6,-12)`, `ord_u(R)=10`, and affine pole order `2` over `P=2`.

## Boundary

This defeats a G1 argument using only complete-tail/Kummer data, endpoint
normalization, source covariance, and the Jacobian identity. The failed bridge
is specifically

```text
cover pole/projector => original-plane dicritical valuation.
```

The required missing premise is an actual attachment theorem forcing the
relevant valuation to have `v(P),v(Q)>=0` and a nonconstant boundary residue
map, while retaining the unshifted actual `Q` and controlling all affine poles.
This is a hostile control, not a Keller counterexample or a JC2 resolution.

Replay: `check_g1_affine_kummer_pole_countercontrol.py`.
