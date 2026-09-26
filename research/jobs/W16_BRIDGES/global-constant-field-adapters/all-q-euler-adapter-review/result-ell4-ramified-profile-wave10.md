# Fixed ramified ell=4 profile: membership narrowing, exclusion withdrawn

Consumer: `W16_SCOPE_ASSEMBLY`, via `W16_BRIDGES/global-constant-field-adapters/all-q-euler-adapter-review`.

## Scope

Assume the same-source compression and actual-chart membership hypotheses of
`delta-one-and-chart-adapters.md` section 4 and `architecture-fallbacks.md`
section D. In source coordinates `(s,t)`, retain one actual pair `P,Q` with
`J(P,Q)=kappa != 0`, `V(P)=hP`, `V(Q)=kQ`, and `div(V)=tau=h+k`. Take
`ell=4`, so

```text
U = A(s)t^3 + B(s)t^2 + C(s)t + D(s),  A=a_3 != 0,
Z = c(s)+tau*t-D'(s)t-C'(s)t^2/2-B'(s)t^3/3-A'(s)t^4/4.
```

Use the admitted ramified chart `q_chart=1,e=2,beta(w)=w`, written
`s=a+bX`, `t=1/u`, `X=u^3*chi-u^2`, with `b!=0`. The exact multiplier is
`j=-kappa*u`; thus membership is polynomiality of `u*V(u)` and `u*V(chi)`.

## Valid chart-forced rows

The first multiplied equation is

```text
E_u=-u^3*c_a-tau*u^2 + D'_a*u^2 + C'_a*u/2 + B'_a/3 + A'_a/(4u).
```

Here the subscript means evaluation at `s=a+bX`. Only the final summand can
have a negative power of `u`; its `u^-1*chi^0` coefficient is `A'(a)/4`.
Thus membership forces `A'(a)=0`.

For the second equation, the only possible `u^-5*chi^0` term is from
`A_a/(b*u^5)`. No derivative term reaches order `u^-5`; hence its coefficient
`A(a)/b` must vanish and `A(a)=0`. Terms from `A_a` with Taylor index `m>=1`
have least `u`-order `2m-5 >= -3`, while the `A'_a` derivative terms have
least order `-3`. These deductions use the full multiplied membership equations
and retain all other coefficient functions.

## Failed exact-J bridge and counterexample

The previous draft asserted that constant `J(P,Q)` and
`V(P)=hP,V(Q)=kQ` imply `det(DV)=hk` everywhere. That implication is false:
the derivative of a vector field is not tensorial under a nonlinear coordinate
change. The linearization is conjugate to `diag(h,k)` at an equilibrium, but
there need not be an equilibrium at an arbitrary source point. The constant
Jacobian controls the derivative of the coordinate map, not a global
conjugacy of `DV`.

Concrete counterexample: take the Keller automorphism
`P=s+t^2`, `Q=t+P^2`, with `h=1,k=3`. Its induced field is
`V_t=3t+P^2`, `V_s=P-6t^2-2tP`. At `(s,t)=(0,1)`,
`det(DV)=25`, rather than `hk=3`, despite the constant nonzero Jacobian of
`(P,Q)`. Thus the claimed global exact-J identity and its `t^6` consequence
are unsupported under the stated ell=4 hypotheses. No alternate proof of that
bridge is supplied here.

## Verdict and limits

**VERDICT: FAIL WITH SCOPE** for the claimed ell=4 exclusion. The valid scoped
narrowing is only `a_3(a)=a_3'(a)=0` for a same-pair admitted profile satisfying
the stated chart membership hypotheses. These two rows do not contradict
`a_3 != 0`; the other coupled membership and actual-pair equations remain
unresolved. The prior alleged `t^6` equation is withdrawn. No ell=4 exclusion,
universal selector, or W16 conclusion is accepted or promoted. Fresh independent
review is required for any repaired argument.
