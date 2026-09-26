# Ell=3 actual-chart membership narrowing

Base: `8f80d6be36f361b5f86190bea776a5c936a6eca6`.
Consumer: `W16_SCOPE_ASSEMBLY`, via `W16_BRIDGES/global-constant-field-adapters/all-q-euler-adapter-review`.

## Scope and hypotheses

Use only the same-pair compression from `result-ell3.md`: in source variables
`(s,t)`,

```text
U=a0(s)+a1(s)t+a2(s)t^2,       a2 != 0,
Z=c(s)+(h+k)t-a0'(s)t-a1'(s)t^2/2-a2'(s)t^3/3.
```

Here `V=U d/ds+Z d/dt` is the actual Euler field derived from the same
source pair, with `V(P)=hP`, `V(Q)=kQ` and `div(V)=h+k`. For the selected
actual chart set `b=b2 != 0`, `s=a+b(u^3 chi-u^2)`, `t=1/u`. The chart ring
is `C[u,chi]`; the source field embeds into its fraction field. This does not
replace `P,Q` by abstract chart outputs or assert a source-wide chart selector.

## Exact membership equations

The pushed-forward components of this same `V` are

```text
V(u)   = -u^2 Z(s,1/u),
V(chi) = U(s,1/u)/(b*u^3) + (3*u*chi-2)*Z(s,1/u),
```

with `s=a+b(u^3 chi-u^2)`. Since the chart Jacobian multiplier is
`j=b*kappa*u`, polynomiality of the exact Dhat adapter is equivalent to
`u*V(u),u*V(chi) in C[u,chi]`. This is the exact filter: the source
derivation may have simple poles along `u=0` even when its Dhat adapter is
polynomial. In particular the first equation expands to

```text
u^2*c(s) +(h+k)u-u*a0'(s)-a1'(s)/2-a2'(s)/(3u).
```

The `u^-1` term is allowed by the filter, so this equation gives no
unconditional constraint on `a2'(a)`. If one independently proved the stronger
regularity `V(u) in C[u,chi]`, then it would force `a2'(a)=0`, but no such
regularity hypothesis is supplied by the chart theorem.

The second equation above is the full remaining membership condition; it
retains coupled Laurent cancellations among `a0,a1,a2` and their derivatives.
It must be imposed as a polynomial identity after substitution. In particular,
this calculation does not license setting `a2=0` or importing the ell=2
affine-in-t equilibrium classification. The ell=3 membership locus has not
been fully eliminated here.

## Hostile falsifier and exceptions

A falsifier to any stronger claim that membership alone forces `a2=0` is the
possibility of cancellation between the `a2(s)u^-5` term in `U/(bu^3)` and
derivative terms in `(3u chi-2)Z`; these terms share Laurent orders after
`s-a=b(u^3 chi-u^2)`. More basically, the `u^-1` term in `V(u)` is permitted
by the chart theorem because only `u*V(u)` must be polynomial. Neither
nonvanishing nor constancy of `a2` is excluded by this membership condition
alone.

## Disposition and remaining suffix

Scoped adapter only: exact chart components and the correct polynomiality
filter `u*V(u), u*V(chi) in C[u,chi]`. No coefficient restriction,
energy-curve argument, all-support obstruction, source exclusion, or theorem
promotion follows. Next, expand both multiplied membership equations in powers
of `u,chi` and solve their coupled rows together with the actual same-array
Jacobian/power equations; keep `a2!=0` throughout.

## General ell>=3 multiplied membership equations on the same arrays

Keep the source field and coefficients fixed as in section D of
`architecture-fallbacks.md`:

```text
U(s,t) = sum_{j=0}^{ell-1} a_j(s)t^j,
Z(s,t) = c(s)+(h+k)t-sum_{j=0}^{ell-1} a_j'(s)t^(j+1)/(j+1),
```

with the exact same-source identities `V(P)=hP`, `V(Q)=kQ`,
`div(V)=h+k`, the common-leading-form hypotheses, and the nonzero exact
Jacobian of the actual pair retained. For the same actual chart
`s=a+b(u^3 chi-u^2)`, `t=1/u`, `b!=0`, put
`X=u^3 chi-u^2` and `F_a(X)=F(a+bX)` for any source coefficient polynomial
`F(s)`. Thus every occurrence below is on the same arrays and has the
explicit finite expansion

```text
F_a(X) = sum_{m>=0} b^m F^(m)(a) X^m/m!,
X^m = sum_{r=0}^m binom(m,r)(-1)^(m-r) u^(2m+r) chi^r.
```

The actual chart Jacobian is `j=b*kappa*u`, so polynomiality of
`Dhat=j*V_lift` is exactly polynomiality of both `u*V(u)` and
`u*V(chi)`. Substitution gives the two multiplied equations

```text
E_u = u*V(u)
    = -u^3 c_a(X) -(h+k)u^2
      + sum_{j=0}^{ell-1} a_j'_a(X) u^(2-j)/(j+1),

E_chi = u*V(chi)
      = sum_{j=0}^{ell-1} a_j_a(X)/(b*u^(j+2))
        +(3u^2 chi-2u)c_a(X) +(h+k)(3u chi-2)
        -sum_{j=0}^{ell-1} a_j'_a(X)
             (3u^(1-j)chi-2u^(-j))/(j+1).
```

Here `a_j_a(X)=a_j(a+bX)` and likewise for derivatives. These are explicit
Laurent polynomials in `u,chi`; expand each coefficient with the displayed
finite Taylor/binomial formula and require that every coefficient of
`u^n chi^r` with `n<0` vanish. This is the complete membership test for this
adapter. In `E_u`, the only potentially negative powers start at `j>=3`,
with lowest exponent `3-ell`; `E_chi` also contains the displayed negative
powers and its cancellations must be checked jointly, not termwise.

Correction to the preceding ell=3 paragraph: its displayed expression
`u^2*c+(h+k)u-u*a0'-a1'/2-a2'/(3u)` is `-V(u)`, not `u*V(u)`.
The required first equation is `E_u` above. For ell=3 it is
`-u^3*c_a-(h+k)u^2+a0'_a*u^2+a1'_a*u/2+a2'_a/3`, which is already
polynomial after substitution. Thus that first membership equation imposes
no restriction at ell=3; this says nothing about the second equation. Do not
infer ell=2 classification, set a_{ell-1}=0, or replace the source arrays
by abstract chart outputs. No claim of solving the coupled coefficient rows
or excluding a source pair follows from these expansions.
