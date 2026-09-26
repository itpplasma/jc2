# Independent review: cross-chart Xi pole budget

**Verdict: PASS WITH SCOPE.** The Xi transition, exact `c` degree of `H`,
coefficient degree bounds, and the listed principal-divisor identities are
valid under the frozen selected `q_chart=1` hypotheses. The selected
combination recovers only the existing `deg r <= 3d` bound. The queue did not
specify another forced combination, and no new source inequality or source
exclusion follows.

## Frozen provenance

I checked the packet freeze at base commit
`d9de6753627dde177fcb79b293289e8f2ed78125` (the current `HEAD`). All six
recorded input hashes match, including the target result and candidate patch;
the hashes are recorded in `review-freeze.json`. The chart-transport review
and vertical-content result are also frozen inputs. No shared proof state was
changed.

## Independent transition and degree calculation

At fixed `u`, `s=1/u`, `t=u^2v` with `v=uc-1`, and
`dt/dc=u^3`. For `z=1/t`, `dz/dc=-u^3z^2`. Differentiating
`A=P/t^p`, `B=Q/t^q`, the normalization terms cancel because `kp=hq`, so
`k A_c B-h A B_c=t^{-(p+q)}H`, where
`H=kP_cQ-hPQ_c`. Thus

```text
Omega = -u^(-3) t^(1-N) H,
Xi = t^(D-1) Omega = -u^(-3-2epsilon) v^(-epsilon) H.
```

Substitution of `Xi=sum_i xi_i(1/u)(u^2v)^(-i)` gives the exact polynomial
identity

```text
H=-sum_(i=0)^epsilon u^(3+2(epsilon-i))*xi_i(1/u)*v^(epsilon-i).
```

Its `c^epsilon` coefficient is
`-u^(3+3epsilon)xi_0(1/u)`, which is nonzero. Hence
`deg_c H=epsilon` exactly. On generic `u`, `Xi` has order zero at
`c=infinity`; the previously available `D-1` upper bound is not sharp.

Write `H=sum_(j=0)^epsilon h_j(u)c^j`. Every row of chart membership for
`P,Q` says their chart coefficients are in `C[u]`; therefore `P,Q,H` are
polynomials in `u,c`. In the source chart, the rows are explicitly

```text
H^P_j(u)=sum_(ell=j)^p (-1)^(ell-j) binom(ell,j) u^(2ell+j)a_ell(1/u),
H^Q_j(u)=sum_(ell=j)^q (-1)^(ell-j) binom(ell,j) u^(2ell+j)b_ell(1/u),
```

for every `j`; all must be polynomial. The inverse coefficient relation
from `F=t^epsilon Xi(s,1/t)=-s^3H(1/s,s^3t+s)` is

```text
xi_i(s)=-sum_(j=epsilon-i)^epsilon binom(j,epsilon-i)
              s^(3+2(epsilon-i)+j) h_j(1/s).
```

Each summand has `s` exponent at most `3+3epsilon-2i`; cancellation of
negative exponents is guaranteed by `xi_i in C[s]`. Thus every nonzero
coefficient satisfies `deg_s xi_i <= 3+3epsilon-2i`. For `i=0`,
`xi_0^d=C r^(epsilon+1)` gives
`(epsilon+1)deg r <= 3d(epsilon+1)`, exactly the old `deg r<=3d` bound.
For `i>0` these are upper bounds on coefficients, with no additional forced
lower degree or specified combination. `G=gcd(d,deg r)>=3` does not improve
this implication.

## Divisors and boundaries

On `P1_s x P1_z`, factor `Xi=chi Psi`, where the monic content `chi` is
squarefree by the reviewed vertical-content theorem. If `M=deg_s Xi`,
`n=deg_z Xi`, and `C_Psi` is the closure of the full affine zero divisor of
`Psi`, then

```text
div(Xi)=sum_(chi(a)=0) V(s-a) + C_Psi - M B_s - n B_z.
```

`C_Psi` retains all primitive zero components and multiplicities. Since
`xi_0!=0`, `z=0` is not a component (although zeros there may be points).

For the source chart set `X=t^n Xi(s,1/t)=sum_i xi_i(s)t^(n-i)`. It has
`t`-degree `n` and `X(s,0)=xi_n(s)!=0`; factoring `X=chi X_prim` gives

```text
div(Xi)=sum_(chi(a)=0) V(s-a) + div(X_prim) - n V(t).
```

On `P1_s x P1_t` this adds `-M B_s` and no `t=infinity` component. Thus the
full affine zero curve, content fibres (including a possible `a=0`) and
`t=0` pole remain represented.

On affine `Spec C[u,c]`, the rational transition gives exactly

```text
div(Xi)=div(H)-(3+2epsilon)V(u)-epsilon V(v),   v=uc-1.
```

The divisors `u=0` and `v=0` are disjoint there. From the displayed expansion
of `H`, `ord_v H=epsilon-n`: the coefficient of the least power
`v^(epsilon-n)` is nonzero over `C(u)`. Hence the actual `v=0` pole order is
`epsilon-ord_v(H)=n`, not an omitted or reduced pole. At `u=0`, the actual
order is `ord_u(H)-(3+2epsilon)`.

For the product compactification `P1_u x P1_c`, let `K` be the closure of
the entire affine zero divisor of `H`, with `b=deg_u H`, and denote the
infinity divisors by `B_u,B_c`. Since `deg_c H=epsilon` and
`div(v)=closure(V(v))-B_u-B_c`, the full formula is

```text
div(Xi)=K-(3+2epsilon)V(u)-epsilon closure(V(v))
         +(3+3epsilon-b)B_u + 0 B_c.
```

This retains both infinity boundaries. Every nonzero content root `a`
appears as the simple fibre `u=1/a` in `div(H)`; a content root `a=0` is at
`u=infinity` and is not an affine fibre in this chart. Under `s=1/u`, its
factor `s-a` transforms as `(1-au)/u` for `a!=0`, and as `1/u` for `a=0`;
the boundary terms and remaining factors account for these contributions.
For generic `u`, the exact degree `epsilon` gives order zero at
`c=infinity`, consistent with the zero `B_c` coefficient. This does not
assert regularity at special points of that fibre or resolve the
compactification's coordinate indeterminacies.

## Scope boundary

There is no invalid bridge in the claimed algebraic narrowing. The packet
does not identify a new same-pair combination forced by the full nonzero-J
system. The only forced endpoint coefficient yields the previously known
`deg r<=3d`; the remaining coefficient bounds and zero divisors do not imply
a strict-source obstruction. The first missing input is the specified
same-pair consequence requested by the queue (or a sharper forced bound).
No strict pair is constructed or excluded.
