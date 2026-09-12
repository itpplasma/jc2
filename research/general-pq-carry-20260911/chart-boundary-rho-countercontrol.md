# Chart-boundary scalar `rho`: opposite-end countercontrol

12 September 2026. PROVED-HERE-scoped hostile control. Original unrestricted
JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: unrestricted JC2 over `C`, or an exact genuine plane Keller
counterexample.

ESTABLISHED: explicit signed-strip polynomial descent, lower chart
divisibilities, two nonconstant proper-power endpoint pairs, and a nonzero
boundary parameter.

FIRST GAP: whether opposite-end chart comparison forces the boundary face
parameter to vanish or forces degree descent.

FALSIFIER: a descended polynomial pair with the same local data, nonzero
parameter, and no degree drop.

## Exact family

Take

```text
beta=alpha+1,   Delta=1,   d>=2,   gcd(a,b)=1,   2<=a<b,
p=ad,           q=bd,           rho in C^*.
```

Define

```text
R(X,Y) = (Y*((X*Y)^alpha - 1))^d + rho*Y^(d-1),
P=R^a,  Q=R^b.
```

This is a polynomial composition, so `[P,Q]=0`; it is not a Keller pair.

Put `w=XY` and

```text
H=X^d R(X,w/X)=[w*(w^alpha-1)]^d+rho*X*w^(d-1).
```

Then the zero signed chart is exactly

```text
A=X^p P(X,w/X)=H^a,
B=X^q Q(X,w/X)=H^b.
```

With `G_0=[w*(w^alpha-1)]^d`, every lower chart row is

```text
A_i=binom(a,i)*G_0^(a-i)*(rho*w^(d-1))^i,
B_j=binom(b,j)*G_0^(b-j)*(rho*w^(d-1))^j.
```

Hence all subcritical divisibilities hold. At every nonzero root
`xi^alpha=1`, the local face has

```text
lambda_xi=rho*xi^(d-1),
```

while the marked root has `lambda_0=0` because the perturbation contains
`w^(d-1)`.

At infinity, with `tau=X^(-1)` and `v=Y`, the root chart is

```text
H_inf=[v*(v^alpha-tau^alpha)]^d+rho*tau^(alpha*d)*v^(d-1),
```

so its endpoint is

```text
G_inf=v^((alpha+1)*d)=(v^(alpha+1))^d.
```

Both endpoint pairs are nonconstant proper powers. The boundary perturbation
lands at infinity order `alpha*d`; it is not an infinity boundary coefficient.
There is therefore no opposite-end equation forcing `rho=0`, and the leading
term remains

```text
P_top=(X^alpha*Y^beta)^p,
Q_top=(X^alpha*Y^beta)^q.
```

No degree descent occurs.

## Scope

This refutes the bridge

```text
chart divisibility + centered source/descent + two proper-power endpoints
=> rho=0 or strict degree descent.
```

It does not refute a producer using the full nonzero Keller transport
equations. It does refute the previous stronger claim that rootwise boundary
equalities alone glue the `lambda_xi` to one scalar from the stated degree
bound: the actual upper row-degree bound is `deg_W A_i <= beta*p-i` and
`deg_W B_j <= beta*q-j`, not `p*Delta-i` and `q*Delta-j` in general.

Replay: `check_chart_boundary_rho_countercontrol.py`.
