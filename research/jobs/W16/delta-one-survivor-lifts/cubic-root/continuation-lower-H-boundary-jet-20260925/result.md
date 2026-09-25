# Cubic-root lower-H boundary slice: exact coupling narrowing

25 September 2026. **Exact boundary-jet narrowing; no full-array verdict.**
This uses the complete literal membership of the same unchanged `P,Q` to move
the fixed `d=6,h=2,k=3` array into the chart coordinates. It derives necessary
constraints on its exceptional-fiber slice and Jacobian jets. It neither
solves nor excludes the full array.

## Frozen scope and exact coordinate transport

Keep the selected `q_chart=1,n=3,beta=s` carrier, one unchanged
`P,Q in I=C[t,st,s^2*t,c]`, `c=s^3*t+s`, and the fixed cubic-root tuple
`d=6,h=2,k=3`, `p=12,q=18,L=1,w=8,D=28`. Keep all free parameters from the
reviewed profile:

```text
x=s-a, A_0^(z)=alpha*x^18, B_0^(z)=beta*x^27, G_0^(z)=c0*x^12,
lambda=beta^2/alpha^3, alpha*beta*c0*kappa != 0.
```

Use the exact chart substitution

```text
s=1/u,  t=u^3*c-u^2,
F(u,c)=P(1/u,u^3*c-u^2),
G(u,c)=Q(1/u,u^3*c-u^2),
K(u,c)=G(u,c)^2-lambda*F(u,c)^3.
```

All literal `H^P_j,H^Q_j` rows hold exactly when `F,G` are in `C[u,c]`;
this is the same-ring chart map, not a new membership assumption. The Jacobian
chain rule gives

```text
det d(s,t)/d(u,c)=-u,       F_u*G_c-F_c*G_u=-kappa*u.
```
The complete endpoint degrees are retained: `deg_c F=12`, `deg_c G=18`,
`deg_c K=8`. Their leading `c` coefficients are forced by the same original
`t` endpoints:

```text
[c^12]F = alpha*u^18*(1-a*u)^18,
[c^18]G = beta*u^27*(1-a*u)^27,
[c^8] K = c0*u^12*(1-a*u)^12.
```
In particular the `c^8` coefficient vanishes to order 12 at `u=0`. No
coefficient of `K` is detached from `G^2-lambda*F^3`.

## Exact lower-H coupling at the boundary

Expand the same polynomials in `u`, and use lowercase symbols for their
boundary coefficients so they cannot be confused with the original `z`
coefficients `A_0^(z),B_0^(z),G_0^(z)`:

```text
F=sum_i f_i(c)*u^i,  G=sum_i g_i(c)*u^i,  K=sum_i k_i(c)*u^i,
f_i=[u^i]F, g_i=[u^i]G, k_i=[u^i]K.
```
Because `[c^8]K` is divisible by `u^12`, every `k_i` for `0<=i<=11` has
`c`-degree at most 7. The first two full Jacobian equations at this boundary
are

```text
f_1*g_0' - f_0'*g_1 = 0,                                      (J_u0)
2*f_2*g_0' + f_1*g_1' - f_1'*g_1 - 2*f_0'*g_2 = -kappa.       (J_u1)
```
The first two power slices are

```text
k_0=g_0^2-lambda*f_0^3,  deg_c(k_0)<=7,
k_1=2*g_0*g_1-3*lambda*f_0^2*f_1,  deg_c(k_1)<=7.             (K_u0,K_u1)
```
These equations couple all ordinary coefficients that contribute to the
lower `H` rows. They hold for the unchanged full array; they do not prescribe
independent `f_i,g_i`.

When `gcd(f_0',g_0')=1` in `C[c]`, (J_u0) also forces a common polynomial
`R(c)` with `f_1=R*f_0'` and `g_1=R*g_0'`. Then (K_u1) gives the exact transport
relation `k_1=R*k_0'`; in particular, if `deg k_0=7`, the bound
`deg k_1<=7` forces `R=0` or `deg R<=1`.

Two consequences sharpen the boundary slice:

1. If `f_0,g_0` are both nonzero and `k_0!=0`, put
   `m=deg_c(f_0)`, `n=deg_c(g_0)`. The forced degree bounds give
   `m<=11,n<=17`. If `max(3m,2n)<=7`, then `m<=2,n<=3`. Otherwise the
   leading terms in `g_0^2-lambda*f_0^3` can cancel only if
   `3m=2n`; hence `m=2r,n=3r` for an integer `2<=r<=5`, with matching
   leading coefficients. If exactly one slice is zero (so `k_0!=0`), then
   `deg g_0<=3` when `f_0=0`, or `deg f_0<=2` when `g_0=0`.

2. On the exact-power boundary stratum `k_0=0`, either `f_0=g_0=0`, or
   unique factorization gives `f_0=A_* phi^2`, `g_0=B_* phi^3` with
   `A_*,B_* in C*` and `B_*^2=lambda*A_*^3`. If `phi` is nonconstant, (J_u0)
   gives `g_1=(3B_*/(2A_*))*phi*f_1`. Substitution in (J_u1) yields

   ```text
   -kappa = phi' * (6*B_* phi^2 f_2
                    +(3*B_*/(2*A_*))*f_1^2 - 4*A_* phi*g_2).
   ```

   Thus `phi'` divides a nonzero constant, so `deg phi=1`. This exact-power
   stratum has `deg f_0<=2, deg g_0<=3` (also when `phi` is constant), rather
   than the balanced higher-degree alternatives. The degenerate slice
   `f_0=g_0=0` remains possible at this stage.

The exact verifier independently checks the chart Jacobian, endpoint
coefficients, boundary-jet extraction, and the factorization in item 2. Its
mutated tangent relation fails the `J_u0` identity.

## Scope boundary and first remaining gap

This is a uniform narrowing of one boundary slice of the fixed same-array
system, not an all-row solution. In particular, it leaves the balanced
`k_0!=0` degree cases and the low-degree or zero `k_0=0` slices alive. Next,
one must couple `k_2,...,k_11`, the later Jacobian coefficients, and the
remaining `c` coefficients to the original `R_0,...,R_36`, `J_m`, and every
literal membership row. The prior exact-profile zero-J control is hostile only
to any inference from power plus membership alone: it has `kappa=0` and a
different fixed profile, so it does not satisfy (J_u1) here.

No full nonzero-`kappa` array, impossibility theorem, chart admission, source
transfer, or W16 conclusion is claimed.

## Provenance

The base commit, input hashes, verifier result, and exact uncommitted patch
digest are recorded in the adjacent `freeze.json`.
