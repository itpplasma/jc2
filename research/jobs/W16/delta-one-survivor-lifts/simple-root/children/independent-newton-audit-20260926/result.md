# Independent audit: simple-root Newton-support exclusion

26 September 2026. Scoped audit of the frozen simple-root theorem and its
application to the assigned δ=1 profile. No shared state changed.

## Verdict

**PASS, conditional on the stated same-array local hypotheses.** I find no bad
bridge in the finite-array identities, uniform Newton-support argument,
one-step shift, chart extension, or residue obstruction. The argument allows
arbitrary nonzero local units: only the leading orders and nonzero leading
coefficients at the actual simple root enter. It covers both fibre cases and
does not use an `A_1` valuation assumption.

## Audit details

For (R), the least weights of (B^h) and λ(A^k) agree. The right side
has strictly greater weight when `r>1/2`, since

```text
Dr + rho - h*mu = D*(r - 1/2) > 0.
```

In `E`, the left side has possible weight `ν+ρ−1`, while its forcing
has weight `r+(h-1)μ`; these differ by `r>0`. Weighted Euler identities
give the factor (2-1/r), which is nonzero in this branch. Thus

```text
F^rho/H^nu = alpha^rho/gamma^nu,
(V/beta)^h = (F/alpha)^k.
```

The UFD argument is sound: monicity in `x` removes `z`-only factors and
units, `gcd(ν,μ)=m` and `gcd(ρ,m)=1` force

```text
F=alpha*T^nu, V=beta*T^mu, H=gamma*T^rho,
T=x+f(z).
```

The coefficient of `x^(nu-1)` forces `f=bz^n` with `nr=1`. The extra
initial-form monomial makes `b≠0`, so `r>1/2` gives `r=1,n=1`.
Translation `x=y-bz` preserves both full identities (the two added terms
in `E` cancel). It removes the entire degree-`e` face, so the new finite
support has maximum below one. A new maximum above one-half would again have
to equal one, a contradiction. At `r≤1/2`, the support bound is direct.
The boundary `r=1/2` therefore needs no division by the vanishing Euler
factor.

After `y=Yz^2`, each term contributes exponent `2v+i-2e≥0`, so the
same `P,Q` become polynomials in `C[Y,z]`. The inverse on `z≠0` is
the stated birational chart; its Jacobian sign is immaterial except that it
is nonzero. The closed form `P dQ−κs dt=dK` has a polynomial primitive.
On `Y=0`, the derivative of a Laurent polynomial has zero residue, as does
the polynomial differential `P̃ dQ̃`. The remaining residue is `−κb`,
hence `b=0`. Then each fibre restriction belongs to both `C[z]` and
`C[z⁻¹]`, so is constant; both `t`-derivatives vanish on `s=a`, contradicting constant nonzero
Jacobian.

For the assigned profile, the full source formulas give at the selected
simple root `x=s-a`: `r_source=c x^m` for a nonzero local unit `c`,
and `S=x`. Consequently the same finite arrays have orders
`ν=mh, μ=mk, ρ=mL+1` with nonzero leading coefficients. Higher
terms in those local units are exactly the permitted `O(x^(e+1))` terms.
No change to `P,Q`, deletion of rows, or assumption about fibre values is
made. Original source membership is only used for its consequence
`P,Q∈C[s,t]`, which the extension obstruction requires.

## Scope boundary and next falsifier

This proves the stated conditional exclusion for the simple-root profile.
It does not prove that a chart is admitted, transfer to a multiple-only root,
or cover `δ≥2` or `q>1`. The next decisive falsifier would be either
an error in the simple-root source-to-leading-array adapter for the same
full `P,Q`, or an explicit nonzero-J polynomial pair satisfying the stated
local orders and finite `R,E` identities. No such falsifier occurs in the
listed evidence. The bounded symbolic oracle is supplementary; the verdict
rests on the algebra above.
