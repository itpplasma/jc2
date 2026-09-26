# Corrected low-coefficient constraint on the linear-C endpoint

26 September 2026. Consumer `W16_INTEGRALITY`. This narrows the saturated
linear-C endpoint problem using the first ordinary coefficient of the full
same-pair identity. It preserves `kappa != 0` and both root strata. It is not
an exclusion of the finite array system.

## Exact first-coefficient equations

Use the fixed same-pair setup and notation in
`continuation-luna-20260926/result.md`: `P,Q in I`,
`W=Q^h-lambda*P^k`, bottom data `f,g,r,u,v`, and
`kappa=f'v-u*g' != 0`. Write the complete supported polynomial as

```text
W=t^w G(s,t^-1),   G(s,zeta)=sum_(i=0)^w G_i(s) zeta^i.
```

In ordinary powers, `W=sum_i G_i(s)t^(w-i)`. Consequently

```text
z := W_t(s,0) = [t]W = G_(w-1)(s),
```

which is generally not zero. The complete literal membership rows imply
`W in I`, since `I` is a ring and `P,Q in I`; the inverse chart rows therefore
give the necessary coefficient bound `deg_s z <= w+2`.

Differentiating the same-pair identity and using the same-pair Jacobian gives
the exact endpoint equations

```text
z = h*g^(h-1)*v - lambda*k*f^(k-1)*u,
f'*z - u*r' = h*kappa*g^(h-1),
g'*z - v*r' = lambda*k*kappa*f^(k-1).
```

In particular, because `u,v` are polynomials, the valid low-coefficient
constraint is

```text
r' | (f'*z - h*kappa*g^(h-1)),
r' | (g'*z - lambda*k*kappa*f^(k-1)),
deg z <= w+2.                                           (LC)
```

These are necessary rows for one unchanged pair; `z` is the actual `G_(w-1)`
coefficient and must also agree with the first equation. They retain the
nonzero forcing. They do not imply `r'|g^(h-1)` or `r'|f^(k-1)` unless the
extra, unsupported condition `z=0` is added.

## Root strata retained by (LC)

On the shared-simple-root stratum let `xi` be the common simple root of `f,g`
and put `m=min(h,k)`. The established endpoint classification gives `ord_xi
r=m`, hence `ord_xi r'=m-1`. Since `f'(xi),g'(xi) != 0`, `h-1,k-1 >= m-1`,
and `kappa != 0`, reducing either divisibility in (LC) modulo
`(s-xi)^(m-1)` yields

```text
z = 0 mod (s-xi)^(m-1).
```

Thus `z(xi)=0`, while its higher coefficients remain free subject to (LC),
the full power rows, all Jacobian rows, and membership. This is a local
vanishing condition, not the polynomial identity `z=0` used by the withdrawn
cut.

On the coprime stratum, the linear-C classification allows all roots simple,
or a single double root at `xi` in one of `f,g,r`. If `r` has the double root,
then `f(xi)g(xi) != 0` and `r'(xi)=0`. Evaluating the endpoint equations gives

```text
f'(xi)*z(xi) = h*kappa*g(xi)^(h-1),
g'(xi)*z(xi) = lambda*k*kappa*f(xi)^(k-1).
```

Both right sides are nonzero, so `f'(xi),g'(xi),z(xi)` are nonzero. The two
values agree precisely with the compatibility `r'(xi)=0`; this stratum does
not force `z(xi)=0`. If instead `f` has a double root at `xi`, then
`f'(xi)=0` and `g(xi) != 0`; the first endpoint equation rules out
`r'(xi)=0`, since that would equate zero with `h*kappa*g(xi)^(h-1) != 0`.
Likewise, if `g` has the double root then `r'(xi) != 0`. In these cases (LC)
imposes no value condition at `xi` beyond its polynomial divisibilities.

For the remaining all-simple coprime case, (LC) still applies as polynomial
divisibility by the actual `r'`; no root or factor is removed. These cases
therefore remain distinct and none is excluded by this first-coefficient
analysis.

## Scope and gap

This is a valid extraction from the full finite same-pair power identity,
Jacobian identity, and membership rows. It corrects the endpoint support
argument while producing a usable stratum-sensitive low-coefficient test.
No construction is supplied satisfying the complete rows, and no contradiction
has been proved for either root stratum. The next step, if continued, is to
combine (LC) with higher `R` and `J` rows on the same membership arrays. No
source/cover transfer, chart-admission conclusion, literal target-ring
integrality result, or parent-status change follows.
