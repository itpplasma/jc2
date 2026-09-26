# Actual-chart rational-slice next test

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: **scoped block**.
The dispatched W16_BRIDGES evidence contains actual-chart maps conditional on
admission, and derives the Euler lift for unchanged source outputs `P,Q`; it
does not contain an admitted chart with the additional stable-curve adapter
and complete exactness certificate required by C1-C2.

For q=2, e=1, the recorded map is `x=u^-2`, `y=u^3(c-beta(1/u))`, with
`K_source=C(w^2,Y) subset K_cover=C(w,Y)=C(u,c)` and `J_(u,c)(x,y)=-2`.
For `A=P o lambda`, `B=Q o lambda`, the same-pair derivation

```text
Dhat=(h*A*B_c-k*B*A_c) partial_u
    +(k*B*A_u-h*A*B_u) partial_c,
Dhat(A)=-2*kappa*h*A, Dhat(B)=-2*kappa*k*B.
```

is established. For q=3 residual `t=0` strata, the maps are
`x=u^-3`, `y=u^4*c-a*u^2-b*u`, `[K_cover:K_source]=3`, and
`J_(u,c)(x,y)=-3`; the same formula gives `j=-3*kappa`,
`Dhat(A)=h*j*A`, `Dhat(B)=k*j*B`. These are exact source/cover interfaces,
not merely leading-form analogies. The q=3 `t!=0` stratum is already excluded
conditionally by its full intersection/Jacobian argument and is not repeated.

**First missing implication:** none of these same-array identities or current
membership rows produces a one-dimensional stable subfield `K` of the actual
cover, a coordinate `T` with `D|K=delta` and `D(T)=1`, and a proof that the
relevant source/cover field is finite over `K(T)`. The q=2 packet explicitly
leaves this implication unforced; the reviewed q=3 residual audit likewise
has no candidate `K,T`. Without it there is no actual function field of a
complete curve, no actual dual differential `omega`, and thus no poles,
residues, divisor `D_omega`, complete basis of `L(D_omega)`, or differential
matrix on which to decide `omega in d L(D_omega)`. The first test would be to
derive this stable-field implication from the full same-pair coefficient,
membership, and Jacobian rows. Substituting the generic Fermat family, a
leading-form model, or a newly invented curve does not meet that implication.

Thus C1-C2 remain correct conditional tools, while this next application is
blocked at stable-field production; no exact primitive/nonprimitive verdict,
chart exclusion, W16 conclusion, or JC2 conclusion follows. Evidence:
`q2-pure-beta-field-transfer/result.md` and
`q3-mixed-beta-field-transfer/review-t0-residual-20260926/review.md`.
