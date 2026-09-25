# R2 and the next top membership cap

25 September 2026. **Finite-prefix compatibility only.** Keep the exact
quintic-simple survivor in the selected `q_chart=1,n=3,beta=s` carrier:

```text
rho=(s-a)^5(s-b), delta=b-a!=0, r=rho^(d/2), p=dh, q=dk,
L=hk-h-k, w=dL+2, D=d(h+k)-2,
even d>=4, gcd(h,k)=1, h,k>=2, kappa!=0.
```

No source change or normalization is made; `s` stays the marked membership
coordinate. Since `D>=14`, the exact common-power relation has `R_2=0`.
Writing `A_0=alpha*r^h`, `B_0=beta*r^k`, its coefficient equation is

```text
B_2 = beta*r^k*((k/h)*A_2/A_0 + binom(k/h,2)*(A_1/A_0)^2).
```

This row does not obstruct the first layer. In the previous order notation let
`u0=max(5*(p-w)_+/2,5*d*(h-k)_+/2)` and
`v0=max((p-w)_+/2,d*(h-k)_+/2)`. Strengthen to

```text
u=max(u0,ceil(5p/4)), v=max(v0,ceil(p/4)), N=3p-2-u-v,
A_1=p*alpha*(s-a)^u*(s-b)^v*s^N.
```

Here `N>=0` for all stated parameters. The previous `R_1` and `G_1`
polynomiality requirements still hold, while `A_1^2/A_0` is now polynomial:
the orders of `A_0` at the two roots are `5p/2,p/2`. The added marked factor
`s^N` does not identify either root with `s=0`.

For degree room, write `M=max((p-w)_+,d(h-k)_+)`; then
`u0=5M/2,v0=M/2`. The earlier survivor classification gives `M=d(h-k)`
when `k<h`, `M=d-2` for `(h,k)=(2,3)`, and `M=0` otherwise. Thus
`M<=p-8`, except `(2,3),d=4`, where direct substitution gives `u+v=12`
and `3p-2=22`. When `M<=p-8`, each of the four possible sums formed from
`(5M/2, M/2)` and `(ceil(5p/4),ceil(p/4))` is at most `3p-2` for `p>=8`;
this proves `N>=0` uniformly.

If `k>=h`, any polynomial `A_2` with the top membership leading coefficient
`binom(p,2)*alpha` makes the displayed `B_2` polynomial. If `k<h`, put
`C=A_1^2/A_0` and set

```text
A_2=((h-k)/(2h))*C + r^(h-k)*K(s).
```

The singular terms cancel identically in `R_2`, leaving
`B_2=(k*beta/(h*alpha))*K`, hence a polynomial for every polynomial `K`.
Choose its leading coefficient so `A_2` has leading term
`binom(p,2)*alpha*s^(3p-4)`; the induced `B_2` leading term is
`binom(q,2)*beta*s^(3q-4)`, as required by the top cap. Its next coefficient
can satisfy the remaining degree cancellation in `H^P_(p-2)`. Thus `R_2`
and this P-side membership row have compatible coefficients on the same
array. An exact rational-function oracle checks a representative
`(d,h,k)=(4,3,2)` slice and a deliberately mutated cancellation coefficient.

This is not an all-row witness. It does not solve `J_2`, `H^Q_(q-2)`, any
remaining `R_m/J_m/H_j`, nor the bottom coefficients or endpoint conditions
of the full arrays. All full-system constraints remain imposed on one pair;
the first unresolved bridge is `J_2` together with the higher common-power
coefficients that determine `G_2`. No full pair, exclusion, chart admission,
or source-level conclusion follows.

## Provenance

- Parent first-layer artifact: `two-root-compat-20260925/result.md`.
- Base commit: recorded in adjacent `freeze.json`.
- Oracle: adjacent `verify_r2.py`, exact SymPy rational arithmetic; one
  positive slice, one mutated coefficient negative control, and a bounded
  integer-grid exponent-room check. The grid check is a consistency check,
  not the proof of the uniform exponent bound above.
- No shared state or parent status was edited.
